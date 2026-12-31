# Elli ikinci tur (CSS: round52.css): silince her şey sıfırlanır, hoş geldin ödülü, alfabetik dil listesi.
# - "Hesabı sil" ve "Her şeyi temizle" kredileri de sıfırlar; bir sonraki açılış 12 krediyle başlar.
#   (Silip yeniden başlamak ücretsiz kredi verir; bunu ancak sunucu tarafı bakiye önler.)
# - Kurulumu bitiren yeni kişiye bir kez +12 kredi: `adorn:gift` 1 bekliyor, 0 sonraya bırakıldı
#   (kredi panelinde satır olarak durur), 2 alındı. Kayıt düğmeye basınca yazılır, animasyon yalnızca gösterir.
# - Dil listesi harf sırasındadır: önce Latin harfliler A-Z, sonra Kiril, Arap ve Doğu Asya yazıları.
# Geri almak için patches.py'deki patches52 exec satırı ve build.sh içindeki round52.css
# çıkarılıp yeniden derlenir.

# ---------------------------------------------------------------- silince krediler de gider
p("r52-keep", """  // Kişisel olmayan kredi sayacı (bakiye + bugünkü haklar) silmede bilerek korunur;
  // yoksa silip yeniden başlamak sınırsız kredi verirdi. Kalıcı çözüm sunucu tarafı bakiyedir.
  var __KEEP = [`adorn:credits`];
""", """  // 52: silmek baştan başlamaktır, krediler de sıfırlanır. Kötüye kullanımı ancak sunucu tarafı bakiye önler.
""")
p("r52-keep2", """          (n.indexOf(`adorn`) === 0 || n === `hasSeenOnboarding`) &&
          !__KEEP.includes(n) &&
""", """          (n.indexOf(`adorn`) === 0 || n === `hasSeenOnboarding`) &&
""")
p("r52-t1", """`Your personal data is gone. Only a small credit counter stays on this device to prevent misuse of free credits. Adorn will start fresh.`""", """`Your personal data is gone. Adorn will start fresh.`""")
p("r52-t2", """`A small credit counter (your balance and today’s free-credit use) stays on this device to prevent misuse of free credits, so deleting doesn’t reset it.`""", """`Your credits start over too.`""")
p("r52-t3", """`“Delete account” removes your personal data. A small credit counter (your balance and today’s free-credit use) stays on this device to prevent misuse of free credits. It contains nothing about you.`""", """`“Delete account” removes your personal data from this device and resets your credits.`""")
p("r52-t4", """“Delete account” removes all of it permanently, except a small credit counter that keeps the daily limits fair.`""", """“Delete account” removes all of it permanently.`""")
p("r52-t5", """`Permanently deletes your account and personal data. A small credit counter stays on this device.`""", """`Permanently deletes your account and personal data.`""")
p("r52-t6", """removes your personal data from this device at any time; only the credit counter stays.`""", """removes your personal data from this device at any time.`""")
p("r52-t7", """from this device. Your credit balance and today’s free-credit use are kept. This can’t be undone.`""", """from this device. Your credits start over too. This can’t be undone.`""")

# ---------------------------------------------------------------- diller harf sırasında
p("r52-lang", """      { code: `en`, name: `English` },
      { code: `tr`, name: `Türkçe` },
      { code: `es`, name: `Español` },
      { code: `fr`, name: `Français` },
      { code: `de`, name: `Deutsch` },
      { code: `it`, name: `Italiano` },
      { code: `pt`, name: `Português` },
      { code: `ru`, name: `Русский` },
      { code: `ar`, name: `العربية` },
      { code: `zh`, name: `中文` },
      { code: `ja`, name: `日本語` },
      { code: `ko`, name: `한국어` },
      { code: `fi`, name: `Suomi` },
      { code: `sv`, name: `Svenska` },
""", """      { code: `de`, name: `Deutsch` },
      { code: `en`, name: `English` },
      { code: `es`, name: `Español` },
      { code: `fr`, name: `Français` },
      { code: `it`, name: `Italiano` },
      { code: `pt`, name: `Português` },
      { code: `fi`, name: `Suomi` },
      { code: `sv`, name: `Svenska` },
      { code: `tr`, name: `Türkçe` },
      { code: `ru`, name: `Русский` },
      { code: `ar`, name: `العربية` },
      { code: `zh`, name: `中文` },
      { code: `ja`, name: `日本語` },
      { code: `ko`, name: `한국어` },
""")

# ---------------------------------------------------------------- hoş geldin ödülü
p("r52-gift", """  function __CoinChip({ onOpen: e }) {
    let t = __useCredits(),""", r"""  // 52: hoş geldin ödülü. __giftHold: elmaslar üst çubuğa varana kadar göstergede duran sayı
  var __GIFT = 12,
    __giftHold = null;
  function __giftGet() {
    try {
      return localStorage.getItem(`adorn:gift`);
    } catch {
      return null;
    }
  }
  function __giftSet(e) {
    try {
      localStorage.setItem(`adorn:gift`, e);
    } catch {}
  }
  // Yalnızca kurulumu yeni bitiren kişi için; alınmış ödül yeniden açılmaz
  function __giftNew() {
    __giftGet() === null && __giftSet(`1`);
  }
  function __giftClaim() {
    let e = __giftGet();
    if (e !== `1` && e !== `0`) return !1;
    __giftSet(`2`);
    let t = __crGet();
    return __crSave({ ...t, bal: t.bal + __GIFT, bn: (t.bn || 0) + __GIFT }), !0;
  }
  // Her elmas bir öncekinden bölünür: [x, y, hangisinden, ne zaman (ms)]. On ikisi birlikte bir elmas biçimi verir.
  var __GEMS = [
    [-0.5, 0, 0, 0],
    [0.5, 0, 0, 520],
    [0, -1, 0, 1020],
    [0, 1, 1, 1140],
    [-1.5, 0, 0, 1600],
    [1.5, 0, 1, 1700],
    [-1, -1, 2, 1800],
    [1, 1, 3, 1900],
    [1, -1, 2, 2300],
    [-1, 1, 3, 2390],
    [0, -2, 2, 2480],
    [0, 2, 3, 2570],
  ];
  function __Gift({ onClose: e }) {
    let [t, n] = (0, y.useState)(`ask`),
      [r, i] = (0, y.useState)(0),
      a = (0, y.useRef)(__crGet().bal),
      o = (0, y.useRef)(null),
      s = (0, y.useRef)([]),
      c = (0, y.useRef)(`ask`),
      l = (e, t) => s.current.push(window.setTimeout(e, t)),
      u = () => {
        // Ödül kaybolmaz: kredi panelinde bekler
        c.current === `ask` && (__giftSet(`0`), e());
      },
      d = () => {
        (__giftHold = null), __crL.forEach((e) => e()), e();
      },
      f = () => {
        // Elmaslar üst çubuktaki göstergeye uçar, her varışta gösterge bir artar
        let e = document.querySelector(`.coin-chip .adorn-coin`)?.getBoundingClientRect(),
          t = [...(o.current?.querySelectorAll(`.gift-gem`) || [])];
        if (!e || !e.width || !t.length || !t[0].animate) return d();
        n(`fly`),
          t.forEach((t, n) => {
            let r = t.getBoundingClientRect(),
              i = getComputedStyle(t).transform,
              s = e.left + e.width / 2 - r.left - r.width / 2,
              c = e.top + e.height / 2 - r.top - r.height / 2,
              u = i === `none` ? `` : i,
              d = Math.max(0.2, e.width / r.width),
              f = n * 55;
            t.animate(
              [
                { transform: `translate(0px,0px) scale(1) ${u}`, opacity: 1 },
                { transform: `translate(${s * 0.25 - c * 0.12}px,${c * 0.45}px) scale(${(1 + d) / 2}) ${u}`, opacity: 1, offset: 0.5 },
                { transform: `translate(${s}px,${c}px) scale(${d}) ${u}`, opacity: 1, offset: 0.94 },
                { transform: `translate(${s}px,${c}px) scale(${d}) ${u}`, opacity: 0 },
              ],
              { duration: 620, delay: f, easing: `cubic-bezier(.5,0,.3,1)`, fill: `both` },
            ),
              l(() => {
                (__giftHold = a.current + n + 1), __crL.forEach((e) => e()), window.dispatchEvent(new CustomEvent(`adorn:landed`));
              }, f + 590);
          }),
          l(() => {
            to(`success`), d();
          }, 620 + 55 * t.length);
      },
      p = () => {
        if (c.current !== `ask`) return;
        c.current = `go`;
        a.current = __crGet().bal;
        __giftHold = a.current;
        if (!__giftClaim()) return d();
        n(`go`);
        if (window.matchMedia?.(`(prefers-reduced-motion: reduce)`)?.matches) {
          i(__GEMS.length), to(`success`), l(d, 2200);
          return;
        }
        __GEMS.forEach((e, t) =>
          l(() => {
            i(t + 1), to(t === __GEMS.length - 1 ? `success` : `tap`);
          }, 160 + e[3]),
        );
        // Sayı son değerinde bir an durur
        l(f, 160 + 2570 + 1250);
      };
    (0, y.useEffect)(() => {
      let e = document.activeElement,
        t = (e) => {
          if (e.key === `Escape`) e.stopPropagation(), u();
          else if (e.key === `Tab`) {
            let t = [...(o.current?.querySelectorAll(`button`) || [])];
            e.preventDefault();
            t.length && t[(t.indexOf(document.activeElement) + (e.shiftKey ? t.length - 1 : 1)) % t.length].focus();
          }
        };
      document.addEventListener(`keydown`, t, !0), o.current?.focus({ preventScroll: !0 });
      return () => {
        document.removeEventListener(`keydown`, t, !0),
          s.current.forEach((e) => window.clearTimeout(e)),
          (__giftHold = null),
          e?.focus?.({ preventScroll: !0 });
      };
    }, []);
    let m = a.current + r,
      h = r === __GEMS.length;
    return rt.createPortal(
      (0, R.jsxs)(`div`, {
        ref: o,
        tabIndex: -1,
        className: `gift is-${t} ${h ? `is-full` : ``}`,
        role: `dialog`,
        "aria-modal": `true`,
        "aria-labelledby": `gift-title`,
        children: [
          (0, R.jsx)(`div`, { className: `gift-bg`, onClick: u }),
          (0, R.jsxs)(`div`, {
            className: `gift-stage`,
            "aria-hidden": `true`,
            children: [
              (0, R.jsx)(`span`, { className: `gift-glow`, style: { "--p": r / __GEMS.length } }),
              h && t === `go` && (0, R.jsx)(`span`, { className: `gift-ring` }),
              __GEMS.slice(0, Math.max(1, r)).map((e, t) =>
                (0, R.jsx)(
                  `span`,
                  {
                    className: `gift-gem ${t ? `` : `is-first`}`,
                    style: { "--x": e[0], "--y": e[1], "--px": __GEMS[e[2]][0], "--py": __GEMS[e[2]][1], "--i": t },
                    children: (0, R.jsx)(__Coin, { size: 50 }),
                  },
                  t,
                ),
              ),
            ],
          }),
          (0, R.jsxs)(`div`, {
            className: `gift-body`,
            children: [
              (0, R.jsxs)(`p`, {
                className: `gift-count`,
                "aria-hidden": `true`,
                children: [
                  (0, R.jsx)(`strong`, { children: m }, m),
                  (0, R.jsx)(`span`, { children: I(`Credits`) }),
                ],
              }),
              (0, R.jsx)(`h2`, {
                id: `gift-title`,
                children: t === `ask` ? I(`Claim your welcome gift`) : I(`Welcome!`),
              }),
              (0, R.jsx)(`p`, {
                className: `gift-sub`,
                role: `status`,
                children:
                  t === `ask`
                    ? I(`{n} more credits, on us.`, { n: __GIFT })
                    : h
                      ? I(`You now have {n} credits.`, { n: m })
                      : ` `,
              }),
              (0, R.jsxs)(`div`, {
                className: `gift-actions`,
                "aria-hidden": t === `ask` ? void 0 : `true`,
                children: [
                  (0, R.jsx)(q, { onClick: p, disabled: t !== `ask`, children: I(`Claim my gift`) }),
                  (0, R.jsx)(q, { variant: `ghost`, onClick: u, disabled: t !== `ask`, children: I(`Maybe later`) }),
                ],
              }),
            ],
          }),
        ],
      }),
      document.body,
    );
  }
  function __CoinChip({ onOpen: e }) {
    let t = __useCredits(),
      __lr = (0, y.useRef)(null),""")
p("r52-chip-land", """      }, []),
      (0, R.jsxs)(`button`, {
        type: `button`,
        className: `coin-chip ${n ? `is-spending` : ``}`,""", """      }, []),
      (0, y.useEffect)(() => {
        // 52: elmas göstergeye varınca küçük bir sekme
        let e = () =>
          __lr.current?.animate?.([{ transform: `scale(1)` }, { transform: `scale(1.12)` }, { transform: `scale(1)` }], {
            duration: 220,
            easing: `ease-out`,
          });
        return window.addEventListener(`adorn:landed`, e), () => window.removeEventListener(`adorn:landed`, e);
      }, []),
      (0, R.jsxs)(`button`, {
        ref: __lr,
        type: `button`,
        className: `coin-chip ${n ? `is-spending` : ``}`,""")
p("r52-chip-n", """            children: __adornPremium ? `∞` : t.bal,
          }),
          n &&""", """            children: __adornPremium ? `∞` : (__giftHold ?? t.bal),
          }),
          n &&""")

# Sonraya bırakılan ödül kredi panelinin ilk satırında bekler
p("r52-row", """      b = [
        {
          id: `ad`,
          title: I(`Watch a short ad`),""", """      b = [
        ...(__giftGet() === `0` || __giftGet() === `1`
          ? [
              {
                id: `gift`,
                title: I(`Welcome gift`),
                sub: I(`Just once`),
                amt: __GIFT,
                cap: 1,
                claimed: !1,
                ok: !0,
                act: () => {
                  r(), window.dispatchEvent(new CustomEvent(`adorn:gift`));
                },
                btn: I(`Claim`),
              },
            ]
          : []),
        {
          id: `ad`,
          title: I(`Watch a short ad`),""")

# Ne zaman: karşılama kartı ve açık paneller kapandıktan sonra, tanıtım turundan önce
p("r52-state", """      [__crOpen, __cro] = (0, y.useState)(null),
      [__askAi""", """      [__crOpen, __cro] = (0, y.useState)(null),
      [__giftOn, __gift] = (0, y.useState)(!1),
      [__askAi""")
p("r52-when", """    (0, y.useEffect)(() => {
      if (
        __tourOn ||
        je ||""", """    (0, y.useEffect)(() => {
      let e = () => __gift(!0);
      return window.addEventListener(`adorn:gift`, e), () => window.removeEventListener(`adorn:gift`, e);
    }, []);
    (0, y.useEffect)(() => {
      if (
        __giftOn ||
        __tourOn ||
        je ||
        __wlOpen ||
        z ||
        k ||
        __fsOpen ||
        __crOpen ||
        __askAi ||
        __delOpen ||
        __shOpen ||
        __clrOpen ||
        __typing ||
        __adornPremium ||
        __giftGet() !== `1`
      )
        return;
      let e = window.setTimeout(() => {
        document.activeElement?.closest?.(`.composer`) || __gift(!0);
      }, 520);
      return () => window.clearTimeout(e);
    }, [__giftOn, __tourOn, je, __wlOpen, z, k, __fsOpen, __crOpen, __askAi, __delOpen, __shOpen, __clrOpen, __typing]);
    (0, y.useEffect)(() => {
      if (
        __giftOn ||
        __tourOn ||
        je ||""")
p("r52-tourdeps", """    }, [__tourOn, je, __wlOpen, z, k, __fsOpen, __crOpen, __askAi, __delOpen, __shOpen, __clrOpen, __typing, __chatted]);""", """    }, [__giftOn, __tourOn, je, __wlOpen, z, k, __fsOpen, __crOpen, __askAi, __delOpen, __shOpen, __clrOpen, __typing, __chatted]);""")
p("r52-new1", """        Me(!1),
        __wl(!0),
        Lu(),""", """        Me(!1),
        __giftNew(),
        __wl(!0),
        Lu(),""")
p("r52-new2", """                    Me(!1), Lu(), __wl(!0);""", """                    Me(!1), Lu(), __giftNew(), __wl(!0);""")
p("r52-mount", """              __crOpen &&
                (0, R.jsx)(__Credits, {""", """              __giftOn && !__adornPremium && (0, R.jsx)(__Gift, { onClose: () => __gift(!1) }),
              __crOpen &&
                (0, R.jsx)(__Credits, {""")
