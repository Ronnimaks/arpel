import { createRequire } from "node:module";
import fs from "node:fs/promises";
import path from "node:path";

const require = createRequire(import.meta.url);
const { chromium } = require("C:/Users/katya_gaudi/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright");

const url = process.argv[2];
const output = process.argv[3];
if (!url || !output) throw new Error("Usage: node capture_review.mjs <url> <output-directory>");

await fs.mkdir(output, { recursive: true });
const browser = await chromium.launch({
  executablePath: "C:/Program Files/Google/Chrome/Application/chrome.exe",
  headless: true,
});

async function ready(page) {
  await page.goto(url, { waitUntil: "domcontentloaded", timeout: 30000 });
  await page.emulateMedia({ reducedMotion: "reduce" });
  await page.addStyleTag({ content: "*,*::before,*::after{animation:none!important;transition:none!important}" });
  await page.evaluate(async () => {
    document.querySelectorAll("video").forEach((video) => video.pause());
    document.querySelectorAll("img").forEach((image) => { image.loading = "eager"; });
    await Promise.race([document.fonts.ready, new Promise((resolve) => setTimeout(resolve, 3000))]);
    await Promise.race([
      Promise.all([...document.images].map((image) => image.complete ? null : new Promise((resolve) => {
        image.addEventListener("load", resolve, { once: true });
        image.addEventListener("error", resolve, { once: true });
      }))),
      new Promise((resolve) => setTimeout(resolve, 15000)),
    ]);
  });
  await page.waitForTimeout(1000);
}

async function captureSections(viewport, suffix) {
  const context = await browser.newContext({ viewport, deviceScaleFactor: 1 });
  const page = await context.newPage();
  await ready(page);
  await page.locator(".econ").scrollIntoViewIfNeeded();
  await page.waitForFunction(() => [...document.querySelectorAll(".econ img")].every((image) => image.complete && image.naturalWidth > 0), null, { timeout: 15000 });
  await page.waitForTimeout(500);
  const shots = [
    ["01-first-screen", "header.hero"],
    ["02-module-outside", ".scan"],
    ["04-equipment", ".scan .parts"],
    ["05-automation", "#automation"],
    ["06-steps", "#installation"],
    ["07-comparison", ".econ"],
    ["08-arpel-price", ".econ .col.win"],
    ["09-final-cta", "#raschet"],
  ];
  for (const [name, selector] of shots) {
    await page.locator(selector).screenshot({ path: path.join(output, `${name}-${suffix}.png`) });
  }
  await page.locator('[data-view="inside"]').click();
  await page.locator(".scan").screenshot({ path: path.join(output, `03-module-inside-placeholder-${suffix}.png`) });
  await page.screenshot({ path: path.join(output, `10-full-page-${suffix}.jpg`), fullPage: true, type: "jpeg", quality: 82 });
  await context.close();
}

await captureSections({ width: 1440, height: 1000 }, "desktop");
await captureSections({ width: 390, height: 844 }, "mobile");
await browser.close();
