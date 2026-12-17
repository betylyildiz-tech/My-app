# Yirmi dokuzuncu tur (CSS: round29.css): seri sayfası.
# - Menüdeki seri kartı dokunulabilir; dokununca tam sayfa "Your streak" açılır.
# - Üstte kredi taşı mavisinde kristal alev, gün sayısı, her gün değişen bir cesaret sözü
#   ve haftanın noktaları. Devam eden seride her 30 günde aleve bir efekt eklenir
#   (1 büyür, 2 parıltı, 3 huzme, 4 kıvılcım, 5 hale, 6 ışık süzülmesi; 7-12 güçlenir).
# - Bugünün adımları: dokununca açık parlak maviden koyuya dolup yukarı süzülerek kaybolur,
#   her dokunuşta titreşim. "Check today" kalan adımları söyler.
# - Aşağı kaydırınca yılın gün ızgarası ve "yıl sonunda gelişimini burada göreceksin".
# - Yıl sonu (31 Aralık ya da yeni yılın ilk açılışı): "Congratulations!" ile alev ekranı
#   kaplayıp patlar, mavi ekranda yılın özeti (gün, en uzun seri, adımlar, en güçlü ay).
# Geri almak için patches.py'deki patches29 exec satırı ve build.sh içindeki
# round29.css çıkarılıp yeniden derlenir.

p("r29-page", """  function __GlowCard({ glow: e, onOpen: t }) {""", """  // 29: seri sayfası. Üstte kristal alev, gün ve günün cesaret sözü; altında bugünün adımları
  // (dokununca maviye dolup yukarı süzülerek kaybolur), kontrol düğmesi; aşağı kaydırınca yılın
  // gün ızgarası. Devam eden seride her 30 günde aleve bir efekt daha eklenir (en çok 12).
  var __MOTIV = [
    `You’re doing great!`,
    `Perfect!`,
    `Don’t give up!`,
    `Keep shining!`,
    `Look at you go!`,
    `Small steps, big glow.`,
    `You showed up. That counts.`,
    `Brilliant!`,
    `Your flame is growing.`,
    `Proud of you!`,
    `Keep going, you’ve got this!`,
    `Glowing already!`,
  ];
  function __doy(e = new Date()) {
    return Math.round((new Date(e.getFullYear(), e.getMonth(), e.getDate()) - new Date(e.getFullYear(), 0, 1)) / 864e5);
  }
  function __stkStage(e) {
    return Math.min(12, Math.floor(e / 30));
  }
  function __stkYearDays(e, t) {
    return e.filter((e) => e.startsWith(`${t}-`));
  }
  function __stkLongest(e) {
    let t = [...e].sort(),
      n = 0,
      r = 0,
      i = null;
    for (let a of t) (r = i && iu(i, 1) === a ? r + 1 : 1), (n = Math.max(n, r)), (i = a);
    return n;
  }
  // Yıl sonu özeti: 31 Aralık'ta o yıl için, yeni yılın ilk açılışında geçen yıl için bir kez
  function __wrapDue(e) {
    let t = new Date(),
      n = t.getFullYear(),
      r = Array.isArray(e.wrapped) ? e.wrapped : [];
    return t.getMonth() === 11 && t.getDate() === 31 && !r.includes(n)
      ? n
      : !r.includes(n - 1) && __stkYearDays(e.days, n - 1).length
        ? n - 1
        : null;
  }
  function __monthName(e, t = `long`) {
    try {
      return new Date(2026, e, 1).toLocaleDateString(O === `en` ? `en-US` : O, { month: t });
    } catch {
      return ``;
    }
  }
  function __CrystalFlame({ size: e = 120 }) {
    return (0, R.jsxs)(`svg`, {
      className: `cf`,
      viewBox: `0 0 64 64`,
      width: e,
      height: e,
      "aria-hidden": `true`,
      children: [
        (0, R.jsxs)(`defs`, {
          children: [
            (0, R.jsxs)(`linearGradient`, {
              id: `cf-g`,
              x1: `0`,
              y1: `1`,
              x2: `0`,
              y2: `0`,
              children: [
                (0, R.jsx)(`stop`, { offset: `0`, className: `cf-s0` }),
                (0, R.jsx)(`stop`, { offset: `.55`, className: `cf-s1` }),
                (0, R.jsx)(`stop`, { offset: `1`, className: `cf-s2` }),
              ],
            }),
            (0, R.jsxs)(`linearGradient`, {
              id: `cf-gl`,
              x1: `0`,
              y1: `0`,
              x2: `1`,
              y2: `1`,
              children: [
                (0, R.jsx)(`stop`, { offset: `0`, className: `cf-hl`, stopOpacity: `.9` }),
                (0, R.jsx)(`stop`, { offset: `.5`, className: `cf-hl`, stopOpacity: `0` }),
              ],
            }),
          ],
        }),
        (0, R.jsx)(`path`, { d: __FLAME, fill: `url(#cf-g)` }),
        (0, R.jsx)(`path`, { d: __FLAME, fill: `url(#cf-gl)` }),
        (0, R.jsx)(`path`, {
          className: `cf-core`,
          d: `M32 53c-5.2 0-8.6-3.4-8.6-8 0-4.4 3.4-7.8 6.6-11.8.9-1.1 3.1-1.1 4 0 3.2 4 6.6 7.4 6.6 11.8 0 4.6-3.4 8-8.6 8Z`,
        }),
      ],
    });
  }
  function __StreakWrap({ year: e, store: t, onClose: n }) {
    let [r, i] = (0, y.useState)(() => (hp() ? `sum` : `grow`)),
      a = __stkYearDays(t.days, e),
      o = __stkLongest(a),
      s = (t.steps && t.steps[e]) || 0,
      c = Array.from({ length: 12 }, () => 0);
    a.forEach((e) => c[Number(e.slice(5, 7)) - 1]++);
    let l = c.indexOf(Math.max(...c));
    (0, y.useEffect)(() => {
      if (r === `sum`) return;
      to(`success`);
      let e = window.setTimeout(() => (i(`burst`), to(`success`)), 1900),
        t = window.setTimeout(() => i(`sum`), 2600);
      return () => (window.clearTimeout(e), window.clearTimeout(t));
    }, []);
    let u = (e, t) =>
      (0, R.jsxs)(`li`, {
        children: [(0, R.jsx)(`strong`, { children: e }), (0, R.jsx)(`small`, { children: t })],
      });
    return (0, R.jsxs)(`div`, {
      className: `stkw is-${r}`,
      role: `dialog`,
      "aria-modal": `true`,
      "aria-label": I(`Your {year} in Adorn`, { year: e }),
      children: [
        (0, R.jsxs)(`div`, {
          className: `stkw-stage`,
          "aria-hidden": r === `sum`,
          children: [
            (0, R.jsx)(`div`, { className: `stkw-flame`, children: (0, R.jsx)(__CrystalFlame, { size: 160 }) }),
            (0, R.jsx)(`h2`, { className: `stkw-congrats`, children: I(`Congratulations!`) }),
          ],
        }),
        r === `sum` &&
          (0, R.jsxs)(`div`, {
            className: `stkw-sum`,
            children: [
              (0, R.jsx)(`small`, { className: `stkw-year`, children: e }),
              (0, R.jsx)(`h2`, { children: I(`Your {year} in Adorn`, { year: e }) }),
              (0, R.jsxs)(`ul`, {
                className: `stkw-stats`,
                children: [
                  u(a.length, I(`days you showed up`)),
                  u(he(o, `{n} day`, `{n} days`), I(`longest streak`)),
                  u(s, I(`steps completed`)),
                  a.length > 0 && u(__monthName(l), I(`your strongest month`)),
                ],
              }),
              (0, R.jsx)(`p`, {
                className: `stkw-note`,
                children: I(`You kept showing up for yourself. Here’s to next year!`),
              }),
              (0, R.jsx)(`button`, {
                type: `button`,
                className: `stkw-close`,
                onClick: n,
                children: I(`Close`),
              }),
            ],
          }),
      ],
    });
  }
  function __StreakPage({ onAsk: __ask }) {
    let [t, n] = (0, y.useState)(__stkRead),
      r = ru(),
      i = __stkCount(t.days),
      a = ou(`skin`, ((Math.max(1, i) - 1) % 30) + 1),
      o = t.done[r] || [],
      [s, c] = (0, y.useState)(() => new Set(o)),
      [l, u] = (0, y.useState)(``),
      [w, __w] = (0, y.useState)(() => __wrapDue(t)),
      d = a.filter((e) => o.includes(e.id)).length,
      f = d === a.length,
      g = __stkStage(i),
      h = new Set(t.days),
      m = new Date(),
      v = m.getFullYear(),
      x = new Date(v, 1, 29).getMonth() === 1 ? 366 : 365,
      b = __doy(m);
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
        u(``),
        to(`success`);
    }
    return (0, R.jsxs)(`div`, {
      className: `stkp ${Array.from({ length: g }, (e, t) => `fx${t + 1}`).join(` `)}`,
      "data-stage": g,
      children: [
        (0, R.jsxs)(`div`, {
          className: `stkp-hero`,
          children: [
            (0, R.jsxs)(`div`, {
              className: `stkp-flame ${f ? `is-full` : ``}`,
              children: [
                (0, R.jsx)(`span`, { className: `fx-rays`, "aria-hidden": `true` }),
                (0, R.jsx)(`span`, { className: `fx-halo`, "aria-hidden": `true` }),
                (0, R.jsx)(`span`, {
                  className: `fx-sparks`,
                  "aria-hidden": `true`,
                  children: [0, 1, 2, 3, 4, 5].map((e) => (0, R.jsx)(`i`, {}, e)),
                }),
                (0, R.jsx)(`span`, {
                  className: `fx-embers`,
                  "aria-hidden": `true`,
                  children: [0, 1, 2, 3, 4].map((e) => (0, R.jsx)(`i`, {}, e)),
                }),
                (0, R.jsx)(__CrystalFlame, { size: 128 }),
              ],
            }),
            (0, R.jsxs)(`p`, {
              className: `stkp-days`,
              children: [(0, R.jsx)(`strong`, { children: i }), I(i === 1 ? `day` : `days`)],
            }),
            (0, R.jsx)(`p`, { className: `stkp-motiv`, children: I(__MOTIV[b % __MOTIV.length]) }),
            (0, R.jsx)(`div`, {
              className: `stkp-week`,
              "aria-hidden": `true`,
              children: __stkWeek().map((e) =>
                (0, R.jsx)(`i`, { className: `${h.has(e.key) ? `is-on` : ``} ${e.today ? `is-today` : ``}` }, e.key),
              ),
            }),
          ],
        }),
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
        f &&
          (0, R.jsx)(`p`, {
            className: `glow-done-note`,
            children: I(`See you tomorrow. Your flame is full.`),
          }),
        (0, R.jsx)(`button`, {
          type: `button`,
          className: `stkp-check`,
          onClick: () => {
            f
              ? (u(I(`See you tomorrow. Your flame is full.`)), to(`success`))
              : (u(he(a.length - d, `{n} step left today`, `{n} steps left today`)), to(`tap`));
          },
          children: I(`Check today`),
        }),
        (0, R.jsx)(`p`, { className: `stkp-msg`, role: `status`, children: l }),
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
        w &&
          (0, R.jsx)(__StreakWrap, {
            year: w,
            store: t,
            onClose: () => {
              let e = __stkRead();
              __stkWrite({ wrapped: [...(Array.isArray(e.wrapped) ? e.wrapped : []), w] }), __w(null);
            },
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
