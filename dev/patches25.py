# 25. tur — Çantam: 5. görseldeki liste. Her ürünün yanında o ürünün resmi ambalaj fotoğrafı
# (Open Beauty Facts, CC BY-SA), üstte marka, ortada ad, altta tür ve puan. Özet çubuk grafiği kalkar,
# listenin sonunda "Add a product" satırı. Fotoğraf yalnız marka ve ad eşleşirse ve kenarları beyazsa
# (resmi ambalaj çekimi) gösterilir; elde çekilmiş fotoğraf yerine baş harf rozeti çıkar.
# patches.py içinden exec ile çalışır.
p("25-urun-foto-yardimci", """  function Qc({""", r"""  // 25: ürün fotoğrafı — Open Beauty Facts araması, cihazda önbellek (adorn:pimg)
  var __PIMG_KEY = `adorn:pimg`,
    __pimgMem = null,
    __pimgWait = {};
  function __pimgStore() {
    if (__pimgMem) return __pimgMem;
    try {
      __pimgMem = JSON.parse(localStorage.getItem(__PIMG_KEY) || `{}`) || {};
    } catch (e) {
      __pimgMem = {};
    }
    return __pimgMem;
  }
  function __pimgSave(k, v) {
    let m = __pimgStore();
    m[k] = v;
    let ks = Object.keys(m);
    ks.length > 300 && delete m[ks[0]];
    try {
      localStorage.setItem(__PIMG_KEY, JSON.stringify(m));
    } catch (e) {}
  }
  function __pimgNorm(s) {
    return String(s || ``)
      .toLowerCase()
      .normalize(`NFKD`)
      .replace(/[̀-ͯ]/g, ``)
      .replace(/[^a-z0-9]+/g, ` `)
      .trim();
  }
  // zemini beyaz stüdyo çekimi (resmi ambalaj fotoğrafı) mı? Elde çekilmiş fotoğraflar elenir
  function __pimgWhite(u) {
    return new Promise((res) => {
      let t = window.setTimeout(() => res(!1), 8e3),
        im = new Image();
      (im.crossOrigin = `anonymous`),
        (im.onload = () => {
          window.clearTimeout(t);
          try {
            let w = 48,
              c = document.createElement(`canvas`);
            (c.width = w), (c.height = w);
            let x = c.getContext(`2d`);
            x.drawImage(im, 0, 0, w, w);
            let d = x.getImageData(0, 0, w, w).data,
              side = (f) => {
                let n = 0;
                for (let i = 0; i < w; i++)
                  for (let k of [0, 1]) {
                    let [px, py] = f(i, k),
                      o = (py * w + px) * 4;
                    d[o] > 225 && d[o + 1] > 225 && d[o + 2] > 225 && n++;
                  }
                return n / (2 * w);
              },
              v = [
                side((i, k) => [k, i]),
                side((i, k) => [w - 1 - k, i]),
                side((i, k) => [i, k]),
                side((i, k) => [i, w - 1 - k]),
              ];
            // ürün kenara değebilir; ama zeminin çoğu beyaz, en az bir kenar tamamen beyaz olmalı
            res(v.reduce((e, t) => e + t, 0) / 4 >= 0.6 && Math.max(...v) >= 0.9);
          } catch (e) {
            res(!1);
          }
        }),
        (im.onerror = () => {
          window.clearTimeout(t), res(!1);
        }),
        (im.src = u);
    });
  }
  async function __pimgFind(p) {
    let r = await fetch(
      `https://world.openbeautyfacts.org/cgi/search.pl?` +
        new URLSearchParams({
          search_terms: [p.brand, p.name].filter(Boolean).join(` `),
          json: `1`,
          page_size: `12`,
          fields: `product_name,brands,image_front_url,image_front_small_url`,
        }),
    );
    if (!r.ok) throw Error(`http`);
    let d = await r.json(),
      b = __pimgNorm(p.brand).split(` `)[0] || ``,
      w = __pimgNorm(p.name)
        .split(` `)
        .filter((e) => e.length > 2 || /\d/.test(e)),
      c = (d.products || [])
        .map((e) => {
          let t = __pimgNorm(e.product_name) + ` ` + __pimgNorm(e.brands),
            n = w.filter((e) => t.includes(e)).length;
          return { e, n, ok: (!b || t.includes(b)) && w.length > 0 && n / w.length >= 0.6 };
        })
        .filter((e) => e.ok && (e.e.image_front_small_url || e.e.image_front_url))
        .sort((e, t) => t.n - e.n);
    // ilk dört aday birlikte denetlenir; sıralamada önde olan ve beyaz zeminli olan seçilir
    let o = c
        .slice(0, 4)
        .map((e) => e.e.image_front_small_url || e.e.image_front_url)
        .filter((e) => /^https:\/\/images\.openbeautyfacts\.org\//.test(e)),
      a = await Promise.all(o.map(__pimgWhite));
    return o[a.indexOf(!0)] || ``;
  }
  function __useProductImg(p) {
    let k = __pimgNorm(p.brand) + `|` + __pimgNorm(p.name),
      [u, s] = (0, y.useState)(() => __pimgStore()[k]);
    return (
      (0, y.useEffect)(() => {
        let e = __pimgStore()[k];
        if (e !== void 0) {
          s(e);
          return;
        }
        if (!p.name || !navigator.onLine) return;
        let t = !0;
        return (
          (__pimgWait[k] ||
            (__pimgWait[k] = __pimgFind(p)
              .then((e) => (__pimgSave(k, e), e))
              .catch(() => void 0)
              .finally(() => {
                delete __pimgWait[k];
              }))
          ).then((e) => {
            t && e !== void 0 && s(e);
          }),
          () => {
            t = !1;
          }
        );
      }, [k]),
      u || ``
    );
  }
  function __ProductPhoto({ product: e }) {
    let t = __useProductImg(e),
      [n, r] = (0, y.useState)(!1);
    return (
      (0, y.useEffect)(() => r(!1), [t]),
      t && !n
        ? (0, R.jsx)(`img`, {
            className: `bag-row-photo`,
            src: t,
            alt: ``,
            loading: `lazy`,
            decoding: `async`,
            onError: () => r(!0),
          })
        : (0, R.jsx)(`span`, {
            className: `bag-row-photo is-empty`,
            "aria-hidden": `true`,
            children: String(e.brand || e.name || ``).trim().charAt(0).toUpperCase(),
          })
    );
  }
  function Qc({""")
p("25-ozet-grafigi-kalkar", """        e.length > 0 && (0, R.jsx)(Zc, { products: e }),
""", "")
p("25-satir-foto-ve-duzen", """                          (0, R.jsxs)(`span`, {
                            className: `bag-row-text`,
                            children: [
                              (0, R.jsx)(`strong`, { children: e.name }),
                              (0, R.jsx)(`small`, {
                                children: [e.brand, I(e.kind || e.category)]
                                  .filter(Boolean)
                                  .join(__sep()),
                              }),
                            ],
                          }),
                          e.rating
                            ? (0, R.jsx)(Cc, {
                                value: e.rating,
                                label: I(`Your rating for {0}`, { 0: e.name }),
                              })
                            : null,""", """                          (0, R.jsx)(__ProductPhoto, { product: e }),
                          (0, R.jsxs)(`span`, {
                            className: `bag-row-text`,
                            children: [
                              e.brand &&
                                (0, R.jsx)(`small`, {
                                  className: `bag-row-brand`,
                                  children: e.brand,
                                }),
                              (0, R.jsx)(`strong`, { children: e.name }),
                              (0, R.jsxs)(`small`, {
                                className: `bag-row-meta`,
                                children: [
                                  (0, R.jsx)(`span`, { children: I(e.kind || e.category) }),
                                  e.rating
                                    ? (0, R.jsx)(Cc, {
                                        value: e.rating,
                                        label: I(`Your rating for {0}`, {
                                          0: e.name,
                                        }),
                                      })
                                    : (0, R.jsx)(`span`, {
                                        children: I(`Not rated`),
                                      }),
                                ],
                              }),
                            ],
                          }),""")
p("25-liste-basi", """              children: l.map((e) =>
                (0, R.jsxs)(
                  `li`,""", """              children: [...l.map((e) =>
                (0, R.jsxs)(
                  `li`,""")
p("25-urun-ekle-satiri", """                  e.id,
                ),
              ),
            },
            t,
          ),
        !l.length &&""", """                  e.id,
                ),
              ),
                (0, R.jsx)(
                  `li`,
                  {
                    className: `bag-row bag-row-add`,
                    children: (0, R.jsxs)(`button`, {
                      type: `button`,
                      className: `bag-row-main`,
                      onClick: r,
                      children: [
                        (0, R.jsx)(`span`, {
                          className: `bag-row-photo is-add`,
                          "aria-hidden": `true`,
                          children: (0, R.jsx)(xo, {}),
                        }),
                        (0, R.jsx)(`span`, {
                          className: `bag-row-text`,
                          children: (0, R.jsx)(`strong`, {
                            children: I(`Add a product`),
                          }),
                        }),
                      ],
                    }),
                  },
                  `__add`,
                ),
              ],
            },
            t,
          ),
        !l.length &&""")
p("25-foto-kaynak-notu", """                                          I(
                                            `Voice input uses your browser’s speech service, which may process audio on its provider’s servers. For skin or scalp concerns, consult a qualified professional.`,
                                          ),
                                        ],""", """                                          I(
                                            `Voice input uses your browser’s speech service, which may process audio on its provider’s servers. For skin or scalp concerns, consult a qualified professional.`,
                                          ),
                                          ` `,
                                          I(
                                            `To show product photos, Adorn looks up the brand and name of products in your bag on Open Beauty Facts. Photos: Open Beauty Facts contributors, CC BY-SA.`,
                                          ),
                                        ],""")
