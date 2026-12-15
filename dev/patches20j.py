# 20. tur (j) — üçüncü test turunda kalan sorunların düzeltmeleri. patches.py içinden exec ile çalışır.
# Alan: örnek cevaplar ve ürün önerisi mantığı.
# - Örnek cevabın uzun gövdesi ("Read the full answer") soruya göre: sorulan ürün türü için ayrı
#   açıklama; vitiligo kapatma ve kenar saç / örgü soruları için doğrudan cevap.
# - Profil hedefi etkinlik / akşam ise makyaj sorusu eksiksiz hazırlanma rutinine gider; o rutinde
#   belirli bir makyaj türü sorulduysa ürün kartları yalnızca o kategoriden gelir.
# - Lens / hassas göz paragrafı yalnızca göz ürünü sorularında; ten ve göz rengi cümleleri ilgili sorularda.
# - "Cosmetic allergy": kokusuz / alerji testli ürünler öne, tek cümlelik not. "Sensitive lips":
#   balm dokulu dudak ürünleri öne, uzun süre kalan mat likit ruj geri, tek cümlelik not.
# - Tek başına "shadow" (ve dillerdeki karşılıkları, Türkçe "far") far olarak tanınır.
# - Açılış cümlesi soruya göre birkaç varyanttan seçilir, art arda aynısı gelmez; tamamlayıcı ürünler
#   sorulan türle ilişkili türlerden seçilir, eşitlikte soru bazlı küçük bir sapma ile hep aynı ürün gelmez.
# - "What should I buy next?": çantaya bakan giriş, rutin kartı yok; temel eksikler öne.
# - Birden çok bütçe seçiliyse liste en ucuz ve en pahalı uçtan en az birer ürün içerir.
# - Örnek / yedek cevaplar (ve onlara ait kullanıcı mesajı) canlı isteğin geçmişine girmez.
# - Ürün satırında bütçe etiketi cümle içi biçimde (küçük harf / dile özel "inline:" anahtarı).

# ---------------------------------------------------------------- katalog: alerji ve hassas dudak
p("r20j-catalog", """  // Hassas göz / kontakt lens: profilde ya da soruda.
  function __sensEyes(t, a) {""", r"""  // 20j: kozmetik alerjisi ve hassas dudak için ürünler (gerçek, yaygın ürünler) ve işaretler.
  $u.push(
    { brand: `Clinique`, name: `Even Better Clinical Serum Foundation SPF 20`, kind: `Foundation`, category: `Makeup`, tier: `Premium`, finish: `Satin`, why: `Allergy-tested and fragrance-free, with a light serum feel and a wide shade range.` },
    { brand: `Almay`, name: `Skin Perfecting Comfort Matte Foundation`, kind: `Foundation`, category: `Makeup`, tier: `Budget-friendly`, finish: `Matte`, why: `Hypoallergenic and fragrance-free, made with sensitive skin in mind.` },
    { brand: `Clinique`, name: `Chubby Stick Moisturizing Lip Colour Balm`, kind: `Lipstick`, category: `Makeup`, tier: `Premium`, why: `A creamy, balm-like lip colour, allergy-tested and fragrance-free.` },
  );
  // af: kokusuz / alerji testli; softLip: dudakta yumuşak; dryLip: dudağı kurutabilen uzun süreli mat
  for (let e of $u)
    (e.eyeSafe || /Toleriane|Cicalfate|CeraVe|Niacinamide 10%|Moisture Surge|Sensibio|Take The Day Off|Even Better|Almay|Chubby Stick/.test(`${e.brand} ${e.name}`)) && (e.af = !0),
      /Butter Gloss|Chubby Stick/.test(e.name) && (e.softLip = !0),
      /SuperStay Matte Ink/.test(e.name) && (e.dryLip = !0);
  // Hassas göz / kontakt lens: profilde ya da soruda.
  function __sensEyes(t, a) {""")

# ---------------------------------------------------------------- "shadow" ve Türkçe "far"
p("r20j-kind-shadow", r"""    Eyeshadow: /eye ?shadow|smok(e)?y|far renk|""",
  r"""    Eyeshadow: /eye ?shadow|\bshadows?\b|lid colou?r|\bschatten|\bfards?\b(?! à joues)|skugga|luomivär|シャドウ|シャドー|smok(e)?y|far renk|""")
p("r20j-asked-tr", """  function __askedKinds(e) {
    return Object.keys(__kindKw).filter((t) => __kindKw[t].test(e));
  }""", r"""  function __askedKinds(e) {
    let t = Object.keys(__kindKw).filter((t) => __kindKw[t].test(e));
    // 20j: Türkçe "far" (İngilizce "so far" ile karışmasın diye yalnızca Türkçe bağlamda)
    (O === `tr` || /[çğışöü]/.test(e)) &&
      /(^|[^a-zçğıöşü])far(ı|lar|ları|ın)?([^a-zçğıöşü]|$)/.test(e) &&
      !t.includes(`Eyeshadow`) &&
      t.push(`Eyeshadow`);
    return t;
  }""")
p("r20j-kw-makeup-shadow", """|make-?up|eye ?shadow|eye ?liner|""", r"""|make-?up|eye ?shadow|\bshadows?\b|lid colou?r|eye ?liner|""")

# ---------------------------------------------------------------- ed(): puanlama
p("r20j-ed-vars", """      ak = __askedKinds(a),""", """      ak = [...new Set([...__askedKinds(a), ...(x.kinds ?? [])])],""")
p("r20j-ed-vars2", """      __se = __sensEyes(t, a),
""", """      __se = __sensEyes(t, a),
      // 20j: kozmetik alerjisi / hassas dudak, sorulan türle ilişkili türler
      __sv = String(t[`Eye and lip sensitivity`] ?? ``),
      __al = /Cosmetic allergy/.test(__sv),
      __sl = /Sensitive lips/.test(__sv),
      __rk = ak.flatMap((e) => __relKinds[e] ?? []),
""")
p("r20j-ed-score", """          ok.has(e.kind.toLowerCase()) && (t -= 2),
""", """          ok.has(e.kind.toLowerCase()) && (t -= 2),
          __al && (t += e.af ? 3 : -1),
          __sl && e.softLip && (t += 3),
          __sl && e.dryLip && (t -= 4),
          __rk.includes(e.kind) && !ak.includes(e.kind) && (t += 2),
          x.buy && __essK.includes(e.kind) && (t += 3),
          // çantadaki ürünlerin alanı öne (cilt bakımı çantasına önce cilt bakımı)
          x.buy && (x.ownedCats ?? []).includes(e.category) && (t += 3),
          // eşitlikte hep aynı makyaj ürünü gelmesin: soruya bağlı küçük sapma (cilt bakımında katalog sırası kalır)
          e.category === `Makeup` && (t += (__hash(a + e.name) % 10) / 25),
""")
p("r20j-ed-loop", """    d.sort((e, t) => t.score - e.score);
    for (let { e, score: __s, over: __o } of d) {
      if (f.has(e.kind)) continue;
      f.add(e.kind);
      let n = Xu(e.kind, t),
        i = n ? Zu[`${e.brand} ${e.name}`]?.[n] : void 0,
        h = n && (e.kind === `Foundation` || e.kind === `Concealer` ? n : I(n));
      if (
        (p.push({""", """    d.sort((e, t) => t.score - e.score);
    // 20j: kart nesnesi ayrı işlevde; karışık bütçe değişiminde de kullanılır.
    let __pk = (e, __s, __o, __n) => {
      let n = Xu(e.kind, t),
        i = n ? Zu[`${e.brand} ${e.name}`]?.[n] : void 0,
        h = n && (e.kind === `Foundation` || e.kind === `Concealer` ? n : I(n));
      return {""")
p("r20j-ed-loop2", """          match: np
            ? void 0
            : Math.round(Math.max(58, Math.min(96, 82 + __s * 3 - p.length * 4))),
          ...(np ? { noProfile: !0 } : {}),
          ...(__o ? { over: !0, overBy: __o } : {}),
        }),
        p.length >= r)
      )
        break;
    }
    return p;
  }""", """          match: np
            ? void 0
            : Math.round(Math.max(58, Math.min(96, 82 + __s * 3 - __n * 4))),
          ...(np ? { noProfile: !0 } : {}),
          ...(__o ? { over: !0, overBy: __o } : {}),
        };
    };
    for (let { e, score: __s, over: __o } of d) {
      if (f.has(e.kind)) continue;
      f.add(e.kind);
      if ((p.push(__pk(e, __s, __o, p.length)), p.length >= r)) break;
    }
    // 20j: birden çok bütçe seçiliyse en pahalı ve en ucuz uçtan en az birer ürün.
    if (B.size > 1 && p.length > 1)
      for (let q of [Math.max(...B), Math.min(...B)]) {
        if (p.some((e) => Qu.indexOf(e.tier) === q)) continue;
        let c = d.find(({ e, over: o }) => !o && Qu.indexOf(e.tier) === q && !p.some((t) => t.kind === e.kind));
        if (!c) continue;
        let ix = -1;
        for (let i = p.length - 1; i >= 0; i--)
          if (!ak.includes(p[i].kind) && p.filter((e) => e.tier === p[i].tier).length > 1) {
            ix = i;
            break;
          }
        ix >= 0 && (p[ix] = __pk(c.e, c.score, c.over, ix));
      }
    return p;
  }""")

# ---------------------------------------------------------------- yardımcılar ve metinler
p("r20j-helpers", """  function ld(e) {
    let { text: t, profile: n, products: r, preferences: i } = e,""", r"""  // 20j: sorulan türle ilişkili türler (tamamlayıcı kartlar) ve "ne almalıyım" için temel eksikler.
  var __relKinds = {
      Blush: [`Highlighter`, `Tinted moisturizer`, `Lip gloss`],
      Lipstick: [`Lip gloss`, `Blush`, `Concealer`],
      "Lip gloss": [`Lipstick`, `Blush`, `Highlighter`],
      Foundation: [`Concealer`, `Setting powder`, `Primer`],
      "Tinted moisturizer": [`Concealer`, `Blush`, `Setting powder`],
      Concealer: [`Foundation`, `Setting powder`, `Tinted moisturizer`],
      Mascara: [`Eyeliner`, `Eyeshadow`],
      Eyeshadow: [`Eyeliner`, `Mascara`, `Primer`],
      Eyeliner: [`Mascara`, `Eyeshadow`],
      Highlighter: [`Blush`, `Setting powder`, `Tinted moisturizer`],
      "Setting powder": [`Foundation`, `Concealer`, `Primer`],
      Primer: [`Foundation`, `Setting powder`],
      Moisturizer: [`Sunscreen`, `Cleanser`, `Serum`],
      Cleanser: [`Moisturizer`, `Serum`, `Sunscreen`],
      Sunscreen: [`Moisturizer`, `Cleanser`],
    },
    __essK = [`Cleanser`, `Moisturizer`, `Sunscreen`, `Serum`];
  function __hash(e) {
    let t = 7;
    for (let n of String(e ?? ``)) t = (t * 31 + n.charCodeAt(0)) >>> 0;
    return t;
  }
  // 20j: açılış cümlesi soruya göre değişir, art arda aynısı gelmez.
  var __ops = [
      `Let's make a little space for you. Here's a starting point for {title}, about {time}.`,
      `Here's a simple plan: {title}, about {time}.`,
      `Good question. The routine that fits best is {title}, about {time}.`,
      `Let's keep it easy: {title}, about {time}.`,
    ],
    __opLast = -1;
  function __opPick(e) {
    let t = __hash(e) % __ops.length;
    return t === __opLast && (t = (t + 1) % __ops.length), (__opLast = t), __ops[t];
  }
  // 20j: "ne almalıyım" girişi çantaya bakar.
  function __bagIntro(e) {
    let t = [...new Set(e.map((e) => e.kind).filter(Boolean))].slice(0, 3).map((e) => __lc(I(e)));
    return t.length
      ? I(`Your bag already has {items}, so here’s what would round it out.`, { items: __list(t) })
      : I(`Your beauty bag is empty for now, so here are a few good first buys.`);
  }
  // 20j: etkinlik rutininde belirli bir tür sorulduysa kartlar o türün kategorisinden.
  var __kwRoutineQ = /get.ready|routine|ritual|step.by.step|rutin|hazırlan|adım adım|routin|rotina|рутин|ритуал|روتين|流程|ルーティン|루틴|rutiini/;
  function __catsFor(o, k, q) {
    let c = Jc(o);
    if (o.id !== `get-ready` || __kwRoutineQ.test(q)) return c;
    let s = [...new Set($u.filter((e) => k.includes(e.kind)).map((e) => e.category))].filter((e) => c.includes(e));
    return s.length ? s : c.includes(`Makeup`) && !__kwSkin.test(q) && !__kwPrep.test(q) ? [`Makeup`] : c;
  }
  // 20j: özel konular (vitiligo, kenar saç / örgü) ve sorulan türe göre uzun gövde.
  var __kwVit = /vitili|витилиг|البهاق|白癜风|白斑|백반/,
    __kwEdges = /\bedges?\b|baby ?hairs?|braid|\blocs\b|cornrow|\bwigs?\b|kenar saç|bebek saç|örgü|babyhaare|zöpfe|trenzas|tresses|nattes|trecce|treccine|tranças|косич|ضفائر|辫|編み込み|ベビーヘア|땋은|잔머리|palmik|flätor/,
    __tipVit = `Whether to cover vitiligo is entirely your choice; many people wear their patches proudly. If you’d like to even things out, match foundation to your deeper tone, tap a matching concealer only onto the lighter patches in thin layers, and set with a little powder. Lighter patches burn easily, so wear SPF on them every day.`,
    __moreVit = `Step by step: moisturise, then apply foundation in your deeper shade everywhere except the patches. With a small brush, tap concealer or the same foundation onto each light patch and soften only the edges. Press powder on top. For a stronger, longer-lasting cover, look for a waterproof camouflage concealer, and remove it gently with a cleansing balm at night.`,
    __tipEdges = `To keep your edges and braids out of the way, smooth your edges first, then tie a satin scarf or wide headband over your hairline and braids before you start. Keep base and powder a few millimetres from the hairline, and wipe off anything that strays with a damp cotton bud.`,
    __moreEdges = `Afterwards: take the scarf off and lay your edges again if needed. Foundation and powder can build up in braids and at the hairline, so cleanse your scalp and hairline gently on wash day, and avoid pulling the same edges tight for long.`,
    __whyBuy = `How I chose: I left out what’s already in your bag and kept to your budget. Add one new product at a time, so you can tell what suits your skin.`,
    __kindMore = {
      Foundation: `Finding your match: swatch two or three shades on the jaw and check them in daylight; the right one disappears into your skin. A damp sponge gives the most natural finish, a brush more coverage. If it looks dry by midday, moisturise more or try a satin formula.`,
      "Tinted moisturizer": `Choosing one: a sheer tint suits skin that is already fairly even; a CC cream adds a little more coverage and colour correction. Match it to your neck, not your hand, and keep your sunscreen underneath even if it has SPF.`,
      Concealer: `Making it disappear: dot a little where you need it, wait a few seconds for it to warm, then tap just the edges with a fingertip or damp sponge. Under the eyes, keep it to the inner corner and set with a tiny amount of powder so it doesn’t crease.`,
      Blush: `Placing blush: smile, put it on the highest part of the cheeks and blend up towards the temples. Cream blush goes on before powder, powder blush after. Start with one dot or one light tap; adding is easier than taking away.`,
      Lipstick: `Choosing a lip shade: one or two steps deeper than your natural lips is the easiest everyday choice; go richer for the evening. Warm undertones suit coral, brick and warm red; cool undertones suit berry, plum and blue-red. Blot and add a second layer so it lasts.`,
      Mascara: `Getting the most from it: curl lashes before mascara, never after. Hold the wand upright for the small lashes in the inner and outer corners, and replace mascara every three months, or sooner if it smells or flakes.`,
      Eyeshadow: `Building an eye look: a light shade over the whole lid, a mid tone in the crease with a fluffy brush, and a deeper shade in the outer corner. Blend the edges until there is no hard line, then repeat the deeper shade softly along the lower lashes.`,
      Eyeliner: `Drawing liner: rest your elbow on the table, look down into the mirror and draw short strokes close to the lashes, then join them. A pencil smudged with a small brush is the most forgiving; for a wing, follow the line of your lower lashes upwards.`,
      Highlighter: `Choosing the shade: pearl and champagne flatter fair skin, gold suits medium and olive skin, and bronze or copper glows on deep skin. Cream and liquid highlighters look the most skin-like; powder lasts longer on oily skin.`,
      "Setting powder": `Choosing a powder: translucent powder suits fair skin, but on medium and deep skin a tinted one keeps the base from looking grey. Loose powder sets best; a pressed compact is easier for touch-ups during the day. Skip dry areas.`,
    };
  function ld(e) {
    let { text: t, profile: n, products: r, preferences: i } = e,""")

# ---------------------------------------------------------------- ld(): konu, hedef, giriş
p("r20j-ld-vars", """      __ak = __askedKinds(__lo),
      __tp = [];""", r"""      __ak = __askedKinds(__lo),
      __tp = [],
      __vit = __kwVit.test(__lo),
      __edg = __kwEdges.test(__lo),
      __bq =
        a.trim().toLowerCase() === String(dl[O]?.[`starter.4`] ?? ul[`starter.4`]).trim().toLowerCase() ||
        a.trim().toLowerCase() === I(ul[`starter.4`]).trim().toLowerCase() ||
        /buy next|what (should|could) i (buy|get|try)|what('s| is) missing|sırada ne|ne almalıyım|ne alayım|was soll ich als nächstes kaufen|qué (debería|puedo) comprar|que (dois|devo|devrais)[- ]je acheter|cosa (dovrei|posso) comprare|o que (devo|posso) comprar|что (мне )?купить|ماذا أشتري|接下来.*买|次に何を買|다음에 뭘 사|mitä (minun )?pitäisi ostaa|vad ska jag köpa/.test(a.toLowerCase());""")
p("r20j-ld-goal", """    __okRoutine(o) || (o = /hair|scalp|frizz|curl|saç|sac\\b/i.test(a) ? Hc[5] : Hc[0]);
""", r"""    __okRoutine(o) || (o = /hair|scalp|frizz|curl|saç|sac\b/i.test(a) ? Hc[5] : Hc[0]);
    // 20j: profil hedefi etkinlik / akşam görünümü ise günlük olmayan makyaj sorusu tam hazırlık rutinine gider.
    {
      let e = String(n[`Personal goal`] ?? ``).toLowerCase();
      o.id === `everyday-makeup` &&
        !/every ?day|daily|quick|simple|natural|school|office|\bwork\b|günlük|her gün|hızlı|sade|doğal|okul|ofis/.test(__lo) &&
        (/Get ready for an event/.test(String(n.Goals ?? ``)) || __kwEvent.test(e) || __kwEveningLook.test(e)) &&
        (o = Hc[3]);
    }
""")
p("r20j-ld-opener", """      : l.push(
          I(
            `Let's make a little space for you. Here's a starting point for {title}, about {time}.`,
            { title: __lc(I(o.title)), time: __min(c) },
          ).replace(/([^.])\\.\\.(?!\\.)/g, `$1.`),
        );""", r"""      : l.push(
          __bq
            ? __bagIntro(r)
            : I(__opPick(__lo), { title: __lc(I(o.title)), time: __min(c) }).replace(/([^.])\.\.(?!\.)/g, `$1.`),
        );""")
p("r20j-ld-bag", """      let e = sd(o, r);
      e.length &&""", """      let e = __bq ? [] : sd(o, r);
      e.length &&""")

# ---------------------------------------------------------------- ld(): ipuçları
p("r20j-ld-sens", """      (t || e.includes(`Post-Makeup`)) &&
        __sensEyes(n, __lo) &&
        __tp.push(""", """      __vit && __tp.unshift(I(__tipVit));
      __edg && t && __tp.unshift(I(__tipEdges));
      // 20j: lens / hassas göz notu yalnızca göz ürünü sorularında (tür sorulmadıysa genel makyajda).
      (t || e.includes(`Post-Makeup`)) &&
        __sensEyes(n, __lo) &&
        !__vit &&
        !__edg &&
        (!__ak.length || __ak.some((e) => [`Mascara`, `Eyeliner`, `Eyeshadow`, `Eye cream`].includes(e))) &&
        __tp.push(""")
p("r20j-ld-allergy", """      let i = n[`Preferred finish`]?.trim();
      t &&
        i &&""", """      // 20j: kozmetik alerjisi ve hassas dudak profilde seçiliyse
      {
        let e = String(n[`Eye and lip sensitivity`] ?? ``);
        /Cosmetic allergy/.test(e) &&
          !id.test(a) &&
          __tp.push(
            I(`Because you noted a cosmetic allergy, I put fragrance-free, allergy-tested picks first. Patch test anything new on your inner arm for a few days and check the ingredient list for anything you react to.`),
          );
        /Sensitive lips/.test(e) &&
          !id.test(a) &&
          (__ak.includes(`Lipstick`) || __ak.includes(`Lip gloss`) || (!__ak.length && t && !__vit && !__edg)) &&
          __tp.push(
            I(`Since your lips are sensitive, I chose soft, balm-like formulas first. Long-wear matte liquid lipsticks can dry lips out, so wear a thin balm underneath and remove lip colour gently at night.`),
          );
      }
      let i = n[`Preferred finish`]?.trim();
      t &&
        i &&""")
# ten ve göz rengi cümleleri yalnızca ilgili sorularda (gövde soruya göre değişsin)
p("r20j-ld-tone", """    if (f && Jc(o).includes(`Makeup`)) {""", """    if (
      f &&
      Jc(o).includes(`Makeup`) &&
      !__edg &&
      (__vit ||
        !__ak.length ||
        __ak.some((e) => [`Foundation`, `Concealer`, `Tinted moisturizer`, `Setting powder`, `Highlighter`, `Blush`].includes(e)))
    ) {""")
p("r20j-ld-eye", """      e &&
        t >= 0 &&
        Jc(o).includes(`Makeup`) &&
        l.push(""", """      e &&
        t >= 0 &&
        Jc(o).includes(`Makeup`) &&
        !__vit &&
        !__edg &&
        (!__ak.length || __ak.some((e) => [`Eyeshadow`, `Eyeliner`, `Mascara`].includes(e))) &&
        l.push(""")

# ---------------------------------------------------------------- ld(): ürünler ve gövde
p("r20j-ld-buy", """      __b =
        a.trim().toLowerCase() === String(dl[O]?.[`starter.4`] ?? ul[`starter.4`]).trim().toLowerCase() ||
        a.trim().toLowerCase() === I(ul[`starter.4`]).trim().toLowerCase() ||
        /buy next|what (should|could) i (buy|get|try)|what('s| is) missing|sırada ne|ne almalıyım|ne alayım|was soll ich als nächstes kaufen|qué (debería|puedo) comprar|que (dois|devo|devrais)[- ]je acheter|cosa (dovrei|posso) comprare|o que (devo|posso) comprar|что (мне )?купить|ماذا أشتري|接下来.*买|次に何を買|다음에 뭘 사|mitä (minun )?pitäisi ostaa|vad ska jag köpa/.test(a.toLowerCase()),""", """      __b = __bq,""")
p("r20j-ld-cats", """        : ed(__b ? __vk() : Jc(o), __inf ? { ...n, "Skin type": __inf } : n, p, 3, a, {
            inferred: !!__inf,""", """        // alışveriş: çantada ürün varsa çantadaki alanlardan öner
        : ed(__b ? (r.some((e) => __vk().includes(e.category)) ? __vk().filter((e) => r.some((t) => t.category === e)) : __vk()) : __catsFor(o, __ak, __lo), __inf ? { ...n, "Skin type": __inf } : n, p, 3, a, {
            kinds: __vit ? [`Concealer`, `Foundation`] : [],
            ownedCats: r.map((e) => e.category).filter(Boolean),
            inferred: !!__inf,""")
p("r20j-ld-more", r"""          r =
            o.id === `get-ready`
              ? __whyEvent
              : o.id === `everyday-makeup`
                ? __whyDaily
                : (__sampleWhy[o.area] ?? __sampleWhy.Skincare);
        return {
          text: t.join(` `),
          more: [I(r), n.slice(0, -1).join(` `), n[n.length - 1]]
            .filter(Boolean)
            .join(`\n\n`),
          routineId: o.id,
          steps: s,
          time: c,
          picks: m,
        };""", r"""          // 20j: gövde soruya göre: alışveriş, vitiligo, kenar saç, sorulan tür; yoksa rutine göre.
          __rk = __ak.find((e) => __kindMore[e]),
          r = __b
            ? [__whyBuy]
            : __vit
              ? [__moreVit]
              : __edg && Jc(o).includes(`Makeup`)
                ? [__moreEdges]
                : __rk
                  ? [__kindMore[__rk], ...(o.id === `get-ready` && __kwEvent.test(__lo) ? [__whyEvent] : [])]
                  : [
                      o.id === `get-ready`
                        ? __whyEvent
                        : o.id === `everyday-makeup`
                          ? __whyDaily
                          : (__sampleWhy[o.area] ?? __sampleWhy.Skincare),
                    ];
        return {
          text: t.join(` `),
          more: [...r.map((e) => I(e)), n.slice(0, -1).join(` `), n[n.length - 1]]
            .filter(Boolean)
            .join(`\n\n`),
          // alışveriş sorusunda rutin kartı yok
          routineId: __b ? void 0 : o.id,
          steps: __b ? void 0 : s,
          time: __b ? void 0 : c,
          picks: m,
        };""")

# ---------------------------------------------------------------- ürün satırı: bütçe etiketi cümle içi
p("r20j-tier-inline", """            a = [e.kind && I(e.kind), e.tier && I(e.tier)]
              .filter(Boolean)
              .join(__sep());""", """            a = [e.kind && I(e.kind), e.tier && __tierIn(e.tier)]
              .filter(Boolean)
              .join(__sep());""")
p("r20j-tier-fn", """  // 18a: yerel liste ayracı (ja/zh "、", ar "، ", diğerleri ", ")
  function __sep() {""", """  // 20j: bütçe etiketi virgülden sonra cümle içi biçimde ("Reiniger, preiswert");
  // dile özel biçim "inline:<kademe>" anahtarında, yoksa küçük harfe çevrilir.
  function __tierIn(e) {
    let t = O !== `en` && !ie ? k[`inline:${e}`] : void 0;
    if (typeof t == `string`) return t;
    let n = I(e);
    try {
      return n.toLocaleLowerCase(O);
    } catch {
      return n.toLowerCase();
    }
  }
  // 18a: yerel liste ayracı (ja/zh "、", ar "، ", diğerleri ", ")
  function __sep() {""")

# ---------------------------------------------------------------- örnek cevaplar canlı geçmişe girmez
p("r20j-hist", """      let t = Ye.filter((e) => e.text.trim() && !e.pending).map((e) => ({""", """      // 20j: örnek / yedek cevaplar ve onlara ait kullanıcı mesajı canlı isteğin geçmişine girmez.
      let t = Ye.filter((e) => e.text.trim() && !e.pending)
        .filter((e, t, n) => !e.sample && !(e.role === `user` && n[t + 1]?.sample))
        .map((e) => ({""")
p("r20j-fallback-sample", """        picks: i.picks,
        pending: !1,
        note: _p(r),
      });""", """        picks: i.picks,
        pending: !1,
        sample: !0,
        note: _p(r),
      });""")

# ---------------------------------------------------------------- sorulan tür önce; göz güvenli artı yalnızca göz sorularında
p("r20j-ed-asked", """            (t += 6),
          c && e.skin""", """            (t += 12),
          c && e.skin""")
p("r20j-ed-eyesafe", """          __se && e.eyeSafe && (t += 4),""", """          __se && e.eyeSafe && !x.buy && (!ak.length || ak.some((e) => [`Mascara`, `Eyeliner`, `Eyeshadow`, `Eye cream`].includes(e))) && (t += 4),""")
