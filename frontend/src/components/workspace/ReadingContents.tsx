import { readingGroups } from './readingGroups';
import { hasReadingPosition } from './readingPosition';
import { publicContentLink } from '../../search';
import { useEffect, useRef, useState } from 'react';
import { Link, useLocation, useNavigationType } from '@fieldtofit/locale/router';
import { useWorkspace } from './UI';
export type ReadingAnchor = { id:string;title:string };
export function ReadingContents({news,newsTotal,codexProgress=false,technicalMaps=false,resources,resourceTotal,loading,filtered,groups=[],home=false}:{home?:boolean;groups?:{id:string;title:string;items:ReadingAnchor[]}[];news:ReadingAnchor[];newsTotal:number|null;codexProgress?:boolean;technicalMaps?:boolean;resources:ReadingAnchor[];resourceTotal:number|null;loading:boolean;filtered:boolean}){
 const {pick}=useWorkspace(),location=useLocation(),navigation=useNavigationType();const [active,setActive]=useState('model-landscape'),[expanded,setExpanded]=useState<string|null>(null),[open,setOpen]=useState(false);
 const navigating=useRef(false);
 const button=useRef<HTMLButtonElement>(null),dialog=useRef<HTMLDialogElement>(null);
 const main=[{id:'model-landscape',title:pick('模型能力与价格','Model capability & pricing')},{id:'recent-news',title:pick('近期动态','Recent developments')},{id:'news-overview',title:pick('本期速览','At a glance')},{id:'news-releases',title:pick('发布与更新','Releases & updates')},{id:'resource-dossiers',title:pick('持续关注','Ongoing watch')},{id:'developer-projects',title:pick('开发者投稿项目','Developer-submitted projects')}];
 const cards={id:'hot-information-cards',title:pick('热点信息卡','Information cards')};
 const daily={id:'daily-preview',title:pick('AI日报','AI Daily')};
 const special={id:'news-codex-28-days',title:pick('Codex 28天进化日志','Codex: 28 Days of Progress')};
 const mapAnchor={id:'technical-evolution-maps',title:pick('技术报告精选&分析','Selected Technical Reports & Analysis')};
 const grouped = readingGroups.map(group => ({
   title: pick(...group.title),
   items: group.items.map(item => ({id: item.anchor, title: pick(...item.title)}))
 }));
 const homeAnchors = grouped.flatMap(group => group.items);
 const anchors=home?homeAnchors:[daily,...(technicalMaps?[mapAnchor]:[]),...(codexProgress?[special]:[]),cards,...main,...news,...groups,...resources];const signature=anchors.map(x=>x.id).join('|');
 const group=groups.find(g=>g.id===active||g.items.some(i=>i.id===active));
 const newsActive=['recent-news','news-overview','hot-information-cards','news-releases','news-codex-28-days','technical-evolution-maps',...news.map(n=>n.id)].includes(active);
 const chapter=home?(homeAnchors.find(a=>a.id===active)?.title||daily.title):active===daily.id?daily.title:group?group.title.replace(/\s*·\s*\d+$/,''):newsActive?main[1].title:main.find(x=>x.id===active)?.title||main[0].title;
 useEffect(()=>{let frame=0;const update=()=>{cancelAnimationFrame(frame);frame=requestAnimationFrame(()=>{let best=-Infinity,current=home?'daily-preview':'model-landscape';for(const id of signature.split('|')){const node=document.getElementById(id);if(node){const top=node.getBoundingClientRect().top;if(top<=155&&top>=best){best=top;current=id;}}}setActive(current);});};update();window.addEventListener('scroll',update,{passive:true});return()=>{cancelAnimationFrame(frame);window.removeEventListener('scroll',update);};},[signature]);
 useEffect(()=>{
   if ((navigation==='POP'||location.state?.restoreReading||location.state?.readingRestore)&&hasReadingPosition()) return;
   let id='';
   try { id=decodeURIComponent(location.hash.slice(1)); } catch { return; }
   const lookup=home&&id==='ai-lookup';
   if (!lookup&&!signature.split('|').includes(id)) return;
   const frame=requestAnimationFrame(()=>{
     const node=document.getElementById(id);
     node?.querySelectorAll('details[data-auto-expand]').forEach(d=>(d as HTMLDetailsElement).open=true);
     const target=lookup ? document.getElementById('lookup-heading') : node;
     target?.focus({preventScroll:true});
     node?.scrollIntoView({block:'start'});
     if (!lookup) setActive(id);
   });
   return ()=>cancelAnimationFrame(frame);
 },[location.hash,signature,home]);
 useEffect(()=>{const dismiss=()=>{navigating.current=true;dialog.current?.close();setOpen(false);};window.addEventListener('fieldtofit:open-more',dismiss);return()=>window.removeEventListener('fieldtofit:open-more',dismiss);},[]);
 useEffect(()=>{const media=window.matchMedia('(max-width:900px)');const change=()=>{if(!media.matches)dialog.current?.close();};media.addEventListener('change',change);return()=>media.removeEventListener('change',change);},[]);
 const close=()=>{dialog.current?.close();setOpen(false);};
 const link=(item:ReadingAnchor,top=false,count?:number|null,parent=false)=><Link key={item.id} className={(top?'reading-toc-section ':'')+(parent?'toc-parent-active':'')} to={/^(news-d-|watch-cw-)/.test(item.id) ? publicContentLink('/for-you#'+item.id) : {pathname:location.pathname,search:location.search,hash:'#'+item.id}} aria-current={active===item.id?'location':undefined} onClick={()=>{navigating.current=true;close();const target=document.getElementById(item.id);target?.querySelectorAll('details[data-auto-expand]').forEach(d=>(d as HTMLDetailsElement).open=true);target?.focus({preventScroll:true});target?.scrollIntoView({block:'start'});}}><span>{item.title}</span>{count!==undefined&&<small>{count??'—'}</small>}</Link>;
 const list=(id:string,title:string,items:ReadingAnchor[],prefix:string)=><><button className="toc-expand" aria-label={pick('展开或收起','Expand or collapse ')+title} aria-expanded={expanded===id} aria-controls={prefix+id} onClick={()=>setExpanded(v=>v===id?null:id)}>{expanded===id?'⌄':'›'}</button>{expanded===id&&<div className="reading-toc-items" id={prefix+id}>{items.map(i=>link(i))}</div>}</>;
 const nav=(prefix:string)=>home?<nav aria-label={pick('本页目录','On this page')}><p className="reading-toc-label">{pick('本页导航','ON THIS PAGE')}</p>{grouped.map(group=><div className="toc-group" key={group.title}>
   <p>{group.title}</p>{group.items.map(item=>link(item))}
 </div>)}</nav>:<nav aria-label={pick('本页目录','On this page')}><p className="reading-toc-label">{pick('本页导航','ON THIS PAGE')}</p>{link(daily,true)}{link(main[0],true)}{link(main[1],true,undefined,newsActive)}{link(main[2])}{link(cards)}{technicalMaps&&link(mapAnchor)}{codexProgress&&link(special)}<div className="toc-row">{link(main[3],false,newsTotal,news.some(n=>n.id===active))}{list('news',main[3].title,news,prefix)}</div>{link(main[4],true,loading?null:resourceTotal,!!group)}{filtered&&<p className="muted">{pick('当前筛选结果','Filtered results')}</p>}{groups.map(g=><div className="toc-row" key={g.id}>{link({...g,title:g.title.replace(/\s*·\s*\d+$/,'')},false,g.items.length,group?.id===g.id)}{list(g.id,g.title,g.items,prefix)}</div>)}{loading&&<p role="status">{pick('正在读取目录…','Loading…')}</p>}{!loading&&resourceTotal===0&&<p className="muted">{pick('没有匹配资料','No matching profiles')}</p>}{link(main[5],true)}</nav>;
 return <aside className="reading-toc"><button ref={button} className="reading-toc-toggle" aria-expanded={open} aria-controls="reading-toc-drawer" onClick={()=>{window.dispatchEvent(new Event('fieldtofit:open-contents'));navigating.current=false;setOpen(true);dialog.current?.showModal();}}><span>{pick('目录','Contents')} · {chapter}</span><span>☰</span></button><div className="toc-desktop">{nav('desktop-')}</div><dialog ref={dialog} id="reading-toc-drawer" className="toc-drawer" aria-label={pick('本页目录','On this page')} onClose={()=>{setOpen(false);if(!navigating.current)button.current?.focus();navigating.current=false;}}><div className="toc-drawer-heading"><strong>{pick('本页导航','On this page')}</strong><button className="text-button" onClick={close}>{pick('关闭目录','Close contents')}</button></div>{nav('mobile-')}</dialog></aside>;
}
