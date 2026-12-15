# 20. tur (l) — üçüncü test turunda kalan sorunların düzeltmeleri. patches.py içinden exec ile çalışır.
# Alan: arayüz, yerleşim, erişilebilirlik.

# ---------------------------------------------------------------- ad alanı: ham HTML ve kontrol karakterleri ayıklanır
p("20l-ad-temizle-fn", """  var Lc = {""",
r"""  // 20l: ad alanı. Etiket benzeri parçalar ("<img …>"), < > ile kontrol ve yön karakterleri ayıklanır,
  // en çok 40 karakter kalır. Yazarken, kaydederken ve eski kayıt okunurken uygulanır.
  function __cleanName(e) {
    return String(e ?? ``)
      .replace(/<[^>]*>?/g, ``)
      .replace(/[<>\u0000-\u001f\u007f-\u009f\u200b-\u200f\u2028-\u202e\u2066-\u2069\ufeff]/g, ``)
      .slice(0, 40);
  }
  var Lc = {""")
p("20l-ad-yaz", """onChange: (e) => s(`Name`)(e.target.value),""",
"""onChange: (e) => s(`Name`)(__cleanName(e.target.value)),""")
p("20l-ad-kaydet", """      Ct({ ...Lc, ...n }), We(null);""",
"""      (n.Name = __cleanName(n.Name).trim()), Ct({ ...Lc, ...n }), We(null);""")
p("20l-ad-yukle", """              : Y(n, 160));
    let a = (Array.isArray(t.customRoutines)""",
"""              : Y(n, 160));
    // 20l: eski kayıttaki ad da temizlenir.
    i.Name = __cleanName(i.Name).trim();
    let a = (Array.isArray(t.customRoutines)""")
p("20l-ad-tanisma", """Name: e.name || St.Name || ``,""",
"""Name: __cleanName(e.name || St.Name || ``).trim(),""")
p("20l-ad-selam", """wt = (St.Name ?? ``).trim().split(/\\s+/)[0] ?? ``,""",
"""wt = __cleanName(St.Name).trim().split(/\\s+/)[0] ?? ``,""")

# ---------------------------------------------------------------- yenilemeden sonra fotoğrafın yerinde küçük not
p("20l-foto-iz", """    let o = Fd(e.review);
    return o && (r.review = o), r;""",
"""    // 20l: fotoğraf saklanmaz; yalnızca "bu mesajda fotoğraf vardı" bilgisi kalır.
    t === `user` && (typeof e.image == `string` || e.hadPhoto === !0) && (r.hadPhoto = !0);
    let o = Fd(e.review);
    return o && (r.review = o), r;""")
p("20l-foto-not", """                                            : e.text,
                                        },""",
"""                                            : e.hadPhoto
                                              ? (0, R.jsxs)(R.Fragment, {
                                                  children: [
                                                    (0, R.jsx)(`span`, {
                                                      className: `bubble-photo-gone`,
                                                      children: I(`Photo shown only during that visit`),
                                                    }),
                                                    (0, R.jsx)(`span`, {
                                                      className: `bubble-caption`,
                                                      children: e.text,
                                                    }),
                                                  ],
                                                })
                                              : e.text,
                                        },""")

# ---------------------------------------------------------------- ürün tablosu: boş uyum "–" yerine soluk metin
p("20l-uyum-bos", """                  className: `pick-row-fit`,
                  role: `cell`,
                  children:
                    i === void 0
                      ? (0, R.jsx)(`em`, { children: `–` })""",
"""                  className: `pick-row-fit ${i === void 0 ? `is-empty` : ``}`,
                  role: `cell`,
                  children:
                    i === void 0
                      ? // 20l: "–" artı düğmesiyle birlikte −/+ ayarlayıcısı gibi okunuyordu.
                        (0, R.jsx)(`span`, { className: `pick-fit-none`, children: I(`No profile yet`) })""")

# ---------------------------------------------------------------- "Daha fazlası" tepsisi: simgelerin altında etiket, gizle = ×
p("20l-tepsi-etiket", """                  className: `header-tray-item`,
                  style: { "--i": e.length - 1 - n },
                  children: t,""",
"""                  className: `header-tray-item`,
                  style: { "--i": e.length - 1 - n },
                  // 20l: menüdeki gibi simgenin altında kısa görünür etiket.
                  children: t?.props?.[`data-label`]
                    ? (0, R.jsxs)(R.Fragment, {
                        children: [
                          t,
                          (0, R.jsx)(`span`, {
                            className: `tray-label`,
                            "aria-hidden": `true`,
                            children: t.props[`data-label`],
                          }),
                        ],
                      })
                    : t,""")
p("20l-tepsi-gizle", """(0, R.jsx)(po, { className: `tray-chev`, "aria-hidden": `true` }),""",
"""// 20l: gizleme simgesi ileri/geri oku gibi okunmasın diye ×.
            (0, R.jsx)(No, { className: `tray-chev`, "aria-hidden": `true` }),
            (0, R.jsx)(`span`, { className: `tray-label tray-handle-label`, "aria-hidden": `true`, children: I(`Close`) }),""")
p("20l-tepsi-gecmis", """title: L(`tray.history`),""",
"""title: L(`tray.history`),
                          "data-label": I(`History`),""")
p("20l-tepsi-ekle", """title: L(`tray.add`),""",
"""title: L(`tray.add`),
                          "data-label": I(`Add`),""")

# ---------------------------------------------------------------- menü alt kısayolları: kredi (tek elle ikinci yol)
p("20l-menu-kredi", """                          (0, R.jsx)(`span`, { className: `esc-tool-label`, "aria-hidden": `true`, children: I(`Settings`) }),
                        ],
                      }),""",
"""                          (0, R.jsx)(`span`, { className: `esc-tool-label`, "aria-hidden": `true`, children: I(`Settings`) }),
                        ],
                      }),
                      // 20l: kredi paneli yalnızca sağ üstteki paradan açılmasın; başparmak bölgesinde ikinci yol.
                      (0, R.jsx)(q, {
                        variant: `ghost`,
                        size: `icon`,
                        "aria-label": __adornPremium ? I(`Unlimited messages`) : I(`{n} credits`, { n: __crGet().bal }),
                        title: I(`Credits`),
                        className: `esc-tool esc-tool-credits`,
                        onClick: () => window.dispatchEvent(new CustomEvent(`adorn:credits`, { detail: {} })),
                        children: [
                          (0, R.jsx)(__Coin, { size: 20 }),
                          (0, R.jsx)(`span`, { className: `esc-tool-label`, "aria-hidden": `true`, children: I(`Credits`) }),
                        ],
                      }),""")

# ---------------------------------------------------------------- tanıtım turu yazmayı engellemez
p("20l-tur-dinle", """    let o = n === t.length - 1,
      s = window.innerHeight,""",
"""    // 20l: tur yazmayı engellemez. Kart dışına dokunmak turu kapatır ve dokunuş alttaki öğeye geçer;
    // yazı alanına odaklanınca tur kapanır; odak turdayken basılan harf yazı alanına yönlenir (kaybolmaz).
    (0, y.useEffect)(() => {
      let t = (t) => {
          t.target instanceof Element && !t.target.closest(`.tour-card`) && e();
        },
        n = (t) => {
          t.target instanceof Element && t.target.closest(`.composer`) && e();
        },
        r = (t) => {
          if (t.defaultPrevented || t.ctrlKey || t.metaKey || t.altKey || t.isComposing || t.key.length !== 1) return;
          let n = document.activeElement;
          // Tab ile tur düğmesine gelinmişse boşluk düğmeye basar.
          if (t.key === ` ` && n?.closest?.(`.tour-actions`)) return;
          if (n?.matches?.(`input, textarea, select, [contenteditable=true]`) && !n.closest(`.tour`)) return;
          let i = document.querySelector(`.composer textarea`);
          i && !i.disabled && (i.focus({ preventScroll: !0 }), e());
        };
      return (
        document.addEventListener(`pointerdown`, t, !0),
        document.addEventListener(`focusin`, n, !0),
        window.addEventListener(`keydown`, r, !0),
        () => {
          document.removeEventListener(`pointerdown`, t, !0),
            document.removeEventListener(`focusin`, n, !0),
            window.removeEventListener(`keydown`, r, !0);
        }
      );
    }, [e]);
    let o = n === t.length - 1,
      s = window.innerHeight,""")
p("20l-tur-adim", """      className: `tour`,
      role: `dialog`,""",
"""      className: `tour`,
      "data-step": n,
      role: `dialog`,""")
p("20l-tur-odak", """        e.classList.contains(`tour`)
          ? e.querySelector(`.tour-actions button:last-child`)""",
"""        e.classList.contains(`tour`)
          ? // 20l: ilk adımda odak düğmede değil başlıkta: boşluk "Skip"e basmaz, yazılan harf yazı alanına gider.
            e.dataset.step === `0`
            ? head2(e.querySelector(`.tour-card strong`))
            : e.querySelector(`.tour-actions button:last-child`)""")
p("20l-tur-odak-fn", """      head = (e) => {
        let t = e.querySelector(`h1, h2`);""",
"""      head2 = (e) => (e && !e.hasAttribute(`tabindex`) && e.setAttribute(`tabindex`, `-1`), e),
      head = (e) => {
        let t = e.querySelector(`h1, h2`);""")
