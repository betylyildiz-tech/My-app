# 55. tur: durum çubuğunun rengi (theme-color) açık ekranın en üst rengini izler (bkz. round55.css).
# patches.py sonundan exec ile çalışır.
p("r55-durum", """  var __thMetaT = 0;""", """  var __thMetaT = 0;
  // Safari 26 rengi sayfadan kendisi okur; eski Safari ve ana ekrana eklenen uygulama theme-color'a bakar.
  function __durumRenk() {
    let e = (e) => {
        let [t, n, r, i = 1] = (e.match(/[\\d.]+/g) ?? []).map(Number);
        return /^rgb/.test(e) ? [t, n, r, i] : null;
      },
      // --durum doğrudan okunur: gövdenin rengi geçiş sürerken ara değerde olabilir
      t = getComputedStyle(document.documentElement).getPropertyValue(`--durum`).trim().match(/^#(..)(..)(..)$/);
    t && (t = [...t.slice(1).map((e) => parseInt(e, 16)), 1]);
    if (!t) return;
    // Karartma katmanı açıkken çubuk da aynı oranda koyulaşır
    for (let n of document.querySelectorAll(`[class*="overlay"], [data-vaul-overlay]`)) {
      let r = getComputedStyle(n);
      if (r.position !== `fixed` || r.pointerEvents === `none` || n.getBoundingClientRect().top > 0) continue;
      let i = e(r.backgroundColor);
      i && (t = t.map((e, t) => (t < 3 ? Math.round(e * (1 - i[3]) + i[t] * i[3]) : 1)));
    }
    let n = `rgb(${t.slice(0, 3).join(`, `)})`;
    document.querySelectorAll(`meta[name="theme-color"]`).forEach((e) => {
      e.content !== n && (e.content = n);
    });
  }
  {
    let e = 0,
      t = () => {
        e ||= window.setTimeout(() => {
          (e = 0), __durumRenk(), window.setTimeout(__durumRenk, 420);
        }, 120);
      };
    new MutationObserver(t).observe(document.documentElement, { subtree: !0, childList: !0, attributes: !0, attributeFilter: [`data-theme`, `data-state`] });
  }""")

p("r55-tema", """          let t = __thColor();
          t &&
            document.querySelectorAll(`meta[name="theme-color"]`).forEach((e) => {
              e.content = t;
            });
        }, 600));""", """          __durumRenk();
        }, 600));""")

# Safari çubuğun rengini, en üstteki sabit katman değişmedikçe yeniden okumuyor (simülatörde görüldü).
# Bu yüzden Premium'a girince, kredilere dönünce ve pencere kapanınca en üste o ekranın renginde yeni bir ince katman gelir.
p("r55-premium-iz", """      [o, s] = (0, y.useState)(t),
      [c, l] = (0, y.useState)(15),""", """      [o, s] = (0, y.useState)(t),
      __plan = (0, y.useRef)(!1),
      [c, l] = (0, y.useState)(15),""")
p("r55-premium-kapat", """      [__invNote, __setInvNote] = (0, y.useState)(null),""", """      __kapat = (0, y.useEffect)(
        () => () => {
          if (!__plan.current) return;
          let e = document.createElement(`i`);
          (e.className = `durum-serit is-sayfa`), e.setAttribute(`aria-hidden`, `true`), document.body.append(e);
          window.setTimeout(() => e.remove(), 1200);
        },
        [],
      ),
      [__invNote, __setInvNote] = (0, y.useState)(null),""")
p("r55-premium", """        className: `credits-sheet`,
        children: [
          (0, R.jsxs)(`div`, {""", """        className: `credits-sheet`,
        children: [
          (o === `premium` && (__plan.current = !0), __plan.current) &&
            (0, R.jsx)(`i`, { className: `durum-serit ${o === `premium` ? `is-plan` : `is-kredi`}`, "aria-hidden": !0 }, o),
          (0, R.jsxs)(`div`, {""")
