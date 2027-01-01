# 57. tur — her ürüne doğru fotoğraf.
# (1) Eşleme kuralları tek dosyada: server/urun-esles.mjs. Sunucu ve uygulama aynı kuralları kullanır;
#     ayırt edici sözcük, sayı (%, SPF, No.) ve ürün türü tutmazsa fotoğraf gösterilmez (harf çıkar).
# (2) config.js → api.productImageUrl doluysa fotoğraf önce o sunucudan (server/index.mjs) istenir;
#     boşsa ya da sunucu yanıt vermezse Open Beauty Facts araması sürer.
# (3) Önbellek yeni anahtarda: eski gevşek eşlemeyle saklanmış yanlış fotoğraflar atılır; bulunamayan ürün
#     yalnızca o oturumda hatırlanır, sonra yeniden aranır.
# patches.py içinden exec ile çalışır.
import re as _re57

_esles = open(_os.path.join(_D, "..", "server", "urun-esles.mjs"), encoding="utf-8").read()
_esles = _re57.sub(r"^export ", "", _esles, flags=_re57.M)

p("r57-onbellek", "var __PIMG_KEY = `adorn:pimg`,", _esles + "  var __PIMG_KEY = `adorn:pimg2`,")
p("r57-bos-kalici-degil", "localStorage.setItem(__PIMG_KEY, JSON.stringify(m));",
  "localStorage.removeItem(`adorn:pimg`),\n        localStorage.setItem(__PIMG_KEY, JSON.stringify(Object.fromEntries(Object.entries(m).filter((e) => e[1]))));")
p("r57-saydam", "            x.drawImage(im, 0, 0, w, w);\n            let d = x.getImageData(0, 0, w, w).data,",
  "            // zemini silinmiş (saydam) fotoğraf beyaz sayılır\n            (x.fillStyle = `#fff`), x.fillRect(0, 0, w, w);\n            x.drawImage(im, 0, 0, w, w);\n            let d = x.getImageData(0, 0, w, w).data,")
p("r57-sunucu", """  async function __pimgFind(p) {
    let r = await fetch(""", """  // Fotoğraf sunucusu: yalnızca marka, ad ve tür gider; profil ya da sohbet gitmez
  async function __pimgServer(p) {
    let b = String((window.ADORN_CONFIG?.api || {}).productImageUrl || ``).replace(/\\/$/, ``);
    if (!b || !p.brand) return ``;
    try {
      let r = await fetch(b + `/api/product-image?` + new URLSearchParams({ brand: p.brand, name: p.name, kind: p.kind || `` }), {
          credentials: `omit`,
          signal: AbortSignal.timeout(12e3),
        }),
        d = r.ok ? await r.json() : null,
        u = d && String(d.url || ``);
      return u && u.startsWith(b + `/`) && (await __pimgWhite(u)) ? u : ``;
    } catch (e) {
      return ``;
    }
  }
  async function __pimgFind(p) {
    let s = await __pimgServer(p);
    if (s) return s;
    let r = await fetch(""")
p("r57-esleme", """      b = __pimgNorm(p.brand).split(` `)[0] || ``,
      w = __pimgNorm(p.name)
        .split(` `)
        .filter((e) => e.length > 2 || /\\d/.test(e)),
      c = (d.products || [])
        .map((e) => {
          let t = __pimgNorm(e.product_name) + ` ` + __pimgNorm(e.brands),
            n = w.filter((e) => t.includes(e)).length;
          // SPF'li sürüm ayrı üründür: adda yoksa fotoğrafı da alınmaz
          let r = /\\b(uv|spf ?\\d*)\\b/;
          return { e, n, ok: (!b || t.includes(b)) && w.length > 0 && n / w.length >= 0.6 && (!r.test(t) || r.test(__pimgNorm(p.name))) };
        })
        .filter((e) => e.ok && (e.e.image_front_small_url || e.e.image_front_url))""", """      c = (d.products || [])
        .map((e) => ({ e, n: ueEsles(p, { title: e.product_name, brands: String(e.brands || ``).split(`,`) }) }))
        .filter((e) => e.n >= 0.55 && (e.e.image_front_small_url || e.e.image_front_url))""")
p("r57-not", """                                          I(
                                            `Brand names, logos and packaging belong""", """                                          (window.ADORN_CONFIG?.api || {}).productImageUrl
                                            ? I(
                                                `Photos can also come from Adorn’s server, which looks the product up in a product catalog. Only the brand, name and type are sent, never your profile.`,
                                              ) + ` `
                                            : ``,
                                          I(
                                            `Brand names, logos and packaging belong""")
