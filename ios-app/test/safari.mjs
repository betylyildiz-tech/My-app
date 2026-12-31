// iPhone simülatöründeki gerçek Safari'de (WebKit) ana akışları dener ve ekran görüntüsü alır.
// Kullanım (macOS): node safari.mjs <adres> <cihaz adı> <klasör>      Yerel deneme: LOCAL=1 node safari.mjs <adres> x <klasör>
import fs from 'node:fs';
import { spawn } from 'node:child_process';
import { createRequire } from 'node:module';
const [, , URL_, DEVICE, OUT = 'out'] = process.argv;
fs.mkdirSync(OUT, { recursive: true });
const wait = (ms) => new Promise((r) => setTimeout(r, ms));
let D;
if (process.env.LOCAL) {
  const { chromium } = createRequire(import.meta.url)(process.env.PW || 'playwright');
  const b = await chromium.launch();
  const p = await (await b.newContext({ viewport: { width: 440, height: 870 }, isMobile: true, hasTouch: true, locale: 'tr-TR' })).newPage();
  D = {
    go: (u) => p.goto(u), js: (s) => p.evaluate(`(function(){${s}})()`),
    tap: async (c) => p.locator(c).first().tap(), type: (c, t) => p.fill(c, t),
    shot: (n) => p.screenshot({ path: `${OUT}/${n}.png` }), end: () => b.close(),
  };
} else {
  const drv = spawn('safaridriver', ['-p', '4444'], { stdio: 'inherit' });
  await wait(2500);
  const W = 'http://localhost:4444';
  const rq = async (m, u, b) => {
    const r = await fetch(W + u, { method: m, body: b ? JSON.stringify(b) : undefined, headers: { 'content-type': 'application/json' } });
    const j = await r.json();
    if (j.value?.error) throw Error(`${u}: ${j.value.error} ${j.value.message}`);
    return j.value;
  };
  let s;
  for (let i = 0; i < 4 && !s; i++)
    try {
      s = (await rq('POST', '/session', { capabilities: { alwaysMatch: { browserName: 'safari', platformName: 'iOS', 'safari:useSimulator': true, 'safari:deviceName': DEVICE } } })).sessionId;
    } catch (e) { console.log('oturum denemesi', i, e.message); await wait(15000); }
  if (!s) { drv.kill(); process.exit(2); }
  const S = `/session/${s}`;
  const el = async (c) => Object.values(await rq('POST', `${S}/element`, { using: 'css selector', value: c }))[0];
  D = {
    go: (u) => rq('POST', `${S}/url`, { url: u }), js: (x) => rq('POST', `${S}/execute/sync`, { script: x, args: [] }),
    tap: async (c) => rq('POST', `${S}/element/${await el(c)}/click`, {}),
    type: async (c, t) => rq('POST', `${S}/element/${await el(c)}/value`, { text: t }),
    shot: async (n) => fs.writeFileSync(`${OUT}/${n}.png`, Buffer.from(await rq('GET', `${S}/screenshot`), 'base64')),
    end: async () => { await rq('DELETE', S).catch(() => {}); drv.kill(); },
  };
}
const sonuc = [];
const ok = (ad, iyi, not = '') => { sonuc.push([ad, !!iyi]); console.log(iyi ? '✓' : '✗', ad, not); };
const today = (n = 0) => { const d = new Date(); d.setDate(d.getDate() - n); return [d.getFullYear(), d.getMonth() + 1, d.getDate()].map((x) => String(x).padStart(2, '0')).join('-'); };
const seed = async (theme = 'light', x = {}) => {
  const L = {
    hasSeenOnboarding: 'true', 'adorn:tour': '2', 'adorn:lang': 'tr',
    'adorn:streak': JSON.stringify({ days: [4, 3, 2, 1, 0].map(today) }),
    'adorn:v1': JSON.stringify({ v: 2, remember: true, onboarded: true, products: [{ id: 1, brand: 'CeraVe', name: 'Hydrating Facial Cleanser', kind: 'Cleanser', category: 'Skincare', rating: 4, notes: '' }], profile: { Name: 'Ayşe', 'Skin type': 'Dry' }, saved: [], customRoutines: [], sessions: [], messages: [], preferences: { makeup: true }, theme }), ...x,
  };
  await D.go(URL_);
  await wait(1200);
  await D.js(`localStorage.clear();var L=${JSON.stringify(L)};for(var k in L)localStorage.setItem(k,L[k]);return 1`);
  await D.go(`${URL_}?t=${Date.now()}`);
  await wait(2200);
  await D.js(`window.__e=[];window.addEventListener('error',function(e){window.__e.push(e.message)});return 1`);
};
const adim = async (ad, f) => { try { await f(); } catch (e) { ok(ad, false, 'HATA ' + e.message.slice(0, 200)); await D.shot('hata-' + ad.replace(/\W+/g, '_')).catch(() => {}); } };
const vis = (c) => D.js(`return !!document.querySelector(${JSON.stringify(c)})`);

await adim('Ana sayfa', async () => {
  await seed();
  await D.shot('1-ana-sayfa');
  const o = await D.js(`return {w:innerWidth,h:innerHeight,sw:document.documentElement.scrollWidth,t:document.body.innerText.slice(0,80),ua:navigator.userAgent}`);
  console.log(JSON.stringify(o));
  ok('Ana sayfa', o.sw <= o.w + 1 && /Ayşe/.test(o.t));
});
await adim('Mesaj', async () => {
  await D.type('.composer textarea', 'Hangi ruj bana yakışır?');
  await wait(600);
  const f = await D.js(`var t=document.querySelector('.composer textarea'),r=t.getBoundingClientRect();return {b:r.bottom,vv:window.visualViewport?visualViewport.height:0,fs:getComputedStyle(t).fontSize,sc:window.visualViewport?visualViewport.scale:1}`);
  ok('Yazı alanı yakınlaştırmaz (16 px+)', parseFloat(f.fs) >= 16 && f.sc <= 1.01, JSON.stringify(f));
  await D.tap('.composer button[type=submit], .composer [aria-label*="önder"]');
  await wait(1800);
  await D.shot('2-cevap');
  ok('Cevap ve ürün çizelgesi', await vis('.pick-table'));
});
await adim('Premium Plus ile açılır', async () => {
  const konum = `var p=document.querySelector('.plans'),r=p.getBoundingClientRect(),m=r.left+r.width/2;return [].slice.call(p.children).map(function(c){var q=c.getBoundingClientRect();return Math.round(q.left+q.width/2-m)}).join(',')+' '+(document.querySelector('.plan.is-on')||{dataset:{}}).dataset.plan`;
  let hep = true; const iz = [];
  for (let i = 0; i < 5; i++) {
    await seed(i === 4 ? 'dark' : 'light');
    await D.tap('.coin-chip'); await wait(700);
    await D.tap('.credits-premium');
    const y = [];
    for (const t of [120, 300, 700, 900]) { await wait(t); y.push(await D.js(konum)); }
    iz.push(y.join(' | '));
    const s = y.at(-1).split(' '); if (Math.abs(+s[0].split(',')[1]) > 3 || s[1] !== 'plus') hep = false;
    if (i === 0) await D.shot('3-premium'); if (i === 4) await D.shot('3-premium-koyu');
  }
  ok('Premium Plus ile açılır (5 deneme)', hep, '\n   ' + iz.join('\n   '));
});
await adim('Seri ödülü', async () => {
  await seed();
  await D.tap('.header-orb, .menu-btn, [aria-label^="Güzellik alan"]'); await wait(900);
  await D.shot('4-menu');
  await D.tap('.stk-tile, .stk'); await wait(1300);
  await D.shot('5-seri');
  for (let i = 0; i < 3; i++) { await D.tap('.stkp-task:not(.is-done):not(.is-going)'); await wait(1700); }
  await wait(1500);
  await D.shot('6-seri-tamam');
  const d = await D.js(`return Object.values(JSON.parse(localStorage['adorn:streak']).done||{}).map(function(a){return a.length}).join()`);
  ok('Üç görev tamamlanır', d === '3', d);
  await D.js(`var b=document.querySelector('.glow-page-head button');b&&b.click();return 1`); await wait(900);
  await D.tap('.coin-chip'); await wait(900);
  await D.js(`var b=[].slice.call(document.querySelectorAll('.credits-tasks li')).pop().querySelector('button');b.click();return 1`); await wait(700);
  const k = await D.js(`return JSON.parse(localStorage['adorn:credits']).bal`);
  await D.shot('7-kredi');
  ok('Seri ödülü +2 alınır', k === 14, String(k));
});
await adim('Koyu tema ve hatalar', async () => {
  await seed('dark'); await D.shot('8-koyu');
  const e = await D.js(`return window.__e.join('; ')`);
  ok('JavaScript hatası yok', !e, e);
});
await D.end();
fs.writeFileSync(`${OUT}/sonuc.json`, JSON.stringify(sonuc, null, 1));
const kotu = sonuc.filter((x) => !x[1]).length;
console.log(`${sonuc.length - kotu}/${sonuc.length} geçti`);
process.exit(kotu ? 1 : 0);
