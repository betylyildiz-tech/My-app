# 51. tur: Premium üç paket (Basic, Plus, Pro). Fiyat ve haklar: Basic 6 €, Plus 12,99 €, Pro 29,99 €.
# Bütün paketler sınırsız cevap; Plus daha zeki, Pro ileri model. Ödeme hâlâ bağlı değil.
p("51-paketler", "  function __Credits({ need: e, start: t = `main`, glow: n, onClose: r, onShare: i }) {", """  var __PLANS = [
    { id: `basic`, name: `Basic`, price: 6, has: [`Unlimited answers`] },
    { id: `plus`, name: `Plus`, price: 12.99, has: [`Unlimited answers`, `Smarter answers`, `Extended thinking`], pick: !0 },
    { id: `pro`, name: `Pro`, price: 29.99, has: [`Unlimited answers`, `Advanced AI model`, `Professional assistant`, `Makeup artist`] },
  ];
  // Üyenin paketi: Basic gümüş, Plus ve Pro altın görünür. Ödeme bağlanınca bu anahtar yazılacak.
  function __planId() {
    try {
      let e = localStorage.getItem(`adorn:plan`);
      if (__PLANS.some((t) => t.id === e)) return e;
    } catch {}
    return `plus`;
  }
  function __eur(e) {
    let t = document.documentElement.lang || `en`,
      n = { tr: `de`, ar: `ar-u-nu-latn` }[t] || t,
      r = Number.isInteger(e) ? 0 : 2;
    try {
      return new Intl.NumberFormat(n, {
        style: `currency`,
        currency: `EUR`,
        minimumFractionDigits: r,
        maximumFractionDigits: r,
      }).format(e);
    } catch {
      return `€${e.toFixed(r)}`;
    }
  }
  // Yan yana cam kartlar: ortadaki kart seçilidir, kaydırınca seçim de değişir
  function __Plans({ onPick: t }) {
    let n = (0, y.useRef)(null),
      [r, i] = (0, y.useState)(`plus`),
      a = (e) => {
        let t = e.getBoundingClientRect();
        return t.left + t.width / 2;
      },
      o = (e, t) => {
        let r = n.current,
          o = r?.querySelector(`[data-plan="${e}"]`);
        if (!o) return;
        i(e);
        // Göreli kaydırma (scrollBy) yaslama noktasıyla birlikte bazı telefonlarda bir kart ileri atlayabilir; hedef mutlak verilir
        let s = r.scrollLeft + a(o) - a(r);
        t && !window.matchMedia(`(prefers-reduced-motion: reduce)`).matches
          ? r.scrollTo({ left: s, behavior: `smooth` })
          : (r.scrollLeft = s);
      },
      c = (0, y.useRef)(!0);
    // Sayfa hep Plus ile açılır: kişi dokunana kadar (en çok 1,2 sn) tarayıcı kaydırsa da Plus'a dönülür
    (0, y.useLayoutEffect)(() => {
      let e = n.current,
        t = e.closest(`.credits-sheet`),
        r = () => c.current && Math.abs(a(e.children[1]) - a(e)) > 2 && e.scrollWidth > e.clientWidth + 1 && o(`plus`, !1),
        i = () => {
          c.current = !1;
        },
        s = [`pointerdown`, `touchstart`, `wheel`, `keydown`];
      t.scrollTop = 0;
      e.style.scrollSnapType = `none`;
      r();
      s.forEach((e) => t.addEventListener(e, i, { passive: !0 }));
      let l = [
        window.setTimeout(() => {
          r(), (e.style.scrollSnapType = ``), r();
        }, 60),
        ...[160, 400, 800, 1200].map((e) => window.setTimeout(r, e)),
        window.setTimeout(i, 1250),
      ];
      return () => {
        l.forEach((e) => window.clearTimeout(e)), s.forEach((e) => t.removeEventListener(e, i));
      };
    }, []);
    let s = () => {
      let e = n.current;
      if (!e || e.scrollWidth <= e.clientWidth + 1) return;
      let t = a(e),
        r = [...e.children].sort((e, n) => Math.abs(a(e) - t) - Math.abs(a(n) - t))[0];
      c.current || i(r.dataset.plan);
      // Başlık kaydırmayla birlikte hafifçe kayar, camdaki yansıma canlı görünür
      e.parentElement.style.setProperty(`--kay`, ((a(e.children[1]) - t) / e.clientWidth).toFixed(3));
    };
    return (0, R.jsxs)(R.Fragment, {
      children: [
        (0, R.jsx)(`div`, {
          className: `plans`,
          ref: n,
          onScroll: s,
          children: __PLANS.map((e, n) =>
            (0, R.jsxs)(
              `section`,
              {
                className: `plan ${r === e.id ? `is-on` : ``}`,
                "data-plan": e.id,
                "aria-label": e.name,
                style: { "--sira": n },
                children: [
                  (0, R.jsxs)(`header`, {
                    children: [
                      (0, R.jsxs)(`p`, {
                        className: `plan-name`,
                        children: [
                          (0, R.jsx)(`strong`, { translate: `no`, children: e.name }),
                          e.pick && (0, R.jsx)(`em`, { children: I(`Adorn’s pick`) }),
                        ],
                      }),
                      (0, R.jsxs)(`p`, {
                        className: `plan-price`,
                        children: [
                          (0, R.jsx)(`b`, { children: __eur(e.price) }),
                          (0, R.jsx)(`span`, { children: I(`/ month`) }),
                        ],
                      }),
                    ],
                  }),
                  (0, R.jsx)(`ul`, {
                    children: e.has.map((e) =>
                      (0, R.jsxs)(
                        `li`,
                        {
                          children: [
                            (0, R.jsx)(`svg`, {
                              viewBox: `0 0 24 24`,
                              "aria-hidden": `true`,
                              children: (0, R.jsx)(`path`, { d: `M8 12.4l2.7 2.7L16.2 9.4` }),
                            }),
                            (0, R.jsx)(`span`, { children: I(e) }),
                          ],
                        },
                        e,
                      ),
                    ),
                  }),
                  (0, R.jsx)(`button`, {
                    type: `button`,
                    className: `plan-go`,
                    onClick: () => {
                      (c.current = !1), o(e.id, !0), t();
                    },
                    children: I(`Choose {plan}`, { plan: e.name }),
                  }),
                ],
              },
              e.id,
            ),
          ),
        }),
        (0, R.jsx)(`div`, {
          className: `plan-tabs`,
          role: `group`,
          "aria-label": I(`Choose a plan`),
          children: __PLANS.map((e) =>
            (0, R.jsx)(
              `button`,
              {
                type: `button`,
                translate: `no`,
                "aria-pressed": r === e.id,
                onClick: () => {
                  (c.current = !1), o(e.id, !0);
                },
                children: e.name,
              },
              e.id,
            ),
          ),
        }),
      ],
    });
  }
  function __Credits({ need: e, start: t = `main`, glow: n, onClose: r, onShare: i }) {""")
p("51-baslik-yazi", """                (0, R.jsx)(`span`, { className: `wordmark`, children: `adorn` }),
                (0, R.jsx)(`strong`, { className: `credits-plan-name`, children: `Premium` }),
""", """                (0, R.jsx)(`h2`, { className: `plan-title`, translate: `no`, children: `Premium` }),
                (0, R.jsx)(__Plans, { onPick: () => d(!0) }),
""")
p("51-liste", """                (0, R.jsxs)(`p`, {
                  className: `credits-price`,
                  children: [`€6`, (0, R.jsx)(`small`, { children: I(`/ month`) })],
                }),
                (0, R.jsxs)(`ul`, {
                  children: [
                    (0, R.jsx)(`li`, { children: I(`Unlimited messages`) }),
                    (0, R.jsx)(`li`, { children: I(`Photo and skin scan analysis without credits`) }),
                    (0, R.jsx)(`li`, { children: I(`Gold premium look`) }),
                  ],
                }),
                (0, R.jsx)(q, {
                  className: `credits-subscribe`,
                  onClick: () => d(!0),
                  children: I(`Subscribe for €6 a month`),
                }),
""", "")
p("51-kart", "(0, R.jsx)(`small`, { children: I(`Unlimited messages`) })", "(0, R.jsx)(`small`, { children: I(`From {price} a month`, { price: __eur(6) }) })")
p("51-etiket", "          ? I(`Unlimited messages`)\n", "          ? I(`Premium is on`)\n")
p("51-baslik", "children: p ? I(`Unlimited messages`) : I(`Credits`)", "children: p ? I(`Premium is on`) : I(`Credits`)")
p("51-ayar", "__adornPremium ? I(`Premium is on`) : I(`Unlimited messages`)", "__adornPremium ? I(`Premium is on`) : I(`Choose a plan`)")
p("51-ayar-not", "I(`€6 a month. Messages don’t use credits.`)", "I(`From {price} a month. Messages don’t use credits.`, { price: __eur(6) })")
p("51-metal", "(document.documentElement.dataset.gold = String(i.isPremium)),", """(document.documentElement.dataset.gold = String(i.isPremium)),
          i.isPremium && (document.documentElement.dataset.plan = __planId()),""")
p("51-metal-sil", "delete document.documentElement.dataset.gold;", "delete document.documentElement.dataset.gold, delete document.documentElement.dataset.plan;")
# Üyede cevap sınırsız: üst çubuktaki kredi taşı ve sayısı görünmez
p("51-tas", "                  (0, R.jsx)(__CoinChip, { onOpen: () => __cro({}) }),", "                  !r && (0, R.jsx)(__CoinChip, { onOpen: () => __cro({}) }),")
p("51-tas-tur", """        [`.header-tray-handle`, `More`, `Chat history and adding products are tucked in here.`],
      ],""", """        [`.header-tray-handle`, `More`, `Chat history and adding products are tucked in here.`],
      ].filter(([e]) => e !== `.coin-chip` || !__adornPremium),""")
