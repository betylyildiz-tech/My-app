# Yirmi yedinci tur (b) (CSS: round27b.css): sadeleştirme.
# - "Your beauty bag" / "Your beauty rituals" başlıklarından "beauty" çıkar (13 dil).
# - Boş çanta durumundaki kare simge kaldırılır.
# - Ritüeller listesinde açıklama paragrafı, soldaki simgeler ve alan etiketi
#   ("Skincare, …") kalkar; yalnızca süre kalır.
# - Menüdeki profil düğmesinde "Tell Adorn about you" alt satırı gösterilmez
#   (paylaşılan ayrıntı sayısı varsa o görünür).
# - Menüdeki kategori simgeleri round27b.css ile görünmez dokunma alanına dönüşür.
# Geri almak için patches.py'deki patches27b exec satırı ve build.sh içindeki
# round27b.css çıkarılıp yeniden derlenir.

p("r27b-bag-empty-icon", """              (0, R.jsx)(yc, { name: `bag`, className: `empty-icon` }),
              (0, R.jsx)(`p`, {
                children: I(`A little space for your favorites.`),""", """              (0, R.jsx)(`p`, {
                children: I(`A little space for your favorites.`),""")

p("r27b-routines-title", """        routines: I(`Your beauty rituals`),""", """        routines: I(`Your rituals`),""")

p("r27b-routines-desc", """                              (0, R.jsx)(`p`, {
                                className: `dialog-description`,
                                children: I(
                                  `From your first cleanse to the final touch. Find a ritual for your moment, or write your own.`,
                                ),
                              }),
                              Xt.map""", """                              Xt.map""")

p("r27b-routines-icon", """                                    children: [
                                      (0, R.jsx)(yc, {
                                        name: Xc[e.area] ?? `skin`,
                                        className: `routine-icon`,
                                      }),
                                      (0, R.jsxs)(`span`, {
                                        children: [
                                          I(e.title),
                                          (0, R.jsxs)(`small`, {
                                            children: [
                                              I(e.area),
                                              `, `,
                                              I(e.time),""", """                                    children: [
                                      (0, R.jsxs)(`span`, {
                                        children: [
                                          I(e.title),
                                          (0, R.jsxs)(`small`, {
                                            children: [
                                              I(e.time),""")

p("r27b-profile-empty", """                              : m(`esc.profileEmpty`),""", """                              : null,""")

for old, new in [
    ('      "bag.title": `Your beauty bag`,', '      "bag.title": `Your bag`,'),
    ('"bag.title": `Güzellik çantan`', '"bag.title": `Çantan`'),
    ('"bag.title": `Deine Beauty-Tasche`', '"bag.title": `Deine Tasche`'),
    ('"bag.title": `La tua beauty bag`', '"bag.title": `La tua borsa`'),
    ('"bag.title": `حقيبة جمالك`', '"bag.title": `حقيبتك`'),
    ('"bag.title": `ビューティーバッグ`', '"bag.title": `あなたのバッグ`'),
    ('"bag.title": `뷰티 백`', '"bag.title": `내 가방`'),
    ('"bag.title": `Kauneuslaukkusi`', '"bag.title": `Laukkusi`'),
    ('"bag.title": `Din skönhetsväska`', '"bag.title": `Din väska`'),
]:
    p("r27b-bag-title " + new[14:30], old, new)

# Boş çanta: "A little space for your favorites." kalkar, yalnız düğme kalır
p("r27b-bag-empty-text", """            className: `empty-state`,
            children: [
              (0, R.jsx)(`p`, {
                children: I(`A little space for your favorites.`),
              }),
""", """            className: `empty-state`,
            children: [
""")

# Ritüel listesi: dakika satırına sınıf (daha belirgin yazılır)
p("r27b-routine-time", """                                          (0, R.jsxs)(`small`, {
                                            children: [
                                              I(e.time),""", """                                          (0, R.jsxs)(`small`, {
                                            className: `routine-time`,
                                            children: [
                                              I(e.time),""")
