# Kırk dokuzuncu tur (CSS: round49.css): menüde Kurslar kartı ve sade profil düğmesi.
# - Makyaj kursları alt satırdaki küçük simgeden çıktı; seri kartının altında, kepli kendi kartı var
#   (yalnızca makyaj açıkken).
# - Profil düğmesindeki "{n} details shared" satırı kalktı; yalnızca "Profile" yazar.
# Metinlerin hepsi zaten çevrili ("Courses", "esc.profile"); yeni l10n yok.
# Geri almak için patches.py'deki patches49 exec satırı ve build.sh içindeki round49.css
# çıkarılıp yeniden derlenir.

p("r49-courses-card", """  function __StreakCard({ onOpen: __o }) {""", """  // 49: menüde seri kartının altındaki Kurslar kartı
  function __CoursesCard({ onOpen: e }) {
    return (0, R.jsxs)(`button`, {
      type: `button`,
      className: `crs-card`,
      onClick: e,
      children: [
        (0, R.jsx)(`span`, {
          className: `crs-tile`,
          // Kep alevden ayrılsın diye mavi değil: kartın yazı renginde, düz ve net; yalnız püskül mavi
          children: (0, R.jsxs)(`svg`, {
            viewBox: `0 0 24 24`,
            className: `crs-cap`,
            "aria-hidden": `true`,
            children: [
              (0, R.jsx)(`path`, { className: `crs-cap-base`, d: `M6.25 13.9V16.4c0 1.5 2.6 2.7 5.75 2.7s5.75-1.2 5.75-2.7v-2.5l-4.5 2.05a3 3 0 0 1-2.5 0z` }),
              (0, R.jsx)(`path`, {
                className: `crs-cap-top`,
                d: `M21.42 10.922a1 1 0 0 0-.019-1.838L12.83 5.18a2 2 0 0 0-1.66 0L2.6 9.08a1 1 0 0 0 0 1.832l8.57 3.908a2 2 0 0 0 1.66 0z`,
              }),
              (0, R.jsx)(`path`, { className: `crs-cap-tassel`, d: `M21.2 12.2V16.6` }),
            ],
          }),
        }),
        (0, R.jsx)(`strong`, { children: I(`Courses`) }),
        (0, R.jsx)(mo, {}),
      ],
    });
  }
  function __StreakCard({ onOpen: __o }) {""")

p("r49-courses-slot", """              (0, R.jsx)(`div`, {
                className: `escalator-glow`,
                children: (0, R.jsx)(__StreakCard, { onOpen: __og }),
              }),""", """              (0, R.jsxs)(`div`, {
                className: `escalator-glow`,
                children: [
                  (0, R.jsx)(__StreakCard, { onOpen: __og }),
                  c && __adornMk && (0, R.jsx)(__CoursesCard, { onOpen: c }),
                ],
              }),""")

p("r49-courses-tool", """                      c &&
                        __adornMk &&
                        (0, R.jsx)(q, {
                          variant: `ghost`,
                          size: `icon`,
                          "aria-label": m(`esc.courses`),
                          title: m(`esc.courses`),
                          onClick: c,
                          children: (0, R.jsx)(go, {}),
                        }),
""", "")

p("r49-profile-count", """                      (0, R.jsxs)(`span`, {
                        children: [
                          m(`esc.profile`),
                          (0, R.jsx)(`small`, {
                            children: v
                              ? v === 1
                                ? m(`esc.sharedOne`)
                                : m(`esc.shared`, { n: v })
                              : null,
                          }),
                        ],
                      }),""", """                      (0, R.jsx)(`span`, { children: m(`esc.profile`) }),""")
p("r49-profile-count-var", """      [g, _] = (0, y.useState)(Math.max(0, h.indexOf(e))),
      v = zc(n),
""", """      [g, _] = (0, y.useState)(Math.max(0, h.indexOf(e))),
""")

# Baş harf kendi kutusunda: round49.css onu büyük harf yüksekliğine göre tam ortalar
p("r49-initial", """          style: { width: t, height: t, fontSize: Math.round(t * 0.42) },
          children: i,""", """          style: { width: t, height: t, fontSize: Math.round(t * 0.42) },
          children: i && (0, R.jsx)(`b`, { children: i }),""")
