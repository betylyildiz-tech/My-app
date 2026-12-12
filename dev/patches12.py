# On ikinci tur: göz rengi seçicisi, "Bilmiyorum" testlerinin yeri ve seri rozeti yıldızı.
# - Göz rengi: saç rengindeki "önce aile, sonra ton" seçicisi göze de uygulandı
#   (kahve, ela, yeşil, gri, mavi). __HairSw bileşeni aileyi ve renk listesini
#   parametre olarak alacak şekilde genelleştirildi.
# - "Bilmiyorum" testleri sorduğu sorunun hemen altına taşındı: saç kartındaki test
#   ikiye bölündü (yapı / tel kalınlığı), saç derisi testi ikiye bölündü
#   (saç derisi / işlemler), makyaj bitiş testi "Bitiş" seçiminin altına alındı.
# - Seri rozetindeki ✦ yazı karakteri yerine ortalanmış, uçları yuvarlak bir SVG yıldız.
# Geri almak için patches.py'deki patches12 exec satırı ve build.sh'teki round12.css
# kaldırılıp yeniden derlenir.
# patches.py içinden exec ile çalışır.

# ---------------------------------------------------------------- Aile + ton seçicisini genelleştir
p("r12-famsw-sig", """  function __HairSw({ label: e, value: n, onChange: r }) {
    let h = __HAIR_FAM.findIndex((e) => e[1].includes(n)),
      [a, o] = (0, y.useState)(h >= 0 ? h : 1),
      c = h >= 0 ? h : a,
      t = __HAIR_FAM[c][1].map((n) => Ec.find((e) => e.name === n)).filter(Boolean);""",
"""  // Göz rengi aileleri: [çeviri anahtarı, koyudan açığa tonlar, İngilizce sekme adı]
  var __EYE_FAM = [
    [`eyefam.brown`, [`Black brown`, `Dark brown`, `Chestnut`, `Brown`, `Light brown`], `Brown`],
    [`Hazel`, [`Green hazel`, `Hazel`, `Amber`, `Honey`]],
    [`Green`, [`Olive green`, `Green`, `Light green`]],
    [`Grey`, [`Grey green`, `Blue grey`, `Grey`]],
    [`Blue`, [`Steel blue`, `Blue`, `Light blue`]],
  ];
  function __HairSw({ label: e, value: n, onChange: r, fams: F = __HAIR_FAM, src: S = Ec, def: D = 1 }) {
    let h = F.findIndex((e) => e[1].includes(n)),
      [a, o] = (0, y.useState)(h >= 0 ? h : D),
      c = h >= 0 ? h : a,
      t = F[c][1].map((n) => S.find((e) => e.name === n)).filter(Boolean);""")

p("r12-famsw-tabs", """          children: __HAIR_FAM.map((e, i) =>""", """          children: F.map((e, i) =>""")
p("r12-famsw-label", """                onClick: () => {
                  o(i), i !== c && r(e[1][1]);
                },
                children: I(e[0]),""", """                onClick: () => {
                  o(i), i !== c && r(e[1][Math.floor((e[1].length - 1) / 2)]);
                },
                children: e[2] && I(e[0]) === e[0] ? e[2] : I(e[0]),""")

p("r12-eye-use", """          children: (0, R.jsx)(bl, {
            label: I(`Eye colour`),
            stops: Sl,
            value: e[`Eye color`] ?? ``,
            onChange: s(`Eye color`),
          }),""", """          children: (0, R.jsx)(__HairSw, {
            label: I(`Eye colour`),
            fams: __EYE_FAM,
            src: Dc,
            def: 0,
            value: e[`Eye color`] ?? ``,
            onChange: s(`Eye color`),
          }),""")

# ---------------------------------------------------------------- Testleri sorunun altına taşı
# Çok soruluk testleri tek soruluk parçalara ayır.
p("r12-qz-split", """  function __qzResult(e, t) {""", """  __QZ.hairtype = { q: [__QZ.hair.q[1]] };
  __QZ.thick = { q: [__QZ.hair.q[0]] };
  __QZ.scalponly = { q: [__QZ.scalp.q[0]] };
  __QZ.treat = { m: __QZ.scalp.m, q: __QZ.scalp.q.slice(1) };
  function __qzResult(e, t) {""")

p("r12-qz-count", """                        children: I(`{n} quick questions. Your answers fill this in for you.`, {
                          n: n.q.length,
                        }),""", """                        children:
                          n.q.length === 1
                            ? I(`One quick question. Your answer fills this in for you.`)
                            : I(`{n} quick questions. Your answers fill this in for you.`, {
                                n: n.q.length,
                              }),""")

p("r12-hair-unsure", """              onPick: s(`Hair type`),
            }),
            (0, R.jsx)(__Sub, { children: I(`Strand thickness`) }),
            (0, R.jsx)(Cl, {
              label: I(`Strand thickness`),
              options: __optThick,
              value: e[`Hair thickness`] ?? ``,
              onPick: s(`Hair thickness`),
            }),
            (0, R.jsx)(__Sub, { children: I(`Hair colour`) }),
            (0, R.jsx)(__HairSw, {
              label: I(`Hair colour`),
              value: e[`Hair color`] ?? ``,
              onChange: s(`Hair color`),
            }),
            (0, R.jsx)(__Unsure, { quiz: `hair`, onApply: (n) => t({ ...e, ...n }) }),""",
"""              onPick: s(`Hair type`),
            }),
            (0, R.jsx)(__Unsure, { quiz: `hairtype`, onApply: (n) => t({ ...e, ...n }) }),
            (0, R.jsx)(__Sub, { children: I(`Strand thickness`) }),
            (0, R.jsx)(Cl, {
              label: I(`Strand thickness`),
              options: __optThick,
              value: e[`Hair thickness`] ?? ``,
              onPick: s(`Hair thickness`),
            }),
            (0, R.jsx)(__Unsure, { quiz: `thick`, onApply: (n) => t({ ...e, ...n }) }),
            (0, R.jsx)(__Sub, { children: I(`Hair colour`) }),
            (0, R.jsx)(__HairSw, {
              label: I(`Hair colour`),
              value: e[`Hair color`] ?? ``,
              onChange: s(`Hair color`),
            }),""")

p("r12-scalp-unsure", """              onPick: s(`Scalp`),
            }),
            (0, R.jsx)(__Sub, { children: I(`Treatments`) }),
            (0, R.jsx)(__Multi, {
              label: I(`Treatments`),
              options: __optTreat,
              none: `Natural`,
              value: e[`Hair treatment`],
              onChange: s(`Hair treatment`),
            }),
            (0, R.jsx)(__Unsure, { quiz: `scalp`, onApply: (n) => t({ ...e, ...n }) }),""",
"""              onPick: s(`Scalp`),
            }),
            (0, R.jsx)(__Unsure, { quiz: `scalponly`, onApply: (n) => t({ ...e, ...n }) }),
            (0, R.jsx)(__Sub, { children: I(`Treatments`) }),
            (0, R.jsx)(__Multi, {
              label: I(`Treatments`),
              options: __optTreat,
              none: `Natural`,
              value: e[`Hair treatment`],
              onChange: s(`Hair treatment`),
            }),
            (0, R.jsx)(__Unsure, { quiz: `treat`, onApply: (n) => t({ ...e, ...n }) }),""")

p("r12-finish-unsure", """              onPick: s(`Preferred finish`),
            }),
            (0, R.jsx)(Cl, {
              label: I(`Makeup experience`),
              options: Nc,
              value: e[`Makeup experience`] ?? ``,
              onPick: s(`Makeup experience`),
            }),
            (0, R.jsx)(__Unsure, { quiz: `finish`, onApply: (n) => t({ ...e, ...n }) }),""",
"""              onPick: s(`Preferred finish`),
            }),
            (0, R.jsx)(__Unsure, { quiz: `finish`, onApply: (n) => t({ ...e, ...n }) }),
            (0, R.jsx)(Cl, {
              label: I(`Makeup experience`),
              options: Nc,
              value: e[`Makeup experience`] ?? ``,
              onPick: s(`Makeup experience`),
            }),""")

# ---------------------------------------------------------------- Seri rozeti: yumuşak, ortalı yıldız
p("r12-badge-star", """                        className: `glow-badge-icon`,
                        "aria-hidden": `true`,
                        children: `✦`,""", """                        className: `glow-badge-icon`,
                        "aria-hidden": `true`,
                        children: (0, R.jsx)(`svg`, {
                          viewBox: `0 0 24 24`,
                          width: 20,
                          height: 20,
                          children: (0, R.jsx)(`path`, {
                            d: `M12 4.5C12.9 8.6 15.4 11.1 19.5 12C15.4 12.9 12.9 15.4 12 19.5C11.1 15.4 8.6 12.9 4.5 12C8.6 11.1 11.1 8.6 12 4.5Z`,
                            fill: `currentColor`,
                            stroke: `currentColor`,
                            strokeWidth: 2.4,
                            strokeLinejoin: `round`,
                          }),
                        }),""")

# Makyaj kartı: saç kartındaki gibi her seçimin üstünde alt başlık; böylece
# "Bilmiyorum" hangi soruya ait olduğu belli olacak şekilde arada durur.
for _k in ("Makeup style", "Preferred finish", "Makeup experience"):
    p("r12-mk-sub-" + _k, "            (0, R.jsx)(Cl, {\n              label: I(`" + _k + "`),",
      "            (0, R.jsx)(__Sub, { children: I(`" + _k + "`) }),\n            (0, R.jsx)(Cl, {\n              label: I(`" + _k + "`),")
