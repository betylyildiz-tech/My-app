# On birinci tur: saç rengi seçicisi.
# Eski kaydırıcı siyah → kızıl → kahve → sarı → beyaz → gri sırasıyla tek bir
# geçişe diziliyordu; tonlar paletteki ailelerine göre dağılmıyordu. Yerine 5 aile
# (siyah, kahve, sarı, kızıl, gri) × 3 açıklık kademesinden oluşan eşit aralıklı
# bir renk ızgarası geldi: sütunlar aile, satırlar koyudan açığa.
# Ten ve göz rengi kaydırıcıları aynı kalır.
# Geri almak için patches.py'deki patches11 exec satırı kaldırılıp yeniden derlenir.
# patches.py içinden exec ile çalışır.

p("r11-hair-swatch-fn", """  var xl = ((e, t) =>""", """  // Saç rengi ızgarası: satır satır yazılır, sütunlar aileyi verir.
  var __HAIR_GRID = [
    `Black`, `Brown`, `Blonde`, `Auburn`, `Grey`,
    `Soft black`, `Light brown`, `Light blonde`, `Red`, `Silver`,
    `Dark brown`, `Dark blonde`, `Platinum`, `Copper`, `White`,
  ];
  function __HairSw({ label: e, value: n, onChange: r }) {
    let t = __HAIR_GRID.map((n) => Ec.find((e) => e.name === n)).filter(Boolean),
      u = t.find((e) => e.name === n);
    return (0, R.jsxs)(`div`, {
      className: `color-scale hair-sw`,
      children: [
        (0, R.jsxs)(`div`, {
          className: `color-scale-top`,
          children: [
            (0, R.jsx)(`span`, {
              className: `color-scale-name`,
              "aria-hidden": `true`,
              children: u ? I(u.name) : I(`Tap the shade closest to yours`),
            }),
            n &&
              (0, R.jsx)(`button`, {
                type: `button`,
                className: `color-scale-clear`,
                onClick: () => r(``),
                children: I(`Clear`),
              }),
          ],
        }),
        (0, R.jsx)(`div`, {
          className: `hair-sw-grid`,
          role: `radiogroup`,
          "aria-label": e,
          children: t.map((e) =>
            (0, R.jsx)(
              `button`,
              {
                type: `button`,
                role: `radio`,
                "aria-checked": e.name === n,
                "aria-label": I(e.name),
                className: `hair-sw-dot ${e.name === n ? `is-picked` : ``}`,
                style: { "--sw": e.hex },
                onClick: () => r(e.name === n ? `` : e.name),
              },
              e.name,
            ),
          ),
        }),
      ],
    });
  }
  var xl = ((e, t) =>""")

p("r11-hair-swatch-use", """            (0, R.jsx)(__Sub, { children: I(`Hair colour`) }),
            (0, R.jsx)(bl, {
              label: I(`Hair colour`),
              stops: xl,
              value: e[`Hair color`] ?? ``,
              onChange: s(`Hair color`),
            }),""", """            (0, R.jsx)(__Sub, { children: I(`Hair colour`) }),
            (0, R.jsx)(__HairSw, {
              label: I(`Hair colour`),
              value: e[`Hair color`] ?? ``,
              onChange: s(`Hair color`),
            }),""")
