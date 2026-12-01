const fs = require('fs');
const path = require('path');
const http = require('http');
const { chromium } = require('playwright');

const ROOT = path.resolve(__dirname, '..');
const OUT_DIR = path.join(__dirname, 'screenshots-before');
fs.mkdirSync(OUT_DIR, { recursive: true });

const MIME = {
  '.html': 'text/html; charset=utf-8',
  '.css': 'text/css; charset=utf-8',
  '.js': 'application/javascript; charset=utf-8',
  '.json': 'application/json; charset=utf-8',
  '.svg': 'image/svg+xml',
  '.png': 'image/png',
  '.jpg': 'image/jpeg',
  '.webp': 'image/webp',
  '.woff2': 'font/woff2',
};

function startServer() {
  return new Promise((resolve) => {
    const server = http.createServer((req, res) => {
      const urlPath = decodeURIComponent(req.url.split('?')[0]);
      let filePath = path.join(ROOT, urlPath === '/' ? 'index.html' : urlPath);
      if (!fs.existsSync(filePath) && !path.extname(filePath)) filePath += '.html';
      if (!fs.existsSync(filePath) || fs.statSync(filePath).isDirectory()) {
        res.writeHead(404);
        res.end('Not found');
        return;
      }
      const ext = path.extname(filePath).toLowerCase();
      res.writeHead(200, { 'Content-Type': MIME[ext] || 'application/octet-stream' });
      fs.createReadStream(filePath).pipe(res);
    });
    server.listen(0, '127.0.0.1', () => resolve({ server, port: server.address().port }));
  });
}

const TARGET_PAGES = [
  'index.html',
  // 5 calculators
  'sip.html',
  'emi-calculator.html',
  'income-tax-calculator.html',
  'ppf-calculator.html',
  'fd-calculator.html',
  // blog
  'blog.html',
  // 5 articles
  '80c-deductions-guide.html',
  'old-vs-new-tax-regime.html',
  'emergency-fund-guide-india.html',
  'ctc-vs-in-hand-salary-explained.html',
  'cagr-vs-xirr-vs-absolute-return-guide-india.html',
];

const WIDTHS = [320, 360, 390, 768, 1024, 1440];

async function run() {
  const { server, port } = await startServer();
  const browser = await chromium.launch({ args: ['--no-sandbox', '--disable-gpu'] });
  const overflows = [];

  for (const width of WIDTHS) {
    const context = await browser.newContext({ viewport: { width, height: 900 } });
    const page = await context.newPage();

    for (const file of TARGET_PAGES) {
      if (!fs.existsSync(path.join(ROOT, file))) {
        console.warn(`Skipping missing file: ${file}`);
        continue;
      }
      await page.goto(`http://127.0.0.1:${port}/${file}`, { waitUntil: 'domcontentloaded' });
      await page.waitForTimeout(100);

      const hasOverflow = await page.evaluate(() => {
        return document.documentElement.scrollWidth > window.innerWidth;
      });
      if (hasOverflow) {
        overflows.push({ file, width });
      }

      const slug = file.replace('.html', '');
      await page.screenshot({
        path: path.join(OUT_DIR, `${slug}_${width}px.png`),
        fullPage: false,
      });
    }
    await context.close();
  }

  await browser.close();
  server.close();

  fs.writeFileSync(path.join(OUT_DIR, 'overflow-report.json'), JSON.stringify(overflows, null, 2));
  console.log(`Captured screenshots for ${TARGET_PAGES.length} pages x ${WIDTHS.length} widths.`);
  console.log(`Pages with horizontal overflow: ${overflows.length}`);
  for (const o of overflows) {
    console.log(`  OVERFLOW: ${o.file} @ ${o.width}px`);
  }
}

run().catch((err) => {
  console.error(err);
  process.exit(1);
});
