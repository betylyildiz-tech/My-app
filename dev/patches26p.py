# 26. tur (p) — sohbetteki ürün çizelgesi: profil yokken her satırda tekrar eden "Profil yok" yazısının
# yerine o ürünün resmi ambalaj fotoğrafı gelir (25. turdaki __ProductPhoto: Open Beauty Facts, yalnız
# beyaz zeminli resmi çekim; bulunamazsa baş harf rozeti). Hiçbir üründe puan yoksa "Sana uygunluk"
# başlığı gösterilmez. patches.py içinden exec ile çalışır.
p("26p-tablo-sinif", """  function __PickTable({ picks: e, owned: t, onAdd: n }) {
    return (0, R.jsxs)(`div`, {
      className: `pick-table`,""",
"""  function __PickTable({ picks: e, owned: t, onAdd: n }) {
    // 26p: hiçbir üründe uyum yoksa uygunluk başlığı gizlenir.
    let __noFit = e.every((e) => __pickMatch(e) === void 0);
    return (0, R.jsxs)(`div`, {
      className: `pick-table ${__noFit ? `no-fit` : ``}`,""")
p("26p-baslik", """            (0, R.jsx)(`span`, {
              role: `columnheader`,
              children: I(`Fit for you`),
            }),""",
"""            !__noFit &&
              (0, R.jsx)(`span`, {
                role: `columnheader`,
                children: I(`Fit for you`),
              }),""")
p("26p-hucre", """                      ? // 20l: "–" artı düğmesiyle birlikte −/+ ayarlayıcısı gibi okunuyordu.
                        (0, R.jsx)(`span`, { className: `pick-fit-none`, children: I(`No profile yet`) })""",
"""                      ? // 26p: "Profil yok" yazısı yerine ürünün resmi ambalaj fotoğrafı.
                        (0, R.jsx)(__ProductPhoto, { product: e })""")
