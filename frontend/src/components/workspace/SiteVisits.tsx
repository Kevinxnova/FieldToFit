import { createContext, useContext, useEffect, useRef, useState, type ReactNode } from 'react';
import { useLocation } from '@fieldtofit/locale/router';
import { TrafficReady } from './Traffic';
import { BASE, request } from '../../api/knowledge';
import { useWorkspace } from './UI';
import './site-visits.css';

const SESSION_MS = 30 * 60 * 1000;
const ID_KEY = 'fieldtofit-visit-session';
const OPT_OUT = 'fieldtofit-visits-opt-out';
const ADMIN_OUT = 'fieldtofit-visits-admin';
const CHANGE = 'fieldtofit-visits-preference';
const UPDATED = 'fieldtofit-visits-updated';
type Total = { total: number; started_at: string | null; updated_at: string | null; status: 'active' | 'paused'; collection_enabled: boolean; collection_origin: string };
type VisitConfig = {enabled: boolean; origin: string; consent_required: boolean; collection_enabled?: boolean};
const VisitConfigContext = createContext<VisitConfig | null>(null);
const privatePage = /^\/(admin|account|tasks|compare|collection|feedback|legacy)(\/|$)/;

/** Both the ready signal and footer consume the same current-page policy. */
export function VisitConfigProvider({ children }: { children: ReactNode }) {
  const { pathname } = useLocation();
  const [policy, setPolicy] = useState<{ pathname: string; config: VisitConfig } | null>(null);
  useEffect(() => {
    setPolicy(null);
    if (privatePage.test(pathname)) return;
    const abort = new AbortController();
    // A synchronous unmount (including development StrictMode) needs no request.
    queueMicrotask(async () => {
      if (abort.signal.aborted) return;
      try {
        const config = await request<VisitConfig>('/analytics/config', {signal: abort.signal, cache: 'no-store'});
        if (!abort.signal.aborted) setPolicy({ pathname, config });
      } catch { /* No policy means no collection. */ }
    });
    return () => abort.abort();
  }, [pathname]);
  return <VisitConfigContext.Provider value={policy?.pathname === pathname ? policy.config : null}>{children}</VisitConfigContext.Provider>;
}

function privateBrowser() {
  try {
    return navigator.doNotTrack === '1' || (navigator as Navigator & { globalPrivacyControl?: boolean }).globalPrivacyControl === true
      || navigator.webdriver || !!sessionStorage.getItem('fieldtofit-admin-password')
      || localStorage.getItem(OPT_OUT) === '1' || localStorage.getItem(ADMIN_OUT) === '1';
  } catch { return true; }
}

export function excludeAdminVisits() {
  try { localStorage.setItem(ADMIN_OUT, '1'); localStorage.removeItem(ID_KEY); localStorage.removeItem("fieldtofit-traffic-browser"); } catch { /* unavailable storage is already excluded */ }
  window.dispatchEvent(new Event(CHANGE));
}

async function timedFetch(url: string, options: RequestInit, signal: AbortSignal) {
  const child = new AbortController();
  const cancel = () => child.abort();
  signal.addEventListener('abort', cancel, { once: true });
  if (signal.aborted) child.abort();
  const timer = window.setTimeout(cancel, 8000);
  try { return await fetch(url, { ...options, signal: child.signal }); }
  finally { clearTimeout(timer); signal.removeEventListener('abort', cancel); }
}

async function readTotal(signal: AbortSignal): Promise<Total> {
  const response = await timedFetch(BASE + '/analytics/total', { credentials: 'same-origin', cache: 'no-store' }, signal);
  if (!response.ok) throw new Error('unavailable');
  const data = await response.json();
  if (!Number.isSafeInteger(data.total) || data.total < 0 || !['active', 'paused'].includes(data.status)) throw new Error('invalid total');
  return data;
}

async function browserSession(): Promise<string | null> {
  // Web Locks serializes first visits in simultaneous tabs. Without a shared lock
  // or usable storage, exclude collection rather than invent another visitor.
  if (!navigator.locks || !crypto.randomUUID) return null;
  return navigator.locks.request('fieldtofit-visit-session', () => {
    if (privateBrowser()) return null;
    try {
      const at = Date.now();
      const stored = JSON.parse(localStorage.getItem(ID_KEY) || 'null');
      const id = stored && typeof stored.id === 'string' && stored.expires > at ? stored.id : crypto.randomUUID();
      localStorage.setItem(ID_KEY, JSON.stringify({ id, expires: at + SESSION_MS }));
      return id;
    } catch { return null; }
  });
}

/** Mount only when a public page's main content has actually loaded. */
export function VisitReady({ ready = true }: { ready?: boolean }) {
  const config = useContext(VisitConfigContext);
  if (!config) return null;
  if (config.enabled) return <TrafficReady ready={ready} config={config}/>;
  return config.collection_enabled === false ? null : <LegacyVisitReady ready={ready} config={config}/>;
}
function LegacyVisitReady({ ready, config }: { ready: boolean; config: VisitConfig }) {
  const location = useLocation();
  const last = useRef(0);
  useEffect(() => {
    if (!ready) return;
    const abort = new AbortController();
    let busy = false;
    let eventId = crypto.randomUUID?.();
    last.current = 0;
    const send = async () => {
      if (busy || document.visibilityState !== 'visible' || privateBrowser() || !eventId || abort.signal.aborted) return;
      if (last.current && Date.now() - last.current < SESSION_MS) return;
      busy = true;
      try {
        if (config.origin !== window.location.origin || new URL(BASE, window.location.origin).origin !== window.location.origin) return;
        // Old servers exposed legacy eligibility only on the total endpoint.
        if (config.collection_enabled === undefined) {
          const legacy = await readTotal(abort.signal);
          if (!legacy.collection_enabled || legacy.collection_origin !== window.location.origin) return;
        }
        const browserId = await browserSession();
        if (!browserId || abort.signal.aborted || privateBrowser()) return;
        if (last.current) eventId = crypto.randomUUID();
        const body = JSON.stringify({ browser_id: browserId, event_id: eventId, path: location.pathname });
        for (let attempt = 0; attempt < 3; attempt++) {
          if (abort.signal.aborted || privateBrowser() || document.visibilityState !== 'visible') return;
          try {
            const response = await timedFetch(BASE + '/analytics/visit', {
              method: 'POST', headers: { 'Content-Type': 'application/json' }, body,
              credentials: 'same-origin',
            }, abort.signal);
            if (response.ok) {
              last.current = Date.now();
              window.dispatchEvent(new Event(UPDATED));
              return;
            }
            if (response.status < 500) return;
          } catch { if (abort.signal.aborted) return; }
          if (attempt < 2) await new Promise<void>(resolve => {
            const done = () => { clearTimeout(timer); abort.signal.removeEventListener('abort', done); resolve(); };
            const timer = window.setTimeout(done, 500 * (attempt + 1));
            abort.signal.addEventListener('abort', done, { once: true });
          });
        }
      } catch { /* Collection must never prevent reading. */ }
      finally { busy = false; }
    };
    const preference = () => { if (privateBrowser()) abort.abort(); else void send(); };
    void send();
    document.addEventListener('visibilitychange', send);
    window.addEventListener('pageshow', send);
    window.addEventListener(CHANGE, preference);
    window.addEventListener('storage', preference);
    return () => {
      abort.abort();
      document.removeEventListener('visibilitychange', send);
      window.removeEventListener('pageshow', send);
      window.removeEventListener(CHANGE, preference);
      window.removeEventListener('storage', preference);
    };
  }, [ready, config, location.key, location.pathname]);
  return null;
}

export function SiteVisits() {
  const { pick, zh } = useWorkspace();
  const detailsConfig = useContext(VisitConfigContext);
  const footer = useRef<HTMLDivElement>(null);
  const location = useLocation();
  const [data, setData] = useState<Total | null>(null);
  const [failed, setFailed] = useState(false);
  const [excluded, setExcluded] = useState(privateBrowser);
  const [preferenceFailed, setPreferenceFailed] = useState(false);
  const hidden = privatePage.test(location.pathname);
  useEffect(() => {
    if (hidden || !footer.current) return;
    const abort = new AbortController();
    let requestNumber = 0;
    let nearFooter = false;
    const load = async () => {
      if (!nearFooter || abort.signal.aborted || document.visibilityState !== 'visible') return;
      const number = ++requestNumber;
      try {
        const next = await readTotal(abort.signal);
        if (!abort.signal.aborted && number === requestNumber) { setData(next); setFailed(false); }
      } catch { if (!abort.signal.aborted && number === requestNumber) setFailed(true); }
    };
    const changed = () => setExcluded(privateBrowser());
    changed();
    const observer = typeof IntersectionObserver === 'undefined' ? null : new IntersectionObserver(entries => {
      nearFooter = entries[entries.length - 1].isIntersecting;
      if (nearFooter) void load();
    }, {rootMargin: '300px 0px'});
    if (observer) observer.observe(footer.current);
    else { nearFooter = true; void load(); }
    const timer = window.setInterval(load, 60_000);
    window.addEventListener(UPDATED, load);
    window.addEventListener(CHANGE, changed);
    window.addEventListener('storage', changed);
    document.addEventListener('visibilitychange', load);
    return () => { observer?.disconnect(); abort.abort(); clearInterval(timer); window.removeEventListener(UPDATED, load); window.removeEventListener(CHANGE, changed); window.removeEventListener('storage', changed); document.removeEventListener('visibilitychange', load); };
  }, [hidden, location.pathname]);
  if (hidden) return null;
  const toggle = () => {
    try {
      localStorage.removeItem(ID_KEY); localStorage.removeItem("fieldtofit-traffic-browser");
      if (excluded) { localStorage.removeItem(OPT_OUT); localStorage.removeItem(ADMIN_OUT); }
      else localStorage.setItem(OPT_OUT, '1');
      if(excluded)localStorage.setItem('fieldtofit-analytics-consent','1');else localStorage.removeItem('fieldtofit-analytics-consent');
      setPreferenceFailed(false);
      window.dispatchEvent(new Event(CHANGE));
    } catch { setPreferenceFailed(true); }
  };
  const since = data?.started_at ? new Intl.DateTimeFormat('en-CA', { timeZone: 'Asia/Shanghai', year: 'numeric', month: '2-digit', day: '2-digit' }).format(new Date(data.started_at)) : null;
  return <div className="site-visits" ref={footer}>
    <p className="site-visits-count" aria-live="polite">{failed ? pick('访问统计暂不可用', 'Visit statistics temporarily unavailable') : pick('全站累计访问：', 'Total site visits: ') + (data ? data.total.toLocaleString(zh ? 'zh-CN' : 'en-US') : '—') + pick(' 次', '')}</p>
    {!failed && data && <small>{since ? pick(`自 ${since} 起统计`, `Counted since ${since}`) : pick('尚未开始统计', 'Counting has not started')}{data.status === 'paused' && since ? pick(' · 统计已暂停', ' · Collection paused') : ''}</small>}
    <details className="site-visits-details"><summary>{pick('统计说明与设置', 'About this count & preferences')}</summary>
      <p>{pick('按浏览器访问会话估算；30 分钟内刷新、换页和多标签页不重复计数。仅记录正式站公开页面，排除已知机器人、管理和测试访问；未参与统计的访问及无法识别的机器人会造成误差。数字可能稍有延迟，不代表独立人数。', 'Estimated browser visits: refreshes, navigation and tabs within 30 minutes share one visit. Counts public pages on the main site, excluding known bots, administration and tests. Opt-outs and unidentified bots affect accuracy. Updates may be delayed; this is not a unique-person count.')}</p>
      <p>{pick('使用第一方随机标识估算浏览、来源与复访；不保存完整 IP、搜索词或输入内容。启用详细分析时，标识和规范页面事件最多保留 90 天，无标识日汇总保留 13 个月，累计次数长期保留。退出后清除本地标识并停止发送；已计入的聚合数不回撤。尊重浏览器隐私信号；存储不可用仅计无标识浏览。', 'First-party random identifiers estimate page views, sources and return visits. No full IP, search terms or input content is stored. Detailed records expire after 90 days; anonymous daily aggregates after 13 months. Opting out clears the local identifier and stops collection. Privacy signals are respected; unavailable storage allows only anonymous page counts.')}</p>
      <p>{excluded ? pick('此浏览器当前不参与统计。', 'This browser is currently excluded.') : pick('此浏览器可参与访问统计。', 'This browser can participate in visit counting.')}</p>
      <button type="button" className="text-button" onClick={toggle}>{excluded ? pick('允许此浏览器参与', 'Allow this browser') : pick('此浏览器不参与统计', 'Exclude this browser')}</button>
      {detailsConfig?.consent_required&&<button type="button" className="text-button" onClick={()=>{try{localStorage.setItem('fieldtofit-analytics-consent','1');localStorage.removeItem(OPT_OUT);window.dispatchEvent(new Event(CHANGE));setPreferenceFailed(false);}catch{setPreferenceFailed(true);}}}>{pick('同意详细统计','Consent to detailed analytics')}</button>}
      {preferenceFailed && <p role="status">{pick('浏览器无法保存设置；当前不参与统计。', 'Preferences cannot be saved; this browser is excluded.')}</p>}
      {excluded && <small>{pick('浏览器隐私信号或管理身份仍会优先排除；允许后下次打开页面生效。', 'Privacy signals and admin status still take priority; allowing applies on the next page visit.')}</small>}
    </details>
  </div>;
}
