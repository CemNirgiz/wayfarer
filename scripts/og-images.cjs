// Paylaşım görsellerini üretir (1200x630 PNG): node scripts/og-images.cjs
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');
const pub = path.join(__dirname, '..', 'public');
const svg = (p) => 'data:image/svg+xml;base64,' + fs.readFileSync(path.join(pub, p)).toString('base64');
const card = (title, sub, imgs) => `<html><body style="margin:0;width:1200px;height:630px;background:#FBF7F0;font-family:sans-serif;display:flex">
  <div style="flex:1;padding:64px;display:flex;flex-direction:column;justify-content:space-between">
    <div style="display:flex;align-items:center;gap:14px;font:800 34px sans-serif;color:#0B2545">
      <img src="${svg('favicon.svg')}" width="48" height="48">Wayfarer</div>
    <div><div style="font:800 84px sans-serif;color:#0B2545;letter-spacing:-2px;line-height:1">${title}</div>
    <div style="font:500 30px sans-serif;color:#5A6472;margin-top:20px;line-height:1.3">${sub}</div></div>
    <div style="font:600 22px sans-serif;color:#C2410C;letter-spacing:2px">ROUTES · PRICES · VISA · WHERE TO STAY</div></div>
  <div style="width:520px;display:grid;gap:10px;padding:10px;box-sizing:border-box;grid-template-rows:repeat(${imgs.length},1fr)">
    ${imgs.map((i) => `<div style="border-radius:20px;background:url(${svg(i)}) center/cover"></div>`).join('')}</div></body></html>`;
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1200, height: 630 } });
  const jobs = [
    ['og.png', 'City trips, planned.', 'Day-by-day routes for Istanbul and Paris.', ['img/istanbul/skyline.svg', 'img/paris/skyline.svg']],
    ['og-istanbul.png', 'Istanbul', '4-day route, real prices and where to stay.', ['img/istanbul/hagia-sophia.svg', 'img/istanbul/bosphorus-ferry.svg']],
    ['og-paris.png', 'Paris', '4-day route, real prices and where to stay.', ['img/paris/eiffel-tower.svg', 'img/paris/louvre.svg']],
  ];
  for (const [file, title, sub, imgs] of jobs) {
    await p.setContent(card(title, sub, imgs));
    await p.waitForTimeout(200);
    await p.screenshot({ path: path.join(pub, file) });
  }
  await b.close();
  console.log('ok');
})();
