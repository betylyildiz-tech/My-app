# On birinci tur: saç rengi seçicisi.
# Eski kaydırıcı siyah → kızıl → kahve → sarı → beyaz → gri sırasıyla tek bir
# geçişe diziliyordu; tonlar paletteki ailelerine göre dağılmıyordu. Yerine önce
# aile sekmesi (siyah, kahve, sarı, kızıl, gri), sonra o ailenin koyudan açığa üç
# tonluk kaydırıcısı geldi. Kaydırıcı ten rengindeki bileşenin (bl) aynısıdır.
# Ten ve göz rengi kaydırıcıları aynı kalır.
# Geri almak için patches.py'deki patches11 exec satırı kaldırılıp yeniden derlenir.
# patches.py içinden exec ile çalışır.

p("r11-hair-swatch-fn", """  var xl = ((e, t) =>""", """  // Saç rengi: önce aile sekmesi, sonra o ailenin koyudan açığa üç tonluk kaydırıcısı.
  var __HAIR_FAM = [
    [`Black`, [`Black`, `Soft black`, `Dark brown`]],
    [`Brunette`, [`Brown`, `Light brown`, `Dark blonde`]],
    [`Blonde`, [`Blonde`, `Light blonde`, `Platinum`]],
    [`Ginger`, [`Auburn`, `Red`, `Copper`]],
    [`Grey`, [`Grey`, `Silver`, `White`]],
  ];
  function __HairSw({ label: e, value: n, onChange: r }) {
    let h = __HAIR_FAM.findIndex((e) => e[1].includes(n)),
      [a, o] = (0, y.useState)(h >= 0 ? h : 1),
      c = h >= 0 ? h : a,
      t = __HAIR_FAM[c][1].map((n) => Ec.find((e) => e.name === n)).filter(Boolean);
    return (0, R.jsxs)(`div`, {
      className: `hair-sw`,
      children: [
        (0, R.jsx)(`div`, {
          className: `hair-fam`,
          role: `tablist`,
          "aria-label": e,
          children: __HAIR_FAM.map((e, i) =>
            (0, R.jsx)(
              `button`,
              {
                type: `button`,
                role: `tab`,
                "aria-selected": i === c,
                className: i === c ? `is-on` : ``,
                onClick: () => {
                  o(i), i !== c && r(e[1][1]);
                },
                children: I(e[0]),
              },
              e[0],
            ),
          ),
        }),
        (0, R.jsx)(bl, { label: e, stops: t, value: n, onChange: r }),
        (0, R.jsxs)(`div`, {
          className: `hair-ends`,
          "aria-hidden": `true`,
          children: [
            (0, R.jsx)(`span`, { children: I(`Darker`) }),
            (0, R.jsx)(`span`, { children: I(`Lighter`) }),
          ],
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

# Kaydırıcının üstündeki ton adı çevrilmeden (İngilizce) görünüyordu.
p("r11-scale-name-i18n", """              children: u ? u.name : I(`Slide to the shade closest to yours`),""", """              children: u ? I(u.name) : I(`Slide to the shade closest to yours`),""")
