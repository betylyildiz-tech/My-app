# 19. tur (h) — ikinci test turunda kalan sorunların düzeltmeleri. patches.py içinden exec ile çalışır.
# Alan: erişilebilirlik, yerleşim, bildirimler.
#  - Onay paneli: "16 or older" kutusu yapışkan düğme çubuğunun içinde, düğmenin hemen üstünde; kutu
#    işaretlenmeden düğmeye basılırsa kutu vurgulanır ve "Confirm your age to continue" yazar.
#  - Menü altındaki Kurslar / Kayıtlı / Ayarlar simgelerine görünür kısa etiket; tepsi tutamacı üç nokta.
#  - Sohbet cevabı görünmez bir aria-live bölgesinden kısa girişiyle duyurulur.
#  - İç içe onay soruları (role=alertdialog) da odak yöneticisinin hapsine girer.
#  - Bildirimler: görev "Geri al" bildirimleri tek bildirimde birleşir (son görev), glow hatırlatması
#    pencere açılınca kapanır; paylaşım kartında ve turda bildirim kartları örtmez (CSS).
#  - Geçmişten yeniden açılan sohbette de "Open now" etiketi; ana ekranın altında menü kısayolu.

# ---------------------------------------------------------------- onay paneli: yaş kutusu düğme çubuğunda
p("19h-onay-yas-durum", """    let [__age, __setAge] = (0, y.useState)(!1);""",
"""    let [__age, __setAge] = (0, y.useState)(!1),
      [__ageNudge, __setAgeNudge] = (0, y.useState)(!1),
      __ageRef = (0, y.useRef)(null);""")

p("19h-onay-yas-kutusu", """        (0, R.jsxs)(`label`, {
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
            }),""",
"""        // 19h: yaş kutusu yapışkan düğme çubuğunun içinde; her ekran boyutunda ve büyük yazıda görünür.
        // Kutu işaretlenmeden düğmeye basılırsa sessiz kalınmaz: kutu vurgulanır, odak kutuya gider, ipucu yazılır.
        (0, R.jsxs)(`div`, {
          className: `adorn-sheet-actions has-age`,
          children: [
            (0, R.jsxs)(`label`, {
              className: `adorn-sheet-age ${__ageNudge && !__age ? `is-nudged` : ``}`,
              children: [
                (0, R.jsx)(`input`, {
                  ref: __ageRef,
                  type: `checkbox`,
                  checked: __age,
                  "aria-describedby": __ageNudge && !__age ? `adorn-age-hint` : void 0,
                  "aria-invalid": __ageNudge && !__age ? `true` : void 0,
                  onChange: (e) => {
                    __setAge(e.target.checked), e.target.checked && __setAgeNudge(!1);
                  },
                }),
                (0, R.jsx)(`span`, { children: I(`I’m 16 or older`) }),
              ],
            }),
            __ageNudge &&
              !__age &&
              (0, R.jsx)(`p`, {
                id: `adorn-age-hint`,
                className: `adorn-sheet-hint`,
                role: `alert`,
                children: I(`Confirm your age to continue`),
              }),
            (0, R.jsx)(q, {
              "aria-disabled": __age ? void 0 : `true`,
              className: __age ? `` : `is-waiting`,
              onClick: () => {
                if (!__age) {
                  to(`warning`), __setAgeNudge(!0), __ageRef.current?.focus({ preventScroll: !0 });
                  return;
                }
                to(`success`), e();
              },
              children: I(`Agree and continue`),
            }),""")

# ---------------------------------------------------------------- menü altı simgelerine görünür etiket
p("19h-menu-kurslar", """                          "aria-label": m(`esc.courses`),
                          title: m(`esc.courses`),
                          onClick: c,
                          children: (0, R.jsx)(go, {}),""",
"""                          "aria-label": m(`esc.courses`),
                          title: m(`esc.courses`),
                          className: `esc-tool`,
                          onClick: c,
                          children: [
                            (0, R.jsx)(go, {}),
                            (0, R.jsx)(`span`, { className: `esc-tool-label`, "aria-hidden": `true`, children: I(`Courses`) }),
                          ],""")
p("19h-menu-kayitli", """                        "aria-label": m(`esc.rituals`),
                        title: m(`esc.rituals`),
                        onClick: a,
                        children: (0, R.jsx)(uo, {}),""",
"""                        "aria-label": m(`esc.rituals`),
                        title: m(`esc.rituals`),
                        className: `esc-tool`,
                        onClick: a,
                        children: [
                          (0, R.jsx)(uo, {}),
                          (0, R.jsx)(`span`, { className: `esc-tool-label`, "aria-hidden": `true`, children: I(`Saved`) }),
                        ],""")
p("19h-menu-ayarlar", """                        "aria-label": m(`esc.settings`),
                        title: m(`esc.settings`),
                        onClick: s,
                        children: (0, R.jsx)(Sc, {}),""",
"""                        "aria-label": m(`esc.settings`),
                        title: m(`esc.settings`),
                        className: `esc-tool`,
                        onClick: s,
                        children: [
                          (0, R.jsx)(Sc, {}),
                          (0, R.jsx)(`span`, { className: `esc-tool-label`, "aria-hidden": `true`, children: I(`Settings`) }),
                        ],""")

# ---------------------------------------------------------------- tepsi tutamacı: geri oku yerine üç nokta
# Kapalıyken üç nokta ("Daha fazla"), açılırken/açıkken sağa bakan ok (tepsiyi geri itmek) çapraz geçişle.
p("19h-tepsi-tutamac", """          "aria-label": a ? I(`Hide actions`) : t,
          "aria-expanded": a,
          title: t,
          ...u,
          onClick: () => {
            o((e) => !e);
          },
          children: (0, R.jsx)(po, { "aria-hidden": `true` }),""",
"""          "aria-label": a ? I(`Hide actions`) : I(`More`),
          "aria-expanded": a,
          title: I(`More`),
          ...u,
          onClick: () => {
            o((e) => !e);
          },
          children: [
            (0, R.jsxs)(`svg`, {
              className: `tray-dots`,
              viewBox: `0 0 24 24`,
              fill: `currentColor`,
              "aria-hidden": `true`,
              children: [
                (0, R.jsx)(`circle`, { cx: 5, cy: 12, r: 1.7 }),
                (0, R.jsx)(`circle`, { cx: 12, cy: 12, r: 1.7 }),
                (0, R.jsx)(`circle`, { cx: 19, cy: 12, r: 1.7 }),
              ],
            }),
            (0, R.jsx)(po, { className: `tray-chev`, "aria-hidden": `true` }),
          ],""")

# ---------------------------------------------------------------- sohbet cevabının duyurulması
p("19h-cevap-duyuru-bilesen", """  // 18b: tamamlanan görev için 5 sn'lik "Geri al" bildirimi""",
"""  // 19h: sohbet cevabı ekran okuyucuya duyurulur. Görünmez, kibar (polite) bir bölge; yalnızca bu
  // oturumda gelen yeni cevabı kısa girişiyle okur (geçmişten açılan sohbet yeniden okunmaz).
  function __ChatLive({ msgs: e }) {
    let [t, n] = (0, y.useState)(``),
      r = (0, y.useRef)(null),
      i = e.at(-1),
      a = i && i.role !== `user` ? i : null,
      o = a ? (a.pending && !a.text ? `wait` : a.pending ? `` : a.text || ``) : ``;
    (0, y.useEffect)(() => {
      if (r.current === null) {
        r.current = e.length + `|` + o;
        return;
      }
      let t = e.length + `|` + o;
      if (t === r.current || !o) return;
      if (((r.current = t), o === `wait`)) {
        n(I(`Adorn is replying…`));
        return;
      }
      let i = String(o).replace(/[#*_`>|]+/g, ` `).replace(/\\s+/g, ` `).trim(),
        a = (i.match(/^.{1,220}?[.!?。！？](?=\\s|$)/) || [i.slice(0, 200)])[0];
      n(``), window.setTimeout(() => n(`${I(`Adorn replied:`)} ${a}`), 60);
    }, [e.length, o]);
    return (0, R.jsx)(`div`, {
      className: `sr-only chat-live`,
      role: `status`,
      "aria-live": `polite`,
      "aria-atomic": `true`,
      children: t,
    });
  }
  // 18b: tamamlanan görev için 5 sn'lik "Geri al" bildirimi""")
p("19h-cevap-duyuru-yeri", """                              className: `messages`,
                              children: [
                                Ye.map((e, t) =>""",
"""                              className: `messages`,
                              children: [
                                (0, R.jsx)(__ChatLive, { msgs: Ye }),
                                Ye.map((e, t) =>""")

# ---------------------------------------------------------------- bildirimler: tek "Geri al", hatırlatma kapanır
p("19h-geri-al-tek", """  function __glowUndo(e, t) {
    let n = La(I(`{task} done`, { task: e }), {
      action: { label: I(`Undo`), onClick: t },
      duration: 5e3,
    });
    window.setTimeout(() => La.dismiss(n), 5400);
  }""",
"""  // 19h: üst üste görev tamamlanınca bildirimler yığılmaz; aynı kimlikle tek bildirim son görevi gösterir.
  var __guT = 0;
  function __glowUndo(e, t) {
    La(I(`{task} done`, { task: e }), {
      id: `glow-undo`,
      action: { label: I(`Undo`), onClick: t },
      duration: 5e3,
    });
    window.clearTimeout(__guT), (__guT = window.setTimeout(() => La.dismiss(`glow-undo`), 5400));
  }""")
p("19h-hatirlatma-kapan", """      let i = La(I(`Today’s glow-up is waiting`), {
        action: { label: I(`Open`), onClick: t },
        duration: 5e3,
      });
      window.setTimeout(() => La.dismiss(i), 5400);""",
"""      let i = La(I(`Today’s glow-up is waiting`), {
        action: { label: I(`Open`), onClick: t },
        duration: 5e3,
      });
      // 19h: glow penceresi (menüden ya da başka yoldan) açılınca hatırlatma hemen kapanır.
      let a = Date.now(),
        o = window.setInterval(() => {
          (document.querySelector(`.glow-page`) || Date.now() - a > 5400) &&
            (window.clearInterval(o), La.dismiss(i));
        }, 200);""")

# ---------------------------------------------------------------- geçmiş: yeniden açılan sohbette "Open now"
p("19h-gecmis-acik", """                                          (0, R.jsx)(`small`, {
                                            children: I(
                                              Vt""",
"""                                          (0, R.jsx)(`small`, {
                                            children: $e === e.id ? L(`history.openNow`) : I(
                                              Vt""")
p("19h-gecmis-acik-aria", """                                    variant:
                                      $e === e.id ? `secondary` : `ghost`,
                                    className: `history-button`,""",
"""                                    variant:
                                      $e === e.id ? `secondary` : `ghost`,
                                    "aria-current": $e === e.id ? `true` : void 0,
                                    className: `history-button`,""")
p("19h-gecmis-acik-tr", """        "history.openNow": `Açık`,""", """        "history.openNow": `Şu an açık`,""")

# ---------------------------------------------------------------- odak: iç içe onay soruları (alertdialog)
p("19h-odak-alertdialog", """        [...document.querySelectorAll(`[role=dialog][aria-modal=true]`)].filter(
          (e) => vis(e) && !e.classList.contains(`is-closing`) && !e.closest(`[aria-hidden=true],[inert]`),
        ),
      top = () => {
        let e = mods();""",
"""        [...document.querySelectorAll(`[role=dialog][aria-modal=true], [role=alertdialog][aria-modal=true]`)].filter(
          (e) => vis(e) && !e.classList.contains(`is-closing`) && !e.closest(`[aria-hidden=true],[inert]`),
        ),
      top = () => {
        let e = mods(),
          // 19h: bir panelin içindeki onay sorusu (ör. profil "Save your changes?") açıkken odak onda kalır.
          __ad = e.filter((e) => e.getAttribute(`role`) === `alertdialog`);
        if (__ad.length) return __ad.at(-1);""")

# ---------------------------------------------------------------- ana ekranın altında menü kısayolu (tek el)
p("19h-ana-menu-kisayol", """        (0, R.jsx)(`p`, { className: `home-foot`, children: a }),
      ],
    });""",
"""        (0, R.jsx)(`p`, { className: `home-foot`, children: a }),
        // 19h: tek el kullanımı için menüye ekranın alt yarısından ulaşılabilen kısayol.
        (0, R.jsxs)(`button`, {
          type: `button`,
          className: `home-menu-link`,
          onClick: () => document.querySelector(`.header-brand .header-icon`)?.click(),
          children: [(0, R.jsx)(yc, { name: `menu`, "aria-hidden": `true` }), I(`Explore beauty areas`)],
        }),
      ],
    });""")
