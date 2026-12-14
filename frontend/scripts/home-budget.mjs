import { readFile } from 'node:fs/promises';
import { gzipSync } from 'node:zlib';

/** Count each static import once, including shared chunks and inline critical CSS.
 * A separate browser check covers dynamically triggered downloads on first visit.
 */
export async function checkHomeBudget(dist) {
  const manifest = JSON.parse(await readFile(new URL('.vite/manifest.json', dist), 'utf8'));
  let html = await readFile(new URL('index.html', dist), 'utf8');
  // Match backend.seo.document's extra inline CSS on the public homepage.
  if (html.includes('id="home-critical"')) {
    html += await readFile(new URL('../../backend/seo/templates/home_shell.html', import.meta.url), 'utf8');
  }
  const files = new Set();
  const seen = new Set();
  function collect(name) {
    if (seen.has(name)) return;
    seen.add(name);
    const entry = manifest[name];
    if (!entry?.file) throw new Error('Missing entry in build manifest: ' + name);
    files.add(entry.file);
    for (const stylesheet of entry.css ?? []) files.add(stylesheet);
    for (const dependency of entry.imports ?? []) collect(dependency);
  }
  collect('index.html');
  const sizes = {};
  for (const file of files) {
    sizes[file] = gzipSync(await readFile(new URL(file, dist))).length;
  }
  const styles = Array.from(html.matchAll(/<style\b[^>]*>([\s\S]*?)<\/style>/gi), match => match[1]);
  if (styles.length) sizes['inline styles'] = gzipSync(styles.join('\n')).length;
  const scripts = Array.from(html.matchAll(/<script\b[^>]*>([\s\S]*?)<\/script>/gi), match => match[1]).filter(Boolean);
  if (scripts.length) sizes['inline scripts'] = gzipSync(scripts.join('\n')).length;
  const total = Object.values(sizes).reduce((sum, n) => sum + n, 0);
  if (total > 200_000) {
    throw new Error('Chinese home entry exceeds 200000 gzip bytes: ' + total + ' ' + JSON.stringify(sizes));
  }
  return { total, sizes };
}
