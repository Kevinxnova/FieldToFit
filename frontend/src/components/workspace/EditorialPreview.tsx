import { useState } from 'react';
import { LanguageContext, loadEnglish } from '../../locale/language';
import { NewsReading, type NewsCollection } from './NewsReading';
import { ContinuousWatch, type WatchCollection } from './ContinuousWatch';
import { ModelLandscape, type Landscape } from './ModelLandscape';
import { useWorkspace } from './UI';
import { Field, type Item, type Obj } from './editorialShared';

export function matchesPreview(value: Obj, item: Item) {
  const forItem = (data: Obj) =>
    data && (item.kind === 'charts' ? !!data.sources : data.items?.length === 1 && data.items[0]?.id === item.id);
  return (
    value.ready === true &&
    value.draft_version === item.draft_version &&
    typeof value.review_token === 'string' &&
    !!value.review_token.trim() &&
    !!forItem(value.preview) &&
    !!forItem(value.preview_en)
  );
}

function PrivatePreview({
  item,
  preview,
  disabled,
  confirmed,
  confirm,
  submit,
}: {
  item: Item;
  preview: Obj;
  disabled: boolean;
  confirmed: boolean;
  confirm: (v: boolean) => void;
  submit: () => void;
}) {
  const { pick } = useWorkspace();
  const [language, setLanguage] = useState<'zh' | 'en'>('zh');
  const [englishState, setEnglishState] = useState<'idle' | 'loading' | 'failed'>('idle');
  async function previewEnglish() {
    setEnglishState('loading');
    try {
      await loadEnglish();
      setLanguage('en');
      setEnglishState('idle');
    } catch { setEnglishState('failed'); }
  }
  const [view, setView] = useState<'person' | 'ai'>('person');
  const data = language === 'en' ? preview.preview_en : preview.preview;
  const bodies = {
    [item.id]: Object.fromEntries((item.draft.reading_materials || []).map((m: Obj) => [m.id, m.body || ''])),
  };
  return (
    <section className="management-preview">
      <h3>
        {pick('发布前预览', 'Pre-publication preview')} · {item.id} · v{item.draft_version}
      </h3>
      <div className="platform-actions">
        <button className="button" aria-pressed={language === 'zh'} disabled={englishState === 'loading'} onClick={() => setLanguage('zh')}>
          {pick('中文预览', 'Chinese preview')}
        </button>
        <button className="button" aria-pressed={language === 'en'} disabled={englishState === 'loading'} onClick={previewEnglish}>
          English preview
        </button>
        {englishState === 'failed' && <span role="alert">{pick('英文预览加载失败，请保存改动后刷新重试。', 'English preview failed to load. Save your changes and reload to retry.')}</span>}
      </div>
      <button className="button" disabled={disabled || !item.has_changes} onClick={submit}>
        {pick('整理完成，提交复核', 'Submit for review')}
      </button>
      <p>
        {pick(
          '这是私密预览。For your AI 只获得下方公开字段，内部草稿、处理备注和提交者私密信息不会输出。',
          'This preview is private. For your AI receives only the public fields below. Internal drafts, notes and private submitter information are excluded.',
        )}
      </p>
      <div className="platform-actions">
        <button className={'button ' + (view === 'person' ? 'primary' : '')} onClick={() => setView('person')}>
          {pick('For you 预览', 'For you preview')}
        </button>
        <button className={'button ' + (view === 'ai' ? 'primary' : '')} onClick={() => setView('ai')}>
          {pick('For your AI 数据预览', 'For your AI data preview')}
        </button>
      </div>
      <LanguageContext.Provider value={language}>
        <div data-original-language={language === 'zh' ? 'zh-CN' : undefined}>
          {view === 'ai' ? (
            <pre className="management-json-preview" data-original-language="source">
              {JSON.stringify(data, null, 2)}
            </pre>
          ) : item.kind === 'news' ? (
            <NewsReading
              standalone={!!item.draft.source_reading}
              previewBodies={bodies}
              data={data as NewsCollection}
              loading={false}
              error=""
              reload={() => {}}
            />
          ) : item.kind === 'watch' ? (
            <ContinuousWatch
              previewBodies={bodies}
              result={{ data: data as WatchCollection, loading: false, error: '', reload: () => {} }}
            />
          ) : (
            <ModelLandscape previewData={data as Landscape} />
          )}
        </div>
      </LanguageContext.Provider>
      <label className="management-check">
        <input
          type="checkbox"
          disabled={disabled}
          checked={confirmed}
          onChange={(e) => confirm(e.target.checked)}
        />
        {pick(
          '已核对中英两端预览、出处、日期和公开范围',
          'I checked both previews in Chinese and English, the sources, dates and public scope.',
        )}
      </label>
    </section>
  );
}

export function EditorialPreview({
  item,
  preview,
  disabled,
  action,
}: {
  item: Item;
  preview: Obj | null;
  disabled: boolean;
  action: (name: 'submit-review' | 'publish' | 'withdraw', data: Obj) => void;
}) {
  const { pick } = useWorkspace();
  const [reason, setReason] = useState('');
  const [confirmed, setConfirmed] = useState(false);
  const token = preview?.review_token;
  return (
    <>
      {preview && (
        <PrivatePreview
          item={item}
          disabled={disabled}
          preview={preview}
          confirmed={confirmed}
          confirm={setConfirmed}
          submit={() => action('submit-review', { review_token: token })}
        />
      )}
      <section className="management-publication">
        <h3>
          {pick('明确发布或下架', 'Publish or withdraw')} · {item.id}
        </h3>
        <Field
          label={pick('本次变更原因（写入内部发布记录）', 'Reason for this change (internal publication history)')}
          value={reason}
          onChange={setReason}
          multiline
        />
        <div className="platform-actions">
          <button
            className="button primary"
            disabled={disabled || !token || !confirmed || !reason.trim()}
            onClick={() => action('publish', { reason, confirmed, review_token: token })}
          >
            {pick('发布到网站', 'Publish to website')}
          </button>
          {item.kind !== 'charts' && item.published && item.state !== 'withdrawn' && (
            <button
              className="button"
              disabled={disabled || !reason.trim()}
              onClick={() => {
                if (
                  window.confirm(
                    item.id +
                      ' · ' +
                      pick(
                        '确认从 For you、For your AI 和 MCP 下架此项？历史和草稿仍保留。',
                        'Withdraw this item from For you, For your AI and MCP? Its history and draft will be kept.',
                      ),
                  )
                )
                  action('withdraw', { reason });
              }}
            >
              {pick('下架已发布内容', 'Withdraw published item')}
            </button>
          )}
        </div>
        <p className="muted">
          {pick(
            '发布会同时更新公开页面和 MCP。若其他管理员已修改内容或来源，系统会要求重新预览。',
            'Publication updates public pages and MCP. If another administrator changes the content or sources, preview again.',
          )}
        </p>
      </section>
    </>
  );
}
