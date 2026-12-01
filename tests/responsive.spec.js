// Playwright responsive & horizontal overflow test
// Run: npx playwright test tests/responsive.spec.js
const { test, expect } = require('@playwright/test');

const ROUTES = ['/', '/calculators', '/sip', '/blog', '/80c-deductions-guide', '/about', '/404', '/styleguide'];
const VIEWPORTS = [
  { width: 320, height: 568 },
  { width: 360, height: 640 },
  { width: 390, height: 844 },
  { width: 414, height: 896 },
  { width: 768, height: 1024 },
  { width: 834, height: 1112 },
  { width: 1024, height: 768 },
  { width: 1280, height: 800 },
  { width: 1440, height: 900 },
  { width: 1920, height: 1080 },
];

for (const route of ROUTES) {
  for (const vp of VIEWPORTS) {
    test(`${route} has no horizontal overflow at ${vp.width}x${vp.height}`, async ({ page }) => {
      await page.setViewportSize(vp);
      await page.goto(`http://127.0.0.1:4173${route}`, { waitUntil: 'domcontentloaded' });
      const overflow = await page.evaluate(() => ({
        scrollWidth: document.documentElement.scrollWidth,
        innerWidth: window.innerWidth,
      }));
      expect(overflow.scrollWidth).toBeLessThanOrEqual(overflow.innerWidth);
    });
  }
}
