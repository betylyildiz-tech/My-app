# Kırk birinci tur: krediler, seri sayfası, onboarding, bütçe.
# - Krediler demo modda da harcanır: örnek cevap da mesaj başına kredi düşer (önceden yalnızca
#   canlı bağlantıda düşüyordu, telefonda kredi hiç azalmıyor, yenilenme de görünmüyordu).
# - Seri: yapılan görev yükselip kaybolduktan sonra listenin en altına soluk olarak geri gelir.
# - Onboarding: "Makyajla ilgileniyor musun?" evet de hayır da doğrudan uygulamayı açar;
#   makyaj seviyesi, yardım ve hedef soruları kalktı (profilden sonradan seçilebilir).
# Geri almak için patches.py'deki patches41 exec satırı çıkarılıp yeniden derlenir.

p("r41-spend-msg", """      let __paid = __live && !__adornPremium ? __cost(t, __preset) : 0;
      if (__live && !__spend(__cost(t, __preset))) return;""", """      // 41: örnek cevap da kredi harcar; böylece kredi sistemi her modda aynı çalışır
      let __paid = !__adornPremium ? __cost(t, __preset) : 0;
      if (!__spend(__cost(t, __preset))) return;""")

p("r41-spend-photo", """      let __f = __file instanceof Blob ? __file : f;
      if (!__f || Gt) return;""", """      let __f = __file instanceof Blob ? __file : f;
      if (!__f || Gt) return;
      // 41: demoda fotoğraf da canlıdaki gibi 5 kredi
      if (!__spend(5)) return;""")

p("r41-done-list", """          children: a
            .filter((e) => !s.has(e.id))
            .map((e) =>
              (0, R.jsx)(
                `li`,
                {
                  className: e.ask ? `has-ask` : ``,""", """          // 41: kaybolan görev listenin sonuna soluk olarak geri gelir
          children: [...a.filter((e) => !s.has(e.id)), ...a.filter((e) => s.has(e.id))]
            .map((e) =>
              s.has(e.id)
                ? (0, R.jsx)(
                    `li`,
                    {
                      className: `is-done`,
                      children: (0, R.jsx)(`button`, { type: `button`, className: `stkp-task is-done`, disabled: !0, tabIndex: -1, children: __stepText(e) }),
                    },
                    e.id,
                  )
                : (0, R.jsx)(
                `li`,
                {
                  className: e.ask ? `has-ask` : ``,""")

p("r41-onb-yes", """                  p(`yes`, I(`Yes`), I(`Makeup, skincare and hair`), () => r(1)),""", """                  // 41: evet de doğrudan uygulamayı açar; ayrıntılar profilden
                  p(`yes`, I(`Yes`), I(`Makeup, skincare and hair`), () => d(`chat`, { makeup: !0 })),""")
