// Offline, after npm run build. Use the real chunks and force a failed import
// in Chromium (which can cache that failure until the next document).
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const { chromium } = require(process.env.PLAYWRIGHT_MODULE || 'playwright');
const dist = path.resolve(__dirname, '../../frontend/dist');
const manifest = JSON.parse(fs.readFileSync(path.join(dist, '.vite/manifest.json')));
const english = '/' + manifest['src/locale/en.json'].file;
const html = fs.readFileSync(path.join(dist, 'index.html'), 'utf8');
const origin = 'https://reader.invalid';
const route = '/for-you?keep=1#daily-preview';

async function scenario(browser, mode) {
  const direct = mode === 'english';
  const page = await browser.newPage({viewport:{width:390,height:844}, reducedMotion:'reduce'});
  page.setDefaultTimeout(7000);
  const errors = [];
  page.on('pageerror', error => errors.push(error.message));
  let count = 0, release;
  const gate = new Promise(resolve => { release = resolve; });
  await page.route('**/*', async interception => {
    const request = interception.request();
    const url = new URL(request.url());
    if (url.origin !== origin) return interception.abort();
    if (request.resourceType() === 'document') {
      const hint = url.pathname.startsWith('/en/') ? '<link rel="modulepreload" crossorigin href="' + english + '">' : '';
      const body = html.replace('<!--english-entry:' + english + '-->', hint)
        .replace('<div id="root"></div>', '<div id="root"><a id="article" href="/news/D-01">A readable title</a></div>');
      return interception.fulfill({contentType:'text/html', body});
    }
    if (url.pathname === english && ++count === 1) {
      await gate;
      if (mode !== 'cancel') return interception.abort('failed');
    }
    if (/^\/(assets|brand)\/[\w./-]+$/.test(url.pathname)) {
      const file = path.join(dist, url.pathname);
      if (fs.existsSync(file)) return interception.fulfill({path:file});
    }
    return interception.fulfill({status:503, json:{detail:'Offline fixture'}});
  });

  const button = page.locator('button.language-button');
  const started = page.waitForRequest(origin + english);
  await page.goto(origin + (direct ? '/en' : '') + route, {waitUntil:'commit'});
  if (direct) {
    await started;
    await page.locator('#article').waitFor();
    release();
    const retry = page.getByRole('button', {name:/English controls could not load/});
    await retry.waitFor();
    assert(await page.locator('#article').isVisible());
    await retry.click();
  } else {
    await button.waitFor();
    assert.equal(count, 0);
    await button.click();
    await started;
    assert.equal(page.url(), origin + route);
    if (mode === 'cancel') {
      await button.click();
      const finished = page.waitForEvent('requestfinished', request => request.url() === origin + english);
      release();
      await finished;
      await page.evaluate(() => new Promise(resolve => requestAnimationFrame(() => requestAnimationFrame(resolve))));
      assert.equal(page.url(), origin + route);
    } else {
      release();
      await page.locator('.toast').waitFor();
      assert.equal(page.url(), origin + route);
    }
    await button.click();
  }
  await page.waitForURL(origin + '/en' + route);
  await page.locator('html[lang="en"] .topbar button[aria-label="Dark theme"]').waitFor();
  assert.equal(count, mode === 'cancel' ? 1 : 2);
  await button.click();
  await page.waitForURL(origin + route);
  await page.locator('html[lang="zh-CN"] .topbar button[aria-label="切换深色"]').waitFor();
  assert.deepEqual(errors, []);
  await page.close();
  console.log('PASS offline language chunk:', mode);
}

(async () => {
  const browser = await chromium.launch({headless:true, executablePath:process.env.READING_CHROMIUM});
  try {
    for (const mode of ['switch', 'english', 'cancel']) await scenario(browser, mode);
  } finally { await browser.close(); }
})().catch(error => { console.error(error); process.exitCode=1; });
