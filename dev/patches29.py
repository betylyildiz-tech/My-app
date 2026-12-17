# Yirmi dokuzuncu tur (CSS: round29.css): seri sayfası.
# - Menüdeki seri kartı dokunulabilir; dokununca tam sayfa "Your streak" açılır.
# - Üstte yalnızca glow-up sayfasındaki sıvı alev (halkasız, kredi taşı mavisinde) ve gün sayısı.
#   Alev bugünün adımlarıyla dolar. Devam eden seride her 30 günde aleve bir efekt eklenir
#   (1 büyür, 2 kıvılcımlar yükselir, 3 ışık süzülür; en çok 12 aşama sayılır).
# - Bugünün adımları: dokununca açık parlak maviden koyuya dolup yukarı süzülerek kaybolur,
#   her dokunuşta titreşim; en üstte sırayla büyük bir övgü çıkar (Nice!, You got it!,
#   son adımda Perfect!); hepsi bitince boş ekranda yalnız o kalır ve alevin çevresinden sis süzülür.
# - Aşağı kaydırınca yılın gün ızgarası ve "yıl sonunda gelişimini burada göreceksin".
# Geri almak için patches.py'deki patches29 exec satırı ve build.sh içindeki
# round29.css çıkarılıp yeniden derlenir.

p("r29-page", """  function __GlowCard({ glow: e, onOpen: t }) {""", """  // 29: seri sayfası. Üstte kristal alev, gün ve günün cesaret sözü; altında bugünün adımları
  // (dokununca maviye dolup yukarı süzülerek kaybolur), kontrol düğmesi; aşağı kaydırınca yılın
  // gün ızgarası. Devam eden seride her 30 günde aleve bir efekt daha eklenir (en çok 12).
  function __doy(e = new Date()) {
    return Math.round((new Date(e.getFullYear(), e.getMonth(), e.getDate()) - new Date(e.getFullYear(), 0, 1)) / 864e5);
  }
  function __stkStage(e) {
    return Math.min(12, Math.floor(e / 30));
  }
  function __stkYearDays(e, t) {
    return e.filter((e) => e.startsWith(`${t}-`));
  }
  function __monthName(e, t = `long`) {
    try {
      return new Date(2026, e, 1).toLocaleDateString(O === `en` ? `en-US` : O, { month: t });
    } catch {
      return ``;
    }
  }
  function __StreakPage({ onAsk: __ask }) {
    let [t, n] = (0, y.useState)(__stkRead),
      r = ru(),
      i = __stkCount(t.days),
      a = ou(`skin`, ((Math.max(1, i) - 1) % 30) + 1),
      o = t.done[r] || [],
      [s, c] = (0, y.useState)(() => new Set(o)),
      d = a.filter((e) => o.includes(e.id)).length,
      g = __stkStage(i),
      h = new Set(t.days),
      m = new Date(),
      v = m.getFullYear(),
      x = new Date(v, 1, 29).getMonth() === 1 ? 366 : 365,
      b = __doy(m),
      // Övgü sırası: son adımda "Perfect!", öncekilerde sırayla "Nice!" ve "You got it!"
      l = d ? (d >= a.length ? `Perfect!` : d % 2 ? `Nice!` : `You got it!`) : ``;
    function p(e) {
      let t = __stkRead(),
        a = t.done[r] || [],
        o = iu(r, -30),
        s = {};
      if (a.includes(e)) return;
      Object.keys(t.done).forEach((e) => e >= o && (s[e] = t.done[e]));
      let c = { ...(t.steps || {}) };
      (c[v] = (c[v] || 0) + 1),
        __stkWrite({ done: { ...s, [r]: [...a, e] }, steps: c }),
        n(__stkRead()),
        to(`success`);
    }
    return (0, R.jsxs)(`div`, {
      className: `glow glow-v2 stkp ${d && d >= a.length ? `is-perfect` : ``} ${Array.from({ length: g }, (e, t) => `fx${t + 1}`).join(` `)}`,
      "data-stage": g,
      children: [
        (0, R.jsxs)(`div`, {
          className: `stkp-hero`,
          children: [
            // Hepsi bitince alevin çevresinden süzülen sis
            (0, R.jsx)(`span`, {
              className: `stkp-mist`,
              "aria-hidden": `true`,
              children: [0, 1, 2, 3, 4].map((e) => (0, R.jsx)(`i`, {}, e)),
            }),
            (0, R.jsx)(__FlameRing, {
              progress: 0,
              today: a.length ? d / a.length : 0,
              streak: i,
            }),
          ],
        }),
        l &&
          (0, R.jsx)(
            `p`,
            { className: `stkp-praise ${d >= a.length ? `is-final` : ``}`, role: `status`, children: I(l) },
            l,
          ),
        (0, R.jsx)(`ul`, {
          className: `stkp-tasks`,
          "aria-label": I(`Today`),
          children: a
            .filter((e) => !s.has(e.id))
            .map((e) =>
              (0, R.jsx)(
                `li`,
                {
                  children: (0, R.jsx)(`button`, {
                    type: `button`,
                    className: `stkp-task ${o.includes(e.id) ? `is-going` : ``}`,
                    "aria-label": `${I(`Complete`)} ${I(e.title)}`,
                    disabled: o.includes(e.id),
                    onClick: () => p(e.id),
                    onAnimationEnd: (t) => {
                      t.animationName === `stkp-rise` && c((t) => new Set(t).add(e.id));
                    },
                    children: I(e.title),
                  }),
                },
                e.id,
              ),
            ),
        }),
        (0, R.jsxs)(`section`, {
          className: `stkp-year`,
          "aria-label": I(`Your year`),
          children: [
            (0, R.jsx)(`div`, {
              className: `stkp-grid`,
              children: Array.from({ length: x }, (e, t) => {
                let n = ru(new Date(v, 0, t + 1));
                return (0, R.jsx)(`i`, { className: `${h.has(n) ? `is-on` : ``} ${t === b ? `is-today` : ``}` }, t);
              }),
            }),
            (0, R.jsxs)(`div`, {
              className: `stkp-legend`,
              children: [
                (0, R.jsx)(`span`, { children: __monthName(0, `short`) }),
                (0, R.jsx)(`span`, { children: I(`At the end of the year, you’ll see your progress here.`) }),
                (0, R.jsx)(`span`, { children: __monthName(11, `short`) }),
              ],
            }),
          ],
        }),
      ],
    });
  }
  function __GlowCard({ glow: e, onOpen: t }) {""")

# Menüdeki kart dokunulabilir olur
p("r29-card-btn", """  function __StreakCard() {
    let [e] = (0, y.useState)(__stkRead),
      t = __stkCount(e.days),
      n = new Set(e.days);
    return (0, R.jsxs)(`div`, {
      className: `stk`,
      role: `group`,
      "aria-label": I(`Your streak`),""", """  function __StreakCard({ onOpen: __o }) {
    let [e] = (0, y.useState)(__stkRead),
      t = __stkCount(e.days),
      n = new Set(e.days);
    return (0, R.jsxs)(`button`, {
      type: `button`,
      className: `stk`,
      "aria-label": `${I(`Your streak`)}: ${he(t, `{n} day`, `{n} days`)}`,
      onClick: __o,""")

p("r29-card-open", """                children: (0, R.jsx)(__StreakCard, {}),""", """                children: (0, R.jsx)(__StreakCard, { onOpen: __og }),""")

p("r29-main-route", """                  glow: P,
                  onGlow: () => rn(`glow`),""", """                  glow: P,
                  onGlow: () => rn(`streak`),""")

p("r29-main-page", """              z === `glow` &&
                (0, R.jsxs)(`div`, {
                  className: `glow-page`,""", """              z === `streak` &&
                (0, R.jsxs)(`div`, {
                  className: `glow-page stk-page`,
                  role: `dialog`,
                  "aria-modal": `true`,
                  "aria-label": I(`Your streak`),
                  children: [
                    (0, R.jsxs)(`div`, {
                      className: `glow-page-head`,
                      children: [
                        (0, R.jsx)(`h2`, { className: `dialog-title`, children: I(`Your streak`) }),
                        (0, R.jsx)(q, {
                          variant: `ghost`,
                          size: `icon`,
                          "aria-label": I(`Close window`),
                          onClick: () => We(null),
                          children: (0, R.jsx)(No, {}),
                        }),
                      ],
                    }),
                    (0, R.jsx)(`div`, {
                      className: `glow-page-body`,
                      children: (0, R.jsx)(__StreakPage, { onAsk: zn }),
                    }),
                  ],
                }),
              z === `glow` &&
                (0, R.jsxs)(`div`, {
                  className: `glow-page`,""")

p("r29-sheet-open", """                open: z !== null && z !== `glow`,""", """                open: z !== null && z !== `glow` && z !== `streak`,""")

p("r29-escape", """We((e) => (e === `glow` ? null : e)));""", """We((e) => (e === `glow` || e === `streak` ? null : e)));""")
