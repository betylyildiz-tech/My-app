# 26. tur — ürün adı ve fotoğrafı otomatik düzelir; yeni kredi fiyatları.
# (1) Yerel ürün kataloğu (dev/catalog26.txt) ve yazım hatası toleranslı arama: ürün eklerken
#     arama kutusu gibi canlı öneriler çıkar (fotoğraf + resmi marka ve ürün adı). Enter ya da
#     dokunuş resmi adı ve fotoğrafı ekler. Katalogda olmayan üründe marka adı yine düzeltilir.
#     Kameradan okunan ürün de aynı katalogdan geçer. Fotoğraflar dev/catalog26-img.json'da
#     (Open Beauty Facts resmi ambalaj çekimleri); yoksa 25. turdaki canlı arama devreye girer.
#     İleride gerçek bir arama servisi bağlanacaksa tek yer __pcatSearch'tür.
# (2) Kredi: uygulamanın hazır (kalıp) soruları 4, kendi yazdığın kısa mesaj 4, uzun mesaj 6.
#     Kısa selam/teşekkür 1 kalır. Günlük bakiye 12.
# patches.py içinden exec ile çalışır.
import json as _json
import os as _os

_D = _os.path.dirname(_os.path.abspath(__file__))
_img = _json.load(open(_os.path.join(_D, "catalog26-img.json"), encoding="utf-8"))
# Önerilen ürünlerin uygulamayla gelen beyaz zeminli fotoğrafları (56. tur) önceliklidir
_urun = {k: f"icons/urun/{v}.webp" for k, v in _json.load(open(_os.path.join(_D, "urun-foto.json"), encoding="utf-8")).items()}
_cat = []
for _line in open(_os.path.join(_D, "catalog26.txt"), encoding="utf-8"):
    if _line.strip() and not _line.startswith("#"):
        _b, _n, _k, _c = [x.strip() for x in _line.split("|")]
        _u = _urun.get(f"{_b}|{_n}") or _img.get(f"{_b}|{_n}", "")
        _cat.append([_b, _n, _k, _c, "" if _u == "-" else _u])  # "-": gözle denetlenip elenmiş fotoğraf
_CAT_JS = _json.dumps(_cat, ensure_ascii=False, separators=(",", ":")).replace("`", "\\`").replace("${", "\\${")

p("26-katalog-ve-arama", "  function Hl({\n", r"""  // 26: yerel ürün kataloğu [marka, ad, tür, alan (S/P/M/R/H), fotoğraf]
  var __PCAT_RAW = JSON.parse(String.raw`""" + _CAT_JS + r"""`),
    __PCAT_AREA = { S: `Skincare`, P: `Makeup Prep`, M: `Makeup`, R: `Post-Makeup`, H: `Haircare` },
    // Türkçe ve sık yazılan karşılıklar katalog kelimesine çevrilir
    __PCAT_ALIAS = {
      maskara: `mascara`,
      rimel: `mascara`,
      ruj: `lipstick`,
      fondoten: `foundation`,
      kapatici: `concealer`,
      allik: `blush`,
      sampuan: `shampoo`,
      krem: `cream`,
      serumu: `serum`,
      pudra: `powder`,
      aydinlatici: `highlighter`,
      misel: `micellar`,
      micelar: `micellar`,
      "l'oreal": `loreal`,
    },
    __PCAT_STOP = new Set(`the a an of by and with de la le ve ile for`.split(` `)),
    __pcat = null,
    __pcatKey = null,
    __pbrands = null;
  function __pcatAll() {
    if (__pcat) return __pcat;
    return (__pcat = __PCAT_RAW.map(([b, n, k, c, u], i) => {
      let bt = __pimgNorm(b).split(` `).filter(Boolean),
        nt = __pimgNorm(n).split(` `).filter(Boolean),
        all = [...bt, ...nt],
        // "new york" ↔ "newyork", "sky high" ↔ "skyhigh": bitişik yazılan ikililer de tutar
        jn = all.slice(1).map((e, i) => all[i] + e);
      // "e.l.f." → "elf", "L'Oréal" → "loreal": markanın bitişik yazılışı da tutar
      bt.length > 2 && jn.push(bt.join(``));
      return {
        brand: b,
        name: n,
        kind: k,
        category: __PCAT_AREA[c] || `Skincare`,
        img: u || ``,
        key: __pimgNorm(b) + `|` + __pimgNorm(n),
        bt,
        nt,
        jn,
        i,
      };
    }));
  }
  function __pcatImgFor(k) {
    if (!__pcatKey) {
      __pcatKey = {};
      for (let e of __pcatAll()) e.img && (__pcatKey[e.key] = e.img);
    }
    return __pcatKey[k] || ``;
  }
  // Damerau–Levenshtein (komşu harf yer değiştirmesi 1 hata); sınırı aşınca erken döner
  function __osa(a, b, mx) {
    let m = a.length,
      n = b.length;
    if (Math.abs(m - n) > mx) return mx + 1;
    let d = [];
    for (let i = 0; i <= m; i++) {
      d[i] = [i];
      for (let j = 1; j <= n; j++) d[i][j] = i ? 0 : j;
    }
    for (let i = 1; i <= m; i++) {
      let lo = 1 / 0;
      for (let j = 1; j <= n; j++) {
        let c = a[i - 1] === b[j - 1] ? 0 : 1,
          v = Math.min(d[i - 1][j] + 1, d[i][j - 1] + 1, d[i - 1][j - 1] + c);
        i > 1 && j > 1 && a[i - 1] === b[j - 2] && a[i - 2] === b[j - 1] && (v = Math.min(v, d[i - 2][j - 2] + 1));
        (d[i][j] = v), v < lo && (lo = v);
      }
      if (lo > mx) return mx + 1;
    }
    return d[m][n];
  }
  function __ptol(n) {
    return n <= 3 ? 0 : n <= 5 ? 1 : n <= 10 ? 2 : 3;
  }
  // Bir sorgu kelimesi bir katalog kelimesine ne kadar benziyor (0…1)
  function __tsim(q, t, last) {
    if (q === t) return 1;
    if (/^\d/.test(q) || /^\d/.test(t)) return t.startsWith(q) && (last || q.length > 1) ? 0.9 : 0;
    if (t.startsWith(q) && (last || q.length >= 3)) return 0.9;
    let mx = __ptol(q.length);
    if (!mx) return 0;
    if (__osa(q, t, mx) <= mx) return 0.8;
    // hâlâ yazılıyor: son kelime, katalog kelimesinin hatalı yazılmış başı olabilir
    if (last && t.length > q.length)
      for (let L of [q.length, q.length + 1]) if (__osa(q, t.slice(0, L), mx) <= mx) return 0.7;
    return 0;
  }
  function __pqTokens(s) {
    return __pimgNorm(String(s || ``).replace(/[’']/g, ``))
      .split(` `)
      .filter(Boolean)
      .map((e) => __PCAT_ALIAS[e] || e);
  }
  // Katalog araması. typing: son kelime yarım olabilir (canlı öneri). Dönen: [{p, avg, cov, full}]
  // İleride gerçek bir ürün arama servisi bağlanırsa sonuçları buraya katılır.
  function __pcatSearch(s, max = 5, typing = !0) {
    let qt = __pqTokens(s);
    if (!qt.length || qt.join(``).length < 2) return [];
    let out = [];
    for (let p of __pcatAll()) {
      let ts = [...p.bt, ...p.nt, ...p.jn],
        hit = new Set(),
        tot = 0,
        cnt = 0,
        miss = 0;
      qt.forEach((q, i) => {
        let last = typing && i === qt.length - 1,
          b = 0,
          bi = -1;
        ts.forEach((t, k) => {
          let v = __tsim(q, t, last);
          v > b && ((b = v), (bi = k));
        });
        if (!b) {
          __PCAT_STOP.has(q) || (q.length < 2 && !last) || miss++;
          return;
        }
        (tot += b), cnt++;
        let nb = p.bt.length,
          nn = p.nt.length;
        // eşleşen kelimeyi ada say (bitişik ikililer iki kelimeyi birden kapsar)
        if (bi >= nb && bi < nb + nn) hit.add(bi - nb);
        else if (bi >= nb + nn) {
          let j = bi - nb - nn;
          [j, j + 1].forEach((e) => e >= nb && hit.add(e - nb));
        }
      });
      if (!cnt || miss > (qt.length >= 4 ? 1 : 0)) continue;
      let avg = tot / cnt;
      if (avg < 0.7) continue;
      let cov = hit.size / Math.max(1, p.nt.length);
      // sıralama: önce benzerlik, sonra adın çoğu tuttu mu, sonra resmi fotoğrafı olan, sonra popülerlik (katalog sırası)
      out.push({ p, avg, cov, miss, score: Math.round(avg * 20) / 20 - 0.2 * miss + (cov >= 0.6 ? 0.15 : 0) + (p.img ? 0.02 : 0) });
    }
    out.sort((a, b) => b.score - a.score || a.p.i - b.p.i);
    // tüm kelimeleri tutan aday varsa, bir kelimesi tutmayanlar gösterilmez
    out.some((e) => !e.miss) && (out = out.filter((e) => !e.miss));
    out = out.slice(0, max);
    // tam eşleşme: hata yok, ad kelimelerinin çoğu tuttu ve ikinci aday belirgin biçimde geride
    out[0] &&
      (out[0].full =
        !out[0].miss &&
        out[0].avg >= 0.8 &&
        out[0].cov >= 0.6 &&
        !(out[1] && out[1].cov >= 0.6 && out[0].score - out[1].score < 0.02));
    return out;
  }
  // Bilinen markalar (prototipin listesi + katalog): yazım hatalı marka resmi adına çevrilir
  function __pbrandList() {
    if (__pbrands) return __pbrands;
    let m = new Map();
    for (let e of [...jl, ...__pcatAll().map((e) => e.brand)]) {
      let n = __pimgNorm(e.replace(/[’']/g, ``));
      n && !m.has(n) && m.set(n, Ml[e.toLowerCase()] ?? e);
    }
    return (__pbrands = [...m].map(([n, b]) => ({ j: n.replace(/ /g, ``), w: n.split(` `).length, b })));
  }
  // Metnin başındaki 1–3 kelime bir markaya benziyorsa {brand, rest} döner
  function __pbrandAt(s) {
    let ws = String(s || ``).trim().split(/\s+/).filter(Boolean),
      best = null;
    for (let k = Math.min(3, ws.length); k >= 1; k--) {
      let q = __pimgNorm(ws.slice(0, k).join(` `).replace(/[’']/g, ``)).replace(/ /g, ``);
      if (q.length < 2) continue;
      for (let e of __pbrandList()) {
        let mx = __ptol(e.j.length),
          d = q === e.j ? 0 : mx ? __osa(q, e.j, mx) : 1;
        if (d > mx) continue;
        let r = d / e.j.length;
        (!best || r < best.r || (r === best.r && k > best.k)) && (best = { r, k, b: e.b });
      }
    }
    return best ? { brand: best.b, rest: ws.slice(best.k).join(` `) } : null;
  }
  function __pfixBrand(s) {
    let r = __pbrandAt(s);
    return r ? `${r.brand} ${r.rest}`.trim() : s;
  }
  // Claude'un ya da cihazın okuduğu ürünü resmi ada çevirir (kamera taraması dahil)
  function __pcatFix(r) {
    if (!r || !r.name) return r;
    let h = __pcatSearch(`${r.brand || ``} ${r.name}`, 3, !1)[0];
    if (h && h.full)
      return { ...r, brand: h.p.brand, name: h.p.name, kind: h.p.kind, category: h.p.category };
    let b = r.brand && __pbrandAt(r.brand);
    return b && !b.rest ? { ...r, brand: b.brand } : r;
  }
  function Hl({
""")

# Maybelline'in resmi adı "Maybelline New York"
p("26-maybelline-ny", "Estée Lauder,Maybelline,", "Estée Lauder,Maybelline New York,Maybelline,")
p("26-maybelline-ny-esle", "      loreal: `L'Oréal Paris`,", "      loreal: `L'Oréal Paris`,\n      maybelline: `Maybelline New York`,")

# Fotoğraf: katalogda resmi fotoğraf varsa doğrudan o; öneri listesinde ağa gidilmez
p("26-foto-katalog-1", "function __useProductImg(p) {", "function __useProductImg(p, __noNet) {")
p("26-foto-katalog-2", "      [u, s] = (0, y.useState)(() => __pimgStore()[k]);",
  "      [u, s] = (0, y.useState)(() => __pcatImgFor(k) || __pimgStore()[k]);")
p("26-foto-katalog-3", "        let e = __pimgStore()[k];", "        let e = __pcatImgFor(k) || __pimgStore()[k];")
p("26-foto-katalog-4", "        if (!p.name || !navigator.onLine) return;",
  "        if (!p.name || !navigator.onLine || __noNet) {\n          s(void 0);\n          return;\n        }")
p("26-foto-yedek", """function __ProductPhoto({ product: e }) {
    let t = __useProductImg(e),""", """function __ProductPhoto({ product: e, fallback: __fb, noNet: __nn }) {
    let t = __useProductImg(e, __nn) || __fb || ``,""")

# Ürün ekleme: öneri durumu
p("26-oneri-durumu", "      [__pend, __setPend] = (0, y.useState)(null),", """      [__pend, __setPend] = (0, y.useState)(null),
      // 26: canlı öneriler (etkin satır, Escape ile kapatıldı mı)
      [__si, __setSi] = (0, y.useState)(0),
      [__sx, __setSx] = (0, y.useState)(!1),
      [__nav, __setNav] = (0, y.useState)(!1),
      __sugg = (0, y.useMemo)(
        () => (d || __pend || __sx ? [] : __pcatSearch(l, 5)),
        [l, d, __pend, __sx],
      ),
      // Enter'ın ekleyeceği öneri: ilk öneri bir kelimeyi tutturamadıysa, oklarla seçilmedikçe hiçbiri
      __act = __sugg.length && (__nav || !__sugg[0].miss) ? Math.min(__si, __sugg.length - 1) : -1,
      __addCat = (p) => {
        let a = (e, t) => `${e} ${t}`.toLowerCase().replace(/\\s+/g, ` `).trim();
        if (i.some((e) => a(e.brand, e.name) === a(p.brand, p.name))) {
          g(`${p.brand} ${p.name} is already in your bag.`);
          return;
        }
        if (i.length >= J.products) {
          g(`Your bag is full (${J.products} products). Remove something first.`);
          return;
        }
        let o = {
          id: Rl(),
          brand: p.brand,
          name: p.name,
          kind: p.kind,
          category: p.category,
          notes: ``,
        };
        t(o), m((e) => [o.id, ...e].slice(0, 4)), u(``), g(``), __setSi(0);
        _.current?.focus({ preventScroll: !0 });
      },""")

# Enter: öneri varsa etkin öneri eklenir (resmi ad + fotoğraf)
p("26-enter-oneri", """        if (n.length < 2) {
          g(
            `Type at least two characters, for example a brand and product name.`,
          );""", """        if (__act >= 0) {
          __addCat(__sugg[__act].p);
          return;
        }
        if (n.length < 2) {
          g(
            `Type at least two characters, for example a brand and product name.`,
          );""")
# Katalogda yoksa: marka adı düzeltilir, okunan sonuç yine katalogdan geçer
p("26-yazili-duzelt", "let r = await Q(n, e),", "let __nb = (n = __pfixBrand(n)),\n            r = __pcatFix(await Q(n, e)),")
p("26-kamera-duzelt", "let r = await Il(await Vl(n), e);", "let r = __pcatFix(await Il(await Vl(n), e));")

# Giriş kutusu: combobox
p("26-giris-combobox", "\"aria-label\": I(`Product`),", """"aria-label": I(`Product`),
              role: `combobox`,
              "aria-autocomplete": `list`,
              "aria-expanded": __sugg.length > 0,
              "aria-controls": `adder-suggest`,
              "aria-activedescendant": __act >= 0 ? `adder-sg-${__act}` : void 0,
              autoComplete: `off`,
              autoCorrect: `off`,
              autoCapitalize: `off`,
              spellCheck: !1,
              onKeyDown: (e) => {
                if (!__sugg.length) return;
                let n = __sugg.length;
                e.key === `ArrowDown`
                  ? (e.preventDefault(), __setNav(!0), __setSi(__act < 0 ? 0 : (__act + 1) % n))
                  : e.key === `ArrowUp`
                    ? (e.preventDefault(), __setNav(!0), __setSi(__act < 0 ? n - 1 : (__act + n - 1) % n))
                    : e.key === `Escape` &&
                      (e.preventDefault(), e.stopPropagation(), e.nativeEvent?.stopImmediatePropagation?.(), __setSx(!0));
              },""")
p("26-giris-degisim", "u(e.target.value), h && g(``), __pend && __setPend(null);",
  "u(e.target.value), h && g(``), __pend && __setPend(null), __setSi(0), __setSx(!1), __setNav(!1);")

# Öneri listesi: alanın hemen altında
p("26-oneri-listesi", """                : (0, R.jsx)(lo, {}),
            }),
          ],
        }),
        h &&""", """                : (0, R.jsx)(lo, {}),
            }),
          ],
        }),
        __sugg.length > 0 &&
          (0, R.jsx)(`ul`, {
            id: `adder-suggest`,
            role: `listbox`,
            className: `adder-suggest`,
            "aria-label": I(`Suggestions`),
            children: __sugg.map((s, k) =>
              (0, R.jsxs)(
                `li`,
                {
                  id: `adder-sg-${k}`,
                  role: `option`,
                  "aria-selected": k === __act,
                  className: `adder-sg${k === __act ? ` is-active` : ``}`,
                  onMouseDown: (e) => e.preventDefault(),
                  onMouseMove: () => k !== __act && (__setNav(!0), __setSi(k)),
                  onClick: () => __addCat(s.p),
                  children: [
                    (0, R.jsx)(__ProductPhoto, { product: s.p, noNet: !0 }),
                    (0, R.jsxs)(`span`, {
                      className: `adder-sg-text`,
                      children: [
                        (0, R.jsx)(`small`, { children: s.p.brand }),
                        (0, R.jsx)(`strong`, { children: s.p.name }),
                      ],
                    }),
                  ],
                },
                s.p.key,
              ),
            ),
          }),
        h &&""")

# Son eklenenler: kare simge yerine ürünün resmi fotoğrafı (yoksa kameradaki fotoğraf)
p("26-son-eklenen-foto", """                        b[e.id]
                          ? (0, R.jsx)(`img`, {
                              className: `adder-thumb`,
                              src: b[e.id],
                              alt: ``,
                            })
                          : (0, R.jsx)(U, { "aria-hidden": `true` }),""", """                        (0, R.jsx)(__ProductPhoto, { product: e, fallback: b[e.id] }),""")

# Kredi fiyatları
p("26-kredi-fiyat", """    let r = t.length;
    return r <= 120 ? 3 : r <= 320 ? 4 : 5;""", """    // 26: uygulamanın hazır soruları 4; kendi yazdığın kısa mesaj 4, uzun mesaj (120+ karakter) 6
    if (__preset) return 4;
    return t.length <= 120 ? 4 : 6;""")
p("26-kredi-imza", "function __cost(e) {", "function __cost(e, __preset) {")
p("26-yn-imza", "function yn(e) {", "function yn(e, __preset) {")
p("26-yn-onay", "        __setAskAi({ run: () => yn(e), msg: !0 });", "        __setAskAi({ run: () => yn(e, __preset), msg: !0 });")
p("26-yn-ucret-1", "      let __paid = __live && !__adornPremium ? __cost(t) : 0;",
  "      let __paid = __live && !__adornPremium ? __cost(t, __preset) : 0;")
p("26-yn-ucret-2", "      if (__live && !__spend(__cost(t))) return;", "      if (__live && !__spend(__cost(t, __preset))) return;")
p("26-hazir-soru-1", "window.setTimeout(() => yn(e), 250);", "window.setTimeout(() => yn(e, !0), 250);")
p("26-hazir-soru-2", "onStart: yn,", "onStart: (e) => yn(e, !0),")
p("26-kredi-notu", "`Live answers use 3 credits for a short message and up to 5 for a longer one; a quick hello or thanks uses 1. Sample replies are free. Each day your balance is topped back up to 12 if it is lower.`",
  "`Live answers use 4 credits for a suggested question or a short message and 6 for a longer one; a quick hello or thanks uses 1. Sample replies are free. Each day your balance is topped back up to 12 if it is lower.`")
