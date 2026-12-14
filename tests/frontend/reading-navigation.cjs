/** Exercise real localized routes, section returns and session position storage. */
const assert = require('node:assert/strict'), fs = require('node:fs'), path = require('node:path');
const {createRequire} = require('node:module');
const root = path.resolve(__dirname, '../..'), fr = createRequire(path.join(root, 'frontend/package.json'));
const React = fr('react'), {create, act} = fr('react-test-renderer'), ts = fr('typescript'), rr = fr('react-router');
const h = React.createElement, empty = () => null;
global.IS_REACT_ACT_ENVIRONMENT = true;
global.location = {pathname: '/for-you', search: '', hash: ''};
global.window = Object.assign(new EventTarget(), {
  location, history: {}, confirm: () => false, scrollY: 0,
  scrollTo(_x, y) { this.scrollY = y; },
});
let focused;
global.document = {
  addEventListener() {}, removeEventListener() {},
  getElementById: id => id === 'main-content' ? {querySelectorAll: () => []}
    : id?.startsWith('lookup-result-') ? {focus() {focused = id;}, scrollIntoView() {}} : null,
};
global.requestAnimationFrame = fn => {fn(); return 1;};
global.cancelAnimationFrame = () => {};
const stored = new Map();
global.sessionStorage = {getItem: key => stored.get(key), setItem: (key, value) => stored.set(key, value)};

function load(file, imports = {}) {
  const m = {exports:{}};
  const src = fs.readFileSync(path.join(root, 'frontend/src', file), 'utf8');
  const code = ts.transpileModule(src, {compilerOptions:{
    module:ts.ModuleKind.CommonJS, target:ts.ScriptTarget.ES2022, jsx:ts.JsxEmit.ReactJSX, esModuleInterop:true,
  }}).outputText;
  new Function('require', 'module', 'exports', code)(name => {
    if (name.endsWith('.css')) return {};
    return imports[name] || fr(name);
  }, m, m.exports);
  return m.exports;
}
const language = load('locale/language.ts', {'./en.json': {}});
const position = load('components/workspace/readingPosition.ts');
const sections = load('components/workspace/readingSections.ts');
const {legacyForYouTarget} = load('components/workspace/forYouNavigation.ts');
const router = load('locale/router.tsx', {
  '../components/workspace/readingPosition': position, '../components/workspace/readingSections': sections,
  './language': language, './jsx-runtime': {DisplayText: ({children}) => children},
});
const ui = {useWorkspace: () => ({pick: (zh, en) => language.currentLanguage() === 'en' ? en : zh})};
const search = {PageMetadata: empty, contentPath: id => language.languagePath('/news/' + id)};
const {ScienceList, ScienceDetail} = load('components/workspace/ScienceResearch.tsx', {
  '@fieldtofit/locale/router': router, '../../search': search, './UI': ui, './ScienceHandoff': {ScienceHandoff: empty},
});
const items = [
  {id: 'D-01', title: 'Study', organization: 'Google DeepMind', sources: [], ai_science: {field: 'math', previous_id: 'D-02'}},
  {id: 'D-02', title: 'Previous study', organization: 'OpenAI', sources: [], ai_science: {field: 'physics'}},
];
const pageImports = {
  '@fieldtofit/locale/router': router, '../search': search,
  '../components/workspace/readingSections': sections, '../components/workspace/readingPosition': position,
  '../components/workspace/UI': ui, '../components/workspace/SiteVisits': {VisitReady: empty},
  '../components/workspace/ContinuousWatch': {ContinuousWatch: empty},
  '../api/reading': {
    useReadingRemote: url => ({data: {items: items.filter(i => url.endsWith('=' + i.id))}}),
    useHomeReading: (_q, _type, section) => ({data: section === 'ai-science' ? {news: {items}} : null}),
  },
};
const {JournalReading} = load('pages/DailyJournal.tsx', {
  ...pageImports, '../api/knowledge': {},
  '../components/workspace/UI': {useWorkspace: () => ({...ui.useWorkspace(), zh: language.currentLanguage() === 'zh'})},
});
const {PublishedDetail} = load('pages/PublishedDetail.tsx', {
  ...pageImports, '../components/workspace/TechnicalMaps': {RelatedMaps: empty},
  '../components/workspace/NewsReading': {NewsReading: ({data}) => h(ScienceDetail, {item: data.items[0]})},
});
const {ForYouSection} = load('pages/ForYouSection.tsx', {
  ...pageImports, '../components/workspace/ScienceResearch': {ScienceList}, './ForYouHome': {ReadingLoadState: empty},
  '../components/workspace/NewsIndex': {}, '../components/workspace/ModelLandscape': {},
  '../components/workspace/CodexProgress': {}, '../components/workspace/ProfileNewsOverview': {},
  '../components/workspace/CompanyUpdates': {},
});
const hits = [
  ['D-01', 'news', '/for-you#news-d-01'],
  ['CW-M01', 'watch', '/for-you#watch-cw-m01'],
  ['source-1', 'library', '/for-you?object=source-1&revision=3'],
].map(([id,scope,web_url]) => ({
  id, scope, name: id, web_url, types: [], snippets: [], match_reasons: [], sources: [], coverage: {},
  bundle_ref: {id, revision: '3'},
}));
const {UnifiedLookup} = load('components/workspace/UnifiedLookup.tsx', {
  '@fieldtofit/locale/router': router, './readingPosition': position, './UI': {...ui, Icon: empty},
  './ContentMaterials': {ContentMaterials: empty}, './MaterialPackage': {MaterialPackage: empty},
  './PublicMaintenance': {PublicMaintenance: empty},
  '../../api/knowledge': {useRemote: path => ({
    data: path ? {items: hits, total: hits.length, coverage: {}} : null, dataPath: path,
  })},
});
const platform = load('pages/Platform.tsx', {
  ...pageImports, '../../package.json': {},
  '../components/workspace/PublicationHistory': {}, '../components/workspace/SourceStatus': {},
  '../components/workspace/MaterialPackage': {}, '../api/knowledge': {useRemote: () => ({loading: true})},
});
const {ForYou} = load('pages/ForYou.tsx', {
  '@fieldtofit/locale/router': router, './ForYouHome': {ForYouHome: Home}, './Platform': platform,
});
let updates;
const {ReadingSession} = load('components/workspace/ReadingSession.tsx', {
  '@fieldtofit/locale/router': router, './readingPosition': position, './readingSections': sections, './UI': ui,
  '../../api/reading': {useReadingUpdates: (active, list) => {updates = {active, list}; return {};}},
});
let homeNavigation;
function Home() {
  homeNavigation = router.useNavigationType();
  const current = router.useLocation();
  const target = legacyForYouTarget(current.search, current.hash);
  if (target) return h(router.Navigate, {to: target, replace: true, state: current.state});
  if (new URLSearchParams(current.search).has('lookup')) return h(UnifiedLookup, {home: true});
  return h(router.Link, {to: '/news/D-01'}, 'Read');
}
function Section({name}) {
  return h(React.Fragment, null, h(ForYouSection, {section: name}),
    name === 'news' && h(router.Link, {to: '/for-you/codex'}, 'Codex'),
    name !== 'ai-science' && h(router.Link, {to: '/news/D-01'}, 'Read'));
}
function App() {
  Object.assign(location, rr.useLocation());
  return h(React.Fragment, null, h(ReadingSession), h(router.Routes, null,
    h(rr.Route, {path: '/for-you', element: h(ForYou)}),
    h(rr.Route, {path: '/for-your-ai', element: h(UnifiedLookup)}),
    ...sections.readingSectionNames.map(name => h(rr.Route, {
      key: name, path: sections.readingSections[name].path, element: h(Section, {name}),
    })),
    h(rr.Route, {path: '/news/:id', element: h(PublishedDetail, {kind: 'news'})}),
    h(rr.Route, {path: '/watch/:id', element: h(PublishedDetail, {kind: 'watch'})})));
}
let renderer;
async function mount(source) {
  stored.clear();
  await act(async () => {renderer = create(h(rr.MemoryRouter, {initialEntries: [source]}, h(App)));});
}
const close = () => act(async () => renderer.unmount());
const url = () => location.pathname + location.search + location.hash;
async function click(href, id) {
  const link = renderer.root.findAllByType('a').find(node => node.props.href === href && (!id || node.props.id === id));
  assert(link, 'expected a link to ' + href + ' from ' + url());
  await act(async () => link.props.onClick({
    button: 0, defaultPrevented: false, currentTarget: {getAttribute: () => null},
    preventDefault() { this.defaultPrevented = true; },
  }));
}

async function checkDailySections(prefix) {
  location.pathname = prefix + '/for-you/daily';
  const market = {id: 'hk', currency: 'HKD', rows: []};
  for (const [layout, markets] of [[4, []], [3, []], [2, []], [undefined, []], [4, [market]], [2, [market]]]) {
    const section = layout ? 'business' : 'policy';
    const title = prefix ? 'Closing story' : '末栏故事';
    const issue = {
      layout_version: layout, markets, products: [], section_notes: {}, pdf: {}, date: '2026-12-14',
      cutoff_at: '2026-12-14T08:00:00+08:00', publication: {revision: 1, history: []},
      sources: [{id: 's', title: 'Source', url: 'https://example.org/s'}],
      stories: [{section, title, id: 'last', summary: 'Summary', analysis: 'Analysis',
        source_ids: ['s'], highlight: true, highlight_title: 'Lead'}],
    };
    await act(async () => {renderer = create(h(JournalReading, {issue}));});
    const index = renderer.root.findByProps({className: 'dj-index'}).findAllByType('a');
    const ids = renderer.root.findAllByType('section').map(n => n.props.id);
    assert.deepEqual(ids, index.map(n => n.props.href.slice(1)), 'every daily index link must reach its section');
    assert.equal(ids.includes('daily-markets'), !!markets.length);
    const last = renderer.root.findByProps({id: 'daily-' + section});
    assert.equal(last.findByType('h2').children[0], layout ? (prefix ? 'Business' : '商业动态') : (prefix ? 'Policy' : '监管政策'));
    const link = renderer.root.findByProps({className: 'dj-highlights'}).findByType('h3').findByType('a');
    const story = last.findByProps({id: link.props.href.slice(1)});
    assert.equal(story.findByType('h3').children[0], title);
    assert.equal(story.findByType('a').props.href, issue.sources[0].url);
    if (markets.length && layout === 2) assert(renderer.root.findByProps({className: 'dj-market-tabs'}).findByType('button').props['aria-pressed']);
    await close();
  }
}

(async () => {
  const filters = {
    openai: '?month=2026-11&topic_q=API', anthropic: '?product=claude-code&topic_page=2',
    news: '?news_range=all&news_page=2#news-releases', codex: '?codex_date=2026-10-14#codex-day-2026-10-14',
    'ai-science': '?field=math&org=Google+DeepMind', 'hot-cards': '?news_q=Codex&news_page=2',
    watch: '?q=Docker&type=tool#watch-group-tool', models: '?chart=arena&company=OpenAI&company=Google',
  };
  assert.deepEqual([...sections.readingSectionNames].sort(), Object.keys(filters).sort());
  for (const prefix of ['', '/en']) {
    await checkDailySections(prefix);
    for (const [name, filter] of Object.entries(filters)) {
      const base = prefix + '/for-you/' + name;
      await mount(name === 'ai-science' ? base : base + filter);
      if (name === 'ai-science') {
        for (const [i, value] of ['math', 'Google DeepMind'].entries()) {
          await act(async () => renderer.root.findAllByType('select')[i].props.onChange({target: {value}}));
        }
        assert.equal(renderer.root.findAllByType('li').length, 1);
      }
      const source = base + filter;
      assert.equal(url(), source);
      assert.deepEqual(updates, {active: true, list: true});
      window.scrollY = 876;
      await click(prefix + '/news/D-01');
      assert.equal(location.state.readingReturn.url, source);
      assert.equal(location.state.readingReturn.id, undefined);
      assert.equal(window.scrollY, 0);
      if (name === 'ai-science') {
        await click(prefix + '/news/D-02');
        assert.equal(location.state.readingReturn.url, source);
      }
      await click(source);
      assert.equal(url(), source);
      assert.equal(location.state.restoreReading, true);
      assert.equal(window.scrollY, 876);
      if (name === 'ai-science') {
        assert.deepEqual(renderer.root.findAllByType('select').map(n => n.props.value), ['math', 'Google DeepMind']);
      }
      await close();
    }
    for (const filter of ['?anthropic_show=10', '?lookup=GPT&lookup_scope=news#ai-lookup']) {
      const source = prefix + '/for-you' + filter;
      await mount(source);
      await click(prefix + (filter.includes('lookup') ? '/for-you#news-d-01' : '/news/D-01'));
      assert.equal(url(), prefix + '/news/D-01');
      await click(source);
      assert.equal(url(), source);
      await close();
    }
    for (const home of [true, false]) {
      const base = prefix + (home ? '/for-you' : '/for-your-ai');
      const search = '?lookup=GPT&lookup_scope=all&lookup_type=research&lookup_cursor=page-2';
      const source = base + search + '&keep=yes' + (home ? '#ai-lookup' : '#ai-materials');
      await mount(source);
      if (!home) assert.deepEqual(updates, {active: false, list: false});
      for (const hit of hits) {
        const id = 'lookup-result-' + (hit.scope === 'watch' ? 'open-' : 'title-') + hit.id;
        window.scrollY = 1234;
        focused = null;
        await click(prefix + hit.web_url, id);
        assert.equal(location.state.readingReturn.url, source);
        if (hit.scope === 'library') {
          await act(async () => renderer.root.findByType('button').props.onClick());
        } else {
          await click(source);
        }
        assert.equal(url(), source);
        assert.equal(window.scrollY, 1234);
        assert.equal(focused, id);
      }
      if (home) {
        const next = renderer.root.findAllByType('a').find(n => n.props.className === 'lookup-continue');
        assert.equal(next.props.href, prefix + '/for-your-ai' + search + '#ai-materials');
      }
      const clear = renderer.root.findAllByType('button').find(n => n.props.children === (prefix ? 'Clear search' : '清除搜索'));
      assert(clear);
      await act(async () => clear.props.onClick());
      assert.equal(url(), base + '?keep=yes' + (home ? '' : '#ai-materials'));
      assert.equal(renderer.root.findAllByType('article').length, 0);
      if (!home) assert.equal(renderer.root.findByType('input').props.value, '');
      await close();
    }
    for (const path of ['/for-you/codex', '/for-you#news-codex-28-days', '/for-you?codex_date=2026-10-14#codex-day-2026-10-14', '/for-you/news']) {
      await mount(prefix + path);
      if (path === '/for-you/news') await click(prefix + '/for-you/codex');
      assert.equal(location.pathname, prefix + '/for-you/codex');
      await click(prefix + '/for-you#historical-topics');
      assert.equal(url(), prefix + '/for-you#historical-topics');
      assert.equal(homeNavigation, 'PUSH'); // an explicit anchor visit must not be treated as Back
      await close();
    }
  }
  assert.equal(sections.isReadingList('/for-you/ai-science/other'), false);
  assert.equal(sections.isReadingList('/for-you/daily'), false);
  assert.equal(sections.isReadingList('/for-you/evolution'), false);
  assert.equal(sections.isReadingList('https://example.com/for-you'), false);
  assert.equal(sections.isReadingReturn('/for-your-ai#ai-materials'), false);
  assert.equal(sections.isReadingReturn('/for-your-ai/other?lookup=abc'), false);
  assert.equal(sections.isReadingReturn('https://example.com/for-your-ai?lookup=abc'), false);
  console.log('PASS zh/en: daily index, last story and source survive missing market data, with legacy and populated issues');
  console.log('PASS zh/en: both search surfaces keep query, page, scroll and focus through news, profiles and library details, then clear in place');
  console.log('PASS zh/en: eight section returns, filters and scroll, prior study, lookup and Codex legacy links');
})().catch(error => { console.error(error); process.exitCode = 1; });
