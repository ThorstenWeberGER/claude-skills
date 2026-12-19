// Render the repo's banner source/hero.html to assets/hero.png (2560 x 840 px).
// Run from the repo that holds the posts, after render.js: the banner shows the title pages it writes to build/.
const fs = require('fs');
const path = require('path');
const { chromium } = require('playwright');
const root = process.cwd();
(async () => {
  fs.mkdirSync(path.join(root, 'assets'), { recursive: true });
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1280, height: 420 }, deviceScaleFactor: 2 });
  await page.goto('file://' + path.join(root, 'source', 'hero.html'));
  await page.evaluate(() => document.fonts.ready);
  await page.waitForTimeout(800);
  await page.locator('.b').screenshot({ path: path.join(root, 'assets', 'hero.png') });
  console.log('wrote assets/hero.png');
  await browser.close();
})();
