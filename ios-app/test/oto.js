// Yalnızca denemede yüklenir (sunucu.py ekler): ana akışları sayfanın içinden uygular, sonucu sunucuya bildirir.
(() => {
  const hata = [];
  addEventListener('error', (e) => hata.push(e.message));
  addEventListener('unhandledrejection', (e) => hata.push(String(e.reason).slice(0, 200)));
  const bekle = (ms) => new Promise((r) => setTimeout(r, ms));
  const yolla = (y, v = {}) => fetch('/' + y, { method: 'POST', body: JSON.stringify(v) }).catch(() => {});
  const sonuc = (ad, iyi, not = '') => yolla('sonuc', { ad, iyi: !!iyi, not: String(not) });
  const ekran = (ad) => yolla('ekran', { ad });
  const $ = (c) => document.querySelector(c);
  const dokun = async (c, ms = 900) => { const e = $(c); if (!e) throw Error('yok: ' + c); e.click(); await bekle(ms); };
  const gun = (n) => { const d = new Date(); d.setDate(d.getDate() - n); return [d.getFullYear(), d.getMonth() + 1, d.getDate()].map((x) => String(x).padStart(2, '0')).join('-'); };
  const kur = (tema) => {
    localStorage.clear();
    const L = { hasSeenOnboarding: 'true', 'adorn:tour': '2', 'adorn:lang': 'tr', 'adorn:streak': JSON.stringify({ days: [4, 3, 2, 1, 0].map(gun) }),
      'adorn:v1': JSON.stringify({ v: 2, remember: true, onboarded: true, products: [], profile: { Name: 'Ayşe', 'Skin type': 'Dry' }, saved: [], customRoutines: [], sessions: [], messages: [], preferences: { makeup: true }, theme: tema }) };
    for (const k in L) localStorage.setItem(k, L[k]);
  };
  const orta = () => { const p = $('.plans'), r = p.getBoundingClientRect(), m = r.left + r.width / 2; return [...p.children].map((c) => { const q = c.getBoundingClientRect(); return Math.round(q.left + q.width / 2 - m); }); };
  const adimlar = [
    async () => { await ekran('0-ilk-acilis'); await sonuc('İlk açılış', $('.onboarding'), navigator.userAgent); },
    // Kredi taşı neden çizilmiyor: aynı görsel, farklı biçimlerde yan yana
    async () => {
      const o = $('.coin-chip .adorn-coin'), c = getComputedStyle(o), r = o.getBoundingClientRect(), u = c.backgroundImage;
      await sonuc('taş ölçüsü', true, [r.width, r.height, c.backgroundSize, c.backgroundPosition, c.opacity, c.visibility, c.filter, c.transform, u.length].join(' ; '));
      const k = document.createElement('div');
      k.style.cssText = 'position:fixed;left:10px;top:330px;z-index:99;background:#fff;font:12px system-ui;display:grid;grid-template-columns:repeat(4,80px);gap:4px';
      const ek = (ad, f) => { const d = document.createElement('div'); d.append(ad, document.createElement('br')); f(d); k.append(d); };
      const zemin = (st) => (d) => { const e = document.createElement('i'); e.style.cssText = 'display:block;width:30px;height:50px;background:center/contain no-repeat;' + st; e.style.backgroundImage = u; d.append(e); };
      ek('1 kopya', (d) => { const e = o.cloneNode(true); e.style.setProperty('--coin', '48px'); d.append(e); });
      ek('2 kopya gölgesiz', (d) => { const e = o.cloneNode(true); e.style.setProperty('--coin', '48px'); e.style.setProperty('filter', 'none', 'important'); d.append(e); });
      ek('3 satır içi', zemin(''));
      ek('4 satır içi gölge', zemin('filter:drop-shadow(0 2px 3px #0004)'));
      ek('5 img', (d) => { const e = new Image(30); e.src = u.slice(5, -2); d.append(e); });
      ek('6 img gölge', (d) => { const e = new Image(30); e.src = u.slice(5, -2); e.style.filter = 'drop-shadow(0 2px 3px #0004)'; d.append(e); });
      ek('7 yeni adres', (d) => { const e = document.createElement('i'); e.style.cssText = `display:block;width:30px;height:50px;background:url("${u.slice(5, -2)}#a") center/contain no-repeat`; d.append(e); });
      document.body.append(k); await bekle(1500); await ekran('tas-uygulama');
      o.style.display = 'none'; await bekle(200); o.style.display = ''; await bekle(700); k.remove(); await ekran('tas-yeniden');
    },
    async () => {
      await sonuc('Ana sayfa', document.documentElement.scrollWidth <= innerWidth + 1 && /Ayşe/.test(document.body.innerText), `${innerWidth}x${innerHeight}`);
      const tas = getComputedStyle($('.coin-chip .adorn-coin')).backgroundImage.slice(5, -2);
      const im = new Image(); im.src = tas;
      await sonuc('Kredi taşı görünür', await im.decode().then(() => im.naturalWidth > 0, () => false), tas.slice(0, 22));
      await ekran('1-ana-sayfa');
      const t = $('.composer textarea');
      await sonuc('Yazı alanı yakınlaştırmaz (16 px+)', parseFloat(getComputedStyle(t).fontSize) >= 16);
      Object.getOwnPropertyDescriptor(HTMLTextAreaElement.prototype, 'value').set.call(t, 'Hangi ruj bana yakışır?');
      t.dispatchEvent(new Event('input', { bubbles: true })); await bekle(400);
      await dokun('.composer button[type=submit], .composer [aria-label*="önder"]', 2200);
      await sonuc('Cevap ve ürün çizelgesi', $('.pick-table')); await ekran('2-cevap');
      scrollTo(0, 300); await bekle(700); await ekran('2b-kaydirilmis');
    },
    ...[0, 1].map((i) => async () => {
      await dokun('.coin-chip'); await dokun('.credits-premium', 120);
      const iz = []; for (const t of [0, 200, 700, 1200]) { await bekle(t); iz.push(orta().join(',')); }
      const acik = ($('.plan.is-on') || { dataset: {} }).dataset.plan;
      await sonuc(`Premium Plus ile açılır (${i + 1})`, acik === 'plus' && Math.abs(orta()[1]) <= 3, iz.join(' | ') + ' ' + acik);
      if (i === 0) await ekran('3-premium');
    }),
    async () => {
      await dokun('.header-orb, .menu-btn, [aria-label^="Güzellik alan"]'); await ekran('4-menu');
      await dokun('.stk-tile, .stk', 1500); await ekran('5-seri');
      for (let i = 0; i < 3; i++) await dokun('.stkp-task:not(.is-done):not(.is-going)', 1900);
      await bekle(1500);
      const d = Object.values(JSON.parse(localStorage['adorn:streak']).done || {}).map((a) => a.length).join();
      await sonuc('Üç görev tamamlanır', d === '3', d);
      await dokun('.glow-page-head button'); await dokun('.coin-chip');
      [...document.querySelectorAll('.credits-tasks li')].pop().querySelector('button').click(); await bekle(800);
      const k = JSON.parse(localStorage['adorn:credits']).bal;
      await sonuc('Seri ödülü +2 alınır', k === 14, k); await ekran('6-kredi');
    },
    async () => { await ekran('7-koyu'); await sonuc('Koyu tema açılır', document.documentElement.dataset.theme === 'dark'); },
  ];
  addEventListener('load', async () => {
    const n = +(sessionStorage.getItem('oto') ?? -1) + 1;
    if (n === 0 && !sessionStorage.getItem('oto0')) { localStorage.clear(); sessionStorage.setItem('oto0', '1'); return location.reload(); }
    await bekle(2500);
    try { await adimlar[n](); } catch (e) { await sonuc('adım ' + n, false, e.message); await ekran('hata-' + n); }
    if (hata.length) await sonuc('JavaScript hatası yok, adım ' + n, false, hata.join('; '));
    sessionStorage.setItem('oto', n);
    if (n + 1 >= adimlar.length) return yolla('bitti');
    kur(n + 1 === adimlar.length - 1 ? 'dark' : 'light');
    location.reload();
  });
})();
