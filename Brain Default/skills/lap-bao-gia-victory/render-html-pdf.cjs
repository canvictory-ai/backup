const { chromium } = require(process.env.PLAYWRIGHT_MODULE || 'playwright');
const { pathToFileURL } = require('node:url');
const path = require('node:path');

async function main() {
  const [htmlArg, pdfArg] = process.argv.slice(2);
  if (!htmlArg || !pdfArg) {
    throw new Error('Usage: node render-html-pdf.cjs <input.html> <output.pdf>');
  }
  const html = path.resolve(htmlArg);
  const pdf = path.resolve(pdfArg);
  const browser = await chromium.launch({ headless: true });
  try {
    const page = await browser.newPage();
    await page.goto(pathToFileURL(html).href, { waitUntil: 'networkidle' });
    await page.evaluate(() => document.fonts.ready);
    await page.pdf({ path: pdf, format: 'A4', printBackground: true, preferCSSPageSize: true });
    console.log(`Rendered ${html} -> ${pdf}`);
  } finally {
    await browser.close();
  }
}

main().catch(error => { console.error(error); process.exit(1); });
