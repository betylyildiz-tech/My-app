# Kırkıncı tur: taranan ürün için puan yerine kişiye uyum özeti.
# - Tarama notu kısaldı: "Bu ürün bana uygun mu?" (10 üzerinden puan istenmez).
# - Ürün kartı (Jl): yüzde halkası, yıldız puanı ve 0-100 çubukları kalktı. Yerine:
#   "Sana uygunluğu" (Sana uygun / Kısmen uygun / Pek uygun değil etiketi + 2-3 cümlelik özet),
#   "Neden almalısın" / "Neden almamalısın" (kişiye özel), ardından "Diğer kullanıcılar ne diyor"
#   (memnuniyet dağılımı, sevilen ve sevilmeyen yönler) ve öne çıkan içerikler.
#   Kaynak: app-idea-studio adorn-latest dalındaki product-review.tsx / live-assistant.ts [[review]] yapısı.
# - Model şemasına fit, buyFor, skipFor eklendi; metinde puan vermemesi söylendi.
# - Demo modda tarama, kartın nasıl göründüğünü gösteren örnek bir ürün kartı getirir.
# Geri almak için patches.py'deki patches40 exec satırı çıkarılıp yeniden derlenir.

p("r40-jl-vars", """  function Jl({ review: e, owned: t, onAdd: n }) {
    return (0, R.jsxs)(`article`, {""", """  function Jl({ review: e, owned: t, onAdd: n }) {
    // 40: kişiye özel almak / almamak nedenleri (eski kayıtlarda skipIf tek madde olur)
    let __buy = e.buyFor ?? [],
      __skip = e.skipFor?.length ? e.skipFor : e.skipIf ? [e.skipIf] : [];
    return (0, R.jsxs)(`article`, {""")

p("r40-jl-top", """        (0, R.jsxs)(`div`, {
          className: `review-top`,
          children: [
            e.match !== void 0 && (0, R.jsx)(Kl, { value: e.match }),
            (0, R.jsxs)(`div`, {
              className: `review-top-side`,
              children: [
                e.rating > 0 &&
                  (0, R.jsxs)(`div`, {
                    className: `review-score`,
                    children: [
                      (0, R.jsx)(`strong`, { children: e.rating.toFixed(1) }),
                      (0, R.jsx)(Gl, { value: e.rating }),
                    ],
                  }),
                e.matchBreakdown &&
                  e.matchBreakdown.length > 0 &&
                  (0, R.jsx)(`ul`, {
                    className: `match-bars`,
                    "aria-label": I(`Why it suits you`),
                    children: e.matchBreakdown.map((e) =>
                      (0, R.jsxs)(
                        `li`,
                        {
                          children: [
                            (0, R.jsx)(`span`, { children: e.label }),
                            (0, R.jsx)(`i`, {
                              children: (0, R.jsx)(`b`, {
                                style: { width: `${e.score}%` },
                              }),
                            }),
                            (0, R.jsx)(`em`, { children: e.score }),
                          ],
                        },
                        e.label,
                      ),
                    ),
                  }),
              ],
            }),
          ],
        }),
        (0, R.jsxs)(`div`, {
          className: `review-sat`,""", """        // 40: puan yerine kişiye uyum özeti
        (0, R.jsxs)(`section`, {
          className: `review-verdict`,
          children: [
            (0, R.jsxs)(`h4`, {
              children: [
                I(`How it suits you`),
                e.match !== void 0 &&
                  (0, R.jsx)(`span`, {
                    className: `review-pill ${e.match >= 75 ? `is-high` : e.match >= 50 ? `is-mid` : `is-low`}`,
                    children: I(e.match >= 75 ? `Suits you` : e.match >= 50 ? `Partly suits you` : `Not a great fit`),
                  }),
              ],
            }),
            (e.fit || e.forYou) && (0, R.jsx)(`p`, { children: e.fit || e.forYou }),
          ],
        }),
        (__buy.length > 0 || __skip.length > 0) &&
          (0, R.jsxs)(`div`, {
            className: `review-why review-decide`,
            children: [
              __buy.length > 0 &&
                (0, R.jsxs)(`div`, {
                  children: [
                    (0, R.jsxs)(`h4`, { children: [(0, R.jsx)(ko, { "aria-hidden": `true` }), I(`Why buy it`)] }),
                    (0, R.jsx)(`ul`, {
                      children: __buy.map((x) => (0, R.jsxs)(`li`, { children: [(0, R.jsx)(xo, { "aria-hidden": `true` }), x] }, x)),
                    }),
                  ],
                }),
              __skip.length > 0 &&
                (0, R.jsxs)(`div`, {
                  children: [
                    (0, R.jsxs)(`h4`, { children: [(0, R.jsx)(Oo, { "aria-hidden": `true` }), I(`Why skip it`)] }),
                    (0, R.jsx)(`ul`, {
                      children: __skip.map((x) => (0, R.jsxs)(`li`, { children: [(0, R.jsx)(vo, { "aria-hidden": `true` }), x] }, x)),
                    }),
                  ],
                }),
            ],
          }),
        (0, R.jsx)(`h4`, { className: `review-others`, children: I(`What other users say`) }),
        (0, R.jsxs)(`div`, {
          className: `review-sat`,""")

p("r40-jl-fit", """        (e.forYou || e.skipIf) &&
          (0, R.jsxs)(`div`, {
            className: `review-fit`,
            children: [
              e.forYou &&
                (0, R.jsxs)(`p`, {
                  children: [
                    (0, R.jsx)(`b`, { children: I(`For you`) }),
                    e.forYou,
                  ],
                }),
              e.skipIf &&
                (0, R.jsxs)(`p`, {
                  children: [
                    (0, R.jsx)(`b`, { children: I(`Skip if`) }),
                    e.skipIf,
                  ],
                }),
            ],
          }),
""", """        // 40: "For you / Skip if" artık üstteki uyum özetinde
""")

p("r40-parse", """          skipIf: Xf(e.skipIf),
          confidence: l,""", """          skipIf: Xf(e.skipIf),
          fit: Xf(e.fit).slice(0, 480),
          buyFor: Zf(e.buyFor, 3),
          skipFor: Zf(e.skipFor, 3),
          confidence: l,""")

p("r40-store", """      skipIf: tl(e.skipIf, J.modelShort),""", """      skipIf: tl(e.skipIf, J.modelShort),
      fit: tl(e.fit, 480),
      buyFor: jd(e.buyFor, 3, 160),
      skipFor: jd(e.skipFor, 3, 160),""")

p("r40-schema", """"forYou","skipIf","confidence"}""", """"forYou","skipIf","fit","buyFor":[],"skipFor":[],"confidence"}""")

p("r40-prompt", """skipIf: who should avoid it.""", """skipIf: who should avoid it. fit: two or three plain sentences summarising how well this product suits this person and why, tied to their profile (skin type and sensitivity, tone, hair, budget, Something special); no numbers, scores or ratings. buyFor: up to 3 short reasons this person in particular would want it. skipFor: up to 3 short, honest reasons this person might not want it. Never give a score out of 10 or a percentage in your text; the card shows how it suits them in words.""")

p("r40-photo", """(match for them, breakdown, key ingredients, rating, what reviewers love and dislike)""", """(how it suits them, why they should or should not buy it, key ingredients, what other users love and dislike)""")

p("r40-note", """I(`Is this product right for me? Rate it out of 10 and tell me why.`);
                            ln && rt ? bn(t, n) : __photoSample(t, n);""", """I(`Is this product right for me?`);
                            ln && rt ? bn(t, n) : __photoSample(t, n, !0);""")

p("r40-sample-sig", """    function __photoSample(__file, __note) {""", """    function __photoSample(__file, __note, __scan) {""")

p("r40-sample", """      Xe((n) => [...n, { role: `user`, text: e || I(`What do you think of this?`), image: t }]);""", """      Xe((n) => [...n, { role: `user`, text: e || I(`What do you think of this?`), image: t }]);
      // 40: demoda tarama, ürün kartının nasıl göründüğünü örnek bir ürünle gösterir
      if (__scan) {
        window.setTimeout(() => {
          Xe((e) => [
            ...e,
            {
              role: `assistant`,
              text: `I can’t see photos here yet, so this is a sample of how a product check looks. With the live connection, Adorn reads the product in your photo and weighs it against your profile.`,
              review: {
                brand: `CeraVe`,
                name: `Moisturising Cream`,
                kind: I(`Moisturiser`),
                category: `Skincare`,
                match: 70,
                fit: I(`A rich, fragrance-free cream with ceramides. A good fit if your skin is dry or easily irritated; it may feel heavy if your skin is oily or you wear it under makeup.`),
                buyFor: [I(`Fragrance-free and gentle on sensitive skin`), I(`Ceramides support a weak skin barrier`), I(`A large tub at a budget price`)],
                skipFor: [I(`Can feel heavy on oily skin`), I(`Thick texture under makeup`)],
                ingredients: [
                  { name: I(`Ceramides`), why: I(`barrier repair`) },
                  { name: I(`Hyaluronic acid`), why: I(`holds moisture`) },
                ],
                rating: 0,
                loved: 78,
                mixed: 14,
                disliked: 8,
                lovedFor: [I(`Calms dry, tight skin`), I(`No scent`), I(`Lasts a long time`)],
                dislikedFor: [I(`Greasy feel for some`), I(`Tub is less hygienic than a pump`)],
                forYou: ``,
                skipIf: ``,
                confidence: `medium`,
              },
              local: !0,
              sample: !0,
            },
          ]),
            Kt(!1),
            __thump();
        }, 420);
        return;
      }""")

