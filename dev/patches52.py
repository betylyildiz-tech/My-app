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
  // Elmaslar boşlukta birden belirir, sonra düşüp üst üste yığılır:
  // [yığındaki x, y, eğim, belirdiği x, y, ne zaman (ms)]. Yığın alttan yukarı kurulur.
  var __GEMS = [
      [-4, 88, 6, -20, -70, 0],
      [-46, 92, -34, -112, -30, 190],
      [42, 90, 28, 104, -58, 370],
      [-82, 100, -66, -66, -104, 540],
      [80, 99, 62, 60, -112, 700],
      [-26, 62, -16, -132, -84, 850],
      [22, 60, 18, 128, -14, 990],
      [-58, 66, -44, -84, 4, 1120],
      [57, 64, 42, 22, -28, 1240],
      [-4, 34, -5, 84, -92, 1350],
      [31, 32, 25, -44, -36, 1450],
      [-32, 34, -24, 4, -116, 1540],
    ],
    __GEM_LAND = 520;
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
          // Yığın üstten başlayarak dağılır
          t.reverse().forEach((t, n) => {
            let r = t.getBoundingClientRect(),
              i = new DOMMatrix(getComputedStyle(t).transform),
              s = e.left + e.width / 2 - r.left - r.width / 2,
              c = e.top + e.height / 2 - r.top - r.height / 2,
              // Kayma ekran yönünde, küçülme elmasın kendi merkezinde
              u = (e, t, n) => `matrix(${i.a},${i.b},${i.c},${i.d},${i.e + e},${i.f + t}) scale(${n})`,
              d = Math.max(0.2, e.width / t.offsetWidth),
              f = n * 55;
            t.animate(
              [
                { transform: u(0, 0, 1), opacity: 1 },
                { transform: u(s * 0.25 - c * 0.12, c * 0.45, (1 + d) / 2), opacity: 1, offset: 0.5 },
                { transform: u(s, c, d), opacity: 1, offset: 0.94 },
                { transform: u(s, c, d), opacity: 0 },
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
          }, 260 + e[5] + __GEM_LAND),
        );
        // Sayı son değerinde bir an durur
        l(f, 260 + 1540 + __GEM_LAND + 1300);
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
              t !== `fly` && (0, R.jsx)(`span`, { className: `gift-big`, children: (0, R.jsx)(__Coin, { size: 136 }) }),
              t !== `ask` &&
                __GEMS.map((e, t) =>
                  (0, R.jsx)(
                    `span`,
                    {
                      className: `gift-gem`,
                      style: {
                        "--x": e[0],
                        "--y": e[1],
                        "--r": `${e[2]}deg`,
                        "--px": e[3],
                        "--py": e[4],
                        animationDelay: `${260 + e[5]}ms`,
                      },
                      children: (0, R.jsx)(__Coin, { size: 58 }),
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
