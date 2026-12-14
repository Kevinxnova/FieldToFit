import { currentLanguage } from '../../locale/language';
export const api = '/v1/admin/workspace';
export const kinds: Record<string, string> = { news: '近期动态', watch: '持续关注', charts: '模型图表' };
export const types: Record<string, string> = {
  model: '模型',
  tool: '工具',
  agent: 'Agent',
  skill: 'Skill',
  harness: 'Harness',
};
export const states: Record<string, string> = {
  completed: '已完成发布',
  pending: '待审阅',
  selected: '已加入待整理',
  deferred: '稍后处理',
  ignored: '已忽略',
  draft: '草稿',
  published: '已发布',
  changed: '有未发布修改',
  withdrawn: '已下架',
  reviewing: '处理中',
  ready: '待修订',
  publishing: '待发布',
  resolved: '已解决',
  declined: '暂不处理',
};
export type Obj = Record<string, any>;
export type Item = {
  english: { state: string; source_hash: string; fields: Record<string, string>; missing: string[] };
  kind: string;
  id: string;
  draft: Obj;
  published: Obj | null;
  draft_version: number;
  source_materials: Obj[];
  materials_fingerprint: string;
  history: Obj[];
  has_changes: boolean;
  state: string;
};
export function download(value: unknown, name: string) {
  const url = URL.createObjectURL(new Blob([JSON.stringify(value, null, 2)], { type: 'application/json' }));
  const a = document.createElement('a');
  a.href = url;
  a.download = name + '.json';
  a.click();
  setTimeout(() => URL.revokeObjectURL(url), 1000);
}
export function dateTime(s: string) {
  if (!s) return '未记录';
  if (/^\d{4}-\d{2}-\d{2}$/.test(s)) return s + '（来源仅给出日期）';
  const d = new Date(/Z|[+]\d\d:/.test(s) ? s : s.replace(' ', 'T') + 'Z');
  return Number.isNaN(d.valueOf())
    ? s
    : d.toLocaleString(currentLanguage() === 'en' ? 'en-GB' : 'zh-CN', { timeZone: 'Asia/Shanghai' });
}
export function ErrorLine({ error }: { error: string }) {
  return error ? (
    <p className="error-text" role="alert">
      {error}
    </p>
  ) : null;
}
export function Field({
  label,
  value,
  onChange,
  multiline = false,
  type = 'text',
}: {
  label: string;
  value: any;
  onChange: (v: string) => void;
  multiline?: boolean;
  type?: string;
}) {
  return (
    <label className="management-field">
      <span>{label}</span>
      {multiline ? (
        <textarea aria-label={label} rows={3} value={value ?? ''} onChange={(e) => onChange(e.target.value)} />
      ) : (
        <input aria-label={label} type={type} value={value ?? ''} onChange={(e) => onChange(e.target.value)} />
      )}
    </label>
  );
}
