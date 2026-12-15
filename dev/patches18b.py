# 18. tur (b) — 100 sanal kullanıcı testinin düzeltmeleri. patches.py içinden exec ile çalışır.
# Alan: seri / glow-up programları.

# ---------------------------------------------------------------- kalıcı kayıt (GLOW-SON-GOREV-KAYBI)
# Glow durumu değişince kayıt beklemeden yazılır; sayfa gizlenirken/kapanırken bekleyen kayıt hemen yazılır.
p("18b-kayit-flush",
"""          n = window.setTimeout(() => {
            let e = Ud(t, E ? Vd : Hd);""",
"""          __run = () => {
            window.__adornFlush === __run && (window.__adornFlush = null);
            let e = Ud(t, E ? Vd : Hd);""")

p("18b-kayit-flush-2",
"""              : nt(fd(e.data) ? (e.trimmed ? `trimmed` : `idle`) : `failed`);
          }, 800);
        return () => window.clearTimeout(n);""",
"""              : nt(fd(e.data) ? (e.trimmed ? `trimmed` : `idle`) : `failed`);
          };
        // 18b: bekleyen kayıt, sayfa gizlenirken ya da kapanırken hemen yazılır
        window.__adornFlush = __run;
        window.__adornFlushOn ||
          ((window.__adornFlushOn = !0),
          window.addEventListener(`pagehide`, () => window.__adornFlush?.()),
          document.addEventListener(`visibilitychange`, () => {
            document.visibilityState === `hidden` && window.__adornFlush?.();
          }));
        // Glow ilerlemesi (tamamlanan görev) değiştiyse beklemeden yaz
        let __g = JSON.stringify(P ?? null);
        if (__g !== window.__adornGlowSaved)
          return (window.__adornGlowSaved = __g), __run(), () => {};
        let n = window.setTimeout(__run, 800);
        return () => {
          window.clearTimeout(n);
        };""")

# ---------------------------------------------------------------- her gün açılan pencere (GLOW-SHEET-EVERY-DAY)
# Glow-up penceresi kendiliğinden açılmaz. Program sürüyorsa ve bugünün görevleri bitmediyse günde bir kez
# küçük bir hatırlatma gösterilir; dokununca pencere açılır.
p("18b-gunluk-hatirlatma",
"""              ? (Me(!1), o?.glowSeen !== ru()) &&
                window.setTimeout(() => {
                  e || (We((e) => e ?? `glow`), me(ru()));
                }, 700)""",
"""              ? (Me(!1), o?.glowSeen !== ru() && o?.glow) &&
                window.setTimeout(() => {
                  e ||
                    (__glowNudge(o.glow, () => We((e) => e ?? `glow`)),
                    me(ru()));
                }, 900)""")

p("18b-kayit-notu",
"""                ? `Your progress is saved to your space.`""",
"""                ? `Your progress is kept between visits.`""")

# ---------------------------------------------------------------- Cu: onay paneli ve geri al için durum
p("18b-cu-durum",
"""    let [__gone, __setGone] = (0, y.useState)(
        () => new Set(e?.done?.[ru()] ?? []),
      ),""",
"""    let [__gone, __setGone] = (0, y.useState)(
        () => new Set(e?.done?.[ru()] ?? []),
      ),
      [__cg, __setCg] = (0, y.useState)(!1),
      __doneRef = (0, y.useRef)([]),""")

p("18b-cu-done-ref",
"""      S = x.length > 0 && x.every((e) => b.includes(e.id));
    if (""",
"""      S = x.length > 0 && x.every((e) => b.includes(e.id));
    __doneRef.current = b;
    if (""")

# ---------------------------------------------------------------- "Change goal" önce onay sorar (HEDEF-DEGISTIR-ONAYSIZ)
p("18b-hedef-onay",
"""        (0, R.jsx)(`button`, {
          type: `button`,
          className: `glow-change`,
          onClick: i,
          children: I(`Change goal`),
        }),
      ],
    });
  }""",
"""        (0, R.jsx)(`button`, {
          type: `button`,
          className: `glow-change`,
          onClick: () => {
            to(`tap`), __setCg(!0);
          },
          children: I(`Change goal`),
        }),
        __cg &&
          (0, R.jsxs)(__Sheet, {
            label: I(`Change your goal?`),
            onClose: () => __setCg(!1),
            tone: `is-delete`,
            children: [
              (0, R.jsx)(`h2`, { children: I(`Change your goal?`) }),
              (0, R.jsx)(`p`, {
                className: `adorn-sheet-lead`,
                children: I(
                  `Choosing a new goal deletes your current program. This can’t be undone.`,
                ),
              }),
              (0, R.jsxs)(`ul`, {
                className: `adorn-sheet-list`,
                children: [
                  (0, R.jsx)(`li`, {
                    children:
                      T > 0
                        ? I(`Your {n}-day streak`, { n: T })
                        : I(`Your progress so far`),
                  }),
                  (0, R.jsx)(`li`, {
                    children: I(`Your 30-day calendar and today’s tasks`),
                  }),
                  (e.chain ?? []).length > 0 &&
                    (0, R.jsx)(`li`, { children: I(`Your chain of finished rings`) }),
                ],
              }),
              (0, R.jsxs)(`div`, {
                className: `adorn-sheet-actions`,
                children: [
                  (0, R.jsx)(q, {
                    className: `adorn-danger`,
                    onClick: () => {
                      __setCg(!1), i();
                    },
                    children: I(`Delete and choose a new goal`),
                  }),
                  (0, R.jsx)(q, {
                    variant: `ghost`,
                    onClick: () => __setCg(!1),
                    children: I(`Keep my program`),
                  }),
                ],
              }),
            ],
          }),
      ],
    });
  }""")

# ---------------------------------------------------------------- tamamlanan görev "Geri al" ile geri alınır (DOKUN-TAMAMLA-GERIALMA-YOK)
p("18b-gorev-geri-al",
"""                    {
                      task: t,
                      icon: gu[t.kind],
                      onCharge: () => {
                        b.includes(t.id) || n(t.id);
                      },""",
"""                    {
                      task: t,
                      icon: gu[t.kind],
                      done: b.includes(t.id),
                      onCharge: () => {
                        b.includes(t.id) ||
                          (n(t.id),
                          __glowUndo(I(t.title), () => {
                            __doneRef.current.includes(t.id) && n(t.id),
                              __setGone((e) => {
                                let n = new Set(e);
                                return n.delete(t.id), n;
                              });
                          }));
                      },""")

# Dokunuş: parmak hareketsiz kalkarsa görev hemen tamamlanır; kaydırma (10 px üstü hareket) ya da
# pointercancel dolumu iptal eder. Klavye de beklemeden tamamlar.
p("18b-gorev-dokunus",
"""  function __ChargeTask({ task: e, icon: t, onCharge: n, onGone: r, onAsk: i, onLesson: a }) {
    let [o, s] = (0, y.useState)(`idle`),
      c = (0, y.useRef)(!1),
      l = (0, y.useRef)(`idle`);
    l.current = o;
    let u = () => {""",
"""  // 18b: tamamlanan görev için 5 sn'lik "Geri al" bildirimi
  function __glowUndo(e, t) {
    let n = La(I(`{task} done`, { task: e }), {
      action: { label: I(`Undo`), onClick: t },
      duration: 5e3,
    });
    window.setTimeout(() => La.dismiss(n), 5400);
  }
  // 18b: glow-up penceresi yerine günde bir kez nazik hatırlatma (bugünün görevleri bitmediyse)
  function __glowNudge(e, t) {
    try {
      if (!e || !e.goal) return;
      let n = ou(e.goal, uu(e), e.course),
        r = e.done?.[ru()] ?? [];
      if (n.every((e) => r.includes(e.id))) return;
      let i = La(I(`Today’s glow-up is waiting`), {
        action: { label: I(`Open`), onClick: t },
        duration: 5e3,
      });
      window.setTimeout(() => La.dismiss(i), 5400);
    } catch {}
  }
  // 18b: glow ödülü (+2) verilen günler; tarih geri alınınca aynı gün ikinci kez verilmez
  function __glowPaid(e) {
    try {
      return (JSON.parse(localStorage.getItem(`adorn:glow-paid`) || `[]`) || []).includes(e);
    } catch {
      return !1;
    }
  }
  function __glowPay(e) {
    try {
      let t = JSON.parse(localStorage.getItem(`adorn:glow-paid`) || `[]`) || [];
      t.includes(e) || t.push(e),
        localStorage.setItem(`adorn:glow-paid`, JSON.stringify(t.sort().slice(-120)));
    } catch {}
  }
  function __ChargeTask({ task: e, icon: t, onCharge: n, onGone: r, onAsk: i, onLesson: a, done: __isDone }) {
    let [o, s] = (0, y.useState)(`idle`),
      c = (0, y.useRef)(!1),
      l = (0, y.useRef)(`idle`),
      __pt = (0, y.useRef)(null);
    l.current = o;
    // Geri alınınca kart yeniden boş haline döner
    (0, y.useEffect)(() => {
      __isDone ||
        (l.current !== `charged` && l.current !== `leaving`) ||
        ((l.current = `idle`), s(`idle`));
    }, [__isDone]);
    let __reset = () => {
        (c.current = !1),
          (__pt.current = null),
          l.current === `charging` && ((l.current = `idle`), s(`idle`));
      },
      u = () => {""")

p("18b-gorev-dokunus-2",
"""      d = () => {
        l.current === `idle` &&
          ((c.current = !0),
          s(`charging`),
          (l.current = `charging`),
          to(`tap`),
          hp() && window.setTimeout(__done, 120));
      },
      f = () => {
        (c.current = !1), u();
      };""",
"""      d = (e) => {
        l.current === `idle` &&
          ((c.current = !0),
          (__pt.current = e && e.clientX != null ? [e.clientX, e.clientY] : null),
          s(`charging`),
          (l.current = `charging`),
          to(`tap`),
          hp() && window.setTimeout(__done, 120));
      },
      f = () => {
        let e = c.current;
        (c.current = !1),
          (__pt.current = null),
          e && l.current === `charging` ? __done() : u();
      };""")

p("18b-gorev-dokunus-3",
"""      onPointerDown: d,
      onPointerUp: f,
      onPointerCancel: f,
      onPointerLeave: () => {
        c.current && f();
      },
      onKeyDown: (e) => {
        (e.key === `Enter` || e.key === ` `) &&
          (e.preventDefault(), d(), (c.current = !1));
      },""",
"""      onPointerDown: d,
      onPointerUp: f,
      onPointerCancel: __reset,
      onPointerMove: (e) => {
        let t = __pt.current;
        t && c.current && Math.hypot(e.clientX - t[0], e.clientY - t[1]) > 10 && __reset();
      },
      onPointerLeave: () => {
        c.current && __reset();
      },
      onKeyDown: (e) => {
        (e.key === `Enter` || e.key === ` `) &&
          (e.preventDefault(), d(), f());
      },""")

# ---------------------------------------------------------------- takvim ile "Day N of 30" aynı ölçü (TAKVIM-GUN-TUTARSIZ)
# Takvim hücreleri tamamlanan günlerle sırayla dolar; halka ve gün numarasıyla aynı sayıyı gösterir.
p("18b-takvim",
"""  function __Days30({ glow: e }) {
    let t = e.cycleStart ?? e.start,
      n = new Set(su(e)),
      r = ru(),
      i = Array.from({ length: 30 }, (e, n) => iu(t, n)),
      a = i.filter((e) => n.has(e)).length;""",
"""  function __Days30({ glow: e }) {
    let r = ru(),
      __today = su(e).includes(r),
      a = Math.min(30, cu(e).length),
      __cur = (e.cycleStart ?? ``) > r ? -1 : uu(e) - 1,
      i = Array.from({ length: 30 }, (e, t) => t),
      n = { has: (e) => e < a };""")

p("18b-takvim-2",
"""                className: n.has(e)
                  ? `is-done`
                  : e === r
                    ? `is-today`
                    : e < r
                      ? `is-missed`
                      : ``,""",
"""                className: n.has(e)
                  ? `is-done`
                  : e === __cur && !__today
                    ? `is-today`
                    : ``,""")

# ---------------------------------------------------------------- "Add to chain" günü yeni halkaya sayılır (ZINCIR-BUGUN-BOSA)
p("18b-zincir",
"""      chain: [...(e.chain ?? []), { goal: e.goal, finished: t }],
      cycleStart: iu(t, 1),""",
"""      chain: [...(e.chain ?? []), { goal: e.goal, finished: t }],
      // Bugün eski halkayı tamamlamadıysa bugünün görevleri yeni halkaya sayılır
      cycleStart: su(e).includes(t) ? iu(t, 1) : t,""")

p("18b-zincir-yarin",
"""                (0, R.jsx)(`small`, {
                  children: I(`Day {n} of 30`, { n: uu(e) }),
                }),""",
"""                (0, R.jsx)(`small`, {
                  children:
                    (e.cycleStart ?? ``) > v
                      ? I(`Your new ring starts tomorrow`)
                      : I(`Day {n} of 30`, { n: uu(e) }),
                }),""")

# ---------------------------------------------------------------- 0 günlük seride paylaş gizli (STREAK-SHARE-ZERO)
p("18b-paylas-sifir",
"""                        P &&
                          (0, R.jsxs)(q, {
                            variant: `ghost`,
                            className: `glow-share`,""",
"""                        P &&
                          fu(P) > 0 &&
                          (0, R.jsxs)(q, {
                            variant: `ghost`,
                            className: `glow-share`,""")

# Paylaşım kartı koyu temada paletin koyu tonlarıyla çizilir
p("18b-paylas-koyu",
"""    let c = a.createLinearGradient(0, 0, 0, 1350);
    c.addColorStop(0, `#fbf8f3`), c.addColorStop(1, `#eee3d5`), (a.fillStyle = c), a.fillRect(0, 0, 1080, 1350);""",
"""    let __dk = document.documentElement.dataset.theme === `dark`,
      __k = __dk
        ? { a: `#15110e`, b: `#0f0d0c`, w: `#f1ebe3`, n: `#f1ebe3`, s: `#c9b39c`, m: `#b9afa4`, l: `rgba(241,235,227,0.16)`, f: `#f6ecdf` }
        : { a: `#fbf8f3`, b: `#eee3d5`, w: `#171717`, n: `#3c2a21`, s: `#7a5f4e`, m: `#8a6e5a`, l: `rgba(60,42,33,0.12)`, f: `#f6ecdf` },
      c = a.createLinearGradient(0, 0, 0, 1350);
    c.addColorStop(0, __k.a), c.addColorStop(1, __k.b), (a.fillStyle = c), a.fillRect(0, 0, 1080, 1350);""")

p("18b-paylas-koyu-2",
"""    (a.fillStyle = `#171717`), (a.font = `650 76px ${o}`)""",
"""    (a.fillStyle = __k.w), (a.font = `650 76px ${o}`)""")

p("18b-paylas-koyu-3",
"""    (a.fillStyle = `#f6ecdf`), a.fill(f), a.restore(), (a.textAlign = `center`), (a.fillStyle = `#3c2a21`), (a.font = `600 250px ${s}`), a.fillText(String(t), 540, 800);
    (a.fillStyle = `#7a5f4e`), (a.font = `500 56px ${s}`), a.fillText(I(`day streak`), 540, 885);
    (a.fillStyle = `#8a6e5a`), (a.font = `400 42px ${s}`), a.fillText([r, I(`Day {n} of 30`, { n })].filter(Boolean).join(`  ·  `), 540, 960);
    (a.fillStyle = `rgba(60,42,33,0.12)`), a.fillRect(390, 1160, 300, 2);
    (a.fillStyle = `#8a6e5a`), (a.font = `400 36px ${s}`)""",
"""    (a.fillStyle = __k.f), a.fill(f), a.restore(), (a.textAlign = `center`), (a.fillStyle = __k.n), (a.font = `600 250px ${s}`), a.fillText(String(t), 540, 800);
    (a.fillStyle = __k.s), (a.font = `500 56px ${s}`), a.fillText(I(`day streak`), 540, 885);
    (a.fillStyle = __k.m), (a.font = `400 42px ${s}`), a.fillText([r, I(`Day {n} of 30`, { n })].filter(Boolean).join(`  ·  `), 540, 960);
    (a.fillStyle = __k.l), a.fillRect(390, 1160, 300, 2);
    (a.fillStyle = __k.m), (a.font = `400 36px ${s}`)""")

# ---------------------------------------------------------------- glow ödülü aynı gün için bir kez (GLOW-KREDI-SAAT-HILESI, seri tarafı)
p("18b-glow-odul",
"""          amt: 2,
          cap: 1,
          ok: _,
          act: () => {
            _ && (__crGet().tasks?.glow ?? 0) < 1 && __earn(`glow`, 2);
          },""",
"""          amt: 2,
          cap: 1,
          claimed: (f.glow || 0) >= 1 || __glowPaid(ru()),
          ok: _,
          act: () => {
            let e = ru();
            _ &&
              (__crGet().tasks?.glow ?? 0) < 1 &&
              !__glowPaid(e) &&
              (__glowPay(e), __earn(`glow`, 2));
          },""")

# ---------------------------------------------------------------- makyaj kapatılınca program (MAKYAJ-KAPALI-PROGRAM-SURUYOR)
p("18b-mk-durum",
"""      [ze, Be] = (0, y.useState)(`Courses`),""",
"""      [__mkAsk, __setMkAsk] = (0, y.useState)(!1),
      [ze, Be] = (0, y.useState)(`Courses`),""")

p("18b-mk-ayar",
"""                                        checked: zt.makeup !== !1,
                                        onChange: (e) =>
                                          $t({ makeup: e.target.checked }),""",
"""                                        checked: zt.makeup !== !1,
                                        onChange: (e) =>
                                          !e.target.checked && P?.goal === `makeup`
                                            ? __setMkAsk(!0)
                                            : $t({ makeup: e.target.checked }),""")

p("18b-mk-panel",
"""              __shOpen &&
                P &&
                (0, R.jsx)(__ShareCard, {""",
"""              __mkAsk &&
                (0, R.jsxs)(__Sheet, {
                  label: I(`Your makeup glow-up is running`),
                  onClose: () => __setMkAsk(!1),
                  children: [
                    (0, R.jsx)(`h2`, { children: I(`Your makeup glow-up is running`) }),
                    (0, R.jsx)(`p`, {
                      className: `adorn-sheet-lead`,
                      children: I(
                        `With makeup content off, this program no longer fits. Switch to a skin glow-up and keep your streak, or end the program.`,
                      ),
                    }),
                    (0, R.jsxs)(`div`, {
                      className: `adorn-sheet-actions`,
                      children: [
                        (0, R.jsx)(q, {
                          onClick: () => {
                            le((e) => e && { ...e, goal: `glass`, course: void 0 }),
                              $t({ makeup: !1 }),
                              __setMkAsk(!1),
                              to(`success`);
                          },
                          children: I(`Switch to Glass skin`),
                        }),
                        (0, R.jsx)(q, {
                          variant: `ghost`,
                          onClick: () => {
                            le(null), $t({ makeup: !1 }), __setMkAsk(!1);
                          },
                          children: I(`End the program`),
                        }),
                        (0, R.jsx)(q, {
                          variant: `ghost`,
                          onClick: () => __setMkAsk(!1),
                          children: I(`Keep makeup on`),
                        }),
                      ],
                    }),
                  ],
                }),
              __shOpen &&
                P &&
                (0, R.jsx)(__ShareCard, {""")

# Yapay zekâ isteminde çelişki kalmasın: makyaj kapalıyken makyaj programı ve makyaj hedefleri gönderilmez
p("18b-mk-istem",
"""        n = P
          ? `They are on day ${uu(P)} of a 30-day ${$l[P.goal].name.toLowerCase()} with a ${fu(P)}-day streak; connect advice to it when relevant.`
          : ``,""",
"""        n =
          P && (__adornMk || P.goal !== `makeup`)
            ? `They are on day ${uu(P)} of a 30-day ${$l[P.goal].name.toLowerCase()} with a ${fu(P)}-day streak; connect advice to it when relevant.`
            : ``,""")

p("18b-mk-istem-profil",
"""          text: e,
          profile: St,
          products: bt,
          preferences: zt,
          routines: Xt,
          extra: [""",
"""          text: e,
          profile: __adornMk ? St : __mkStrip(St),
          products: bt,
          preferences: zt,
          routines: Xt,
          extra: [""")

p("18b-mk-yardimci",
"""  function __okRoutine(e) {
    return __adornMk || !e || !__adornMakeupAreas.includes(e.area);
  }""",
"""  function __okRoutine(e) {
    return __adornMk || !e || !__adornMakeupAreas.includes(e.area);
  }
  // 18b: makyaj kapalıyken makyaja özgü hedefler (profil ve istem için)
  var __mkRe = /makeup|make-up|base shade|evening look|foundation|lipstick|mascara|makyaj|fondöten|ruj|rimel/i;
  function __mkStrip(e) {
    if (!e) return e;
    let t = { ...e };
    return (
      (t.Goals = (e.Goals ?? ``)
        .split(`, `)
        .filter((e) => e && !__mkRe.test(e))
        .join(`, `)),
      __mkRe.test(e[`Personal goal`] ?? ``) && (t[`Personal goal`] = ``),
      (t[`Makeup experience`] = ``),
      t
    );
  }""")

# ---------------------------------------------------------------- profilde makyaj kalıntıları (MAKYAJ-KAPALI-KALINTI)
p("18b-mk-tarama-metni",
"""                  children: I(`Show Adorn your skin or makeup for a closer look.`),""",
"""                  children: __adornMk
                    ? I(`Show Adorn your skin or makeup for a closer look.`)
                    : I(`Show Adorn your skin for a closer look.`),""")

p("18b-mk-kisisel-hedef",
"""          title: I(`Your goals`),
          value: e[`Personal goal`] || void 0,""",
"""          title: I(`Your goals`),
          value:
            (__adornMk || !__mkRe.test(e[`Personal goal`] ?? ``)
              ? e[`Personal goal`]
              : ``) || void 0,""")

p("18b-mk-kisisel-hedef-alan",
"""                  value: e[`Personal goal`] ?? ``,
                  onChange: (e) => s(`Personal goal`)(e.target.value),
                  placeholder: I(
                    `A personal goal, e.g. do my own makeup for my sister’s wedding`,
                  ),""",
"""                  value:
                    __adornMk || !__mkRe.test(e[`Personal goal`] ?? ``)
                      ? (e[`Personal goal`] ?? ``)
                      : ``,
                  onChange: (e) => s(`Personal goal`)(e.target.value),
                  placeholder: __adornMk
                    ? I(
                        `A personal goal, e.g. do my own makeup for my sister’s wedding`,
                      )
                    : I(`A personal goal, e.g. calmer skin before my sister’s wedding`),""")

# ---------------------------------------------------------------- menüdeki boşluk (MENU-BOSLUK)
p("18b-menu-az",
"""            className: `escalator-panel ${t ? `is-closing` : ``}`,""",
"""            className: `escalator-panel ${t ? `is-closing` : ``} ${h.length <= 3 ? `is-few` : ``}`,""")
