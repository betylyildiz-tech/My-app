# 19. tur (f) — ikinci test turunda kalan sorunların düzeltmeleri. patches.py içinden exec ile çalışır.
# Alan: sohbetin örnek cevapları ve ürün önerisi mantığı.
# - Wc(): kırışıklık / ince çizgi / göz kremi / krem gibi bakım sözcükleri göz denetiminden önce
#   cilt bakımına gider; "skin tint", BB/CC krem makyaja; "smoky" akşam görünümüne; aynı soruda
#   sabah ve akşam geçerse silme rutini yerine cilt bakımı.
# - İçerik soruları (retinol, niasinamid, C vitamini, AHA/BHA, benzoil peroksit, hyaluronik asit)
#   için kısa, içerik odaklı genel bilgi cevabı (tıbbi tavsiye değil); rutin dönmez.
# - Cevap gövdesi soruya göre: etkinlik/düğün için tam hazırlık, smoky göz adımları, günlük için kısa;
#   sorulan ürün türüne göre kısa ipucu görünür metinde.
# - Katalog: aydınlatıcı, pudra, renkli nemlendirici (skin tint/BB/CC), ışıltılı fondötenler,
#   göz kremi, retinol, hassas göz / lens dostu maskara ve kalemler (gerçek, yaygın ürünler).
# - Puanlama: tercih edilen bitiş, kuru cilt + mat, ince çizgi, hassas göz / lens.
# - Koyu ten + soğuk alt ton: altın yerine kırmızı / mavi-kırmızı taban.
# - Bütçe dışı ürün metni yönü (üst / alt) ve kademe farkını söyler.
# - Profil boşken sorudaki cilt tipi / sivilce sözcükleri ürün seçiminde kullanılır.
# - Cümle başı büyük harf (yer tutucuyla başlayan çeviriler), İngilizcede a/an.
# - Canlı bağlantı yokken seçilen fotoğraf mesaja eklenip gönderilir; "Sample reply" etiketli,
#   fotoğrafa dair genel ipuçları + profil tabanlı örnek cevap gelir; kredi düşmez.

# ---------------------------------------------------------------- konu eşlemesi
p("r19f-kw-makeup", """    __kwMakeup =
      /make-?up|eye ?shadow""", r"""    __kwMakeup =
      /skin ?tint|tinted (moistu|base)|\bbb\b|\bcc\b|bb ?krem|cc ?krem|renkli nemlendirici|make-?up|eye ?shadow""")
p("r19f-kw-evening", """/evening (out|look)|night (out|look)|""", """/smok(e)?y|dumanlı|evening (out|look)|night (out|look)|""")
p("r19f-wc-vars", """  function Wc(e, t = Hc) {""", r"""  // 19f: cilt bakımı sözcükleri (kırışıklık, ince çizgi, göz kremi, krem…) göz denetiminden önce.
  var __kwSkinCare =
      /eye cream|göz kremi|augencreme|crema (de )?(contorno de )?ojos|contour des yeux|contorno occhi|creme (para os )?olhos|wrinkle|fine line|crow'?s feet|firmness|sagging|anti-?ag|puff(y|iness)|under-?eye bags|\bcreams?\b|kırışık|ince çizgi|kaz ayağı|sıkılık|sarkma|yaşlanma|torba|krem|falten|arrugas|rides|rughe|rugas|морщин|تجاعيد|皱纹|细纹|眼霜|しわ|シワ|アイクリーム|주름|아이크림|ryppy|rypy|juonte|rynkor|ögonkräm/,
    __kwMorning = /morning|sabah|morgens|mañana|matin|mattina|manhã|утр|صباح|早上|朝|아침|aamu|morgon/;
  function Wc(e, t = Hc) {""")
p("r19f-wc-skin", """    if (__kwEveningRoutine.test(n) && !/\\blook\\b/.test(n)) return Hc[4];
    if (/eye cream|göz kremi|augencreme|crema (de )?(contorno de )?ojos|contour des yeux|contorno occhi|creme (para os )?olhos/.test(n)) return Hc[0];""",
"""    if (__kwEveningRoutine.test(n) && !/\\blook\\b/.test(n) && !__kwMorning.test(n)) return Hc[4];
    if (__kwSkinCare.test(n)) return Hc[0];""")

# ---------------------------------------------------------------- ton metinleri
p("r19f-xu-hl", """    if (e === `Blush`)
      return {""", """    // 19f: aydınlatıcı ve pudra tonu ten derinliğine göre
    if (e === `Highlighter`)
      return { deep: `bronze, copper or deep gold, never white or silver`, medium: `soft gold or peach`, light: `champagne or pearl` }[i];
    if (e === `Setting powder`)
      return { deep: `a tinted powder in a warm deep shade, not white translucent`, medium: `translucent or a soft yellow tint`, light: `translucent` }[i];
    if (e === `Blush`)
      return {""")
p("r19f-xu-tone", """            ? I(`{tone} shades with a {undertone} undertone`, { tone: I(n), undertone: __lc(I(r)) })""",
"""            ? __cap(I(`{tone} shades with a {undertone} undertone`, { tone: __lc(__Ic(`tone`, n)), undertone: __lc(I(r)) }))""")
p("r19f-xu-deep", """      i === `deep` && o.push(I(`look for a red or golden base, never grey`));""",
"""      // 19f: koyu tende taban alt tona göre (soğukta altın önerilmez)
      i === `deep` &&
        r !== `Olive` &&
        o.push(
          I(
            r === `Cool`
              ? `look for a red or blue-red base, never grey or golden`
              : r === `Warm`
                ? `look for a golden or red base, never grey`
                : `look for a red or golden base, never grey`,
          ),
        );""")
p("r19f-xu-join", """      return o.join(`; `);""", """      return __an(o.join(`; `));""")

# ---------------------------------------------------------------- katalog
p("r19f-catalog", """  // Sorudaki ürün türü (13 dilin""", r"""  // 19f: yeni türler ve ürünler (gerçek, yaygın ürünler) + mevcutlara bitiş / göz güvenliği bilgisi
  $u.push(
    { brand: `Glossier`, name: `Perfecting Skin Tint`, kind: `Tinted moisturizer`, category: `Makeup`, tier: `Mid-range`, finish: `Dewy`, why: `A sheer, water-light tint that evens skin while it still looks like skin.` },
    { brand: `e.l.f.`, name: `Camo CC Cream`, kind: `Tinted moisturizer`, category: `Makeup`, tier: `Budget-friendly`, finish: `Satin`, why: `Buildable colour-correcting coverage with SPF in a wide shade range.` },
    { brand: `IT Cosmetics`, name: `Your Skin But Better CC+ Cream SPF 50+`, kind: `Tinted moisturizer`, category: `Makeup`, tier: `Premium`, skin: [`Dry`, `Normal`, `Combination`], finish: `Satin`, why: `A hydrating CC cream with SPF and real-skin coverage.` },
    { brand: `NARS`, name: `Light Reflecting Foundation`, kind: `Foundation`, category: `Makeup`, tier: `Premium`, skin: [`Dry`, `Normal`, `Combination`], finish: `Dewy`, why: `A hydrating, luminous foundation that doesn’t settle into lines.` },
    { brand: `Giorgio Armani Beauty`, name: `Luminous Silk Foundation`, kind: `Foundation`, category: `Makeup`, tier: `Luxury`, skin: [`Dry`, `Normal`], finish: `Dewy`, why: `A thin, glowy foundation loved for dry and mature skin.` },
    { brand: `wet n wild`, name: `MegaGlo Highlighting Powder`, kind: `Highlighter`, category: `Makeup`, tier: `Budget-friendly`, why: `A buildable powder highlighter in pearl, gold and bronze shades.` },
    { brand: `Fenty Beauty`, name: `Killawatt Freestyle Highlighter`, kind: `Highlighter`, category: `Makeup`, tier: `Premium`, why: `Shades from champagne to deep bronze, so it glows instead of looking grey.` },
    { brand: `Charlotte Tilbury`, name: `Hollywood Flawless Filter`, kind: `Highlighter`, category: `Makeup`, tier: `Luxury`, finish: `Dewy`, why: `A liquid glow you can mix into base or tap on cheekbones.` },
    { brand: `Maybelline`, name: `Fit Me Loose Finishing Powder`, kind: `Setting powder`, category: `Makeup`, tier: `Budget-friendly`, why: `A fine loose powder in several shades, not just white.` },
    { brand: `Huda Beauty`, name: `Easy Bake Loose Baking & Setting Powder`, kind: `Setting powder`, category: `Makeup`, tier: `Premium`, why: `Comes in tinted shades, including deep ones, so it sets without looking ashy.` },
    { brand: `Laura Mercier`, name: `Translucent Loose Setting Powder`, kind: `Setting powder`, category: `Makeup`, tier: `Premium`, why: `A classic soft-focus powder; choose the tinted shades on medium and deep skin.` },
    { brand: `Almay`, name: `Thickening Mascara`, kind: `Mascara`, category: `Makeup`, tier: `Budget-friendly`, eyeSafe: !0, why: `Hypoallergenic, fragrance-free and ophthalmologist-tested; suitable for contact lens wearers.` },
    { brand: `Clinique`, name: `High Impact Mascara`, kind: `Mascara`, category: `Makeup`, tier: `Premium`, eyeSafe: !0, why: `Allergy-tested, fragrance-free and ophthalmologist-tested.` },
    { brand: `Blinc`, name: `Tubing Mascara Amplified`, kind: `Mascara`, category: `Makeup`, tier: `Premium`, eyeSafe: !0, why: `A tubing mascara that slides off with warm water instead of flaking into the eyes.` },
    { brand: `Almay`, name: `Eyeliner Pencil`, kind: `Eyeliner`, category: `Makeup`, tier: `Budget-friendly`, eyeSafe: !0, why: `A soft, hypoallergenic pencil that is ophthalmologist-tested.` },
    { brand: `Clinique`, name: `Quickliner for Eyes`, kind: `Eyeliner`, category: `Makeup`, tier: `Premium`, eyeSafe: !0, why: `A soft, smudgeable pencil, allergy-tested and ophthalmologist-tested.` },
    { brand: `CeraVe`, name: `Eye Repair Cream`, kind: `Eye cream`, category: `Skincare`, tier: `Budget-friendly`, eyeSafe: !0, why: `A fragrance-free eye cream with ceramides and hyaluronic acid.` },
    { brand: `Clinique`, name: `All About Eyes`, kind: `Eye cream`, category: `Skincare`, tier: `Premium`, eyeSafe: !0, why: `A light, fragrance-free eye cream for puffiness and dryness.` },
    { brand: `The Ordinary`, name: `Retinol 0.2% in Squalane`, kind: `Retinoid`, category: `Skincare`, tier: `Budget-friendly`, why: `A gentle starter retinol for the look of fine lines; use at night.` },
  );
  for (let [n, k, v] of [
    [`Fit Me Matte + Poreless Foundation`, `finish`, `Matte`],
    [`True Match Foundation`, `finish`, `Satin`],
    [`Pro Filt'r Soft Matte Longwear Foundation`, `finish`, `Matte`],
    [`Double Wear Stay-in-Place Foundation`, `finish`, `Matte`],
    [`Radiant Creamy Concealer`, `finish`, `Satin`],
    [`Epic Ink Liner`, `liquidLiner`, !0],
    [`Sensibio H2O`, `eyeSafe`, !0],
    [`Take The Day Off Cleansing Balm`, `eyeSafe`, !0],
  ]) {
    let e = $u.find((e) => e.name === n);
    e && (e[k] = v);
  }
  Object.assign(qu, {
    "Tinted moisturizer": `Warm a little between your fingers and press it on like a moisturiser; add concealer only where needed.`,
    Highlighter: `Tap a little on the tops of the cheekbones, brow bone and cupid’s bow; build slowly.`,
    "Setting powder": `Press a small amount with a puff or fluffy brush only where you get shiny.`,
    "Eye cream": `A rice-grain amount for both eyes, patted on the orbital bone with your ring finger.`,
    Retinoid: `A pea-sized amount on dry skin at night, two or three times a week at first; SPF every morning.`,
  });
  // Hassas göz / kontakt lens: profilde ya da soruda.
  function __sensEyes(t, a) {
    return (
      /Sensitive eyes|Contact lenses/.test(String(t?.[`Eye and lip sensitivity`] ?? ``)) ||
      /contact lens|lenses|sensitive eyes|hassas göz|gözlerim hassas|\blens|kontaktlins|lentes de contacto|lentilles|lenti a contatto|lentes de contato|линз|عدسات|隐形眼镜|コンタクト|콘택트렌즈|렌즈|piilolin/.test(a)
    );
  }
  var __kwFine = /fine line|wrinkle|kırışık|ince çizgi|falten|arrugas|rides|rughe|rugas|морщин|تجاعيد|皱纹|细纹|しわ|シワ|주름|ryppy|rypy|rynkor/;
  // Sorudaki ürün türü (13 dilin""")
p("r19f-kindkw", """    Primer: /primer|praymer""", r"""    "Tinted moisturizer": /skin ?tint|tinted|\bbb\b|\bcc\b|bb ?krem|cc ?krem|renkli nemlendirici|getönte|crema con color|crème teintée|crema colorata|hidratante com cor/,
    Highlighter: /highlight|aydınlatıcı|strob|iluminador|enlumineur|illuminante|хайлайтер|هايلايتر|高光|ハイライト|하이라이터|korostusväri/,
    "Setting powder": /powder|pudra|puder|polvos|poudre|cipria|pó compacto|pó solto|пудр|بودرة|散粉|蜜粉|パウダー|파우더|puuteri/,
    "Eye cream": /eye cream|göz kremi|göz çevre|around (my|the) eyes|augencreme|contorno|contour des yeux|眼霜|アイクリーム|아이크림|ögonkräm|silmänympärys/,
    Retinoid: /retino|wrinkle|fine line|kırışık|ince çizgi|falten|arrugas|rides|rughe|rugas|морщин|تجاعيد|皱纹|しわ|シワ|주름|ryppy|rypy|rynkor/,
    Primer: /primer|praymer""")

# ---------------------------------------------------------------- ed(): puanlama ve bütçe yönü
p("r19f-ed-vars", """      c = t[`Skin type`],""", """      c = t[`Skin type`],
      fin = t[`Preferred finish`],
      __se = __sensEyes(t, a),
      __fl = /Fine lines/.test(String(t[`Skin concerns`] ?? ``)) || __kwFine.test(a),""")
p("r19f-ed-np", """      np = ![`Skin type`""", """      np = !!x.inferred || ![`Skin type`""")
p("r19f-ed-sc", """          ok.has(e.kind.toLowerCase()) && (t -= 2),""", """          // 19f: tercih edilen bitiş, kuru cilt + mat, ince çizgi, hassas göz / lens
          fin &&
            e.finish &&
            (t +=
              e.finish === fin
                ? 2
                : (fin === `Dewy` && e.finish === `Matte`) || (fin === `Matte` && e.finish === `Dewy`)
                  ? -3
                  : 0),
          c === `Dry` && e.finish === `Matte` && (t -= 2),
          c === `Oily` && e.finish === `Dewy` && (t -= 1),
          __fl && e.finish === `Matte` && (t -= 2),
          __se && e.eyeSafe && (t += 4),
          __se && e.liquidLiner && (t -= 4),
          ok.has(e.kind.toLowerCase()) && (t -= 2),""")
# 19f: anahtar kelimesi olan türlerde yalnızca anahtar kelime sayılır ("eye", "lip" gibi ilk sözcük her soruya uymasın)
p("r19f-ed-first", """              a.includes(e.kind.toLowerCase().split(` `)[0] ?? ``)) &&""", """              (!__kindKw[e.kind] && a.includes(e.kind.toLowerCase().split(` `)[0] ?? ``))) &&""")
p("r19f-ed-over", """        t && d.push({ ...sc(t), over: !0 });""", """        // 19f: yön ve kademe farkı saklanır (+ üst, - alt)
        t &&
          d.push({
            ...sc(t),
            over: (() => {
              let q = Qu.indexOf(t.tier),
                b = [...B].sort((e, t) => Math.abs(e - q) - Math.abs(t - q))[0] ?? q;
              return q - b || 1;
            })(),
          });""")
p("r19f-ed-overby", """          ...(__o ? { over: !0 } : {}),""", """          ...(__o ? { over: !0, overBy: __o } : {}),""")

# ---------------------------------------------------------------- ld(): yardımcılar
p("r19f-ld-helpers", """  function ld(e) {""", r"""  // 19f: cümle başı büyük harf (dile duyarlı) ve İngilizcede a/an.
  function __cap(e) {
    let t = String(e ?? ``);
    if (!t) return t;
    let c = t[0];
    try {
      c = c.toLocaleUpperCase(O);
    } catch {
      c = c.toUpperCase();
    }
    return c + t.slice(1);
  }
  function __an(e) {
    return O !== `en` ? e : String(e ?? ``).replace(/\b([Aa]) (?=(?!one\b|once\b|eu)[aeioAEIO])/g, `$1n `);
  }
  // 19f: sorudaki cilt tipi ipucu (profil boşken).
  var __kwAcne = /acne|breakout|pimple|blemish|sivilce|akne|pickel|granos|boutons|brufoli|espinhas|прыщ|акне|حب الشباب|痘|ニキビ|여드름|finni|näppy|finnar/;
  function __inferSkin(a) {
    return /combination|karma cilt|karma bir cilt|mischhaut|piel mixta|peau mixte|pelle mista|pele mista|комбинир|مختلطة|混合|복합성|sekaiho|kombinerad/.test(a)
      ? `Combination`
      : /oily|greasy|yağlı|fettige haut|piel grasa|peau grasse|pelle grassa|pele oleosa|жирн|دهنية|油性|油皮|脂性|オイリー|지성|rasvai|fet hy|fet hud/.test(a) || __kwAcne.test(a)
        ? `Oily`
        : /dry skin|kuru cilt|cildim kuru|kuru bir cilt|trockene haut|piel seca|peau sèche|pelle secca|pele seca|сухая кожа|بشرة جافة|干性|乾燥肌|건성|kuiva iho|torr hud/.test(a)
          ? `Dry`
          : void 0;
  }
  // 19f: içerik soruları için kısa, içerik odaklı genel bilgi (rutin dönmez).
  var __ACT = [
    [`retinol`, /retino|retinal|tretinoin|adapalen/],
    [`niacinamide`, /niacinamid|niasinamid|nicotinamid|ниацинамид|烟酰胺|ナイアシンアミド|나이아신아마이드/],
    [`vitamin C`, /vitamin ?c\b|c vitamini|vitamina c|vitamine c|витамин [cс]\b|فيتامين (سي|c)|维生素c|維生素c|ビタミンc|비타민 ?c|c-vitamiini|c-vitamin|ascorb|askorbi/],
    [`AHA`, /\baha\b|glycol|glikolik|glicol|lactic acid|laktik|mandelic|mandelik|glykol/],
    [`BHA`, /\bbha\b|salicyl|salisilik|salicil|салицил|水杨酸|サリチル|살리실/],
    [`benzoyl peroxide`, /benzo[iy]l/],
    [`hyaluronic acid`, /hyalur|hiyalür|hialur|ialuron|гиалурон|玻尿酸|透明质酸|ヒアルロン|히알루론/],
  ];
  var __ACT_PAIR = {
    "niacinamide+retinol": `Retinol and niacinamide are generally fine together: niacinamide is gentle and can make retinol feel more comfortable. Use them in the evening, niacinamide first or in one product, and wear SPF in the morning.`,
    "AHA+retinol": `Retinol and exfoliating acids (AHA or BHA) can irritate when layered on the same night, especially at the start. Alternate nights instead: acid one evening, retinol the next.`,
    "BHA+retinol": `Retinol and exfoliating acids (AHA or BHA) can irritate when layered on the same night, especially at the start. Alternate nights instead: acid one evening, retinol the next.`,
    "retinol+vitamin C": `Retinol and vitamin C work well in one routine, just at different times: vitamin C in the morning under SPF, retinol in the evening.`,
    "niacinamide+vitamin C": `Vitamin C and niacinamide can be used together; the old warning came from early lab tests, not today’s formulas. If your skin flushes, use vitamin C in the morning and niacinamide in the evening.`,
    "AHA+vitamin C": `Vitamin C and exfoliating acids together can sting; keep vitamin C for the morning and acids for the evening.`,
    "BHA+vitamin C": `Vitamin C and exfoliating acids together can sting; keep vitamin C for the morning and acids for the evening.`,
    "AHA+BHA": `AHA and BHA can work together in one well-made product, but layering two separate strong exfoliants often over-exfoliates. Start with one, a few evenings a week.`,
    "benzoyl peroxide+retinol": `Benzoyl peroxide and retinol are often part of the same acne routine, but apart: benzoyl peroxide in the morning, retinol at night, to limit dryness and irritation.`,
  };
  var __ACT_ONE = {
    retinol: `Start retinol slowly: a pea-sized amount two or three nights a week, at night only, then build up as your skin allows. Daily SPF matters even more while you use it.`,
    niacinamide: `Niacinamide is one of the gentlest actives: it suits most skin types, morning or evening, and many people use it for shine, pores and redness. If a 10% serum stings, a lower strength works too.`,
    "vitamin C": `Vitamin C is best in the morning, after cleansing and before moisturiser and SPF, where it helps with brightness and supports your sunscreen.`,
    AHA: `AHAs such as glycolic or lactic acid smooth and brighten. Use them in the evening two or three times a week, skip them on irritated skin and wear SPF the next day.`,
    BHA: `BHA (salicylic acid) works inside pores, so it suits oily and breakout-prone skin. Start two or three evenings a week and moisturise afterwards.`,
    "benzoyl peroxide": `Benzoyl peroxide targets breakouts. Start with a low strength (2.5 to 5%) and a thin layer, and note that it can bleach towels and pillowcases.`,
    "hyaluronic acid": `Hyaluronic acid pairs with almost everything: apply it to slightly damp skin and seal it in with moisturiser.`,
  };
  function __ingredientReply(a) {
    let t = a.toLowerCase(),
      n = __ACT.filter(([, e]) => e.test(t)).map(([e]) => e);
    if (!n.length) return;
    if (
      n.length < 2 &&
      !/[?？؟]|\bok\b|okay|safe|can i|should i|how|when|together|mix|layer|kullan|olur mu|güvenli|nasıl|ne zaman|birlikte|karıştır|zarar|darf|kann ich|puedo|puis-je|posso|можно|هل|可以|大丈夫|돼|voiko|kan jag/.test(t)
    )
      return;
    let r = [];
    for (let e = 0; e < n.length; e++)
      for (let i = e + 1; i < n.length; i++) {
        let o = [n[e], n[i]].sort().join(`+`),
          s = __ACT_PAIR[o] ?? (n[e] === `hyaluronic acid` || n[i] === `hyaluronic acid` ? __ACT_ONE[`hyaluronic acid`] : void 0);
        s && !r.includes(s) && r.push(s);
      }
    for (let e of n) r.length < 4 && !r.includes(__ACT_ONE[e]) && r.push(__ACT_ONE[e]);
    r = r.map((e) => I(e));
    id.test(a) &&
      r.unshift(
        I(`If you're noticing irritation, swelling or pain, pause any new products and check in with a dermatologist or pharmacist.`),
      );
    let s = [
      I(`Patch test anything new on a small area for a few days and add one active at a time. If you are pregnant or breastfeeding, or use prescription treatments, ask your doctor or pharmacist first.`),
      I(`This is general information, not medical advice.`),
    ];
    return { text: r[0], more: [...r.slice(1), ...s].join(`\n\n`), picks: [] };
  }
  // 19f: sorulan türe göre kısa ipucu (görünür metinde).
  var __kindTip = {
    Foundation: `For base: a thin layer looks most like skin; build coverage only where you need it.`,
    "Tinted moisturizer": `A skin tint, BB or CC cream gives sheer, natural coverage: press it on with your fingers like a moisturiser and add concealer only where needed.`,
    Concealer: `For concealer: one shade lighter under the eyes, your exact shade on spots, and press rather than rub.`,
    Blush: `For blush: start with a little and build up; cream textures look the most natural.`,
    Lipstick: `For lips: a shade close to your natural lip colour is the easiest everyday choice; go deeper for the evening.`,
    Mascara: `For mascara: wiggle at the root and keep coats thin so lashes stay separated.`,
    Eyeshadow: `For eyeshadow: a mid tone on the lid and a deeper one in the outer corner already looks finished.`,
    Eyeliner: `For eyeliner: stay close to the lash line, and smudge a pencil if you want it soft.`,
    Highlighter: `For highlighter: tap it only on the tops of the cheekbones, the brow bone and the cupid’s bow, in a shade close to your skin’s own glow so it never looks grey.`,
    "Setting powder": `For powder: press a little only where you get shiny, usually the T-zone, so your base doesn’t look flat or ashy.`,
    "Eye cream": `For the eye area: pat a rice-grain amount of eye cream (or your usual moisturiser) on with your ring finger, and wear SPF every day, which does the most for fine lines over time.`,
    Retinoid: `For fine lines, a gentle retinol two or three nights a week is the best-studied option; keep it a little away from the lash line.`,
    Sunscreen: `For SPF: two finger-lengths for face and neck every morning, even when it’s cloudy.`,
  };
  var __whyEvent = `How to make it last for an event: prep skin and let it settle, then prime only where makeup fades. Build base in thin layers, set the T-zone with a little powder, and choose long-wear or waterproof eye products. Take blotting papers and your lip colour with you, and finish with a setting spray if you have one.`,
    __whySmoky = `For a smoky eye: lay a neutral base over the whole lid, press a deep shade (brown, plum or charcoal) along the lash line and outer corner, blend upwards in small circles, then smudge the same shade under the lower lashes. Finish with mascara and keep the rest of the face soft.`,
    __whyDaily = `Keep it quick: a thin layer of base or skin tint, concealer only where needed, a little blush, then brows, mascara and a lip colour close to your own.`;
  function ld(e) {""")
p("r19f-ld-ingr", """    let o = Wc(a, e.routines) ?? (e.topic ? Gc(e.topic) : Hc[0]);""", """    {
      let e = __ingredientReply(a);
      if (e) return e;
    }
    let __lo = a.toLowerCase(),
      __inf = !String(n[`Skin type`] ?? ``).trim() ? __inferSkin(__lo) : void 0,
      __ak = __askedKinds(__lo),
      __tp = [];
    let o = Wc(a, e.routines) ?? (e.topic ? Gc(e.topic) : Hc[0]);""")
p("r19f-ld-deep", """      Ju.includes(f) &&
        l.push(I(`On deep skin, choose a base with a red or golden undertone rather than a grey one, and set it with a powder made for deep tones so it never looks ashy.`));""",
"""      Ju.includes(f) &&
        l.push(
          I(
            e === `Cool`
              ? `On deep skin with a cool undertone, choose a base with a red or blue-red undertone rather than a golden or grey one, and set it with a powder made for deep tones so it never looks ashy.`
              : `On deep skin, choose a base with a red or golden undertone rather than a grey one, and set it with a powder made for deep tones so it never looks ashy.`,
          ),
        );""")
p("r19f-ld-tips", """    let f = n[`Skin tone`]?.trim();""", """    // 19f: soruya göre ipuçları (görünür metinde), çıkarılan cilt tipi, bitiş ve hassas göz.
    {
      let e = Jc(o),
        t = e.includes(`Makeup`),
        r = __ak.filter((n) => __kindTip[n] && $u.some((t) => t.kind === n && e.includes(t.category)));
      let __sm = t && /smok(e)?y|dumanlı/.test(__lo);
      __sm && __tp.push(I(__whySmoky));
      for (let e of r.filter((e) => !(__sm && e === `Eyeshadow`)).slice(0, 2)) __tp.push(I(__kindTip[e]));
      t &&
        __ak.includes(`Foundation`) &&
        __kwFine.test(__lo) &&
        __tp.push(I(`If foundation settles into fine lines: moisturise first, use less product in a thin satin or dewy formula, and press powder only where you shine.`));
      (t || e.includes(`Post-Makeup`)) &&
        __sensEyes(n, __lo) &&
        __tp.push(
          I(`Because of sensitive eyes or contact lenses, I put ophthalmologist-tested, fragrance-free, lens-friendly picks first: a gentle or tubing mascara that removes with warm water, a soft pencil instead of liquid liner, and liner kept off the inner rim.`),
        );
      let i = n[`Preferred finish`]?.trim();
      t &&
        i &&
        (__ak.includes(`Foundation`) || __ak.includes(`Tinted moisturizer`)) &&
        l.push(
          n[`Skin type`] === `Dry` && i !== `Matte`
            ? I(`You prefer a {finish} finish and your skin is dry, so I put hydrating, luminous formulas first.`, { finish: __lc(I(i)) })
            : I(`You prefer a {finish} finish, so I put those formulas first.`, { finish: __lc(I(i)) }),
        );
      __inf &&
        o.area !== `Haircare` &&
        l.push(
          I(`You mentioned {skin} skin, so I picked products for it. Add your skin type to your profile for more personal picks.`, {
            skin: __lc(I(__inf)),
          }),
        );
      __kwAcne.test(__lo) &&
        o.area === `Skincare` &&
        __tp.push(
          I(`For breakouts, keep it simple: a gentle foaming cleanser morning and evening, a light moisturiser, SPF in the day, and a BHA or niacinamide serum a few evenings a week. See a dermatologist if breakouts are painful or leave marks.`),
        );
    }
    let f = n[`Skin tone`]?.trim();""")
p("r19f-ld-ed", """        : ed(__b ? __vk() : Jc(o), n, p, 3, a, {""", """        : ed(__b ? __vk() : Jc(o), __inf ? { ...n, "Skin type": __inf } : n, p, 3, a, {
            inferred: !!__inf,""")
p("r19f-ld-hd", """      __hd = __ov
        ? I(`I couldn’t find a {kind} within your budget, so the closest one is a step above it:`, {
            kind: __lc(I(__ov.kind)),
          })""", """      __hd = __ov
        ? __ov.overBy < -1
          ? I(`I couldn’t find a {kind} within your budget, so the closest one is {n} price tiers below it, a more affordable pick:`, {
              kind: __lc(I(__ov.kind)),
              n: -__ov.overBy,
            })
          : __ov.overBy < 0
            ? I(`I couldn’t find a {kind} within your budget, so the closest one is a step below it, a more affordable pick:`, {
                kind: __lc(I(__ov.kind)),
              })
            : __ov.overBy > 1
              ? I(`I couldn’t find a {kind} within your budget, so the closest one is {n} price tiers above it:`, {
                  kind: __lc(I(__ov.kind)),
                  n: __ov.overBy,
                })
              : I(`I couldn’t find a {kind} within your budget, so the closest one is a step above it:`, {
                  kind: __lc(I(__ov.kind)),
                })""")
p("r19f-ld-iife", """        let e = m.length ? l.findIndex((e) => e === __hd) : -1,
          t = [l[0], ...(e > 0 ? [l[e]] : [])],
          n = l.filter((n, r) => r > 0 && r !== e),
          r = __sampleWhy[o.area] ?? __sampleWhy.Skincare;""", """        // 19f: cümle başı büyük harf, a/an; ipuçları görünür metinde; gövde soruya göre.
        l = l.map((e) => __cap(__an(e)));
        let __h2 = __cap(__an(__hd)),
          __t2 = __tp.map((e) => __cap(__an(e))),
          e = m.length ? l.findIndex((e) => e === __h2) : -1,
          t = [l[0], ...__t2, ...(e > 0 ? [l[e]] : [])],
          n = l.filter((n, r) => r > 0 && r !== e),
          r =
            o.id === `get-ready`
              ? __whyEvent
              : o.id === `everyday-makeup`
                ? __whyDaily
                : (__sampleWhy[o.area] ?? __sampleWhy.Skincare);""")

# ---------------------------------------------------------------- fotoğraf: canlı bağlantı yokken örnek cevap
p("r19f-photo-fn", """    function xn(e, t, n) {""", """    // 19f: canlı bağlantı yokken seçilen fotoğraf mesaja eklenir; genel ipuçları + profil tabanlı
    // örnek cevap gelir ("Sample reply" etiketli). Hiçbir şey gönderilmez, kredi düşmez.
    function __photoSample() {
      if (!f || Gt) return;
      let e = tl(m, J.profileNote),
        t = URL.createObjectURL(f),
        n = hn(e || (__adornMk ? `An easy everyday look` : `Build my morning routine`)),
        r = I(`I can’t look at photos here yet, so this is a general sample reply. For the clearest read, use soft daylight facing a window, no filter, and hold the camera at eye level about an arm’s length away.`);
      We(null), yt((e) => e || `A closer look`), h(``), Kt(!0);
      Xe((n) => [...n, { role: `user`, text: e || I(`What do you think of this?`), image: t }]);
      n.routineId && Ke(Uc(n.routineId, Xt).area);
      window.setTimeout(() => {
        Xe((e) => [
          ...e,
          {
            role: `assistant`,
            text: `${r} ${n.text}`,
            more: [
              I(`For a makeup photo, take one straight on and one from the side so shade and blending show; for skin, a bare-faced photo without flash works best.`),
              n.more,
            ]
              .filter(Boolean)
              .join(`\\n\\n`),
            routineId: n.routineId,
            steps: n.steps,
            picks: n.picks,
            local: !0,
            sample: !0,
          },
        ]),
          Kt(!1),
          __thump();
      }, 420);
    }
    function xn(e, t, n) {""")
p("r19f-photo-note", """                              u &&
                                ln &&
                                x &&
                                (0, R.jsxs)(`label`, {""", """                              u &&
                                (0, R.jsxs)(`label`, {""")
p("r19f-photo-variant", """variant: u && ln && x ?""", """variant: u ?""")
p("r19f-photo-btn", """                                      onClick: () => void bn(),
                                      children: I(`Ask about this photo`),
                                    }),""", """                                      onClick: () => void bn(),
                                      children: I(`Ask about this photo`),
                                    }),
                                  u &&
                                    !(ln && x) &&
                                    (0, R.jsx)(q, {
                                      disabled: Gt,
                                      onClick: () => __photoSample(),
                                      children: I(`Send with a sample reply`),
                                    }),""")
