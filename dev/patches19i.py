# 19. tur (i) — ikinci test turunda kalan sorunların düzeltmeleri. patches.py içinden exec ile çalışır.
# Alan: gizlilik, seri, kredi.
# - Ayarlar'daki "Bağlandı" ve "Yapay zekâ veri paylaşımı" satırları gerçek durumu söyler
#   (anahtar var ama onay yoksa örnek cevap; onay var ama canlı bağlantı yoksa hiçbir şey gitmez).
# - Anahtarın yalnızca bu tarayıcıda durduğu ve kalıcı çözümün sunucu olduğu Ayarlar'da yazar.
# - Hesap silme: kredi sayacının kötüye kullanımı önlemek için cihazda kaldığı açıkça yazar;
#   henüz olmayan Apple/Google giriş bağlantısı yalnızca giriş yapılandırılmışsa listelenir.
# - Kredi bütünlüğü: kazanılan ödüller (bn) ayrı tutulur, kayıt basit bir sağlama ile imzalanır;
#   günlük tamamlama yalnızca 12'ye kadardır, 12 üstü yalnızca kazanılmış ödüllerden gelir.
# - Ana ekranda seri çipi (alev + gün), dokununca seri sayfası; 0 günde gizli.
# - Olgun cilt için 30 günlük "Firm & radiant skin" programı.

# ---------------------------------------------------------------- Ayarlar: canlı cevap durumu
p("i19-claudekey-state", """  function __ClaudeKey() {
    let e = () => {""", """  function __ClaudeKey() {
    let __ok = __useAiOk(),
      e = () => {""")
p("i19-claudekey-text", """              children: t
                ? I(`Connected. Replies are live.`)
                : I(`Paste an Anthropic API key to get live replies. It is stored only on this device.`),
            }),""", """              children: t
                ? __ok
                  ? I(`Connected. Replies are live.`)
                  : I(`Key saved. Replies stay sample replies until you turn on AI data sharing under Data & privacy.`)
                : I(`Paste an Anthropic API key to get live replies. It is stored only on this device.`),
            }),
            // Anahtar tarayıcıda düz metin durur; yayında kalıcı çözüm anahtarı sunucuda tutmaktır
            (0, R.jsx)(`small`, {
              className: `claude-key-note`,
              children: I(`For testing only: the key is kept in this browser. In the published app, the key lives on Adorn’s server.`),
            }),""")

# ---------------------------------------------------------------- Ayarlar: veri paylaşımı durumu
p("i19-ai-share-text", """                  children: t
                    ? I(`On. Your messages are sent to Anthropic (Claude API) to write replies.`)
                    : I(`Off. The assistant asks for your consent before anything is sent.`),""", """                  children: t
                    ? // Canlı bağlantı (sunucu ya da anahtar) yoksa onay olsa bile hiçbir şey gönderilmez
                      __cfg().api?.baseUrl ||
                      (() => {
                        try {
                          return !!localStorage.getItem(`adorn:claude-key`);
                        } catch {
                          return !1;
                        }
                      })()
                      ? I(`On. Your messages are sent to Anthropic (Claude API) to write replies.`)
                      : I(`On, but live answers aren’t connected, so nothing is sent. Adorn uses sample replies.`)
                    : I(`Off. The assistant asks for your consent before anything is sent.`),""")

# ---------------------------------------------------------------- gizlilik politikası: veri sorumlusu ve kredi sayacı
p("i19-privacy-counter", """            I(`Without live answers, nothing is sent: Adorn shows built-in sample replies.`),
            I(
              `Voice input uses""", """            I(`Without live answers, nothing is sent: Adorn shows built-in sample replies.`),
            I(
              `“Delete account” removes your personal data. A small credit counter (your balance and today’s free-credit use) stays on this device to prevent misuse of free credits. It contains nothing about you.`,
            ),
            e.controllerName &&
              I(`Data controller: {name}`, {
                name: [e.controllerName, e.controllerAddress].filter(Boolean).join(`, `),
              }),
            I(
              `Voice input uses""")
p("i19-privacy-filter", """            I(`Adorn is meant for people aged 16 and over.`),
          ],""", """            I(`Adorn is meant for people aged 16 and over.`),
          ].filter(Boolean),""")

# ---------------------------------------------------------------- hesap silme metinleri
p("i19-delete-done", """                  children: I(`All of your Adorn data is gone. Adorn will start fresh.`),""",
  """                  children: I(
                    `Your personal data is gone. Only a small credit counter stays on this device to prevent misuse of free credits. Adorn will start fresh.`,
                  ),""")
p("i19-delete-lead", """                    `This permanently deletes your Adorn account and all of its data. This can’t be undone.`,""",
  """                    `This permanently deletes your Adorn account and your personal data. This can’t be undone.`,""")
p("i19-delete-signin", """                    (0, R.jsx)(`li`, { children: I(`The link to your Apple or Google sign-in`) }),""",
  """                    // Giriş henüz yoksa bağlantısı da yoktur: yalnızca giriş yapılandırılmışsa listelenir
                    (__cfg().auth?.googleClientId || __cfg().auth?.appleClientId) &&
                      (0, R.jsx)(`li`, { children: I(`The link to your Apple or Google sign-in`) }),""")
p("i19-delete-keep", """                    `Your credit balance and today’s free-credit use stay on this device, so deleting doesn’t reset them.`,""",
  """                    `A small credit counter (your balance and today’s free-credit use) stays on this device to prevent misuse of free credits, so deleting doesn’t reset it.`,""")

# ---------------------------------------------------------------- kredi bütünlüğü
# DİKKAT: Sağlama yalnızca caydırıcıdır; kodu okuyan biri yine imzalı kayıt yazabilir.
# Kalıcı çözüm bakiyenin ve kazanılan ödüllerin sunucuda tutulmasıdır.
p("i19-credit-sig", """  // Tamsayı değilse varsayılan, değilse 0..üst sınır aralığına kırp
  function __crInt(e, t, n) {""", """  // Kredi kaydının basit sağlaması (FNV-1a): elle yazılan bakiye imzasız kalır
  function __crSig(e, t, n) {
    let r = `${e}|${t}|${n}|adorn-cr-1`,
      i = 2166136261;
    for (let e = 0; e < r.length; e++) (i ^= r.charCodeAt(e)), (i = Math.imul(i, 16777619) >>> 0);
    return i.toString(36);
  }
  // Tamsayı değilse varsayılan, değilse 0..üst sınır aralığına kırp
  function __crInt(e, t, n) {""")
p("i19-credit-read", """    let a = __crInt(n.bal, __CR_DAILY, __CR_MAX),
      o = typeof n.day == `string` ? n.day : e,""", """    let a = __crInt(n.bal, __CR_DAILY, __CR_MAX),
      // bn: henüz harcanmamış kazanılmış ödüller. 12 üstü bakiye yalnızca bunlardan gelebilir.
      __bn = __crInt(n.bn, 0, __CR_MAX);
    // İmzasız ya da bozuk kayıt: kazanılmış ödül yok sayılır, bakiye günlük tavana çekilir
    n.sg !== __crSig(n.bal, n.bn, n.day) && ((__bn = 0), (a = Math.min(a, __CR_DAILY)));
    a = Math.min(a, __CR_DAILY + __bn);
    let o = typeof n.day == `string` ? n.day : e,""")
p("i19-credit-roll", """    return (__crS =
      !c && o !== e
        ? { bal: Math.max(a, __CR_DAILY), day: e, tasks: {}, seen: Math.max(s, t) }
        : { bal: a, day: o, tasks: r, seen: Math.max(s, t) });""", """    // Yeni gün: günlük tamamlama yalnızca 12'ye; üstü kazanılmış ödül olarak devreder
    return (__crS =
      !c && o !== e
        ? { bal: Math.max(a, __CR_DAILY), bn: Math.max(0, a - __CR_DAILY), day: e, tasks: {}, seen: Math.max(s, t) }
        : { bal: a, bn: __bn, day: o, tasks: r, seen: Math.max(s, t) });""")
p("i19-credit-save", """    __crS = { ...e, bal: __crInt(e.bal, 0, __CR_MAX), seen: Math.max(e.seen || 0, Date.now()) };
    try {""", """    __crS = { ...e, bal: __crInt(e.bal, 0, __CR_MAX), bn: __crInt(e.bn, 0, __CR_MAX), seen: Math.max(e.seen || 0, Date.now()) };
    __crS.sg = __crSig(__crS.bal, __crS.bn, __crS.day);
    try {""")
p("i19-credit-spend", """    __crSave({ ...t, bal: n }), window.dispatchEvent(new CustomEvent(`adorn:spent`, { detail: e }));""",
  """    __crSave({ ...t, bal: n, bn: Math.min(t.bn || 0, Math.max(0, n - __CR_DAILY)) }),
      window.dispatchEvent(new CustomEvent(`adorn:spent`, { detail: e }));""")
p("i19-credit-refund", """    __crSave({ ...t, bal: t.bal + e });
  }""", """    // İade yalnızca az önce harcananı geri verir; 12'nin üstüne çıkan kısım kazanılmış sayılır
    __crSave({ ...t, bal: t.bal + e, bn: Math.max(t.bn || 0, t.bal + e - __CR_DAILY) });
  }""")
p("i19-credit-earn", """    (r[e] = (r[e] || 0) + 1), __crSave({ ...n, bal: n.bal + t, tasks: r }), to(`success`);""",
  """    (r[e] = (r[e] || 0) + 1), __crSave({ ...n, bal: n.bal + t, bn: (n.bn || 0) + t, tasks: r }), to(`success`);""")

# ---------------------------------------------------------------- ana ekranda seri çipi
p("i19-home-streak-props", """    stats: i,
    privacy: a,
    onStart: o,
  }) {""", """    stats: i,
    privacy: a,
    onStart: o,
    streak: __sk = 0,
    streakLabel: __skl,
    onStreak: __ons,
  }) {""")
p("i19-home-streak-chip", """            (0, R.jsx)(`h1`, {
              id: `home-title`,
              className: `home-title`,
              children: e,
            }),
            (0, R.jsx)(`p`, { className: `home-sub`, children: t }),""", """            (0, R.jsxs)(`div`, {
              className: `home-title-row`,
              children: [
                (0, R.jsx)(`h1`, {
                  id: `home-title`,
                  className: `home-title`,
                  children: e,
                }),
                // Seri çipi: 0 günde gizli, dokununca seri sayfası
                !r &&
                  __sk > 0 &&
                  (0, R.jsxs)(`button`, {
                    type: `button`,
                    className: `home-streak`,
                    "aria-label": __skl,
                    onClick: () => {
                      to(`tap`), __ons?.();
                    },
                    children: [
                      (0, R.jsx)(`svg`, {
                        viewBox: `8 8 48 52`,
                        "aria-hidden": `true`,
                        children: (0, R.jsx)(`path`, { d: __FLAME }),
                      }),
                      (0, R.jsx)(`span`, { children: __sk }),
                    ],
                  }),
              ],
            }),
            (0, R.jsx)(`p`, { className: `home-sub`, children: t }),""")
p("i19-home-streak-call", """                              stats: [],
                              privacy: L(`welcome.privacy`),
                              onStart: yn,""", """                              stats: [],
                              streak: ge ? 0 : Bn,
                              streakLabel: Vn.find((e) => e.key === `streak`)?.label,
                              onStreak: () => rn(`glow`),
                              privacy: L(`welcome.privacy`),
                              onStart: yn,""")

# ---------------------------------------------------------------- olgun cilt programı
p("i19-firm-goal", """      hair: {
        name: `Stronger hair`,""", """      firm: {
        name: `Firm & radiant skin`,
        line: `Firmer-feeling, more radiant mature skin with steady daily care.`,
      },
      hair: {
        name: `Stronger hair`,""")
p("i19-firm-prog", """    hair: {
      am: [`Morning hair care`, `Detangle gently and protect from heat.`],""", """    firm: {
      am: [`Morning ritual`, `Gentle cleanse, antioxidant serum, rich moisturiser, SPF.`],
      pm: [`Night ritual`, `Cleanse, retinoid or peptide care, a nourishing cream.`],
      days: [
        [`Daily SPF`, `Sunscreen every morning is the strongest anti-ageing step there is.`, `Which sunscreen suits mature skin under makeup?`],
        [`Gentle cleansing`, `Choose a cream or milk cleanser that leaves skin soft, never tight.`, `Which cleanser suits mature, drier skin?`],
        [`Retinoid basics`, `Learn how retinoids smooth fine lines and how to start slowly.`, `Should I start a retinoid, and how often?`],
        [`Peptides`, `See what peptides do for skin that feels less firm.`, `Would a peptide serum suit my skin?`],
        [`Vitamin C mornings`, `An antioxidant serum under SPF helps tone and radiance.`, `Which vitamin C serum would you pick for me?`],
        [`Rich night cream`, `Seal in moisture tonight with a richer cream.`, `Which night cream suits mature skin?`],
        [`Neck and décolleté`, `Take every step down to your neck and chest.`, `How should I care for my neck and chest?`],
        [`Eye area`, `Tap a gentle eye cream with your ring finger.`, `What helps fine lines around my eyes?`],
        [`Lift massage`, `A minute of upward strokes while you moisturise.`, `Show me a one-minute lifting face massage.`],
        [`Radiance check`, `Look at your skin in daylight: what has changed?`, `What should I adjust in my routine next?`],
      ],
    },
    hair: {
      am: [`Morning hair care`, `Detangle gently and protect from heat.`],""")
