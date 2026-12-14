// check-vercel.js — Validates vercel.json schema, headers parity, and redirect integrity
'use strict';

const fs = require('node:fs');
const path = require('node:path');

const ROOT = path.resolve(__dirname, '..');
const PUBLIC_DIR = path.join(ROOT, 'public');
const v = JSON.parse(fs.readFileSync(path.join(ROOT, 'vercel.json'), 'utf8'));
const oldV = JSON.parse(fs.readFileSync(path.join(ROOT, '_workspace', 'old-site', 'vercel.json'), 'utf8'));

if (v.outputDirectory !== 'public') throw new Error('outputDirectory must be "public"');
if (JSON.stringify(v.headers) !== JSON.stringify(oldV.headers)) throw new Error('headers block does not match old vercel.json');

const hasWww = (v.redirects || []).some((r) => (r.has || []).some((h) => h.value === 'calculatorship.in'));
if (!hasWww) throw new Error('Missing www host redirect');

for (const r of v.redirects || []) {
  if (r.has) continue;
  const dest = r.destination === '/' ? path.join(PUBLIC_DIR, 'index.html') : path.join(PUBLIC_DIR, r.destination + '.html');
  if (!fs.existsSync(dest)) throw new Error(`Redirect destination does not exist: ${r.destination}`);
}

process.stdout.write(`check-vercel: OK (${(v.redirects || []).length} redirects verified)\n`);
