# 18. tur (d) — 100 sanal kullanıcı testinin düzeltmeleri. patches.py içinden exec ile çalışır.
# Alan: krediler, gizlilik, yapay zekâ onayı, hesap/temizleme.
# - Örnek (canlı olmayan) cevaplar kredi harcamaz, onay istemez ve altında "Örnek cevap" etiketi taşır.
#   Başarısız/çevrimdışı canlı istekte harcanan kredi iade edilir.
# - Kredi defteri her işlemde depodan taze okunur (sekmeler arası), bakiye/görevler sınırlanır,
#   saat geri alınınca günlük haklar yeniden açılmaz; hesap silme ve "Her şeyi temizle" kredi sayacını korur.
# - Günlük metin dürüst ("12'ye tamamlanır"), kısa selam/teşekkür 1 kredi, kredi azalınca nazik uyarı,
#   günlük giriş takvim gününe bağlı.
# - Onay paneli sağlık verisini ve ABD'ye aktarımı açıkça söyler, "16 yaşında ya da daha büyüğüm" onayı ister.
# - "Her şeyi temizle" önce onay sorar ve fotoğraf/anahtar/onay dahil kişisel veriyi siler.
# - Ayarlar → Veri ve gizlilik: uygulama içi Gizlilik politikası, Kullanım şartları, Destek.
# - Premium/giriş/reklam arayüzü dürüst: "yakında" ve "demo reklam" ibareleri.

# ---------------------------------------------------------------- kredi defteri
p("r18d-credit-store", """  function __crGet() {
    let e = ru();
    if (!__crS) {
      try {
        __crS = JSON.parse(localStorage.getItem(`adorn:credits`) || `null`);
      } catch {
        __crS = null;
      }
      (!__crS || typeof __crS.bal != `number`) &&
        (__crS = { bal: __CR_DAILY, day: e, tasks: {} });
    }
    return (
      __crS.day !== e &&
        (__crS = { bal: Math.max(__crS.bal, __CR_DAILY), day: e, tasks: {} }),
      __crS
    );
  }
  function __crSave(e) {
    __crS = e;
    try {
      localStorage.setItem(`adorn:credits`, JSON.stringify(e));
    } catch {}
    __crL.forEach((e) => e());
  }
  function __cost(e) {
    let t = (e || ``).length;
    return t <= 120 ? 3 : t <= 320 ? 4 : 5;
  }
  function __spend(e) {
    if (__adornPremium) return !0;
    let t = __crGet();
    return t.bal < e
      ? (window.dispatchEvent(new CustomEvent(`adorn:credits`, { detail: { need: e } })), !1)
      : (__crSave({ ...t, bal: t.bal - e }),
        window.dispatchEvent(new CustomEvent(`adorn:spent`, { detail: e })),
        !0);
  }
  function __earn(e, t) {
    let n = __crGet(),
      r = { ...n.tasks };
    (r[e] = (r[e] || 0) + 1), __crSave({ ...n, bal: n.bal + t, tasks: r }), to(`success`);
  }""", r"""  // Kredi defteri (bakiye + bugünkü görev hakları).
  // DİKKAT: Bu yalnızca istemci tarafı bir önlemdir. localStorage'ı elle değiştiren biri
  // bakiyeyle yine oynayabilir; kalıcı çözüm bakiyenin ve günlük hakların sunucuda
  // (/api/chat) tutulup her istekte doğrulanmasıdır. Burada yalnızca kolay hileler kapatılır.
  var __CR_MAX = 999,
    __CR_CAPS = { ad: 3, checkin: 1, invite: 1, glow: 1 },
    __collectAt = 0,
    __CR_HELLO = new Set(
      `hi hey hello hiya heya yo thanks thank you thx ty ok okay cool great nice perfect so much lot merhaba selam slm teşekkürler teşekkür ederim tşk sağol sağ ol tamam süper harika çok eyvallah günaydın hola gracias vale buenas muchas bonjour salut merci coucou beaucoup hallo danke schön super ciao grazie mille olá oi obrigado obrigada привет спасибо ок большое مرحبا شكرا 你好 谢谢 好的 こんにちは ありがとう 안녕 안녕하세요 감사합니다 고마워 moi hei kiitos hej tack`.split(
        ` `,
      ),
    );
  // Tamsayı değilse varsayılan, değilse 0..üst sınır aralığına kırp
  function __crInt(e, t, n) {
    return Number.isInteger(e) ? Math.min(Math.max(e, 0), n) : t;
  }
  function __crGet() {
    // Her çağrıda depodan taze okunur: başka sekmede harcanan kredi geri gelmesin
    let e = ru(),
      t = Date.now(),
      n = null;
    try {
      n = JSON.parse(localStorage.getItem(`adorn:credits`) || `null`);
    } catch {
      n = null;
    }
    (!n || typeof n != `object`) && (n = { bal: __CR_DAILY, day: e, tasks: {}, seen: t });
    let r = {},
      i = n.tasks && typeof n.tasks == `object` ? n.tasks : {};
    // Bozuk ya da negatif görev sayısı "kullanılmış" sayılır (hak açmaz)
    for (let e in __CR_CAPS) i[e] !== void 0 && (r[e] = __crInt(i[e], __CR_CAPS[e], __CR_CAPS[e]));
    let a = __crInt(n.bal, __CR_DAILY, __CR_MAX),
      o = typeof n.day == `string` ? n.day : e,
      s = Number.isFinite(n.seen) ? n.seen : 0,
      // İki günden ileri tarih/zaman bozuk sayılır: haklar korunur ama gün bugüne çekilir
      // (yanlış ayarlı saat günlük tamamlamayı sonsuza dek kilitlemesin)
      __far = ru(new Date(t + 1728e5));
    o > __far && (o = e), s > t + 1728e5 && (s = t);
    let
      // Saat son görülen zamandan geri alındıysa ya da kayıtlı gün ilerideyse günlük
      // haklar yeniden açılmaz; gün yalnızca ileri gidince yenilenir.
      c = t + 6e4 < s || o > e;
    return (__crS =
      !c && o !== e
        ? { bal: Math.max(a, __CR_DAILY), day: e, tasks: {}, seen: Math.max(s, t) }
        : { bal: a, day: o, tasks: r, seen: Math.max(s, t) });
  }
  function __crSave(e) {
    __crS = { ...e, bal: __crInt(e.bal, 0, __CR_MAX), seen: Math.max(e.seen || 0, Date.now()) };
    try {
      localStorage.setItem(`adorn:credits`, JSON.stringify(__crS));
    } catch {}
    __crL.forEach((e) => e());
  }
  // Başka sekme krediyi değiştirince bu sekme de güncellensin
  typeof window < `u` &&
    window.addEventListener(`storage`, (e) => {
      (e.key === null || e.key === `adorn:credits`) && __crL.forEach((e) => e());
    });
  function __cost(e) {
    let t = (e || ``).trim(),
      n = t
        .toLowerCase()
        .replace(/[^\p{L}\s]/gu, ` `)
        .split(/\s+/)
        .filter(Boolean);
    // Çok kısa selamlaşma ve teşekkürler 1 kredi
    if (t.length <= 30 && n.length > 0 && n.length <= 4 && n.every((e) => __CR_HELLO.has(e))) return 1;
    let r = t.length;
    return r <= 120 ? 3 : r <= 320 ? 4 : 5;
  }
  function __spend(e) {
    if (__adornPremium) return !0;
    let t = __crGet();
    if (t.bal < e)
      return window.dispatchEvent(new CustomEvent(`adorn:credits`, { detail: { need: e } })), !1;
    let n = t.bal - e;
    __crSave({ ...t, bal: n }), window.dispatchEvent(new CustomEvent(`adorn:spent`, { detail: e }));
    // Kredi azalınca bir kez, önceden nazik uyarı
    (n === 0 || (t.bal > 3 && n <= 3)) &&
      window.dispatchEvent(new CustomEvent(`adorn:low`, { detail: n }));
    return !0;
  }
  // Başarısız ya da çevrimdışı kalan canlı istek için harcanan kredi geri verilir
  function __refund(e) {
    if (__adornPremium || !(e > 0)) return;
    let t = __crGet();
    __crSave({ ...t, bal: t.bal + e });
  }
  function __earn(e, t) {
    let n = __crGet(),
      r = { ...n.tasks };
    if ((r[e] || 0) >= (__CR_CAPS[e] ?? 1)) return;
    (r[e] = (r[e] || 0) + 1), __crSave({ ...n, bal: n.bal + t, tasks: r }), to(`success`);
  }""")

p("r18d-checkin-day", """  // Günlük giriş için kalan süre (ms). Saat geri alınırsa beklenen süre uzar, kısalmaz.
  function __checkinLeft() {
    let e = 0;
    try {
      e = Number(localStorage.getItem(`adorn:checkin-at`)) || 0;
    } catch {}
    if (!e && (__crGet().tasks?.checkin ?? 0) >= 1) {
      // Zaman damgasından önceki sürümde bugün alınmışsa: şimdiden başlat
      e = Date.now();
      try {
        localStorage.setItem(`adorn:checkin-at`, String(e));
      } catch {}
    }
    return e ? Math.max(0, e + __CHECKIN_MS - Date.now()) : 0;
  }
  function __claimCheckin() {
    if (__checkinLeft() > 0) return !1;
    try {
      localStorage.setItem(`adorn:checkin-at`, String(Date.now()));
    } catch {
      return !1;
    }
    return __earn(`checkin`, 2), !0;
  }""", """  // Günlük giriş, diğer görevler gibi takvim gününe bağlıdır: bugün alındıysa gece yarısına
  // kalan süre (ms). Saat geri alınırsa __crGet bugünkü hakları korur.
  function __checkinLeft() {
    if ((__crGet().tasks?.checkin ?? 0) < 1) return 0;
    let e = new Date();
    return Math.max(6e4, new Date(e.getFullYear(), e.getMonth(), e.getDate() + 1) - e);
  }
  function __claimCheckin() {
    return __checkinLeft() > 0 ? !1 : (__earn(`checkin`, 2), !0);
  }""")

# ---------------------------------------------------------------- kredi paneli
p("r18d-invite-copy", """        if (!navigator.share) {
          try {
            await navigator.clipboard?.writeText(e);
          } catch {}
          __setInvNote(I(`Link copied. Credits come only when you share it.`));
          return;
        }""", """        if (!navigator.share) {
          // Yalnızca pano gerçekten yazıldıysa "kopyalandı" de
          try {
            if (!navigator.clipboard?.writeText) throw Error(`clipboard`);
            await navigator.clipboard.writeText(e);
            __setInvNote(I(`Link copied. Credits come only when you share it.`));
          } catch {
            __setInvNote(I(`Copy this link to invite a friend: {url}`, { url: e }));
          }
          return;
        }""")

p("r18d-checkin-sub", """              : I(`Every 24 hours`),""", """              : I(`Once a day`),""")

p("r18d-need-stale", """                e &&
                  !p &&
                  (0, R.jsx)(`p`, {
                    className: `credits-need`,
                    role: `status`,
                    children: I(`This message needs {n} credits. Earn more below or go Premium.`, {
                      n: e,
                    }),
                  }),
                (0, R.jsx)(`p`, {
                  className: `credits-note`,
                  children: I(
                    `A short message uses 3 credits and a longer one up to 5. You get 12 free credits every day.`,
                  ),
                }),""", """                e &&
                  !p &&
                  (0, R.jsx)(`p`, {
                    className: `credits-need ${a.bal >= e ? `is-ready` : ``}`,
                    role: `status`,
                    children:
                      a.bal < e
                        ? I(`This message needs {n} credits. Earn more below or go Premium.`, {
                            n: e,
                          })
                        : I(`You have enough credits now. Your message is still in the box, ready to send.`),
                  }),
                (0, R.jsx)(`p`, {
                  className: `credits-note`,
                  children: I(
                    `Live answers use 3 credits for a short message and up to 5 for a longer one; a quick hello or thanks uses 1. Sample replies are free. Each day your balance is topped back up to 12 if it is lower.`,
                  ),
                }),""")

# Collect'e çift dokunuş alttaki düğmeye (Premium) düşmesin
p("r18d-task-cooldown", """                                  disabled: t || !e.ok,
                                  onClick: e.act,""", """                                  disabled: t || !e.ok,
                                  onClick: () => Date.now() - __collectAt > 650 && e.act(),""")
p("r18d-premium-cooldown", """                    className: `credits-premium`,
                    onClick: () => s(`premium`),""", """                    className: `credits-premium`,
                    onClick: () => Date.now() - __collectAt > 650 && s(`premium`),""")
p("r18d-collect-at", """                        __adWatched >= __AD_MS &&
                          (__crGet().tasks?.ad ?? 0) < 3 &&
                          __earn(`ad`, 4),
                          (__adWatched = 0),""", """                        __adWatched >= __AD_MS &&
                          (__crGet().tasks?.ad ?? 0) < 3 &&
                          __earn(`ad`, 4),
                          (__collectAt = Date.now()),
                          (__adWatched = 0),""")

# Reklam kutusu dürüstçe "demo reklam"
p("r18d-ad-demo", """                (0, R.jsx)(`span`, { className: `credits-ad-label`, children: I(`Sponsored`) }),
                (0, R.jsxs)(`div`, {
                  className: `credits-ad-box`,
                  children: [
                    (0, R.jsx)(`p`, { children: I(`Ads will appear here.`) }),""", """                (0, R.jsx)(`span`, { className: `credits-ad-label`, children: I(`Demo ad`) }),
                (0, R.jsxs)(`div`, {
                  className: `credits-ad-box`,
                  children: [
                    (0, R.jsx)(`p`, {
                      children: I(
                        `This is a demo ad. Real ads aren’t switched on yet, and nothing about you is shared.`,
                      ),
                    }),""")

# Premium: "ödemeler yakında" baştan görünür, düğme pasif
p("r18d-premium-soon", """                (0, R.jsx)(q, {
                  className: `credits-subscribe`,
                  onClick: () => d(!0),
                  children: I(`Subscribe for €6 a month`),
                }),
                u &&
                  (0, R.jsx)(`p`, {
                    className: `credits-need`,
                    role: `status`,
                    children: I(`Payments aren’t available yet. Premium will open soon.`),
                  }),""", """                (0, R.jsx)(`p`, {
                  className: `credits-need credits-soon`,
                  role: `status`,
                  children: I(`Payments aren’t available yet. Premium will open soon.`),
                }),
                (0, R.jsx)(q, {
                  className: `credits-subscribe`,
                  disabled: !0,
                  "aria-disabled": `true`,
                  children: I(`Coming soon`),
                }),
                (0, R.jsx)(`p`, {
                  className: `credits-legal`,
                  children: I(`Privacy policy and terms of use: Settings → Data & privacy.`),
                }),""")

# ---------------------------------------------------------------- giriş düğmeleri
p("r18d-auth-soon", """      f = (e, t, n) =>
        (0, R.jsxs)(`button`, {
          type: `button`,
          className: `auth-btn auth-${e}`,
          disabled: !!a,
          "aria-busy": a === e,
          onClick: () => d(e),
          children: [
            (0, R.jsx)(`span`, { className: `auth-logo`, dangerouslySetInnerHTML: { __html: t } }),
            (0, R.jsx)(`span`, { children: n }),
          ],
        });""", """      // İstemci kimliği yoksa düğme "yakında" olarak pasif görünür, hata vermez
      __authOn = (e) => !!__authCfg()[e === `apple` ? `appleClientId` : `googleClientId`],
      f = (e, t, n) =>
        (0, R.jsxs)(`button`, {
          type: `button`,
          className: `auth-btn auth-${e} ${__authOn(e) ? `` : `is-soon`}`,
          disabled: !!a || !__authOn(e),
          "aria-busy": a === e,
          onClick: () => d(e),
          children: [
            (0, R.jsx)(`span`, { className: `auth-logo`, dangerouslySetInnerHTML: { __html: t } }),
            (0, R.jsx)(`span`, { children: n }),
            !__authOn(e) && (0, R.jsx)(`small`, { className: `auth-soon`, children: I(`Soon`) }),
          ],
        });""")
p("r18d-auth-intro", """                (0, R.jsx)(`p`, { children: I(`Sign in to create your Adorn account.`) }),""", """                (0, R.jsx)(`p`, {
                  children:
                    __authOn(`apple`) || __authOn(`google`)
                      ? I(`Sign in to create your Adorn account.`)
                      : I(`Sign-in with Apple and Google is coming soon. Until then, everything stays on this device.`),
                }),""")

# ---------------------------------------------------------------- onay
p("r18d-consent-v2-read", """      return !!(e && e.v === 1 && e.ok === !0);""", """      // v2: sağlık verisi + ABD aktarımı + 16 yaş beyanı içeren onay (eski onay yeniden sorulur)
      return !!(e && e.v === 2 && e.ok === !0 && e.age16 === !0);""")
p("r18d-consent-v2-write", """        ? localStorage.setItem(__AI_KEY, JSON.stringify({ v: 1, ok: !0, at: new Date().toISOString() }))""", """        ? localStorage.setItem(
            __AI_KEY,
            JSON.stringify({ v: 2, ok: !0, age16: !0, at: new Date().toISOString() }),
          )""")

p("r18d-consent-sheet", """  function __AiConsent({ onAccept: e, onDecline: t }) {
    return (0, R.jsxs)(__Sheet, {""", """  function __AiConsent({ onAccept: e, onDecline: t }) {
    let [__age, __setAge] = (0, y.useState)(!1);
    return (0, R.jsxs)(__Sheet, {""")
p("r18d-consent-body", """            (0, R.jsx)(`li`, {
              children: I(
                `What is sent: your message, the conversation so far, and the profile, bag and preference details Adorn uses to tailor the reply. Photos only when you ask Adorn to look at one.`,
              ),
            }),
            (0, R.jsx)(`li`, {
              children: I(`Nothing is sent until you agree.`),
            }),
            (0, R.jsx)(`li`, {
              children: I(`You can withdraw your consent any time in Settings → Data & privacy.`),
            }),
          ],
        }),
        (0, R.jsxs)(`div`, {
          className: `adorn-sheet-actions`,
          children: [
            (0, R.jsx)(q, {
              onClick: () => {
                to(`success`), e();
              },
              children: I(`Agree and continue`),
            }),""", """            (0, R.jsx)(`li`, {
              children: I(
                `What is sent: your message, the conversation so far, and the profile, bag and preference details Adorn uses to tailor the reply, including health details you add, such as allergies or skin conditions. Photos only when you ask Adorn to look at one.`,
              ),
            }),
            (0, R.jsx)(`li`, {
              children: I(
                `Anthropic processes this data on servers in the United States, so it is transferred outside your country.`,
              ),
            }),
            (0, R.jsx)(`li`, {
              children: I(`Nothing is sent until you agree.`),
            }),
            (0, R.jsx)(`li`, {
              children: I(`You can withdraw your consent any time in Settings → Data & privacy.`),
            }),
          ],
        }),
        (0, R.jsxs)(`label`, {
          className: `adorn-sheet-age`,
          children: [
            (0, R.jsx)(`input`, {
              type: `checkbox`,
              checked: __age,
              onChange: (e) => __setAge(e.target.checked),
            }),
            (0, R.jsx)(`span`, { children: I(`I’m 16 or older`) }),
          ],
        }),
        (0, R.jsxs)(`div`, {
          className: `adorn-sheet-actions`,
          children: [
            (0, R.jsx)(q, {
              disabled: !__age,
              onClick: () => {
                __age && (to(`success`), e());
              },
              children: I(`Agree and continue`),
            }),""")

# Escape her zaman güncel onClose'u çağırsın (silme sonrası "done" durumunda sayfa yenilensin)
p("r18d-sheet-ref", """  function __Sheet({ label: e, onClose: t, children: n, tone: r = `` }) {
    let i = (0, y.useRef)(null);
    (0, y.useEffect)(() => {
      let e = document.activeElement,
        n = (e) => {
          e.key === `Escape` && (e.stopPropagation(), t());
        };""", """  function __Sheet({ label: e, onClose: t, children: n, tone: r = `` }) {
    let i = (0, y.useRef)(null),
      __oc = (0, y.useRef)(t);
    __oc.current = t;
    (0, y.useEffect)(() => {
      let e = document.activeElement,
        n = (e) => {
          e.key === `Escape` && (e.stopPropagation(), __oc.current());
        };""")

# ---------------------------------------------------------------- silme / temizleme
p("r18d-wipe-keep-credits", """  function __wipeLocal() {
    try {
      let e = [];
      for (let t = 0; t < localStorage.length; t++) {
        let n = localStorage.key(t);
        n && (n.indexOf(`adorn`) === 0 || n === `hasSeenOnboarding`) && e.push(n);
      }
      e.forEach((e) => localStorage.removeItem(e));
    } catch {}""", """  // Kişisel olmayan kredi sayacı (bakiye + bugünkü haklar) silmede bilerek korunur;
  // yoksa silip yeniden başlamak sınırsız kredi verirdi. Kalıcı çözüm sunucu tarafı bakiyedir.
  var __KEEP = [`adorn:credits`];
  function __wipeLocal() {
    try {
      let e = [];
      for (let t = 0; t < localStorage.length; t++) {
        let n = localStorage.key(t);
        n &&
          (n.indexOf(`adorn`) === 0 || n === `hasSeenOnboarding`) &&
          !__KEEP.includes(n) &&
          e.push(n);
      }
      e.forEach((e) => localStorage.removeItem(e));
    } catch {}
    (__crS = null), __crL.forEach((e) => e());""")

p("r18d-delete-done-escape", """      onClose: n === `done` ? () => location.reload() : n === `busy` ? () => {} : e,""", """      onClose:
        n === `done`
          ? () => {
              __wipeLocal(), location.reload();
            }
          : n === `busy`
            ? () => {}
            : e,""")
p("r18d-delete-list", """                    (0, R.jsx)(`li`, { children: I(`Your bag, rituals, glow-up streak and credits`) }),
                    (0, R.jsx)(`li`, { children: I(`All chats, settings and your AI consent`) }),
                    (0, R.jsx)(`li`, { children: I(`The link to your Apple or Google sign-in`) }),
                  ],
                }),""", """                    (0, R.jsx)(`li`, { children: I(`Your bag, rituals and glow-up streak`) }),
                    (0, R.jsx)(`li`, { children: I(`All chats, settings and your AI consent`) }),
                    (0, R.jsx)(`li`, { children: I(`The link to your Apple or Google sign-in`) }),
                  ],
                }),
                (0, R.jsx)(`p`, {
                  className: `adorn-sheet-keep`,
                  children: I(
                    `Your credit balance and today’s free-credit use stay on this device, so deleting doesn’t reset them.`,
                  ),
                }),""")

# ---------------------------------------------------------------- Veri ve gizlilik
p("r18d-privacy-texts", """            (0, R.jsx)(`p`, { className: `notice`, children: I(__AI_LINE) }),
            (0, R.jsx)(`p`, {
              className: `notice`,
              children: I(
                `What is sent: your message, the conversation so far, and the profile, bag and preference details Adorn uses to tailor the reply. Photos only when you ask Adorn to look at one.`,
              ),
            }),""", """            (0, R.jsx)(`p`, { className: `notice`, children: I(__AI_LINE) }),
            (0, R.jsx)(`p`, {
              className: `notice`,
              children: I(
                `What is sent: your message, the conversation so far, and the profile, bag and preference details Adorn uses to tailor the reply, including health details you add, such as allergies or skin conditions. Photos only when you ask Adorn to look at one.`,
              ),
            }),
            (0, R.jsx)(`p`, {
              className: `notice`,
              children: I(
                `Anthropic processes this data on servers in the United States, so it is transferred outside your country.`,
              ),
            }),
            (0, R.jsx)(`p`, {
              className: `notice`,
              children: I(
                `Without live answers, nothing is sent: Adorn shows built-in sample replies, which don’t use credits.`,
              ),
            }),""")
p("r18d-privacy-stored", """              children: I(
                `Your profile, bag, rituals, streak, chats and credits are stored on this device. “Delete account” removes all of it permanently.`,
              ),
            }),""", """              children: I(
                `Your profile, bag, rituals, streak, chats and credits are stored on this device. “Delete account” removes all of it permanently, except a small credit counter that keeps the daily limits fair.`,
              ),
            }),""")
p("r18d-privacy-toggle", """              checked: t,
              onChange: (e) => __aiSet(e.target.checked),""", """              checked: t,
              // Açmak her zaman onay panelinden geçer (sağlık verisi, ABD aktarımı, yaş)
              onChange: (e) =>
                e.target.checked
                  ? window.dispatchEvent(new CustomEvent(`adorn:ask-consent`))
                  : __aiSet(!1),""")

# Uygulama içi Gizlilik politikası, Kullanım şartları, Destek
p("r18d-legal-pages", """  function __PrivacyGroup() {
    let t = __useAiOk(),
      i = __cfg().legal || {};""", """  // config.js legal alanları boşken uygulama içi statik metinler gösterilir
  function __LegalPages({ legal: e }) {
    let t = (e, t, n) =>
      (0, R.jsxs)(`details`, {
        className: `settings-privacy policy-item legal-item`,
        children: [
          (0, R.jsx)(`summary`, { children: e }),
          t.map((e, t) => (0, R.jsx)(`p`, { className: `notice`, children: e }, t)),
          n,
        ],
      }),
      n = (e, t) =>
        (0, R.jsx)(`p`, {
          className: `notice`,
          children: (0, R.jsx)(`a`, {
            href: e,
            target: `_blank`,
            rel: `noopener noreferrer`,
            children: t,
          }),
        });
    return (0, R.jsxs)(R.Fragment, {
      children: [
        t(
          I(`Privacy policy`),
          [
            I(`Adorn is a beauty assistant. This policy explains what Adorn keeps and what it shares.`),
            I(
              `On this device: your profile, bag, rituals, streak, chats, photo, settings and credits are stored in this browser. Adorn does not sell them or use them for advertising.`,
            ),
            I(
              `With live answers on and your consent given, your message, the conversation and the profile details Adorn uses, including health details such as allergies, are sent to Anthropic (Claude API) on servers in the United States to write the reply. Photos are sent only when you ask Adorn to look at one.`,
            ),
            I(`Without live answers, nothing is sent: Adorn shows built-in sample replies.`),
            I(
              `Voice input uses your browser’s speech service, which may process audio on its provider’s servers.`,
            ),
            I(
              `You can withdraw your consent here, clear your data with “Clear everything”, or delete everything with “Delete account”.`,
            ),
            I(`Adorn is meant for people aged 16 and over.`),
          ],
          e.privacyPolicyUrl && n(e.privacyPolicyUrl, I(`Read the full privacy policy`)),
        ),
        t(
          I(`Terms of use`),
          [
            I(
              `Adorn gives general beauty guidance for personal use. It is not medical advice and does not diagnose or treat any condition.`,
            ),
            I(`AI replies can be wrong. Check product labels and patch-test new products before you use them.`),
            I(
              `Credits have no cash value. Premium, sign-in and real ads aren’t available yet, and nothing is charged.`,
            ),
            I(`Please don’t use Adorn for anything unlawful or harmful, or to share other people’s personal data.`),
            I(`Adorn is provided as it is, and these terms may change as the app grows.`),
          ],
          e.termsUrl && n(e.termsUrl, I(`Read the full terms of use`)),
        ),
        t(
          I(`Support`),
          e.supportEmail
            ? [I(`Questions or problems? Write to us and we’ll help.`)]
            : [
                I(
                  `Questions or problems? Most answers are under “Usage policies” above. If something isn’t working, “Clear everything” gives you a fresh start without losing your credits.`,
                ),
              ],
          e.supportEmail && n(`mailto:${e.supportEmail}`, e.supportEmail),
        ),
      ],
    });
  }
  function __PrivacyGroup() {
    let t = __useAiOk(),
      i = __cfg().legal || {};""")
p("r18d-legal-mount", """            i.privacyPolicyUrl &&
              (0, R.jsx)(`p`, {
                className: `notice`,
                children: (0, R.jsx)(`a`, {
                  href: i.privacyPolicyUrl,
                  target: `_blank`,
                  rel: `noopener noreferrer`,
                  children: I(`Read the full privacy policy`),
                }),
              }),
          ],
        }),""", """            i.privacyPolicyUrl &&
              (0, R.jsx)(`p`, {
                className: `notice`,
                children: (0, R.jsx)(`a`, {
                  href: i.privacyPolicyUrl,
                  target: `_blank`,
                  rel: `noopener noreferrer`,
                  children: I(`Read the full privacy policy`),
                }),
              }),
          ],
        }),
        (0, R.jsx)(__LegalPages, { legal: i }),""")

p("r18d-policies-yourdata", """            `What Adorn remembers, and where, is explained under “How your information is used”. You can delete everything at any time with “Clear everything”.`,""", """            `What Adorn remembers, and where, is explained under “How your information is used” and in the privacy policy under Data & privacy. “Clear everything” removes your personal data from this device at any time; only the credit counter stays.`,""")

# ---------------------------------------------------------------- tanıtım turu
p("r18d-tour-credits", """        [
          `.header-brand .header-icon`,
          `Your menu`,
          `Pick a topic, follow your glow-up streak and open your profile.`,
        ],""", """        [
          `.header-brand .header-icon`,
          `Your menu`,
          `Pick a topic, follow your glow-up streak and open your profile.`,
        ],
        [
          `.coin-chip`,
          `Your credits`,
          `Live answers use a few credits per message, and sample replies are free. Your balance tops back up to 12 every day. Tap the coin to earn more.`,
        ],""")

# ---------------------------------------------------------------- ana bileşen
p("r18d-clear-state", """      [__delOpen, __setDel] = (0, y.useState)(!1),""", """      [__delOpen, __setDel] = (0, y.useState)(!1),
      [__clrOpen, __clr] = (0, y.useState)(!1),""")

# Tur başka bir panel açıkken, yazarken ya da sohbet başlamışken açılmasın
p("r18d-tour-late", """    (0, y.useEffect)(() => {
      if (__tourOn || je || __wlOpen || z || k || __fsOpen) return;
      let e = !1;
      try {
        e = localStorage.getItem(`adorn:tour`) === `1`;
      } catch {}
      if (e) return;
      let t = window.setTimeout(() => __tour(!0), 700);
      return () => window.clearTimeout(t);
    }, [__tourOn, je, __wlOpen, z, k, __fsOpen]);""", """    let __typing = !!qe.trim(),
      __chatted = Ye.length > 0;
    (0, y.useEffect)(() => {
      if (
        __tourOn ||
        je ||
        __wlOpen ||
        z ||
        k ||
        __fsOpen ||
        __crOpen ||
        __askAi ||
        __delOpen ||
        __shOpen ||
        __clrOpen ||
        __typing ||
        __chatted
      )
        return;
      let e = !1;
      try {
        e = localStorage.getItem(`adorn:tour`) === `1`;
      } catch {}
      if (e) return;
      // Açılıştaki seri sayfası da 700 ms'de açılır; tur ondan sonra karar versin
      let t = window.setTimeout(() => {
        // Kullanıcı yazma alanına odaklandıysa turu araya sokma
        document.activeElement?.closest?.(`.composer`) || __tour(!0);
      }, 1400);
      return () => window.clearTimeout(t);
    }, [__tourOn, je, __wlOpen, z, k, __fsOpen, __crOpen, __askAi, __delOpen, __shOpen, __clrOpen, __typing, __chatted]);
    // Ayarlar'dan onay açma isteği ve düşük kredi uyarısı
    (0, y.useEffect)(() => {
      // Ayarlar paneli kapanır (panel dışı dokunuş onu zaten kapatırdı), onaydan sonra geri açılır
      let e = () => {
          We(null), __setAskAi({ run: () => rn(`settings`), back: !0 });
        },
        t = (e) =>
          An(
            e.detail > 0
              ? I(`Only {n} credits left. Tap the coin to earn more.`, { n: e.detail })
              : I(`You’re out of credits for now. Your balance tops back up to 12 tomorrow, or tap the coin to earn more.`),
            {},
            5e3,
          );
      return (
        window.addEventListener(`adorn:ask-consent`, e),
        window.addEventListener(`adorn:low`, t),
        () => {
          window.removeEventListener(`adorn:ask-consent`, e), window.removeEventListener(`adorn:low`, t);
        }
      );
    }, []);""")

# Canlı istek başarısız olursa kredi iadesi
p("r18d-vn-sig", """    async function vn(e) {
      if (!v) return;""", """    async function vn(e, __paid = 0) {
      if (!v) return;""")
p("r18d-vn-refund", """        gn(d, e);
      } catch (t) {
        _n(d, t, e);
      } finally {""", """        gn(d, e);
      } catch (t) {
        _n(d, t, e), (Lf(t) && t.code === `cancelled`) || __refund(__paid);
      } finally {""")

# Örnek cevap: onay yok, kredi yok, etiket var. Canlı modda onay kuralı aynen kalır.
p("r18d-yn", """      if (!__aiOk()) {
        __setAskAi({ run: () => yn(e) });
        return;
      }
      if (!__spend(__cost(t))) return;
      if (
        (to(`tap`),
        yt((e) => e || (ge ? `${ge}: ${t}` : t)),
        Je(``),
        Kt(!0),
        N(!1),
        ln && rt)
      ) {
        vn(t);
        return;
      }""", """      // Canlı bağlantı yoksa (anahtar/sunucu yok ya da çevrimdışı) cihazdaki örnek cevap verilir:
      // Anthropic'e hiçbir şey gitmez, bu yüzden onay sorulmaz ve kredi düşmez.
      let __live = !!(ln && rt);
      if (__live && !__aiOk()) {
        __setAskAi({ run: () => yn(e), msg: !0 });
        return;
      }
      let __paid = __live && !__adornPremium ? __cost(t) : 0;
      if (__live && !__spend(__cost(t))) return;
      if (
        (to(`tap`),
        yt((e) => e || (ge ? `${ge}: ${t}` : t)),
        Je(``),
        Kt(!0),
        N(!1),
        __live)
      ) {
        vn(t, __paid);
        return;
      }""")
p("r18d-yn-sample-flag", """              faceZone: qn(t),
              local: !0,
              note:
                ln && !rt""", """              faceZone: qn(t),
              local: !0,
              sample: !0,
              note:
                ln && !rt""")
p("r18d-bn-consent", """      if (!__aiOk()) {
        __setAskAi({ run: () => bn(e, __note) });
        return;
      }
      if (!__spend(5)) return;""", """      if (!__aiOk()) {
        __setAskAi({ run: () => bn(e, __note), msg: !0 });
        return;
      }
      if (!__spend(5)) return;
      let __paid = __adornPremium ? 0 : 5;""")
p("r18d-bn-refund", """        t === `cancelled`
          ? mn(a, { text: `Stopped.`, pending: !1 })
          : (vp.includes(t) && b(null),""", """        t === `cancelled`
          ? mn(a, { text: `Stopped.`, pending: !1 })
          : (__refund(__paid),
            vp.includes(t) && b(null),""")

# Kayıtlı sohbette "örnek" işareti korunsun
p("r18d-keep-sample-flag", """      e.local === !0 && (r.local = !0),""", """      e.local === !0 && (r.local = !0),
      e.sample === !0 && (r.sample = !0),""")

# Cevabın altında küçük "Örnek cevap" etiketi
p("r18d-sample-label", """                                            e.note &&
                                              (0, R.jsx)(`p`, {
                                                className: `assistant-note`,
                                                children: I(e.note),
                                              }),""", """                                            e.note &&
                                              (0, R.jsx)(`p`, {
                                                className: `assistant-note`,
                                                children: I(e.note),
                                              }),
                                            e.sample &&
                                              !e.note &&
                                              !e.pending &&
                                              (0, R.jsx)(`p`, {
                                                className: `assistant-sample`,
                                                title: L(`composer.sample`),
                                                children: I(`Sample reply`),
                                              }),""")

# Onay reddedilince neden cevap gelmediği ve nasıl açılacağı söylenir
p("r18d-consent-decline", """                  onDecline: () => __setAskAi(null),""", """                  onDecline: () => {
                    __askAi.back && rn(`settings`),
                    __askAi.msg &&
                      An(
                        I(
                          `Adorn can’t send anything for a live answer without your consent. You can agree any time in Settings → Data & privacy.`,
                        ),
                        {},
                        6e3,
                      ),
                      __setAskAi(null);
                  },""")

# "Her şeyi temizle": önce onay, sonra kişisel verinin tamamı (kredi sayacı hariç)
p("r18d-clear-sheet", """              __delOpen &&
                (0, R.jsx)(__DeleteAccount, {""", """              __clrOpen &&
                (0, R.jsxs)(__Sheet, {
                  label: I(`Clear everything?`),
                  onClose: () => {
                    __clr(!1), rn(`settings`);
                  },
                  tone: `is-delete`,
                  children: [
                    (0, R.jsx)(`h2`, { children: I(`Clear everything?`) }),
                    (0, R.jsx)(`p`, {
                      className: `adorn-sheet-lead`,
                      children: I(
                        `This deletes your chats, profile, bag, rituals, streak, photo, API key and AI consent from this device. Your credit balance and today’s free-credit use are kept. This can’t be undone.`,
                      ),
                    }),
                    (0, R.jsxs)(`div`, {
                      className: `adorn-sheet-actions`,
                      children: [
                        (0, R.jsx)(q, {
                          className: `adorn-danger`,
                          onClick: () => {
                            En(), __clr(!1), to(`success`);
                            // Durum yazımları bitsin, sonra kişisel veriyi silip temiz başla
                            let e = () => {
                              __wipeLocal(), location.reload();
                            };
                            window.setTimeout(() => ne.current.then(e, e), 120);
                          },
                          children: I(`Clear everything`),
                        }),
                        (0, R.jsx)(q, {
                          variant: `ghost`,
                          onClick: () => {
                            __clr(!1), rn(`settings`);
                          },
                          children: I(`Cancel`),
                        }),
                      ],
                    }),
                  ],
                }),
              __delOpen &&
                (0, R.jsx)(__DeleteAccount, {""")
p("r18d-clear-button", """                                        size: `sm`,
                                        onClick: En,
                                        children: [
                                          (0, R.jsx)(Ao, {}),
                                          I(`Clear everything`),""", """                                        size: `sm`,
                                        onClick: () => {
                                          We(null), __clr(!0);
                                        },
                                        children: [
                                          (0, R.jsx)(Ao, {}),
                                          I(`Clear everything`),""")
