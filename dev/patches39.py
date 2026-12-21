# Otuz dokuzuncu tur: tarama düğmesi ürün ekleme yerine sohbete gider.
# - Kamera açılır, çekilen ürün fotoğrafı doğrudan sohbete gönderilir; Adorn ürünü kişinin profiline,
#   ürünlerine ve rutinlerine göre yorumlar ve 10 üzerinden puanlar (mevcut fotoğraf yolu: bn).
# - Canlı bağlantı yoksa (demo) fotoğraf yine sohbete eklenir ve cihazdaki örnek cevap gelir.
# - Ürün ekleme sayfasındaki kendi kamera düğmesi değişmez.
# Geri almak için patches.py'deki patches39 exec satırı çıkarılıp yeniden derlenir.

p("r39-ref", """      Ae = (0, y.useRef)(null);""", """      Ae = (0, y.useRef)(null),
      // 39: tarama düğmesinin kendi kamera girişi (fotoğraf sohbete gider)
      __scanIn = (0, y.useRef)(null);""")

# Örnek cevap fonksiyonu istenirse dosyayı ve notu doğrudan alır (durum güncellemesini beklemeden)
p("r39-sample", """    function __photoSample() {
      if (!f || Gt) return;
      let e = tl(m, J.profileNote),
        t = URL.createObjectURL(f),""", """    function __photoSample(__file, __note) {
      let __f = __file instanceof Blob ? __file : f;
      if (!__f || Gt) return;
      let e = tl(__note ?? m, J.profileNote),
        t = URL.createObjectURL(__f),""")

p("r39-scan", """                          onClick: () => {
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
                        }),""", """                          onClick: () => {
                            N(!1), __scanIn.current?.click();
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
                        // 39: taranan ürün fotoğrafı sohbete gider, Adorn kişiye göre yorumlayıp puanlar
                        (0, R.jsx)(`input`, {
                          ref: __scanIn,
                          type: `file`,
                          accept: `image/*`,
                          capture: `environment`,
                          className: `sr-only`,
                          tabIndex: -1,
                          "aria-hidden": `true`,
                          onChange: (e) => {
                            let t = e.target.files?.[0];
                            if (((e.target.value = ``), !t)) return;
                            if (!t.type.startsWith(`image/`) || t.size > J.photoBytes) {
                              _(t.type.startsWith(`image/`) ? `That photo is over 15 MB.` : `That file isn’t an image.`);
                              return;
                            }
                            let n = I(`Is this product right for me? Rate it out of 10 and tell me why.`);
                            ln && rt ? bn(t, n) : __photoSample(t, n);
                          },
                        }),""")
