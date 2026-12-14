// Run against daily-preview_server.py with the production build. No request
// interception: Playwright routing disables the HTTP cache we want to measure.
const { chromium } = require(process.env.PLAYWRIGHT_MODULE || 'playwright');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const origin = 'http://127.0.0.1:18065';
const runs = Number(process.env.HOME_RUNS || 10);
const baseline = process.argv.includes('--baseline');
const output = process.env.READING_OUTPUT;
const results = [];
const failures = [];

function observe() {
  const start = performance.now.bind(performance);
  const sample = window.homeMetrics = {};
  const visible = link => {
    const r = link.getBoundingClientRect();
    if (!r.width || !r.height || r.top < 0 || r.bottom > innerHeight || r.right > innerWidth) return false;
    return link.contains(document.elementFromPoint(r.x + r.width/2, r.y + r.height/2));
  };
  const tick = () => {
    const lead = document.querySelector('.home-lead a, #daily-preview h4 a');
    if (lead && visible(lead)) {
      sample.title ??= Math.round(start());
      sample.firstY ??= Math.round(lead.getBoundingClientRect().top);
    }
    const app = document.querySelector('.for-you-home');
    if (app && app.querySelectorAll('.hero-group[href]').length === 4 &&
        app.querySelector('.lookup-field input:enabled') && app.querySelector('.follow-panel button:enabled')) {
      sample.controls = Math.round(start());
      return;
    }
    requestAnimationFrame(tick);
  };
  requestAnimationFrame(tick);
}

async function visit(page, url, key, iteration) {
  await page.goto(url, {waitUntil:'commit'});
  await page.waitForFunction(() => window.homeMetrics?.controls);
  // On a repeat visit Chromium can display cached pixels before finishing
  // the poster's conditional GET. Read the request count after it settles.
  await page.waitForFunction(() => document.querySelector('.for-you-scene-poster')?.naturalWidth &&
    performance.getEntriesByType('resource').some(e=>e.name.endsWith('/poster.webp')) &&
    performance.getEntriesByName('first-contentful-paint').length);
  const data = await page.evaluate(async () => {
    await new Promise(resolve => requestAnimationFrame(() => requestAnimationFrame(resolve)));
    const nav = performance.getEntriesByType('navigation')[0];
    const lead = document.querySelector('.home-lead a, #daily-preview h4 a');
    const box = lead.getBoundingClientRect();
    const timing = nav.serverTiming.filter(t=>t.name==='reading_revision');
    const resources = performance.getEntriesByType('resource');
    const assets = resources.filter(e=>new URL(e.name).pathname.startsWith('/assets/'));
    const scripts = assets.filter(e=>/\.(js|css)$/.test(e.name));
    const m = window.homeMetrics;
    const fcp = Math.round(performance.getEntriesByName('first-contentful-paint')[0].startTime);
    return {...m, keyUrl:location.pathname, ttfb:Math.round(nav.responseStart), fcp,
      title:m.title == null ? null : Math.max(m.title, fcp),
      controls:Math.max(m.controls, fcp),
      revision:timing.length ? timing.reduce((s,t)=>s+t.duration,0) : null,
      finalY:Math.round(box.top),
      readable:box.top>=0 && box.bottom<=innerHeight && lead.contains(document.elementFromPoint(box.x+box.width/2,box.y+box.height/2)),
      bytes:nav.transferSize + resources.reduce((s,e)=>s+e.transferSize,0),
      jsCssBytes:scripts.reduce((s,e)=>s+e.transferSize,0),
      jsCss:scripts.map(e=>new URL(e.name).pathname),
      posterRequests:assets.filter(e=>e.name.endsWith('/poster.webp')).length,
      apis:resources.map(e=>new URL(e.name).pathname).filter(p=>p.startsWith('/api/'))};
  });
  results.push({key,iteration,...data});
  if (!baseline) {
    assert(data.title && data.readable, 'first story must remain visible');
    assert(Math.abs(data.firstY-data.finalY)<3,'headline moved');
    assert.equal(data.posterRequests,1);
    assert(data.revision!==null);
    assert(!data.apis.some(name=>/\/platform\/reading$|\/account$|\/analytics\/total$/.test(name)));
    assert(data.apis.filter(p=>p.endsWith('/analytics/config')).length<=1);
    assert(!data.jsCss.some(p=>/\/(Evolution|ModelChart)-/.test(p)));
    if(key.startsWith('zh')) assert(!data.jsCss.some(p=>p.includes('/en-')));
    if(key.endsWith('warm')) assert.equal(data.jsCssBytes,0,'hashed assets should come from cache');
  }
}

function stats(vals) {
  const v=vals.filter(x=>typeof x==='number').sort((a,b)=>a-b);
  if (!v.length) return null;
  return [Number(((v[Math.floor((v.length-1)/2)]+v[Math.floor(v.length/2)])/2).toFixed(2)),v[Math.ceil(v.length*0.75)-1],v.at(-1)];
}

(async () => {
  assert(Number.isInteger(runs) && runs>0);
  for(let i=1;i<=runs;i++) for(const lang of ['zh','en']) for(const width of [390,1440]){
    const browser=await chromium.launch({executablePath:process.env.READING_CHROMIUM,headless:true});
    try {
      const page=await browser.newPage({viewport:{width,height:width===390?844:900},
        isMobile:width===390,hasTouch:width===390,reducedMotion:'reduce'});
      page.setDefaultTimeout(15000);
      page.on('pageerror',e=>failures.push([i,lang,width,e.message]));
      await page.addInitScript(observe);
      for (const state of ['cold','warm']) {
        const key=[lang,width,state].join('-');
        try {
          if (state==='warm') await page.goto('about:blank');
          await visit(page,origin+(lang==='en'?'/en':'/'),key,i);
        } catch (e) {
          failures.push([i,key,e.message]);
          console.error(i,key,e.message.slice(0,160));
        }
      }
    } finally { await browser.close(); }
  }
  for (const key of new Set(results.map(r=>r.key))) {
    const rows=results.filter(r=>r.key===key);
    const measures=Object.fromEntries(['title','controls','revision','ttfb','fcp','bytes','jsCssBytes'].map(name=>[name,stats(rows.map(r=>r[name]))]));
    console.log(key,JSON.stringify({n:rows.length, retained:rows.filter(r=>r.readable).length,...measures}));
    if (!baseline && key.endsWith('cold') && (measures.title?.[0]>3000 || measures.controls?.[0]>5000 || measures.revision?.[0]>500)) failures.push([key,'median budget']);
  }
  if (output) fs.writeFileSync(path.join(output,baseline?'baseline.json':'candidate.json'),JSON.stringify({runs,failures,results},null,2));
  assert.equal(failures.length,0);
})().catch(e=>{console.error(e);process.exitCode=1});
