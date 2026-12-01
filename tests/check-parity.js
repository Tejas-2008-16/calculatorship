const fs = require('fs');
const path = require('path');
const { execSync } = require('child_process');

const ROOT = path.resolve(__dirname, '..');
const SITE = path.join(ROOT, '_site');
const TEXT_BASE = path.join(ROOT, 'tests', 'text-baseline');

function checkUrls() {
  const rootHtmls = fs.readdirSync(ROOT).filter((f) => f.endsWith('.html')).sort();
  const siteHtmls = fs.readdirSync(SITE).filter((f) => f.endsWith('.html')).sort();
  const missing = rootHtmls.filter((f) => !siteHtmls.includes(f));
  const extra = siteHtmls.filter((f) => !rootHtmls.includes(f));
  if (missing.length || extra.length) {
    console.error('URL PARITY FAIL:', { missing, extra });
    process.exit(1);
  }
  console.log(`URL parity PASS: ${siteHtmls.length}/${rootHtmls.length} HTML files match.`);
}

function checkConfigFiles() {
  const vj = JSON.parse(fs.readFileSync(path.join(ROOT, 'vercel.json'), 'utf8'));
  if (vj.cleanUrls !== true || vj.trailingSlash !== false) {
    console.error('vercel.json cleanUrls/trailingSlash mismatch');
    process.exit(1);
  }
  if (!Array.isArray(vj.redirects) || vj.redirects.length !== 311) {
    console.error(`vercel.json redirects count mismatch: ${vj.redirects ? vj.redirects.length : 0}`);
    process.exit(1);
  }
  for (const f of ['sitemap.xml', 'robots.txt', 'ads.txt']) {
    if (!fs.existsSync(path.join(SITE, f))) {
      console.error(`Missing ${f} in _site/`);
      process.exit(1);
    }
  }
  console.log('Config & SEO files PASS: vercel.json (311 redirects, cleanUrls, trailingSlash:false), sitemap.xml, robots.txt, ads.txt.');
}

function checkTextParity() {
  const py = `
import glob, os, re
from html.parser import HTMLParser
class V(HTMLParser):
    def __init__(self): super().__init__(); self.s=0; self.p=[]
    def handle_starttag(self,t,a):
        if t in ('script','style','noscript','svg'): self.s+=1
    def handle_endtag(self,t):
        if t in ('script','style','noscript','svg') and self.s>0: self.s-=1
        elif t in ('p','h1','h2','h3','h4','h5','h6','li','tr','div','section','article'): self.p.append('\\n')
    def handle_data(self,d):
        if self.s==0 and d.strip(): self.p.append(d.strip()+' ')
diffs = 0
for p in sorted(glob.glob('_site/*.html')):
    b = os.path.basename(p).replace('.html','.txt')
    v = V(); v.feed(open(p,encoding='utf-8',errors='ignore').read())
    cur = '\\n'.join(l for l in [re.sub(r'\\s+',' ',x).strip() for x in ''.join(v.p).splitlines()] if l)
    old = open(os.path.join('tests','text-baseline',b),encoding='utf-8').read()
    if cur != old:
        print('TEXT DIFF:', b)
        diffs += 1
print('Text diffs:', diffs)
raise SystemExit(1 if diffs else 0)
`;
  execSync(`python -c "${py.replace(/"/g, '\\"')}"`, { cwd: ROOT, stdio: 'inherit' });
}

checkUrls();
checkConfigFiles();
checkTextParity();
