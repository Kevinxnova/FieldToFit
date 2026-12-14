import { useEffect, useRef, useState } from 'react';
import { request, send, useRemote } from '../../api/knowledge';
import { useWorkspace } from './UI';
import { api, download, ErrorLine, kinds, states, type Item, type Obj } from './editorialShared';
import { EditorialFields } from './EditorialFields';
import { EditorialSources } from './EditorialSources';
import { EditorialScope, rotationText } from './EditorialScope';
import { EditorialPreview, matchesPreview } from './EditorialPreview';
import { EnglishReview } from './EnglishReview';

type EditorProps = {
  kind: string;
  id: string;
  close: () => void;
  open: (kind: string, id: string) => void;
  onDirty: (v: boolean) => void;
  onUnauthorized: () => void;
};
type Action =
  | 'save'
  | 'export'
  | 'preview'
  | 'english-review'
  | 'restore'
  | 'withdraw'
  | 'submit-review'
  | 'publish';

// The download is intentionally limited to public verification data, never the admin response.
export function verificationReceipt(item: Item, value?: Obj) {
  if (
    !value ||
    value.id !== item.id ||
    value.kind !== item.kind ||
    !['news', 'watch'].includes(value.kind) ||
    typeof value.revision !== 'string' ||
    !Array.isArray(value.changed_ids) ||
    !value.changed_ids.includes(item.id)
  )
    return null;
  const items: Record<string, { zh: string; en: string; map_revision?: string }> = {};
  for (const id of value.changed_ids) {
    const check = value.items?.[id];
    if (
      typeof id !== 'string' ||
      !/^(D-|CW-[MATSH])\d{2,}$/.test(id) ||
      typeof check?.zh !== 'string' ||
      typeof check.en !== 'string'
    )
      return null;
    items[id] = {
      zh: check.zh,
      en: check.en,
      ...(typeof check.map_revision === 'string' ? { map_revision: check.map_revision } : {}),
    };
  }
  return { kind: item.kind, id: item.id, revision: value.revision, changed_ids: Object.keys(items), items };
}

export function ContentEditor(props: EditorProps) {
  const { pick } = useWorkspace();
  const { kind, id, close, onUnauthorized } = props;
  const path = api + '/content/' + encodeURIComponent(kind) + '/' + encodeURIComponent(id);
  const result = useRemote<Item>(path, true);
  useEffect(() => {
    if (result.invalidated) onUnauthorized();
  }, [result.invalidated, onUnauthorized]);
  const item = result.data;
  if (result.loading || result.error || !item || item.kind !== kind || item.id !== id) {
    return (
      <>
        {result.loading ? (
          <p role="status">{pick('正在读取内容…', 'Loading content…')}</p>
        ) : (
          <>
            <ErrorLine
              error={
                result.error ||
                pick('返回的内容与当前对象不符。', 'The response does not match the selected item.')
              }
            />
            <button className="button" onClick={result.reload}>
              {pick('重新读取', 'Reload')}
            </button>
          </>
        )}
        <button className="button" onClick={close}>
          {pick('返回内容库', 'Back to library')}
        </button>
      </>
    );
  }
  // Every object or explicit reload starts a new review, including all local inputs.
  return <EditorSession key={path} {...props} initial={item} path={path} reload={result.reload} />;
}

function EditorSession({
  initial,
  path,
  reload,
  kind,
  id,
  close,
  open,
  onDirty,
  onUnauthorized,
}: EditorProps & {
  initial: Item;
  path: string;
  reload: () => void;
}) {
  const { pick } = useWorkspace();
  const [item, setItem] = useState(initial),
    [draft, setDraft] = useState(initial.draft);
  const [dirty, setDirty] = useState(false),
    [englishDirty, setEnglishDirty] = useState(false);
  const [pendingJson, setPendingJson] = useState<Record<string, boolean>>({});
  const [error, setError] = useState(''),
    [notice, setNotice] = useState('');
  const [busy, setBusy] = useState(false),
    [conflict, setConflict] = useState(false);
  const [receipt, setReceipt] = useState<ReturnType<typeof verificationReceipt>>(null);
  const [preview, setPreview] = useState<Obj | null>(null);
  const locked = useRef(false),
    active = useRef(true),
    editNumber = useRef(0);
  const unapplied = Object.values(pendingJson).some(Boolean);
  const unsaved = dirty || unapplied || englishDirty;
  const blocked = busy || unsaved || conflict;
  useEffect(() => {
    active.current = true;
    return () => {
      active.current = false;
    };
  }, []);
  useEffect(() => {
    onDirty(unsaved || busy);
  }, [onDirty, unsaved, busy]);
  useEffect(() => {
    if (!unsaved && !busy) return;
    const warn = (e: BeforeUnloadEvent) => {
      e.preventDefault();
      e.returnValue = '';
    };
    window.addEventListener('beforeunload', warn);
    return () => window.removeEventListener('beforeunload', warn);
  }, [unsaved, busy]);

  function invalidate() {
    editNumber.current++;
    setReceipt(null);
    setPreview(null);
    setNotice('');
    if (!conflict) setError('');
  }
  function change(value: Obj) {
    invalidate();
    setDraft(value);
    setDirty(true);
  }
  function pending(key: string, value: boolean) {
    if (value) invalidate();
    setPendingJson((old) => ({ ...old, [key]: value }));
  }
  function lock(value: boolean) {
    locked.current = value;
    setBusy(value);
  }
  function stale() {
    setConflict(true);
    throw new Error(
      pick('内容或版本已变化，请重新读取并核对。', 'The item or version changed. Reload it and review again.'),
    );
  }
  async function action(name: Action, body: Obj = {}, file?: File) {
    if (!active.current || locked.current || conflict) return;
    if (
      name === 'save'
        ? unapplied || englishDirty || (file && dirty)
        : name === 'english-review'
          ? dirty || unapplied
          : unsaved
    )
      return;
    if (
      (name === 'publish' || name === 'submit-review') &&
      (!preview || body.review_token !== preview.review_token)
    )
      return;
    if (name === 'publish' && (!body.confirmed || !body.reason?.trim())) return;
    const revision = editNumber.current;
    lock(true);
    setReceipt(null);
    setError('');
    setNotice('');
    if (!['export', 'submit-review', 'publish'].includes(name)) setPreview(null);
    try {
      if (name === 'export') {
        const value = await request<Obj>(path + '/export', {}, true);
        if (!active.current) return;
        if (
          value.id !== id ||
          value.kind !== kind ||
          value.draft_version !== item.draft_version ||
          value.materials_fingerprint !== item.materials_fingerprint
        )
          stale();
        download(value, 'fieldtofit-draft-' + id);
        return;
      }
      if (file) {
        if (file.size > 4000000) throw new Error(pick('文件超过 4 MB', 'File exceeds 4 MB'));
        const value = JSON.parse(await file.text());
        if (!active.current) return;
        if (
          value?.schema_version !== 'fieldtofit.editorial-workspace.v1' ||
          value.kind !== kind ||
          value.id !== id ||
          value.draft_version !== item.draft_version ||
          value.materials_fingerprint !== item.materials_fingerprint
        ) {
          throw new Error(
            pick(
              '内容、草稿版本或来源已变化，请重新导出',
              'The content, draft version or sources changed. Export again.',
            ),
          );
        }
        body = { draft: value.draft, materials_fingerprint: value.materials_fingerprint };
      }
      const response = await send<Obj>(
        path + (name === 'save' ? '' : '/' + name),
        { ...body, draft_version: item.draft_version },
        name === 'save' ? 'PATCH' : 'POST',
        true,
      );
      if (!active.current || revision !== editNumber.current) return;
      if (name === 'submit-review') {
        if (!response.ok || response.draft_version !== item.draft_version) stale();
        setNotice(
          pick(
            '已提交复核，仍未发布到网站。再次编辑或原始材料变化后需要重新提交。',
            'Submitted for review. Nothing has been published. Resubmit after an edit or a change to source materials.',
          ),
        );
        return;
      }
      if (name === 'preview') {
        if (response.draft_version !== item.draft_version) stale();
        if (!response.ready)
          throw new Error(response.errors?.join(' · ') || pick('未通过预览校验。', 'Preview validation failed.'));
        if (!matchesPreview(response, item)) stale();
        setPreview(response);
        return;
      }
      if (
        response.kind !== kind ||
        response.id !== id ||
        !response.draft ||
        !Number.isInteger(response.draft_version) ||
        response.draft_version <= item.draft_version
      )
        stale();
      setItem(response as Item);
      setDraft(response.draft);
      setDirty(false);
      setPendingJson({});
      setEnglishDirty(false);
      setPreview(null);
      if (name === 'publish') setReceipt(verificationReceipt(item, response.public_receipt));
      const result = {
        publish: pick(
          '已发布。For you、For your AI 和 MCP 已使用同一份更新。',
          'Published to For you, For your AI and MCP.',
        ),
        withdraw: pick(
          '已下架，草稿与发布记录仍保留。',
          'Withdrawn. The draft and publication history are retained.',
        ),
        restore: pick(
          '历史版本已恢复到草稿，尚未发布。',
          'Historical version restored to draft. Nothing has been published.',
        ),
        save: pick('草稿已保存，网站内容未改变。', 'Draft saved. The website is unchanged.'),
        'english-review': pick('英文审核已保存，请重新预览。', 'English review saved. Generate a new preview.'),
      }[name];
      setNotice(
        result +
          (response.hot_card_rotation
            ? ' ' + pick('信息卡 · ', 'Cards · ') + rotationText(response.hot_card_rotation, pick)
            : '') +
          (response.report_rotation
            ? ' ' + pick('技术报告 · ', 'Reports · ') + rotationText(response.report_rotation, pick)
            : ''),
      );
    } catch (cause) {
      if (!active.current) return;
      const failure = cause as Error & { status?: number; code?: string };
      setPreview(null);
      if (failure.status === 401 || failure.status === 403) {
        onUnauthorized();
        return;
      }
      if (failure.status === 409 && ['draft_conflict', 'source_conflict'].includes(failure.code || ''))
        setConflict(true);
      setError(failure.message);
    } finally {
      if (active.current) lock(false);
    }
  }
  return (
    <>
      <div className="management-section-title">
        <div>
          <button className="text-button" disabled={busy} onClick={close}>
            ← {pick('内容库', 'Library')}
          </button>
          <h2 data-original-language="source">{draft.title || draft.name || pick('模型图表', 'Model charts')}</h2>
          <p>
            {kinds[kind]} · {id} · {pick('草稿版本', 'Draft version')} {item.draft_version} · {states[item.state]}
            {unsaved ? ' · ' + pick('尚未保存', 'Unsaved') : ''}
          </p>
        </div>
      </div>
      <ErrorLine error={error} />
      {conflict && (
        <button
          className="button"
          onClick={() => {
            if (
              unsaved &&
              !window.confirm(pick('重新读取会放弃本地修改，确定继续？', 'Reload and discard local edits?'))
            )
              return;
            onDirty(false);
            reload();
          }}
        >
          {pick('重新读取最新版本', 'Reload latest version')}
        </button>
      )}
      {notice && (
        <p className="management-callout" role="status">
          {notice}
        </p>
      )}
      {receipt && (
        <div className="platform-actions">
          <span>
            {pick('发布涉及的编号', 'Published IDs')} · {receipt.changed_ids.join(', ')}
          </span>
          <button className="button" onClick={() => download(receipt, 'fieldtofit-public-receipt-' + id)}>
            {pick('下载公开核验回执', 'Download public verification receipt')}
          </button>
        </div>
      )}
      <EditorialScope
        item={item}
        draft={draft}
        englishDirty={englishDirty}
        unapplied={unapplied}
        preview={preview?.preview ?? null}
        linkedNews={preview?.linked_news}
        open={open}
        disabled={busy}
      />
      <div className="management-editor">
        <section className="management-edit-fields">
          <fieldset className="editorial-controls" disabled={busy || englishDirty || conflict}>
            <EditorialFields
              item={item}
              draft={draft}
              change={change}
              pending={pending}
              unapplied={unapplied}
              onUpload={(value) => {
                if (value) invalidate();
                lock(value);
              }}
            />
          </fieldset>
          {preview?.hot_card_rotation && (
            <p className="management-callout">
              {pick('预计首页轮换（尚未发布）', 'Projected homepage rotation (unpublished)')} ·{' '}
              {rotationText(preview.hot_card_rotation, pick)}
            </p>
          )}
          <div className="management-savebar">
            <button
              className="button primary"
              disabled={busy || conflict || !dirty || unapplied || englishDirty}
              onClick={() => action('save', { draft })}
            >
              {pick('保存草稿', 'Save draft')}
            </button>
            <button className="button" disabled={blocked} onClick={() => action('preview')}>
              {pick('生成双端预览', 'Generate both previews')}
            </button>
            <span>
              {conflict
                ? pick('请先重新读取最新版本', 'Reload the latest version first')
                : unapplied
                  ? pick('完整数据有未应用修改，请先应用或放弃', 'Apply or discard pending data first')
                  : englishDirty
                    ? pick('先保存或放弃英文修改', 'Save or discard English edits first')
                    : dirty
                      ? pick('先保存后预览', 'Save before previewing')
                      : pick('保存不等于发布', 'Saving does not publish')}
            </span>
          </div>
        </section>
        <EditorialSources
          item={item}
          disabled={blocked}
          exportFile={() => action('export')}
          importFile={(file) => action('save', {}, file)}
          restore={(seq) => action('restore', { seq })}
        />
      </div>
      {item.english && (
        <EnglishReview
          key={item.draft_version}
          kind={kind}
          id={id}
          version={item.draft_version}
          review={item.english}
          disabled={busy || dirty || unapplied || conflict}
          onDirty={(v) => {
            invalidate();
            setEnglishDirty(v);
          }}
          submit={(body) => action('english-review', body)}
        />
      )}
      <EditorialPreview
        key={item.draft_version + '/' + (preview?.review_token || '')}
        item={item}
        preview={preview}
        disabled={blocked}
        action={action}
      />
    </>
  );
}
