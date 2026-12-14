// Render the real editor, review and preview lifecycle. Transport and expensive public readers are isolated.
const assert = require('node:assert/strict');
const fs = require('node:fs'),
  path = require('node:path');
const { createRequire } = require('node:module');
const frontend = path.resolve(__dirname, '../../frontend');
const fr = createRequire(path.join(frontend, 'package.json'));
const React = fr('react'),
  { create, act } = fr('react-test-renderer'),
  ts = fr('typescript');
global.IS_REACT_ACT_ENVIRONMENT = true;
global.window = Object.assign(new EventTarget(), { confirm: () => true });
const empty = () => null;
const modules = {
  './UI': { useWorkspace: () => ({ pick: (zh, en) => (english ? en : zh) }) },
  '../../locale/language': {
    currentLanguage: () => (english ? 'en' : 'zh'),
    LanguageContext: React.createContext('zh'),
  },
  './NewsIndex': { newsCategories: {} },
  './editorial-scope.css': {},
};
for (const name of [
  'NewsReading',
  'ContinuousWatch',
  'ModelLandscape',
  'TechnicalMapEditor',
  'CodexTopicEditor',
  'SourceReadingEditor',
  'MaterialEditor',
  'HotCardEditor',
]) {
  modules['./' + name] = { [name]: empty };
}
function load(name) {
  const file = path.join(frontend, 'src/components/workspace', name + '.tsx'),
    module = { exports: {} };
  const js = ts.transpileModule(fs.readFileSync(file, 'utf8'), {
    compilerOptions: {
      module: ts.ModuleKind.CommonJS,
      target: ts.ScriptTarget.ES2022,
      jsx: ts.JsxEmit.ReactJSX,
      esModuleInterop: true,
    },
  }).outputText;
  new Function('require', 'module', 'exports', js)((id) => modules[id] || fr(id), module, module.exports);
  modules['./' + name] = module.exports;
  return module.exports;
}

const example = {
  id: 'D-05',
  title: 'Article',
  technical_map: { slug: 'graph', reports: [{ source_id: 'A', version: 'v3' }] },
  hot_card: { headline: 'Original' },
  related: [
    { id: 'CW-T03', name: 'Tool' },
    { id: 'D-09', name: 'Event' },
  ],
  ai_science: { previous_id: 'D-04' },
};
const initial = {
  kind: 'news',
  id: example.id,
  draft: example,
  published: example,
  draft_version: 5,
  state: 'published',
  source_materials: [],
  history: [{ seq: 2, action: 'publish', reason: 'private' }],
  has_changes: false,
  materials_fingerprint: 'src',
  english: { state: 'reviewed', fields: { 原文: 'Source' }, source_hash: 'hash', missing: [] },
};
const second = { ...initial, id: 'D-04', draft: { id: 'D-04', title: 'Previous' }, published: null };
let current = initial,
  english = false,
  dirty = false,
  unauthorized = 0,
  reloads = 0,
  renderer,
  opened;
const calls = [];
const project = (item) => ({ items: [{ id: item.id, title: item.draft.title }] });
const ready = (item) => ({
  draft_version: item.draft_version,
  ready: true,
  review_token: 'token-' + item.id,
  preview: project(item),
  preview_en: project(item),
});
const send = async (url, body, method, admin) => {
  calls.push({ url, body, method, admin });
  return respond(url, body);
};
let respond = () => ready(current);
modules['../../api/knowledge'] = {
  useRemote: (url, admin) => {
    assert.equal(admin, true);
    assert(url.endsWith('/' + current.id));
    return {
      data: current,
      loading: false,
      error: '',
      reload: () => {
        reloads++;
      },
    };
  },
  send,
};
const shared = load('editorialShared');
const downloads = [];
shared.download = (data, name) => downloads.push({ data, name });
const { changedFields, editorialLinks, rotationText } = load('EditorialScope');
const { matchesPreview } = load('EditorialPreview');
load('EditorialFields');
load('EditorialSources');
load('EnglishReview');
const { ContentEditor, verificationReceipt } = load('ContentEditor');
const props = {
  onDirty: (value) => (dirty = value),
  onUnauthorized: () => unauthorized++,
  close: empty,
  open: (kind, id) => (opened = [kind, id]),
};
async function show(item) {
  current = item;
  const node = React.createElement(ContentEditor, { ...props, kind: item.kind, id: item.id });
  await act(async () => {
    if (renderer) renderer.update(node);
    else renderer = create(node);
  });
}
function text(node) {
  return typeof node === 'string' ? node : node.children.map(text).join('');
}
const byClass = (className) => renderer.root.findAllByProps({ className });
const input = (label) => renderer.root.findByProps({ 'aria-label': label });
const button = (label) => {
  const match = renderer.root.findAllByType('button').find((node) => text(node) === label);
  assert(match, 'Missing button ' + label);
  return match;
};
const click = async (label) => {
  const b = button(label);
  assert(!b.props.disabled, 'Disabled button ' + label);
  await act(async () => {
    await b.props.onClick();
  });
};
const edit = async (node, value) =>
  act(async () => {
    node.props.onChange({ target: { value, checked: value } });
  });
const preview = () => byClass('management-preview')[0];
const publish = () => button('发布到网站');
const reason = () => byClass('management-publication')[0].findByType('textarea');
const confirm = () => preview().findByType('input');
async function prepare() {
  await click('生成双端预览');
  assert(preview());
  assert(!confirm().props.checked);
  assert(publish().props.disabled);
  await edit(confirm(), true);
  await edit(reason(), 'internal reason');
  assert(!publish().props.disabled);
}
(async () => {
  const next = {
    ...example,
    hot_card: { headline: 'Edited' },
    related: [{ id: 'CW-A01', name: 'Agent' }, { id: '../admin' }],
  };
  assert.deepEqual(changedFields(example, next), ['hot_card', 'related']);
  assert.deepEqual(changedFields({ a: { x: 2, y: 1 } }, { a: { y: 1, x: 2 } }), []);
  assert.deepEqual(
    editorialLinks(initial, next, null).map((x) => [x.id, x.state]),
    [
      ['CW-A01', 'added'],
      ['D-04', 'linked'],
      ['CW-T03', 'removed'],
      ['D-09', 'removed'],
    ],
  );
  assert.deepEqual(
    editorialLinks(
      { ...initial, kind: 'watch', id: 'CW-M01', published: {} },
      {},
      { items: [{ events: [{ id: 'D-02', title: 'News' }] }] },
    ).map((x) => x.id),
    ['D-02'],
  );
  const watch = { ...initial, kind: 'watch', id: 'CW-M03', published: {} };
  const linkedNews = [{ id: 'D-343', title: 'Article' }];
  assert.deepEqual(
    editorialLinks(watch, {}, { items: [{}] }, linkedNews).map((x) => x.id),
    ['D-343'],
  );
  assert.deepEqual(
    editorialLinks(watch, {}, { items: [{ events: [{ id: 'D-02' }, ...linkedNews] }] }, linkedNews).map(
      (x) => x.id,
    ),
    ['D-02', 'D-343'],
  );
  const rotation = rotationText(
    {
      changed: true,
      entered: [{ id: 'D-05' }],
      left: [{ id: 'D-10' }],
      index_only: [{ id: 'D-10' }],
      after: [{ id: 'D-05' }],
    },
    (_, en) => en,
  );
  assert.match(rotation, /D-05.*D-10/);
  assert(matchesPreview(ready(initial), initial));
  assert(!matchesPreview({ ...ready(initial), preview_en: project(second) }, initial));
  assert(!matchesPreview({ ...ready(initial), review_token: '' }, initial));
  assert(!matchesPreview({ ...ready(initial), draft_version: 6 }, initial));
  assert(
    matchesPreview(
      { ...ready(initial), preview: { sources: [] }, preview_en: { sources: [] } },
      { ...initial, kind: 'charts' },
    ),
  );

  await show(initial);
  const scope = text(byClass('editorial-scope')[0]);
  for (const value of ['graph', 'A v3', 'Original', 'CW-T03', 'D-04']) assert(scope.includes(value));
  await click('CW-T03 · Tool');
  assert.deepEqual(opened, ['watch', 'CW-T03']);
  await prepare();
  const locale = modules['../../locale/language'];
  locale.loadEnglish = async () => { throw new Error('offline'); };
  await click('English preview');
  assert.equal(button('中文预览').props['aria-pressed'], true);
  assert(text(preview()).includes('英文预览加载失败'));
  locale.loadEnglish = async () => {};
  await click('English preview');
  assert.equal(button('English preview').props['aria-pressed'], true);
  assert(!text(preview()).includes('英文预览加载失败'));
  await click('中文预览');
  assert(button('整理完成，提交复核').props.disabled);
  await click('For your AI 数据预览');
  assert.deepEqual(JSON.parse(text(byClass('management-json-preview')[0])), project(initial));
  await edit(input('关联内容（id、name、url）'), 'invalid');
  assert(!preview());
  assert(publish().props.disabled);
  assert(dirty);
  assert(button('生成双端预览').props.disabled);
  await act(async () => {
    input('关联内容（id、name、url）').parent.findAllByType('button')[1].props.onClick();
  });
  assert(!preview());
  assert(!dirty);
  await prepare();
  const englishFields = byClass('management-english')[0].findAllByType('textarea');
  await edit(englishFields[0], 'Edited source');
  assert(!preview());
  assert(dirty);
  assert(publish().props.disabled);
  assert(byClass('editorial-controls')[0].props.disabled);
  await click('放弃英文修改');
  assert(!dirty);
  assert(!preview());
  await prepare();
  await edit(input('动态标题'), 'Article v2');
  assert(!preview());
  assert(dirty);
  assert(publish().props.disabled);
  respond = (_, body) => {
    current = { ...initial, draft: body.draft, draft_version: 6, has_changes: true };
    return current;
  };
  await click('保存草稿');
  assert.equal(calls.at(-1).method, 'PATCH');
  assert.equal(calls.at(-1).body.draft_version, 5);
  assert(!dirty);
  assert(!preview());
  respond = () => ready(current);
  await prepare();
  respond = () => {
    throw Object.assign(new Error('stale'), { status: 409, code: 'preview_conflict' });
  };
  await click('发布到网站');
  assert(!preview());
  assert(publish().props.disabled);
  assert.equal(reason().props.value, '');
  respond = () => ready(current);
  await prepare();
  respond = () => ({ ok: true, draft_version: 6 });
  await click('整理完成，提交复核');
  assert.equal(calls.at(-1).body.review_token, 'token-D-05');
  const receipt = {
    kind: 'news',
    id: 'D-05',
    revision: 'v12',
    changed_ids: ['D-05', 'D-02'],
    items: { 'D-05': { zh: 'z', en: 'e', map_revision: 'm' }, 'D-02': { zh: 'old', en: 'old-en' } },
  };
  assert.equal(verificationReceipt(current, { ...receipt, id: 'D-02' }), null);
  respond = () => ({
    ...current,
    draft_version: 7,
    has_changes: false,
    private_note: 'never export',
    public_receipt: {
      ...receipt,
      review_token: 'private',
      items: { ...receipt.items, 'D-02': { ...receipt.items['D-02'], reason: 'internal' } },
    },
  });
  await click('发布到网站');
  assert(!preview());
  assert(publish().props.disabled);
  await click('下载公开核验回执');
  assert.deepEqual(downloads[0].data, receipt);
  await show(second);
  assert(!preview());
  assert.equal(reason().props.value, '');
  assert(!text(renderer.root).includes('下载公开核验回执'));
  respond = () => ready(current);
  await prepare();
  await edit(byClass('management-english')[0].findAllByType('textarea')[0], 'Approved English');
  const englishReview = byClass('management-english')[0];
  await edit(englishReview.findByType('input'), true);
  await edit(englishReview.findAllByType('textarea').at(-1), 'internal review');
  respond = (_, body) => {
    current = { ...second, draft_version: 6, english: { ...second.english, fields: body.fields } };
    return current;
  };
  await click('确认英文审核');
  assert.equal(calls.at(-1).body.source_hash, 'hash');
  assert.equal(calls.at(-1).body.confirmed, true);
  assert.equal(calls.at(-1).body.fields['原文'], 'Approved English');
  assert(!preview());
  assert(!dirty);
  await show(initial);
  respond = () => ready(initial);
  await prepare();
  const beforeImport = calls.length;
  await act(async () => {
    renderer.root.findByProps({ type: 'file' }).props.onChange({
      target: {
        files: [
          {
            size: 100,
            text: async () =>
              JSON.stringify({
                schema_version: 'fieldtofit.editorial-workspace.v1',
                kind: 'news',
                id: 'D-04',
                draft_version: 5,
                materials_fingerprint: 'src',
                draft: {},
              }),
          },
        ],
      },
    });
  });
  assert.equal(calls.length, beforeImport);
  assert(!preview());
  assert(publish().props.disabled);
  await prepare();
  respond = () => {
    current = { ...initial, draft_version: 6, state: 'withdrawn' };
    return current;
  };
  await click('下架已发布内容');
  assert.equal(calls.at(-1).body.reason, 'internal reason');
  assert(!preview());
  assert(!text(renderer.root).includes('下架已发布内容'));
  respond = () => {
    current = { ...current, draft_version: 7, has_changes: true };
    return current;
  };
  await click('恢复此版到草稿');
  assert.equal(calls.at(-1).body.seq, 2);
  assert.equal(calls.at(-1).body.draft_version, 6);
  assert(!preview());
  assert(publish().props.disabled);
  await show(second);
  let release;
  respond = () =>
    new Promise((resolve) => {
      release = resolve;
    });
  await act(async () => {
    button('生成双端预览').props.onClick();
  });
  assert(byClass('editorial-controls')[0].props.disabled);
  await show(initial);
  await act(async () => {
    release(ready(second));
  });
  assert(!preview());
  assert.equal(input('动态标题').props.value, 'Article');
  await act(async () => {
    button('生成双端预览').props.onClick();
  });
  await edit(input('动态标题'), 'Race');
  await act(async () => {
    release(ready(initial));
  });
  assert(!preview());
  assert.equal(input('动态标题').props.value, 'Race');
  await show(second);
  respond = () => ({ ...ready(second), draft_version: 100 });
  await click('生成双端预览');
  assert(!preview());
  assert(button('生成双端预览').props.disabled);
  await click('重新读取最新版本');
  assert.equal(reloads, 1);
  await show(initial);
  respond = () => ready(initial);
  await prepare();
  respond = () => {
    throw Object.assign(new Error('Unauthorized'), { status: 403 });
  };
  await click('发布到网站');
  assert(!preview());
  assert.equal(unauthorized, 1);
  assert(calls.every((call) => call.admin === true && call.url.startsWith('/v1/admin/workspace/content/')));
  const chartDraft = {
    landscape: {
      sources: ['artificial-analysis', 'arena'].map((id) => ({
        id,
        coverage: {},
        points: [],
        not_plotted: [],
        undated: [],
      })),
    },
    flagships: { models: [] },
  };
  await show({ ...initial, kind: 'charts', id: 'charts', draft: chartDraft, published: chartDraft });
  const chart = input('图表数据（保留来源、坐标单位与模型原名）');
  await edit(chart, 'null');
  await click('应用这部分修改');
  assert(text(renderer.root).includes('数据结构不符'));
  assert(button('保存草稿').props.disabled);
  assert(button('生成双端预览').props.disabled);
  await edit(chart, JSON.stringify(chartDraft.landscape));
  await click('应用这部分修改');
  assert(!button('保存草稿').props.disabled);
  english = true;
  await show(second);
  assert(text(renderer.root).includes('Change scope'));
  assert(button('Publish to website').props.disabled);
  await act(async () => renderer.unmount());
  console.log(
    'PASS editorial relationships, preview expiry, race handling, review, publication receipt and authorization',
  );
})().catch((error) => {
  console.error(error);
  process.exitCode = 1;
});
