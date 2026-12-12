# On üçüncü tur: kredi ödülleri yalnızca koşul gerçekten sağlandığında verilir.
# Önceki durumda koşulsuz kredi veren yollar:
# - "Arkadaşını davet et": Web Share yoksa bağlantı panoya kopyalanınca, paylaşım iptal
#   dışı bir hatayla bitince de +10 veriliyordu.
# - "Günlük giriş": takvim günü değişince (ör. 23:59'da alıp 00:01'de) yeniden alınabiliyordu.
# - "Kısa reklam izle": 15 sn'lik sayaç uygulama arka plandayken de akıyordu; reklam
#   izlenmeden bekleyip kredi alınabiliyordu.
# - "Bugünkü glow-up'ı bitir": düğme koşula bağlıydı ama tıklama anında ve günlük sınır
#   için yeniden denetlenmiyordu.
# Yeni kurallar (canlı reklam SDK'sı ya da sosyal ağ entegrasyonu yok, hepsi cihazda):
# - Davet: yalnızca tarayıcının paylaşım menüsü (Web Share API) başarıyla dönerse kredi.
#   İptalde ya da paylaşım menüsü olmayan tarayıcıda (bağlantı kopyalanır) kredi yok.
# - Günlük giriş: son talepten itibaren tam 24 saat (localStorage `adorn:checkin-at`).
# - Reklam: sayaç yalnızca sayfa görünürken ilerler; "Topla" ancak 15 sn gerçekten
#   izlendiyse kredi verir. Kapatınca/geri dönünce sayaç sıfırlanır, kredi yok.
#   Reklam kutusuna ince bir ilerleme çubuğu eklendi (seri rozetindeki çubukla aynı stil).
# - Glow-up: tıklama anında bugünün tüm görevleri bitmiş mi ve bugün alınmış mı yeniden bakılır.
# Geri almak için patches.py'deki patches13 exec satırı ve build.sh'teki round13.css
# kaldırılıp yeniden derlenir.
# patches.py içinden exec ile çalışır.

# ---------------------------------------------------------------- yardımcılar
p("r13-helpers", """  function __useCredits() {""", """  var __CHECKIN_MS = 864e5,
    __AD_MS = 15e3,
    __adWatched = 0;
  // Günlük giriş için kalan süre (ms). Saat geri alınırsa beklenen süre uzar, kısalmaz.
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
  }
  function __useCredits() {""")

# ---------------------------------------------------------------- panel durumu + reklam sayacı
p("r13-state", """      [u, d] = (0, y.useState)(!1),
      f = a.tasks || {},""", """      [u, d] = (0, y.useState)(!1),
      [__invNote, __setInvNote] = (0, y.useState)(null),
      [, __tick] = (0, y.useState)(0),
      f = a.tasks || {},""")
p("r13-ad-timer", """    (0, y.useEffect)(() => {
      if (o !== `ad`) return;
      l(15);
      let e = window.setInterval(() => l((e) => Math.max(0, e - 1)), 1e3);
      return () => window.clearInterval(e);
    }, [o]);""", """    // Reklam: süre yalnızca sayfa görünürken birikir; ekrandan çıkınca sıfırlanır
    (0, y.useEffect)(() => {
      if (o !== `ad`) return;
      (__adWatched = 0), l(15);
      let e = Date.now(),
        t = window.setInterval(() => {
          let t = Date.now();
          document.visibilityState === `visible` &&
            document.hasFocus() &&
            (__adWatched += Math.min(t - e, 1e3)),
            (e = t),
            l(Math.max(0, Math.ceil((__AD_MS - __adWatched) / 1e3)));
        }, 250);
      return () => {
        window.clearInterval(t), (__adWatched = 0);
      };
    }, [o]);
    // Günlük giriş geri sayımı güncel kalsın
    (0, y.useEffect)(() => {
      if (o !== `main`) return;
      let e = window.setInterval(() => __tick((e) => e + 1), 3e4);
      return () => window.clearInterval(e);
    }, [o]);""")

# ---------------------------------------------------------------- davet: yalnızca Web Share başarısı
p("r13-invite", """    let v = async () => {
        let e = location.origin + location.pathname;
        try {
          navigator.share
            ? await navigator.share({
                title: `Adorn`,
                text: I(`Try Adorn, a beauty assistant that gets to know you.`),
                url: e,
              })
            : await navigator.clipboard?.writeText(e);
        } catch (e) {
          if (e?.name === `AbortError`) return;
        }
        __earn(`invite`, 10);
      },""", """    let v = async () => {
        let e = location.origin + location.pathname;
        if (!navigator.share) {
          try {
            await navigator.clipboard?.writeText(e);
          } catch {}
          __setInvNote(I(`Link copied. Credits come only when you share it.`));
          return;
        }
        try {
          await navigator.share({
            title: `Adorn`,
            text: I(`Try Adorn, a beauty assistant that gets to know you.`),
            url: e,
          });
        } catch {
          return;
        }
        (__crGet().tasks?.invite ?? 0) < 1 && __earn(`invite`, 10);
      },
      __ck = __checkinLeft(),
      __ckMin = Math.ceil(__ck / 6e4),""")

p("r13-checkin-task", """          sub: (f.checkin || 0) >= 1 ? I(`Come back tomorrow`) : I(`Claim once a day`),
          amt: 2,
          cap: 1,
          ok: !0,
          act: () => __earn(`checkin`, 2),""", """          sub:
            __ck > 0
              ? I(`Available again in {h} h {m} min`, {
                  h: Math.floor(__ckMin / 60),
                  m: __ckMin % 60,
                })
              : I(`Every 24 hours`),
          amt: 2,
          cap: 1,
          claimed: __ck > 0,
          ok: __ck === 0,
          act: () => {
            __claimCheckin(), __tick((e) => e + 1);
          },""")
p("r13-invite-sub", """          title: I(`Invite a friend`),
          sub: I(`Once a day`),""", """          title: I(`Invite a friend`),
          sub: __invNote || I(`Once a day`),""")
p("r13-glow-act", """          ok: _,
          act: () => __earn(`glow`, 2),""", """          ok: _,
          act: () => {
            _ && (__crGet().tasks?.glow ?? 0) < 1 && __earn(`glow`, 2);
          },""")
p("r13-claimed", """                          let t = (f[e.id] || 0) >= e.cap;""",
  """                          let t = e.claimed ?? (f[e.id] || 0) >= e.cap;""")

# ---------------------------------------------------------------- reklam ekranı
p("r13-ad-box", """                  className: `credits-ad-box`,
                  children: (0, R.jsx)(`p`, { children: I(`Ads will appear here.`) }),
                }),""", """                  className: `credits-ad-box`,
                  children: [
                    (0, R.jsx)(`p`, { children: I(`Ads will appear here.`) }),
                    (0, R.jsx)(`span`, {
                      className: `credits-ad-bar`,
                      "aria-hidden": `true`,
                      children: (0, R.jsx)(`i`, {
                        style: { width: `${Math.round(((15 - c) / 15) * 100)}%` },
                      }),
                    }),
                  ],
                }),""")
p("r13-ad-box-jsxs", """                (0, R.jsx)(`div`, {
                  className: `credits-ad-box`,""", """                (0, R.jsxs)(`div`, {
                  className: `credits-ad-box`,""")
p("r13-ad-collect", """                      onClick: () => {
                        __earn(`ad`, 4), s(`main`);
                      },""", """                      onClick: () => {
                        __adWatched >= __AD_MS &&
                          (__crGet().tasks?.ad ?? 0) < 3 &&
                          __earn(`ad`, 4),
                          (__adWatched = 0),
                          s(`main`);
                      },""")
