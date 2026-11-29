// scripts/build-search-index.mjs
// Generates a compact client-side search index (search-index.json) with clean canonical URLs

import fs from 'fs';
import path from 'path';

const workspaceRoot = process.cwd();
const rootFiles = fs.readdirSync(workspaceRoot).filter(f => f.endsWith('.html'));
const guideFiles = fs.existsSync(path.join(workspaceRoot, 'guides')) ? fs.readdirSync(path.join(workspaceRoot, 'guides')).filter(f => f.endsWith('.html')).map(f => 'guides/' + f) : [];
const files = [...rootFiles, ...guideFiles].sort();

const excludeFiles = new Set(['404.html', 'sitemap.html']);

const searchIndex = [];

const decodeHtml = (s) =>
  String(s || '')
    .replace(/&amp;/g, '&')
    .replace(/&lt;/g, '<')
    .replace(/&gt;/g, '>')
    .replace(/&quot;/g, '"')
    .replace(/&#39;|&rsquo;|&lsquo;/g, "'")
    .replace(/&ndash;/g, '–')
    .replace(/&mdash;/g, '—')
    .trim();

for (const file of files) {
  if (excludeFiles.has(file)) continue;

  const content = fs.readFileSync(path.join(workspaceRoot, file), 'utf-8');

  const titleMatch = content.match(/<title>([^<]+)<\/title>/i);
  const title = decodeHtml(titleMatch ? titleMatch[1].replace(/\s*\|\s*Calculatorship.*/i, '') : file);

  const descMatch = content.match(/<meta[^>]*name=["']description["'][^>]*content=["']([^"']+)["']/i) ||
                    content.match(/<meta[^>]*content=["']([^"']+)["'][^>]*name=["']description["']/i);
  const description = decodeHtml(descMatch ? descMatch[1] : '');

  const h1Match = content.match(/<h1[^>]*>([^<]+)<\/h1>/i);
  const h1 = decodeHtml(h1Match ? h1Match[1] : title);

  const bodyOnly = content.split('</head>').pop() || content;
  const catMatch = bodyOnly.match(/class=["'][^"']*meta-cat[^"']*["'][^>]*>([^<]+)<\/span>/i);
  let category = catMatch ? decodeHtml(catMatch[1]) : (file.startsWith('guides/') ? 'Topic Hub' : file.includes('calc') || file === 'index.html' || file === 'lumpsum.html' || file === 'step-up.html' || file === 'goal.html' ? 'Calculator' : 'Guide');
  if (category.toLowerCase() === 'analytics') category = 'Calculator';

  const url = file === 'index.html' ? '/' : '/' + file.replace(/\.html$/, '');
  const tags = file.replace('.html', '').split('-').filter(t => t.length > 2);

  searchIndex.push({
    title,
    h1,
    url,
    category,
    description: description.substring(0, 160),
    tags
  });
}

fs.writeFileSync(path.join(workspaceRoot, 'search-index.json'), JSON.stringify(searchIndex, null, 2), 'utf-8');
console.log(`Successfully generated search-index.json with ${searchIndex.length} indexed documents.`);
