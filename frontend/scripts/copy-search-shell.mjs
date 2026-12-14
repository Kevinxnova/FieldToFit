// Vercel's Python functions need the same hashed asset shell as the static client.
import { copyFile } from 'node:fs/promises';
import { checkHomeBudget } from './home-budget.mjs';
const budget = await checkHomeBudget(new URL('../dist/', import.meta.url));
console.log('Chinese home entry (gzip bytes):', budget);
await copyFile(new URL('../dist/index.html', import.meta.url), new URL('../../backend/seo/client.html', import.meta.url));
