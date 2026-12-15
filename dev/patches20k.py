# 20. tur (k) — üçüncü test turunda kalan sorunların düzeltmeleri. patches.py içinden exec ile çalışır.
# Alan: çeviriler ve yasal sayfalar.
# - Fotoğraf ve ses pencerelerinin başlığı ("A closer look", "A moment for your voice") çevrilir;
#   sohbet üst başlığı ve geçmiş listesinde de bilinen sabit başlıklar arayüz dilinde gösterilir.
# - Göz rengi sekmeleri ve tonları kendi bağlam anahtarlarını kullanır (eyefam:/eye:), saç çevirisi
#   ("Седой", "Grisalho") artık göze karışmaz; saç kalınlığı da kendi bağlamını (thick:) kullanır.
# - Renk kaydırıcılarının aria-valuetext değeri ("Tan", "Not chosen") arayüz dilinde okunur.
# - Ayarlar'daki hesap silme satırı kredi sayacının cihazda kaldığını doğru söyler.
# - Tam gizlilik politikası / kullanım şartları bağlantısı uygulamanın dilini ?lang= ile geçirir.

# ---------------------------------------------------------------- yardımcılar
p("k20-helpers", """  // 18a: yerel liste ayracı (ja/zh "、", ar "، ", diğerleri ", ")""", """  // 20k: uygulamanın kendi koyduğu sabit sohbet başlıkları gösterilirken çevrilir; kullanıcının
  // sohbetlerinden gelen başlıklar olduğu gibi kalır (çeviriye gönderilmez).
  var __TTL = [`A closer look`, `A moment for your voice`, `Beauty conversation`];
  function __ttl(e) {
    return e && __TTL.includes(e) ? I(e) : e;
  }
  // 20k: tam politika sayfası uygulamanın dilinde açılsın diye dil ?lang= ile geçirilir
  function __legalUrl(e) {
    if (!e || /^mailto:/.test(e)) return e;
    return `${e}${e.includes(`?`) ? `&` : `?`}lang=${O}`;
  }
  // 18a: yerel liste ayracı (ja/zh "、", ar "، ", diğerleri ", ")""")

# ---------------------------------------------------------------- pencere başlıkları
p("k20-modal-titles", """        microphone: `A moment for your voice`,
        camera: `A closer look`,""", """        microphone: I(`A moment for your voice`),
        camera: I(`A closer look`),""")
p("k20-chat-h1", """                                className: `sr-only`,
                                children: vt || `Adorn`,""", """                                className: `sr-only`,
                                children: __ttl(vt) || `Adorn`,""")
p("k20-chat-kicker", """                            className: `chat-kicker`,
                            children: vt,""", """                            className: `chat-kicker`,
                            children: __ttl(vt),""")
p("k20-history-current", """vt || L(`history.current`)""", """__ttl(vt) || L(`history.current`)""")
p("k20-history-list", """                                        children: [
                                          e.title,
                                          (0, R.jsx)(`small`, {""", """                                        children: [
                                          __ttl(e.title),
                                          (0, R.jsx)(`small`, {""")

# ---------------------------------------------------------------- kaydırıcı: bağlam + aria
p("k20-slider-sig", """  function bl({ label: e, stops: t, value: n, onChange: r }) {""",
  """  function bl({ label: e, stops: t, value: n, onChange: r, cx: C = `tone` }) {""")
p("k20-slider-name", """              children: u ? __Ic(`tone`, u.name) : I(`Slide to the shade closest to yours`),""",
  """              children: u ? __Ic(C, u.name) : I(`Slide to the shade closest to yours`),""")
p("k20-slider-aria", """          "aria-valuetext": n || `Not chosen`,""",
  """          "aria-valuetext": n ? __Ic(C, n) : I(`Not chosen`),""")

# ---------------------------------------------------------------- göz rengi aileleri
p("k20-eyefam", """    [`eyefam.brown`, [`Black brown`, `Dark brown`, `Chestnut`, `Brown`, `Light brown`], `Brown`],""",
  """    [`Brown`, [`Black brown`, `Dark brown`, `Chestnut`, `Brown`, `Light brown`]],""")
p("k20-hairsw-sig", """  function __HairSw({ label: e, value: n, onChange: r, fams: F = __HAIR_FAM, src: S = Ec, def: D = 1 }) {""",
  """  function __HairSw({ label: e, value: n, onChange: r, fams: F = __HAIR_FAM, src: S = Ec, def: D = 1, cx: C = `tone`, fx: G = null }) {""")
p("k20-hairsw-tab", """                children: e[2] && I(e[0]) === e[0] ? e[2] : I(e[0]),""",
  """                children: G ? __Ic(G, e[0]) : I(e[0]),""")
p("k20-hairsw-slider", """        (0, R.jsx)(bl, { label: e, stops: t, value: n, onChange: r }),""",
  """        (0, R.jsx)(bl, { label: e, stops: t, value: n, onChange: r, cx: C }),""")
p("k20-eye-section", """          title: I(`Eyes`),
          value: e[`Eye color`] || void 0,
          children: (0, R.jsx)(__HairSw, {
            label: I(`Eye colour`),
            fams: __EYE_FAM,""", """          title: I(`Eyes`),
          value: e[`Eye color`] || void 0,
          vc: `eye`,
          children: (0, R.jsx)(__HairSw, {
            label: I(`Eye colour`),
            fams: __EYE_FAM,
            cx: `eye`,
            fx: `eyefam`,""")
p("k20-wl", """  function wl({ title: e, value: t, children: n }) {""", """  function wl({ title: e, value: t, children: n, vc: V }) {""")
p("k20-wl-value", """            t && (0, R.jsx)(`span`, { children: I(t) }),""",
  """            t && (0, R.jsx)(`span`, { children: V ? __Ic(V, t) : I(t) }),""")
p("k20-eye-tip", """              eye: __lc(I(e)),""", """              eye: __lc(__Ic(`eye`, e)),""")

# ---------------------------------------------------------------- saç kalınlığı bağlamı
p("k20-cl-sig", """  function Cl({ label: e, options: t, value: n, onPick: r }) {""",
  """  function Cl({ label: e, options: t, value: n, onPick: r, cx: C }) {""")
p("k20-cl-opt", """            onClick: () => r(n === e ? `` : e),
            children: I(e),""", """            onClick: () => r(n === e ? `` : e),
            children: C ? __Ic(C, e) : I(e),""")
p("k20-thick-cl", """              options: __optThick,""", """              options: __optThick,
              cx: `thick`,""")
p("k20-hair-summary", """            [e[`Hair type`], e[`Hair thickness`], e[`Hair color`]]
              .filter(Boolean)
              .map((e) => I(e))""", """            [I(e[`Hair type`] || ``), __Ic(`thick`, e[`Hair thickness`] || ``), I(e[`Hair color`] || ``)]
              .filter(Boolean)""")

# ---------------------------------------------------------------- hesap silme ve politika metni
p("k20-delete-row", """                  children: I(`Permanently deletes your account and all of its data.`),""",
  """                  children: I(`Permanently deletes your account and personal data. A small credit counter stays on this device.`),""")
p("k20-policy-choices", """              `You can withdraw your consent here, clear your data with “Clear everything”, or delete everything with “Delete account”.`,""",
  """              `You can withdraw your consent here, clear your data with “Clear everything”, or delete your account and personal data with “Delete account”.`,""")

# ---------------------------------------------------------------- yasal bağlantılar dili taşır
p("k20-legal-privacy", """          e.privacyPolicyUrl && n(e.privacyPolicyUrl, I(`Read the full privacy policy`)),""",
  """          e.privacyPolicyUrl && n(__legalUrl(e.privacyPolicyUrl), I(`Read the full privacy policy`)),""")
p("k20-legal-terms", """          e.termsUrl && n(e.termsUrl, I(`Read the full terms of use`)),""",
  """          e.termsUrl && n(__legalUrl(e.termsUrl), I(`Read the full terms of use`)),""")
p("k20-legal-privacy2", """                  href: i.privacyPolicyUrl,""", """                  href: __legalUrl(i.privacyPolicyUrl),""")
