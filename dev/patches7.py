# Yedinci tur: sohbet cevapları kısa başlar. Önce kısa bir giriş, rakamlar (ürün
# incelemesi) ve ürün uygunluk çizelgesi görünür; uzun açıklama, ritüel adımları,
# yüz haritası ve ayrıntılı ürün kartları "+" düğmesinin arkasındadır.
# Canlı Claude cevapları [[more]] … [[/more]] bloğuyla, örnek cevaplar ld() içinde bölünür.
# patches.py içinden exec ile çalışır.

# ---------------------------------------------------------------- Balon: giriş + çizelge, gerisi artı arkasında
p("reply-more-layout", """                                            e.routineId !== void 0 &&
                                              (() => {
                                                let t = Uc(e.routineId, Xt),
                                                  n = e.steps ?? t.steps;
                                                return (0, R.jsxs)(`div`, {
                                                  className: `routine-preview`,
                                                  children: [
                                                    (0, R.jsx)(`h3`, {
                                                      children: I(t.title),
                                                    }),
                                                    (0, R.jsx)(Wl, {
                                                      steps: n,
                                                    }),
                                                    (0, R.jsx)(q, {
                                                      variant: `ghost`,
                                                      className: `text-action mt-3`,
                                                      onClick: () => {
                                                        e.routineId &&
                                                          an(e.routineId);
                                                      },
                                                      children:
                                                        I(`Open ritual`),
                                                    }),
                                                  ],
                                                });
                                              })(),
                                            e.review &&
                                              !e.pending &&
                                              (0, R.jsx)(Jl, {
                                                review: e.review,
                                                owned: On({
                                                  brand: e.review.brand,
                                                  name: e.review.name,
                                                  kind: ``,
                                                  category: ``,
                                                  why: ``,
                                                }),
                                                onAdd: () => {
                                                  let t = e.review;
                                                  Mn({
                                                    brand: t.brand,
                                                    name: t.name,
                                                    kind: t.kind,
                                                    category: t.category,
                                                    why: t.forYou,
                                                  });
                                                },
                                              }),
                                            e.faceZone &&
                                              !e.pending &&
                                              (0, R.jsxs)(`div`, {
                                                className: `face-reply`,
                                                children: [
                                                  (0, R.jsx)(Pf, {
                                                    map: be ?? yd(`Oval`),
                                                    zone: e.faceZone,
                                                    compact: !0,
                                                    title: I(
                                                      be
                                                        ? `Your face`
                                                        : `An oval face`,
                                                    ),
                                                  }),
                                                  !be &&
                                                    (0, R.jsx)(`button`, {
                                                      type: `button`,
                                                      className: `text-action face-reply-cta`,
                                                      onClick: () =>
                                                        rn(`mirror`),
                                                      children: I(
                                                        `Show this on my own face shape`,
                                                      ),
                                                    }),
                                                ],
                                              }),
                                            e.picks &&
                                              e.picks.length > 0 &&
                                              !e.pending &&
                                              (0, R.jsx)(Ul, {
                                                picks: e.picks,
                                                owned: On,
                                                onAdd: Mn,
                                              }),
""", """                                            e.review &&
                                              !e.pending &&
                                              (0, R.jsx)(Jl, {
                                                review: e.review,
                                                owned: On({
                                                  brand: e.review.brand,
                                                  name: e.review.name,
                                                  kind: ``,
                                                  category: ``,
                                                  why: ``,
                                                }),
                                                onAdd: () => {
                                                  let t = e.review;
                                                  Mn({
                                                    brand: t.brand,
                                                    name: t.name,
                                                    kind: t.kind,
                                                    category: t.category,
                                                    why: t.forYou,
                                                  });
                                                },
                                              }),
                                            e.picks &&
                                              e.picks.length > 0 &&
                                              !e.pending &&
                                              (0, R.jsx)(__PickTable, {
                                                picks: e.picks,
                                                owned: On,
                                                onAdd: Mn,
                                              }),
                                            !e.pending &&
                                              (0, R.jsx)(__More, {
                                                text: e.more,
                                                local: e.local,
                                                children: [
                                            e.routineId !== void 0 &&
                                              (() => {
                                                let t = Uc(e.routineId, Xt),
                                                  n = e.steps ?? t.steps;
                                                return (0, R.jsxs)(`div`, {
                                                  className: `routine-preview`,
                                                  children: [
                                                    (0, R.jsx)(`h3`, {
                                                      children: I(t.title),
                                                    }),
                                                    (0, R.jsx)(Wl, {
                                                      steps: n,
                                                    }),
                                                    (0, R.jsx)(q, {
                                                      variant: `ghost`,
                                                      className: `text-action mt-3`,
                                                      onClick: () => {
                                                        e.routineId &&
                                                          an(e.routineId);
                                                      },
                                                      children:
                                                        I(`Open ritual`),
                                                    }),
                                                  ],
                                                });
                                              })(),
                                            e.faceZone &&
                                              !e.pending &&
                                              (0, R.jsxs)(`div`, {
                                                className: `face-reply`,
                                                children: [
                                                  (0, R.jsx)(Pf, {
                                                    map: be ?? yd(`Oval`),
                                                    zone: e.faceZone,
                                                    compact: !0,
                                                    title: I(
                                                      be
                                                        ? `Your face`
                                                        : `An oval face`,
                                                    ),
                                                  }),
                                                  !be &&
                                                    (0, R.jsx)(`button`, {
                                                      type: `button`,
                                                      className: `text-action face-reply-cta`,
                                                      onClick: () =>
                                                        rn(`mirror`),
                                                      children: I(
                                                        `Show this on my own face shape`,
                                                      ),
                                                    }),
                                                ],
                                              }),
                                            e.picks &&
                                              e.picks.length > 0 &&
                                              !e.pending &&
                                              (0, R.jsx)(Ul, {
                                                picks: e.picks,
                                                owned: On,
                                                onAdd: Mn,
                                              }),
                                                ],
                                              }),
""")

# ---------------------------------------------------------------- Ürün çizelgesi ve "+" ile açılan uzun cevap
p("pick-table", """  function Ul({ picks: e, owned: t, onAdd: n }) {""", """  // Ürünün bu profile uygunluğu 0-100. Claude "match" verir; yoksa 1-5 "fit" ölçeği çevrilir.
  function __pickMatch(e) {
    return typeof e.match == `number`
      ? Math.round(Math.max(0, Math.min(100, e.match)))
      : e.fit
        ? e.fit * 20 - 4
        : void 0;
  }
  // Kısa çizelge: ürün, tür ve fiyat düzeyi, uygunluk çubuğu ve yüzdesi, çantaya ekle.
  function __PickTable({ picks: e, owned: t, onAdd: n }) {
    return (0, R.jsxs)(`div`, {
      className: `pick-table`,
      role: `table`,
      "aria-label": I(`Product fit`),
      children: [
        (0, R.jsxs)(`div`, {
          className: `pick-table-head`,
          role: `row`,
          children: [
            (0, R.jsx)(`span`, { role: `columnheader`, children: I(`Product`) }),
            (0, R.jsx)(`span`, {
              role: `columnheader`,
              children: I(`Fit for you`),
            }),
          ],
        }),
        ...e.map((e) => {
          let r = t(e),
            i = __pickMatch(e),
            a = [e.kind && I(e.kind), e.tier && I(e.tier)]
              .filter(Boolean)
              .join(`, `);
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
                  className: `pick-row-fit`,
                  role: `cell`,
                  children:
                    i === void 0
                      ? (0, R.jsx)(`em`, { children: `–` })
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
  // "+" düğmesi: uzun açıklama ve ayrıntılar yalnızca istenince açılır.
  function __More({ text: e, local: t, children: n }) {
    let [r, i] = (0, y.useState)(!1),
      a = (0, y.useId)(),
      o = (Array.isArray(n) ? n : [n]).filter(Boolean);
    return !e && !o.length
      ? null
      : (0, R.jsxs)(`div`, {
          className: `reply-more ${r ? `is-open` : ``}`,
          children: [
            (0, R.jsxs)(`button`, {
              type: `button`,
              className: `reply-more-toggle`,
              "aria-expanded": r,
              "aria-controls": a,
              onClick: () => {
                i(!r), __thump();
              },
              children: [
                (0, R.jsx)(`span`, {
                  className: `reply-more-plus`,
                  "aria-hidden": `true`,
                }),
                I(r ? `Show less` : `Read the full answer`),
              ],
            }),
            r &&
              (0, R.jsxs)(`div`, {
                id: a,
                className: `reply-more-body`,
                children: [
                  e &&
                    (0, R.jsx)(`div`, {
                      className: `assistant-text reply-more-text`,
                      children: t ? I(e) : e,
                    }),
                  ...o,
                ],
              }),
          ],
        });
  }
  function Ul({ picks: e, owned: t, onAdd: n }) {""")

# ---------------------------------------------------------------- Canlı cevap: [[more]] bloğunu ayır
p("parse-more", """      a = $f(e),
      o = Qf(e);
    return {
      text: r,""", """      a = $f(e),
      o = Qf(e),
      __m = e.match(
        /\\[\\[more\\]\\]([\\s\\S]*?)(?:\\[\\[\\/more\\]\\]|\\[\\[(?:picks|review|routine)|$)/i,
      ),
      __mt = __m?.[1]?.trim() ?? ``;
    return {
      text: r,
      ...(__mt ? { more: __mt } : {}),""")

p("gn-more", """          text: n.text || `…`,
          routineId: n.routineId,""", """          text: n.text || `…`,
          more: n.more,
          routineId: n.routineId,""")

p("fallback-more", """      mn(e, {
        text: i.text,
        routineId: i.routineId,""", """      mn(e, {
        text: i.text,
        more: i.more,
        routineId: i.routineId,""")

p("sample-more", """              role: `assistant`,
              text: n.text,
              routineId: n.routineId,""", """              role: `assistant`,
              text: n.text,
              more: n.more,
              routineId: n.routineId,""")

# Sohbet geçmişinde Claude kendi uzun açıklamasını da görsün.
p("history-more", """      let t = Ye.filter((e) => e.text.trim() && !e.pending).map((e) => ({
          role: e.role,
          content: e.text,
        })),""", """      let t = Ye.filter((e) => e.text.trim() && !e.pending).map((e) => ({
          role: e.role,
          content: e.more ? `${e.text}\\n\\n${e.more}` : e.text,
        })),""")

# Kayıtlı sohbetlerde uzun metin de saklanır.
p("persist-more", """    let a = tl(e.note, J.modelShort);
    if ((a && (r.note = a), Array.isArray(e.picks))) {""", """    let __m = tl(e.more, J.modelText);
    __m && (r.more = __m);
    let a = tl(e.note, J.modelShort);
    if ((a && (r.note = a), Array.isArray(e.picks))) {""")

p("persist-match", """      fit: r,
      shade: Y(e.shade, 80) || void 0,""", """      fit: r,
      match:
        e.match === void 0 ? void 0 : Math.round(nl(e.match, 0, 100, 70)),
      shade: Y(e.shade, 80) || void 0,""")

p("parse-match", """                  fit: n,
                  shade:
                    typeof t.shade == `string` && t.shade.trim()""", """                  fit: n,
                  match:
                    typeof t.match == `number` && Number.isFinite(t.match)
                      ? Math.round(Math.max(0, Math.min(100, t.match)))
                      : void 0,
                  shade:
                    typeof t.shade == `string` && t.shade.trim()""")

# Sesli okuma uzun metni de okur; uzun metni olan cevap "kısa balon" sayılmaz.
p("read-aloud-more", """Ro(e.text, zt.voiceStyle)""", """Ro(e.more ? `${e.text}\\n${e.more}` : e.text, zt.voiceStyle)""")
p("short-more", """${!e.pending && e.routineId === void 0 && gp(e.text) ? `is-short` : ``}""", """${!e.pending && e.routineId === void 0 && !e.more && !e.picks?.length && gp(e.text) ? `is-short` : ``}""")

# ---------------------------------------------------------------- Claude'a cevap yapısı
p("prompt-format", """- Format for a phone: a one-line answer first, then up to 5 short lines or numbered steps. Plain text, no markdown headings or bold. Usually under 150 words.""", """- Structure every reply in two parts, plain text, no markdown headings or bold:
  1. A short chat opener: one or two warm sentences (under 35 words) that give the direct answer. The app shows only this, the numbers and the product table at first.
  2. Then, on a new line, [[more]] followed by the full explanation, then [[/more]]. Make it medium to long (about 120-250 words) and only what is useful: why it suits them, how and where to apply it, the order of steps, technique and timing, what to avoid. Use short paragraphs or numbered steps separated by line breaks. Do not repeat the opener. The person opens it with a "+" button.
  Skip [[more]] only for greetings, thanks and questions that truly need one line.""")
p("prompt-picks-match", """{"brand","name","kind","category","tier","shade","how","why","fit"} then [[/picks]].""", """{"brand","name","kind","category","tier","shade","how","why","fit","match"} then [[/picks]].""")
p("prompt-picks-match2", """fit is your 1-5 estimate of how well it suits this profile. Keep the text brief about them, since they are shown as cards.""", """fit is your 1-5 estimate of how well it suits this profile; match is the same estimate as a whole number 0-100, shown in a comparison table. Do not describe the picks one by one in the opener, since they are shown as a table and cards.""")
p("prompt-review-short", """When a review is included, keep your text to one or two sentences: the card shows the numbers, diagrams and details.""", """When a review is included, keep the opener to one or two sentences (the card shows the numbers, diagrams and details) and put anything else in [[more]].""")

# ---------------------------------------------------------------- Örnek cevaplar: kısa giriş + uzun açıklama
p("sample-match", """    for (let { e } of d) {
      if (f.has(e.kind)) continue;""", """    for (let { e, score: __s } of d) {
      if (f.has(e.kind)) continue;""")
p("sample-match2", """          how: qu[e.kind],
        }),
        p.length >= r)""", """          how: qu[e.kind],
          // Örnek uygunluk: eşleştirme puanından türetilir, sıraya göre hafifçe azalır.
          match: Math.round(Math.max(58, Math.min(96, 82 + __s * 3 - p.length * 4))),
        }),
        p.length >= r)""")
p("sample-split", """      l.push(I(`What would you like to adjust?`)),
      { text: l.join(` `), routineId: o.id, steps: s, time: c, picks: m }
    );""", """      l.push(I(`What would you like to adjust?`)),
      (() => {
        // İlk cümle (ve ürün varsa çizelgeye geçiş) giriş olur; gerisi "+" arkasında.
        let e = m.length ? l.findIndex((e) => e === I(`A few ideas that suit your budget:`) || e === I(`A few well-loved ideas, if you want something new:`)) : -1,
          t = [l[0], ...(e > 0 ? [l[e]] : [])],
          n = l.filter((n, r) => r > 0 && r !== e),
          r = __sampleWhy[o.area] ?? __sampleWhy.Skincare;
        return {
          text: t.join(` `),
          more: [I(r), n.slice(0, -1).join(` `), n[n.length - 1]]
            .filter(Boolean)
            .join(`\\n\\n`),
          routineId: o.id,
          steps: s,
          time: c,
          picks: m,
        };
      })()
    );""")
p("sample-why", """  function ld(e) {
    let { text: t, profile: n, products: r, preferences: i } = e,""", """  // Örnek cevapların uzun açıklaması: her alan için neden ve nasıl.
  var __sampleWhy = {
    Skincare: `Why this order: cleanser clears the way so everything after it sits on clean skin. Serums are thin and concentrated, so they go on first, and moisturiser then seals that water in. In the morning SPF always comes last, because it has to sit on top to do its job. Use about two finger lengths of sunscreen for face and neck, and reapply if you spend long outdoors.`,
    "Makeup Prep": `Why this order: makeup sits best on skin that is clean, hydrated and settled. Give your moisturiser two or three minutes before primer, otherwise the layers can pill. Use primer only where you need it: a smoothing one on pores around the nose, a gripping one where makeup tends to fade. Less product here means a base that looks like skin and lasts longer.`,
    Makeup: `How to keep it fresh: build the base thin and add coverage only where you want it, tapping concealer in with a fingertip or damp sponge rather than wiping. Blush goes on the apples of the cheeks, blended up towards the temples, so the face looks lifted. Brows and lashes frame the eyes in seconds, and a lip colour close to your natural tone keeps the look easy for daytime.`,
    "Post-Makeup": `Why two steps: an oil or balm dissolves makeup and sunscreen, then a gentle cleanser removes what is left without stripping your skin. Massage for about a minute, rinse with lukewarm water and pat dry. Apply evening products to slightly damp skin and finish with moisturiser so your skin can recover overnight. Skip scrubs on nights when your skin feels tight.`,
    Haircare: `How to treat it kindly: detangle from the ends upwards so knots slide out instead of snapping. Shampoo is for the scalp, where oil builds up; conditioner goes on mid-lengths and ends, where hair is oldest and driest. Rinse with cooler water to smooth the surface, and always use heat protection before a dryer or straightener, even on low heat.`,
  };
  function ld(e) {
    let { text: t, profile: n, products: r, preferences: i } = e,""")
