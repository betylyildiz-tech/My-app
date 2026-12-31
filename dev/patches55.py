# 55. tur: durum çubuğunun rengi (theme-color) açık ekranın en üst rengini izler (bkz. round55.css).
# patches.py sonundan exec ile çalışır.
p("r55-durum", """  var __thMetaT = 0;""", """  var __thMetaT = 0;
  // Safari 26 rengi sayfadan kendisi okur; eski Safari ve ana ekrana eklenen uygulama theme-color'a bakar.
  function __durumRenk() {
    let e = (e) => {
        let [t, n, r, i = 1] = (e.match(/[\\d.]+/g) ?? []).map(Number);
        return /^rgb/.test(e) ? [t, n, r, i] : null;
      },
      t = e(getComputedStyle(document.body).backgroundColor);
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
