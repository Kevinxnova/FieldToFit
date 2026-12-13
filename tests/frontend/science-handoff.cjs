/** Render the science handoff with the real export/cache logic and deferred public reads. */
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const {createRequire} = require('node:module');
const frontend = path.resolve(__dirname, '../../frontend');
const fr = createRequire(path.join(frontend, 'package.json'));
const ts = fr('typescript'), React = fr('react'), {act, create} = fr('react-test-renderer');

global.IS_REACT_ACT_ENVIRONMENT = true;
global.window = { location: {origin: 'https://example.org', pathname: '/news/D-02'} };
let lang = 'zh', token = 'private-test-token', writes = [], requests = [], tracked = [], refreshed = 0;
let write = async text => { writes.push(text); };
Object.defineProperty(global, 'navigator', {value: {clipboard: {writeText: text => write(text)}}});
const api = {
  BASE: '/api', readToken: () => token,
  request: url => new Promise((resolve, reject) => requests.push({url, resolve, reject})),
};
const locale = {currentLanguage: () => lang, useLanguage: () => lang};
function load(file, mocks) {
  const src = fs.readFileSync(path.join(frontend, 'src', file), 'utf8');
  const compiled = ts.transpileModule(src, {compilerOptions: {
    module: ts.ModuleKind.CommonJS, jsx: ts.JsxEmit.ReactJSX, target: ts.ScriptTarget.ES2022,
  }}).outputText;
  const mod = {exports: {}};
  new Function('require','module','exports',compiled)(name => mocks[name] || fr(name), mod, mod.exports);
  return mod.exports;
}
const reading = load('api/reading.ts', {'./knowledge': api, '../locale/language': locale});
const {ScienceHandoff} = load('components/workspace/ScienceHandoff.tsx', {
  '../../api/reading': reading, '../../api/knowledge': api, '../../locale/language': locale,
  './Traffic': {trackAction: (...args) => tracked.push(args)},
  './UI': {Icon: () => null, useWorkspace: () => ({pick: (a,b) => lang === 'zh' ? a : b})},
});
const version = 'a'.repeat(64);
const linked = {id: 'D-02', previousId: 'D-01', revision: version, reload: () => refreshed++};
const single = {...linked, id: 'D-01', previousId: ''};
const study = (id, previous_id = '') => ({
  topic: 'ai-science', revision: version,
  items: [{
    id, title: 'Study ' + id, organization: 'OpenAI', summary: 'Summary ' + id, private_note: 'private-test-note',
    checked_at: '2026-12-01', source_published_at: '2026-11-01',
    sources: [{id: 'other', url: 'https://example.org/irrelevant'},
              {id: 'paper', title: 'Paper', url: 'https://example.org/' + id, coverage: 'link_only'}],
    ai_science: {previous_id, source_id: 'paper', locator: 'Figure ' + id, field: 'math', question: 'Q',
      contribution: 'C', method: 'M', verification: 'V', limits: 'Limits ' + id, status: 'Preprint'},
  }],
});
const pair = () => study('D-02', 'D-01');
const first = () => study('D-01');
let renderer, complete = false;
function Detail(props) {
  reading.useReadingRemote(null); // The detail page subscribes to access changes.
  return React.createElement(ScienceHandoff, props);
}
const element = props => React.createElement(Detail, props);
const render = props => act(async () => { renderer.update(element(props)); });
const buttons = () => renderer.root.findAllByType('button');
const manual = () => renderer.root.findAllByType('textarea');
const click = () => act(async () => { buttons()[0].props.onClick(); });
const resolve = data => act(async () => { requests.at(-1).resolve(data); });
const reject = status => act(async () => {
  requests.at(-1).reject(Object.assign(new Error('private-test-error'), {status}));
});
const startPair = async () => {
  const n = requests.length;
  await click();
  assert(buttons()[0].props.disabled);
  await resolve(pair());
  assert.equal(requests.length, n + 2);
};
process.on('beforeExit', () => { if (!complete) process.exitCode = 1; });
(async () => {
  await act(async () => { renderer = create(element(linked)); });
  await startPair();
  await resolve(first());
  assert.equal(writes.length, 1);
  assert(!writes[0].includes('private-test'));
  const payload = JSON.parse(writes[0]);
  assert.equal(payload.mcp, 'https://example.org/api/mcp/curated');
  assert.equal(payload.lang, 'zh');
  assert.equal(payload.revision, version);
  assert.match(payload.task, /前作/);
  assert.deepEqual(payload.studies.map(s => s.id), ['D-02', 'D-01']);
  payload.studies.forEach(({id, evidence, reading, limits}, i) => {
    const query = {topic: 'ai-science', id, revision: version, lang: 'zh'};
    const url = new URL(requests[i].url, window.location.origin);
    assert.equal(url.pathname, '/v1/platform/news');
    assert.deepEqual(Object.fromEntries(url.searchParams), query);
    assert.deepEqual(reading, {tool: 'curated_news', arguments: {...query, response_mode: 'chunk', max_characters: 4000}});
    assert.equal(evidence.url, 'https://example.org/' + id);
    assert.equal(evidence.locator, 'Figure ' + id);
    assert.equal(limits, 'Limits ' + id);
  });
  assert.deepEqual(tracked, [['handoff_copy', 'D-02']]);
  console.log('PASS linked study and predecessor carry the same revision, exact MCP arguments and cited evidence');

  for (const status of [404, 410, 409, 503]) {
    await startPair();
    await reject(status);
    assert.equal(manual().length, 0);
    assert.equal(buttons().length, 2);
    assert(!JSON.stringify(renderer.toJSON()).includes('private-test'));
  }
  await act(async () => buttons()[1].props.onClick());
  assert.equal(refreshed, 1);
  await startPair();
  await resolve({...first(), revision: 'other'});
  await startPair();
  await resolve(study('D-03'));
  await click();
  await resolve(study('D-02')); // The public record no longer has the displayed link.
  assert.equal(buttons().length, 2);
  assert.equal(writes.length, 1);
  console.log('PASS rechecks after cached success reject withdrawals, conflicts, outages and changed relationships');

  await startPair();
  lang = 'en';
  await render(linked);
  await resolve(first());
  await startPair();
  await render({...linked, revision: 'updated'});
  await resolve(first());
  await render(linked);
  await startPair();
  window.location.pathname = '/news/D-01';
  await resolve(first());
  window.location.pathname = '/news/D-02';
  await startPair();
  token = 'private-test-other-reader';
  await resolve(first());
  assert.equal(writes.length, 1);
  assert.equal(manual().length, 0);
  console.log('PASS no stale copy after language, route, revision or identity changes during the second request');

  await render(single);
  write = async () => { throw new Error('denied'); };
  await click();
  await resolve(first());
  const fallback = manual()[0];
  assert(fallback.props.readOnly);
  assert(!fallback.props.value.includes('private-test'));
  const english = JSON.parse(fallback.props.value);
  assert.equal(english.studies.length, 1);
  assert.equal(english.lang, 'en');
  assert.equal(english.studies[0].reading.arguments.lang, 'en');
  assert.match(english.task, /^Explain/);
  assert(!/[\u3400-\u9fff]/.test(fallback.props.value));
  await render(linked);
  assert.equal(manual().length, 0);
  await render(single);
  let late;
  write = () => new Promise((_, reject) => { late = reject; });
  await click();
  await resolve(first());
  await render(linked);
  await act(async () => late(new Error('denied')));
  assert.equal(manual().length, 0);
  assert.equal(tracked.length, 1);
  console.log('PASS English single study, manual recovery, no obsolete fallback or false copy event');

  await startPair();
  await reject(403);
  assert.equal(buttons().length, 2);
  assert.equal(manual().length, 0);
  assert.equal(writes.length, 1);
  await act(async () => renderer.unmount());
  console.log('PASS permission loss during handoff exports nothing');
  complete = true;
})().catch(error => { console.error(error); process.exitCode = 1; });
