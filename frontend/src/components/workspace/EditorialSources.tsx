import { dateTime, type Item } from './editorialShared';

export function EditorialSources({
  item,
  disabled,
  exportFile,
  importFile,
  restore,
}: {
  item: Item;
  disabled: boolean;
  exportFile: () => void;
  importFile: (file: File) => void;
  restore: (seq: number) => void;
}) {
  return (
    <aside className="management-editor-side">
      <section>
        <h3>本地 AI 整理</h3>
        <p>导出草稿和已保存的来源材料，交给你的 AI 编辑后导回。摘要会明确标注，不冒充完整原文。</p>
        <button className="button" disabled={disabled} onClick={exportFile}>
          导出给本地 AI
        </button>
        <label className="management-field">
          <span>导入整理结果（只保存草稿）</span>
          <input
            type="file"
            accept="application/json,.json"
            disabled={disabled}
            onChange={(e) => {
              const file = e.target.files?.[0];
              e.target.value = '';
              if (file) importFile(file);
            }}
          />
        </label>
      </section>
      <section>
        <h3>已有采集材料</h3>
        {item.source_materials.length === 0 ? (
          <p>当前条目来自版本化内容。请按照编辑区公开出处核对材料。</p>
        ) : (
          item.source_materials.map((m, i) => (
            <details key={i}>
              <summary>
                {m.title} · {m.coverage}
              </summary>
              <a href={m.url} target="_blank" rel="noreferrer">
                来源 ↗
              </a>
              <p>{m.locator}</p>
              <pre data-original-language="source">{m.body}</pre>
            </details>
          ))
        )}
      </section>
      <section>
        <h3>发布记录</h3>
        <p className="muted">内部处理备注（保留输入语言）</p>
        {item.history.length === 0 ? (
          <p>尚无新的发布记录；迁移前版本保存在内容库备份和 Git 历史。</p>
        ) : (
          item.history.map((h) => (
            <div key={h.seq}>
              <p>
                r{h.seq} · {dateTime(h.created_at)} ·{' '}
                {h.action === 'withdraw'
                  ? '下架'
                  : h.action === 'import'
                    ? '迁入原始版本'
                    : h.action === 'hot_card_rotation'
                      ? '首页轮换'
                      : '发布'}
              </p>
              <p data-original-language="user">{h.reason}</p>
              <button className="text-button" disabled={disabled} onClick={() => restore(h.seq)}>
                恢复此版到草稿
              </button>
            </div>
          ))
        )}
      </section>
    </aside>
  );
}
