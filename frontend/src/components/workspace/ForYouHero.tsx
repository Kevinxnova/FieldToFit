import { useEffect, useRef } from 'react';
import { readingGroups } from './readingGroups';
import { Link, useLocation } from '@fieldtofit/locale/router';
import { searchPages } from '../../search';
import { useWorkspace } from './UI';
import type { DailyPreviewData } from './DailyPreview';

type Props = {
  onRead: () => void;
  daily?: DailyPreviewData;
  highlight?: {id: string; title: string};
};

function FirstStory({ daily, highlight }: Pick<Props, 'daily' | 'highlight'>) {
  const { pick } = useWorkspace();
  const issue = daily?.issue;
  const story = issue?.highlights[0];
  if (!daily) return null;
  return <div className="home-lead">
    {issue && story ? <>
      <span>{issue.kind === 'review_sample' ? pick('晚间审阅样刊','Evening review sample') : pick('AI 日报', 'AI Daily')} · <time dateTime={issue.date}>{issue.date}</time></span>
      <Link to={issue.path+'?revision='+issue.publication.revision+'#daily-story-'+story.id}>
        {story.highlight_title || story.title}
      </Link>
    </> : highlight ? <>
      <span>{pick('近期精选','Recent highlights')}</span>
      <Link to={'/news/'+highlight.id}>{highlight.title}</Link>
    </> : <span>{pick('暂无已审精选。','No reviewed highlights yet.')}</span>}
  </div>;
}

/** Keep reading controls independent of the optional decorative renderer. */
export function ForYouHero({ onRead, daily, highlight }: Props) {
  const { pick } = useWorkspace();
  const art = useRef<HTMLDivElement>(null);
  const canvas = useRef<HTMLCanvasElement>(null);
  const globe = useRef<HTMLButtonElement>(null);
  const ready = !!daily;
  useEffect(() => {
    const element = art.current;
    if (!ready || !element || !('IntersectionObserver' in window)) return;
    const motion = matchMedia('(prefers-reduced-motion: reduce)');
    let visible = false, loading = false, disposed = false;
    let destroy: (() => void) | undefined;
    function activate() {
      if (disposed || loading || destroy || !visible || motion.matches || document.hidden) return;
      loading = true;
      void import('./forYouScene').then(({ mountForYouScene }) => {
        loading = false;
        if (!disposed && visible && !motion.matches && !document.hidden && art.current && canvas.current && globe.current) {
          destroy = mountForYouScene(art.current, canvas.current, globe.current);
        }
      }).catch(() => { /* Keep the poster and the ordinary reading links. */ });
    }
    const observer = new IntersectionObserver(([entry]) => {
      visible = entry.isIntersecting;
      activate();
    });
    observer.observe(element);
    motion.addEventListener('change', activate);
    document.addEventListener('visibilitychange', activate);
    return () => {
      disposed = true;
      observer.disconnect();
      motion.removeEventListener('change', activate);
      document.removeEventListener('visibilitychange', activate);
      destroy?.();
    };
  }, [ready]);
  const { search } = useLocation();
  return <header className="for-you-hero">
    <div className="for-you-hero-banner">
      <div ref={art} className="for-you-scene">
        <img className="for-you-scene-poster" src="/assets/for-you-scene/poster.webp" width="1100" height="525" alt="" fetchPriority="high" />
        <canvas ref={canvas} className="for-you-scene-canvas" aria-hidden="true" />
        <button ref={globe} className="for-you-scene-target" type="button" aria-label={pick('激发球体能量波', 'Send an energy wave through the sphere')} disabled />
      </div>
      <div className="for-you-hero-shade" />
      <div className="for-you-hero-intro">
        <p className="for-you-hero-eyebrow">FOR YOU · {pick('给你看', 'CURATED READING')}</p>
        <h1>{pick(...searchPages['/for-you'].heading)}</h1>
        <p className="for-you-hero-summary">{pick(...searchPages['/for-you'].description)}</p>
        <p className="for-you-hero-meta"><span>{pick('每日检查来源 · 内容经审核更新', 'Daily source checks · Reviewed updates')}</span><Link to="/about">{pick('为什么做 FieldToFit', 'Why FieldToFit')} ↗</Link></p>
      </div>
    </div>
    <FirstStory daily={daily} highlight={highlight}/>
    <nav className="for-you-hero-links" aria-label={pick('阅读入口', 'Reading sections')}>
      {readingGroups.map(({title, items}, index) => (
        <div key={items[0].anchor}>
          <Link className="hero-group" to={'/for-you'+search+'#'+items[0].anchor} onClick={onRead}>
            <span className="for-you-hero-number" aria-hidden="true">0{index + 1}</span>
            <strong>{pick(...title)}</strong><span className="for-you-hero-arrow" aria-hidden="true">↓</span>
          </Link>
          <div className="hero-shortcuts">
            {items.map(item => item.short &&
              <Link key={item.anchor} to={item.path} onClick={onRead}>{pick(...item.short)}</Link>
            )}
          </div>
        </div>
      ))}
    </nav>
  </header>;
}
