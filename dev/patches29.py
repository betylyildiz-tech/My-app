# Yirmi dokuzuncu tur (CSS: round29.css): seri sayfası.
# - Menüdeki seri kartı dokunulabilir; dokununca tam sayfa "Your streak" açılır.
# - Sayfada glow-up sayfasındaki sıvı alev ve halka: halka yıl ilerlemesi (gün / 365),
#   alevin dolması bugünün adımları. Altında "Check today" düğmesi kalan adımları söyler.
# - Günlük adımlar (sabah, günün ipucu, akşam) eskiden olduğu gibi basılı tutunca dolup
#   kaybolan kartlar; işaretler "adorn:streak" içinde günlük tutulur.
# - Altta boşluk ve ortada "yıl sonunda gelişimini burada göreceksin" yazısı.
# - Alev mavi tonda (is-blue); eski kahve tonu için sınıf kaldırılır.
# Geri almak için patches.py'deki patches29 exec satırı ve build.sh içindeki
# round29.css çıkarılıp yeniden derlenir.

p("r29-page", """  function __GlowCard({ glow: e, onOpen: t }) {""", """  // 29: seri sayfası. Günlük adımlar cilt programının 30 günlük döngüsünden gelir.
  function __StreakPage({ onAsk: e }) {
    let [t, n] = (0, y.useState)(__stkRead),
      r = ru(),
      i = __stkCount(t.days),
      a = ou(`skin`, ((Math.max(1, i) - 1) % 30) + 1),
      o = t.done[r] || [],
      [s, c] = (0, y.useState)(() => new Set(o)),
      [l, u] = (0, y.useState)(``),
      d = a.filter((e) => o.includes(e.id)).length,
      f = d === a.length;
    function p(e) {
      let t = __stkRead(),
        a = t.done[r] || [],
        o = iu(r, -30),
        s = {};
      Object.keys(t.done).forEach((e) => e >= o && (s[e] = t.done[e]));
      a.includes(e) || (__stkWrite({ done: { ...s, [r]: [...a, e] } }), n(__stkRead()), u(``));
    }
    return (0, R.jsxs)(`div`, {
      className: `glow glow-v2 stkp is-blue`,
      children: [
        (0, R.jsxs)(`div`, {
          className: `stkp-hero`,
          children: [
            (0, R.jsx)(__FlameRing, {
              progress: Math.min(1, i / 365),
              today: a.length ? d / a.length : 0,
              streak: i,
            }),
            (0, R.jsx)(`button`, {
              type: `button`,
              className: `stkp-check ${f ? `is-done` : ``}`,
              onClick: () => {
                f
                  ? (u(I(`See you tomorrow. Your flame is full.`)), to(`success`))
                  : (u(he(a.length - d, `{n} step left today`, `{n} steps left today`)), to(`tap`));
              },
              children: I(`Check today`),
            }),
            (0, R.jsx)(`p`, { className: `stkp-msg`, role: `status`, children: l }),
          ],
        }),
        (0, R.jsxs)(`div`, {
          className: `glow-today`,
          children: [
            (0, R.jsxs)(`h3`, {
              children: [
                I(f ? `Today is done` : `Today`),
                (0, R.jsx)(`span`, {
                  className: `glow-dots`,
                  "aria-label": `${d}/${a.length}`,
                  children: a.map((e) =>
                    (0, R.jsx)(`i`, { className: o.includes(e.id) ? `is-on` : `` }, e.id),
                  ),
                }),
              ],
            }),
            (0, R.jsx)(`ul`, {
              className: `charge-list`,
              children: a
                .filter((e) => !(o.includes(e.id) && s.has(e.id)))
                .map((t) =>
                  (0, R.jsx)(
                    __ChargeTask,
                    {
                      task: t,
                      icon: gu[t.kind],
                      done: o.includes(t.id),
                      onCharge: () => p(t.id),
                      onGone: (e) => c((t) => new Set(t).add(e)),
                      onAsk: e,
                    },
                    t.id,
                  ),
                ),
            }),
            f &&
              (0, R.jsx)(`p`, {
                className: `glow-done-note`,
                children: I(`See you tomorrow. Your flame is full.`),
              }),
          ],
        }),
        (0, R.jsx)(`p`, {
          className: `stkp-year`,
          children: I(`At the end of the year, you’ll see your progress here.`),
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
