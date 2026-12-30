# 51. tur: Premium üç paket (Basic, Plus, Pro). Fiyat ve haklar: Basic 6 €, Plus 12,99 €, Pro 29,99 €.
# "Sınırsız mesaj" kalktı; her paketin aylık cevap hakkı yazar. Ödeme hâlâ bağlı değil.
p("51-paketler", "  function __Credits({ need: e, start: t = `main`, glow: n, onClose: r, onShare: i }) {", """  var __PLANS = [
    { id: `basic`, name: `Basic`, price: 6, all: 475, deep: 75, note: `For everyday questions` },
    { id: `plus`, name: `Plus`, price: 12.99, all: 800, deep: 200, note: `For regular use`, pick: !0 },
    { id: `pro`, name: `Pro`, price: 29.99, all: 950, deep: 350, note: `The most detailed answers` },
  ];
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
  function __Plans({ value: e, onChange: t }) {
    return (0, R.jsx)(`div`, {
      className: `plans`,
      role: `radiogroup`,
      "aria-label": I(`Choose a plan`),
      children: __PLANS.map((n) =>
        (0, R.jsxs)(
          `label`,
          {
            className: `plan ${e === n.id ? `is-on` : ``}`,
            children: [
              (0, R.jsx)(`input`, {
                type: `radio`,
                name: `adorn-plan`,
                value: n.id,
                checked: e === n.id,
                onChange: () => t(n.id),
              }),
              (0, R.jsx)(`span`, { className: `plan-dot`, "aria-hidden": `true` }),
              (0, R.jsxs)(`span`, {
                className: `plan-text`,
                children: [
                  (0, R.jsxs)(`span`, {
                    className: `plan-name`,
                    children: [
                      (0, R.jsx)(`strong`, { translate: `no`, children: n.name }),
                      n.pick && (0, R.jsx)(`em`, { children: I(`Adorn’s pick`) }),
                    ],
                  }),
                  (0, R.jsx)(`small`, { children: I(n.note) }),
                  (0, R.jsx)(`small`, {
                    className: `plan-quota`,
                    children: [
                      I(`{n} answers a month`, { n: n.all }),
                      I(`{n} of them in-depth`, { n: n.deep }),
                    ].join(` · `),
                  }),
                ],
              }),
              (0, R.jsxs)(`span`, {
                className: `plan-price`,
                children: [
                  (0, R.jsx)(`b`, { children: __eur(n.price) }),
                  (0, R.jsx)(`small`, { children: I(`/ month`) }),
                ],
              }),
            ],
          },
          n.id,
        ),
      ),
    });
  }
  function __Credits({ need: e, start: t = `main`, glow: n, onClose: r, onShare: i }) {""")
p("51-secim", "      [u, d] = (0, y.useState)(!1),\n      [__invNote,", "      [u, d] = (0, y.useState)(!1),\n      [__plan, __setPlan] = (0, y.useState)(`plus`),\n      [__invNote,")
p("51-liste", """                (0, R.jsxs)(`p`, {
                  className: `credits-price`,
                  children: [`€6`, (0, R.jsx)(`small`, { children: I(`/ month`) })],
                }),
                (0, R.jsxs)(`ul`, {
                  children: [
                    (0, R.jsx)(`li`, { children: I(`Unlimited messages`) }),
""", """                (0, R.jsx)(__Plans, { value: __plan, onChange: __setPlan }),
                (0, R.jsxs)(`ul`, {
                  children: [
""")
p("51-dugme", "children: I(`Subscribe for €6 a month`)", "children: I(`Subscribe for {price} a month`, { price: __eur(__PLANS.find((e) => e.id === __plan).price) })")
p("51-kart", "(0, R.jsx)(`small`, { children: I(`Unlimited messages`) })", "(0, R.jsx)(`small`, { children: I(`From {price} a month`, { price: __eur(6) }) })")
p("51-etiket", "          ? I(`Unlimited messages`)\n", "          ? I(`Premium is on`)\n")
p("51-baslik", "children: p ? I(`Unlimited messages`) : I(`Credits`)", "children: p ? I(`Premium is on`) : I(`Credits`)")
p("51-ayar", "__adornPremium ? I(`Premium is on`) : I(`Unlimited messages`)", "__adornPremium ? I(`Premium is on`) : I(`Choose a plan`)")
p("51-ayar-not", "I(`€6 a month. Messages don’t use credits.`)", "I(`From {price} a month. Messages don’t use credits.`, { price: __eur(6) })")
