# Yirmi yedinci tur (CSS: round27.css):
# - Sohbette yazma çubuğunun ("Ask Adorn") hemen üstünde, sağ kenara yaslanan siyah yarım
#   yuvarlak bir tarama düğmesi; içinde uygulamanın imza kamera simgesi (yc, camera) durur.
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
