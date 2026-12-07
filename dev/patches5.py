# Beşinci tur: Enter ile gönderme, kredi sistemi (altın "a" madeni para), kredi görevleri,
# Premium ekranı (aylık 6 €), seri paylaşım kartı. patches.py içinden exec ile çalışır.

# ---------------------------------------------------------------- Enter: satır atlamak yerine gönder (telefon klavyeleri dahil)
p("enter-send", """                              onChange: (e) => Je(e.target.value),
                              onKeyDown: (e) => {
                                e.key === `Enter` &&
                                  !e.shiftKey &&
                                  !e.nativeEvent.isComposing &&
                                  e.keyCode !== 229 &&
                                  (e.preventDefault(), yn(qe));
                              },""", """                              enterKeyHint: `send`,
                              onChange: (e) => {
                                let t = e.nativeEvent?.inputType;
                                if (
                                  (t === `insertLineBreak` || t === `insertParagraph`) &&
                                  !__adornShift
                                ) {
                                  yn(e.target.value.replace(/\\r?\\n/g, ` `).trim());
                                  return;
                                }
                                Je(e.target.value);
                              },
                              onKeyDown: (e) => {
                                (__adornShift = e.key === `Enter` && e.shiftKey),
                                  e.key === `Enter` &&
                                    !e.shiftKey &&
                                    !e.nativeEvent.isComposing &&
                                    e.keyCode !== 229 &&
                                    (e.preventDefault(), yn(qe));
                              },""")

# ---------------------------------------------------------------- Kredi harcama
p("spend-msg", """    function yn(e) {
      let t = tl(e, J.message);
      if (!t || Gt) return;""", """    function yn(e) {
      let t = tl(e, J.message);
      if (!t || Gt) return;
      if (!__spend(__cost(t))) return;""")
p("spend-photo", """      let t = e ?? f;
      if (!v || !t || Gt) return;""", """      let t = e ?? f;
      if (!v || !t || Gt) return;
      if (!__spend(5)) return;""")
# Premium açıkken krediler sınırsız
p("premium-flag", """    let i = (0, y.useMemo)(
      () => ({
        isPremium: e || t,""", """    __adornPremium = !!(e || t);
    let i = (0, y.useMemo)(
      () => ({
        isPremium: e || t,""")

# ---------------------------------------------------------------- Uygulama: durumlar, olaylar, görünümler
p("cr-state", """      [__tourOn, __tour] = (0, y.useState)(!1),""", """      [__tourOn, __tour] = (0, y.useState)(!1),
      [__crOpen, __cro] = (0, y.useState)(null),
      [__shOpen, __sh] = (0, y.useState)(!1),""")
p("cr-effect", """    let tn = s.reset;""", """    (0, y.useEffect)(() => {
      let e = (e) => {
        ce(null), N(!1), __cro(e.detail || {});
      };
      return (
        window.addEventListener(`adorn:credits`, e),
        () => window.removeEventListener(`adorn:credits`, e)
      );
    }, []);
    let tn = s.reset;""")
p("cr-chip", """                  (0, R.jsx)(`div`, {
                    className: `header-actions`,""", """                  (0, R.jsx)(__CoinChip, { onOpen: () => __cro({}) }),
                  (0, R.jsx)(`div`, {
                    className: `header-actions`,""")
p("cr-render", """              __tourOn &&
                !je &&
                !__wlOpen &&""", """              __crOpen &&
                (0, R.jsx)(__Credits, {
                  need: __crOpen.need,
                  start: __crOpen.premium ? `premium` : `main`,
                  glow: P,
                  onClose: () => __cro(null),
                  onShare: () => __sh(!0),
                }),
              __shOpen &&
                P &&
                (0, R.jsx)(__ShareCard, {
                  glow: P,
                  onClose: () => __sh(!1),
                  onShared: () => {
                    let e = __crGet();
                    (e.tasks?.share ?? 0) < 1 && __earn(`share`, 5);
                  },
                }),
              __tourOn &&
                !je &&
                !__wlOpen &&""")
# Seri sayfası: paylaş düğmesi
p("glow-share", """                        (0, R.jsx)(`h2`, {
                          className: `dialog-title`,
                          children: tr.glow,
                        }),
                        (0, R.jsx)(q, {
                          variant: `ghost`,
                          size: `icon`,
                          "aria-label": I(`Close window`),
                          onClick: () => We(null),
                          children: (0, R.jsx)(No, {}),
                        }),""", """                        (0, R.jsx)(`h2`, {
                          className: `dialog-title`,
                          children: tr.glow,
                        }),
                        P &&
                          (0, R.jsxs)(q, {
                            variant: `ghost`,
                            className: `glow-share`,
                            onClick: () => __sh(!0),
                            children: [(0, R.jsx)(__IcShare, {}), I(`Share`)],
                          }),
                        (0, R.jsx)(q, {
                          variant: `ghost`,
                          size: `icon`,
                          "aria-label": I(`Close window`),
                          onClick: () => We(null),
                          children: (0, R.jsx)(No, {}),
                        }),""")
# Ayarlar: Premium'a geç
p("settings-premium", """                              (0, R.jsx)(__Policies, {}),""", """                              (0, R.jsx)(__PremiumRow, {}),
                              (0, R.jsx)(__Policies, {}),""")

CREDITS_JS = r'''  var __adornPremium = !1,
    __adornShift = !1,
    __crL = new Set(),
    __crS = null,
    __CR_DAILY = 12,
    __IcShare = V(`share`, [
      [`path`, { d: `M4 12v8a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2v-8`, key: `s1` }],
      [`polyline`, { points: `16 6 12 2 8 6`, key: `s2` }],
      [`line`, { x1: `12`, x2: `12`, y1: `2`, y2: `15`, key: `s3` }],
    ]);
  function __crGet() {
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
  }
  function __useCredits() {
    let [, e] = (0, y.useState)(0);
    return (
      (0, y.useEffect)(() => {
        let t = () => e((e) => e + 1);
        return __crL.add(t), () => __crL.delete(t);
      }, []),
      __crGet()
    );
  }
  function __Coin({ size: e = 18 }) {
    return (0, R.jsx)(`span`, {
      className: `adorn-coin`,
      "aria-hidden": `true`,
      style: { "--coin": `${e}px` },
      children: (0, R.jsx)(`span`, { className: `adorn-coin-a`, children: `a` }),
    });
  }
  function __CoinChip({ onOpen: e }) {
    let t = __useCredits(),
      [n, r] = (0, y.useState)(null);
    return (
      (0, y.useEffect)(() => {
        let e,
          t = (t) => {
            r({ n: t.detail, k: Date.now() }),
              window.clearTimeout(e),
              (e = window.setTimeout(() => r(null), 1e3));
          };
        return (
          window.addEventListener(`adorn:spent`, t),
          () => {
            window.removeEventListener(`adorn:spent`, t), window.clearTimeout(e);
          }
        );
      }, []),
      (0, R.jsxs)(`button`, {
        type: `button`,
        className: `coin-chip ${n ? `is-spending` : ``}`,
        "aria-label": __adornPremium
          ? I(`Unlimited messages`)
          : I(`{n} credits`, { n: t.bal }),
        onClick: e,
        children: [
          (0, R.jsx)(__Coin, { size: 21 }),
          (0, R.jsx)(`span`, {
            className: `coin-chip-n`,
            children: __adornPremium ? `∞` : t.bal,
          }),
          n &&
            (0, R.jsx)(
              `span`,
              { className: `coin-chip-minus`, "aria-hidden": `true`, children: `−${n.n}` },
              n.k,
            ),
        ],
      })
    );
  }
  async function __streakImage(e) {
    let t = fu(e),
      n = uu(e),
      r = I($l[e.goal]?.name ?? ``),
      i = document.createElement(`canvas`);
    (i.width = 1080), (i.height = 1350);
    let a = i.getContext(`2d`),
      o = getComputedStyle(document.querySelector(`.wordmark`) || document.body).fontFamily,
      s = getComputedStyle(document.body).fontFamily;
    try {
      await document.fonts?.ready;
    } catch {}
    let c = a.createLinearGradient(0, 0, 0, 1350);
    c.addColorStop(0, `#fbf8f3`), c.addColorStop(1, `#eee3d5`), (a.fillStyle = c), a.fillRect(0, 0, 1080, 1350);
    let l = a.createRadialGradient(540, 560, 40, 540, 560, 420);
    l.addColorStop(0, `rgba(209,187,158,0.45)`), l.addColorStop(1, `rgba(209,187,158,0)`), (a.fillStyle = l), a.fillRect(0, 0, 1080, 1350);
    (a.fillStyle = `#171717`), (a.font = `650 76px ${o}`), (a.textBaseline = `alphabetic`), a.fillText(`adorn`, 88, 160);
    a.save(), a.translate(540 - 32 * 4.4, 250), a.scale(4.4, 4.4);
    let u = new Path2D(__FLAME),
      d = a.createLinearGradient(0, 58, 0, 12);
    d.addColorStop(0, `#7a5f4e`), d.addColorStop(0.55, `#b59a80`), d.addColorStop(1, `#e6d6c0`), (a.fillStyle = d), a.fill(u);
    let f = new Path2D(
      `M32 55C25.6 55 21.8 50.8 21.8 45.6C21.8 40.6 25 37.2 28.6 33.8C29.4 37.2 31.6 39.2 34.4 40.2C35.2 38.2 35.8 36.2 36.2 34.2C39.8 37.6 42.2 41.2 42.2 45.6C42.2 50.8 38.4 55 32 55Z`,
    );
    (a.fillStyle = `#f6ecdf`), a.fill(f), a.restore(), (a.textAlign = `center`), (a.fillStyle = `#3c2a21`), (a.font = `600 250px ${s}`), a.fillText(String(t), 540, 800);
    (a.fillStyle = `#7a5f4e`), (a.font = `500 56px ${s}`), a.fillText(I(`day streak`), 540, 885);
    (a.fillStyle = `#8a6e5a`), (a.font = `400 42px ${s}`), a.fillText([r, I(`Day {n} of 30`, { n })].filter(Boolean).join(`  ·  `), 540, 960);
    (a.fillStyle = `rgba(60,42,33,0.12)`), a.fillRect(390, 1160, 300, 2);
    (a.fillStyle = `#8a6e5a`), (a.font = `400 36px ${s}`), a.fillText(I(`My glow-up with Adorn`), 540, 1235);
    return new Promise((e) => i.toBlob((t) => e(t), `image/png`));
  }
  function __ShareCard({ glow: e, onClose: t, onShared: n }) {
    let [r, i] = (0, y.useState)(null),
      [a, o] = (0, y.useState)(null);
    (0, y.useEffect)(() => {
      let t = !0,
        n = null;
      return (
        __streakImage(e).then((e) => {
          !t || !e || (i(e), (n = URL.createObjectURL(e)), o(n));
        }),
        () => {
          (t = !1), n && URL.revokeObjectURL(n);
        }
      );
    }, []);
    let s = async () => {
      if (!r) return;
      let e = new File([r], `adorn-streak.png`, { type: `image/png` });
      try {
        if (navigator.canShare?.({ files: [e] })) {
          await navigator.share({ files: [e], text: I(`My glow-up with Adorn`) }), n?.(), t();
          return;
        }
      } catch (e) {
        if (e?.name === `AbortError`) return;
      }
      let i = document.createElement(`a`);
      (i.href = a), (i.download = `adorn-streak.png`), document.body.appendChild(i), i.click(), i.remove(), n?.();
    };
    return (0, R.jsx)(`div`, {
      className: `share-overlay`,
      role: `dialog`,
      "aria-modal": `true`,
      "aria-label": I(`Share your streak`),
      onClick: (e) => {
        e.target === e.currentTarget && t();
      },
      children: (0, R.jsxs)(`div`, {
        className: `share-sheet`,
        children: [
          (0, R.jsx)(`strong`, { className: `share-title`, children: I(`Share your streak`) }),
          a
            ? (0, R.jsx)(`img`, { src: a, alt: I(`Your streak card`), className: `share-preview` })
            : (0, R.jsx)(`div`, { className: `share-preview is-loading` }),
          (0, R.jsxs)(`div`, {
            className: `share-actions`,
            children: [
              (0, R.jsx)(q, { variant: `ghost`, onClick: t, children: I(`Close`) }),
              (0, R.jsxs)(q, {
                onClick: s,
                disabled: !r,
                children: [(0, R.jsx)(__IcShare, {}), I(`Share`)],
              }),
            ],
          }),
        ],
      }),
    });
  }
  function __PremiumRow() {
    return (0, R.jsxs)(`section`, {
      className: `settings-group settings-premium`,
      "aria-label": `Adorn Premium`,
      children: [
        (0, R.jsx)(`h3`, { children: `Adorn Premium` }),
        (0, R.jsxs)(`div`, {
          className: `settings-row`,
          children: [
            (0, R.jsxs)(`span`, {
              className: `settings-label`,
              children: [
                __adornPremium ? I(`Premium is on`) : I(`Unlimited messages`),
                (0, R.jsx)(`small`, {
                  children: __adornPremium
                    ? I(`Your messages don’t use credits.`)
                    : I(`€6 a month. Messages don’t use credits.`),
                }),
              ],
            }),
            !__adornPremium &&
              (0, R.jsx)(q, {
                size: `sm`,
                className: `premium-go`,
                onClick: () =>
                  window.dispatchEvent(new CustomEvent(`adorn:credits`, { detail: { premium: !0 } })),
                children: I(`Go Premium`),
              }),
          ],
        }),
      ],
    });
  }
  function __Credits({ need: e, start: t = `main`, glow: n, onClose: r, onShare: i }) {
    let a = __useCredits(),
      [o, s] = (0, y.useState)(t),
      [c, l] = (0, y.useState)(15),
      [u, d] = (0, y.useState)(!1),
      f = a.tasks || {},
      p = __adornPremium,
      m = ru(),
      h = n ? ou(n.goal, uu(n), n.course) : [],
      g = n?.done?.[m] ?? [],
      _ = h.length > 0 && h.every((e) => g.includes(e.id));
    (0, y.useEffect)(() => {
      if (o !== `ad`) return;
      l(15);
      let e = window.setInterval(() => l((e) => Math.max(0, e - 1)), 1e3);
      return () => window.clearInterval(e);
    }, [o]);
    let v = async () => {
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
      },
      b = [
        {
          id: `ad`,
          title: I(`Watch a short ad`),
          sub: f.ad ? (f.ad >= 3 ? I(`Come back tomorrow`) : I(`{n} left today`, { n: 3 - f.ad })) : I(`Up to 3 times a day`),
          amt: 6,
          cap: 3,
          ok: !0,
          act: () => s(`ad`),
          btn: I(`Watch`),
        },
        {
          id: `share`,
          title: I(`Share your streak`),
          sub: n ? I(`Once a day`) : I(`Start a glow-up first`),
          amt: 5,
          cap: 1,
          ok: !!n,
          act: () => {
            r(), i();
          },
          btn: I(`Share`),
        },
        {
          id: `invite`,
          title: I(`Invite a friend`),
          sub: I(`Once a day`),
          amt: 10,
          cap: 1,
          ok: !0,
          act: v,
          btn: I(`Invite`),
        },
        {
          id: `glow`,
          title: I(`Finish today’s glow-up`),
          sub: _ ? I(`Ready to collect`) : I(`Complete all of today’s tasks`),
          amt: 5,
          cap: 1,
          ok: _,
          act: () => __earn(`glow`, 5),
          btn: I(`Collect`),
        },
      ];
    return (0, R.jsx)(`div`, {
      className: `credits-overlay`,
      role: `dialog`,
      "aria-modal": `true`,
      "aria-label": I(`Credits`),
      onClick: (e) => {
        e.target === e.currentTarget && r();
      },
      children: (0, R.jsxs)(`div`, {
        className: `credits-sheet`,
        children: [
          (0, R.jsxs)(`div`, {
            className: `credits-head`,
            children: [
              o === `main`
                ? (0, R.jsx)(`span`, {})
                : (0, R.jsx)(q, {
                    variant: `ghost`,
                    size: `sm`,
                    onClick: () => s(`main`),
                    children: I(`Back`),
                  }),
              (0, R.jsx)(q, {
                variant: `ghost`,
                size: `icon`,
                "aria-label": I(`Close window`),
                onClick: r,
                children: (0, R.jsx)(No, {}),
              }),
            ],
          }),
          o === `main` &&
            (0, R.jsxs)(R.Fragment, {
              children: [
                (0, R.jsxs)(`div`, {
                  className: `credits-balance`,
                  children: [
                    (0, R.jsx)(__Coin, { size: 54 }),
                    (0, R.jsx)(`strong`, { children: p ? `∞` : a.bal }),
                    (0, R.jsx)(`span`, { children: p ? I(`Unlimited messages`) : I(`Credits`) }),
                  ],
                }),
                e &&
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
                }),
                !p &&
                  (0, R.jsxs)(R.Fragment, {
                    children: [
                      (0, R.jsx)(`h3`, { className: `credits-h`, children: I(`Earn credits`) }),
                      (0, R.jsx)(`ul`, {
                        className: `credits-tasks`,
                        children: b.map((e) => {
                          let t = (f[e.id] || 0) >= e.cap;
                          return (0, R.jsxs)(
                            `li`,
                            {
                              children: [
                                (0, R.jsxs)(`span`, {
                                  className: `credits-task-text`,
                                  children: [
                                    (0, R.jsx)(`strong`, { children: e.title }),
                                    (0, R.jsx)(`small`, { children: e.sub }),
                                  ],
                                }),
                                (0, R.jsxs)(`span`, {
                                  className: `credits-reward`,
                                  children: [`+${e.amt}`, (0, R.jsx)(__Coin, { size: 15 })],
                                }),
                                (0, R.jsx)(q, {
                                  size: `sm`,
                                  variant: t || !e.ok ? `ghost` : `default`,
                                  disabled: t || !e.ok,
                                  onClick: e.act,
                                  children: t ? I(`Done`) : e.btn,
                                }),
                              ],
                            },
                            e.id,
                          );
                        }),
                      }),
                    ],
                  }),
                !p &&
                  (0, R.jsxs)(`button`, {
                    type: `button`,
                    className: `credits-premium`,
                    onClick: () => s(`premium`),
                    children: [
                      (0, R.jsxs)(`span`, {
                        children: [
                          (0, R.jsx)(`strong`, { children: I(`Go Premium`) }),
                          (0, R.jsx)(`small`, { children: I(`Unlimited messages`) }),
                        ],
                      }),
                      (0, R.jsx)(mo, { "aria-hidden": `true` }),
                    ],
                  }),
              ],
            }),
          o === `ad` &&
            (0, R.jsxs)(`div`, {
              className: `credits-ad`,
              children: [
                (0, R.jsx)(`span`, { className: `credits-ad-label`, children: I(`Sponsored`) }),
                (0, R.jsx)(`div`, {
                  className: `credits-ad-box`,
                  children: (0, R.jsx)(`p`, { children: I(`Ads will appear here.`) }),
                }),
                c > 0
                  ? (0, R.jsx)(`p`, {
                      className: `credits-ad-count`,
                      children: I(`You can collect your credits in {n} s`, { n: c }),
                    })
                  : (0, R.jsxs)(q, {
                      onClick: () => {
                        __earn(`ad`, 6), s(`main`);
                      },
                      children: [I(`Collect`), ` +6 `, (0, R.jsx)(__Coin, { size: 15 })],
                    }),
              ],
            }),
          o === `premium` &&
            (0, R.jsxs)(`div`, {
              className: `credits-plan`,
              children: [
                (0, R.jsx)(`span`, { className: `wordmark`, children: `adorn` }),
                (0, R.jsx)(`strong`, { className: `credits-plan-name`, children: `Premium` }),
                (0, R.jsxs)(`p`, {
                  className: `credits-price`,
                  children: [`€6`, (0, R.jsx)(`small`, { children: I(`/ month`) })],
                }),
                (0, R.jsxs)(`ul`, {
                  children: [
                    (0, R.jsx)(`li`, { children: I(`Unlimited messages`) }),
                    (0, R.jsx)(`li`, { children: I(`Photo and skin scan analysis without credits`) }),
                    (0, R.jsx)(`li`, { children: I(`Gold premium look`) }),
                  ],
                }),
                (0, R.jsx)(q, {
                  className: `credits-subscribe`,
                  onClick: () => d(!0),
                  children: I(`Subscribe for €6 a month`),
                }),
                u &&
                  (0, R.jsx)(`p`, {
                    className: `credits-need`,
                    role: `status`,
                    children: I(`Payments aren’t available yet. Premium will open soon.`),
                  }),
              ],
            }),
        ],
      }),
    });
  }
'''
p("credits-comps", """  function __GlowCard(""", CREDITS_JS + """  function __GlowCard(""")
