# 18. tur (c) — 100 sanal kullanıcı testinin düzeltmeleri. patches.py içinden exec ile çalışır.
# Alan: profil, testler, sohbet konu eşlemesi ve ürün önerisi.
# - Wc(): makyaj soruları doğru rutine gider (far, eyeliner, kapatıcı, ruj, allık, rimel, kaş,
#   akşam/gece makyajı); makyaj denetimi saçtan önce, silme rutini yalnızca silme kelimeleriyle;
#   13 dilin anahtar kelimeleri; uygulamanın kendi hızlı başlangıç önerileri tam eşleşmeyle.
# - Profil X/Escape ile kapanırken kaydedilmemiş değişiklik varsa "Kaydet / Vazgeç" sorusu;
#   kaydet düğmesi yapışkan alt çubukta (round18c.css).
# - Alt ton testi: "göremiyorum" seçeneği, takıda zeytin seçeneği, koyu tende de işleyen renk
#   sorusu; eşitlikte zeytin işareti varsa Zeytin, yoksa Nötr ve bunu söyleyen not.
# - Zeytin ve Nötr alt ton önerilerde Sıcak sayılmaz; koyu ten için somut ton önerisi.
# - Saç derisi testi seyrek yıkamayı tek başına kuru saymaz; işlemlere relaxer, perma ve
#   örgü/loc/peruk eklendi. Cilt endişelerine sıkılık kaybı eklendi.
# - Göz rengi örnek yanıtta far/eyeliner önerisine yansır.
# - "What should I buy next?" çantadaki türleri yeniden önermez; bütçe çoklu seçimi küme olarak
#   çalışır; sorulan tür bütçede yoksa bir üst segmentten gösterilir ve bu söylenir.
# - Saç rengi sekmesi kendi başına ton seçmez; seçim yokken hiçbir aile seçili görünmez;
#   aileler (koyu kahve kahvede, koyu sarı sarıda) düzeltildi.
# - Tek seçimli çipe yeniden dokunmak seçimi silmez; temizlemek için "Clear" bağlantısı.
# - Profil boşken ürün çizelgesinde kişisel yüzde gösterilmez, "profilini doldur" ipucu çıkar.
# - Tanınmayan ürün adında alan sorulur; harf içermeyen ad kabul edilmez.

# ---------------------------------------------------------------- sohbet konu eşlemesi
p("r18c-wc", """  function Wc(e, t = Hc) {
    let n = e.toLowerCase(),
      r = t.find((e) => e.custom && n.includes(e.title.toLowerCase()));
    if (r) return r;
    if (
      /evening|remov|night|post-makeup|akşam|gece|makyaj temiz|temizleme/.test(
        n,
      )
    )
      return Hc[4];
    if (/hair|scalp|frizz|curl|saç|sac\\b|saçım/.test(n)) return Hc[5];
    if (
      /event|complete|get.ready|wedding|party|düğün|davet|etkinlik|hazırlan/.test(
        n,
      )
    )
      return Hc[3];
    if (/prep|primer|hazırlık/.test(n)) return Hc[1];
    if (
      /makeup|look|lipstick|mascara|blush|foundation|makyaj|ruj|rimel|allık|fondöten/.test(
        n,
      )
    )
      return Hc[2];
    if (/skin|spf|sunscreen|cleans|moistur|serum|cilt/.test(n)) return Hc[0];
  }""", """  // Uygulamanın kendi önerileri (ana sayfa ve konu sayfaları) hangi rutine gider.
  function __starterRoutine(n) {
    let m = (e) => String(e ?? ``).trim().toLowerCase(),
      s = [
        [`starter.1`, 0],
        [`starter.2`, 2],
        [`starter.3`, 5],
      ];
    for (let [k, i] of s) {
      let e = ul[k];
      if ([e, dl[O]?.[k], I(e)].some((e) => e && m(e) === n)) return Hc[i];
    }
    let a = { Skincare: 0, "Makeup Prep": 1, Makeup: 2, "Post-Makeup": 4, Haircare: 5 };
    for (let [k, v] of Object.entries(qc))
      for (let e of v)
        if (m(e) === n || m(I(e)) === n)
          return e === `A look for an evening out` ? Hc[3] : Hc[a[k]];
  }
  // Konu sözcükleri (13 dil). Sıra önemli: silme > hazırlık > makyaj > saç > etkinlik > cilt.
  var __kwRemove =
      /remov|take (it |my |the )?(makeup |make-up )?off|taking (my |the )?(makeup |make-up )?off|makeup off|double.cleans|cleansing (balm|oil)|micellar|wipe off|makyaj(ı|ımı)? ?(temizle|sil|çıkar)|temizleme (yağı|balmı|suyu)|misel|demakiyaj|çift aşamalı temiz|abschmink|entfern|reinigungsbalsam|mizellen|doppelte reinigung|desmaquill|quitar(me)? el maquillaje|micelar|doble limpieza|démaquill|retirer (le|mon) maquillage|micellaire|double nettoyage|struccant|struccar|rimuovere il trucco|micellare|doppia detersione|demaquil|desmaquil|remover a maquia|remover a maquilha|dupla limpeza|снять макияж|сня(тие|ть) макияж|демакияж|мицелляр|двойное очищение|إزالة المكياج|مزيل المكياج|ميسيلار|التنظيف المزدوج|卸妆|卸妝|胶束|双重清洁|メイク落とし|クレンジング|ダブル洗顔|ミセラー|클렌징|메이크업 지우|화장 지우|이중 세안|미셀라|meikinpoist|misellivesi|kaksoispuhdistus|sminkborttag|ta bort (sminket|smink)|micellärvatten|dubbelrengöring/,
    __kwPrep =
      /\\bprep|primer|before (my )?makeup|makyaj (öncesi|bazı)|hazırlık|vorbereit|prebase|preparar la piel|préparer (la|ma) peau|preparare la pelle|preparar a pele|праймер|подготов|برايمر|تحضير البشرة|妆前|妝前|化粧下地|下地|프라이머|메이크업 베이스|pohjustusvoide|förbereda huden/,
    __kwMakeup =
      /make-?up|eye ?shadow|eye ?liner|\\bliner|concealer|highlighter|contour|bronzer|\\bbrows?\\b|eyebrow|\\blash|mascara|blush|lipstick|\\blips?\\b|lip (colou?r|gloss|liner|tint|shade)|lip ?gloss|foundation|powder|smok(e)?y|cushion|bb cream|cc cream|makyaj|göz kalemi|kapatıcı|aydınlatıcı|kontür|allık|ruj|dudak|rimel|maskara|kaş(lar|ım|$|[\\s.,?!])|kirpik|fondöten|pudra|lidschatten|kajal|abdeckstift|rouge|lippenstift|lippen|wimperntusche|augenbraue|puder|grundierung|maquillaje|sombra de ojos|sombras|delineador|corrector|iluminador|colorete|rubor|labial|pintalabios|labios|rímel|cejas|maquillage|fard|anticernes|anti-cernes|correcteur|enlumineur|rouge à lèvres|lèvres|sourcils|fond de teint|poudre|trucco|ombretto|matita occhi|correttore|illuminante|rossetto|labbra|sopracciglia|fondotinta|cipria|maquiagem|maquilhagem|corretivo|batom|lábios|máscara de cílios|sobrancelha|макияж|тени для век|подводк|консилер|корректор|хайлайтер|румян|помад|губ|тушь|бров|тональн|пудр|مكياج|ظلال|ايلاينر|آيلاينر|كحل|كونسيلر|خافي العيوب|هايلايتر|أحمر الخدود|بلاشر|أحمر الشفاه|روج|شفاه|ماسكارا|حواجب|كريم أساس|بودرة|化妆|化妝|彩妆|妆容|眼影|眼线|遮瑕|高光|腮红|口红|唇|睫毛膏|眉|粉底|散粉|メイク|化粧|アイシャドウ|アイライナー|コンシーラー|ハイライト|チーク|口紅|リップ|マスカラ|ファンデ|パウダー|메이크업|화장|섀도|아이라이너|컨실러|하이라이터|블러셔|립스틱|립|마스카라|눈썹|파운데이션|파우더|meikk|luomiväri|rajauskynä|silmänrajau|peitevoide|korostusväri|poskipuna|huulipuna|huule|ripsiväri|kulmat|meikkivoide|puuteri|smink|ögonskugga|läppstift|läpp|ögonbryn/,
    __kwEveningLook =
      /evening (out|look)|night (out|look)|date night|look for (an|the) (evening|night)|gece makyaj|akşam makyaj|abend-?make-?up|maquillaje de noche|maquillage (du|de) soir|trucco (da )?sera|maquiagem (para a )?noite|вечерн(ий|его) макияж|مكياج (السهرة|المساء)|晚妆|晚宴妆|夜のメイク|저녁 메이크업|iltameikki|kvällssmink|festsmink/,
    __kwHair =
      /hair|scalp|frizz|\\bcurl|braid|\\blocs?\\b|wig|edges|saç|sac\\b|kepek|örgü|haar|kopfhaut|locken|pelo|cabello|cuero cabelludo|rizos|cheveux|cuir chevelu|boucles|capelli|cuoio capelluto|ricci|cabelo|couro cabeludo|cachos|волос|кож(а|и) головы|кудр|شعري|الشعر|شعرك|شعرها|فروة الرأس|头发|頭髮|发质|护发|洗发|头皮|髪|ヘア|頭皮|머리카락|머릿결|모발|헤어|두피|hius|hiukse|hiusten|hiuspohj|hår|hårbotten/,
    __kwEvent =
      /event|complete|get.ready|wedding|party|prom|gala|düğün|davet|etkinlik|hazırlan|nişan|parti|hochzeit|feier|boda|fiesta|evento|mariage|soirée|matrimonio|festa|casamento|свадьб|вечерин|праздник|زفاف|حفل|سهرة|婚礼|婚禮|派对|派對|晚宴|結婚式|パーティ|결혼식|파티|häät|juhla|bröllop|fest/,
    __kwEveningRoutine =
      /evening|night|bedtime|before bed|akşam|gece|yatmadan|abend|nacht|noche|soir|nuit|sera|notte|noite|вечер|ноч|المساء|الليل|晚上|晚间|夜间|夜|저녁|밤|illalla|iltarutiini|kväll|natt/,
    __kwEyes = /\\beyes?\\b|\\bcover(age)?\\b|göz|kapat|augen|ojos|yeux|occhi|olhos|глаз|عيون|眼|目元|瞳|눈|silmä|ögon/,
    __kwSkin =
      /skin|spf|sunscreen|cleans|moistur|serum|retinol|niacinamide|acne|pore|cilt|güneş kremi|nemlendirici|sivilce|haut|piel|peau|pelle|pele|кож|بشرة|皮肤|肌|피부|iho|hud/;
  function Wc(e, t = Hc) {
    let n = e.trim().toLowerCase(),
      r = t.find((e) => e.custom && n.includes(e.title.toLowerCase()));
    if (r) return r;
    let s = __starterRoutine(n);
    if (s) return s;
    // "far" Türkçe bir kelime; İngilizce "so far" ile karışmasın diye yalnızca Türkçe bağlamda.
    let tr = O === `tr` || /[çğışöü]/.test(n),
      mk = __kwMakeup.test(n) || (tr && /(^|[^a-zçğıöşü])far(ı|lar|ın)?([^a-zçğıöşü]|$)/.test(n));
    if (__kwRemove.test(n)) return Hc[4];
    if (__kwPrep.test(n)) return Hc[1];
    if (mk) return __kwEvent.test(n) || __kwEveningLook.test(n) ? Hc[3] : Hc[2];
    if (__kwEveningLook.test(n)) return Hc[3];
    if (__kwHair.test(n)) return Hc[5];
    if (__kwEvent.test(n)) return Hc[3];
    if (__kwEveningRoutine.test(n) && !/\\blook\\b/.test(n)) return Hc[4];
    if (/eye cream|göz kremi|augencreme|crema (de )?(contorno de )?ojos|contour des yeux|contorno occhi|creme (para os )?olhos/.test(n)) return Hc[0];
    if (/\\blook\\b/.test(n) || __kwEyes.test(n)) return Hc[2];
    if (__kwSkin.test(n)) return Hc[0];
  }""")

# ---------------------------------------------------------------- alt ton, göz rengi, ürün önerisi

p('r18c-xu', r'''  function Xu(e, t) {
    let n = t[`Skin tone`],
      r = t.Undertone;
    if (!n && !r) return;
    let i =
        n && Ju.includes(n) ? `deep` : n && Yu.includes(n) ? `medium` : `light`,
      a = r === `Cool`;
    if (e === `Blush`)
      return i === `deep`
        ? a
          ? `berry or plum`
          : `brick or deep terracotta`
        : i === `medium`
          ? a
            ? `rosy mauve`
            : `apricot or soft terracotta`
          : a
            ? `soft pink`
            : `peach`;
    if (e === `Lipstick` || e === `Lip gloss`)
      return i === `deep`
        ? a
          ? `deep berry`
          : `warm brown-red`
        : i === `medium`
          ? a
            ? `rose`
            : `terracotta nude`
          : a
            ? `pink nude`
            : `peachy nude`;
    if (e === `Foundation` || e === `Concealer`)
      return `${n ?? `your`} range${r ? ` with a ${r.toLowerCase()} undertone` : ``}${e === `Concealer` ? `; one shade lighter for under-eyes` : ``}`;
  }
  var Zu = {
      "Glossier Cloud Paint": {
        "soft pink": `Puff`,
        peach: `Beam`,
        "rosy mauve": `Dusk`,
        "apricot or soft terracotta": `Beam`,
      },
      "Rare Beauty Soft Pinch Liquid Blush": {
        "soft pink": `Bliss`,
        peach: `Joy`,
        "rosy mauve": `Hope`,
        "apricot or soft terracotta": `Joy`,
      },
    },
''', r'''  // Alt ton dört ayrı dal: Soğuk, Sıcak, Nötr (ya da bilinmiyor), Zeytin. Zeytin ve Nötr
  // artık Sıcak sayılmaz. Göz rengi far ve eyeliner tonunu belirler.
  function __eyeFam(e) {
    let t = __EYE_FAM.findIndex((t) => t[1].includes(e));
    return t < 0 ? -1 : t;
  }
  var __eyeShade = {
    Eyeshadow: [
      `bronze, plum or navy`,
      `olive green, purple or warm bronze`,
      `plum, burgundy or copper`,
      `charcoal, silver or soft purple`,
      `copper, bronze or peach`,
    ],
    Eyeliner: [
      `navy or deep plum`,
      `deep green or plum`,
      `plum or brown`,
      `charcoal or plum`,
      `brown or bronze`,
    ],
  };
  function Xu(e, t) {
    let n = t[`Skin tone`],
      r = t.Undertone;
    if (e === `Eyeshadow` || e === `Eyeliner`) {
      let n = __eyeFam(t[`Eye color`]);
      return n < 0 ? void 0 : __eyeShade[e][n];
    }
    if (!n && !r) return;
    let i =
        n && Ju.includes(n) ? `deep` : n && Yu.includes(n) ? `medium` : `light`,
      a = r === `Cool` ? 0 : r === `Warm` ? 1 : r === `Olive` ? 3 : 2;
    if (e === `Blush`)
      return {
        deep: [`berry or plum`, `brick or deep terracotta`, `deep rose or raisin`, `deep coral or mulberry`],
        medium: [`rosy mauve`, `apricot or soft terracotta`, `warm rose`, `soft coral or rose-brown`],
        light: [`soft pink`, `peach`, `soft rose`, `dusty rose`],
      }[i][a];
    if (e === `Lipstick` || e === `Lip gloss`)
      return {
        deep: [`deep berry`, `warm brown-red`, `deep rose-brown`, `brick red or deep mauve`],
        medium: [`rose`, `terracotta nude`, `rosewood`, `mauve-brown or brick`],
        light: [`pink nude`, `peachy nude`, `rosy nude`, `mauve nude`],
      }[i][a];
    if (e === `Foundation` || e === `Concealer`) {
      // Bu dal çevrilmiş metin döndürür (ed() tekrar çevirmez).
      let o = [
        n
          ? r
            ? I(`{tone} shades with a {undertone} undertone`, { tone: I(n), undertone: __lc(I(r)) })
            : I(`{tone} shades`, { tone: I(n) })
          : I(`Shades with a {undertone} undertone`, { undertone: __lc(I(r)) }),
      ];
      i === `deep` && o.push(I(`look for a red or golden base, never grey`));
      r === `Olive` && o.push(I(`neutral-golden with a hint of green`));
      e === `Concealer` && o.push(I(`one shade lighter for under-eyes`));
      return o.join(`; `);
    }
  }
  var Zu = {
      "Glossier Cloud Paint": {
        "soft pink": `Puff`,
        peach: `Beam`,
        "rosy mauve": `Dusk`,
        "apricot or soft terracotta": `Beam`,
        "berry or plum": `Haze`,
      },
      "Rare Beauty Soft Pinch Liquid Blush": {
        "soft pink": `Bliss`,
        peach: `Joy`,
        "rosy mauve": `Hope`,
        "apricot or soft terracotta": `Joy`,
        "berry or plum": `Faith`,
      },
    },
''')

p('r18c-ed', r'''  function ed(e, t, n, r = 3, i = ``) {
    let a = i.toLowerCase(),
      o = Math.max(-1, ...String(t.Budget ?? ``).split(`, `).map((e) => Qu.indexOf(e))),
      s = n.map((e) => e.toLowerCase()),
      c = t[`Skin type`],
      l = t[`Hair type`],
      u = t[`Hair color`],
      d = $u
        .filter((t) => e.includes(t.category))
        .filter((e) => o < 0 || Qu.indexOf(e.tier) <= o)
        .filter(
          (e) =>
            !s.some(
              (t) =>
                t.includes(e.name.toLowerCase()) ||
                e.name.toLowerCase().includes(t),
            ),
        )
        .map((e) => {
          let t = 0;
          return (
            a &&
              a.includes(e.kind.toLowerCase().split(` `)[0] ?? ``) &&
              (t += 6),
            c && e.skin && (t += e.skin.includes(c) ? 2 : -3),
            l && e.hair && (t += e.hair.includes(l) ? 2 : -3),
            e.hairColor && (t += u && e.hairColor.includes(u) ? 4 : -6),
            o >= 0 && (t += 1 - Math.abs(o - Qu.indexOf(e.tier)) * 0.3),
            { e, score: t }
          );
        })
        .filter((e) => e.score > -2)
        .sort((e, t) => t.score - e.score),
      f = new Set(),
      p = [];
    for (let { e, score: __s } of d) {
      if (f.has(e.kind)) continue;
      f.add(e.kind);
      let n = Xu(e.kind, t),
        i = n ? Zu[`${e.brand} ${e.name}`]?.[n] : void 0;
      if (
        (p.push({
          brand: e.brand,
          name: e.name,
          kind: e.kind,
          category: e.category,
          tier: e.tier,
          why: e.why,
          shade: i ? `${i} (${n})` : n,
          how: qu[e.kind],
          // Örnek uygunluk: eşleştirme puanından türetilir, sıraya göre hafifçe azalır.
          match: Math.round(Math.max(58, Math.min(96, 82 + __s * 3 - p.length * 4))),
        }),
        p.length >= r)
      )
        break;
    }
    return p;
  }
''', r'''  // Sorudaki ürün türü (13 dilin anahtar kelimeleri). Türün ilk kelimesi de eşleşmeye devam eder.
  var __kindKw = {
    Blush: /blush|cheek colou?r|allık|rouge(?! à lèvres)|colorete|rubor|fard à joues|румян|أحمر الخدود|بلاشر|腮红|チーク|블러셔|poskipuna/,
    Lipstick: /lipstick|lip colou?r|lip shade|ruj|lippenstift|labial|pintalabios|rouge à lèvres|rossetto|batom|помад|أحمر الشفاه|روج|口红|口紅|립스틱|huulipuna|läppstift/,
    "Lip gloss": /lip ?gloss|dudak parlatıcı|lipgloss|brillo de labios|gloss|lucidalabbra|блеск для губ|ملمع الشفاه|唇彩|唇釉|リップグロス|립글로스|huulikiilto|läppglans/,
    Foundation: /foundation|fondöten|grundierung|base de maquillaje|fond de teint|fondotinta|base líquida|тональн|كريم أساس|粉底|ファンデ|파운데이션|meikkivoide/,
    Concealer: /conceal|dark circles|kapatıcı|göz altı|abdeck|corrector|anticernes|anti-cernes|correttore|corretivo|консилер|كونسيلر|خافي العيوب|遮瑕|コンシーラー|컨실러|peitevoide/,
    Mascara: /mascara|maskara|rimel|wimperntusche|rímel|тушь|ماسكارا|睫毛膏|マスカラ|마스카라|ripsiväri/,
    Eyeshadow: /eye ?shadow|smok(e)?y|far renk|hangi far|lidschatten|sombra|fard à paupières|ombretto|тени|ظلال|眼影|アイシャドウ|섀도|luomiväri|ögonskugga/,
    Eyeliner: /eye ?liner|\bliner|göz kalemi|kajal|delineador|crayon|matita occhi|подводк|ايلاينر|آيلاينر|كحل|眼线|アイライナー|아이라이너|rajauskynä|silmänrajau/,
    Sunscreen: /\bspf|sunscreen|sun cream|güneş kremi|sonnenschutz|sonnencreme|protector solar|crème solaire|solare|protetor solar|солнцезащит|واقي الشمس|防晒|日焼け止め|선크림|aurinkosuoja|solskydd/,
    Cleanser: /cleanser|face wash|temizleyici|reinigungsgel|limpiador|nettoyant|detergente viso|limpador|очищающ|غسول|洁面|洗顔|클렌저|puhdistusgeeli|ansiktsrengöring/,
    Moisturizer: /moistur|nemlendirici|feuchtigkeitscreme|hidratante|hydratant|idratante|увлажня|مرطب|保湿|보습|kosteusvoide|fuktkräm/,
    Primer: /primer|praymer|prebase|base de teint|праймер|برايمر|妆前|下地|프라이머|pohjustusvoide/,
  };
  function __askedKinds(e) {
    return Object.keys(__kindKw).filter((t) => __kindKw[t].test(e));
  }
  // ed(alanlar, profil, çantadaki adlar, adet, soru, { buy, ownedKinds })
  // Bütçe çoklu seçimi bir küme: yalnızca seçilen kademeler. Sorulan tür bütçede hiç yoksa
  // en yakın kademeden bir tane gösterilir ve over: true işaretlenir.
  function ed(e, t, n, r = 3, i = ``, x = {}) {
    let a = i.toLowerCase(),
      B = new Set(
        String(t.Budget ?? ``)
          .split(`, `)
          .map((e) => Qu.indexOf(e))
          .filter((e) => e >= 0),
      ),
      bd = (e) => (B.size ? Math.min(...[...B].map((t) => Math.abs(t - Qu.indexOf(e)))) : 0),
      s = n.map((e) => e.toLowerCase()),
      ok = new Set((x.ownedKinds ?? []).map((e) => String(e).toLowerCase())),
      ak = __askedKinds(a),
      c = t[`Skin type`],
      l = t[`Hair type`],
      u = t[`Hair color`],
      np = ![`Skin type`, `Skin tone`, `Undertone`, `Hair type`, `Hair color`, `Eye color`, `Budget`, `Skin concerns`].some(
        (e) => String(t[e] ?? ``).trim(),
      ),
      own = (e) =>
        s.some(
          (t) =>
            t.includes(e.name.toLowerCase()) ||
            e.name.toLowerCase().includes(t),
        ),
      sc = (e) => {
        let t = 0;
        return (
          a &&
            (ak.includes(e.kind) ||
              a.includes(e.kind.toLowerCase().split(` `)[0] ?? ``)) &&
            (t += 6),
          c && e.skin && (t += e.skin.includes(c) ? 2 : -3),
          l && e.hair && (t += e.hair.includes(l) ? 2 : -3),
          e.hairColor && (t += u && e.hairColor.includes(u) ? 4 : -6),
          B.size && (t += 1 - bd(e.tier) * 0.3),
          ok.has(e.kind.toLowerCase()) && (t -= 2),
          { e, score: t }
        );
      },
      all = $u
        .filter((t) => e.includes(t.category))
        .filter((e) => !own(e))
        .filter((e) => !(x.buy && ok.has(e.kind.toLowerCase()))),
      d = all
        .filter((e) => !B.size || B.has(Qu.indexOf(e.tier)))
        .map(sc)
        .filter((e) => e.score > -2),
      f = new Set(),
      p = [];
    // Sorulan tür bütçede yoksa, en yakın kademedeki ürün "bütçenin üstünde" diye öne alınır.
    for (let k of ak)
      if (!d.some((t) => t.e.kind === k)) {
        let t = all
          .filter((e) => e.kind === k)
          .sort((e, t) => bd(e.tier) - bd(t.tier))[0];
        t && d.push({ ...sc(t), over: !0 });
      }
    d.sort((e, t) => t.score - e.score);
    for (let { e, score: __s, over: __o } of d) {
      if (f.has(e.kind)) continue;
      f.add(e.kind);
      let n = Xu(e.kind, t),
        i = n ? Zu[`${e.brand} ${e.name}`]?.[n] : void 0,
        h = n && (e.kind === `Foundation` || e.kind === `Concealer` ? n : I(n));
      if (
        (p.push({
          brand: e.brand,
          name: e.name,
          kind: e.kind,
          category: e.category,
          tier: e.tier,
          why: e.why,
          shade: i ? `${i} (${h})` : h,
          how: qu[e.kind],
          // Örnek uygunluk: eşleştirme puanından türetilir, sıraya göre hafifçe azalır.
          // Profil boşken kişisel yüzde gösterilmez.
          match: np
            ? void 0
            : Math.round(Math.max(58, Math.min(96, 82 + __s * 3 - p.length * 4))),
          ...(np ? { noProfile: !0 } : {}),
          ...(__o ? { over: !0 } : {}),
        }),
        p.length >= r)
      )
        break;
    }
    return p;
  }
''')

# Katalog: uygun fiyatlı allık, kapatıcı, ruj ile far ve eyeliner (gerçek, yaygın ürünler).
p("r18c-catalog", """        why: `Leave-in overnight care for dry hair.`,
      },
    ];""", """        why: `Leave-in overnight care for dry hair.`,
      },
      {
        brand: `e.l.f.`,
        name: `Putty Blush`,
        kind: `Blush`,
        category: `Makeup`,
        tier: `Budget-friendly`,
        why: `A creamy powder blush that blends easily and builds up on every skin tone.`,
      },
      {
        brand: `Maybelline`,
        name: `Instant Age Rewind Eraser Concealer`,
        kind: `Concealer`,
        category: `Makeup`,
        tier: `Budget-friendly`,
        why: `A sponge-tip concealer for under-eyes, in a wide shade range.`,
      },
      {
        brand: `Maybelline`,
        name: `SuperStay Matte Ink`,
        kind: `Lipstick`,
        category: `Makeup`,
        tier: `Budget-friendly`,
        why: `A long-wear liquid lipstick in many shades.`,
      },
      {
        brand: `e.l.f.`,
        name: `Bite-Size Eyeshadow`,
        kind: `Eyeshadow`,
        category: `Makeup`,
        tier: `Budget-friendly`,
        why: `Small sets of coordinated shades, easy to start with.`,
      },
      {
        brand: `NYX Professional Makeup`,
        name: `Epic Ink Liner`,
        kind: `Eyeliner`,
        category: `Makeup`,
        tier: `Budget-friendly`,
        why: `A felt-tip liquid liner with a fine, precise tip.`,
      },
    ];""")
p("r18c-howto", """      Lipstick: `Line just outside the natural edge, fill in, blot once and reapply the centre.`,""", """      Lipstick: `Line just outside the natural edge, fill in, blot once and reapply the centre.`,
      Eyeshadow: `Pat the lid shade on with a flat brush, then blend a deeper shade into the crease with small circles.`,
      Eyeliner: `Draw short dashes along the lash line from the inner corner outward, then join them.`,""")

# ld(): "ne almalıyım" bağlamı, bütçe üstü notu, alt ton ve koyu ten cümleleri, göz rengi cümlesi.
p("r18c-ld-tone", """            : I(
                `For {tone} skin, look for shades named in that family and test along the jaw in daylight.`,
                { tone: __lc(__Ic(`tone`, f)) },
              ),
      );
    }""", """            : I(
                `For {tone} skin, look for shades named in that family and test along the jaw in daylight.`,
                { tone: __lc(__Ic(`tone`, f)) },
              ),
      );
      e === `Olive`
        ? l.push(I(`Olive skin can look grey in pink-based shades; neutral-to-golden shades with a hint of green usually match best.`))
        : e === `Neutral` &&
          l.push(I(`With a neutral undertone you can wear both pink- and golden-based shades; shades marked N are the easiest match.`));
      Ju.includes(f) &&
        l.push(I(`On deep skin, choose a base with a red or golden undertone rather than a grey one, and set it with a powder made for deep tones so it never looks ashy.`));
    }
    {
      // Göz rengi far ve eyeliner önerisine yansır.
      let e = n[`Eye color`]?.trim(),
        t = __eyeFam(e);
      e &&
        t >= 0 &&
        Jc(o).includes(`Makeup`) &&
        l.push(
          I(
            `For {eye} eyes, eyeshadow in {shadow} makes them stand out, and a {liner} liner looks softer than black.`,
            {
              eye: __lc(I(e)),
              shadow: I(__eyeShade.Eyeshadow[t]),
              liner: I(__eyeShade.Eyeliner[t]),
            },
          ),
        );
    }""")
p("r18c-ld-picks", """    let p = r.map((e) => `${e.brand} ${e.name}`),
      m = id.test(a) ? [] : ed(Jc(o), n, p, 3, a);
    return (
      m.length &&
        l.push(
          n.Budget
            ? I(`A few ideas that suit your budget:`)
            : I(`A few well-loved ideas, if you want something new:`),
        ),""", """    let p = r.map((e) => `${e.brand} ${e.name}`),
      __b =
        a.trim().toLowerCase() === String(dl[O]?.[`starter.4`] ?? ul[`starter.4`]).trim().toLowerCase() ||
        a.trim().toLowerCase() === I(ul[`starter.4`]).trim().toLowerCase() ||
        /buy next|what (should|could) i (buy|get|try)|what('s| is) missing|sırada ne|ne almalıyım|ne alayım|was soll ich als nächstes kaufen|qué (debería|puedo) comprar|que (dois|devo|devrais)[- ]je acheter|cosa (dovrei|posso) comprare|o que (devo|posso) comprar|что (мне )?купить|ماذا أشتري|接下来.*买|次に何を買|다음에 뭘 사|mitä (minun )?pitäisi ostaa|vad ska jag köpa/.test(a.toLowerCase()),
      m = id.test(a)
        ? []
        : ed(__b ? __vk() : Jc(o), n, p, 3, a, {
            buy: __b,
            ownedKinds: r.map((e) => e.kind).filter(Boolean),
          }),
      __ov = m.find((e) => e.over),
      __hd = __ov
        ? I(`I couldn’t find a {kind} within your budget, so the closest one is a step above it:`, {
            kind: __lc(I(__ov.kind)),
          })
        : n.Budget
          ? I(`A few ideas that suit your budget:`)
          : I(`A few well-loved ideas, if you want something new:`);
    return (
      m.length && l.push(__hd),""")
p("r18c-ld-hdr", """        let e = m.length ? l.findIndex((e) => e === I(`A few ideas that suit your budget:`) || e === I(`A few well-loved ideas, if you want something new:`)) : -1,""", """        let e = m.length ? l.findIndex((e) => e === __hd) : -1,""")

# Profil boşken çizelgede kişisel yüzde yok; yerine profil ipucu.
p("r18c-pick-hint", """            `${e.brand}-${e.name}`,
          );
        }),
      ],
    });
  }
  // "+" düğmesi""", """            `${e.brand}-${e.name}`,
          );
        }),
        e.some((e) => e.noProfile) &&
          (0, R.jsx)(`p`, {
            className: `pick-table-hint`,
            role: `note`,
            children: I(`Fill in your profile and I’ll show how well each one fits you.`),
          }),
      ],
    });
  }
  // "+" düğmesi""")

# ---------------------------------------------------------------- testler ve seçenekler
p("r18c-concerns", """      `Redness`,
      `Fine lines`,
    ],
    __optThick""", """      `Redness`,
      `Fine lines`,
      `Loss of firmness`,
    ],
    __optThick""")
p("r18c-treat-opts", """    __optTreat = [`Coloured`, `Bleached or highlighted`, `Heat damaged`, `Natural`],""", """    __optTreat = [
      `Coloured`,
      `Bleached or highlighted`,
      `Heat damaged`,
      `Relaxed or texturised`,
      `Permed`,
      `Braids, locs or wigs`,
      `Natural`,
    ],""")
p("r18c-qz-undertone", """            `Look at the veins on your inner wrist in daylight. They look…`,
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
          ],""", """            `Look at the veins on your inner wrist in daylight. They look…`,
            [
              [`Blue or purple`, { Undertone: `Cool` }],
              [`Green`, { Undertone: `Warm` }],
              [`A mix of blue and green`, { Undertone: `Neutral` }],
              [`Green, with a grey-green cast to my skin`, { Undertone: `Olive` }],
              // Koyu tende damarlar çoğu zaman görünmez: bu cevap oy vermez.
              [`I can’t see them clearly`, {}],
            ],
          ],
          [
            `Which jewellery flatters your skin more?`,
            [
              [`Silver`, { Undertone: `Cool` }],
              [`Gold`, { Undertone: `Warm` }],
              [`Both look good`, { Undertone: `Neutral` }],
              [`Both, but my skin can look a little grey or green`, { Undertone: `Olive` }],
            ],
          ],
          [
            `Next to plain white fabric, your skin looks…`,
            [
              [`Pink, rosy or red-brown`, { Undertone: `Cool` }],
              [`Golden, peachy or yellow-brown`, { Undertone: `Warm` }],
              [`Slightly grey, green or ashy`, { Undertone: `Olive` }],
              [`Nothing stands out`, { Undertone: `Neutral` }],
            ],
          ],
          // Her ten derinliğinde işleyen soru.
          [
            `Which colours make your face look brightest?`,
            [
              [`Fuchsia, cobalt or emerald`, { Undertone: `Cool` }],
              [`Orange, mustard or tomato red`, { Undertone: `Warm` }],
              [`Olive, khaki or teal`, { Undertone: `Olive` }],
              [`Both kinds look fine`, { Undertone: `Neutral` }],
            ],
          ],""")
p("r18c-qz-concerns", """          [`Do lines stay when your face is relaxed?`, __yn(`Skin concerns`, `Fine lines`)],""", """          [`Do lines stay when your face is relaxed?`, __yn(`Skin concerns`, `Fine lines`)],
          [
            `Does your skin feel less firm or bouncy than it used to?`,
            __yn(`Skin concerns`, `Loss of firmness`),
          ],""")
p("r18c-qz-scalp", """              [`After two or three days`, { Scalp: `Normal` }],
              [`Rarely, but my scalp feels dry, itchy or flaky`, { Scalp: `Dry or flaky` }],""", """              [`After two or three days`, { Scalp: `Normal` }],
              // Seyrek yıkamak tek başına kuru saç derisi demek değil.
              [`Not for days, and my scalp feels fine`, { Scalp: `Normal` }],
              [`Rarely, but my scalp feels dry, itchy or flaky`, { Scalp: `Dry or flaky` }],""")
p("r18c-qz-treat", """            `Do you straighten or curl it with heat most days, or do the ends snap and split?`,
            __yn(`Hair treatment`, `Heat damaged`),
          ],""", """            `Do you straighten or curl it with heat most days, or do the ends snap and split?`,
            __yn(`Hair treatment`, `Heat damaged`),
          ],
          [
            `Do you use a relaxer, texturiser or perm?`,
            __yn(`Hair treatment`, `Relaxed or texturised`),
          ],
          [
            `Do you often wear braids, locs, twists or wigs?`,
            __yn(`Hair treatment`, `Braids, locs or wigs`),
          ],""")
p("r18c-qz-result", """      let c = {},
        best = ``,
        top = -1;
      for (let a of t)
        k in a && ((c[a[k]] = (c[a[k]] || 0) + 1), c[a[k]] > top && ((top = c[a[k]]), (best = a[k])));
      n[k] = best;""", """      let c = {},
        best = ``,
        top = -1;
      for (let a of t)
        k in a && ((c[a[k]] = (c[a[k]] || 0) + 1), c[a[k]] > top && ((top = c[a[k]]), (best = a[k])));
      // Eşitlik: alt tonda zeytin işareti varsa Zeytin, yoksa Nötr; sonuç ekranı bunu söyler.
      let tied = Object.keys(c).filter((e) => c[e] === top);
      k === `Undertone` &&
        tied.length > 1 &&
        ((best = tied.includes(`Olive`) ? `Olive` : `Neutral`),
        Object.defineProperty(n, `__mixed`, { value: !0 }));
      n[k] = best;""")
p("r18c-qz-mixed", """                            : (0, R.jsx)(`strong`, { children: I(`Nothing stood out`) }),""", """                            : (0, R.jsx)(`strong`, { children: I(`Nothing stood out`) }),
                          s?.__mixed &&
                            (0, R.jsx)(`small`, {
                              className: `unsure-mixed`,
                              children: I(`Your answers were mixed, so this is the closest fit. You can change it above.`),
                            }),""")

# Tek seçimli çip: yeniden dokunmak seçimi silmez; temizlemek için "Clear".
p("r18c-radio", """            "aria-checked": n === e,
            className: `chip ${n === e ? `is-picked` : ``}`,
            onClick: () => r(n === e ? `` : e),
            children: I(e),
          },
          e,
        ),
      ),
    });
  }""", """            "aria-checked": n === e,
            className: `chip ${n === e ? `is-picked` : ``}`,
            onClick: () => r(e),
            children: I(e),
          },
          e,
        ),
      ).concat(
        n
          ? [
              (0, R.jsx)(
                `button`,
                {
                  type: `button`,
                  className: `chip-clear`,
                  "aria-label": `${I(`Clear`)}: ${e}`,
                  onClick: () => r(``),
                  children: I(`Clear`),
                },
                `__clear`,
              ),
            ]
          : [],
      ),
    });
  }""")

# Saç rengi aileleri: koyu kahve kahvede, koyu sarı sarıda. Sekme yalnızca aileyi değiştirir;
# ton kaydırıcıda seçilir. Seçim yokken hiçbir aile seçili görünmez.
p("r18c-hairfam", """    [`Black`, [`Black`, `Soft black`, `Dark brown`]],
    [`Brunette`, [`Brown`, `Light brown`, `Dark blonde`]],
    [`Blonde`, [`Blonde`, `Light blonde`, `Platinum`]],""", """    [`Black`, [`Black`, `Soft black`]],
    [`Brunette`, [`Dark brown`, `Brown`, `Light brown`]],
    [`Blonde`, [`Dark blonde`, `Blonde`, `Light blonde`, `Platinum`]],""")
p("r18c-hairsw", """    let h = F.findIndex((e) => e[1].includes(n)),
      [a, o] = (0, y.useState)(h >= 0 ? h : D),
      c = h >= 0 ? h : a,
      t = F[c][1].map((n) => S.find((e) => e.name === n)).filter(Boolean);""", """    let h = F.findIndex((e) => e[1].includes(n)),
      [a, o] = (0, y.useState)(h >= 0 ? h : -1),
      c = a,
      t = F[c < 0 ? D : c][1].map((n) => S.find((e) => e.name === n)).filter(Boolean);
    // Değer dışarıdan değişirse (test, temizle) sekme de onu izler.
    (0, y.useEffect)(() => {
      h >= 0 ? o(h) : n || o(-1);
    }, [n]);""")
p("r18c-hairsw-tab", """                onClick: () => {
                  o(i), i !== c && r(e[1][Math.floor((e[1].length - 1) / 2)]);
                },""", """                onClick: () => {
                  o(i);
                },""")

# ---------------------------------------------------------------- profil: kaydetmeden kapatma
# Kaydedilmiş profille taslak arasında fark var mı (gizli "__" alanları sayılmaz).
p("r18c-dirty-fn", """  function Tl({
    draft: e,""", """  function __profDirty(e, t) {
    let n = (e) => String(e ?? ``).trim();
    return [...new Set([...Object.keys(e || {}), ...Object.keys(t || {})])]
      .filter((e) => !e.startsWith(`__`))
      .some((r) => n(e?.[r]) !== n(t?.[r]));
  }
  function Tl({
    draft: e,""")
p("r18c-dirty-state", """      [Tt, Et] = (0, y.useState)(Lc),""", """      [Tt, Et] = (0, y.useState)(Lc),
      [__ask, __setAsk] = (0, y.useState)(!1),""")
p("r18c-dirty-open", """      We(e), ce(null), N(!1), e === `profile` && Et(St);""", """      We(e), ce(null), N(!1), e === `profile` && (Et(St), __setAsk(!1));""")
p("r18c-dirty-close", """                onOpenChange: (e) => {
                  e || We(null);
                },""", """                onOpenChange: (e) => {
                  // Profilde kaydedilmemiş değişiklik varsa önce sor; soru açıkken Escape düzenlemeye döner.
                  e ||
                    (z === `profile` && __ask
                      ? __setAsk(!1)
                      : z === `profile` && __profDirty(Tt, St)
                        ? __setAsk(!0)
                        : We(null));
                },""")
p("r18c-dirty-ask", """                            faceShape: be?.shape,
                          }),""", """                            faceShape: be?.shape,
                          }),
                        z === `profile` &&
                          __ask &&
                          (0, R.jsx)(`div`, {
                            className: `leave-ask`,
                            role: `alertdialog`,
                            "aria-modal": `true`,
                            "aria-labelledby": `leave-ask-title`,
                            "aria-describedby": `leave-ask-desc`,
                            children: (0, R.jsxs)(`div`, {
                              className: `leave-ask-card`,
                              children: [
                                (0, R.jsx)(`h3`, {
                                  id: `leave-ask-title`,
                                  children: I(`Save your changes?`),
                                }),
                                (0, R.jsx)(`p`, {
                                  id: `leave-ask-desc`,
                                  children: I(`You changed your profile. If you close now, those changes are lost.`),
                                }),
                                (0, R.jsxs)(`div`, {
                                  className: `leave-ask-actions`,
                                  children: [
                                    (0, R.jsx)(q, {
                                      variant: `ghost`,
                                      type: `button`,
                                      onClick: () => {
                                        __setAsk(!1), We(null);
                                      },
                                      children: I(`Discard`),
                                    }),
                                    (0, R.jsxs)(q, {
                                      type: `button`,
                                      autoFocus: !0,
                                      onClick: () => {
                                        __setAsk(!1), Pn();
                                      },
                                      children: [(0, R.jsx)(U, {}), I(`Save`)],
                                    }),
                                  ],
                                }),
                                (0, R.jsx)(`button`, {
                                  type: `button`,
                                  className: `unsure-link leave-ask-back`,
                                  onClick: () => __setAsk(!1),
                                  children: I(`Keep editing`),
                                }),
                              ],
                            }),
                          }),""")

# ---------------------------------------------------------------- ürün ekle: anlamsız ad
p("r18c-add-state", """      [b, x] = (0, y.useState)({});""", """      [b, x] = (0, y.useState)({}),
      // Tanınmayan ad: alan sorulana kadar bekleyen ürün.
      [__pend, __setPend] = (0, y.useState)(null),
      __addPend = (e) => {
        let n = {
          id: Rl(),
          brand: __pend.brand,
          name: __pend.name,
          kind: __pend.kind,
          category: e,
          notes: ``,
        };
        t(n), m((e) => [n.id, ...e].slice(0, 4)), u(``), __setPend(null);
      };""")
p("r18c-add-check", """        if (n.length < 2) {
          g(
            `Type at least two characters, for example a brand and product name.`,
          );
          return;
        }""", """        if (n.length < 2) {
          g(
            `Type at least two characters, for example a brand and product name.`,
          );
          return;
        }
        // Harf içermeyen ya da tek harfli girişler ürün adı sayılmaz.
        if ((n.match(/\\p{L}/gu) ?? []).length < 2) {
          g(`That doesn’t look like a product name. Type the name from the pack.`);
          return;
        }""")
p("r18c-add-unknown", """          let r = await Q(n, e),
            a = (e, t) => `${e} ${t}`.toLowerCase().replace(/\\s+/g, ` `).trim();""", """          let r = await Q(n, e),
            a = (e, t) => `${e} ${t}`.toLowerCase().replace(/\\s+/g, ` `).trim();
          // Cihazda tanınmadıysa (bilinen marka yok, tür yok) önce alanı sor; marka = ad tekrarı olmasın.
          if (
            r.source === `local` &&
            r.kind === `Beauty product` &&
            ![...jl].some((e) => n.toLowerCase().includes(e.toLowerCase()))
          ) {
            let e = !/\\s/.test(n.trim());
            __setPend({
              brand: e ? `` : r.brand,
              name: e ? Fl(n) : r.name,
              kind: `Beauty product`,
            });
            return;
          }""")
p("r18c-add-typing", """                u(e.target.value), h && g(``);""", """                u(e.target.value), h && g(``), __pend && __setPend(null);""")
p("r18c-add-ask", """        h &&
          (0, R.jsx)(`p`, {
            className: `form-error`,
            role: `alert`,
            children: I(h),
          }),""", """        h &&
          (0, R.jsx)(`p`, {
            className: `form-error`,
            role: `alert`,
            children: I(h),
          }),
        __pend &&
          (0, R.jsxs)(`div`, {
            className: `adder-ask`,
            role: `group`,
            "aria-labelledby": `adder-ask-q`,
            children: [
              (0, R.jsx)(`p`, {
                id: `adder-ask-q`,
                role: `status`,
                children: I(`I don’t recognise “{name}”. Which area is it for?`, {
                  name: `${__pend.brand} ${__pend.name}`.trim(),
                }),
              }),
              (0, R.jsx)(`div`, {
                className: `chip-row`,
                children: __vk().map((e) =>
                  (0, R.jsx)(
                    `button`,
                    {
                      type: `button`,
                      className: `chip`,
                      onClick: () => __addPend(e),
                      children: I(e),
                    },
                    e,
                  ),
                ),
              }),
              (0, R.jsx)(`button`, {
                type: `button`,
                className: `unsure-link`,
                onClick: () => __setPend(null),
                children: I(`Cancel`),
              }),
            ],
          }),""")
