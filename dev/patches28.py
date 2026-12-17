# Yirmi sekizinci tur (CSS: round28.css): menü (iki çubuk) yeniden düzenlendi.
# - Kategori listesi ("Tap the card to start a chat", Trending, Skincare…) ve
#   "Start a glow-up" kartı kalktı. Yerine en üstte bir seri kartı gelir:
#   solda alev + "N gün", sağda bugünün görevleri (n / toplam), parlayan çubuk ve
#   haftanın günleri. Karta dokununca bugünün görevleri açılır.
# - Seri uygulamaya giriş serisidir: uygulamanın açıldığı her gün "adorn:streak"
#   içinde tutulur, ilk açılış ilk gündür. İlk görev "Open Adorn" hep işaretli durur.
# - Altında "Set a goal": kişi hedefini kendi sözleriyle yazar; Claude bağlıysa
#   (4 kredi) hedefi çözümleyip başlık ve adımlarla bir ritüel kurar, değilse
#   alana göre örnek bir ritüel kurulur. Ritüel kaydedilip açılır; ikinci görev
#   o ritüeli bugün yapmak olur.
# Geri almak için patches.py'deki patches28 exec satırı ve build.sh içindeki
# round28.css çıkarılıp yeniden derlenir.

p("r28-components", """  function __GlowCard({ glow: e, onOpen: t }) {""", """  // 28: uygulamaya giriş serisi. Açılan her gün "adorn:streak" içine yazılır (son 90 gün);
  // ilk açılış ilk gündür. Okuma her seferinde bugünü ekler, böylece gece yarısını geçen
  // açık bir oturum da yeni günü sayar.
  function __stkRead() {
    let e = null;
    try {
      e = JSON.parse(__lsGet(`adorn:streak`) || `null`);
    } catch {}
    (!e || typeof e != `object`) && (e = {});
    let t = ru(),
      n = Array.isArray(e.days) ? e.days.filter((e) => /^\\d{4}-\\d\\d-\\d\\d$/.test(e)) : [];
    n.includes(t) ||
      ((n = [...n, t].sort().slice(-90)),
      __lsSet(`adorn:streak`, JSON.stringify({ ...e, days: n })));
    return { ...e, days: n, done: e.done && typeof e.done == `object` ? e.done : {} };
  }
  function __stkWrite(e) {
    __lsSet(`adorn:streak`, JSON.stringify({ ...__stkRead(), ...e }));
  }
  function __stkCount(e) {
    let t = new Set(e),
      n = ru(),
      r = 0;
    for (; t.has(n); ) r++, (n = iu(n, -1));
    return r;
  }
  // Pazartesiden pazara bu hafta; gün adları uygulamanın dilinde (Intl)
  function __stkWeek() {
    let e = new Date(),
      t = (e.getDay() + 6) % 7,
      n = [];
    for (let r = 0; r < 7; r++) {
      let i = new Date(e.getFullYear(), e.getMonth(), e.getDate() - t + r),
        a = ``;
      try {
        a = i.toLocaleDateString(O === `en` ? `en-US` : O, { weekday: `short` }).replace(/\\.$/, ``);
      } catch {}
      n.push({ key: ru(i), label: a, today: r === t });
    }
    return n;
  }
  typeof window < `u` &&
    (__stkRead(),
    document.addEventListener(`visibilitychange`, () => {
      document.visibilityState === `visible` && __stkRead();
    }));
  // Claude yokken: hedefteki sözcüklere göre alan seçilir, o alanın hazır ritüelinin adımları
  // kullanılır; başlık kişinin kendi hedefidir.
  function __goalLocal(e) {
    let t = /sa[çc]|hair|scalp|haar|cheveu|pelo|cabel|capell|волос|شعر|发|髪|머리|hius|hår/i.test(e)
        ? `Haircare`
        : /makyaj|make-?up|maquill|trucco|макияж|مكياج|化妆|メイク|메이크업|meikki|smink/i.test(e)
          ? `Makeup`
          : `Skincare`,
      n = Hc.find((e) => e.area === t) || Hc[0],
      r = e.replace(/\\s+/g, ` `).trim();
    r.length > 48 && (r = r.slice(0, 46).replace(/\\s+\\S*$/, ``) + `…`);
    return {
      id: zl(`goal`),
      title: r.charAt(0).toUpperCase() + r.slice(1),
      area: t,
      time: n.time,
      steps: [...n.steps],
      custom: !0,
    };
  }
  var __GOAL_P = (e) => `Someone wrote this personal beauty goal: "${e}".
Turn it into one short daily ritual that moves them toward it.
Reply with only JSON: {"title": a warm title of 2-5 words that names the goal, "area": one of ${JSON.stringify(Vc)}, "time": total minutes like "6 min", "steps": 3 to 6 short steps, each one plain imperative sentence}.
Write the title and steps in the same language as the goal. Keep it gentle and general: no medical claims, no brand names.`;
  function __StkFlame() {
    return (0, R.jsxs)(`svg`, {
      className: `stk-flame`,
      viewBox: `0 0 64 64`,
      "aria-hidden": `true`,
      children: [
        (0, R.jsx)(`defs`, {
          children: (0, R.jsxs)(`linearGradient`, {
            id: `stk-fl`,
            x1: `0`,
            y1: `1`,
            x2: `0`,
            y2: `0`,
            children: [
              (0, R.jsx)(`stop`, { offset: `0`, stopColor: `var(--fr-deep)` }),
              (0, R.jsx)(`stop`, { offset: `.6`, stopColor: `var(--fr-mid)` }),
              (0, R.jsx)(`stop`, { offset: `1`, stopColor: `var(--fr-light)` }),
            ],
          }),
        }),
        (0, R.jsx)(`path`, { d: __FLAME, fill: `url(#stk-fl)` }),
        (0, R.jsx)(`path`, {
          className: `stk-flame-core`,
          d: `M32 53c-5.2 0-8.6-3.4-8.6-8 0-4.4 3.4-7.8 6.6-11.8.9-1.1 3.1-1.1 4 0 3.2 4 6.6 7.4 6.6 11.8 0 4.6-3.4 8-8.6 8Z`,
        }),
      ],
    });
  }
  var __STK_TICK = (0, R.jsx)(`svg`, {
    viewBox: `0 0 20 20`,
    "aria-hidden": `true`,
    children: (0, R.jsx)(`path`, { d: `M5.5 10.4l3 3 6-6.4` }),
  });
  function __StreakCard({ goal: e, onRitual: t, onSetGoal: n }) {
    let [r, i] = (0, y.useState)(!1),
      [a, o] = (0, y.useState)(__stkRead),
      s = ru(),
      c = __stkCount(a.days),
      l = new Set(a.days),
      u = (a.done[s] || []).includes(`ritual`),
      d = [
        { id: `open`, label: I(`Open Adorn`), done: !0 },
        e?.routine
          ? { id: `ritual`, label: I(e.routine.title), done: u }
          : { id: `goal`, label: I(`Set your goal`), done: !1 },
      ],
      f = d.filter((e) => e.done).length;
    function p() {
      let e = { ...a.done, [s]: u ? [] : [`ritual`] },
        t = iu(s, -30);
      Object.keys(e).forEach((n) => n < t && delete e[n]),
        __stkWrite({ done: e }),
        o(__stkRead()),
        to(u ? `tap` : `success`);
    }
    return (0, R.jsxs)(`section`, {
      className: `stk ${r ? `is-open` : ``}`,
      "aria-label": I(`Your streak`),
      children: [
        (0, R.jsxs)(`button`, {
          type: `button`,
          className: `stk-main`,
          "aria-expanded": r,
          onClick: () => (o(__stkRead()), i(!r)),
          children: [
            (0, R.jsxs)(`span`, {
              className: `stk-tile`,
              children: [
                (0, R.jsx)(__StkFlame, {}),
                (0, R.jsx)(`strong`, {
                  className: `stk-days`,
                  children: he(c, `{n} day`, `{n} days`),
                }),
                (0, R.jsx)(`small`, { children: I(`Streak`) }),
              ],
            }),
            (0, R.jsxs)(`span`, {
              className: `stk-side`,
              children: [
                (0, R.jsxs)(`span`, {
                  className: `stk-score`,
                  children: [
                    (0, R.jsx)(`strong`, { children: f }),
                    (0, R.jsx)(`span`, { children: ` / ${d.length}` }),
                    (0, R.jsx)(`small`, { children: I(`today`) }),
                  ],
                }),
                (0, R.jsx)(`span`, {
                  className: `stk-bar`,
                  "aria-hidden": `true`,
                  children: (0, R.jsx)(`i`, { style: { width: `${(f / d.length) * 100}%` } }),
                }),
                (0, R.jsx)(`span`, {
                  className: `stk-week`,
                  children: __stkWeek().map((e) =>
                    (0, R.jsxs)(
                      `span`,
                      {
                        className: `stk-day ${l.has(e.key) ? `is-done` : ``} ${e.today ? `is-today` : ``}`,
                        children: [
                          (0, R.jsx)(`i`, { children: l.has(e.key) ? __STK_TICK : null }),
                          (0, R.jsx)(`small`, { children: e.label }),
                        ],
                      },
                      e.key,
                    ),
                  ),
                }),
              ],
            }),
          ],
        }),
        r &&
          (0, R.jsx)(`ul`, {
            className: `stk-tasks`,
            "aria-label": I(`Today’s tasks`),
            children: d.map((e) =>
              (0, R.jsxs)(
                `li`,
                {
                  className: `stk-task ${e.done ? `is-done` : ``}`,
                  children: [
                    e.id === `ritual`
                      ? (0, R.jsx)(`button`, {
                          type: `button`,
                          className: `stk-check`,
                          "aria-pressed": e.done,
                          "aria-label": I(`Mark {0} done`, { 0: e.label }),
                          onClick: p,
                          children: e.done ? __STK_TICK : null,
                        })
                      : (0, R.jsx)(`span`, {
                          className: `stk-check`,
                          children: e.done ? __STK_TICK : null,
                        }),
                    e.id === `open`
                      ? (0, R.jsx)(`span`, { className: `stk-task-label`, children: e.label })
                      : (0, R.jsxs)(`button`, {
                          type: `button`,
                          className: `stk-task-label`,
                          onClick: e.id === `ritual` ? t : n,
                          children: [e.label, (0, R.jsx)(mo, { "aria-hidden": `true` })],
                        }),
                  ],
                },
                e.id,
              ),
            ),
          }),
      ],
    });
  }
  function __GoalBox({ goal: e, onMake: t, onOpen: n, inputRef: r }) {
    let [i, a] = (0, y.useState)(!e),
      [o, s] = (0, y.useState)(``),
      [c, l] = (0, y.useState)(!1),
      [u, d] = (0, y.useState)(``),
      f = e?.routine;
    async function p(e) {
      e.preventDefault();
      let n = o.trim();
      if (n.length < 3 || c) return;
      l(!0), d(``);
      try {
        let e = await t(n);
        e && (s(``), a(!1));
      } catch (e) {
        D.warn(`goal`, `Creating a ritual from a goal failed`, e),
          d(I(`That didn’t work this time. Please try again.`));
      } finally {
        l(!1);
      }
    }
    return (0, R.jsxs)(`section`, {
      className: `goal`,
      children: [
        (0, R.jsx)(`h3`, { className: `goal-h`, children: I(`Set a goal`) }),
        f && !i
          ? (0, R.jsxs)(R.Fragment, {
              children: [
                (0, R.jsxs)(`button`, {
                  type: `button`,
                  className: `goal-card`,
                  onClick: n,
                  children: [
                    (0, R.jsxs)(`span`, {
                      children: [
                        (0, R.jsx)(`small`, { children: I(`Your goal`) }),
                        (0, R.jsx)(`strong`, { children: I(f.title) }),
                        (0, R.jsx)(`em`, {
                          children: e.local
                            ? I(`Sample ritual. Connect Claude for one made just for you.`)
                            : I(f.time),
                        }),
                      ],
                    }),
                    (0, R.jsx)(mo, { "aria-hidden": `true` }),
                  ],
                }),
                (0, R.jsx)(`button`, {
                  type: `button`,
                  className: `goal-change`,
                  onClick: () => (s(e.text || ``), a(!0)),
                  children: I(`Change goal`),
                }),
              ],
            })
          : (0, R.jsxs)(`form`, {
              className: `goal-form`,
              onSubmit: p,
              children: [
                (0, R.jsx)(`p`, {
                  className: `goal-sub`,
                  children: I(`Write it in your own words. Adorn turns it into a ritual.`),
                }),
                (0, R.jsx)(`textarea`, {
                  ref: r,
                  className: `goal-input`,
                  rows: 2,
                  maxLength: 200,
                  value: o,
                  placeholder: I(`e.g. Calmer, clearer skin by summer`),
                  "aria-label": I(`Your goal`),
                  onChange: (e) => s(e.target.value),
                  onKeyDown: (e) => {
                    e.key === `Enter` &&
                      !e.shiftKey &&
                      (e.preventDefault(), e.currentTarget.form?.requestSubmit());
                  },
                }),
                (0, R.jsxs)(`div`, {
                  className: `goal-actions`,
                  children: [
                    f &&
                      (0, R.jsx)(`button`, {
                        type: `button`,
                        className: `goal-change`,
                        onClick: () => (a(!1), d(``)),
                        children: I(`Cancel`),
                      }),
                    (0, R.jsx)(`button`, {
                      type: `submit`,
                      className: `goal-go`,
                      disabled: c || o.trim().length < 3,
                      children: c ? I(`Creating your ritual…`) : I(`Create my ritual`),
                    }),
                  ],
                }),
                u && (0, R.jsx)(`p`, { className: `goal-err`, role: `status`, children: u }),
              ],
            }),
      ],
    });
  }
  function __GlowCard({ glow: e, onOpen: t }) {""")

p("r28-al-props", """    glow: __g,
    onGlow: __og,
  }) {""", """    glow: __g,
    onGlow: __og,
    goal: __gl,
    onGoal: __gm,
    onGoalOpen: __go,
  }) {""")

p("r28-al-ref", """      [C, w] = (0, y.useState)(!1);
    (0, y.useEffect)(() => {
      if (b) {""", """      [C, w] = (0, y.useState)(!1),
      __gref = (0, y.useRef)(null);
    (0, y.useEffect)(() => {
      if (b) {""")

# Kategori listesi, ipucu ve "Start a glow-up" kartı yerine seri + hedef
p("r28-al-body", """              (0, R.jsx)(`p`, {
                className: `escalator-tip ${C ? `is-visible` : ``}`,
                "aria-live": `polite`,
                children: m(`esc.tip`),
              }),
              (0, R.jsx)(`div`, {
                className: `escalator`,
                ref: u,
                onScroll: () => {
                  cancelAnimationFrame(d.current),
                    (d.current = requestAnimationFrame(T)),
                    x(!0),
                    window.clearTimeout(S.current),
                    (S.current = window.setTimeout(() => x(!1), 160));
                },
                children: h.map((e, t) =>
                  (0, R.jsx)(
                    `div`,
                    {
                      className: `escalator-step ${t === g ? `is-focused` : ``}`,
                      children: (0, R.jsx)(kl, {
                        area: e,
                        focused: t === g,
                        info: t === g && !b,
                        onFocus: () => E(t),
                        onStart: () => (e === `__trending` ? i() : r(e)),
                      }),
                    },
                    e,
                  ),
                ),
              }),
              (0, R.jsx)(`div`, {
                className: `escalator-glow`,
                children: (0, R.jsx)(__GlowCard, { glow: __g, onOpen: __og }),
              }),""", """              (0, R.jsxs)(`div`, {
                className: `esc-home`,
                children: [
                  (0, R.jsx)(__StreakCard, {
                    goal: __gl,
                    onRitual: __go,
                    onSetGoal: () => __gref.current?.focus(),
                  }),
                  (0, R.jsx)(__GoalBox, {
                    goal: __gl,
                    onMake: __gm,
                    onOpen: __go,
                    inputRef: __gref,
                  }),
                ],
              }),""")

p("r28-main-goal", """    function an(e) {
      Mt(e), rn(`routine`);
    }""", """    function an(e) {
      Mt(e), rn(`routine`);
    }
    // 28: hedeften ritüel. Claude bağlı ve izinliyse 4 kredi harcanır; yanıt geçersizse ya da
    // istek düşerse kredi geri verilir ve örnek ritüele dönülür.
    let [__goal, __setGoal] = (0, y.useState)(() => __stkRead().goal || null);
    async function __goalMake(e) {
      let t = Y(e, 200);
      if (t.length < 3) return null;
      let n = null,
        r = !0;
      if (v && w && __aiOk()) {
        if (!__spend(4)) return null;
        let e = __adornPremium ? 0 : 4;
        try {
          n = Nd({ ...(await v.json(__GOAL_P(t), { modelTier: `quick`, cache: !1 })), id: zl(`goal`) });
        } catch (e) {
          D.warn(`goal`, `Claude could not plan the goal; using a sample ritual`, e);
        }
        n ? (r = !1) : __refund(e);
      }
      n || (n = __goalLocal(t));
      let i = __goal?.routine?.id,
        a = { text: t, routine: n, local: r };
      At((e) => [...e.filter((e) => e.id !== i), n].slice(-J.customRoutines)),
        It((e) => [...e.filter((e) => e !== i), n.id]),
        __stkWrite({ goal: a }),
        __setGoal(a),
        to(`success`);
      return a;
    }
    function __goalOpen() {
      let e = __goal?.routine;
      e && (kt.some((t) => t.id === e.id) || At((t) => [...t, e]), an(e.id));
    }""")

p("r28-main-props", """                  glow: P,
                  onGlow: () => rn(`glow`),
                }),""", """                  glow: P,
                  onGlow: () => rn(`glow`),
                  goal: __goal,
                  onGoal: __goalMake,
                  onGoalOpen: __goalOpen,
                }),""")

p("r28-tour", """          `Pick a topic, follow your glow-up streak and open your profile.`,""", """          `Follow your streak, set a goal and open your profile.`,""")
