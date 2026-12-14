import { useEffect, useState } from 'react';
import { types, Field, ErrorLine, type Item, type Obj } from './editorialShared';
import { SourceReadingEditor } from './SourceReadingEditor';
import { HotCardEditor } from './HotCardEditor';
import { TechnicalMapEditor } from './TechnicalMapEditor';
import { CodexTopicEditor } from './CodexTopicEditor';
import { newsCategories } from './NewsIndex';
import { MaterialEditor } from './MaterialEditor';
import { useWorkspace } from './UI';

function ReviewedAliases({ value, onChange }: { value: string[]; onChange: (v: string[]) => void }) {
  const [text, setText] = useState(value.join(', '));
  const parse = (v: string) =>
    v
      .split(/[,，]/)
      .map((s) => s.trim())
      .filter(Boolean);
  useEffect(() => {
    if (JSON.stringify(parse(text)) !== JSON.stringify(value)) setText(value.join(', '));
  }, [value]);
  return (
    <Field
      label="已核对别名（逗号分隔，最多 20 个）"
      value={text}
      onChange={(v) => {
        setText(v);
        onChange(parse(v));
      }}
    />
  );
}

// The chart table consumes raw JSON immediately, before the server can validate a saved draft.
function chartStructure(value: Obj) {
  return (
    Array.isArray(value?.sources) &&
    value.sources.length === 2 &&
    value.sources.every(
      (source: Obj, index: number) =>
        source?.id === ['artificial-analysis', 'arena'][index] &&
        !!source.coverage &&
        ['name', 'score_label', 'price_label'].every((k) => source[k] == null || typeof source[k] === 'string') &&
        ['points', 'not_plotted', 'undated'].every(
          (k) =>
            Array.isArray(source[k]) &&
            source[k].every(
              (point: Obj) =>
                ['id', 'name', 'organization', 'configuration'].every((key) => typeof point?.[key] === 'string') &&
                ['price', 'score'].every((key) => point[key] == null || typeof point[key] === 'number') &&
                (point.release_date == null || typeof point.release_date === 'string'),
            ),
        ),
    )
  );
}
function flagshipStructure(value: Obj) {
  return (
    Array.isArray(value?.models) &&
    value.models.every(
      (model: Obj) =>
        typeof model?.company === 'string' &&
        model.ids &&
        typeof model.ids === 'object' &&
        !Array.isArray(model.ids),
    )
  );
}

export function EditorialFields({
  item,
  draft,
  change,
  pending,
  onUpload,
  unapplied,
}: {
  item: Item;
  draft: Obj;
  change: (value: Obj) => void;
  pending: (key: string, value: boolean) => void;
  onUpload: (v: boolean) => void;
  unapplied: boolean;
}) {
  const kind = item.kind;
  const field = (key: string, value: unknown) => change({ ...draft, [key]: value });
  const interpretations = draft.interpretation || [],
    sources = draft.sources || [];
  return (
    <>
      <h3>整理内容</h3>
      <p className="muted">原文字段保留输入语言；英文正文在下方逐项审核。</p>
      {kind === 'charts' ? (
        <>
          <p>
            修改 AA / Arena 的模型数据、来源日期和旗舰名单。完整快照可导出后交给本地 AI
            整理，再导入校验；不会在打开页面时调用模型。
          </p>
          <fieldset className="editorial-controls" disabled={unapplied}>
            <ChartEditor draft={draft} onChange={change} />
          </fieldset>
          <JsonField
            validate={chartStructure}
            onPending={(v) => pending('landscape', v)}
            label="图表数据（保留来源、坐标单位与模型原名）"
            value={draft.landscape}
            onChange={(v) => field('landscape', v)}
          />
          <JsonField
            validate={flagshipStructure}
            onPending={(v) => pending('flagships', v)}
            label="各家旗舰模型配置"
            value={draft.flagships}
            onChange={(v) => field('flagships', v)}
          />
        </>
      ) : (
        <>
          <Field label="名称" value={draft.name} onChange={(v) => field('name', v)} />
          <ReviewedAliases value={draft.aliases || []} onChange={(v) => field('aliases', v)} />
          <p className="muted">
            仅填写能从材料确认属于同一对象的名称，不用任务关键词充当别名。保存后须预览并发布，才会进入公开检索。
          </p>
          {kind === 'news' ? (
            <>
              <Field label="动态标题" value={draft.title} onChange={(v) => field('title', v)} />
              <Field label="发布主体" value={draft.organization} onChange={(v) => field('organization', v)} />
              <Field label="摘要" value={draft.summary} onChange={(v) => field('summary', v)} multiline />
              <div className="management-filters">
                <Field
                  label="来源发布日期（未知留空）"
                  type="date"
                  value={draft.source_published_at}
                  onChange={(v) => field('source_published_at', v || null)}
                />
                <Field
                  label="事件日期（未知留空）"
                  type="date"
                  value={draft.event_date}
                  onChange={(v) => field('event_date', v || null)}
                />
              </div>
              <label className="management-check">
                <input
                  type="checkbox"
                  checked={!!draft.highlight}
                  onChange={(e) => field('highlight', e.target.checked)}
                />
                列入本期速览（最多 5 条）
              </label>
              <label>
                内容类型
                <select value={draft.category || 'other'} onChange={(e) => field('category', e.target.value)}>
                  {Object.entries(newsCategories).map(([k, v]) => (
                    <option key={k} value={k}>
                      {v[0]}
                    </option>
                  ))}
                </select>
              </label>
              <details>
                <summary>速览配图（可选，随正文审核）</summary>
                <p className="muted">
                  填写能说明本次变化的图片，保留出处、使用依据与版本。无图正常显示文字；不会自动抓取网页封面。
                </p>
                <label className="management-check">
                  <input
                    type="checkbox"
                    checked={!!draft.media}
                    onChange={(e) =>
                      field(
                        'media',
                        e.target.checked
                          ? {
                              url: '',
                              full_url: '',
                              alt: '',
                              caption: '',
                              source_url: '',
                              credit: '',
                              reuse_basis: '',
                              version: '',
                              reviewed_at: '',
                              fit: 'contain',
                            }
                          : null,
                      )
                    }
                  />
                  附带图片
                </label>
                {draft.media && (
                  <>
                    {[
                      ['url', '展示图片 HTTPS 地址'],
                      ['full_url', '完整图片 HTTPS 地址'],
                      ['alt', '图片替代文字'],
                      ['caption', '图片说明'],
                      ['source_url', '原始出处 HTTPS 链接'],
                      ['credit', '作者／来源署名'],
                      ['reuse_basis', '复用许可或授权依据'],
                      ['version', '适用版本／原图日期'],
                      ['reviewed_at', '图片核对日期'],
                    ].map(([key, label]) => (
                      <Field
                        key={key}
                        label={label}
                        type={key === 'reviewed_at' ? 'date' : 'text'}
                        value={draft.media[key]}
                        onChange={(v) => field('media', { ...draft.media, [key]: v })}
                      />
                    ))}
                    <label>
                      图片展示
                      <select
                        value={draft.media.fit}
                        onChange={(e) => field('media', { ...draft.media, fit: e.target.value })}
                      >
                        <option value="contain">完整适配（图表／含文字图）</option>
                        <option value="cover">裁切铺满（截图；仍可放大原图）</option>
                      </select>
                    </label>
                  </>
                )}
              </details>
              <HotCardEditor
                value={draft.hot_card}
                onChange={(v) => {
                  if (!v) pending('hot_card_share', false);
                  field('hot_card', v);
                }}
              />
              {draft.hot_card && (
                <JsonField
                  onPending={(v) => pending('hot_card_share', v)}
                  label="热点信息卡图片登记（人工图片、双语文案版本与文件校验）"
                  value={draft.hot_card.share || null}
                  onChange={(v) => field('hot_card', { ...draft.hot_card, share: v })}
                />
              )}
              <TechnicalMapEditor
                original={!!draft.source_reading}
                sources={draft.sources || []}
                value={draft.technical_map}
                onChange={(v) => field('technical_map', v)}
                onPending={pending}
              />
              <CodexTopicEditor value={draft.codex_28_days} onChange={(v) => field('codex_28_days', v)} />
              <Field label="补充说明" value={draft.note} onChange={(v) => field('note', v)} multiline />
              <JsonField
                onPending={(v) => pending('related', v)}
                label="关联内容（id、name、url）"
                value={draft.related}
                onChange={(v) => field('related', v)}
              />
            </>
          ) : (
            <>
              <label>
                资源类型
                <select value={draft.type} onChange={(e) => field('type', e.target.value)}>
                  {Object.entries(types).map(([k, v]) => (
                    <option key={k} value={k}>
                      {v}
                    </option>
                  ))}
                </select>
              </label>
              <Field
                label="项目介绍"
                value={draft.introduction}
                onChange={(v) => field('introduction', v)}
                multiline
              />
              <BlockEditor blocks={draft.blocks || []} onChange={(v) => field('blocks', v)} />
              <label className="management-check">
                <input
                  type="checkbox"
                  checked={draft.origin === 'developer_submission'}
                  onChange={(e) =>
                    change({
                      ...draft,
                      origin: e.target.checked ? 'developer_submission' : '',
                      submission: draft.submission || { entry_url: '', usage: '', openness: '', relationship: '' },
                      submission_review: { confirmed: false },
                    })
                  }
                />
                开发者投稿项目
              </label>
              {draft.origin === 'developer_submission' && (
                <fieldset>
                  <legend>投稿公开信息</legend>
                  {[
                    ['entry_url', '项目入口'],
                    ['usage', '如何使用'],
                    ['openness', '开放情况'],
                    ['relationship', '作者与提交者关系'],
                  ].map(([k, v]) => (
                    <Field
                      key={k}
                      label={v}
                      value={draft.submission?.[k]}
                      onChange={(val) =>
                        change({
                          ...draft,
                          submission: { ...draft.submission, [k]: val },
                          submission_review: { confirmed: false },
                        })
                      }
                    />
                  ))}
                  <label className="management-check">
                    <input
                      type="checkbox"
                      checked={draft.submission_review?.confirmed === true}
                      onChange={(e) => field('submission_review', { confirmed: e.target.checked })}
                    />
                    已核对以上信息可公开展示，不含私人联系方式或邮件内容
                  </label>
                </fieldset>
              )}
              <JsonField
                onPending={(v) => pending('attention', v)}
                label="关注度证据（可选；为空表示未收录）"
                value={draft.attention || null}
                onChange={(v) => field('attention', v)}
              />
            </>
          )}
          <Field
            label="材料核对日期"
            type="date"
            value={draft.checked_at}
            onChange={(v) => field('checked_at', v)}
          />
          <Field
            label="展示位置（从 1 开始，留空保持位置）"
            type="number"
            value={draft._position}
            onChange={(v) => field('_position', v ? Number(v) : null)}
          />
          <MaterialEditor
            onBusy={onUpload}
            value={draft.reading_materials || []}
            sources={item.source_materials}
            onChange={(v) => field('reading_materials', v)}
          />
          {kind === 'news' && (
            <fieldset>
              <legend>AI科学研究</legend>
              <label>
                <input
                  type="checkbox"
                  checked={!!draft.ai_science}
                  onChange={(e) =>
                    field(
                      'ai_science',
                      e.target.checked ? { field: 'math', source_id: sources[0]?.id || '' } : undefined,
                    )
                  }
                />
                纳入科研专题
              </label>
              {draft.ai_science && (
                <>
                  <label>
                    学科
                    <select
                      value={draft.ai_science.field}
                      onChange={(e) => field('ai_science', { ...draft.ai_science, field: e.target.value })}
                    >
                      <option value="math">数学</option>
                      <option value="physics">物理</option>
                    </select>
                  </label>
                  <p>
                    填写原始发布日期，发布机构选用 OpenAI、Anthropic 或 Google
                    DeepMind。结论和适用条件写入动态摘要。
                  </p>
                  {Object.entries({
                    question: '研究问题',
                    contribution: 'AI 与研究者的分工',
                    method: '方法',
                    verification: '验证',
                    limits: '适用边界',
                    status: '发表状态',
                    source_id: '原始证据来源 ID',
                    locator: '论文或报告位置',
                    previous_id: '前作 D-编号（可选）',
                  }).map(([key, label]) => (
                    <Field
                      key={key}
                      label={label}
                      value={draft.ai_science[key]}
                      onChange={(v) => field('ai_science', { ...draft.ai_science, [key]: v })}
                    />
                  ))}
                </>
              )}
            </fieldset>
          )}
          {kind === 'news' && (
            <SourceReadingEditor
              value={draft.source_reading}
              sources={sources}
              onChange={(v) => field('source_reading', v)}
            />
          )}
          {!(kind === 'news' && draft.source_reading) && (
            <>
              <h3>FieldToFit 解读</h3>
              <p>每条说明是什么、为什么值得关注，并指向具体材料。不要把整理意见写成实测结论。</p>
              {interpretations.map((p: Obj, i: number) => (
                <fieldset key={i}>
                  <legend>观点 {i + 1}</legend>
                  <Field
                    label="观点标题"
                    value={p.title}
                    onChange={(v) =>
                      field(
                        'interpretation',
                        interpretations.map((x: Obj, j: number) => (j === i ? { ...x, title: v } : x)),
                      )
                    }
                  />
                  <Field
                    label="具体解读"
                    value={p.text}
                    multiline
                    onChange={(v) =>
                      field(
                        'interpretation',
                        interpretations.map((x: Obj, j: number) => (j === i ? { ...x, text: v } : x)),
                      )
                    }
                  />
                  {kind === 'news' && (
                    <>
                      <Field
                        label="来源编号（逗号分隔）"
                        value={(p.source_ids || []).join(', ')}
                        onChange={(v) =>
                          field(
                            'interpretation',
                            interpretations.map((x: Obj, j: number) =>
                              j === i
                                ? {
                                    ...x,
                                    source_ids: v
                                      .split(',')
                                      .map((s) => s.trim())
                                      .filter(Boolean),
                                  }
                                : x,
                            ),
                          )
                        }
                      />
                      <Field
                        label="原文定位（小节、段落或标题）"
                        value={p.locator}
                        onChange={(v) =>
                          field(
                            'interpretation',
                            interpretations.map((x: Obj, j: number) => (j === i ? { ...x, locator: v } : x)),
                          )
                        }
                      />
                    </>
                  )}
                  <button
                    className="text-button"
                    onClick={() =>
                      field(
                        'interpretation',
                        interpretations.filter((_: Obj, j: number) => j !== i),
                      )
                    }
                  >
                    移除观点
                  </button>
                </fieldset>
              ))}
              <button
                className="button"
                onClick={() =>
                  field('interpretation', [
                    ...interpretations,
                    { title: '', text: '', ...(kind === 'news' ? { source_ids: [], locator: '' } : {}) },
                  ])
                }
              >
                添加观点
              </button>
            </>
          )}
          <h3>公开出处</h3>
          {sources.map((s: Obj, i: number) => (
            <fieldset key={i}>
              <legend>来源 {i + 1}</legend>
              {(kind === 'news' ? ['id', 'title', 'url'] : ['title', 'url']).map((k) => (
                <Field
                  key={k}
                  label={{ id: '来源编号', title: '来源标题', url: 'HTTPS 原文链接' }[k]!}
                  value={s[k]}
                  onChange={(v) =>
                    field(
                      'sources',
                      sources.map((x: Obj, j: number) => (i === j ? { ...x, [k]: v } : x)),
                    )
                  }
                />
              ))}
              <p className="muted">公开端标明仅链接，不宣称已提供完整原文。</p>
              <button
                className="text-button"
                onClick={() =>
                  field(
                    'sources',
                    sources.filter((_: Obj, j: number) => j !== i),
                  )
                }
              >
                移除来源
              </button>
            </fieldset>
          ))}
          <button
            className="button"
            onClick={() =>
              field('sources', [
                ...sources,
                {
                  ...(kind === 'news' ? { id: 'source-' + (sources.length + 1) } : {}),
                  title: '',
                  url: '',
                  coverage: 'link_only',
                },
              ])
            }
          >
            添加来源
          </button>
        </>
      )}
    </>
  );
}
function JsonField({
  label,
  value,
  onChange,
  onPending,
  validate,
}: {
  label: string;
  value: any;
  onChange: (v: any) => void;
  onPending: (v: boolean) => void;
  validate?: (value: Obj) => boolean;
}) {
  const { pick } = useWorkspace();
  const [raw, setRaw] = useState(JSON.stringify(value ?? null, null, 2)),
    [error, setError] = useState('');
  useEffect(() => {
    setRaw(JSON.stringify(value ?? null, null, 2));
    setError('');
  }, [value]);
  return (
    <details className="management-json">
      <summary>{label}</summary>
      <textarea
        rows={12}
        aria-label={label}
        value={raw}
        onChange={(e) => {
          setRaw(e.target.value);
          onPending(true);
          setError('未应用，请先检查并应用这部分修改');
        }}
      />
      <button
        className="button"
        onClick={() => {
          try {
            const parsed = JSON.parse(raw);
            if (validate && !validate(parsed)) {
              setError(
                pick(
                  '数据结构不符，未应用。请核对两个来源、模型列表和旗舰配置。',
                  'Data not applied. Check the two sources, model lists and flagship settings.',
                ),
              );
              return;
            }
            onChange(parsed);
            onPending(false);
            setError('');
          } catch {
            setError('JSON 格式有误，未应用');
          }
        }}
      >
        应用这部分修改
      </button>
      <button
        className="text-button"
        onClick={() => {
          setRaw(JSON.stringify(value ?? null, null, 2));
          setError('');
          onPending(false);
        }}
      >
        放弃这部分输入
      </button>
      <ErrorLine error={error} />
    </details>
  );
}
function BlockEditor({ blocks, onChange }: { blocks: Obj[]; onChange: (v: Obj[]) => void }) {
  const update = (i: number, v: Obj) => onChange(blocks.map((b, j) => (i === j ? v : b)));
  return (
    <>
      <h3>版本与采用资料</h3>
      {blocks.map((b, i) => (
        <fieldset key={i}>
          <legend>
            {b.kind === 'table' ? '资料表格' : '说明段落'} {i + 1}
          </legend>
          {b.kind === 'paragraph' ? (
            <Field label="正文" value={b.text} multiline onChange={(v) => update(i, { ...b, text: v })} />
          ) : (
            <>
              <div className="management-table-scroll">
                <table>
                  <thead>
                    <tr>
                      {b.columns.map((c: string, j: number) => (
                        <th key={j}>
                          <input
                            aria-label={'表头 ' + (j + 1)}
                            value={c}
                            onChange={(e) =>
                              update(i, {
                                ...b,
                                columns: b.columns.map((x: string, k: number) => (j === k ? e.target.value : x)),
                              })
                            }
                          />
                        </th>
                      ))}
                    </tr>
                  </thead>
                  <tbody>
                    {b.rows.map((row: string[], r: number) => (
                      <tr key={r}>
                        {row.map((v, j) => (
                          <td key={j}>
                            <textarea
                              aria-label={`第 ${r + 1} 行第 ${j + 1} 列`}
                              rows={3}
                              value={v}
                              onChange={(e) =>
                                update(i, {
                                  ...b,
                                  rows: b.rows.map((x: string[], k: number) =>
                                    k === r ? x.map((y: string, c: number) => (c === j ? e.target.value : y)) : x,
                                  ),
                                })
                              }
                            />
                          </td>
                        ))}
                        <td>
                          <button
                            className="text-button"
                            onClick={() =>
                              update(i, { ...b, rows: b.rows.filter((_: unknown, k: number) => k !== r) })
                            }
                          >
                            删行
                          </button>
                        </td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
              <div className="platform-actions">
                <button
                  className="button"
                  onClick={() => update(i, { ...b, rows: [...b.rows, b.columns.map(() => '')] })}
                >
                  添加行
                </button>
                <button
                  className="button"
                  onClick={() =>
                    update(i, {
                      ...b,
                      columns: [...b.columns, '新列'],
                      rows: b.rows.map((r: string[]) => [...r, '']),
                    })
                  }
                >
                  添加列
                </button>
                <button
                  className="button"
                  disabled={b.columns.length < 2}
                  onClick={() =>
                    update(i, {
                      ...b,
                      columns: b.columns.slice(0, -1),
                      rows: b.rows.map((r: string[]) => r.slice(0, -1)),
                    })
                  }
                >
                  移除末列
                </button>
              </div>
            </>
          )}
          <div className="platform-actions">
            <button
              className="text-button"
              disabled={!i}
              onClick={() => {
                const v = [...blocks];
                [v[i - 1], v[i]] = [v[i], v[i - 1]];
                onChange(v);
              }}
            >
              上移
            </button>
            <button className="text-button" onClick={() => onChange(blocks.filter((_, j) => j !== i))}>
              移除此块
            </button>
          </div>
        </fieldset>
      ))}
      <div className="platform-actions">
        <button className="button" onClick={() => onChange([...blocks, { kind: 'paragraph', text: '' }])}>
          添加段落
        </button>
        <button
          className="button"
          onClick={() =>
            onChange([
              ...blocks,
              { kind: 'table', columns: ['版本或项目', '主要变化', '使用条件与出处'], rows: [['', '', '']] },
            ])
          }
        >
          添加表格
        </button>
      </div>
    </>
  );
}
function ChartEditor({ draft, onChange }: { draft: Obj; onChange: (v: Obj) => void }) {
  const [active, setActive] = useState('artificial-analysis'),
    [q, setQ] = useState(''),
    [page, setPage] = useState(0),
    [focus, setFocus] = useState('');
  const landscape = draft.landscape,
    source = landscape.sources.find((s: Obj) => s.id === active),
    catalog = draft.flagships;
  const all = [...source.points, ...source.not_plotted, ...source.undated],
    rows = all.filter((p: Obj) =>
      (p.name + ' ' + p.organization + ' ' + p.configuration).toLowerCase().includes(q.toLowerCase()),
    );
  const sourceChange = (s: Obj) =>
    onChange({
      ...draft,
      landscape: { ...landscape, sources: landscape.sources.map((x: Obj) => (x.id === active ? s : x)) },
    });
  const model = all.find((p: Obj) => p.id === focus);
  const modelChange = (p: Obj) => {
    const allRows = all.map((x: Obj) => (x.id === focus ? p : x)),
      points: Obj[] = [],
      missing: Obj[] = [],
      undated: Obj[] = [];
    for (const x of allRows) {
      const reasons = [];
      if (x.score == null) reasons.push('missing_score');
      if (x.price == null) reasons.push('missing_price');
      else if (x.price <= 0) reasons.push('nonpositive_price');
      if (!x.release_date) undated.push(x);
      else if (reasons.length) missing.push({ ...x, missing: reasons });
      else {
        const { missing: _, ...clean } = x;
        points.push(clean);
      }
    }
    sourceChange({
      ...source,
      points,
      not_plotted: missing,
      undated,
      coverage: {
        ...source.coverage,
        plotted: points.length,
        missing_coordinates: missing.length,
        released_2026: points.length + missing.length,
        unconfirmed_date: undated.length,
        source_models: allRows.length + source.coverage.outside_year,
      },
    });
  };
  const flagship = (index: number, patch: Obj) =>
    onChange({
      ...draft,
      flagships: {
        ...catalog,
        models: catalog.models.map((x: Obj, i: number) => (i === index ? { ...x, ...patch } : x)),
      },
    });
  return (
    <>
      <div className="platform-actions">
        {landscape.sources.map((s: Obj) => (
          <button
            key={s.id}
            className={'button ' + (active === s.id ? 'primary' : '')}
            onClick={() => {
              setActive(s.id);
              setPage(0);
              setFocus('');
            }}
          >
            {s.name}
          </button>
        ))}
      </div>
      <p>
        当前坐标：{source.score_label} × {source.price_label}。保留各来源口径，缺失数据不填估计值。
      </p>
      <div className="management-filters">
        <Field
          label="核对日期"
          type="date"
          value={source.checked_at}
          onChange={(v) => sourceChange({ ...source, checked_at: v })}
        />
        <Field
          label="来源更新日期（未知留空）"
          type="date"
          value={source.source_updated_at}
          onChange={(v) => sourceChange({ ...source, source_updated_at: v || null })}
        />
      </div>
      <Field
        label="来源链接"
        value={source.source_url}
        onChange={(v) => sourceChange({ ...source, source_url: v })}
      />
      <Field
        label="查找模型或公司"
        value={q}
        onChange={(v) => {
          setQ(v);
          setPage(0);
        }}
      />
      <div className="management-table-scroll">
        <table>
          <thead>
            <tr>
              <th>来源模型名称 / 公司</th>
              <th>能力分</th>
              <th>价格</th>
              <th>发布日期</th>
            </tr>
          </thead>
          <tbody>
            {rows.slice(page * 20, page * 20 + 20).map((p: Obj) => (
              <tr key={p.id}>
                <td>
                  <button className="text-button" onClick={() => setFocus(p.id)}>
                    {p.name}
                  </button>
                  <small style={{ display: 'block' }}>{p.organization}</small>
                </td>
                <td>{p.score ?? '缺失'}</td>
                <td>{p.price ?? '缺失'}</td>
                <td>{p.release_date || '未确认'}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
      <div className="management-pager">
        <span>筛选后 {rows.length} 个配置</span>
        <button className="button" disabled={!page} onClick={() => setPage((n) => n - 1)}>
          上一页模型
        </button>
        <button className="button" disabled={(page + 1) * 20 >= rows.length} onClick={() => setPage((n) => n + 1)}>
          下一页模型
        </button>
      </div>
      {model && (
        <fieldset>
          <legend>编辑 {model.name}</legend>
          <Field
            label="来源中的模型名称"
            value={model.name}
            onChange={(v) => modelChange({ ...model, name: v })}
          />
          <Field
            label="配置说明"
            value={model.configuration}
            onChange={(v) => modelChange({ ...model, configuration: v })}
          />
          <div className="management-filters">
            <Field
              label="能力分（缺失留空）"
              type="number"
              value={model.score}
              onChange={(v) => modelChange({ ...model, score: v === '' ? null : Number(v) })}
            />
            <Field
              label="价格（缺失留空）"
              type="number"
              value={model.price}
              onChange={(v) => modelChange({ ...model, price: v === '' ? null : Number(v) })}
            />
            <Field
              label="发布日期"
              type="date"
              value={model.release_date}
              onChange={(v) => modelChange({ ...model, release_date: v || null })}
            />
          </div>
          {[
            ['score_url', '能力分出处'],
            ['price_url', '价格出处'],
            ['date_url', '发布日期出处'],
          ].map(([k, v]) => (
            <Field key={k} label={v} value={model[k]} onChange={(v) => modelChange({ ...model, [k]: v })} />
          ))}
          <label>
            日期依据
            <select
              value={model.date_basis || ''}
              onChange={(e) => modelChange({ ...model, date_basis: e.target.value })}
            >
              <option value="">未确认</option>
              {[
                ['source_release_date', '来源发布日期'],
                ['matched_model_release', '匹配模型发布'],
                ['source_version_date', '来源版本日期'],
                ['official_release', '官方发布'],
              ].map(([k, v]) => (
                <option key={k} value={k}>
                  {v}
                </option>
              ))}
            </select>
          </label>
          <p className="muted">置信区间、估计分和新增模型可通过下方完整快照或 AI 导入维护，再统一校验。</p>
        </fieldset>
      )}
      <details>
        <summary>各家旗舰配置 · {source.name}</summary>
        <Field
          label="旗舰名单核对日期"
          type="date"
          value={catalog.reviewed_at}
          onChange={(v) => onChange({ ...draft, flagships: { ...catalog, reviewed_at: v } })}
        />
        {catalog.models.map((m: Obj, i: number) => (
          <fieldset key={m.company}>
            <legend>{m.company}</legend>
            <Field label="当前旗舰系列" value={m.family} onChange={(v) => flagship(i, { family: v })} />
            <label>
              来源代表配置
              <select
                value={m.ids[active] || ''}
                onChange={(e) => flagship(i, { ids: { ...m.ids, [active]: e.target.value || null } })}
              >
                <option value="">来源未收录</option>
                {all
                  .filter((p: Obj) => p.organization === m.company)
                  .map((p: Obj) => (
                    <option value={p.id} key={p.id}>
                      {p.name}
                      {p.release_date ? '' : '（日期未确认）'}
                    </option>
                  ))}
              </select>
            </label>
            <Field
              label="选取依据链接"
              value={m.evidence_url}
              onChange={(v) => flagship(i, { evidence_url: v })}
            />
          </fieldset>
        ))}
      </details>
    </>
  );
}
