import { useMemo } from 'react';
import { useWorkspace } from './UI';
import { type Item, type Obj } from './editorialShared';
import './editorial-scope.css';

type PickLabel = (zh: string, en: string) => string;
type Link = { kind: 'news' | 'watch'; id: string; name: string };
type Placement = { id: string; title: string };
type Rotation = {
  changed: boolean;
  entered: Placement[];
  left: Placement[];
  index_only: Placement[];
  after: Placement[];
};
const fieldLabels: Record<string, [string, string]> = {
  title: ['动态标题', 'News title'],
  name: ['名称', 'Name'],
  summary: ['摘要', 'Summary'],
  organization: ['发布主体', 'Organization'],
  highlight: ['本期速览', 'Highlights'],
  media: ['配图', 'Image'],
  category: ['内容类型', 'Category'],
  technical_map: ['技术报告', 'Technical report'],
  hot_card: ['热点信息卡', 'Information card'],
  related: ['关联内容', 'References'],
  interpretation: ['解读', 'Interpretation'],
  ai_science: ['科研专题', 'Research'],
  checked_at: ['核对日期', 'Review date'],
  sources: ['公开出处', 'Sources'],
  source_reading: ['原文阅读', 'Original text'],
  reading_materials: ['可读材料', 'Reading materials'],
  codex_28_days: ['Codex 专题', 'Codex series'],
  aliases: ['别名', 'Aliases'],
  event_date: ['事件日期', 'Event date'],
  source_published_at: ['来源日期', 'Source date'],
  _position: ['展示位置', 'Display position'],
  note: ['补充说明', 'Note'],
  translations: ['英文审核', 'English review'],
  blocks: ['版本与采用资料', 'Version and adoption'],
  introduction: ['项目介绍', 'Introduction'],
  attention: ['关注度', 'Attention'],
  type: ['资源类型', 'Resource type'],
  submission: ['投稿信息', 'Submission'],
  submission_review: ['投稿审核', 'Submission review'],
  landscape: ['图表数据', 'Chart data'],
  flagships: ['旗舰模型', 'Flagships'],
  state: ['发布状态', 'Publication status'],
};

function equal(a: unknown, b: unknown): boolean {
  if (a === b) return true;
  if (!a || !b || typeof a !== 'object' || typeof b !== 'object' || Array.isArray(a) !== Array.isArray(b))
    return false;
  return (
    Object.keys(a).length === Object.keys(b).length &&
    Object.entries(a).every(
      ([key, value]) => Object.prototype.hasOwnProperty.call(b, key) && equal(value, (b as Obj)[key]),
    )
  );
}
export function changedFields(published: Obj | null, draft: Obj) {
  return Array.from(new Set([...Object.keys(published || {}), ...Object.keys(draft)])).filter(
    (k) => !equal(published?.[k], draft[k]),
  );
}
const list = (value: unknown): Obj[] =>
  Array.isArray(value) ? value.filter((x) => x && typeof x === 'object') : [];
function references(draft: Obj | null) {
  const links = new Map<string, Link>();
  const add = (id: unknown, name?: unknown) => {
    if (typeof id !== 'string') return;
    const kind = /^D-\d{2,}$/.test(id) ? 'news' : /^CW-[MATSH]\d{2,}$/.test(id) ? 'watch' : null;
    if (kind && !links.has(id)) links.set(id, { kind, id, name: typeof name === 'string' ? name : '' });
  };
  for (const ref of list(draft?.related)) add(ref.id, ref.name);
  add(draft?.ai_science?.previous_id);
  for (const step of list(draft?.codex_28_days?.roundup?.steps)) add(step.news_id);
  return links;
}
type LinkedNews = { id: string; title: string }[];
export function editorialLinks(item: Item, draft: Obj, preview: Obj | null, linkedNews?: LinkedNews) {
  const before = references(item.published),
    after = references(draft);
  if (item.kind === 'watch') {
    // Profiles without a milestone timeline may still be referenced by published news.
    for (const event of [...list(preview?.items?.[0]?.events), ...list(linkedNews)]) {
      if (typeof event.id === 'string' && /^D-\d{2,}$/.test(event.id)) {
        const link: Link = { kind: 'news', id: event.id, name: event.title || '' };
        before.set(link.id, link);
        after.set(link.id, link);
      }
    }
  }
  return [...new Set([...after.keys(), ...before.keys()])]
    .filter((id) => id !== item.id)
    .map((id) => ({
      ...(after.get(id) || before.get(id))!,
      state: !after.has(id) ? 'removed' : !before.has(id) ? 'added' : 'linked',
    }));
}
export function rotationText(rotation: Rotation | undefined, pick: PickLabel) {
  if (!rotation) return '';
  const ids = (items: Placement[]) =>
    items.map((i) => [i.id, i.title].filter(Boolean).join(' ')).join(', ') || pick('无', 'None');
  return rotation.changed
    ? pick('首页新增 ', 'Added ') +
        ids(rotation.entered) +
        pick('。移出首页 ', ' · Removed ') +
        ids(rotation.left) +
        pick('。保留在索引 ', ' · Still indexed ') +
        ids(rotation.index_only) +
        pick('。首页名单 ', ' · Homepage ') +
        ids(rotation.after)
    : pick('首页名单保持。', 'Homepage selection unchanged.');
}
export function EditorialScope({
  item,
  draft,
  englishDirty,
  unapplied,
  preview,
  linkedNews,
  open,
  disabled,
}: {
  item: Item;
  draft: Obj;
  englishDirty: boolean;
  unapplied: boolean;
  preview: Obj | null;
  linkedNews?: LinkedNews;
  open: (kind: string, id: string) => void;
  disabled: boolean;
}) {
  const { pick } = useWorkspace();
  const keys = useMemo(() => changedFields(item.published, draft), [draft, item.published]);
  const links = editorialLinks(item, draft, preview, linkedNews);
  const before = item.published;
  const label = (key: string) => (fieldLabels[key] ? pick(...fieldLabels[key]) : key);
  const status = (key: string) =>
    !draft[key] && before?.[key]
      ? pick('待移除', 'Removal requested')
      : !draft[key]
        ? pick('未关联', 'None')
        : !before?.[key]
          ? pick('新增', 'Added')
          : keys.includes(key)
            ? pick('已修改', 'Changed')
            : pick('未改动', 'Unchanged');
  const map = draft.technical_map || before?.technical_map,
    card = draft.hot_card || before?.hot_card;
  const reports = preview?.report_selection?.ids;
  return (
    <section className="editorial-scope" aria-label={pick('本次变更范围', 'Change scope')}>
      <h3>{pick('本次变更范围', 'Change scope')}</h3>
      <p>
        <strong>
          {item.kind === 'news'
            ? pick('动态', 'News')
            : item.kind === 'watch'
              ? pick('档案', 'Profile')
              : pick('模型图表', 'Model charts')}{' '}
          · {item.id}
        </strong>
        {' · '}
        {before
          ? pick('与已发布版本对比', 'Compared with published version')
          : pick('尚无已发布版本', 'No published version')}
      </p>
      <p className="editorial-diff">
        {keys.length
          ? keys.map(label).join(pick('、', ', '))
          : pick('当前草稿与已发布版本一致', 'The draft matches the published version')}
        {englishDirty && <strong> · {pick('英文修改未保存', 'Unsaved English edits')}</strong>}
        {unapplied && <strong> · {pick('待应用的数据尚未计入', 'Pending inputs are excluded')}</strong>}
      </p>
      {item.kind === 'news' && (
        <div className="editorial-attachments">
          <div>
            <strong>
              {label('technical_map')} · {status('technical_map')}
            </strong>
            {map && (
              <p data-original-language="source">
                {[
                  map.slug,
                  map.question,
                  ...list(map.reports).map((r) => [r.source_id, r.version].filter(Boolean).join(' ')),
                ]
                  .filter(Boolean)
                  .join(' · ')}
              </p>
            )}
            {map && Array.isArray(reports) && (
              <p>
                {pick('预览中的首页报告', 'Reports in homepage preview')} · {reports.join(', ')}
              </p>
            )}
          </div>
          <div>
            <strong>
              {label('hot_card')} · {status('hot_card')}
            </strong>
            {card && <p data-original-language="source">{card.headline}</p>}
          </div>
        </div>
      )}
      {item.kind !== 'charts' && (
        <>
          <p className="editorial-refs">
            {item.kind === 'news'
              ? pick('关联档案与动态', 'Linked profiles and news')
              : pick('档案中的动态', 'News in this profile')}
            {!links.length && (
              <span>
                {' '}
                ·{' '}
                {item.kind === 'watch' && !preview
                  ? pick('生成预览后可查看', 'Generate a preview to view links')
                  : pick('无', 'None')}
              </span>
            )}
          </p>
          {links.length > 0 && (
            <ul>
              {links.map((link) => (
                <li key={link.id}>
                  <button className="text-button" disabled={disabled} onClick={() => open(link.kind, link.id)}>
                    {link.id}
                    {link.name && <span data-original-language="source"> · {link.name}</span>}
                  </button>
                  {link.state === 'added'
                    ? pick('新增关联', 'Link added')
                    : link.state === 'removed'
                      ? pick('移除关联', 'Link removed')
                      : null}
                </li>
              ))}
            </ul>
          )}
          <p className="muted">
            {item.kind === 'news'
              ? pick(
                  '报告和信息卡随本条动态审核。关联内容的草稿须单独发布。',
                  'Reports and cards are reviewed with this news item. Linked drafts require separate publication.',
                )
              : pick(
                  '本次仅编辑当前档案，关联动态须单独发布。',
                  'Only this profile is being edited. Linked news must be published separately.',
                )}
          </p>
        </>
      )}
    </section>
  );
}
