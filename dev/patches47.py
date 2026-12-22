# Kırk yedinci tur (CSS: round47.css): tanıtım turu ve seri sayfasında kaydırma.
# - Tanıtım turuna kamera adımı eklendi (.scan-pill). Turu daha önce bitirmiş kişiye yalnızca bu adım
#   bir kez gösterilir: `adorn:tour` "1" = kamerasız eski tur bitti, "2" = hepsi görüldü.
# - Turdaki eskimiş bilgiler düzeltildi: fotoğraf artık yazma çubuğundan değil tarama düğmesinden
#   eklenir; örnek cevaplar da kredi harcar (41. tur).
# - Seri sayfası: yıl kartının dönen ışığı artık ayrı bir katman (.stkp-halo); kaydırırken ve alev
#   ekranda yokken alevin hareketi durur (.is-scrolling), telefon yalnızca kaydırmayla uğraşır.
# Geri almak için patches.py'deki patches47 exec satırı ve build.sh içindeki round47.css
# çıkarılıp yeniden derlenir.

# ---------------------------------------------------------------- tanıtım turu
p("r47-tour-steps", """    let t = [
        [`.composer`, `Ask anything here`, `Type or speak your question. You can add a photo too.`],
        [
          `.header-brand .header-icon`,""", """    // 47: eski turu bitirmiş kişi yalnızca kamera adımını görür
    let [__cam] = (0, y.useState)(() => {
        try {
          return localStorage.getItem(`adorn:tour`) === `1`;
        } catch {
          return !1;
        }
      }),
      __scan = [
        `.scan-pill`,
        `Scan a product`,
        `Tap the camera and take a photo of a product. Adorn tells you whether it suits you, and why.`,
      ],
      t = __cam ? [__scan] : [
        [`.composer`, `Ask anything here`, `Type or speak your question.`],
        __scan,
        [
          `.header-brand .header-icon`,""")
p("r47-tour-credits", """`Live answers use a few credits per message, and sample replies are free. Your balance tops back up to 12 every day. Tap the coin to earn more.`""",
  """`Each message uses a few credits. Your balance tops back up to 12 every day. Tap here to earn more.`""")
p("r47-tour-count", """            (0, R.jsx)(`span`, {
              className: `tour-step`,""", """            t.length > 1 && (0, R.jsx)(`span`, {
              className: `tour-step`,""")
p("r47-tour-seen", """        e = localStorage.getItem(`adorn:tour`) === `1`;""", """        e = localStorage.getItem(`adorn:tour`) === `2`;""")
p("r47-tour-done", """                      localStorage.setItem(`adorn:tour`, `1`);""", """                      localStorage.setItem(`adorn:tour`, `2`);""")

# ---------------------------------------------------------------- seri sayfası
p("r47-scroll-fn", """  function __StreakPage({ onAsk: __ask }) {""", """  // 47: kaydırırken ve alev ekranın dışındayken alevin hareketi durur
  function __stkScroll(e) {
    let t = e.currentTarget;
    if (e.target !== t) return;
    t.classList.add(`is-scrolling`),
      window.clearTimeout(t.__r47),
      (t.__r47 = window.setTimeout(() => {
        let e = t.querySelector(`.stkp-hero`);
        (e && e.getBoundingClientRect().bottom < 0) || t.classList.remove(`is-scrolling`);
      }, 160));
  }
  function __StreakPage({ onAsk: __ask }) {""")
p("r47-scroll-use", """                  className: `glow-page stk-page`,""", """                  className: `glow-page stk-page`,
                  onScroll: __stkScroll,""")
p("r47-halo", """          className: `stkp-year`,
          "aria-label": I(`Your year`),
          children: [""", """          className: `stkp-year`,
          "aria-label": I(`Your year`),
          children: [
            (0, R.jsx)(`span`, {
              className: `stkp-halo`,
              "aria-hidden": `true`,
              children: (0, R.jsx)(`span`, { children: (0, R.jsx)(`i`, {}) }),
            }),""")
# Tek adımlı turda "Atla" gereksiz; kamera düğmesinin çevresindeki açıklık düğme gibi yuvarlak
p("r47-tour-skip", """                (0, R.jsx)(q, {
                  variant: `ghost`,
                  size: `sm`,
                  onClick: e,
                  children: I(`Skip`),
                }),
                (0, R.jsx)(q, {
                  size: `sm`,
                  onClick: () => {
                    to(`tap`), o ? e() : r(n + 1);""", """                t.length > 1 && (0, R.jsx)(q, {
                  variant: `ghost`,
                  size: `sm`,
                  onClick: e,
                  children: I(`Skip`),
                }),
                (0, R.jsx)(q, {
                  size: `sm`,
                  onClick: () => {
                    to(`tap`), o ? e() : r(n + 1);""")
p("r47-tour-round", """          className: `tour-spot ${i ? `` : `is-none`}`,""", """          className: `tour-spot ${i ? `` : `is-none`} ${t[n] === __scan ? `is-round` : ``}`,""")
