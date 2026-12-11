# Dokuzuncu tur: derin profil, "Bilmiyorum" mini testleri, tarama ışık rehberi, kredi dengesi,
# "Ürün ekle" klavye düzeltmesi. Tasarım (renk, logo, yerleşim) aynı kalır.
# - Profil: cilt endişeleri, saç teli kalınlığı, saç derisi, saç işlemleri, göz ve dudak
#   hassasiyeti. Her analiz kartının altında "Bilmiyorum" → yumuşakça açılan mesaj → kartın
#   içinde birkaç soruluk mini test → sonuç profile yazılır. Tüm alanlar asistanın profil
#   bağlamına (Bc) olduğu gibi girer.
# - Cilt taraması: kameranın altında yarı saydam ışık rehberi bandı.
# - Krediler: Glow-up 2, reklam 4, seri paylaşımı ödülsüz; yerine günlük giriş ödülü 2.
# - Ürün ekle: vaul'un klavye yeniden boyutlandırması kapatıldı; çekmece klavyenin üstüne
#   yalnızca GPU ile (translate) kayar, odak açılış animasyonundan sonra verilir.
# patches.py içinden exec ile çalışır.

# ---------------------------------------------------------------- Profil: yeni alanlar
p("r9-profile-keys", """      "Skin type": ``,
      "Sensitive skin": ``,""", """      "Skin type": ``,
      "Sensitive skin": ``,
      "Skin concerns": ``,""")
p("r9-profile-keys-hair", """      "Hair color": ``,
      "Eye color": ``,""", """      "Hair color": ``,
      "Hair thickness": ``,
      "Scalp": ``,
      "Hair treatment": ``,
      "Eye color": ``,""")
p("r9-profile-keys-mk", """      "Makeup experience": ``,
      Goals: ``,""", """      "Makeup experience": ``,
      "Eye and lip sensitivity": ``,
      Goals: ``,""")

p("r9-options", """    Nc = [`New to makeup`, `Comfortable`, `Confident`, `Professional`],""",
  """    Nc = [`New to makeup`, `Comfortable`, `Confident`, `Professional`],
    __optConcerns = [
      `Acne & breakouts`,
      `Dark spots`,
      `Visible pores`,
      `Dryness & flaking`,
      `Redness`,
      `Fine lines`,
    ],
    __optThick = [`Fine`, `Medium`, `Thick`],
    __optScalp = [`Gets oily quickly`, `Normal`, `Dry or flaky`],
    __optTreat = [`Coloured`, `Bleached or highlighted`, `Heat damaged`, `Natural`],
    __optSens = [
      `Sensitive eyes`,
      `Contact lenses`,
      `Sensitive lips`,
      `Cosmetic allergy`,
      `No known sensitivity`,
    ],""")

# ---------------------------------------------------------------- Bilmiyorum: mini testler
# Tek seçimli alanlarda en çok çıkan cevap kazanır (eşitlikte ilk verilen).
# Çok seçimli alanlarda (m) "Evet" denen her şey eklenir; hiçbiri yoksa m[alan] yazılır.
p("r9-unsure", """  function Tl({
    draft: e,""", """  var __yn = (e, t) => [
      [`Yes`, { [e]: t }],
      [`No`, {}],
    ],
    __QZ = {
      undertone: {
        q: [
          [
            `Look at the veins on your inner wrist in daylight. They look…`,
            [
              [`Blue or purple`, { Undertone: `Cool` }],
              [`Green`, { Undertone: `Warm` }],
              [`A mix of blue and green`, { Undertone: `Neutral` }],
              [`Green, with a grey-green cast to my skin`, { Undertone: `Olive` }],
            ],
          ],
          [
            `Which jewellery flatters your skin more?`,
            [
              [`Silver`, { Undertone: `Cool` }],
              [`Gold`, { Undertone: `Warm` }],
              [`Both look good`, { Undertone: `Neutral` }],
            ],
          ],
          [
            `Next to plain white fabric, your skin looks…`,
            [
              [`Pink or rosy`, { Undertone: `Cool` }],
              [`Golden or peachy`, { Undertone: `Warm` }],
              [`Slightly grey or green`, { Undertone: `Olive` }],
              [`Nothing stands out`, { Undertone: `Neutral` }],
            ],
          ],
        ],
      },
      skin: {
        q: [
          [
            `Wash with a mild cleanser and wait an hour without products. Your skin feels…`,
            [
              [`Tight, rough or flaky`, { "Skin type": `Dry` }],
              [`Shiny all over`, { "Skin type": `Oily` }],
              [`Shiny only on the forehead, nose and chin`, { "Skin type": `Combination` }],
              [`Comfortable, neither tight nor shiny`, { "Skin type": `Normal` }],
            ],
          ],
          [
            `By midday your face usually looks…`,
            [
              [`Dull, or it feels tight`, { "Skin type": `Dry` }],
              [`Shiny all over`, { "Skin type": `Oily` }],
              [`Shiny in the T-zone`, { "Skin type": `Combination` }],
              [`About the same as in the morning`, { "Skin type": `Normal` }],
            ],
          ],
          [
            `Do new products often sting, itch or make you red?`,
            [
              [`Yes`, { "Sensitive skin": `Yes` }],
              [`No`, { "Sensitive skin": `` }],
            ],
          ],
        ],
      },
      concerns: {
        m: { "Skin concerns": `` },
        scan: !0,
        q: [
          [`Do you get breakouts more than once a month?`, __yn(`Skin concerns`, `Acne & breakouts`)],
          [`Do marks stay behind after blemishes or sun?`, __yn(`Skin concerns`, `Dark spots`)],
          [`Are your pores easy to see from arm’s length?`, __yn(`Skin concerns`, `Visible pores`)],
          [`Does your skin feel tight or flake in places?`, __yn(`Skin concerns`, `Dryness & flaking`)],
          [`Does your skin turn red or flush easily?`, __yn(`Skin concerns`, `Redness`)],
          [`Do lines stay when your face is relaxed?`, __yn(`Skin concerns`, `Fine lines`)],
        ],
      },
      hair: {
        q: [
          [
            `Roll a single hair between your fingers. You…`,
            [
              [`Barely feel it`, { "Hair thickness": `Fine` }],
              [`Feel it a little`, { "Hair thickness": `Medium` }],
              [`Clearly feel it, like a thread`, { "Hair thickness": `Thick` }],
            ],
          ],
          [
            `Let your hair air-dry with no product. It dries…`,
            [
              [`Flat and straight`, { "Hair type": `Straight` }],
              [`In loose S-shaped waves`, { "Hair type": `Wavy` }],
              [`In defined curls`, { "Hair type": `Curly` }],
              [`In tight coils or zig-zags`, { "Hair type": `Coily` }],
            ],
          ],
        ],
      },
      scalp: {
        m: { "Hair treatment": `Natural` },
        q: [
          [
            `When do your roots start to look greasy after washing?`,
            [
              [`Within a day`, { Scalp: `Gets oily quickly` }],
              [`After two or three days`, { Scalp: `Normal` }],
              [`Rarely, but my scalp feels dry, itchy or flaky`, { Scalp: `Dry or flaky` }],
            ],
          ],
          [`Has your hair been coloured or tinted in the past year?`, __yn(`Hair treatment`, `Coloured`)],
          [`Has it been bleached, lightened or highlighted?`, __yn(`Hair treatment`, `Bleached or highlighted`)],
          [
            `Do you straighten or curl it with heat most days, or do the ends snap and split?`,
            __yn(`Hair treatment`, `Heat damaged`),
          ],
        ],
      },
      finish: {
        q: [
          [
            `By midday your makeup…`,
            [
              [`Gets shiny or slides`, { "Preferred finish": `Matte` }],
              [`Looks flat or settles into lines`, { "Preferred finish": `Dewy` }],
              [`Mostly stays as it was`, { "Preferred finish": `Satin` }],
            ],
          ],
          [
            `In photos, which skin do you like best?`,
            [
              [`Velvety, no shine`, { "Preferred finish": `Matte` }],
              [`Soft, natural glow`, { "Preferred finish": `Satin` }],
              [`Fresh, glassy glow`, { "Preferred finish": `Dewy` }],
            ],
          ],
        ],
      },
      sens: {
        m: { "Eye and lip sensitivity": `No known sensitivity` },
        q: [
          [
            `Do your eyes water, itch or turn red with mascara or eyeliner?`,
            __yn(`Eye and lip sensitivity`, `Sensitive eyes`),
          ],
          [`Do you wear contact lenses?`, __yn(`Eye and lip sensitivity`, `Contact lenses`)],
          [
            `Do your lips sting, peel or swell with some lipsticks or balms?`,
            __yn(`Eye and lip sensitivity`, `Sensitive lips`),
          ],
          [
            `Has a product ever given you a rash, hives or swelling?`,
            __yn(`Eye and lip sensitivity`, `Cosmetic allergy`),
          ],
        ],
      },
    };
  function __qzResult(e, t) {
    let n = {},
      r = {};
    for (let a of t)
      for (let [k, v] of Object.entries(a)) (r[k] ||= []).includes(v) || r[k].push(v);
    for (let [k, v] of Object.entries(e.m || {})) n[k] = (r[k] || []).join(`, `) || v;
    for (let k of Object.keys(r)) {
      if (e.m && k in e.m) continue;
      let c = {},
        best = ``,
        top = -1;
      for (let a of t)
        k in a && ((c[a[k]] = (c[a[k]] || 0) + 1), c[a[k]] > top && ((top = c[a[k]]), (best = a[k])));
      n[k] = best;
    }
    return n;
  }
  function __Unsure({ quiz: e, onApply: t }) {
    let n = __QZ[e],
      [r, i] = (0, y.useState)(0),
      [a, o] = (0, y.useState)([]),
      [s, c] = (0, y.useState)(null),
      l = a.length,
      u = n.q[l],
      d = (e) => {
        to(`tap`);
        let r = [...a, e];
        if (r.length >= n.q.length) {
          let e = __qzResult(n, r);
          c(e), t(e), i(3), to(`success`);
        }
        o(r);
      },
      f = () => {
        o([]), c(null), i(2);
      },
      p = s
        ? Object.entries(s).flatMap(([e, t]) =>
            e === `Sensitive skin`
              ? t
                ? [`Sensitive`]
                : []
              : t
                ? t.split(`, `)
                : [],
          )
        : [];
    return (0, R.jsxs)(`div`, {
      className: `unsure ${r ? `is-open` : ``}`,
      children: [
        r < 2 &&
          (0, R.jsxs)(`button`, {
            type: `button`,
            className: `unsure-btn`,
            "aria-expanded": r === 1,
            onClick: () => {
              to(`tap`), i(r ? 0 : 1);
            },
            children: [
              (0, R.jsx)(`span`, { className: `unsure-q`, "aria-hidden": `true`, children: `?` }),
              I(`I don’t know`),
            ],
          }),
        (0, R.jsx)(`div`, {
          className: `unsure-panel`,
          "aria-hidden": !r,
          children: (0, R.jsx)(`div`, {
            className: `unsure-inner`,
            children:
              r === 1
                ? (0, R.jsxs)(`div`, {
                    className: `unsure-card`,
                    children: [
                      (0, R.jsx)(`p`, {
                        className: `unsure-msg`,
                        role: `status`,
                        children: I(`No problem, let’s take a quick test!`),
                      }),
                      (0, R.jsx)(`small`, {
                        children: I(`{n} quick questions. Your answers fill this in for you.`, {
                          n: n.q.length,
                        }),
                      }),
                      (0, R.jsx)(q, {
                        type: `button`,
                        size: `sm`,
                        className: `unsure-start`,
                        tabIndex: r ? 0 : -1,
                        onClick: f,
                        children: I(`Start the test`),
                      }),
                    ],
                  })
                : r === 2 && u
                  ? (0, R.jsxs)(
                      `div`,
                      {
                        className: `unsure-card unsure-step`,
                        children: [
                          (0, R.jsxs)(`div`, {
                            className: `unsure-progress`,
                            "aria-hidden": `true`,
                            children: n.q.map((e, t) =>
                              (0, R.jsx)(`i`, { className: t <= l ? `is-on` : `` }, t),
                            ),
                          }),
                          (0, R.jsx)(`span`, {
                            className: `unsure-count`,
                            children: I(`Question {n} of {m}`, { n: l + 1, m: n.q.length }),
                          }),
                          (0, R.jsx)(`strong`, { children: I(u[0]) }),
                          (0, R.jsx)(`div`, {
                            className: `unsure-answers ${u[1].length === 2 ? `is-pair` : ``}`,
                            children: u[1].map(([e, t]) =>
                              (0, R.jsx)(
                                `button`,
                                {
                                  type: `button`,
                                  className: `unsure-answer`,
                                  onClick: () => d(t),
                                  children: I(e),
                                },
                                e,
                              ),
                            ),
                          }),
                          (0, R.jsx)(`button`, {
                            type: `button`,
                            className: `unsure-link`,
                            onClick: () => {
                              l ? o(a.slice(0, -1)) : i(1);
                            },
                            children: I(`Back`),
                          }),
                        ],
                      },
                      l,
                    )
                  : r === 3
                    ? (0, R.jsxs)(`div`, {
                        className: `unsure-card unsure-step`,
                        children: [
                          (0, R.jsx)(`span`, {
                            className: `unsure-count`,
                            children: I(`Your result`),
                          }),
                          p.length
                            ? (0, R.jsx)(`div`, {
                                className: `unsure-result`,
                                children: p.map((e) =>
                                  (0, R.jsx)(`span`, { className: `chip is-picked`, children: I(e) }, e),
                                ),
                              })
                            : (0, R.jsx)(`strong`, { children: I(`Nothing stood out`) }),
                          (0, R.jsx)(`small`, {
                            children: I(`Added to your profile. Tap Save profile to keep it.`),
                          }),
                          (0, R.jsxs)(`div`, {
                            className: `unsure-actions`,
                            children: [
                              n.scan &&
                                (0, R.jsx)(q, {
                                  type: `button`,
                                  size: `sm`,
                                  onClick: () =>
                                    window.dispatchEvent(new CustomEvent(`adorn:facescan`)),
                                  children: I(`Scan your skin`),
                                }),
                              (0, R.jsx)(`button`, {
                                type: `button`,
                                className: `unsure-link`,
                                onClick: f,
                                children: I(`Retake the test`),
                              }),
                              (0, R.jsx)(`button`, {
                                type: `button`,
                                className: `unsure-link`,
                                onClick: () => i(0),
                                children: I(`Done`),
                              }),
                            ],
                          }),
                        ],
                      })
                    : null,
          }),
        }),
      ],
    });
  }
  function __Multi({ label: e, options: t, value: n, none: r, onChange: i }) {
    let a = (n || ``).split(`, `).filter(Boolean);
    return (0, R.jsx)(`div`, {
      className: `chip-row`,
      role: `group`,
      "aria-label": e,
      children: t.map((e) => {
        let t = a.includes(e);
        return (0, R.jsx)(
          `button`,
          {
            type: `button`,
            "aria-pressed": t,
            className: `chip ${t ? `is-picked` : ``}`,
            onClick: () =>
              i(
                (t
                  ? a.filter((t) => t !== e)
                  : e === r
                    ? [e]
                    : [...a.filter((e) => e !== r), e]
                ).join(`, `),
              ),
            children: I(e),
          },
          e,
        );
      }),
    });
  }
  function __Sub({ children: e }) {
    return (0, R.jsx)(`span`, { className: `profile-sub`, children: e });
  }
  function Tl({
    draft: e,""")

# Ten rengi kartı: alt ton testi
p("r9-tone-unsure", """            (0, R.jsx)(Cl, {
              label: I(`Undertone`),
              options: Tc,
              value: e.Undertone ?? ``,
              onPick: s(`Undertone`),
            }),
          ],
        }),""", """            (0, R.jsx)(Cl, {
              label: I(`Undertone`),
              options: Tc,
              value: e.Undertone ?? ``,
              onPick: s(`Undertone`),
            }),
            (0, R.jsx)(__Unsure, { quiz: `undertone`, onApply: (n) => t({ ...e, ...n }) }),
          ],
        }),""")

# Cilt tipi kartı: test + yeni "Cilt endişeleri" kartı
p("r9-skin-type-open", """        (0, R.jsx)(wl, {
          title: I(`Skin type`),
          value:
            [e[`Skin type`], e[`Sensitive skin`] ? `sensitive` : ``]
              .filter(Boolean)
              .join(`, `) || void 0,
          children: (0, R.jsxs)(`div`, {
            className: `chip-line`,""", """        (0, R.jsxs)(wl, {
          title: I(`Skin type`),
          value:
            [e[`Skin type`], e[`Sensitive skin`] ? `sensitive` : ``]
              .filter(Boolean)
              .join(`, `) || void 0,
          children: [(0, R.jsxs)(`div`, {
            className: `chip-line`,""")
p("r9-skin-type-close", """                children: I(`Sensitive`),
              }),
            ],
          }),
        }),""", """                children: I(`Sensitive`),
              }),
            ],
          }),
          (0, R.jsx)(__Unsure, { quiz: `skin`, onApply: (n) => t({ ...e, ...n }) })],
        }),
        (0, R.jsxs)(wl, {
          title: I(`Skin concerns`),
          value: e[`Skin concerns`]
            ? I(`{n} selected`, { n: e[`Skin concerns`].split(`, `).length })
            : void 0,
          children: [
            (0, R.jsx)(__Multi, {
              label: I(`Skin concerns`),
              options: __optConcerns,
              value: e[`Skin concerns`],
              onChange: s(`Skin concerns`),
            }),
            (0, R.jsx)(__Unsure, { quiz: `concerns`, onApply: (n) => t({ ...e, ...n }) }),
          ],
        }),""")

# Saç kartı: tel kalınlığı + test; yeni "Saç derisi ve işlemler" kartı
p("r9-hair", """            [e[`Hair type`], e[`Hair color`]].filter(Boolean).join(`, `) ||
            void 0,
          children: [
            (0, R.jsx)(Cl, {
              label: I(`Hair type`),
              options: kc,
              value: e[`Hair type`] ?? ``,
              onPick: s(`Hair type`),
            }),
            (0, R.jsx)(bl, {
              label: I(`Hair colour`),
              stops: xl,
              value: e[`Hair color`] ?? ``,
              onChange: s(`Hair color`),
            }),
          ],
        }),""", """            [e[`Hair type`], e[`Hair thickness`], e[`Hair color`]]
              .filter(Boolean)
              .map((e) => I(e))
              .join(`, `) || void 0,
          children: [
            (0, R.jsx)(__Sub, { children: I(`Texture`) }),
            (0, R.jsx)(Cl, {
              label: I(`Hair type`),
              options: kc,
              value: e[`Hair type`] ?? ``,
              onPick: s(`Hair type`),
            }),
            (0, R.jsx)(__Sub, { children: I(`Strand thickness`) }),
            (0, R.jsx)(Cl, {
              label: I(`Strand thickness`),
              options: __optThick,
              value: e[`Hair thickness`] ?? ``,
              onPick: s(`Hair thickness`),
            }),
            (0, R.jsx)(__Sub, { children: I(`Hair colour`) }),
            (0, R.jsx)(bl, {
              label: I(`Hair colour`),
              stops: xl,
              value: e[`Hair color`] ?? ``,
              onChange: s(`Hair color`),
            }),
            (0, R.jsx)(__Unsure, { quiz: `hair`, onApply: (n) => t({ ...e, ...n }) }),
          ],
        }),
        (0, R.jsxs)(wl, {
          title: I(`Scalp and treatments`),
          value:
            [e.Scalp, e[`Hair treatment`]]
              .filter(Boolean)
              .flatMap((e) => e.split(`, `))
              .map((e) => I(e))
              .join(`, `) || void 0,
          children: [
            (0, R.jsx)(__Sub, { children: I(`Scalp`) }),
            (0, R.jsx)(Cl, {
              label: I(`Scalp`),
              options: __optScalp,
              value: e.Scalp ?? ``,
              onPick: s(`Scalp`),
            }),
            (0, R.jsx)(__Sub, { children: I(`Treatments`) }),
            (0, R.jsx)(__Multi, {
              label: I(`Treatments`),
              options: __optTreat,
              none: `Natural`,
              value: e[`Hair treatment`],
              onChange: s(`Hair treatment`),
            }),
            (0, R.jsx)(__Unsure, { quiz: `scalp`, onApply: (n) => t({ ...e, ...n }) }),
          ],
        }),""")

# Makyaj kartı: bitiş testi; yeni "Göz ve dudak" kartı
p("r9-makeup", """            (0, R.jsx)(Cl, {
              label: I(`Makeup experience`),
              options: Nc,
              value: e[`Makeup experience`] ?? ``,
              onPick: s(`Makeup experience`),
            }),
          ],
        }),""", """            (0, R.jsx)(Cl, {
              label: I(`Makeup experience`),
              options: Nc,
              value: e[`Makeup experience`] ?? ``,
              onPick: s(`Makeup experience`),
            }),
            (0, R.jsx)(__Unsure, { quiz: `finish`, onApply: (n) => t({ ...e, ...n }) }),
          ],
        }),
        (0, R.jsxs)(wl, {
          title: I(`Eyes and lips`),
          value: e[`Eye and lip sensitivity`]
            ? e[`Eye and lip sensitivity`] === `No known sensitivity`
              ? I(`No known sensitivity`)
              : I(`{n} selected`, { n: e[`Eye and lip sensitivity`].split(`, `).length })
            : void 0,
          children: [
            (0, R.jsx)(`p`, {
              className: `profile-hint`,
              children: I(`Sensitivities and allergies help Adorn avoid products that could irritate.`),
            }),
            (0, R.jsx)(__Multi, {
              label: I(`Eyes and lips`),
              options: __optSens,
              none: `No known sensitivity`,
              value: e[`Eye and lip sensitivity`],
              onChange: s(`Eye and lip sensitivity`),
            }),
            (0, R.jsx)(__Unsure, { quiz: `sens`, onApply: (n) => t({ ...e, ...n }) }),
          ],
        }),""")

# Asistan bağlamı: yeni alanları nasıl kullanacağını bir cümleyle anlat
p("r9-ai-context", """      `Beauty profile (only what the person chose to share):`,""",
  """      `Beauty profile (only what the person chose to share; use skin concerns, scalp, hair treatments and eye or lip sensitivities to choose ingredients and textures and to avoid known irritants):`,""")

# ---------------------------------------------------------------- Cilt taraması: ışık rehberi bandı
p("r9-scan-band", """              : (0, R.jsxs)(R.Fragment, {
                  children: [
                    (0, R.jsx)(`p`, {
                      className: `face-scan-hint`,
                      children:
                        i === `fallback`
                          ? I(`The camera isn't available here. Choose a photo instead.`)
                          : i === `sending`
                            ? I(`Looking closely…`)
                            : I(`Face the camera in soft, even light.`),
                    }),""", """              : (0, R.jsxs)(R.Fragment, {
                  children: [
                    i === `fallback` || i === `sending`
                      ? (0, R.jsx)(`p`, {
                          className: `face-scan-hint`,
                          children:
                            i === `fallback`
                              ? I(`The camera isn't available here. Choose a photo instead.`)
                              : I(`Looking closely…`),
                        })
                      : (0, R.jsxs)(`div`, {
                          className: `face-scan-band`,
                          role: `note`,
                          children: [
                            (0, R.jsx)(`span`, {
                              className: `face-scan-band-icon`,
                              "aria-hidden": `true`,
                              dangerouslySetInnerHTML: {
                                __html: `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"><circle cx="12" cy="12" r="4"/><path d="M12 2.5v2M12 19.5v2M2.5 12h2M19.5 12h2M5.3 5.3l1.4 1.4M17.3 17.3l1.4 1.4M5.3 18.7l1.4-1.4M17.3 6.7l1.4-1.4"/></svg>`,
                              },
                            }),
                            (0, R.jsx)(`p`, {
                              children: I(
                                `So your assistant can analyse you better, show your face in daylight or white light.`,
                              ),
                            }),
                          ],
                        }),""")

# ---------------------------------------------------------------- Krediler: yeni denge
p("r9-credit-tasks", """        {
          id: `share`,
          title: I(`Share your streak`),
          sub: n ? I(`Once a day`) : I(`Start a glow-up first`),
          amt: 5,
          cap: 1,
          ok: !!n,
          act: () => {
            r(), i();
          },
          btn: I(`Share`),
        },""", """        {
          id: `checkin`,
          title: I(`Daily check-in`),
          sub: (f.checkin || 0) >= 1 ? I(`Come back tomorrow`) : I(`Claim once a day`),
          amt: 2,
          cap: 1,
          ok: !0,
          act: () => __earn(`checkin`, 2),
          btn: I(`Claim`),
        },""")
p("r9-credit-ad", """          amt: 6,
          cap: 3,""", """          amt: 4,
          cap: 3,""")
p("r9-credit-ad-collect", """                        __earn(`ad`, 6), s(`main`);
                      },
                      children: [I(`Collect`), ` +6 `, (0, R.jsx)(__Coin, { size: 15 })],""",
  """                        __earn(`ad`, 4), s(`main`);
                      },
                      children: [I(`Collect`), ` +4 `, (0, R.jsx)(__Coin, { size: 15 })],""")
p("r9-credit-glow", """          amt: 5,
          cap: 1,
          ok: _,
          act: () => __earn(`glow`, 5),""", """          amt: 2,
          cap: 1,
          ok: _,
          act: () => __earn(`glow`, 2),""")
# Seri paylaşımı artık kredi vermez (paylaşım kartı yine açılır)
p("r9-share-noreward", """                  onShared: () => {
                    let e = __crGet();
                    (e.tasks?.share ?? 0) < 1 && __earn(`share`, 5);
                  },""", """                  onShared: () => {},""")

# ---------------------------------------------------------------- Ürün ekle: klavye
# Kök neden: vaul'un "repositionInputs" işleyicisi her visualViewport yeniden boyutlanmasında
# çekmecenin height/bottom değerlerini yeniden yazıyor ve >60 px'lik her değişimde "klavye
# açık" bayrağını tersine çeviriyordu. iOS klavye animasyonunda birden çok resize geldiği için
# bayrak yanlış konumda kalıyor, çekmece ekranın tepesine fırlıyor; her yazışta 30 px'lik
# bulanık cam yüzey yeniden boyanıp takılıyordu. Bu işleyici kapatıldı; yerine klavye yüksekliği
# rAF ile tek değişkene (--kb) yazılır ve çekmece yalnızca "translate" ile (GPU) kayar.
p("r9-drawer-root", """              (0, R.jsx)(lt.Root, {
                open: z !== null && z !== `glow`,""", """              (0, R.jsx)(lt.Root, {
                ...(st ? { repositionInputs: !1 } : {}),
                open: z !== null && z !== `glow`,""")
p("r9-kb-hook", """    let lt = st ? Sa : Vr,""", """    let __kbScroll = () =>
      requestAnimationFrame(() => {
        let e = document.querySelector(`.dialog-content.is-drawer`);
        e && e.querySelector(`.product-adder`) && e.scrollTo({ top: e.scrollHeight });
      });
    (0, y.useEffect)(() => {
      let e = window.visualViewport;
      if (!e) return;
      let t = document.documentElement,
        n = 0,
        r = -1,
        i = () => {
          n = 0;
          let i = Math.max(0, Math.round(window.innerHeight - e.height - e.offsetTop));
          i < 80 && (i = 0);
          if (i === r) return;
          (r = i),
            t.style.setProperty(`--kb`, `${i}px`),
            t.style.setProperty(`--vvh`, `${Math.round(e.height)}px`),
            t.classList.toggle(`kb-open`, i > 0),
            i > 0 && __kbScroll();
        },
        a = () => {
          n || (n = requestAnimationFrame(i));
        };
      return (
        e.addEventListener(`resize`, a),
        e.addEventListener(`scroll`, a),
        i(),
        () => {
          e.removeEventListener(`resize`, a),
            e.removeEventListener(`scroll`, a),
            n && cancelAnimationFrame(n),
            t.classList.remove(`kb-open`);
        }
      );
    }, []);
    let lt = st ? Sa : Vr,""")
# Odak, çekmece açılış animasyonu bittikten sonra (kaydırmadan) verilir
p("r9-adder-focus", """            (0, R.jsx)(`input`, {
              ref: _,
              autoFocus: !0,
              "aria-label": I(`Product`),""", """            (0, R.jsx)(`input`, {
              ref: (e) => {
                (_.current = e),
                  e &&
                    !e.__f &&
                    ((e.__f = 1),
                    window.setTimeout(
                      () => {
                        e.isConnected &&
                          document.activeElement !== e &&
                          e.focus({ preventScroll: !0 });
                      },
                      window.matchMedia(`(max-width: 700px)`).matches ? 520 : 0,
                    ));
              },
              enterKeyHint: `done`,
              "aria-label": I(`Product`),""")

# Ürün eklendikten sonra çubuk klavyenin üstünde kalsın (liste üstte büyür)
p("r9-adder-after-add", """        } finally {
          f(!1), _.current?.focus();
        }""", """        } finally {
          f(!1),
            _.current?.focus({ preventScroll: !0 }),
            document.documentElement.classList.contains(`kb-open`) &&
              requestAnimationFrame(() => {
                let e = _.current?.closest(`.dialog-content`);
                e && e.scrollTo({ top: e.scrollHeight });
              });
        }""")
