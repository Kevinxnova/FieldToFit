// These views share the public reading endpoint and the same session behavior.
// Daily issues and the evolution atlas retain their own route trees.
type Section = { title: [string, string]; anchor: string };
const metadata = {
  news: { title: ['近期动态', 'Recent developments'], anchor: 'recent-news' },
  'hot-cards': { title: ['热点信息卡', 'Information cards'], anchor: 'hot-information-cards' },
  // The original #news-codex-28-days deep link opens the archive itself.
  codex: { title: ['Codex 28天进化日志', 'Codex: 28 Days of Progress'], anchor: 'historical-topics' },
  models: { title: ['模型能力与价格', 'Model capability & pricing'], anchor: 'model-landscape' },
  watch: { title: ['持续关注', 'Ongoing watch'], anchor: 'resource-dossiers' },
  openai: { title: ['OpenAI 更新', 'OpenAI updates'], anchor: 'openai-updates' },
  anthropic: { title: ['Anthropic 更新', 'Anthropic updates'], anchor: 'anthropic-updates' },
  'ai-science': { title: ['AI科学研究', 'AI science research'], anchor: 'ai-science' },
} satisfies Record<string, Section>;

export type ReadingSectionName = keyof typeof metadata;
export const readingSectionNames = Object.keys(metadata) as ReadingSectionName[];
export const readingSections = Object.fromEntries(
  readingSectionNames.map(name => [name, { ...metadata[name], path: '/for-you/' + name }]),
) as Record<ReadingSectionName, Section & { path: string }>;

const paths = new Set(readingSectionNames.map(name => readingSections[name].path));
const pathname = (url: string) => url.split(/[?#]/, 1)[0].replace(/^\/en(?=\/)/, '').replace(/\/$/, '');

export function isReadingHome(url: unknown) {
  return typeof url === 'string' && pathname(url) === '/for-you';
}

export function isReadingList(url: unknown): url is string {
  if (typeof url !== 'string') return false;
  const path = pathname(url);
  return path === '/for-you' || paths.has(path);
}

// A search on For your AI can open the same published details as the home
// search, but the AI workbench itself does not poll the reading endpoint.
export function isLookupReturn(url: unknown): url is string {
  if (typeof url !== 'string' || !['/for-you', '/for-your-ai'].includes(pathname(url))) return false;
  const query = new URLSearchParams(url.split('#', 1)[0].split('?')[1]);
  return !!query.get('lookup')?.trim() && !query.has('object');
}

export function isReadingReturn(url: unknown): url is string {
  return isReadingList(url) || isLookupReturn(url);
}

export function isReadingDestination(url: string) {
  const path = pathname(url);
  if (path === '/for-you') {
    // Lookup results may still use the original detail anchors or library URLs.
    return /#(?:news-d-\d+|watch-cw-[matsh]\d+)$/i.test(url)
      || new URLSearchParams(url.split('#', 1)[0].split('?')[1]).has('object');
  }
  return paths.has(path) || /^\/(?:news\/|watch\/|maps(?:\/|$)|for-you\/(?:daily|evolution)(?:\/|$))/.test(path);
}
