# 27. tur — menüdeki "Güzellik alanları" kataloğu. Dönen tekerlek yerine beş sade düzenden biri;
# başlıkların yanındaki yuvarlak simgeler yok. Önizleme: ?menu=a|b|c|d|e (cihazda adorn:menu-style
# anahtarına yazılır). patches.py içinden exec ile çalışır.
p("27-stil-oku", """      S = (0, y.useRef)(void 0),
      [C, w] = (0, y.useState)(!1);""",
"""      S = (0, y.useRef)(void 0),
      [C, w] = (0, y.useState)(!1),
      // 27: seçilen menü düzeni
      __ms = __menuStyle();""")
p("27-panel-sinif", """            className: `escalator-panel ${t ? `is-closing` : ``} ${h.length <= 3 ? `is-few` : ``}`,""",
"""            className: `escalator-panel ${t ? `is-closing` : ``} ${h.length <= 3 ? `is-few` : ``} ${__ms ? `esc-alt-on esc-style-${__ms}` : ``}`,""")
p("27-katalog", """              (0, R.jsx)(`div`, {
                className: `escalator`,
                ref: u,""",
"""              __ms
                ? (0, R.jsx)(__EscAlt, {
                    variant: __ms,
                    items: h,
                    active: e,
                    t: m,
                    onPick: (e) => (e === Ol ? i() : r(e)),
                  })
                : (0, R.jsx)(`div`, {
                className: `escalator`,
                ref: u,""")
p("27-bilesen", """  function __MedNote() {""",
"""  // 27: menü düzeni (a liste, b kapsül + kart, c ızgara, d büyük başlıklar, e gruplu liste)
  function __menuStyle() {
    let e = ``;
    try {
      let t = new URLSearchParams(window.location.search).get(`menu`);
      t && /^[abcde]$/.test(t) && localStorage.setItem(`adorn:menu-style`, t);
      e = localStorage.getItem(`adorn:menu-style`) ?? ``;
    } catch {}
    return /^[abcde]$/.test(e) ? e : ``;
  }
  function __EscAlt({ variant: v, items: h, active: a, t: m, onPick: k }) {
    let __et = (e) => m(e === Ol ? `esc.trending` : `area.${e}`),
      __ed = (e) => (e === Ol ? m(`esc.trendingCard`) : m(`desc.${e}`) || Yc[e]),
      [s, S] = (0, y.useState)(h.includes(a) ? a : h[0]);
    if (v === `e`) {
      // 27e: ayarlar ekranlarındaki gibi küçük başlıklı gruplar; satırda yalnız ad, açık alan sağda belirtilir.
      let __mk = h.filter((e) => __adornMakeupAreas.includes(e)),
        __gr = [
          [I(`Discover`), h.filter((e) => e === Ol)],
          [I(`Care`), h.filter((e) => e !== Ol && !__mk.includes(e))],
          [I(`Makeup steps`), __mk],
        ].filter((e) => e[1].length);
      return (0, R.jsxs)(`div`, {
        className: `esc-alt esc-alt-e`,
        children: [
          (0, R.jsx)(`h2`, { className: `esc-alt-title`, children: I(`Beauty areas`) }),
          ...__gr.map(([e, t]) =>
            (0, R.jsxs)(
              `section`,
              {
                className: `esc-group`,
                children: [
                  (0, R.jsx)(`h3`, { className: `esc-group-label`, children: e }),
                  (0, R.jsx)(`ul`, {
                    children: t.map((e) =>
                      (0, R.jsx)(
                        `li`,
                        {
                          children: (0, R.jsxs)(`button`, {
                            type: `button`,
                            className: `esc-item ${e === a ? `is-current` : ``}`,
                            "aria-current": e === a ? `true` : void 0,
                            onClick: () => k(e),
                            children: [
                              (0, R.jsx)(`span`, {
                                className: `esc-item-text`,
                                children: (0, R.jsx)(`strong`, { children: __et(e) }),
                              }),
                              e === a &&
                                (0, R.jsx)(`span`, {
                                  className: `esc-item-meta`,
                                  children: I(`Open now`),
                                }),
                              (0, R.jsx)(mo, { className: `esc-item-chevron`, "aria-hidden": `true` }),
                            ],
                          }),
                        },
                        e,
                      ),
                    ),
                  }),
                ],
              },
              e,
            ),
          ),
        ],
      });
    }
    if (v === `b`)
      return (0, R.jsxs)(`div`, {
        className: `esc-alt esc-alt-b`,
        children: [
          (0, R.jsx)(`div`, {
            className: `esc-chips`,
            role: `tablist`,
            children: h.map((e) =>
              (0, R.jsx)(
                `button`,
                {
                  type: `button`,
                  role: `tab`,
                  "aria-selected": e === s,
                  className: `esc-chip ${e === s ? `is-on` : ``}`,
                  onClick: () => S(e),
                  children: __et(e),
                },
                e,
              ),
            ),
          }),
          (0, R.jsxs)(`div`, {
            className: `esc-feature`,
            role: `tabpanel`,
            children: [
              (0, R.jsx)(`strong`, { children: __et(s) }),
              (0, R.jsx)(`p`, { children: __ed(s) }),
              (0, R.jsx)(`button`, {
                type: `button`,
                className: `esc-feature-go`,
                onClick: () => k(s),
                children: s === Ol ? I(`Tap to see them`) : I(`Start chat`),
              }),
            ],
          }),
        ],
      });
    return (0, R.jsx)(`ul`, {
      className: `esc-alt esc-alt-${v}`,
      children: h.map((e, t) =>
        (0, R.jsx)(
          `li`,
          {
            children: (0, R.jsxs)(`button`, {
              type: `button`,
              className: `esc-item ${e === a ? `is-current` : ``}`,
              "aria-current": e === a ? `true` : void 0,
              onClick: () => k(e),
              children: [
                v === `d` &&
                  (0, R.jsx)(`span`, {
                    className: `esc-item-no`,
                    "aria-hidden": `true`,
                    children: String(t + 1).padStart(2, `0`),
                  }),
                (0, R.jsxs)(`span`, {
                  className: `esc-item-text`,
                  children: [
                    (0, R.jsx)(`strong`, { children: __et(e) }),
                    (v !== `d` || e === a) &&
                      (0, R.jsx)(`small`, { children: __ed(e) }),
                  ],
                }),
                v !== `c` &&
                  (0, R.jsx)(mo, { className: `esc-item-chevron`, "aria-hidden": `true` }),
              ],
            }),
          },
          e,
        ),
      ),
    });
  }
  function __MedNote() {""")
