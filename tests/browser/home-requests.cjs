/** Run only against tests/browser/visits_server.py and a production build. */
const {chromium} = require(process.env.PLAYWRIGHT_MODULE || 'playwright');
const assert = require('node:assert/strict');
const base = process.env.READING_BASE_URL || 'http://127.0.0.1:18053';
assert.match(base, /^http:\/\/127\.0\.0\.1:\d+$/);

(async () => {
  const browser = await chromium.launch({executablePath: process.env.READING_CHROMIUM, headless: true});
  const errors = [];
  try {
    for (const mode of ['details', 'legacy', 'optOut', 'admin', 'signedIn']) {
      const context = await browser.newContext({
        viewport: {width: 390, height: 844}, userAgent: 'Mozilla/5.0 test reader',
      });
      await context.addInitScript(mode => {
        Object.defineProperty(navigator, 'webdriver', {get: () => false});
        if (mode === 'optOut') localStorage.setItem('fieldtofit-visits-opt-out', '1');
        if (mode === 'admin') sessionStorage.setItem('fieldtofit-admin-password', 'isolated-test');
        localStorage.setItem('fieldtofit-collection', JSON.stringify([{record_id: 'local', action: 'save'}]));
      }, mode);
      const page = await context.newPage();
      page.setDefaultTimeout(8000);
      page.on('pageerror', e => errors.push(e.message));
      if (mode === 'legacy') {
        await page.route('**/api/analytics/config*', route => route.fulfill({json: {
          enabled: false, collection_enabled: true, origin: base, consent_required: false,
        }}));
      } else if (mode === 'signedIn') {
        await context.addCookies([{name: 'metis_session', value: 'isolated-test', url: base, httpOnly: true}]);
        await page.route('**/api/v1/account*', route => route.fulfill({json: {user: {id: 'fixture'}}}));
        await page.route('**/api/v1/collection*', route => route.fulfill({json: {
          items: [{record_id: 'remote', action: 'save'}],
        }}));
      }
      const requests = [];
      page.on('request', r => {
        const url = new URL(r.url());
        if (url.pathname.startsWith('/api/')) requests.push({path: url.pathname, kind: r.postDataJSON()?.kind});
      });
      const count = path => requests.filter(r => r.path === '/api/' + path).length;
      const shouldCount = !['optOut', 'admin'].includes(mode);
      const collected = shouldCount && page.waitForResponse(r =>
        r.url().endsWith('/analytics/' + (mode === 'legacy' ? 'visit' : 'events')));
      const policy = page.waitForResponse(r => new URL(r.url()).pathname === '/api/analytics/config');
      await page.goto(base + (mode === 'signedIn' ? '/en/for-you' : '/for-you'));
      assert.equal((await policy).status(), 200);
      if (collected) assert.equal((await collected).status(), 204);
      await page.locator('.for-you-home').waitFor();
      if (mode === 'signedIn') {
        await page.waitForFunction(() => localStorage.getItem('fieldtofit-collection:fixture')?.includes('remote'));
      }
      assert.equal(await page.evaluate(() => JSON.parse(localStorage.getItem('fieldtofit-collection'))[0].record_id), 'local');
      assert.equal(count('v1/account'), mode === 'signedIn' ? 1 : 0);
      assert.equal(count('v1/collection'), mode === 'signedIn' ? 1 : 0);
      assert.equal(count('analytics/config'), 1);
      assert.equal(count('analytics/total'), 0);
      await page.locator('.site-visits').scrollIntoViewIfNeeded();
      await page.waitForFunction(() => /\d/.test(document.querySelector('.site-visits-count')?.textContent));
      assert.equal(count('analytics/total'), 1);
      assert.equal(count('analytics/visit'), mode === 'legacy' ? 1 : 0);
      assert.equal(requests.filter(r => r.kind === 'page_view').length, shouldCount && mode !== 'legacy' ? 1 : 0);
      if (!shouldCount) assert.equal(count('analytics/events'), 0);
      console.log(mode, requests.map(r => r.path));
      await context.close();
    }
    assert.deepEqual(errors, []);
  } finally {
    await browser.close();
  }
})().catch(error => { console.error(error); process.exitCode = 1; });
