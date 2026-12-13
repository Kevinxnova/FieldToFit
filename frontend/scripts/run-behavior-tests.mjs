import { spawnSync } from 'node:child_process';
import { readdirSync } from 'node:fs';
import { join } from 'node:path';
import { fileURLToPath } from 'node:url';

const directory = fileURLToPath(new URL('../../tests/frontend/', import.meta.url));
const suites = readdirSync(directory)
  .filter(name => name.endsWith('.cjs') && name !== 'evolution-harness.cjs')
  .sort();
if (!suites.length) throw new Error('No frontend behavior tests found');

// Each suite owns its browser globals and module mocks.
const failed = [];
for (const name of suites) {
  console.log('\nRunning ' + name);
  const run = spawnSync(process.execPath, [join(directory, name)], { stdio: 'inherit' });
  if (run.error) throw run.error;
  if (run.status !== 0) failed.push(name);
}
console.log('\nFrontend behavior suites passed: ' + (suites.length - failed.length) + '/' + suites.length);
if (failed.length) {
  console.error('Failed suites: ' + failed.join(', '));
  process.exitCode = 1;
}
