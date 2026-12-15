# 18. tur (a) — 100 sanal kullanıcı testinin düzeltmeleri. patches.py içinden exec ile çalışır.
# Alan: dil, çeviri ve sağdan sola düzen.
# - İlk açılış cihaz/tarayıcı dilinde (ll() artık kullanılıyor); desteklenmeyen dilde İngilizce.
# - Seçilen dil "hatırla" ayarından bağımsız olarak adorn:lang anahtarında saklanır (Skip sonrası kaybolmaz).
# - Onboarding'in ilk ekranında küçük bir dil seçici.
# - Son indirilen çeviri dosyası cihazda saklanır (çevrimdışı ve ilk kare için).
# - Bağlamlı çeviri (tone:Light gibi), yerel liste ayracı ve bağlaç (Intl.ListFormat).
# - Fondöten/allık/ruj ton metinleri çevrilir; ten tonu adları profil özetinde de çevrilir.
# - Arapça (RTL) için birkaç işaretleme: kredi ödülü "+4" yalıtımı, API anahtarı alanı LTR.

# ---------------------------------------------------------------- çeviri yardımcıları
p("r18a-l10n-helpers", """  function I(e, t) {
    if (!e || O === `en`) return le(e, t);
    if (ie) return `⟪${le(e, t)}⟫`;
    let n = ae[e] ?? k[e];
    return typeof n == `string` ? le(n, t) : (me(e, !1), le(e, t));
  }
""", """  function I(e, t) {
    if (!e || O === `en`) return le(e, t);
    if (ie) return `⟪${le(e, t)}⟫`;
    let n = ae[e] ?? k[e];
    return typeof n == `string` ? le(n, t) : (me(e, !1), le(e, t));
  }
  // 18a: bağlamlı çeviri. Önce "bağlam:metin" anahtarına bakar (ör. tone:Light = ten tonu olarak "Light"),
  // yoksa düz I() kullanılır. Aynı İngilizce sözcüğün farklı anlamları böylece ayrı çevrilir.
  function __Ic(c, e, t) {
    if (!e || O === `en` || ie) return I(e, t);
    let n = k[`${c}:${e}`];
    return typeof n == `string` ? le(n, t) : I(e, t);
  }
  // 18a: yerel liste ayracı (ja/zh "、", ar "، ", diğerleri ", ")
  function __sep() {
    return O === `ja` || O === `zh` ? `、` : O === `ar` ? `، ` : `, `;
  }
  // 18a: yerel "a, b ve c" bağlacı; İngilizcede eski biçim ("a, b and c") korunur
  function __list(e) {
    let t = e.filter((e) => e != null && e !== ``).map(String);
    if (t.length <= 1) return t.join(``);
    if (O !== `en`)
      try {
        return new Intl.ListFormat(O, { style: `long`, type: `conjunction` }).format(t);
      } catch {}
    return `${t.slice(0, -1).join(__sep())} and ${t[t.length - 1]}`;
  }
""")

# ---------------------------------------------------------------- çeviri dosyası cihazda saklanır
p("r18a-l10n-store", """  function __adornL10n(e) {
    if (__adornStatic[e]) return __adornStatic[e];
    if (typeof fetch < `u` && !__adornStatic[`__busy_` + e]) {
      __adornStatic[`__busy_` + e] = 1;
      fetch(`l10n/${e}.json`)
        .then((t) => (t.ok ? t.json() : null))
        .then((t) => {
          if (!t) return;
          (__adornStatic[e] = t), O === e && (Object.assign(k, t), F());
        })
        .catch(() => {
          __adornStatic[`__busy_` + e] = 0;
        });
    }
    return {};
  }""", """  // 18a: son indirilen çeviri dosyası cihazda tutulur (yalnızca seçili dil); çevrimdışı ve
  // dosya henüz gelmemişken ilk karede bu kopya kullanılır.
  var __l10nKey = (e) => `adorn:l10n:static:${e}`;
  function __l10nCached(e) {
    try {
      let t = window.localStorage.getItem(__l10nKey(e));
      return t ? JSON.parse(t) : null;
    } catch {
      return null;
    }
  }
  function __l10nKeep(e, t) {
    try {
      let n = window.localStorage;
      for (let t = n.length - 1; t >= 0; t--) {
        let r = n.key(t);
        r && r.indexOf(`adorn:l10n:static:`) === 0 && r !== __l10nKey(e) && n.removeItem(r);
      }
      n.setItem(__l10nKey(e), JSON.stringify(t));
    } catch {}
  }
  function __adornL10n(e) {
    if (__adornStatic[e]) return __adornStatic[e];
    if (typeof fetch < `u` && !__adornStatic[`__busy_` + e]) {
      __adornStatic[`__busy_` + e] = 1;
      fetch(`l10n/${e}.json`)
        .then((t) => (t.ok ? t.json() : null))
        .then((t) => {
          if (!t) return;
          (__adornStatic[e] = t),
            __l10nKeep(e, t),
            O === e && (Object.assign(k, t), F());
        })
        .catch(() => {
          __adornStatic[`__busy_` + e] = 0;
        });
    }
    return (typeof window < `u` && __l10nCached(e)) || {};
  }""")

# ---------------------------------------------------------------- cihaz dili ve kayıtlı dil
p("r18a-lang-store", """  function ll() {
    if (typeof navigator > `u`) return `en`;
    for (let e of navigator.languages ?? [navigator.language]) {
      let t = e.slice(0, 2).toLowerCase();
      if (sl(t)) return t;
    }
    return `en`;
  }""", """  function ll() {
    if (typeof navigator > `u`) return `en`;
    for (let e of navigator.languages ?? [navigator.language]) {
      let t = e.slice(0, 2).toLowerCase();
      if (sl(t)) return t;
    }
    return `en`;
  }
  // 18a: seçilen dil "hatırla" ayarından bağımsız, ayrı bir anahtarda saklanır.
  // Kayıt yoksa cihaz/tarayıcı dili (ll), o da desteklenmiyorsa İngilizce.
  function __langSaved() {
    try {
      let e = window.localStorage.getItem(`adorn:lang`);
      return sl(e) ? e : null;
    } catch {
      return null;
    }
  }
  function __langSave(e) {
    try {
      sl(e) && window.localStorage.setItem(`adorn:lang`, e);
    } catch {}
  }
  function __langInit() {
    return __langSaved() ?? ll();
  }""")

p("r18a-lang-init", """      [we, Te] = (0, y.useState)(`en`);""",
  """      [we, Te] = (0, y.useState)(__langInit);""")

p("r18a-lang-restore", """            Te(sl(o?.preferences?.language) ? o.preferences.language : `en`),""",
  """            Te(
              __langSaved() ??
                (sl(o?.preferences?.language) ? o.preferences.language : ll()),
            ),""")

p("r18a-lang-settings", """                                          let t = e.target.value;
                                          Te(t), $t({ language: t });""",
  """                                          let t = e.target.value;
                                          Te(t), $t({ language: t }), __langSave(t);""")

# ---------------------------------------------------------------- onboarding dil seçici
p("r18a-ob-props", """  function ku({ onDone: e, onSkip: t }) {""",
  """  function ku({ onDone: e, onSkip: t, lang: __lang, onLang: __onLang }) {""")

p("r18a-ob-picker", """                    "aria-label": I(`Back`),
                    children: (0, R.jsx)(po, {}),
                  })
                : (0, R.jsx)(`span`, {}),
              n > 0 &&
                (0, R.jsx)(`span`, {
                  className: `onboarding-steps`,""", """                    "aria-label": I(`Back`),
                    children: (0, R.jsx)(po, {}),
                  })
                : __onLang
                  ? // 18a: ilk ekranda küçük dil seçici (yerel seçim listesi açılır)
                    (0, R.jsxs)(`label`, {
                      className: `onboarding-lang`,
                      children: [
                        (0, R.jsxs)(`svg`, {
                          viewBox: `0 0 24 24`,
                          "aria-hidden": `true`,
                          children: [
                            (0, R.jsx)(`circle`, { cx: 12, cy: 12, r: 9 }),
                            (0, R.jsx)(`path`, {
                              d: `M3 12h18M12 3c2.6 2.6 3.9 5.6 3.9 9s-1.3 6.4-3.9 9c-2.6-2.6-3.9-5.6-3.9-9s1.3-6.4 3.9-9z`,
                            }),
                          ],
                        }),
                        (0, R.jsx)(`span`, {
                          "aria-hidden": `true`,
                          children: (ol.find((e) => e.code === __lang) ?? ol[0]).name,
                        }),
                        (0, R.jsx)(`select`, {
                          "aria-label": I(`Language`),
                          value: __lang,
                          onChange: (e) => __onLang(e.target.value),
                          children: ol.map((e) =>
                            (0, R.jsx)(
                              `option`,
                              { value: e.code, lang: e.code, children: e.name },
                              e.code,
                            ),
                          ),
                        }),
                      ],
                    })
                  : (0, R.jsx)(`span`, {}),
              n > 0 &&
                (0, R.jsx)(`span`, {
                  className: `onboarding-steps`,""")

p("r18a-ob-pass", """                (0, R.jsx)(ku, {
                  onDone: In,
                  onSkip: () => {""", """                (0, R.jsx)(ku, {
                  onDone: In,
                  lang: we,
                  onLang: (t) => {
                    sl(t) && (Te(t), $t({ language: t }), __langSave(t));
                  },
                  onSkip: () => {""")

# ---------------------------------------------------------------- yerel liste ayracı ve bağlaç
p("r18a-list-cd", """  function cd(e) {
    return e.length <= 1
      ? e.join(``)
      : `${e.slice(0, -1).join(`, `)} and ${e[e.length - 1]}`;
  }""", """  function cd(e) {
    // 18a: "a, b and c" dile göre (Intl.ListFormat)
    return __list(e);
  }""")

p("r18a-list-bag", """                                children: [e.brand, I(e.kind || e.category)]
                                  .filter(Boolean)
                                  .join(`, `),""", """                                children: [e.brand, I(e.kind || e.category)]
                                  .filter(Boolean)
                                  .join(__sep()),""")

p("r18a-list-tone", """      l = [e[`Skin tone`], c ? e[`Second skin tone`] : ``]
        .filter(Boolean)
        .join(` and `);""", """      // 18a: ten tonu adları çevrilir ve dile göre "ve" ile birleşir
      l = __list(
        [e[`Skin tone`], c ? e[`Second skin tone`] : ``]
          .filter(Boolean)
          .map((e) => __Ic(`tone`, e)),
      );""")

p("r18a-list-skin", """            [e[`Skin type`], e[`Sensitive skin`] ? `sensitive` : ``]
              .filter(Boolean)
              .join(`, `) || void 0,""", """            [e[`Skin type`], e[`Sensitive skin`] ? `sensitive` : ``]
              .filter(Boolean)
              .map((e) => I(e))
              .join(__sep()) || void 0,""")

p("r18a-list-hair", """            [e[`Hair type`], e[`Hair thickness`], e[`Hair color`]]
              .filter(Boolean)
              .map((e) => I(e))
              .join(`, `) || void 0,""", """            [e[`Hair type`], e[`Hair thickness`], e[`Hair color`]]
              .filter(Boolean)
              .map((e) => I(e))
              .join(__sep()) || void 0,""")

p("r18a-list-scalp", """            [e.Scalp, e[`Hair treatment`]]
              .filter(Boolean)
              .flatMap((e) => e.split(`, `))
              .map((e) => I(e))
              .join(`, `) || void 0,""", """            [e.Scalp, e[`Hair treatment`]]
              .filter(Boolean)
              .flatMap((e) => e.split(`, `))
              .map((e) => I(e))
              .join(__sep()) || void 0,""")

p("r18a-list-makeup", """            [e[`Makeup style`], e[`Preferred finish`], e[`Makeup experience`]]
              .filter(Boolean)
              .join(`, `) || void 0,""", """            [e[`Makeup style`], e[`Preferred finish`], e[`Makeup experience`]]
              .filter(Boolean)
              .map((e) => I(e))
              .join(__sep()) || void 0,""")

p("r18a-list-pick", """            a = [e.kind && I(e.kind), e.tier && I(e.tier)]
              .filter(Boolean)
              .join(`, `);""", """            a = [e.kind && I(e.kind), e.tier && I(e.tier)]
              .filter(Boolean)
              .join(__sep());""")

p("r18a-list-hairreply", """      d = [n[`Hair type`], n[`Hair color`]]
        .map((e) => e?.trim())
        .filter(Boolean)
        .map((e) => I(e))
        .join(`, `)""", """      d = [n[`Hair type`], n[`Hair color`]]
        .map((e) => e?.trim())
        .filter(Boolean)
        .map((e) => I(e))
        .join(__sep())""")

# ---------------------------------------------------------------- ten tonu adları ve ton metinleri
p("r18a-tone-scale", """              children: u ? I(u.name) : I(`Slide to the shade closest to yours`),""",
  """              children: u ? __Ic(`tone`, u.name) : I(`Slide to the shade closest to yours`),""")

p("r18a-tone-reply2", """              { a: __lc(I(f)), b: __lc(I(t)) },""",
  """              { a: __lc(__Ic(`tone`, f)), b: __lc(__Ic(`tone`, t)) },""")
p("r18a-tone-reply1", """                { tone: __lc(I(f)), undertone: __lc(I(e)) },""",
  """                { tone: __lc(__Ic(`tone`, f)), undertone: __lc(I(e)) },""")
p("r18a-tone-reply0", """                { tone: __lc(I(f)) },""",
  """                { tone: __lc(__Ic(`tone`, f)) },""")

p("r18a-shade-show", """                  children: [I(`Shade:`), ` `, e.shade],""",
  """                  children: [I(`Shade:`), ` `, __shadeL(e.shade)],""")

# Xu() İngilizce ton metni üretir (Zu eşlemesi de bu metinlere bakar); çeviri yalnızca gösterirken yapılır.
p("r18a-shade-fn", """  function Xu(e, t) {""", """  // 18a: ürün kartındaki ton metnini ("Porcelain range with a cool undertone", "Puff (soft pink)") çevirir
  function __shadeL(e) {
    if (!e || O === `en`) return e;
    let t = /^(.+) \\((.+)\\)$/.exec(e);
    if (t) return `${t[1]} (${__shadeL(t[2])})`;
    t = /^(.+?) range(?: with a (\\w+) undertone)?(; one shade lighter for under-eyes)?$/.exec(e);
    if (t) {
      let n = t[1] === `your` ? null : __lc(__Ic(`tone`, t[1])),
        r = t[2] ? __lc(I(t[2][0].toUpperCase() + t[2].slice(1))) : null,
        i = n
          ? r
            ? I(`{tone} range with a {undertone} undertone`, { tone: n, undertone: r })
            : I(`{tone} range`, { tone: n })
          : r
            ? I(`Your range with a {undertone} undertone`, { undertone: r })
            : I(`Your range`);
      return t[3] ? `${i}; ${I(`one shade lighter for under-eyes`)}` : i;
    }
    return I(e);
  }
  function Xu(e, t) {""")

# ---------------------------------------------------------------- RTL: API anahtarı alanı her zaman soldan sağa
p("r18a-rtl-apikey", """                  placeholder: `sk-ant-…`,""", """                  placeholder: `sk-ant-…`,
                  dir: `ltr`,""")

# ---------------------------------------------------------------- İngilizce kaynak: eksik fiil
p("r18a-en-slide", """            `Slide or tap to what fits you. Anything you leave empty stays unknown; Adorn never assumes it.`,""",
  """            `Slide or tap to choose what fits you. Anything you leave empty stays unknown; Adorn never assumes it.`,""")

# ---------------------------------------------------------------- Rusça yerleşik sözlük: "вы" yerine uygulama geneliyle aynı "ты"
for _ad, _eski, _yeni in [
    ("welcome", "`Делитесь только тем, чем хотите. Профиль можно изменить в любой момент.`", "`Делись только тем, чем хочешь. Профиль можно изменить в любой момент.`"),
    ("composer", "`Спросите Adorn`", "`Спроси Adorn`"),
    ("sample", "`Примеры ответов. Подключите Claude для живых ответов.`", "`Примеры ответов. Подключи Claude для живых ответов.`"),
    ("history", "`Ваши разговоры`", "`Твои разговоры`"),
    ("swipe", "`Смахните влево, чтобы удалить`", "`Смахни влево, чтобы удалить`"),
    ("tip", "`Нажмите на карточку, чтобы начать чат`", "`Нажми на карточку, чтобы начать чат`"),
    ("open", "`Нажмите, чтобы открыть`", "`Нажми, чтобы открыть`"),
    ("profile", "`Расскажите Adorn о себе`", "`Расскажи Adorn о себе`"),
    ("bag", "`Ваша косметичка`", "`Твоя косметичка`"),
    ("name", "`Как Adorn к вам обращаться?`", "`Как Adorn к тебе обращаться?`"),
]:
    p("r18a-ru-" + _ad, _eski, _yeni)

# ---------------------------------------------------------------- Türkçe yerleşik sözlük: kelimesi kelimesine çeviri
p("r18a-tr-postmakeup", """        "desc.Post-Makeup": `Günü nazikçe çöz, sonra cildine bak.`,""",
  """        "desc.Post-Makeup": `Günün makyajını nazikçe temizle, sonra cildine bak.`,""")
