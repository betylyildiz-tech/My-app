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
  // Durum çubuğu rengi sayfanın üst rengiyle aynı mı (arada şerit kalmasın)
  const cubuk = async (ad, renk) => { await bekle(700); const r = $('meta[name="theme-color"]').content; await sonuc('Durum çubuğu rengi: ' + ad, r === renk, r); };
  const adimlar = [
    async () => { await ekran('0-ilk-acilis'); await sonuc('İlk açılış', $('.onboarding'), navigator.userAgent); await cubuk('karşılama', 'rgb(255, 255, 255)'); },
    async () => {
      await sonuc('Ana sayfa', document.documentElement.scrollWidth <= innerWidth + 1 && /Ayşe/.test(document.body.innerText), `${innerWidth}x${innerHeight}`);
      const tas = getComputedStyle($('.coin-chip .adorn-coin')).backgroundImage.slice(5, -2);
      const im = new Image(); im.src = tas;
      await sonuc('Kredi taşı görünür', await im.decode().then(() => im.naturalWidth > 0, () => false), tas.slice(0, 22));
      await cubuk('ana sayfa', 'rgb(250, 250, 250)');
      await ekran('1-ana-sayfa');
      const t = $('.composer textarea');
      await sonuc('Yazı alanı yakınlaştırmaz (16 px+)', parseFloat(getComputedStyle(t).fontSize) >= 16);
      Object.getOwnPropertyDescriptor(HTMLTextAreaElement.prototype, 'value').set.call(t, 'Hangi ruj bana yakışır?');
      t.dispatchEvent(new Event('input', { bubbles: true })); await bekle(400);
      await dokun('.composer button[type=submit], .composer [aria-label*="önder"]', 2200);
      await sonuc('Cevap ve ürün çizelgesi', $('.pick-table')); await ekran('2-cevap');
      scrollTo(0, 300); await bekle(700); await ekran('2b-kaydirilmis');
    },
    ...[0, 1, 2, 3].map((i) => async () => {
      await dokun('.coin-chip'); await dokun('.credits-premium', 120);
      const iz = []; for (const t of [0, 200, 700, 1200]) { await bekle(t); iz.push(orta().join(',')); }
      const acik = ($('.plan.is-on') || { dataset: {} }).dataset.plan;
      await sonuc(`Premium Plus ile açılır (${i + 1})`, acik === 'plus' && Math.abs(orta()[1]) <= 3, iz.join(' | ') + ' ' + acik);
      if (i === 0) { await cubuk('Premium', 'rgb(216, 231, 246)'); await ekran('3-premium'); await dokun('.credits-head button', 1500); await cubuk('Premium\'dan krediye', 'rgb(156, 157, 158)'); await ekran('3b-premiumdan-geri'); await dokun('.credits-premium', 1200); await dokun('.credits-head button:last-child', 2200); await ekran('3c-premium-kapandi'); }
    }),
    async () => {
      await dokun('.header-orb, .menu-btn, [aria-label^="Güzellik alan"]'); await ekran('4-menu');
      await dokun('.stk-tile, .stk', 1500); await cubuk('seri', 'rgb(246, 248, 249)'); await ekran('5-seri');
      for (let i = 0; i < 3; i++) await dokun('.stkp-task:not(.is-done):not(.is-going)', 1900);
      await bekle(1500);
      const d = Object.values(JSON.parse(localStorage['adorn:streak']).done || {}).map((a) => a.length).join();
      await sonuc('Üç görev tamamlanır', d === '3', d);
      await dokun('.glow-page-head button'); await dokun('.coin-chip');
      [...document.querySelectorAll('.credits-tasks li')].pop().querySelector('button').click(); await bekle(800);
      const k = JSON.parse(localStorage['adorn:credits']).bal;
      await sonuc('Seri ödülü +2 alınır', k === 14, k); await ekran('6-kredi');
    },
    async () => { await ekran('7-koyu'); await sonuc('Koyu tema açılır', document.documentElement.dataset.theme === 'dark'); await cubuk('koyu ana sayfa', 'rgb(8, 8, 8)');
      await dokun('.coin-chip'); await dokun('.credits-premium', 1500); await cubuk('koyu Premium', 'rgb(16, 26, 36)'); await ekran('8-koyu-premium'); },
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
