# Yirmi sekizinci tur (CSS: round28.css): menüdeki "Start a glow-up" kartının yerine,
# aynı yerde siyah bir seri kartı (kullanıcının verdiği referansın uyarlaması):
# solda alev ve altında "N gün", sağda "N / 365", parlayan çubuk ve haftanın günleri.
# Seri uygulamaya giriş serisidir: uygulamanın açıldığı her gün "adorn:streak" içinde
# tutulur, ilk açılış ilk gündür. Kategori kataloğu olduğu gibi kalır.
# Geri almak için patches.py'deki patches28 exec satırı ve build.sh içindeki
# round28.css çıkarılıp yeniden derlenir.

p("r28-components", """  function __GlowCard({ glow: e, onOpen: t }) {""", """  // 28: uygulamaya giriş serisi. Açılan her gün "adorn:streak" içine yazılır (son 400 gün);
  // ilk açılış ilk gündür. Okuma her seferinde bugünü ekler, böylece gece yarısını geçen
  // açık bir oturum da yeni günü sayar.
  function __stkRead() {
    let e = null;
    try {
      e = JSON.parse(__lsGet(`adorn:streak`) || `null`);
    } catch {}
    (!e || typeof e != `object`) && (e = {});
    let t = ru(),
      n = Array.isArray(e.days) ? e.days.filter((e) => /^\\d{4}-\\d\\d-\\d\\d$/.test(e)) : [];
    n.includes(t) ||
      ((n = [...n, t].sort().slice(-400)),
      __lsSet(`adorn:streak`, JSON.stringify({ ...e, days: n })));
    return { ...e, days: n, done: e.done && typeof e.done == `object` ? e.done : {} };
  }
  function __stkWrite(e) {
    __lsSet(`adorn:streak`, JSON.stringify({ ...__stkRead(), ...e }));
  }
  function __stkCount(e) {
    let t = new Set(e),
      n = ru(),
      r = 0;
    for (; t.has(n); ) r++, (n = iu(n, -1));
    return r;
  }
  // Pazartesiden pazara bu hafta; gün adları uygulamanın dilinde (Intl)
  function __stkWeek() {
    let e = new Date(),
      t = (e.getDay() + 6) % 7,
      n = [];
    for (let r = 0; r < 7; r++) {
      let i = new Date(e.getFullYear(), e.getMonth(), e.getDate() - t + r),
        a = ``;
      try {
        a = i.toLocaleDateString(O === `en` ? `en-US` : O, { weekday: `short` }).replace(/\\.$/, ``);
      } catch {}
      n.push({ key: ru(i), label: a, today: r === t });
    }
    return n;
  }
  typeof window < `u` &&
    (__stkRead(),
    document.addEventListener(`visibilitychange`, () => {
      document.visibilityState === `visible` && __stkRead();
    }));
  function __StkFlame() {
    return (0, R.jsxs)(`svg`, {
      className: `stk-flame`,
      viewBox: `0 0 64 64`,
      "aria-hidden": `true`,
      children: [
        (0, R.jsx)(`defs`, {
          children: (0, R.jsxs)(`linearGradient`, {
            id: `stk-fl`,
            x1: `0`,
            y1: `1`,
            x2: `0`,
            y2: `0`,
            children: [
              (0, R.jsx)(`stop`, { offset: `0`, stopColor: `var(--fr-deep)` }),
              (0, R.jsx)(`stop`, { offset: `.6`, stopColor: `var(--fr-mid)` }),
              (0, R.jsx)(`stop`, { offset: `1`, stopColor: `var(--fr-light)` }),
            ],
          }),
        }),
        (0, R.jsx)(`path`, { d: __FLAME, fill: `url(#stk-fl)` }),
        (0, R.jsx)(`path`, {
          className: `stk-flame-core`,
          d: `M32 53c-5.2 0-8.6-3.4-8.6-8 0-4.4 3.4-7.8 6.6-11.8.9-1.1 3.1-1.1 4 0 3.2 4 6.6 7.4 6.6 11.8 0 4.6-3.4 8-8.6 8Z`,
        }),
      ],
    });
  }
  var __STK_TICK = (0, R.jsx)(`svg`, {
    viewBox: `0 0 20 20`,
    "aria-hidden": `true`,
    children: (0, R.jsx)(`path`, { d: `M5.5 10.4l3 3 6-6.4` }),
  });
  function __StreakCard() {
    let [e] = (0, y.useState)(__stkRead),
      t = __stkCount(e.days),
      n = new Set(e.days);
    return (0, R.jsxs)(`div`, {
      className: `stk`,
      role: `group`,
      "aria-label": I(`Your streak`),
      children: [
        (0, R.jsxs)(`span`, {
          className: `stk-tile`,
          children: [
            (0, R.jsx)(__StkFlame, {}),
            (0, R.jsx)(`strong`, { className: `stk-days`, children: he(t, `{n} day`, `{n} days`) }),
          ],
        }),
        (0, R.jsxs)(`span`, {
          className: `stk-side`,
          children: [
            (0, R.jsxs)(`span`, {
              className: `stk-score`,
              children: [
                (0, R.jsx)(`strong`, { children: t }),
                (0, R.jsx)(`span`, { children: ` / 365` }),
              ],
            }),
            (0, R.jsx)(`span`, {
              className: `stk-bar`,
              "aria-hidden": `true`,
              children: (0, R.jsx)(`i`, { style: { width: `${Math.min(1, t / 365) * 100}%` } }),
            }),
            (0, R.jsx)(`span`, {
              className: `stk-week`,
              children: __stkWeek().map((e) =>
                (0, R.jsxs)(
                  `span`,
                  {
                    className: `stk-day ${n.has(e.key) ? `is-done` : ``}`,
                    children: [
                      (0, R.jsx)(`i`, { children: n.has(e.key) ? __STK_TICK : null }),
                      (0, R.jsx)(`small`, { children: e.label }),
                    ],
                  },
                  e.key,
                ),
              ),
            }),
          ],
        }),
      ],
    });
  }
  function __GlowCard({ glow: e, onOpen: t }) {""")

p("r28-glow-slot", """                children: (0, R.jsx)(__GlowCard, { glow: __g, onOpen: __og }),""", """                children: (0, R.jsx)(__StreakCard, {}),""")
