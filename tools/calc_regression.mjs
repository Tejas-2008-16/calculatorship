/**
 * Calculator regression test using Playwright against a local static server.
 */
import http from 'node:http';
import fs from 'node:fs';
import path from 'node:path';
import assert from 'node:assert/strict';
import { chromium } from 'playwright';

const ROOT = process.cwd();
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
      const urlPath = (req.url || '/').split('?')[0];
      let filePath = path.join(ROOT, urlPath === '/' ? 'index.html' : urlPath);
      if (fs.existsSync(filePath) && fs.statSync(filePath).isDirectory()) {
        filePath = path.join(filePath, 'index.html');
      }
      if (!fs.existsSync(filePath)) {
        res.writeHead(404);
        res.end('Not found');
        return;
      }
      const ext = path.extname(filePath).toLowerCase();
      res.writeHead(200, { 'Content-Type': MIME[ext] || 'application/octet-stream' });
      fs.createReadStream(filePath).pipe(res);
    });
    server.listen(0, '127.0.0.1', () => {
      const addr = server.address();
      resolve({ server, baseUrl: `http://127.0.0.1:${addr.port}` });
    });
  });
}

async function setInput(page, selector, value) {
  await page.fill(selector, String(value));
  await page.dispatchEvent(selector, 'input');
  await page.dispatchEvent(selector, 'change');
}

async function main() {
  const { server, baseUrl } = await startServer();
  const browser = await chromium.launch();
  try {
    const page = await browser.newPage();

    // 1. SIP Calculator
    await page.goto(`${baseUrl}/sip.html`, { waitUntil: 'networkidle' });
    await setInput(page, '#sip-monthly', 10000);
    await setInput(page, '#sip-rate', 12);
    await setInput(page, '#sip-years', 10);
    const sipInvested = (await page.textContent('#sip-invested')).trim();
    const sipGains = (await page.textContent('#sip-gains')).trim();
    const sipTotal = (await page.textContent('#sip-total')).trim();
    assert.ok(sipInvested.includes('12,00,000'), `SIP invested: ${sipInvested}`);
    assert.ok(sipGains.includes('11,23,391'), `SIP growth: ${sipGains}`);
    assert.ok(sipTotal.includes('23,23,391'), `SIP total: ${sipTotal}`);
    console.log('PASS SIP:', { sipInvested, sipGains, sipTotal });

    // 2. Lumpsum Calculator (default values)
    await page.goto(`${baseUrl}/lumpsum.html`, { waitUntil: 'networkidle' });
    const lumpInvested = (await page.textContent('#res-invested')).trim();
    const lumpReturns = (await page.textContent('#res-returns')).trim();
    const lumpTotal = (await page.textContent('#res-total')).trim();
    assert.ok(lumpInvested.includes('1,00,000'), `Lumpsum invested: ${lumpInvested}`);
    assert.ok(lumpReturns.includes('2,10,585'), `Lumpsum returns: ${lumpReturns}`);
    assert.ok(lumpTotal.includes('3,10,585'), `Lumpsum total: ${lumpTotal}`);
    console.log('PASS Lumpsum:', { lumpInvested, lumpReturns, lumpTotal });

    // 3. EMI Calculator (default values)
    await page.goto(`${baseUrl}/emi-calculator.html`, { waitUntil: 'networkidle' });
    const emiVal = (await page.textContent('#res-emi')).trim();
    const emiInt = (await page.textContent('#res-total-interest')).trim();
    const emiTotal = (await page.textContent('#res-total-payable')).trim();
    assert.ok(emiVal.includes('43,391'), `EMI: ${emiVal}`);
    assert.ok(emiInt.includes('54,13,879'), `EMI interest: ${emiInt}`);
    assert.ok(emiTotal.includes('90,24,629'), `EMI total: ${emiTotal}`);
    console.log('PASS EMI:', { emiVal, emiInt, emiTotal });

    // 4. FD Calculator (default values)
    await page.goto(`${baseUrl}/fd-calculator.html`, { waitUntil: 'networkidle' });
    const fdInv = (await page.textContent('#res-invested')).trim();
    const fdRet = (await page.textContent('#res-returns')).trim();
    const fdTot = (await page.textContent('#res-total')).trim();
    assert.ok(fdInv.includes('5,00,000'), `FD invested: ${fdInv}`);
    assert.ok(fdRet.includes('2,07,389'), `FD returns: ${fdRet}`);
    assert.ok(fdTot.includes('7,07,389'), `FD total: ${fdTot}`);
    console.log('PASS FD:', { fdInv, fdRet, fdTot });

    // 5. PPF Calculator (default values)
    await page.goto(`${baseUrl}/ppf-calculator.html`, { waitUntil: 'networkidle' });
    const ppfInv = (await page.textContent('#res-invested')).trim();
    const ppfRet = (await page.textContent('#res-returns')).trim();
    const ppfTot = (await page.textContent('#res-total')).trim();
    assert.ok(ppfInv.includes('22,50,000'), `PPF invested: ${ppfInv}`);
    assert.ok(ppfRet.includes('18,18,209'), `PPF returns: ${ppfRet}`);
    assert.ok(ppfTot.includes('40,68,209'), `PPF total: ${ppfTot}`);
    console.log('PASS PPF:', { ppfInv, ppfRet, ppfTot });

    // 6. Income Tax Calculator (default values)
    await page.goto(`${baseUrl}/income-tax-calculator.html`, { waitUntil: 'networkidle' });
    const taxNew = (await page.textContent('#res-new-tax')).trim();
    const taxOld = (await page.textContent('#res-old-tax')).trim();
    const taxDiff = (await page.textContent('#res-diff')).trim();
    assert.ok(taxNew.includes('97,500'), `New tax: ${taxNew}`);
    assert.ok(taxOld.includes('1,40,400'), `Old tax: ${taxOld}`);
    assert.ok(taxDiff.includes('42,900'), `Tax diff: ${taxDiff}`);
    console.log('PASS Income Tax:', { taxNew, taxOld, taxDiff });
  } finally {
    await browser.close();
    server.close();
  }
}

main().catch((err) => {
  console.error(err);
  process.exit(1);
});
