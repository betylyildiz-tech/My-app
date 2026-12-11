# Onuncu tur: seri ekranı ve kredi paneli görsel yenileme (onaylı öneriler).
# Tek turluk dosya: geri almak için patches.py'deki exec satırı, build.sh'teki round10.css
# ve bu dosya kaldırılır. Renk paleti aynı (kahve, bej, şampanya).
# - Seri hero: kalın, kahveden altına geçen halka; ışıldayan alev; büyük rakam (CSS).
# - "Sonraki: …" yazısı ilerleme çubuklu cam bir rozet hapına dönüştü.
# - Kesik çizgili zincir halkası yerine 30 günlük kapsül takvim; zincir yalnızca
#   tamamlanmış halka varsa görünür.
# - Görev kartları: yuvarlatılmış kare ikon, "Sor" kapsülü (CSS).
# - Kredi paneli: ince kapsül düğmeler, alınan ödülde soluk ✓.
# patches.py içinden exec ile çalışır.

p("r10-next-pill", """                ee &&
                  (0, R.jsx)(`small`, {
                    className: `glow-next`,
                    children: he(
                      ee.min - C,
                      `Next: {title} in {n} day`,
                      `Next: {title} in {n} days`,
                      { title: I(ee.name) },
                    ),
                  }),""", """                ee &&
                  (0, R.jsxs)(`div`, {
                    className: `glow-badge`,
                    children: [
                      (0, R.jsx)(`span`, {
                        className: `glow-badge-icon`,
                        "aria-hidden": `true`,
                        children: `✦`,
                      }),
                      (0, R.jsxs)(`span`, {
                        className: `glow-badge-text`,
                        children: [
                          (0, R.jsx)(`small`, { children: I(`Next badge`) }),
                          (0, R.jsx)(`strong`, {
                            children: he(
                              ee.min - C,
                              `Next: {title} in {n} day`,
                              `Next: {title} in {n} days`,
                              { title: I(ee.name) },
                            ),
                          }),
                        ],
                      }),
                      (0, R.jsx)(`span`, {
                        className: `glow-badge-bar`,
                        "aria-hidden": `true`,
                        children: (0, R.jsx)(`i`, {
                          style: {
                            width: `${Math.round(
                              Math.max(0.06, Math.min(1, (C - E.min) / Math.max(1, ee.min - E.min))) * 100,
                            )}%`,
                          },
                        }),
                      }),
                    ],
                  }),""")

p("r10-days30", """        (0, R.jsx)(xu, { links: e.chain ?? [], progress: w }),
        (0, R.jsx)(`button`, {
          type: `button`,
          className: `glow-change`,""", """        (0, R.jsx)(__Days30, { glow: e }),
        (e.chain ?? []).length > 0 &&
          (0, R.jsx)(xu, { links: e.chain ?? [], progress: w }),
        (0, R.jsx)(`button`, {
          type: `button`,
          className: `glow-change`,""")

p("r10-days30-comp", """  function __FlameRing({ progress: e, today: t, streak: n }) {""", """  function __Days30({ glow: e }) {
    let t = e.cycleStart ?? e.start,
      n = new Set(su(e)),
      r = ru(),
      i = Array.from({ length: 30 }, (e, n) => iu(t, n)),
      a = i.filter((e) => n.has(e)).length;
    return (0, R.jsxs)(`div`, {
      className: `glow-days`,
      children: [
        (0, R.jsxs)(`div`, {
          className: `glow-days-head`,
          children: [
            (0, R.jsx)(`strong`, { children: I(`Your 30 days`) }),
            (0, R.jsx)(`span`, { children: `${a}/30` }),
          ],
        }),
        (0, R.jsx)(`div`, {
          className: `glow-days-grid`,
          role: `img`,
          "aria-label": I(`{0} of {1} days complete`, { 0: a, 1: 30 }),
          children: i.map((e) =>
            (0, R.jsx)(
              `i`,
              {
                className: n.has(e)
                  ? `is-done`
                  : e === r
                    ? `is-today`
                    : e < r
                      ? `is-missed`
                      : ``,
              },
              e,
            ),
          ),
        }),
      ],
    });
  }
  function __FlameRing({ progress: e, today: t, streak: n }) {""")

# Kredi paneli: alınan ödülde "Bitti" yerine soluk ✓
p("r10-credits-done", """                                  disabled: t || !e.ok,
                                  onClick: e.act,
                                  children: t ? I(`Done`) : e.btn,""", """                                  disabled: t || !e.ok,
                                  onClick: e.act,
                                  className: t ? `is-claimed` : ``,
                                  "aria-label": t ? I(`Done`) : void 0,
                                  children: t ? `✓` : e.btn,""")
