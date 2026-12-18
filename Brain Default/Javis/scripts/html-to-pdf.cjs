const path = require('node:path');
const { pathToFileURL } = require('node:url');
const { readFile, writeFile } = require('node:fs/promises');

const installed = '/data/state/html-to-pdf';
process.env.PLAYWRIGHT_BROWSERS_PATH ??= path.join(installed, 'browsers');
const { chromium } = require(path.join(installed, 'node_modules/playwright'));

async function main() {
  const [input, output, readySelector] = process.argv.slice(2);
  if (!input || !output || !/\.pdf$/i.test(output)) {
    throw new Error('Usage: node html-to-pdf.cjs input.html output.pdf [ready-selector]');
  }
  await readFile(input);
  if (path.resolve(input) === path.resolve(output)) throw new Error('Input and output must differ.');

  const browser = await chromium.launch();
  try {
    const page = await browser.newPage();
    const failures = new Set();
    const required = request => ['document', 'image', 'font', 'stylesheet', 'script'].includes(request.resourceType());
    page.on('requestfailed', request => { if (required(request)) failures.add(request.resourceType()); });
    page.on('response', response => { if (response.status() >= 400 && required(response.request())) failures.add(response.request().resourceType()); });
    page.on('pageerror', () => failures.add('JavaScript'));
    await page.emulateMedia({ media: 'print' });
    await page.goto(pathToFileURL(path.resolve(input)).href, { waitUntil: 'load' });
    if (readySelector) await page.locator(readySelector).first().waitFor({ state: 'attached' });
    await page.evaluate(async () => {
      if (!document.body?.innerText.trim() && !document.querySelector('img, svg, canvas')) {
        throw new Error('HTML contains no printable content.');
      }
      await Promise.all(Array.from(document.images, async image => {
        if (!image.currentSrc && !image.src && !image.srcset) return;
        image.loading = 'eager';
        await image.decode();
      }));
      await document.fonts.ready;
    });
    const pdf = await page.pdf({ format: 'A4', printBackground: true, preferCSSPageSize: true });
    if (failures.size) throw new Error('Resources failed to load: ' + [...failures].join(', '));
    await writeFile(output, pdf, { flag: 'wx' });
  } finally {
    await browser.close();
  }
}

main().catch(error => {
  console.error(error.message);
  process.exitCode = 1;
});
