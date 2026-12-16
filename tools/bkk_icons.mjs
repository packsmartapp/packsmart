// Draws the Suvarnabhumi Pocket Guide's home-screen icons (B307, 16 Dec 2026) in headless Chromium:
// public/images/bkk-icon-192.png, bkk-icon-512.png, bkk-icon-maskable-512.png, bkk-apple-touch-180.png.
// Thai red tile, a gold temple roof with a plane above it, "BKK" in Fredoka. Run only to change the icon:
//   node tools/bkk_icons.mjs [key]   (from the repo root; key bkk (default) or dmk; then the guide's generator,
//   w207 for bkk, w208 for dmk). The code on the tile is the key in capitals.
import { createRequire } from 'module';
const require = createRequire(import.meta.url);
const { chromium } = require('playwright');
import fs from 'fs';
const KEY = (process.argv[2] || 'bkk').toLowerCase(), CODE = KEY.toUpperCase();
const font = fs.readFileSync('public/fonts/fredoka-latin.woff2').toString('base64');
function svg(maskable) {
  // maskable: the art stays inside the central 80% safe zone and the tile fills the square
  const r = maskable ? 0 : 112, s = maskable ? 0.78 : 1, o = (512 - 512 * s) / 2;
  return `<svg xmlns="http://www.w3.org/2000/svg" width="512" height="512" viewBox="0 0 512 512">
<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#a3242c"/><stop offset="1" stop-color="#6e1820"/></linearGradient></defs>
<rect width="512" height="512" rx="${r}" fill="url(#g)"/>
<g transform="translate(${o} ${o}) scale(${s})">
 <rect x="40" y="430" width="432" height="22" rx="11" fill="#d4a017"/>
 <path d="M256 120 L150 236 H362 Z" fill="#f6d57a"/>
 <path d="M256 176 L104 330 H408 Z" fill="#d4a017"/>
 <path d="M104 330 Q86 318 78 296 Q100 312 120 314 Z M408 330 Q426 318 434 296 Q412 312 392 314 Z" fill="#f6d57a"/>
 <path d="M256 92 V122" stroke="#f6d57a" stroke-width="10" stroke-linecap="round"/>
 <rect x="150" y="330" width="212" height="100" fill="#fff6e6"/>
 <rect x="232" y="362" width="48" height="68" rx="24" fill="#a3242c"/>
 <g transform="translate(330 96) rotate(-20)" fill="#fff"><path d="M-70 0 C-40 -6 40 -6 70 0 C40 6 -40 6 -70 0Z"/><path d="M-6 -2 L-30 -46 H-14 L22 -2Z M-6 2 L-30 46 H-14 L22 2Z"/><path d="M-60 -1 L-72 -20 H-62 L-48 -1Z"/></g>
 <text x="256" y="300" text-anchor="middle" font-family="F" font-weight="700" font-size="74" fill="#6e1820" letter-spacing="2">${CODE}</text>
</g></svg>`;
}
const b = await chromium.launch();
const p = await b.newPage({ viewport: { width: 512, height: 512 } });
for (const [file, size, mask] of [[KEY + '-icon-512.png', 512, false], [KEY + '-icon-192.png', 192, false],
  [KEY + '-icon-maskable-512.png', 512, true], [KEY + '-apple-touch-180.png', 180, true]]) {
  await p.setViewportSize({ width: size, height: size });
  await p.setContent(`<style>@font-face{font-family:F;src:url(data:font/woff2;base64,${font}) format("woff2");font-weight:300 700}
html,body{margin:0;background:transparent}svg{width:${size}px;height:${size}px;display:block}</style>${svg(mask)}`);
  await p.evaluate(() => document.fonts.ready);
  await p.screenshot({ path: 'public/images/' + file, omitBackground: true });
  console.log('wrote public/images/' + file);
}
await b.close();
