# Yirmi yedinci tur (CSS: round27.css):
# - Sohbette yazma çubuğunun ("Ask Adorn") sağ üstünde siyah yuvarlak bir tarama düğmesi; içinde uygulamanın imza kamera simgesi (yc, camera) durur.
#   "Scan" yazısı yalnızca ekran okuyucuya söylenir. Yazma çubuğundaki kamera düğmesi kalkar.
#   Dokununca menüdeki "kamera" kısayoluyla aynı yol çalışır (Ae: arka kamera, capture
#   environment); çekilen fotoğraf Ürün ekle paneline gider ve ürün okunup çantaya eklenir.
# Geri almak için patches.py'deki patches27 exec satırı ve build.sh içindeki round27.css
# çıkarılıp yeniden derlenir.
# patches.py içinden exec ile çalışır.

p("r27-scan-pill", """                    (0, R.jsxs)(`div`, {
                      className: `composer-wrap`,
                      children: [
""", """                    (0, R.jsxs)(`div`, {
                      className: `composer-wrap`,
                      children: [
                        (0, R.jsxs)(`button`, {
                          type: `button`,
                          className: `scan-pill`,
                          "aria-label": I(`Scan a product`),
                          title: I(`Scan a product`),
                          onClick: () => {
                            N(!1), Ae.current?.click();
                          },
                          children: [
                            (0, R.jsx)(`span`, {
                              className: `scan-pill-icon`,
                              children: (0, R.jsx)(yc, { name: `camera` }),
                            }),
                            (0, R.jsx)(`span`, {
                              className: `scan-pill-text`,
                              children: I(`Scan`),
                            }),
                          ],
                        }),
""")

# Yazma çubuğundaki kamera düğmesi kaldırılır; tarama artık yalnızca kenardaki düğmeden yapılır.
# (Gizli dosya girişi `ie` yerinde kalır; başka yerler kullanmaya devam edebilir.)
p("r27-composer-camera-off", """                            (0, R.jsx)(q, {
                              type: `button`,
                              variant: `ghost`,
                              size: `icon`,
                              "aria-label": I(`Send a photo`),
                              title: I(`Send a photo`),
                              onClick: () => {
                                ln && x && rt
                                  ? ie.current?.click()
                                  : rn(`camera`);
                              },
                              children: (0, R.jsx)(yc, { name: `camera` }),
                            }),
""", "")

# Ana sohbet açılışındaki "Share only what you're comfortable with…" dipnotu kaldırılır.
p("r27-home-foot-off", """        (0, R.jsx)(`p`, { className: `home-foot`, children: a }),
""", "")

# Genel sohbet açılışında "Quick start" başlığı ve hazır sorular gösterilmez; yalnızca bir
# kategori (ör. Haircare) seçilince o kategorinin hazır soruları çıkar (r = seçili konu).
p("r27-quick-label-topic", """        (0, R.jsx)(`h2`, {
          className: `home-label`,""", """        r &&
        (0, R.jsx)(`h2`, {
          className: `home-label`,""")
p("r27-quick-rows-topic", """        (0, R.jsx)(`ul`, {
          className: `home-rows`,""", """        r &&
        (0, R.jsx)(`ul`, {
          className: `home-rows`,""")

# Selamlamada ad varsa alt satıra geçer ("Good morning," / "Aselya"). Çeviri şablonu adı
# sonda bitirmiyorsa (ör. başka dil sırası) metin olduğu gibi kalır.
p("r27-greet-br-fn", """  function Ef({
    title: e,""", """  function __greetBr(s, n) {
    s = String(s ?? ``);
    let i = n ? s.lastIndexOf(n) : -1;
    if (i <= 0 || i + n.length !== s.length) return s;
    return (0, R.jsxs)(R.Fragment, {
      children: [s.slice(0, i).trimEnd(), (0, R.jsx)(`br`, {}), n],
    });
  }
  function Ef({
    title: e,""")
p("r27-greet-br-use", """I(`{greeting}, {name}`, { greeting: L(Ve), name: wt })""",
  """__greetBr(I(`{greeting}, {name}`, { greeting: L(Ve), name: wt }), wt)""")

# Apple/Google ile girişte ad gelmezse e-posta adresinden bulunur (aselya.yildiz@… → Aselya).
# Ad alanı boşsa doldurulur; kullanıcı profilde istediği gibi değiştirebilir.
p("r27-ac-name-fn", """  function __AccountCard({ draft: e, onChange: t }) {""", """  function __acName(r) {
    let n = String(r?.name ?? ``).trim().split(/\\s+/)[0];
    if (n) return n;
    let m = String(r?.email ?? ``).split(`@`)[0].split(/[._\\-+0-9]+/).find(Boolean) ?? ``;
    if (!/^\\p{L}{2,}$/u.test(m)) return ``;
    m = m.toLocaleLowerCase();
    return m.charAt(0).toLocaleUpperCase() + m.slice(1);
  }
  function __AccountCard({ draft: e, onChange: t }) {""")
p("r27-ac-name-use", """            r.name && !l && t({ ...e, Name: r.name.split(` `)[0] }),""",
  """            !l && __acName(r) && t({ ...e, Name: __acName(r) }),""")

# Kişiselleştirmede Adorn birinci ağızdan sorar: "Sana nasıl hitap edeyim?"
for old, new in [
    ('      "profile.name": `What should Adorn call you?`,', '      "profile.name": `What should I call you?`,'),
    ('      "onb.name": `What should Adorn call you?`,', '      "onb.name": `What should I call you?`,'),
    ('        "profile.name": `Adorn sana nasıl hitap etsin?`,', '        "profile.name": `Sana nasıl hitap edeyim?`,'),
    ('        "onb.name": `Adorn sana nasıl hitap etsin?`,', '        "onb.name": `Sana nasıl hitap edeyim?`,'),
    ('"profile.name": `¿Cómo quieres que te llame Adorn?`', '"profile.name": `¿Cómo quieres que te llame?`'),
    ('"profile.name": `Comment Adorn doit-il t’appeler ?`', '"profile.name": `Comment veux-tu que je t’appelle ?`'),
    ('"profile.name": `Wie soll Adorn dich nennen?`', '"profile.name": `Wie soll ich dich nennen?`'),
    ('"profile.name": `Come vuoi che ti chiami Adorn?`', '"profile.name": `Come vuoi che ti chiami?`'),
    ('"profile.name": `Como você quer que a Adorn te chame?`', '"profile.name": `Como você quer que eu te chame?`'),
    ('"profile.name": `Как Adorn к тебе обращаться?`', '"profile.name": `Как мне к тебе обращаться?`'),
    ('"profile.name": `بماذا يناديك Adorn؟`', '"profile.name": `بماذا أناديك؟`'),
    ('"profile.name": `希望 Adorn 怎么称呼你？`', '"profile.name": `我该怎么称呼你？`'),
    ('"profile.name": `Adorn にどう呼ばれたいですか？`', '"profile.name": `どうお呼びすればいいですか？`'),
    ('"profile.name": `Adorn이 어떻게 불러드릴까요?`', '"profile.name": `어떻게 불러드릴까요?`'),
    ('"profile.name": `Miten Adorn kutsuu sinua?`', '"profile.name": `Miten kutsun sinua?`'),
    ('"onb.name": `Miten Adorn kutsuu sinua?`', '"onb.name": `Miten kutsun sinua?`'),
    ('"profile.name": `Vad ska Adorn kalla dig?`', '"profile.name": `Vad ska jag kalla dig?`'),
    ('"onb.name": `Vad ska Adorn kalla dig?`', '"onb.name": `Vad ska jag kalla dig?`'),
]:
    p("r27-callme " + new[:28], old, new)
