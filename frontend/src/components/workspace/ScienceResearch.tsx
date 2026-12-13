import { Link, useSearchParams } from '@fieldtofit/locale/router';
import { contentPath } from '../../search';
import { useWorkspace, SourceLink } from './UI';
import { ScienceHandoff } from './ScienceHandoff';
import type { NewsItem } from './NewsReading';
import './science-research.css';

export function ScienceList({items, archive=false}:{items:NewsItem[];archive?:boolean}) {
  const {pick}=useWorkspace();
  const [params,setParams]=useSearchParams();
  const field=archive && params.get('field'), org=archive && params.get('org');
  const results=items.filter(item=>item.ai_science && (!field || item.ai_science.field===field) && (!org || item.organization===org));
  function filter(key:string,value:string) {
    setParams(current=>{
      if(value) current.set(key,value); else current.delete(key);
      return current;
    });
  }
  return <>
    {archive && <div className="company-topic-filters">
      <label>{pick('学科','Field')}<select value={field||''} onChange={e=>filter('field',e.target.value)}>
        <option value="">{pick('全部学科','All fields')}</option><option value="math">{pick('数学','Mathematics')}</option><option value="physics">{pick('物理','Physics')}</option>
      </select></label>
      <label>{pick('机构','Institution')}<select value={org||''} onChange={e=>filter('org',e.target.value)}>
        <option value="">{pick('全部机构','All institutions')}</option>{['OpenAI','Anthropic','Google DeepMind'].map(name=><option key={name}>{name}</option>)}
      </select></label>
    </div>}
    {results.length ? <ul className="science-timeline">{results.map(item=><li key={item.id} id={'science-'+item.id} tabIndex={-1}>
      <small><time>{item.source_published_at}</time> · {item.organization} · {item.ai_science?.field==='math'?pick('数学','Mathematics'):pick('物理','Physics')}</small>
      <h3><Link to={contentPath(item.id)}>{item.title}</Link></h3><p>{item.summary}</p>
      {item.ai_science?.previous_id && <Link to={contentPath(item.ai_science.previous_id)}>{pick('相关前作','Previous study')} · {item.ai_science.previous_id}</Link>}
    </li>)}</ul>:<p className="section-empty">{field||org?pick('当前筛选没有匹配研究。','No studies match these filters.'):pick('暂无已审发布的研究。','No reviewed studies published yet.')}</p>}
  </>;
}

export function ScienceDetail({item,revision,reload}:{item:NewsItem;revision?:string;reload:()=>void}) {
  const {pick}=useWorkspace(), science=item.ai_science;
  if(!science) return null;
  const source=item.sources.find(entry=>entry.id===science.source_id);
  return <section className="science-detail">
    <Link to="/for-you/ai-science">{pick('AI科学研究','AI science research')}</Link>
    <h3>{science.question}</h3>
    <ol className="science-steps">{[
      [pick('研究分工','Contributions'),science.contribution],
      [pick('研究方法','Method'),science.method],
      [pick('结果验证','Verification'),science.verification]
    ].map(([label,value])=><li key={label}><strong>{label}</strong><p>{value}</p></li>)}</ol>
    <p><strong>{pick('适用边界','Limitations')}</strong> · {science.limits}</p>
    <p>{science.status} · {science.locator} {source&&<SourceLink url={source.url}>{source.title}</SourceLink>}</p>
    {science.previous_id&&<Link to={contentPath(science.previous_id)}>{pick('相关前作','Previous study')} · {science.previous_id}</Link>}
    {revision && <ScienceHandoff id={item.id} previousId={science.previous_id} revision={revision} reload={reload}/>}
  </section>;
}
