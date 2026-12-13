// Run with the production build and reading-workspace-server.py. No external requests.
const {chromium} = require(process.env.PLAYWRIGHT_MODULE || 'playwright');
const assert = require('node:assert/strict');
const {createHash} = require('node:crypto');
const path = require('node:path');
const base = 'http://127.0.0.1:18169';
const output = process.env.READING_OUTPUT;
const anchors = ['daily-preview','recent-news','hot-information-cards','technical-evolution-maps',
  'ai-science','llm-evolution','openai-updates','anthropic-updates','model-landscape',
  'resource-dossiers','historical-topics','developer-projects'];

async function checkStudy(page, item, lang, revision) {
  const {tool,arguments: args} = item.reading;
  assert.equal(tool,'curated_news');
  assert.equal(args.lang,lang);
  assert.equal(args.revision,revision);
  let text='', hash, cursor;
  do {
    const response = await page.request.post(base+'/api/mcp/curated', {
      headers: {Accept:'application/json, text/event-stream'},
      data: {jsonrpc:'2.0', id:1, method:'tools/call', params:{name:tool, arguments:{...args,response_cursor:cursor}}}
    });
    const {result} = await response.json();
    assert(!result.isError);
    const chunk = result.structuredContent;
    assert.equal(chunk.offset,Array.from(text).length);
    hash ??= chunk.content_hash;
    assert.equal(hash,chunk.content_hash);
    text += chunk.text;
    cursor = chunk.next_cursor;
    assert.equal(!!cursor,chunk.has_more);
  } while (cursor);
  assert.equal(createHash('sha256').update(text).digest('hex'),hash);
  const study = JSON.parse(text).items[0];
  assert.equal(study.id,item.id);
  assert.equal(study.ai_science.locator,item.evidence.locator);
  assert.equal(study.ai_science.limits,item.limits);
  assert(study.sources.some(source=>source.url===item.evidence.url));
}

async function verify(browser, width, lang) {
  const prefix=lang==='en'?'/en':'';
  const site=base+prefix;
  const page=await browser.newPage({viewport:{width,height:960},reducedMotion:'reduce'});
  page.setDefaultTimeout(15000);
  const errors=[];
  page.on('pageerror',e=>errors.push(e.message));
  await page.route('**/*',r=>new URL(r.request().url()).origin===base?r.continue():r.abort());
  await page.addInitScript(dark=>{
    localStorage.setItem('fieldtofit-workspace-dark',JSON.stringify(dark));
    Object.defineProperty(navigator,'clipboard',{value:{writeText:async text=>{
      if(window.denyClipboard)throw new Error('Fixture denied');
      window.testCopy=text;
    }}});
  },lang==='en');
  const fit=async name=>{
    const overflow=await page.evaluate(()=>document.documentElement.scrollWidth-innerWidth);
    assert(overflow<=1, name+' overflow '+overflow+'px at '+width+' '+lang);
    if (output) await page.screenshot({path:path.join(output,name+'-'+width+'-'+lang+'.png')});
  };
  try{
    await page.goto(site+'/for-you');
    await page.locator('.for-you-hero').waitFor();
    await page.locator('#llm-evolution').waitFor();
    await fit('home');
    assert.equal(await page.locator('.hero-group').count(),4);
    if (width===1440) assert(await page.locator('.sidebar .open-source-link').evaluate(el=>{
      const style=getComputedStyle(el);
      return style.display.endsWith('flex')&&style.minHeight==='44px'&&style.borderTopWidth==='1px';
    }));
    const iconOffset=await page.locator('.home-lookup .lookup-field').evaluate(el=>{
      const middle = tag=>{const rect=el.querySelector(tag).getBoundingClientRect();return rect.top+rect.height/2};
      return Math.abs(middle('input')-middle('svg'));
    });
    assert(iconOffset<2,'search icon is off center');
    const listed=await page.locator('.toc-desktop .toc-group a').evaluateAll(nodes=>nodes.map(a=>a.hash.slice(1)));
    assert.deepEqual(listed,anchors);
    const actual=await page.locator('.reading-body [id]').evaluateAll((nodes,ids)=>nodes.filter(n=>ids.includes(n.id)).map(n=>n.id),anchors);
    assert.deepEqual(actual,anchors);
    await page.locator('.hero-group').nth(1).press('Enter');
    await page.waitForURL(site+'/for-you#technical-evolution-maps');
    await page.waitForFunction(()=>{const y=document.getElementById('technical-evolution-maps').getBoundingClientRect().top;return y>=0&&y<200;});
    const research=page.locator('.hero-shortcuts a[href$="/ai-science"]');
    await research.press('Enter');
    const filters=page.locator('.for-you-section select');
    await filters.first().selectOption('math');
    await filters.nth(1).selectOption('OpenAI');
    await page.waitForURL(/field=math&org=OpenAI/);
    const filtered=page.url();
    await page.locator('.science-timeline h3 a').first().click();
    const action=page.locator('.science-handoff button').first();
    await action.click();
    await page.waitForFunction(()=>window.testCopy);
    const data=await page.evaluate(()=>JSON.parse(window.testCopy));
    assert.equal(data.lang,lang);
    assert.equal(data.studies.length,2);
    assert.equal(data.studies[0].previous_id,data.studies[1].id);
    assert(!JSON.stringify(data).includes('INTERNAL-SECRET'));
    if(width===390)for(const study of data.studies)await checkStudy(page,study,lang,data.revision);
    await fit('study');
    await page.locator('.science-detail a[href*="/news/"]').click();
    await page.waitForURL('**/news/'+data.studies[1].id);
    await page.evaluate(()=>{window.denyClipboard=true});
    await action.click();
    const manual=JSON.parse(await page.locator('.science-handoff textarea').inputValue());
    assert.equal(manual.studies.length,1);
    await page.locator('.published-detail>p a').first().click();
    await page.waitForURL(filtered);
    assert.equal(await filters.first().inputValue(),'math');
    assert.equal(await filters.nth(1).inputValue(),'OpenAI');
    await page.goto(site+'/for-you');
    const lookup=page.locator('.home-lookup');
    const input=lookup.locator('input').first();
    if(width===390){
      await input.fill('zz-none-fieldtofit-123-zz');
      await input.press('Enter');
      await lookup.locator('.platform-notice').first().waitFor();
      await lookup.locator('form .text-button').click();
      await page.waitForURL(site+'/for-you');
      assert.equal(await input.inputValue(),'');
      await page.route('**/api/v1/platform/lookup?*', r=>r.fulfill({status:503,json:{error:'offline'}}),{times:1});
    }
    await input.fill('CW-M01');
    await input.press('Enter');
    if(width===390)await lookup.locator('.lookup-summary[role="alert"] button').click();
    await lookup.locator('.lookup-result h3').first().waitFor();
    await lookup.locator('select').first().selectOption('watch');
    await page.waitForURL(/lookup_scope=watch/);
    const selection=page.url();
    const hit=lookup.locator('.lookup-results-current .lookup-result').first();
    await hit.locator('button[aria-pressed]').first().click();
    await lookup.locator('.platform-package button').first().click();
    await lookup.locator('.platform-package-coverage').waitFor();
    await fit('lookup');
    await hit.locator('h3 a').click();
    await page.locator('.published-detail>p a').first().click();
    await page.waitForURL(selection);
    await hit.waitFor();
    await lookup.locator('.lookup-continue').click();
    await page.locator('.ai-page #ai-materials .lookup-result').first().waitFor();
    assert.equal(await page.locator('#ai-lookup input').first().inputValue(),'CW-M01');
    assert.equal(await page.locator('#ai-lookup select').first().inputValue(),'watch');
    assert(await page.locator('#ai-materials').evaluate(el=>el.getBoundingClientRect().top<innerHeight));
    const aiSearch=page.url();
    await page.locator('#ai-lookup .lookup-result h3 a').first().click();
    await page.locator('.published-detail>p a').first().click();
    await page.waitForURL(aiSearch);
    await page.locator('#ai-lookup .lookup-result').first().waitFor();
    await page.locator('#ai-lookup form .text-button').click();
    await page.waitForURL(site+'/for-your-ai#ai-materials');
    await page.locator('#ai-lookup .lookup-summary').waitFor({state:'detached'});
    assert.equal(await page.locator('#ai-lookup input').first().inputValue(),'');
    assert.equal(await page.locator('#ai-lookup select').first().inputValue(),'all');
    await page.goto(site+'/for-your-ai');
    await page.locator('.ai-purposes').waitFor();
    if(width===1440)assert(await page.locator('.sidebar .primary-nav a.active').evaluate(el=>
      el.scrollWidth<=el.clientWidth&&el.querySelector('span').getBoundingClientRect().height<24));
    await fit('ai');
    for(const id of ['ai-connect','ai-materials','ai-analysis','ai-tracking']){
      await page.locator('.ai-purposes a[href="#'+id+'"]').press('Enter');
      await page.waitForURL(site+'/for-your-ai#'+id);
      await page.waitForFunction(id=>document.activeElement.id===id,id);
      await fit(id);
      if(id==='ai-connect'&&width===390){
        await page.locator('.ai-service-check button').click();
        await page.locator('.ai-service-check [role="status"]').filter({hasText:/已读1项摘要|1 summary read/}).waitFor();
      }
    }
    if(width===390){
      await page.goto(site+'/for-your-ai#ai-technical-maps');
      await page.locator('details[open] #ai-technical-maps').waitFor();
      assert(await page.locator('#ai-technical-maps').evaluate(el=>el.getBoundingClientRect().top<innerHeight));
    }
    assert.deepEqual(errors,[]);
    console.log('PASS',lang,width,'navigation, research pair, clipboard fallback, lookup, package, AI destinations');
  }catch(e){
    console.error(width,lang,page.url(),errors);
    if(output)await page.screenshot({path:path.join(output,'failure.png')});
    throw e;
  }finally{await page.close();}
}

(async()=>{
  const browser=await chromium.launch({executablePath:process.env.READING_CHROMIUM});
  try{
    for(const width of [1440,390,320,768])for(const lang of ['zh','en'])await verify(browser,width,lang);
  }finally{await browser.close();}
})().catch(error=>{console.error(error);process.exitCode=1});
