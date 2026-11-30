// 기사 원문에서 한 구절이 보이게 캡처하고, 그 구절의 위치(box)를 함께 적는다 (zoomshot 원문 확대용, manual/19 §4 전-1)
// node capture_phrase.js <url> <out.png> "<phrase>"  → stdout: JSON {box:[x,y,w,h], title}
const { chromium } = require('playwright');
(async () => {
  const [url, out, phrase] = process.argv.slice(2);
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: 1 });
  await page.goto(url, { waitUntil: 'domcontentloaded', timeout: 60000 });
  await page.waitForTimeout(2500);
  for (const sel of ['button:has-text("Accept")', 'button:has-text("Reject")', '[aria-label="Close"]']) {
    try { await page.locator(sel).first().click({ timeout: 1500 }); } catch (e) {}
  }
  const title = await page.title();
  const loc = page.getByText(phrase, { exact: false }).first();
  await loc.scrollIntoViewIfNeeded({ timeout: 10000 });
  await page.evaluate(() => window.scrollBy(0, -260));
  await page.waitForTimeout(800);
  const b = await loc.boundingBox();
  await page.screenshot({ path: out });
  console.log(JSON.stringify({ box: b ? [Math.round(b.x), Math.round(b.y), Math.round(b.width), Math.round(b.height)] : null, title }));
  await browser.close();
})().catch(e => { console.error(String(e)); process.exit(1); });
