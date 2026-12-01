const fs = require('fs');
const path = require('path');
const http = require('http');
const { chromium } = require('playwright');

const REPO_ROOT = path.resolve(__dirname, '..');
const SITE_DIR = path.join(REPO_ROOT, '_site');
const ROOT = fs.existsSync(SITE_DIR) ? SITE_DIR : REPO_ROOT;
const BASELINE_PATH = path.join(__dirname, 'baseline.json');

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
  '.woff': 'font/woff',
};

function startServer() {
  return new Promise((resolve) => {
    const server = http.createServer((req, res) => {
      const urlPath = decodeURIComponent(req.url.split('?')[0]);
      let filePath = path.join(ROOT, urlPath === '/' ? 'index.html' : urlPath);
      if (!fs.existsSync(filePath) && !path.extname(filePath)) {
        filePath += '.html';
      }
      if (!fs.existsSync(filePath) || fs.statSync(filePath).isDirectory()) {
        res.writeHead(404);
        res.end('Not found');
        return;
      }
      const ext = path.extname(filePath).toLowerCase();
      res.writeHead(200, { 'Content-Type': MIME[ext] || 'application/octet-stream' });
      fs.createReadStream(filePath).pipe(res);
    });
    server.listen(0, '127.0.0.1', () => {
      resolve({ server, port: server.address().port });
    });
  });
}

function getCalculatorPages() {
  const files = fs.readdirSync(ROOT).filter((f) => f.endsWith('.html')).sort();
  return files.filter((f) => {
    if (f === 'index.html') return true; // has quick SIP/EMI/Tax or similar if any
    const html = fs.readFileSync(path.join(ROOT, f), 'utf8');
    return html.includes('calculators.js') || (/<input[^>]+type=["']?(number|range)/i.test(html));
  });
}

async function run() {
  const isRecord = process.argv.includes('--record');
  const { server, port } = await startServer();
  const browser = await chromium.launch({ args: ['--no-sandbox', '--disable-gpu'] });
  const context = await browser.newContext({ viewport: { width: 1280, height: 900 } });
  const page = await context.newPage();

  const pages = getCalculatorPages();
  const results = {};

  for (const file of pages) {
    const url = `http://127.0.0.1:${port}/${file}`;
    await page.goto(url, { waitUntil: 'domcontentloaded' });
    await page.waitForTimeout(150);

    // Check if page actually has calculator inputs
    const inputsMeta = await page.evaluate(() => {
      const els = Array.from(document.querySelectorAll('main input, main select, .calculator input, .calculator select, .calc-card input, .calc-card select, #calculator input, #calculator select'));
      const seen = new Set();
      return els
        .filter((el) => {
          if (seen.has(el) || el.type === 'hidden' || el.type === 'search') return false;
          seen.add(el);
          return true;
        })
        .map((el, idx) => ({
          idx,
          tag: el.tagName.toLowerCase(),
          type: el.type || '',
          id: el.id || '',
          name: el.name || '',
          min: el.min !== '' ? Number(el.min) : null,
          max: el.max !== '' ? Number(el.max) : null,
          step: el.step && el.step !== 'any' ? Number(el.step) : null,
          value: el.value,
          options: el.tagName === 'SELECT' ? Array.from(el.options).map((o) => o.value) : null,
        }));
    });

    if (inputsMeta.length === 0) continue;

    const runs = [];
    // 5 deterministic input sets: 0 = default, 1..4 = varied fractions
    const factors = [null, 0.15, 0.35, 0.65, 0.85];

    for (let s = 0; s < factors.length; s++) {
      const f = factors[s];
      if (f !== null) {
        await page.evaluate(({ factor }) => {
          const els = Array.from(document.querySelectorAll('main input, main select, .calculator input, .calculator select, .calc-card input, .calc-card select, #calculator input, #calculator select'));
          const seen = new Set();
          for (const el of els) {
            if (seen.has(el) || el.type === 'hidden' || el.type === 'search') continue;
            seen.add(el);
            if (el.tagName === 'SELECT' && el.options.length > 0) {
              const optIdx = Math.min(el.options.length - 1, Math.floor(factor * el.options.length));
              el.value = el.options[optIdx].value;
              el.dispatchEvent(new Event('change', { bubbles: true }));
            } else if (el.type === 'number' || el.type === 'range') {
              const min = el.min !== '' ? Number(el.min) : 1000;
              const max = el.max !== '' ? Number(el.max) : Math.max(min + 100, (Number(el.value) || 10000) * 2);
              let val = min + (max - min) * factor;
              const step = el.step && el.step !== 'any' ? Number(el.step) : 1;
              if (step > 0) val = Math.round(val / step) * step;
              val = Math.max(min, Math.min(max, val));
              el.value = String(val);
              el.dispatchEvent(new Event('input', { bubbles: true }));
              el.dispatchEvent(new Event('change', { bubbles: true }));
            }
          }
          const calcBtn = document.querySelector('button[type="submit"], button.calc-btn, #calculate-btn, button[onclick*="calc"]');
          if (calcBtn) calcBtn.click();
        }, { factor: f });
        await page.waitForTimeout(80);
      }

      const snapshot = await page.evaluate(() => {
        const out = {};
        const selectors = [
          '[id*="result"]',
          '[id*="output"]',
          '[id*="total"]',
          '[id*="emi"]',
          '[id*="tax"]',
          '[id*="maturity"]',
          '[id*="interest"]',
          '.result-value',
          '.calc-result',
          '.summary-value',
          '[data-result]',
        ];
        const els = document.querySelectorAll(selectors.join(','));
        els.forEach((el, i) => {
          const key = el.id || el.getAttribute('data-result') || `el_${i}_${el.className}`;
          const text = (el.innerText || el.textContent || '').trim().replace(/\s+/g, ' ');
          if (text) out[key] = text;
        });
        return out;
      });

      runs.push({ set: s, outputs: snapshot });
    }

    results[file] = runs;
  }

  await browser.close();
  server.close();

  if (isRecord) {
    fs.writeFileSync(BASELINE_PATH, JSON.stringify(results, null, 2));
    console.log(`Recorded baseline for ${Object.keys(results).length} calculator pages to ${BASELINE_PATH}`);
    return;
  }

  if (!fs.existsSync(BASELINE_PATH)) {
    console.error('Missing tests/baseline.json. Run with --record first.');
    process.exit(1);
  }

  const baseline = JSON.parse(fs.readFileSync(BASELINE_PATH, 'utf8'));
  let diffs = 0;

  for (const [file, baseRuns] of Object.entries(baseline)) {
    const curRuns = results[file];
    if (!curRuns) {
      console.error(`MISSING page in current run: ${file}`);
      diffs++;
      continue;
    }
    for (let i = 0; i < baseRuns.length; i++) {
      const bOut = baseRuns[i].outputs;
      const cOut = curRuns[i] ? curRuns[i].outputs : {};
      for (const [k, v] of Object.entries(bOut)) {
        if (cOut[k] !== v) {
          console.error(`DIFF ${file} [set ${i}] ${k}: expected "${v}", got "${cOut[k]}"`);
          diffs++;
        }
      }
    }
  }

  if (diffs > 0) {
    console.error(`FAILED: ${diffs} calculator output differences found.`);
    process.exit(1);
  }
  console.log(`PASSED: All ${Object.keys(baseline).length} calculator pages match baseline (5 input sets each).`);
}

run().catch((err) => {
  console.error(err);
  process.exit(1);
});
