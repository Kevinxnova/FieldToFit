import { useSyncExternalStore, createContext, useContext } from 'react';

export type Language = 'zh' | 'en';
const listeners = new Set<() => void>();
let languageScroll: {language: Language; position: [number,number]; hash: string} | null = null;
export const canonicalPath = (path: string) => path.replace(/^\/en(?=\/|$)/, '') || '/';
export function currentLanguage(): Language { return /^\/en(?:\/|$)/.test(window.location.pathname) ? 'en' : 'zh'; }
export const LanguageContext = createContext<Language|null>(null);
export function useLanguage() { const override=useContext(LanguageContext);const language=useSyncExternalStore(subscribe, currentLanguage, () => 'zh' as Language);return override || language; }
function subscribe(listener: () => void) { listeners.add(listener); return () => { listeners.delete(listener); }; }
export function languagePath(path: string, language = currentLanguage()) {
  if (!path.startsWith('/') || path.startsWith('//') || path.startsWith('/api/') || path.startsWith('/assets/')) return path;
  const clean = canonicalPath(path);
  return language === 'en' ? '/en' + (clean === '/' ? '/for-you' : clean) : clean;
}
let catalog: Record<string, string> | undefined;
let catalogRequest: Promise<void> | undefined;
let fragments: RegExp | undefined;
export function loadEnglish() {
  return catalogRequest ??= import('./en.json').then(module => {
    catalog = module.default;
  }).catch(error => {
    catalogRequest = undefined;
    throw error;
  });
}

let changeId = 0;
export async function changeLanguage(language: Language) {
  const id = ++changeId;
  if (language === currentLanguage()) return;
  if (language === 'en') {
    // A second switch or navigation while downloading must win over this request.
    const from = location.pathname + location.search + location.hash;
    const active = () => id === changeId && from === location.pathname + location.search + location.hash;
    try { await loadEnglish(); }
    catch (error) { if (active()) throw error; }
    if (!active()) return;
  }
  const scroll: [number,number] = [window.scrollX, window.scrollY];
  languageScroll = {language, position: scroll, hash: location.hash};
  const path = languagePath(location.pathname, language) + location.search + location.hash;
  window.history.replaceState(window.history.state, '', path);
  window.dispatchEvent(new PopStateEvent('popstate', {state:window.history.state}));
  listeners.forEach(listener => listener());
  requestAnimationFrame(() => window.scrollTo(scroll[0], scroll[1]));
}
export function restoreLanguageScroll(language: string) {
  const saved=languageScroll;
  if (!saved || saved.language!==language) return;
  // Wait for React to render the newly read content before restoring its position.
  requestAnimationFrame(() => requestAnimationFrame(() => {
    if (languageScroll!==saved || currentLanguage()!==language) return;
    let target: HTMLElement | null = null;
    try { target=saved.hash ? document.getElementById(decodeURIComponent(saved.hash.slice(1))) : null; } catch { /* Malformed fragment: retain the numeric position. */ }
    if (target) target.scrollIntoView({block:'start'});
    else window.scrollTo(...saved.position);
  }));
}
// A reader's next action takes precedence over a pending language reload.
for (const event of ['pointerdown','wheel','touchstart','keydown']) window.addEventListener(event, () => {languageScroll=null;}, {passive:true});
window.addEventListener('popstate', () => {
  changeId++;
  listeners.forEach(listener => listener());
});
function fragmentPattern(entries: Record<string, string>) {
  const keys = Object.keys(entries).filter(s => /[\u3400-\u9fff]/.test(s)).sort((a,b) => b.length-a.length);
  const escape = (s:string) => s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
  return new RegExp(keys.map(escape).join('|'), 'g');
}
export function english(value:string) {
  if (!catalog || !/[\u3400-\u9fff]/.test(value)) return value;
  if (catalog[value]) return catalog[value];
  const trimmed = value.trim();
  if (catalog[trimmed]) return value.replace(trimmed,catalog[trimmed]);
  const entries = catalog;
  return value.replace(fragments ??= fragmentPattern(entries), match => entries[match]);
}
const confirm = window.confirm.bind(window);
window.confirm = message => confirm(currentLanguage()==='en' ? english(String(message)) : message);
