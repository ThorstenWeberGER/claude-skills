// Render build/*.html to carousels/*.pdf (1080 x 1350 px pages), and each title page to build/<name>-1.png.
// Run from the repo that holds the posts, after carousel.py. Needs Playwright with Chromium.
const fs = require('fs');
const path = require('path');
const { chromium } = require('playwright');
const root = process.cwd();
const posts = fs.readdirSync(path.join(root, 'build')).filter(f => f.endsWith('.html')).map(f => f.slice(0, -5));
(async () => {
  fs.mkdirSync(path.join(root, 'carousels'), { recursive: true });
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1080, height: 1350 } });
  for (const name of posts) {
    await page.goto('file://' + path.join(root, 'build', name + '.html'));
    await page.evaluate(() => document.fonts.ready);
    await page.waitForTimeout(800);
    await page.pdf({ path: path.join(root, 'carousels', name + '.pdf'), width: '1080px', height: '1350px', printBackground: true, preferCSSPageSize: true });
    console.log('wrote carousels/' + name + '.pdf');
    // Title page as an image, for the repo's banner.
    await page.locator('section.s').first().screenshot({ path: path.join(root, 'build', name + '-1.png') });
  }
  await browser.close();
})();
