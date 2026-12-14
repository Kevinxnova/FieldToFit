import type { ReactNode } from 'react';
import { Link } from '@fieldtofit/locale/router';
import type { NewsItem, ReportSelection } from './NewsReading';
import type { TechnicalMap } from './TechnicalMaps';
import { useWorkspace } from './UI';
import './technical-maps.css';

export const publicationTime=(value?:string|null)=>value?new Intl.DateTimeFormat('sv-SE',{timeZone:'Asia/Shanghai',year:'numeric',month:'2-digit',day:'2-digit',hour:'2-digit',minute:'2-digit',hour12:false}).format(new Date(value)):'';
export function mapThumbnail(map:TechnicalMap){return map.source_reading?map.source_reading.blocks.find(b=>b.kind==='figure'&&b.display==='embedded'):map.reading?.findings.flatMap(f=>f.blocks).find(b=>b.kind==='figure');}

// The editorial preview supplies its graph and full report reader. The home
// cards only need the thumbnail, headline, dates and link.
type Props = {
  items: NewsItem[];
  selection?: ReportSelection;
  home?: boolean;
  renderPreview?: (map: TechnicalMap, sources: NewsItem['sources']) => ReactNode;
};

export function MapCardList({ items, selection, home, renderPreview }: Props) {
  const { pick } = useWorkspace();
  const all = items.filter(item => item.technical_map);
  const ids = selection?.ids || all.slice(0, 4).map(item => item.id);
  const maps = renderPreview ? all : ids.flatMap(id => all.filter(item => item.id === id));
  if (!all.length && !home) return null;
  return <section className="technical-maps">
    <div className="platform-section-heading">
      <h3 id="technical-evolution-maps" tabIndex={-1}>{pick('技术报告精选&分析','Selected Technical Reports & Analysis')}</h3>
      {!renderPreview && <Link to="/maps">{pick('全部精选与历史索引','All reports and history')} →</Link>}
    </div>
    <p>{pick('精选原始报告，读懂核心结论、证据和适用边界。','Read selected original reports for their core findings, evidence and limits.')}</p>
    <div className="map-cards">{maps.slice(0, 4).map(item => {
      const map = item.technical_map!;
      const thumb = mapThumbnail(map);
      const image = thumb && <img width="778" height="447" src={thumb.image_url} alt={thumb.alt} loading="lazy"/>;
      const to = '/maps/' + map.slug;
      const selectedAt = item.publication?.report_selected_at || item.publication?.first_published_at;
      return <article key={item.id}>
        {image && (renderPreview
          ? <div className="map-card-figure">{image}</div>
          : <Link to={to} className="map-card-figure">{image}</Link>)}
        <p className="platform-eyebrow">{home ? item.organization : map.focus}</p>
        <h4>{renderPreview ? map.question : <Link to={to}>{map.question}</Link>}</h4>
        <p>{map.takeaway}</p>
        {!home && <>
          <p className="muted map-card-caution">{map.caution}</p>
          <p className="map-update"><strong>{pick('本次变化：','This revision: ')}</strong>{map.change_summary}</p>
        </>}
        <p className="muted">
          {pick('主报告首次发布：','Report first released: ')}{map.reports[0]?.first_published_at} · {pick('本站精选：','Selected here: ')}
          {publicationTime(selectedAt).slice(0,10) || pick('历史日期未记录','Historical date unavailable')}
        </p>
        {renderPreview?.(map, item.sources)}
      </article>;
    })}</div>
    {!maps.length && <p>{pick('暂无已审报告。','No reviewed reports yet.')}</p>}
  </section>;
}
