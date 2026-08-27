const { chromium } = require('C:/Users/QY/.workbuddy/binaries/node/workspace/node_modules/playwright');
(async () => {
  const b = await chromium.launch({ executablePath: 'C:/Program Files/Google/Chrome/Application/chrome.exe', headless: true });
  const p = await b.newPage({ viewport: { width: 1280, height: 1600 } });
  const errors = [];
  p.on('pageerror', e => errors.push(e.message));
  await p.goto('http://127.0.0.1:8768/products/sh-sigan-banfengbi/detail.html?r=' + Date.now(), { waitUntil: 'domcontentloaded' });
  await p.waitForTimeout(800);
  const hero = await p.evaluate(() => {
    const imgs = document.querySelectorAll('.page-main .content img');
    const heroImg = imgs[0];
    return { heroSrc: heroImg.getAttribute('src').split('/').pop(), heroLoaded: heroImg.naturalWidth > 0 };
  });
  const cards = await p.evaluate(() => {
    return Array.from(document.querySelectorAll('.plist .product-card')).map(c => {
      const img = c.querySelector('img');
      return { name: c.querySelector('.name').innerText, src: img.getAttribute('src').split('/').pop(), loaded: img.naturalWidth > 0 };
    });
  });
  console.log('HERO:', JSON.stringify(hero));
  console.log('CARDS:', JSON.stringify(cards));
  console.log('pageerrors:', errors.length);
  await b.close();
})().catch(e => { console.error(e.message); process.exit(1); });
