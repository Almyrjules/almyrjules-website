// Renders epk.html to public/epk/almyr-jules-epk.pdf.
// Usage (from repo root): python3 epk-source/resize.py && node epk-source/build.cjs
const { chromium } = require("playwright");
const path = require("node:path");
const { pathToFileURL } = require("node:url");

(async () => {
  const out = path.join(__dirname, "..", "public", "epk", "almyr-jules-epk.pdf");
  const browser = await chromium.launch();
  const page = await browser.newPage();
  await page.goto(pathToFileURL(path.join(__dirname, "epk.html")).href, { waitUntil: "networkidle" });
  await page.evaluate(() => document.fonts.ready);
  await page.pdf({ path: out, format: "Letter", printBackground: true, preferCSSPageSize: true });
  await browser.close();
  console.log("Wrote", out);
})();
