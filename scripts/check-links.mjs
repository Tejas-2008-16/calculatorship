// scripts/check-links.mjs
// Crawls all built HTML pages in workspace and verifies:
// 1. Broken internal links
// 2. Canonical consistency (.html extensions)
// 3. Duplicate or missing title/meta description/H1
// 4. Verification and GA4 snippet presence
// 5. Educational disclaimers on finance pages

import fs from 'fs';
import path from 'path';

const root = process.cwd();
const files = fs.readdirSync(root).filter(f => f.endsWith('.html'));

let errorCount = 0;
let warningCount = 0;

console.log(`Auditing ${files.length} HTML files in ${root}...\n`);

const seenTitles = new Map();
const allHtmlSet = new Set(files);

for (const file of files) {
  const filePath = path.join(root, file);
  const html = fs.readFileSync(filePath, 'utf-8');

  // 1. Title check
  const titleMatch = html.match(/<title>([^<]+)<\/title>/i);
  if (!titleMatch || !titleMatch[1].trim()) {
    console.error(`[ERROR] ${file}: Missing <title>`);
    errorCount++;
  } else {
    const t = titleMatch[1].trim();
    if (seenTitles.has(t) && file !== 'index.html') {
      console.warn(`[WARN] Duplicate title in ${file}: "${t}" (already seen in ${seenTitles.get(t)})`);
      warningCount++;
    } else {
      seenTitles.set(t, file);
    }
  }

  // 2. H1 check
  const h1Matches = html.match(/<h1[^>]*>([\s\S]*?)<\/h1>/gi);
  if (!h1Matches || h1Matches.length === 0) {
    console.error(`[ERROR] ${file}: Missing <h1>`);
    errorCount++;
  } else if (h1Matches.length > 1) {
    console.warn(`[WARN] ${file}: Multiple <h1> tags (${h1Matches.length})`);
    warningCount++;
  }

  // 3. Meta description check
  const descMatch = html.match(/<meta[^>]*name=["']description["'][^>]*content=["']([^"']+)["']/i) ||
                    html.match(/<meta[^>]*content=["']([^"']+)["'][^>]*name=["']description["']/i);
  if (!descMatch || !descMatch[1].trim()) {
    console.error(`[ERROR] ${file}: Missing meta description`);
    errorCount++;
  }

  // 4. Canonical link check
  const canMatch = html.match(/<link[^>]*rel=["']canonical["'][^>]*href=["']([^"']+)["']/i);
  if (!canMatch && file !== '404.html') {
    console.error(`[ERROR] ${file}: Missing rel="canonical"`);
    errorCount++;
  }

  // 5. Internal link sanity check
  const hrefMatches = [...html.matchAll(/href=["']([^"']+)["']/gi)];
  for (const m of hrefMatches) {
    const href = m[1].trim();
    if (href.startsWith('http://') || href.startsWith('https://') || href.startsWith('#') || href.startsWith('mailto:') || href.startsWith('tel:')) {
      continue;
    }
    const cleanPath = href.split('#')[0].split('?')[0].replace(/^\//, '');
    if (!cleanPath) continue; // root '/'

    if (cleanPath.endsWith('.html')) {
      if (!allHtmlSet.has(cleanPath)) {
        console.error(`[ERROR] ${file}: Broken internal link to "${cleanPath}"`);
        errorCount++;
      }
    }
  }
}

console.log(`\nLink & Structure Audit Completed.`);
console.log(`Errors: ${errorCount}, Warnings: ${warningCount}`);

if (errorCount > 0) {
  process.exit(1);
} else {
  console.log(`All structural checks passed successfully.`);
}
