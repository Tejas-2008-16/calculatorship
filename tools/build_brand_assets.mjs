import fs from 'node:fs';
import { chromium } from 'playwright';

const logoSvg = fs.readFileSync('logo.svg', 'utf8');
const fontB64 = fs.readFileSync('assets/fonts/inter-latin-var.woff2').toString('base64');

const browser = await chromium.launch();
const page = await browser.newPage({ viewport: { width: 1200, height: 630 } });

await page.setContent(`
  <!doctype html>
  <html>
  <head>
    <style>
      @font-face {
        font-family: 'Inter';
        src: url(data:font/woff2;base64,${fontB64}) format('woff2');
        font-weight: 400 800;
      }
      body {
        margin: 0;
        width: 1200px;
        height: 630px;
        background: #F1F5F4;
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
        gap: 36px;
        font-family: 'Inter', sans-serif;
      }
      .logo svg { width: 420px; height: auto; }
      .tagline {
        color: #0F172A;
        font-size: 36px;
        font-weight: 800;
        letter-spacing: -0.02em;
        text-align: center;
        max-width: 900px;
      }
    </style>
  </head>
  <body>
    <div class="logo">${logoSvg}</div>
    <div class="tagline">Free Indian Personal Finance Calculators &amp; Guides</div>
  </body>
  </html>
`);
await page.screenshot({ path: 'images/og-default.jpg', type: 'jpeg', quality: 88 });

const iconSvg = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#047857"/><rect x="16" y="34" width="8" height="14" rx="2" fill="#FFFFFF"/><rect x="28" y="24" width="8" height="24" rx="2" fill="#FFFFFF"/><rect x="40" y="16" width="8" height="32" rx="2" fill="#10D9A0"/></svg>`;
fs.writeFileSync('favicon.svg', iconSvg);

for (const [name, size] of [['apple-touch-icon.png', 180], ['icon-192.png', 192], ['icon-512.png', 512]]) {
  await page.setViewportSize({ width: size, height: size });
  await page.setContent(`<body style="margin:0;background:transparent;">${iconSvg}</body>`);
  await page.screenshot({ path: name, omitBackground: true });
}

await browser.close();
console.log('Generated og-default.jpg size:', fs.statSync('images/og-default.jpg').size);
