// Requires daily-preview_server.py, the built entry page and Chromium.
const {chromium} = require(process.env.PLAYWRIGHT_MODULE || 'playwright');
const assert = require('node:assert/strict');
const path = require('node:path');
const origin = 'http://127.0.0.1:18065';
const out = process.env.READING_OUTPUT;
const errors = [];
const screenshot = (page, name) => out && page.screenshot({path:path.join(out,name+'.png')});
async function fixture(browser,width,options={}) {
  const page = await browser.newPage({
    viewport:{width,height:width===1440?900:844},
    hasTouch:width===390,isMobile:width===390,reducedMotion:'reduce',...options
  });
  page.setDefaultTimeout(10000);
  page.on('pageerror',e=>errors.push(e.message));
  await page.route('**/*',r=>new URL(r.request().url()).origin===origin?r.continue():r.abort());
  return page;
}
async function lead(page) {
  const link = page.locator('.home-lead a');
  await link.waitFor();
  return link.evaluate(a=>{
    const box=a.getBoundingClientRect();
    return {href:a.getAttribute('href'),title:a.textContent.trim(),y:Math.round(box.top),
      visible:box.top>0 && box.bottom<innerHeight && a.contains(document.elementFromPoint(box.x+10,box.y+10)),
      overflow:document.documentElement.scrollWidth-innerWidth};
  });
}

async function continuity(browser, lang, width) {
  const page=await fixture(browser,width);
  if(lang) await page.addInitScript(()=>localStorage.setItem('fieldtofit-workspace-dark','true'));
  let resume, styles;
  const stall=new Promise(r=>resume=r);
  const css=new Promise(r=>styles=r);
  await page.route('**/assets/index-*.js',async r=>{await stall;await r.continue()});
  await page.route('**/assets/index-*.css',async r=>{await css;await r.continue()});
  await page.goto(origin+lang+'/for-you',{waitUntil:'commit'});
  await page.waitForFunction(()=>performance.getEntriesByName('first-contentful-paint').length);
  const first=await lead(page);
  if (lang) assert.equal(await page.locator('html').getAttribute('data-theme'),'dark');
  assert(first.visible && first.overflow<=1,JSON.stringify(first));
  assert(first.href.startsWith(lang+'/for-you/daily/') && first.href.includes('?revision='));
  assert.equal(await page.locator('.search-document .hero-group').count(),4);
  const prefix=(lang?'en':'zh')+'-'+width;
  const snap=async step=>{
    if (out && width===390) {
      const client=await page.context().newCDPSession(page);
      const {data}=await client.send('Page.captureScreenshot');
      require('node:fs').writeFileSync(path.join(out,prefix+'-'+step+'.png'),Buffer.from(data,'base64'));
      await client.detach();
    }
  };
  await snap('critical');
  styles();
  await page.waitForFunction(()=>Array.from(document.styleSheets).some(s=>s.href?.includes('/assets/index-')));
  await snap('static');
  const staticLead=await lead(page);
  resume();
  await page.locator('.for-you-home .follow-panel').waitFor();
  const final=await lead(page);
  await screenshot(page,prefix+'-interactive');
  for(const stage of [staticLead,final]) {
    assert(stage.visible && stage.overflow<=1, JSON.stringify(stage));
    assert.equal(stage.title,first.title);
    assert.equal(stage.href,first.href);
    assert(Math.abs(stage.y-first.y)<=2,JSON.stringify({first,stage}));
  }
  console.log('PASS',prefix,'title (px)',first.y,staticLead.y,final.y);
  await page.close();
}

async function controls(browser, lang, width) {
  const times=[];
  for (const action of ['navigation','lookup','follow']) {
    const page=await fixture(browser,width);
    await page.goto(origin+(lang||'/'),{waitUntil:'commit'});
    await page.locator('.for-you-home .follow-panel').waitFor();
    if(action==='navigation'){
      await page.locator('.hero-group').first().press('Enter');
      await page.waitForFunction(()=>location.hash==='#daily-preview' && Math.abs(document.querySelector('#daily-preview').getBoundingClientRect().top)<200);
    } else if(action==='lookup'){
      await page.locator('.home-lookup input').fill('CW-M01');
      await page.locator('.home-lookup input').press('Enter');
      await page.locator('.lookup-result').first().waitFor();
    } else {
      await page.locator('.follow-panel button').nth(1).click();
      await page.locator('.follow-panel h2').waitFor();
    }
    times.push(await page.evaluate(()=>Math.round(performance.now())));
    await page.close();
  }
  console.log('PASS navigation / lookup / following (ms)',lang||'zh',width,times);
}

async function extras(browser) {
  const search=await fixture(browser,390);
  await search.goto(origin+'/en/for-you');
  const input=search.locator('.home-lookup input');
  for (let i=0;i<5;i++) {
    await input.fill('CW-M01');
    await input.press('Enter');
    await search.locator('.home-lookup .lookup-result').first().waitFor();
    await search.locator('.home-lookup form .text-button').click();
    await search.waitForURL(origin+'/en/for-you');
    assert.equal(await input.inputValue(),'');
  }
  await search.close();
  console.log('PASS five consecutive search / clear cycles on the English mobile homepage');

  const noScript=await fixture(browser,390,{javaScriptEnabled:false});
  await noScript.goto(origin+'/en/for-you');
  const destination=await noScript.locator('.home-lead a').getAttribute('href');
  await noScript.locator('.home-lead a').click();
  assert.equal(noScript.url(),origin+destination);
  assert.equal(await noScript.locator('#'+destination.split('#')[1]).count(),1);
  await noScript.close();

  const page=await fixture(browser,390);
  const sent=[];
  page.on('request',r=>sent.push(new URL(r.url()).pathname));
  await page.route('**/poster.webp',r=>r.abort());
  await page.goto(origin+'/for-you');
  await page.locator('.for-you-home .follow-panel').waitFor();
  assert((await lead(page)).visible);
  assert(!sent.some(x=>/\/(forYouScene|Evolution|ModelChart)-/.test(x)));
  await page.locator('.preview-llm-evolution').scrollIntoViewIfNeeded();
  await page.locator('.evo-home').waitFor();
  await page.locator('.home-chart-image').first().scrollIntoViewIfNeeded();
  await page.locator('.home-chart-image svg').first().waitFor();
  await page.close();

  const deep=await fixture(browser,1440);
  for(const [anchor,selector] of [['llm-evolution','.evo-home'],['model-landscape','.home-chart-image svg']]) {
    await deep.goto(origin+'/for-you#'+anchor);
    await deep.locator(selector).first().waitFor();
    await deep.waitForFunction(id=>Math.abs(document.getElementById(id).getBoundingClientRect().top)<200,anchor);
  }
  await deep.close();
  console.log('PASS no-script edition link, image failure, reduced motion, scrolling, direct navigation');
}

async function weakNetwork(browser,lang) {
  const page=await fixture(browser,390);
  const cdp=await page.context().newCDPSession(page);
  // Flask serves uncompressed development responses. Report these separately
  // from the loopback medians and from the compressed production path.
  await cdp.send('Network.enable');
  await cdp.send('Network.emulateNetworkConditions',{
    offline:false, latency:150, downloadThroughput:500000, uploadThroughput:125000
  });
  await page.goto(origin+(lang||'/'),{waitUntil:'commit'});
  await page.waitForFunction(()=>performance.getEntriesByName('first-contentful-paint').length);
  const first=await lead(page);
  const title=await page.evaluate(()=>Math.round(performance.now()));
  await page.locator('.for-you-home .follow-panel').waitFor();
  const ready=await page.evaluate(()=>Math.round(performance.now()));
  const last=await lead(page);
  assert(first.visible && last.visible && first.href===last.href && first.y===last.y);
  console.log('PASS 4 Mbps 150ms RTT, uncompressed, title and controls (ms)',lang||'zh',title,ready);
  await page.close();
}

async function motion(browser) {
  const page=await fixture(browser,1440,{reducedMotion:'no-preference'});
  await page.addInitScript(()=>{
    const draw=WebGL2RenderingContext.prototype.drawArrays;
    window.draws=0;
    WebGL2RenderingContext.prototype.drawArrays=function(...args){
      window.draws++;
      return draw.apply(this,args);
    };
  });
  await page.goto(origin+'/for-you');
  const supported=await page.evaluate(()=>!!document.createElement('canvas').getContext('webgl2'));
  if (supported) {
    const globe=page.locator('.for-you-scene-target');
    await globe.click();
    await page.waitForFunction(()=>window.draws>12);
    await page.evaluate(()=>window.scrollTo(0,innerHeight*2));
    await page.waitForTimeout(300);
    const paused=await page.evaluate(()=>window.draws);
    await page.waitForTimeout(320);
    assert.equal(paused,await page.evaluate(()=>window.draws));
    await page.evaluate(()=>window.scrollTo(0,0));
    await page.waitForFunction(previous=>window.draws>previous,paused);
    console.log('PASS WebGL2 interaction, offscreen pause and resume');
  } else {
    assert((await lead(page)).visible);
    console.log('SKIP WebGL2 unavailable, static fallback visible');
  }
  await page.close();
}

async function earlyScroll(browser){
  const page=await fixture(browser,390);
  let resume;
  const gate=new Promise(r=>resume=r);
  await page.route('**/assets/index-*.js',async r=>{await gate;await r.continue()});
  await page.goto(origin+'/for-you',{waitUntil:'commit'});
  await page.locator('.home-document #daily-preview').evaluate(e=>e.scrollIntoView());
  resume();
  await page.locator('.daily-preview .dp-story').first().waitFor();
  await page.waitForFunction(()=>Math.abs(document.getElementById('daily-preview').getBoundingClientRect().top)<90);
  console.log('PASS early scroll retained through app mount');
  await page.close();
}

(async()=>{
  const browser=await chromium.launch({executablePath:process.env.READING_CHROMIUM});
  try {
    for (const lang of ['','/en']) for (const width of [390,1440,320,768]) {
      await continuity(browser,lang,width);
      if(width===390 || width===1440) {
        for (let i=0;i<Number(process.env.HOME_ACTION_RUNS||1);i++) await controls(browser,lang,width);
      }
    }
    await extras(browser);
    await earlyScroll(browser);
    await motion(browser);
    for (const lang of ['','/en']) await weakNetwork(browser,lang);
    assert.deepEqual(errors,[]);
  } finally {await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1});
