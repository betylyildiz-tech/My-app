# 18. tur (e) — 100 sanal kullanıcı testinin düzeltmeleri. patches.py içinden exec ile çalışır.
# Alan: yerleşim, tema ve erişilebilirlik.
#  - Yazı boyutu: CSS'teki px yazı boyutları ve satır aralıkları açılışta rem'e çevrilir (11 px altı 11 px'e
#    çıkar), kök yazı boyutu tarayıcı ayarından gelir; Ayarlar'a "Yazı boyutu" (Standart / Büyük / Çok büyük).
#  - Tema: ilk açılışta sistem teması izlenir; Ayarlar'a "Sistem" seçeneği (varsayılan); theme-color meta
#    etiketi gerçek zemin rengini alır.
#  - Klavye ve odak: modal paneller odağı içeride tutar, Escape kredi paneli, tur, karşılama ve paylaşım
#    panellerini de kapatır, kapanınca odak tetikleyiciye döner, onboarding'de odak yeni sorunun başlığına
#    gider; yazısız simge düğmeleri uzun basınca/üzerine gelince küçük bir etiket gösterir.
#  - Sohbet: yeni cevapta ve "Read the full answer" açılınca içerik yazma çubuğunun üstüne kayar; hareketi
#    azalt açıkken kaydırma anlık olur.
# ---------------------------------------------------------------- yardımcılar (Po'nun hemen önüne)
p("18e-yardimcilar", """  function Po() {
    let [e, t] = (0, y.useState)(`light`),
      n = (0, y.useRef)(!1);
""", """  // 18e: yazı boyutu. Kök yazı boyutu tarayıcı/sistem ayarından (100%) gelir; seçilen ölçek
  // html[data-text-size] ile uygulanır. CSS'teki px yazı boyutları ve satır aralıkları rem'e çevrilir,
  // böylece 11/13/15/17/22 ölçeği oranlarıyla birlikte büyür. 11 px altındaki metinler 11 px'e çıkar.
  var __tsKey = `adorn:text-size`,
    __thKey = `adorn:theme-pref`,
    __thMetaT = 0,
    __uiForce = null;
  function __tsGet() {
    try {
      let e = localStorage.getItem(__tsKey);
      return e === `large` || e === `xlarge` ? e : `standard`;
    } catch {
      return `standard`;
    }
  }
  function __tsApply(e) {
    let t = document.documentElement;
    e === `standard` ? delete t.dataset.textSize : (t.dataset.textSize = e);
  }
  function __tsSet(e) {
    try {
      e === `standard` ? localStorage.removeItem(__tsKey) : localStorage.setItem(__tsKey, e);
    } catch {}
    __tsApply(e), __uiForce?.((e) => e + 1);
  }
  function __remify() {
    let e = (t) => {
      let n;
      try {
        n = t.cssRules;
      } catch {
        return;
      }
      if (n)
        for (let r of n) {
          if (r.style)
            for (let i of [`font-size`, `line-height`]) {
              let a = /^\\s*(\\d*\\.?\\d+)px\\s*$/.exec(r.style.getPropertyValue(i));
              if (!a) continue;
              let o = parseFloat(a[1]);
              i === `font-size` && o > 0 && o < 11 && (o = 11),
                r.style.setProperty(i, `${+(o / 16).toFixed(5)}rem`, r.style.getPropertyPriority(i));
            }
          r.cssRules && e(r);
        }
    };
    for (let t of document.styleSheets) e(t);
  }
  // 18e: tema tercihi: system (varsayılan) | light | dark.
  function __thGet() {
    try {
      let e = localStorage.getItem(__thKey);
      return e === `light` || e === `dark` || e === `system` ? e : null;
    } catch {
      return null;
    }
  }
  var __thP = __thGet() ?? `system`;
  function __thSys() {
    return window.matchMedia?.(`(prefers-color-scheme: dark)`).matches ? `dark` : `light`;
  }
  function __thRes(e = __thP) {
    return e === `system` ? __thSys() : e;
  }
  function __thStore(e) {
    try {
      localStorage.setItem(__thKey, e);
    } catch {}
  }
  function __thSetPref(e, t) {
    (__thP = e), __thStore(e), t(__thRes(e)), __uiForce?.((e) => e + 1);
  }
  // Tarayıcı çubuğu rengi: temanın gerçek zemin rengi (body, yoksa html).
  function __thColor() {
    let e = (e) => {
      let t = e && getComputedStyle(e).backgroundColor;
      return t && t !== `transparent` && !/^rgba\\(.*,\\s*0\\)$/.test(t) ? t : null;
    };
    return e(document.body) || e(document.documentElement);
  }
  function __motion() {
    return window.matchMedia?.(`(prefers-reduced-motion: reduce)`).matches ? `auto` : `smooth`;
  }
  // "Read the full answer" açılınca blok yazma çubuğunun üstüne gelsin; düğme başlığın altına girmesin.
  function __revealAbove(e) {
    let t = () => {
      if (!e?.isConnected) return;
      let n = document.querySelector(`.composer-wrap`) ?? document.querySelector(`.composer`),
        r = n ? n.getBoundingClientRect().top : window.innerHeight,
        i = (e.closest(`.reply-more`) ?? e).getBoundingClientRect(),
        a = e.getBoundingClientRect(),
        o = document.querySelector(`.app-header`)?.getBoundingClientRect().bottom ?? 0,
        s = Math.min(i.bottom - (r - 16), a.top - o - 12);
      s > 0 && window.scrollBy({ top: s, behavior: __motion() });
    };
    window.requestAnimationFrame(() => window.requestAnimationFrame(t));
  }
  // 18e: klavye ve odak yöneticisi. Modal paneller (role=dialog + aria-modal) odağı içeride tutar,
  // açılınca odak panele, kapanınca tetikleyiciye döner; Escape kendi işleyicisi olmayan panelleri kapatır.
  function __a11yInit() {
    if (window.__a11yOn || !document.body) return;
    window.__a11yOn = !0;
    let F = `a[href],button:not([disabled]),input:not([disabled]):not([type=hidden]),select:not([disabled]),textarea:not([disabled]),[tabindex]:not([tabindex="-1"])`,
      vis = (e) =>
        !!e && e.isConnected && e.getClientRects().length > 0 && getComputedStyle(e).visibility !== `hidden`,
      mods = () =>
        [...document.querySelectorAll(`[role=dialog][aria-modal=true]`)].filter(
          (e) => vis(e) && !e.classList.contains(`is-closing`) && !e.closest(`[aria-hidden=true],[inert]`),
        ),
      top = () => {
        let e = mods();
        if (e.length > 1) {
          let t = e.filter((e) => !e.classList.contains(`tour`));
          t.length && (e = t);
        }
        if (e.length < 2) return e[0] ?? null;
        let t = e.filter((e) => {
          let t = e.getBoundingClientRect(),
            n = document.elementFromPoint(t.left + t.width / 2, t.top + t.height / 2);
          return n && e.contains(n);
        });
        return (t.length ? t : e).at(-1);
      },
      foc = (e) => [...e.querySelectorAll(F)].filter((e) => vis(e) && !e.closest(`[inert],[aria-hidden=true]`)),
      head = (e) => {
        let t = e.querySelector(`h1, h2`);
        return t && !t.hasAttribute(`tabindex`) && t.setAttribute(`tabindex`, `-1`), t;
      },
      pref = (e) =>
        e.classList.contains(`tour`)
          ? e.querySelector(`.tour-actions button:last-child`)
          : e.classList.contains(`onboarding`)
            ? head(e)
            : null,
      go = (e) => e?.focus?.({ preventScroll: !0 }),
      lastOut = null,
      saved = new Map(),
      headTxt = ``,
      queued = !1;
    document.addEventListener(
      `focusin`,
      (e) => {
        e.target instanceof Element && !e.target.closest(`[role=dialog]`) && (lastOut = e.target);
      },
      !0,
    );
    let fallback = () => document.querySelector(`.header-brand .header-icon`),
      run = () => {
        queued = !1;
        for (let [e, t] of saved)
          if (!vis(e) || e.classList.contains(`is-closing`)) {
            saved.delete(e);
            let n = document.activeElement;
            if (!n || n === document.body || !n.isConnected || e.contains(n)) {
              let e = vis(t) ? t : fallback();
              vis(e) && !e.closest(`[aria-hidden=true],[inert]`) && go(e);
            }
          }
        let e = top();
        if (!e) return;
        let t = document.activeElement;
        if (e.classList.contains(`onboarding`)) {
          let n = head(e),
            r = n?.textContent ?? ``;
          if (n && r !== headTxt) {
            (headTxt = r), (!t || t === document.body || e.contains(t)) && go(n);
            return;
          }
        }
        (!t || t === document.body || !e.contains(t)) &&
          window.setTimeout(() => {
            let t = document.activeElement;
            if (!vis(e) || (t && t !== document.body && e.contains(t))) return;
            let n = pref(e);
            n || (e.hasAttribute(`tabindex`) || e.setAttribute(`tabindex`, `-1`), (n = e)), go(n);
          }, 40);
      },
      note = () => {
        for (let e of document.querySelectorAll(`[role=dialog]`))
          if (!saved.has(e) && vis(e) && !e.classList.contains(`is-closing`)) {
            let t = document.activeElement;
            saved.set(e, t && t !== document.body && !e.contains(t) ? t : lastOut);
          }
        queued || ((queued = !0), window.requestAnimationFrame(run));
      };
    new MutationObserver(note).observe(document.body, {
      childList: !0,
      subtree: !0,
      attributes: !0,
      attributeFilter: [`class`, `aria-modal`],
    }),
      note(),
      document.addEventListener(
        `keydown`,
        (e) => {
          if (e.key !== `Tab` || e.defaultPrevented || e.altKey || e.ctrlKey || e.metaKey) return;
          let t = top();
          if (!t) return;
          let n = foc(t),
            r = document.activeElement;
          if (!n.length) {
            e.preventDefault();
            return;
          }
          let i = n.indexOf(r);
          if (!t.contains(r)) {
            e.preventDefault(), go(e.shiftKey ? n.at(-1) : n[0]);
            return;
          }
          if (i === -1) {
            window.setTimeout(() => {
              t.contains(document.activeElement) || go(n[0]);
            }, 0);
            return;
          }
          e.shiftKey && i === 0
            ? (e.preventDefault(), go(n.at(-1)))
            : !e.shiftKey && i === n.length - 1 && (e.preventDefault(), go(n[0]));
        },
        !0,
      ),
      window.addEventListener(`keydown`, (e) => {
        if (e.key !== `Escape` || e.defaultPrevented) return;
        let t = top();
        if (!t) return;
        let n = t.classList.contains(`tour`)
          ? t.querySelector(`.tour-actions button`)
          : t.classList.contains(`welcome-overlay`)
            ? t.querySelector(`.welcome-actions button:last-child`)
            : t.matches(`.credits-overlay, .share-overlay`)
              ? t
              : null;
        n && n.click();
      });
    // Yazısız simge düğmeleri: uzun basınca (dokunmatik), üzerine gelince (fare) ya da klavyeyle odaklanınca
    // erişilebilir adını küçük bir etiketle gösterir.
    let tip = null,
      tipT = 0,
      longT = 0,
      eat = !1,
      lab = (e) => {
        let t = e instanceof Element ? e.closest(`button, [role=button], a[href]`) : null;
        if (!t || t.textContent.trim()) return null;
        let n = (t.getAttribute(`aria-label`) || ``).trim();
        return n ? [t, n] : null;
      },
      hide = () => {
        window.clearTimeout(tipT), tip && (tip.remove(), (tip = null));
      },
      show = (e, t, n = 0) => {
        hide();
        let r = document.createElement(`div`);
        (r.className = `a11y-tip`), r.setAttribute(`aria-hidden`, `true`), (r.textContent = t), document.body.appendChild(r), (tip = r);
        let i = e.getBoundingClientRect(),
          a = r.getBoundingClientRect(),
          o = i.top - a.height - 8;
        o < 8 && (o = i.bottom + 8);
        let s = Math.min(Math.max(8, i.left + i.width / 2 - a.width / 2), window.innerWidth - a.width - 8);
        (r.style.left = `${s}px`), (r.style.top = `${o}px`), n && (tipT = window.setTimeout(hide, n));
      };
    document.addEventListener(
      `pointerdown`,
      (e) => {
        if (e.pointerType === `mouse`) return;
        let t = lab(e.target);
        window.clearTimeout(longT),
          (eat = !1),
          t &&
            (longT = window.setTimeout(() => {
              (eat = !0), show(t[0], t[1], 1600);
            }, 450));
      },
      !0,
    );
    for (let e of [`pointerup`, `pointercancel`, `pointermove`])
      document.addEventListener(
        e,
        (t) => {
          (e === `pointermove` && Math.abs(t.movementX) + Math.abs(t.movementY) < 6) || window.clearTimeout(longT);
        },
        !0,
      );
    document.addEventListener(
      `click`,
      (e) => {
        eat && ((eat = !1), e.preventDefault(), e.stopPropagation());
      },
      !0,
    ),
      document.addEventListener(
        `contextmenu`,
        (e) => {
          lab(e.target) && e.preventDefault();
        },
        !0,
      ),
      document.addEventListener(`pointerover`, (e) => {
        if (e.pointerType !== `mouse`) return;
        let t = lab(e.target);
        t && !t[0].hasAttribute(`title`) && (tipT = window.setTimeout(() => show(t[0], t[1]), 450));
      }),
      document.addEventListener(`pointerout`, (e) => {
        e.pointerType === `mouse` && lab(e.target) && hide();
      }),
      document.addEventListener(`focusin`, (e) => {
        let t = lab(e.target);
        t && t[0].matches(`:focus-visible`) ? show(t[0], t[1]) : hide();
      }),
      document.addEventListener(`focusout`, hide),
      window.addEventListener(`scroll`, hide, { passive: !0, capture: !0 });
  }
  try {
    __tsApply(__tsGet()), __remify();
  } catch {}
  document.readyState === `loading`
    ? document.addEventListener(`DOMContentLoaded`, () => {
        try {
          __remify(), __a11yInit();
        } catch {}
      })
    : window.setTimeout(() => {
        try {
          __a11yInit();
        } catch {}
      }, 0);
  function Po() {
    let [e, t] = (0, y.useState)(() => __thRes()),
      [, __f] = (0, y.useState)(0),
      n = (0, y.useRef)(!1);
    (__uiForce = __f),
      (0, y.useEffect)(() => {
        let e = window.matchMedia?.(`(prefers-color-scheme: dark)`);
        if (!e?.addEventListener) return;
        let n = () => {
          if (__thP !== `system`) return;
          let e = __thSys();
          (document.documentElement.dataset.theme = e), t(e);
        };
        return e.addEventListener(`change`, n), () => e.removeEventListener(`change`, n);
      }, []);
""")

# Koyu temada zemin #080808; renk geçişi bittikten sonra gerçek zemin rengiyle yeniden eşitlenir.
p("18e-theme-color", """      let t = e === `dark` ? `#0F0D0C` : `#FFFFFF`;
      document.querySelectorAll(`meta[name="theme-color"]`)""", """      let t = e === `dark` ? `#080808` : `#FFFFFF`;
      window.clearTimeout(__thMetaT),
        (__thMetaT = window.setTimeout(() => {
          let t = __thColor();
          t &&
            document.querySelectorAll(`meta[name="theme-color"]`).forEach((e) => {
              e.content = t;
            });
        }, 600));
      document.querySelectorAll(`meta[name="theme-color"]`)""")

# Kayıtlı durum yüklenirken: tercih kaydı yoksa ve eski kayıtta koyu tema seçilmişse onu tercih say,
# yoksa sistemi izle.
p("18e-tema-geri-yukle", """    function i(e) {
      t(e);
    }
    return { theme: e, changeTheme: r, restoreAppearance: i };""", """    function i(e) {
      let n = __thGet();
      n || e !== `dark` || ((__thP = `dark`), __thStore(`dark`)), t(__thRes());
    }
    return { theme: e, changeTheme: r, restoreAppearance: i };""")

# ---------------------------------------------------------------- Ayarlar: Sistem teması + Yazı boyutu
p("18e-ayarlar-tema", """                                        children: [`light`, `dark`].map((n) =>
                                          (0, R.jsxs)(
                                            q,
                                            {
                                              size: `sm`,
                                              variant: `ghost`,
                                              "aria-pressed": e === n,
                                              onClick: () => t(n),
                                              children: [
                                                n === `light`
                                                  ? (0, R.jsx)(bc, {})
                                                  : (0, R.jsx)(xc, {}),
                                                L(
                                                  n === `light`
                                                    ? `settings.light`
                                                    : `settings.dark`,
                                                ),
                                              ],
                                            },
                                            n,
                                          ),
                                        ),
                                      }),
                                    ],
                                  }),""", """                                        children: [`system`, `light`, `dark`].map((n) =>
                                          (0, R.jsxs)(
                                            q,
                                            {
                                              size: `sm`,
                                              variant: `ghost`,
                                              "aria-pressed": __thP === n,
                                              onClick: () => __thSetPref(n, t),
                                              children: [
                                                n === `system`
                                                  ? (0, R.jsxs)(`svg`, {
                                                      viewBox: `0 0 24 24`,
                                                      fill: `none`,
                                                      stroke: `currentColor`,
                                                      strokeWidth: 2,
                                                      "aria-hidden": `true`,
                                                      children: [
                                                        (0, R.jsx)(`circle`, { cx: `12`, cy: `12`, r: `8` }),
                                                        (0, R.jsx)(`path`, {
                                                          d: `M12 4a8 8 0 0 1 0 16z`,
                                                          fill: `currentColor`,
                                                          stroke: `none`,
                                                        }),
                                                      ],
                                                    })
                                                  : n === `light`
                                                    ? (0, R.jsx)(bc, {})
                                                    : (0, R.jsx)(xc, {}),
                                                n === `system`
                                                  ? I(`System`)
                                                  : L(
                                                      n === `light`
                                                        ? `settings.light`
                                                        : `settings.dark`,
                                                    ),
                                              ],
                                            },
                                            n,
                                          ),
                                        ),
                                      }),
                                    ],
                                  }),
                                  (0, R.jsxs)(`div`, {
                                    className: `settings-row settings-row-textsize`,
                                    children: [
                                      (0, R.jsx)(`span`, { children: I(`Text size`) }),
                                      (0, R.jsx)(`div`, {
                                        className: `theme-selector text-size-selector`,
                                        role: `group`,
                                        "aria-label": I(`Text size`),
                                        children: [
                                          [`standard`, `Standard`],
                                          [`large`, `Large`],
                                          [`xlarge`, `Extra large`],
                                        ].map(([n, r]) =>
                                          (0, R.jsxs)(
                                            q,
                                            {
                                              size: `sm`,
                                              variant: `ghost`,
                                              "aria-pressed": __tsGet() === n,
                                              onClick: () => __tsSet(n),
                                              children: [
                                                (0, R.jsx)(`span`, {
                                                  className: `ts-glyph ts-${n}`,
                                                  "aria-hidden": `true`,
                                                  children: `A`,
                                                }),
                                                I(r),
                                              ],
                                            },
                                            n,
                                          ),
                                        ),
                                      }),
                                    ],
                                  }),""")

# Kurslar sayfası Ayarlar'ın ekran okuyucu açıklamasını okumasın.
p("18e-kurslar-aciklama", """                          className: `sr-only`,
                          children: I(`Manage your Adorn beauty experience.`),""", """                          className: `sr-only`,
                          children: I(
                            z === `course`
                              ? `Short lessons that walk you through each step.`
                              : `Manage your Adorn beauty experience.`,
                          ),""")

# Menü bir kaplama paneli: ekran okuyucuya ve odak yöneticisine modal diyalog olarak tanıtılır.
p("18e-menu-diyalog", """            className: `escalator-panel ${t ? `is-closing` : ``} ${h.length <= 3 ? `is-few` : ``}`,
            "aria-label": I(`Beauty areas`),""", """            className: `escalator-panel ${t ? `is-closing` : ``} ${h.length <= 3 ? `is-few` : ``}`,
            role: `dialog`,
            "aria-modal": `true`,
            "aria-label": I(`Beauty areas`),""")

# ---------------------------------------------------------------- sohbet kaydırması
# Yeni mesajda ve bekleyen cevap gelince sayfa en alta (yazma çubuğunun üstüne) kayar.
p("18e-otokaydirma-imza", """      let e = Ye.length !== en.current;
      en.current = Ye.length;""", """      let __l = Ye[Ye.length - 1],
        __s = `${Ye.length}:${!!__l?.pending}`,
        e = __s !== en.current;
      en.current = __s;""")
p("18e-otokaydirma", """      e
        ? qt.current?.scrollIntoView({ behavior: `smooth`, block: `end` })
        : n && (t.scrollTop = t.scrollHeight);""", """      e
        ? window.requestAnimationFrame(() =>
            t.scrollTo({ top: t.scrollHeight, behavior: __motion() }),
          )
        : n && (t.scrollTop = t.scrollHeight);""")
p("18e-devamini-oku", """              onClick: () => {
                i(!r), __thump();
              },
              children: [
                (0, R.jsx)(`span`, {
                  className: `reply-more-plus`,""", """              onClick: (__ev) => {
                let __b = __ev.currentTarget;
                i(!r), __thump(), r || __revealAbove(__b);
              },
              children: [
                (0, R.jsx)(`span`, {
                  className: `reply-more-plus`,""")
