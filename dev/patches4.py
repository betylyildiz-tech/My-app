# Dördüncü tur: menüde seri, logo ile yeni sohbet, çoklu bütçe, tanıtım turu,
# kullanım politikaları, medikal uyarı, alev parıltıları. patches.py içinden exec ile çalışır.

# ---------------------------------------------------------------- Kullanıcıya görünen "Claude" ibareleri
# Prototipteki hata ve bilgi metinlerinde "Claude" yerine "Adorn" görünür (tüm dillerde).
p("nc-le", """    le = (e, t) =>
      t ? e.replace(/\\{(\\w+)\\}/g, (e, n) => (n in t ? String(t[n]) : e)) : e;""",
  """    __nc = (e) =>
      typeof e == `string` && e.indexOf(`Claude`) > -1 ? e.replace(/Claude/g, `Adorn`) : e,
    le = (e, t) =>
      __nc(t ? e.replace(/\\{(\\w+)\\}/g, (e, n) => (n in t ? String(t[n]) : e)) : e);""")
p("nc-fl", """          i = i.replace(`{${e}}`, String(t));
      return i;
    };
  }
  function pl(e) {""", """          i = i.replace(`{${e}}`, String(t));
      return __nc(i);
    };
  }
  function pl(e) {""")

# Ayarlardaki bağlantı satırı ve yüz taraması: marka yerine "canlı cevaplar"
p("key-label", """            I(`Claude connection`),""", """            I(`Live answers`),""")
p("key-on", """                ? I(`Connected. Replies come from Claude.`)""", """                ? I(`Connected. Replies are live.`)""")
p("fs-nolive-title", """(0, R.jsx)(`strong`, { children: I(`Connect Claude to analyse your photo`) }),""",
  """(0, R.jsx)(`strong`, { children: I(`Turn on live answers to analyse your photo`) }),""")
p("fs-nolive-text", """                        `Photo analysis needs a live connection. Add your Claude key in Settings, then scan again.`,""",
  """                        `Photo analysis needs live answers. Add your API key in Settings, then scan again.`,""")
p("toggle-label", """                                            I(`Replies from Claude`),""", """                                            I(`Use live answers`),""")
p("privacy-live", """                                              ? `Replies are written by Claude from your profile, bag and preferences, using your Claude account; they are general beauty guidance, not medical advice.`""",
  """                                              ? `Replies are written by Adorn’s AI from your profile, bag and preferences; they are general beauty guidance, not medical advice.`""")

# ---------------------------------------------------------------- Profil: bütçede birden fazla seçim
p("budget-multi", """            (0, R.jsx)(Cl, {
              label: I(`Budget`),
              options: Ac,
              value: e.Budget ?? ``,
              onPick: s(`Budget`),
            }),""", """            (0, R.jsx)(`div`, {
              className: `chips budget-chips`,
              role: `group`,
              "aria-label": I(`Budget`),
              children: Ac.map((n) => {
                let r = (e.Budget ?? ``).split(`, `).filter(Boolean),
                  i = r.includes(n);
                return (0, R.jsx)(
                  `button`,
                  {
                    type: `button`,
                    "aria-pressed": i,
                    className: `chip ${i ? `is-picked` : ``}`,
                    onClick: () =>
                      t({
                        ...e,
                        Budget: Ac.filter((e) =>
                          e === n ? !i : r.includes(e),
                        ).join(`, `),
                      }),
                    children: I(n),
                  },
                  n,
                );
              }),
            }),""")
# Öneriler: seçilen en yüksek bütçe dilimine kadar
p("budget-max", """      o = Qu.indexOf(t.Budget),""",
  """      o = Math.max(-1, ...String(t.Budget ?? ``).split(`, `).map((e) => Qu.indexOf(e))),""")

# ---------------------------------------------------------------- Üst çubuk
# Kategori bandı kaldırılır; adı logonun yanında ince yazıyla durur. Logo her zaman yeni sohbet açar.
p("header-no-band", """                className: `app-header ${ge ? `has-title` : ``}`,
                children: [
                  ge &&
                    (0, R.jsx)(`div`, {""", """                className: `app-header`,
                children: [
                  !1 &&
                    (0, R.jsx)(`div`, {""")
p("header-logo", """                      (0, R.jsx)(`span`, {
                        className: `wordmark`,
                        children: `adorn`,
                      }),
                    ],
                  }),
                  (0, R.jsx)(`div`, {
                    className: `header-actions`,""", """                      (0, R.jsxs)(`button`, {
                        type: `button`,
                        className: `wordmark-btn`,
                        "aria-label": L(`history.new`),
                        onClick: () => {
                          We(null), sn(), window.scrollTo({ top: 0 });
                        },
                        children: [
                          (0, R.jsx)(`span`, {
                            className: `wordmark`,
                            children: `adorn`,
                          }),
                          ge &&
                            (0, R.jsx)(`span`, {
                              className: `wordmark-topic`,
                              children: L(`area.${ge}`),
                            }),
                        ],
                      }),
                    ],
                  }),
                  (0, R.jsx)(`div`, {
                    className: `header-actions`,""")
# Ok tepsisinden seri düğmesi kaldırılır (seri artık menüde)
p("tray-no-streak", """                      items: [
                        (0, R.jsxs)(`button`, {
                          type: `button`,
                          className: `streak-chip ${Bn > 0 ? `is-lit` : ``}`,
                          "aria-label": P
                            ? I(`Glow-up, {0} day streak`, { 0: Bn })
                            : I(`Start a glow-up`),
                          onClick: () => rn(`glow`),
                          children: [
                            Gn && (0, R.jsx)(hf, { radius: 12, dark: Kn }),
                            (0, R.jsx)(_u, { lit: Bn > 0, size: 22 }),
                            (0, R.jsx)(`span`, {
                              children: P ? Bn : I(`Glow`),
                            }),
                          ],
                        }),
                        (0, R.jsxs)(q, {""", """                      items: [
                        (0, R.jsxs)(q, {""")

# ---------------------------------------------------------------- Menü: kısa katalog üstte, seri altta
p("esc-peek", """                (0, R.jsx)(`strong`, { children: s }),
                (0, R.jsx)(`p`, {
                  children: o ? a(`esc.trendingCard`) : a(`desc.${e}`) || Yc[e],
                }),
              ],
            }),
          ],
        }),""", """                (0, R.jsx)(`strong`, { children: s }),
                (0, R.jsx)(`p`, {
                  children: o ? a(`esc.trendingCard`) : a(`desc.${e}`) || Yc[e],
                }),
              ],
            }),
            !n &&
              (0, R.jsx)(`span`, {
                className: `esc-peek`,
                "aria-hidden": `true`,
                children: s,
              }),
          ],
        }),""")
p("esc-props", """    onCourses: c,
    onClose: l,
  }) {""", """    onCourses: c,
    onClose: l,
    glow: __g,
    onGlow: __og,
  }) {""")
p("esc-glow", """              (0, R.jsxs)(`div`, {
                className: `escalator-foot`,""", """              (0, R.jsx)(`div`, {
                className: `escalator-glow`,
                children: (0, R.jsx)(__GlowCard, { glow: __g, onOpen: __og }),
              }),
              (0, R.jsxs)(`div`, {
                className: `escalator-foot`,""")
p("esc-call", """                  onTrending: () => rn(`trending`),
                }),""", """                  onTrending: () => rn(`trending`),
                  glow: P,
                  onGlow: () => rn(`glow`),
                }),""")

# ---------------------------------------------------------------- Çantaya eklendi bildirimi: dokununca çanta açılır
p("toast-bag", """        An(I(`Added to your bag`), { description: `${e.brand} ${e.name}` }));""",
  """        An(I(`Added to your bag`), {
          description: `${e.brand} ${e.name}`,
          className: `toast-bag`,
        }));""")

# ---------------------------------------------------------------- Yazma çubuğu altı: kısa medikal uyarı
p("med-note", """                        (0, R.jsx)(`div`, {
                          className: `composer-note`,
                          children: L(ln ? `composer.live` : `composer.sample`),
                        }),""", """                        (0, R.jsx)(__MedNote, {}),""")

# ---------------------------------------------------------------- Ayarlar: kullanım politikaları
p("policies", """                              a &&
                                (0, R.jsx)(Ku, {""", """                              (0, R.jsx)(__Policies, {}),
                              a &&
                                (0, R.jsx)(Ku, {""")

# ---------------------------------------------------------------- Tanıtım turu ve bildirim tıklaması
p("tour-state", """      [__fsOpen, __fs] = (0, y.useState)(!1),""", """      [__fsOpen, __fs] = (0, y.useState)(!1),
      [__tourOn, __tour] = (0, y.useState)(!1),""")
p("tour-effect", """    let tn = s.reset;""", """    (0, y.useEffect)(() => {
      if (__tourOn || je || __wlOpen || z || k || __fsOpen) return;
      let e = !1;
      try {
        e = localStorage.getItem(`adorn:tour`) === `1`;
      } catch {}
      if (e) return;
      let t = window.setTimeout(() => __tour(!0), 700);
      return () => window.clearTimeout(t);
    }, [__tourOn, je, __wlOpen, z, k, __fsOpen]);
    (0, y.useEffect)(() => {
      let e = (e) => {
        e.target?.closest?.(`.toast-bag`) && (La.dismiss(), rn(`bag`));
      };
      return (
        document.addEventListener(`click`, e),
        () => document.removeEventListener(`click`, e)
      );
    }, []);
    let tn = s.reset;""")
p("tour-render", """              k === `left` &&
                (0, R.jsx)(Al, {""", """              __tourOn &&
                !je &&
                !__wlOpen &&
                (0, R.jsx)(__Tour, {
                  onDone: () => {
                    try {
                      localStorage.setItem(`adorn:tour`, `1`);
                    } catch {}
                    __tour(!1);
                  },
                }),
              k === `left` &&
                (0, R.jsx)(Al, {""")

# ---------------------------------------------------------------- Alev: yumuşak halka, parıltılar, dolarken titreme
p("flame-state", """  function __FlameRing({ progress: e, today: t, streak: n }) {
    let r = 2 * Math.PI * 104,
      i = Math.max(0, Math.min(1, t)),
      a = 60 - i * 50;
    return (0, R.jsxs)(`div`, {
      className: `flame-ring ${i >= 1 ? `is-full` : ``} ${n > 0 ? `is-lit` : ``}`,""", """  function __FlameRing({ progress: e, today: t, streak: n }) {
    let r = 2 * Math.PI * 104,
      i = Math.max(0, Math.min(1, t)),
      a = 60 - i * 50,
      [__f, __sf] = (0, y.useState)(!1),
      __p = (0, y.useRef)(i);
    (0, y.useEffect)(() => {
      if (i > __p.current) {
        __sf(!0);
        let e = window.setTimeout(() => __sf(!1), 1500);
        return (__p.current = i), () => window.clearTimeout(e);
      }
      __p.current = i;
    }, [i]);
    return (0, R.jsxs)(`div`, {
      className: `flame-ring ${i >= 1 ? `is-full` : ``} ${n > 0 || i > 0 ? `is-lit` : ``} ${__f ? `is-filling` : ``}`,""")
p("flame-arc-soft", """                    (0, R.jsx)(`stop`, { offset: `0`, stopColor: `var(--fr-light)` }),
                    (0, R.jsx)(`stop`, { offset: `1`, stopColor: `var(--fr-deep)` }),""",
  """                    (0, R.jsx)(`stop`, { offset: `0`, stopColor: `var(--fr-arc-1)` }),
                    (0, R.jsx)(`stop`, { offset: `1`, stopColor: `var(--fr-arc-2)` }),""")
p("flame-sparks", """                  (0, R.jsx)(`ellipse`, {
                    cx: 21.5,
                    cy: 40,
                    rx: 2.6,
                    ry: 5.2,
                    transform: `rotate(18 21.5 40)`,
                    className: `fr-gloss`,
                  }),
                ],
              }),
            }),""", """                  (0, R.jsx)(`ellipse`, {
                    cx: 21.5,
                    cy: 40,
                    rx: 2.6,
                    ry: 5.2,
                    transform: `rotate(18 21.5 40)`,
                    className: `fr-gloss`,
                  }),
                ],
              }),
            }),
            (0, R.jsx)(`g`, {
              className: `fr-sparks`,
              children: [
                [72, 64, 1],
                [168, 54, 0.8],
                [182, 112, 1.1],
                [60, 118, 0.75],
                [124, 30, 0.7],
                [154, 150, 0.6],
                [86, 152, 0.65],
              ].map(([e, t, n], r) =>
                (0, R.jsx)(
                  `g`,
                  {
                    transform: `translate(${e} ${t}) scale(${n})`,
                    children: (0, R.jsx)(`path`, {
                      d: `M0 -7C.9 -1.9 1.9 -.9 7 0C1.9 .9 .9 1.9 0 7C-.9 1.9 -1.9 .9 -7 0C-1.9 -.9 -.9 -1.9 0 -7Z`,
                      className: `fr-spark`,
                      style: { animationDelay: `${(r * 0.37).toFixed(2)}s` },
                    }),
                  },
                  r,
                ),
              ),
            }),""")

# ---------------------------------------------------------------- Yeni bileşenler
EXTRA_JS = r'''  function __GlowCard({ glow: e, onOpen: t }) {
    if (!e)
      return (0, R.jsxs)(`button`, {
        type: `button`,
        className: `esc-glow is-empty`,
        onClick: t,
        children: [
          (0, R.jsx)(`span`, {
            className: `esc-glow-ring`,
            children: (0, R.jsx)(__FlameRing, { progress: 0, today: 0, streak: 0 }),
          }),
          (0, R.jsxs)(`span`, {
            className: `esc-glow-text`,
            children: [
              (0, R.jsx)(`strong`, { children: I(`Start a glow-up`) }),
              (0, R.jsx)(`small`, {
                children: I(`30-day programs for clearer, calmer, glowing skin and stronger hair.`),
              }),
            ],
          }),
          (0, R.jsx)(mo, { className: `esc-glow-chevron`, "aria-hidden": `true` }),
        ],
      });
    let n = ru(),
      r = e.done?.[n] ?? [],
      i = ou(e.goal, uu(e), e.course),
      a = i.filter((e) => r.includes(e.id)).length,
      o = fu(e);
    return (0, R.jsxs)(`button`, {
      type: `button`,
      className: `esc-glow`,
      onClick: t,
      children: [
        (0, R.jsx)(`span`, {
          className: `esc-glow-ring`,
          children: (0, R.jsx)(__FlameRing, {
            progress: lu(e),
            today: i.length ? a / i.length : 0,
            streak: o,
          }),
        }),
        (0, R.jsxs)(`span`, {
          className: `esc-glow-text`,
          children: [
            (0, R.jsx)(`small`, {
              className: `esc-glow-kicker`,
              children: I($l[e.goal]?.name ?? `Start a glow-up`),
            }),
            (0, R.jsx)(`strong`, {
              children:
                o > 0
                  ? he(o, `{n}-day streak`, `{n}-day streak`)
                  : I(`Day {n} of 30`, { n: uu(e) }),
            }),
            (0, R.jsx)(`small`, {
              children: [
                o > 0 ? I(`Day {n} of 30`, { n: uu(e) }) + ` · ` : ``,
                I(`{0} of {1} done today`, { 0: a, 1: i.length }),
              ].join(``),
            }),
          ],
        }),
        (0, R.jsx)(mo, { className: `esc-glow-chevron`, "aria-hidden": `true` }),
      ],
    });
  }
  function __MedNote() {
    let [e, t] = (0, y.useState)(!1);
    return (0, R.jsxs)(`div`, {
      className: `composer-note med-note ${e ? `is-open` : ``}`,
      children: [
        (0, R.jsx)(`button`, {
          type: `button`,
          className: `med-note-toggle`,
          "aria-expanded": e,
          onClick: () => t(!e),
          children: I(`Not medical advice`),
        }),
        e &&
          (0, R.jsx)(`p`, {
            children: I(
              `Adorn gives general beauty guidance, not medical advice. It is designed to suggest the products and routines that suit you best. For skin or scalp conditions, see a dermatologist.`,
            ),
          }),
      ],
    });
  }
  function __Policies() {
    let e = (e, t) =>
      (0, R.jsxs)(`details`, {
        className: `settings-privacy policy-item`,
        children: [
          (0, R.jsx)(`summary`, { children: e }),
          t.map((e, t) => (0, R.jsx)(`p`, { className: `notice`, children: e }, t)),
        ],
      });
    return (0, R.jsxs)(`section`, {
      className: `settings-group settings-policies`,
      "aria-label": I(`Usage policies`),
      children: [
        (0, R.jsx)(`h3`, { children: I(`Usage policies`) }),
        e(I(`How Adorn’s AI works`), [
          I(
            `Adorn’s replies are written by an AI language model. It uses what you share with Adorn, such as your profile, your bag, your glow-up and the current conversation, to tailor its answers.`,
          ),
          I(
            `With live answers on, your message and these details are sent to the AI provider, Anthropic, to write the reply. Photos are sent only when you ask Adorn to look at one. The API key you add in Settings is stored only on this device.`,
          ),
          I(`Without live answers, Adorn shows built-in sample replies instead.`),
          I(
            `AI can make mistakes. Products, formulas and prices change, so check the label before you buy or use something.`,
          ),
        ]),
        e(I(`Not medical advice`), [
          I(
            `Adorn gives general beauty guidance, not medical advice. It is designed to suggest the products and routines that suit you best.`,
          ),
          I(
            `It does not diagnose or treat skin, scalp or hair conditions. For a rash, a reaction, persistent acne or anything that worries you, see a dermatologist or another qualified professional. Patch-test new products before using them on your face.`,
          ),
        ]),
        e(I(`Your data`), [
          I(
            `What Adorn remembers, and where, is explained under “How your information is used”. You can delete everything at any time with “Clear everything”.`,
          ),
        ]),
      ],
    });
  }
  function __Tour({ onDone: e }) {
    let t = [
        [`.composer`, `Ask anything here`, `Type or speak your question. You can add a photo too.`],
        [
          `.header-brand .header-icon`,
          `Your menu`,
          `Pick a topic, follow your glow-up streak and open your profile.`,
        ],
        [`.wordmark-btn`, `A fresh start`, `Tap adorn any time to go back to a new chat.`],
        [`.header-tray-handle`, `More`, `Chat history and adding products are tucked in here.`],
      ],
      [n, r] = (0, y.useState)(0),
      [i, a] = (0, y.useState)(null);
    (0, y.useLayoutEffect)(() => {
      let e = () => {
        let e = document.querySelector(t[n][0]),
          r = e?.getBoundingClientRect();
        a(r && r.width ? { x: r.left, y: r.top, w: r.width, h: r.height } : null);
      };
      e();
      let i = window.setTimeout(e, 260);
      return (
        window.addEventListener(`resize`, e),
        () => {
          window.clearTimeout(i), window.removeEventListener(`resize`, e);
        }
      );
    }, [n]);
    let o = n === t.length - 1,
      s = window.innerHeight,
      c = i && i.y + i.h / 2 > s / 2,
      l = 8;
    return (0, R.jsxs)(`div`, {
      className: `tour`,
      role: `dialog`,
      "aria-modal": `true`,
      "aria-label": I(t[n][1]),
      children: [
        (0, R.jsx)(`div`, {
          className: `tour-spot ${i ? `` : `is-none`}`,
          style: i
            ? {
                left: i.x - l,
                top: i.y - l,
                width: i.w + l * 2,
                height: i.h + l * 2,
              }
            : void 0,
        }),
        (0, R.jsxs)(`div`, {
          className: `tour-card ${c ? `is-above` : ``}`,
          style: i
            ? c
              ? { bottom: s - i.y + l + 14 }
              : { top: i.y + i.h + l + 14 }
            : { top: `40%` },
          children: [
            (0, R.jsx)(`span`, {
              className: `tour-step`,
              children: I(`Step {0} of {1}`, { 0: n + 1, 1: t.length }),
            }),
            (0, R.jsx)(`strong`, { children: I(t[n][1]) }),
            (0, R.jsx)(`p`, { children: I(t[n][2]) }),
            (0, R.jsxs)(`div`, {
              className: `tour-actions`,
              children: [
                (0, R.jsx)(q, {
                  variant: `ghost`,
                  size: `sm`,
                  onClick: e,
                  children: I(`Skip`),
                }),
                (0, R.jsx)(q, {
                  size: `sm`,
                  onClick: () => {
                    to(`tap`), o ? e() : r(n + 1);
                  },
                  children: I(o ? `Done` : `Next`),
                }),
              ],
            }),
          ],
        }, n),
      ],
    });
  }
'''
p("extra-comps", """  function __FaceScan(""", EXTRA_JS + """  function __FaceScan(""")
