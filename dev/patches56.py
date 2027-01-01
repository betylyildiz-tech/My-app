# 56. tur: öneri listesi. Satırda ürün fotoğrafı, büyük ad ve "Sana uygunluk" (yazı solda, yüzde sağ uçta,
# çubuk altta) tıklamadan görünür; aşağı bakan çentik satırı yerinde açar: doku fotoğrafı (makyajda yok),
# neden al / neden alma, neden beğeniliyor / beğenilmiyor, çantaya ekle. Görünüm: round56.css.
# Doku fotoğrafları icons/doku/ içinde. patches.py sonundan exec ile çalışır.

p("r56-liste", """  // Kısa çizelge: ürün, tür ve fiyat düzeyi, uygunluk çubuğu ve yüzdesi, çantaya ekle.
  function __PickTable({ picks: e, owned: t, onAdd: n }) {
    // 26p: hiçbir üründe uyum yoksa uygunluk başlığı gizlenir.
    let __noFit = e.every((e) => __pickMatch(e) === void 0);
    return (0, R.jsxs)(`div`, {
      className: `pick-table ${__noFit ? `no-fit` : ``}`,
      role: `table`,
      "aria-label": I(`Product fit`),
      children: [
        (0, R.jsxs)(`div`, {
          className: `pick-table-head`,
          role: `row`,
          children: [
            (0, R.jsx)(`span`, { role: `columnheader`, children: I(`Product`) }),
            !__noFit &&
              (0, R.jsx)(`span`, {
                role: `columnheader`,
                children: I(`Fit for you`),
              }),
          ],
        }),
        ...e.map((e) => {
          let r = t(e),
            i = __pickMatch(e),
            a = [e.kind && I(e.kind), e.tier && __tierIn(e.tier)]
              .filter(Boolean)
              .join(__sep());
          return (0, R.jsxs)(
            `div`,
            {
              className: `pick-row`,
              role: `row`,
              children: [
                (0, R.jsxs)(`span`, {
                  className: `pick-row-name`,
                  role: `cell`,
                  children: [
                    (0, R.jsx)(`small`, { children: e.brand }),
                    (0, R.jsx)(`strong`, { children: e.name }),
                    a && (0, R.jsx)(`em`, { children: a }),
                  ],
                }),
                (0, R.jsx)(`span`, {
                  className: `pick-row-fit ${i === void 0 ? `is-empty` : ``}`,
                  role: `cell`,
                  children:
                    i === void 0
                      ? // 26p: "Profil yok" yazısı yerine ürünün resmi ambalaj fotoğrafı.
                        (0, R.jsx)(__ProductPhoto, { product: e })
                      : (0, R.jsxs)(R.Fragment, {
                          children: [
                            (0, R.jsx)(`em`, {
                              "aria-label": I(
                                `Fit for your profile: {0} out of 100`,
                                { 0: i },
                              ),
                              // Türkçede yüzde işareti sayıdan önce gelir (%94).
                              children:
                                O === `tr`
                                  ? [(0, R.jsx)(`small`, { children: `%` }), i]
                                  : [i, (0, R.jsx)(`small`, { children: `%` })],
                            }),
                            (0, R.jsx)(`i`, {
                              "aria-hidden": `true`,
                              children: (0, R.jsx)(`b`, {
                                style: { width: `${i}%` },
                              }),
                            }),
                          ],
                        }),
                }),
                (0, R.jsx)(`span`, {
                  role: `cell`,
                  children: (0, R.jsx)(`button`, {
                    type: `button`,
                    className: `pick-add ${r ? `is-added` : ``}`,
                    "aria-label": I(
                      r ? `{0} is in your bag` : `Add {0} to your bag`,
                      { 0: e.name },
                    ),
                    disabled: r,
                    onClick: () => n(e),
                    children: r ? (0, R.jsx)(U, {}) : (0, R.jsx)(xo, {}),
                  }),
                }),
              ],
            },
            `${e.brand}-${e.name}`,
          );
        }),
      ],
    });
  }
""", """  // 56: öneri listesi. Uygunluk tıklamadan görünür; çentik satırı yerinde açar.
  // Doku yalnızca bilindiğinde gösterilir: Claude "texture" verir, yoksa ad ve türden okunur. Makyajda yoktur.
  var __DOKU = {
    aqua: `Water-based, pale blue gel cream`,
    jel: `Water-based gel`,
    serum: `Light, fluid serum`,
    krem: `Smooth, light cream`,
    yogun: `Rich, thick cream`,
    kopuk: `Soft foam`,
    misel: `Watery liquid`,
  };
  function __dokuOf(e) {
    let t = `${e.brand} ${e.name}`.toLowerCase(),
      n = String(e.kind || ``).toLowerCase(),
      r = { gel: `jel`, serum: `serum`, light_cream: `krem`, rich_cream: `yogun`, foam: `kopuk`, liquid: `misel` };
    if (
      e.category === `Makeup` ||
      /foundation|concealer|lip|mascara|eyeliner|eyeshadow|brow|blush|bronzer|contour|highlighter|powder|setting|tint|^primer$/.test(n)
    )
      return;
    if (/aqua marine/.test(t)) return `aqua`;
    if (r[e.texture]) return r[e.texture];
    if (e.texture === `none` || /mist|spray|balm|dry shampoo|heat|spot/.test(n)) return;
    if (/micellar|toner|exfoliant/.test(n) || /micellar|h2o/.test(t)) return `misel`;
    if (/cleanser|shampoo/.test(n)) return /foam|köpük|mousse/.test(t) || /shampoo/.test(n) ? `kopuk` : /\\bgel\\b|jel/.test(t) ? `jel` : void 0;
    if (/serum|retinoid|oil/.test(n)) return `serum`;
    if (/repair cream|hair mask|body cream/.test(n)) return `yogun`;
    if (/water gel|water cream|watery|\\bgel\\b|hydro boost|moisture surge/.test(t)) return `jel`;
    if (/cerave moisturi[sz]ing cream|nivea creme|crème de la mer/.test(t)) return `yogun`;
    if (/moisturi[sz]er|eye cream|curl cream|conditioner|leave-in|sunscreen/.test(n)) return `krem`;
  }
  // Ürüne özel yorum yoksa o türün bilinen artısı ve eksisi, tür olduğu belirtilerek gösterilir.
  function __turYorum(e) {
    let t = String(e.kind || ``).toLowerCase(),
      n = __dokuOf(e);
    return /lip/.test(t)
      ? [`Adds colour and comfort in one step`, `Needs topping up after eating`]
      : /mascara|eyeliner|eyeshadow|brow/.test(t)
        ? [`Defines the eyes in a few strokes`, `Can smudge on oily or watery eyes`]
        : /blush|bronzer|contour|highlighter|powder|setting/.test(t)
          ? [`Quick to apply and easy to blend`, `Too much can look heavy`]
          : /foundation|concealer|tint|^primer$/.test(t)
            ? [`Evens the skin and helps makeup last`, `Finding the right shade or finish can take a try or two`]
            : e.category === `Haircare`
              ? [`Leaves hair softer and easier to manage`, `Too much can weigh fine hair down`]
              : /sunscreen/.test(t)
                ? [`Light enough to wear every day`, `Can leave a shine or a white cast`]
                : /exfoliant|toner|retinoid/.test(t)
                  ? [`Skin looks smoother over time`, `Can sting or dry the skin if used too often`]
                  : /cleanser|micellar|cleansing|remover/.test(t)
                    ? [`Leaves skin clean and fresh`, `Can feel drying if overused`]
                    : n === `yogun`
                      ? [`Relieves dryness for hours`, `Can feel heavy on oily skin`]
                      : n === `jel` || n === `aqua`
                        ? [`Sinks in fast and feels fresh`, `May not be enough for very dry skin`]
                        : n === `serum`
                          ? [`Layers easily under other products`, `Results take a few weeks to show`]
                          : /moisturi[sz]er|cream/.test(t)
                            ? [`Comfortable to wear every day`, `May not be enough for very dry skin`]
                            : null;
  }
  function __Neden({ title: e, items: t }) {
    return t?.length
      ? (0, R.jsxs)(`div`, {
          className: `pl-why`,
          children: [
            (0, R.jsx)(`h5`, { children: I(e) }),
            ...t.map((e) => (0, R.jsx)(`p`, { children: I(e) }, e)),
          ],
        })
      : null;
  }
  function __PickRow({ pick: e, owned: t, open: n, onToggle: r, onAdd: i }) {
    let a = __pickMatch(e),
      o = (0, y.useId)(),
      s = __dokuOf(e),
      // yayında yalnızca kaynağı olan yorum ve puan gösterilir (bkz. __opin)
      c = __opin(e),
      l = c && (e.lovedFor?.length || e.dislikedFor?.length) ? [e.lovedFor, e.dislikedFor] : null,
      u = !l && __turYorum(e),
      d = c && e.rating > 0 ? e.rating : 0,
      f = e.skipFor?.length
        ? e.skipFor
        : [
            e.skin && !e.skin.includes(`Oily`)
              ? `Can feel heavy on oily skin`
              : e.skin && !e.skin.includes(`Dry`)
                ? `May not be enough for very dry skin`
                : `If you already own one that works for you, you don’t need another`,
          ];
    return (0, R.jsxs)(`div`, {
      className: `pl-row ${n ? `is-open` : ``}`,
      role: `listitem`,
      children: [
        (0, R.jsxs)(`button`, {
          type: `button`,
          className: `pl-head`,
          "aria-expanded": n,
          "aria-controls": o,
          onClick: r,
          children: [
            (0, R.jsx)(__ProductPhoto, { product: e }),
            (0, R.jsxs)(`span`, {
              className: `pl-name`,
              children: [
                (0, R.jsx)(`small`, { children: e.brand }),
                (0, R.jsx)(`strong`, { children: e.name }),
              ],
            }),
            (0, R.jsx)(`span`, { className: `pl-chev`, "aria-hidden": `true`, children: (0, R.jsx)(fo, {}) }),
            a !== void 0 &&
              (0, R.jsxs)(`span`, {
                className: `pl-fit`,
                children: [
                  (0, R.jsx)(`small`, { children: I(`Fit for you`) }),
                  (0, R.jsx)(`b`, { children: O === `tr` ? `%${a}` : `${a}%` }),
                  (0, R.jsx)(`i`, { "aria-hidden": `true`, children: (0, R.jsx)(`s`, { style: { width: `${a}%` } }) }),
                ],
              }),
          ],
        }),
        (0, R.jsx)(`div`, {
          id: o,
          className: `pl-body`,
          inert: n ? void 0 : ``,
          children: (0, R.jsx)(`div`, {
            children: (0, R.jsxs)(`div`, {
              className: `pl-in`,
              children: [
                s &&
                  (0, R.jsxs)(`div`, {
                    className: `pl-doku`,
                    children: [
                      (0, R.jsx)(`img`, { src: `icons/doku/${s}.webp`, alt: ``, width: 104, height: 74, decoding: `async` }),
                      (0, R.jsxs)(`div`, {
                        children: [
                          (0, R.jsx)(`h5`, { children: I(`How it feels`) }),
                          (0, R.jsx)(`p`, { children: I(/oil/i.test(e.kind || ``) ? `Silky oil` : __DOKU[s]) }),
                        ],
                      }),
                    ],
                  }),
                (0, R.jsx)(__Neden, { title: `Why buy it`, items: e.buyFor?.length ? e.buyFor : [e.why].filter(Boolean) }),
                (0, R.jsx)(__Neden, { title: `Why skip it`, items: f }),
                (l || u || d > 0) &&
                  (0, R.jsxs)(`div`, {
                    className: `pl-others`,
                    children: [
                      (0, R.jsxs)(`h4`, {
                        children: [
                          (0, R.jsx)(`span`, { children: I(l || !u ? `What other users say` : `What people say about this kind of product`) }),
                          d > 0 && (0, R.jsx)(`b`, { children: d.toLocaleString(O, { minimumFractionDigits: 1 }) }),
                          d > 0 && (0, R.jsx)(Gl, { value: d }),
                        ],
                      }),
                      (0, R.jsx)(__Neden, { title: `Why people love it`, items: l ? l[0] : u && [u[0]] }),
                      (0, R.jsx)(__Neden, { title: `Why some don’t`, items: l ? l[1] : u && [u[1]] }),
                    ],
                  }),
                (0, R.jsxs)(`button`, {
                  type: `button`,
                  className: `pl-add ${t ? `is-added` : ``}`,
                  disabled: t,
                  onClick: () => i(e),
                  children: [t && (0, R.jsx)(U, { "aria-hidden": `true` }), I(t ? `In your bag` : `Add to your bag`)],
                }),
              ],
            }),
          }),
        }),
      ],
    });
  }
  function __PickTable({ picks: e, owned: t, onAdd: n }) {
    let [r, i] = (0, y.useState)(-1);
    return (0, R.jsx)(`div`, {
      className: `pl`,
      role: `list`,
      "aria-label": I(`Product ideas`),
      children: e.map((e, a) =>
        (0, R.jsx)(
          __PickRow,
          { pick: e, owned: t(e), open: r === a, onToggle: () => (i(r === a ? -1 : a), __thump()), onAdd: n },
          `${e.brand}-${e.name}`,
        ),
      ),
    });
  }
""")

p("r56-istek-alan", """"why","fit","match"} then [[/picks]]""", """"why","fit","match","texture","buyFor":[],"skipFor":[],"rating","lovedFor":[],"dislikedFor":[]} then [[/picks]]""")

p("r56-istek-aciklama", """shown in a comparison table. Do not describe""", """shown in a comparison table; texture is one of "gel", "serum", "light_cream", "rich_cream", "foam", "liquid", or "none" for makeup, sticks, sprays and anything you are not sure of; buyFor: up to 2 short reasons this person in particular would want it; skipFor: 1 or 2 short, honest reasons they might not want it; rating: 1.0-5.0 with one decimal, only if you know the product well, otherwise 0; lovedFor and dislikedFor: 1 or 2 short recurring reasons each from widely published reviews, or [] if unsure. Do not describe""")

p("r56-oku", """                  how:
                    typeof t.how == `string` && t.how.trim()
                      ? t.how.trim()
                      : void 0,
""", """                  how:
                    typeof t.how == `string` && t.how.trim()
                      ? t.how.trim()
                      : void 0,
                  texture: Xf(t.texture).slice(0, 20) || void 0,
                  buyFor: Zf(t.buyFor, 2),
                  skipFor: Zf(t.skipFor, 2),
                  rating: Math.max(0, Math.min(5, Math.round((Number(t.rating) || 0) * 10) / 10)),
                  lovedFor: Zf(t.lovedFor, 2),
                  dislikedFor: Zf(t.dislikedFor, 2),
""")

p("r56-sakla", """      shade: Y(e.shade, 80) || void 0,
      how: tl(e.how, J.modelShort) || void 0,
""", """      shade: Y(e.shade, 80) || void 0,
      how: tl(e.how, J.modelShort) || void 0,
      texture: Y(e.texture, 20) || void 0,
      skin: Array.isArray(e.skin) ? jd(e.skin, 5, 20) : void 0,
      buyFor: jd(e.buyFor, 2, 160),
      skipFor: jd(e.skipFor, 2, 160),
      rating: nl(e.rating, 0, 5, 0),
      lovedFor: jd(e.lovedFor, 2, 160),
      dislikedFor: jd(e.dislikedFor, 2, 160),
""")

p("r56-foto-spf", """          return { e, n, ok: (!b || t.includes(b)) && w.length > 0 && n / w.length >= 0.6 };""", """          // SPF'li sürüm ayrı üründür: adda yoksa fotoğrafı da alınmaz
          let r = /\\b(uv|spf ?\\d*)\\b/;
          return { e, n, ok: (!b || t.includes(b)) && w.length > 0 && n / w.length >= 0.6 && (!r.test(t) || r.test(__pimgNorm(p.name))) };""")

# Neden alma satırı için ürünün uyduğu cilt tipleri karta taşınır
p("r56-cilt", """          why: e.why,
          shade: i ? `${i} (${h})` : h,""", """          why: e.why,
          skin: e.skin,
          shade: i ? `${i} (${h})` : h,""")
p("r56-aqua", """    { brand: `Glossier`, name: `Perfecting Skin Tint`,""", """    { brand: `Dr. Althea`, name: `Aqua Marine Watery Cream`, kind: `Moisturizer`, category: `Skincare`, tier: `Mid-range`, skin: [`Oily`, `Combination`, `Normal`], why: `Water-based and airy; it sinks in without a greasy feel.` },
    { brand: `Glossier`, name: `Perfecting Skin Tint`,""")

# Marka adı ve logolar yalnızca ürünü tanıtmak için
p("r56-marka", """                                            `To show product photos, Adorn looks up the brand and name of products in your bag on Open Beauty Facts. Photos: Open Beauty Facts contributors, CC BY-SA.`,
                                          ),
""", """                                            `To show product photos, Adorn looks up the brand and name of products in your bag on Open Beauty Facts. Photos: Open Beauty Facts contributors, CC BY-SA.`,
                                          ),
                                          ` `,
                                          I(
                                            `Brand names, logos and packaging belong to their owners and are shown only to identify the product. Adorn isn’t affiliated with these brands.`,
                                          ),
""")

# Önerilen ürünlerin beyaz zeminli ambalaj fotoğrafları (dev/urun-foto.json, icons/urun/): öneri
# listesindeki adlar katalogdakinden farklı olabildiği için adıyla doğrudan eşlenir
p("r56-urun-foto", """      for (let e of __pcatAll()) e.img && (__pcatKey[e.key] = e.img);
""", """      for (let e of __pcatAll()) e.img && (__pcatKey[e.key] = e.img);
      for (let [e, t] of """ + _json.dumps(list(_urun.items()), ensure_ascii=False, separators=(",", ":")) + """) {
        let n = e.indexOf(`|`);
        __pcatKey[__pimgNorm(e.slice(0, n)) + `|` + __pimgNorm(e.slice(n + 1))] = t;
      }
""")
