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

# Alev: yeni çizim. Eskisinde sol dil iğne gibi sivriydi, aradaki çentik keskin bir köşeydi
# ve ana uç gövdeye göre sağa kaymıştı. Yenisinde iki dil korunur ama uçları yuvarlak, çentik
# yumuşak bir U, ana uç gövdenin ortasında. Sıvı dolumu, dalga, kıpırtı ve kıvılcım animasyonları aynı.
p("r10-flame-path", """  var __FLAME = `M32 58C19.5 58 12 50.5 12 41C12 33.5 15.8 28.2 20.6 24C21.6 27.6 23.6 30.2 26.8 31.2C26.4 24.4 29.6 17.8 36 12.5C37.6 18.8 41.6 23 45.6 27.2C49.6 31.4 52 35.8 52 41C52 50.5 44.5 58 32 58Z`,""",
  """  var __FLAME = `M32 58C20.6 58 13.4 50.8 13.4 41.6C13.4 35.6 15.8 30.8 19.2 26.8C19.8 26.1 20.8 26.3 21 27.2C21.8 29.8 23.2 32 25 32.4C26.4 32.7 27.2 31.6 27.2 30.2C27.2 24 29.2 17.6 32.4 11.8C32.8 11.1 33.8 11.1 34.2 11.8C36.4 17.4 40.8 22 44.8 26.8C48.6 31.4 50.6 36 50.6 41.6C50.6 50.8 43.4 58 32 58Z`,""")
FO, FN = """M32 58C19.5 58 12 50.5 12 41C12 33.5 15.8 28.2 20.6 24C21.6 27.6 23.6 30.2 26.8 31.2C26.4 24.4 29.6 17.8 36 12.5C37.6 18.8 41.6 23 45.6 27.2C49.6 31.4 52 35.8 52 41C52 50.5 44.5 58 32 58Z""", """M32 58C20.6 58 13.4 50.8 13.4 41.6C13.4 35.6 15.8 30.8 19.2 26.8C19.8 26.1 20.8 26.3 21 27.2C21.8 29.8 23.2 32 25 32.4C26.4 32.7 27.2 31.6 27.2 30.2C27.2 24 29.2 17.6 32.4 11.8C32.8 11.1 33.8 11.1 34.2 11.8C36.4 17.4 40.8 22 44.8 26.8C48.6 31.4 50.6 36 50.6 41.6C50.6 50.8 43.4 58 32 58Z"""
CO, CN = """M32 55C25.6 55 21.8 50.8 21.8 45.6C21.8 40.6 25 37.2 28.6 33.8C29.4 37.2 31.6 39.2 34.4 40.2C35.2 38.2 35.8 36.2 36.2 34.2C39.8 37.6 42.2 41.2 42.2 45.6C42.2 50.8 38.4 55 32 55Z""", """M32 55C26.4 55 22.8 51.4 22.8 46.6C22.8 42.6 25 39.8 27.6 37.4C28 37 28.6 37.2 28.7 37.7C29 39.2 29.8 40.2 30.8 40.2C31.6 40.2 31.9 39.4 31.9 38.4C31.9 35.4 32.8 32.6 34 30.4C34.3 29.9 34.9 29.9 35.1 30.4C36.4 33.6 41.2 38.4 41.2 46.6C41.2 51.4 37.6 55 32 55Z"""
# Diğer alevler de (menüdeki küçük alev, paylaşım kartı) aynı çizimi kullansın
p("r10-flame-small-outer", "              d: `" + FO, "              d: `" + FN)
p("r10-flame-core", "                    d: `" + CO, "                    d: `" + CN)
p("r10-flame-small-core", "              d: `" + CO, "              d: `" + CN)
p("r10-flame-card-core", "Path2D(\n      `" + CO, "Path2D(\n      `" + CN)
p("r10-flame-gloss", """                    cx: 21.5,
                    cy: 40,
                    rx: 2.6,
                    ry: 5.2,
                    transform: `rotate(18 21.5 40)`,""", """                    cx: 19.6,
                    cy: 41,
                    rx: 2.2,
                    ry: 5,
                    transform: `rotate(16 19.6 41)`,""")
