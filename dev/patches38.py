# Otuz sekizinci tur: seri sayfasında adımlar ne yapılacağını söyler.
# - Sabah ve gece ritüelleri başlık yerine içerikleriyle yazılır ("Temizle, nemlendir, SPF ile bitir");
#   günün dersi kendi başlığıyla kalır. Sondaki nokta atılır.
# - Sorusu olan adımın (günün dersi) sağında küçük bir "i" düğmesi: dokununca o soruyu kullanıcının dilinde Adorn'a sorar.
# Geri almak için patches.py'deki patches38 exec satırı ve build.sh içindeki round38.css çıkarılıp yeniden derlenir.

p("r38-task", """                {
                  children: (0, R.jsx)(`button`, {
                    type: `button`,
                    className: `stkp-task ${o.includes(e.id) ? `is-going` : ``}`,
                    "aria-label": `${I(`Complete`)} ${I(e.title)}`,
                    disabled: o.includes(e.id),
                    onClick: () => p(e.id),
                    onAnimationEnd: (t) => {
                      t.animationName === `stkp-rise` && c((t) => new Set(t).add(e.id));
                    },
                    children: I(e.title),
                  }),
                },""", """                {
                  className: e.ask ? `has-ask` : ``,
                  children: [
                    (0, R.jsx)(`button`, {
                      type: `button`,
                      className: `stkp-task ${o.includes(e.id) ? `is-going` : ``}`,
                      "aria-label": `${I(`Complete`)} ${__stepText(e)}`,
                      disabled: o.includes(e.id),
                      onClick: () => p(e.id),
                      onAnimationEnd: (t) => {
                        t.animationName === `stkp-rise` && c((t) => new Set(t).add(e.id));
                      },
                      children: __stepText(e),
                    }),
                    e.ask &&
                      !o.includes(e.id) &&
                      (0, R.jsx)(`button`, {
                        type: `button`,
                        className: `stkp-info`,
                        "aria-label": I(`Ask Adorn`),
                        title: I(`Ask Adorn`),
                        onClick: () => __ask && __ask(I(e.ask)),
                        children: (0, R.jsxs)(`svg`, {
                          viewBox: `0 0 24 24`,
                          "aria-hidden": `true`,
                          children: [
                            (0, R.jsx)(`circle`, { cx: 12, cy: 12, r: 9.25 }),
                            (0, R.jsx)(`path`, { d: `M12 11v5.5` }),
                            (0, R.jsx)(`circle`, { cx: 12, cy: 7.75, r: 0.6, className: `dot` }),
                          ],
                        }),
                      }),
                  ],
                },""")

p("r38-steptext", """  function __StreakPage({ onAsk: __ask }) {""", """  // 38: adım metni: ritüellerde içerik (ne yapılacağı), derste başlık; sondaki nokta atılır
  function __stepText(e) {
    return I(e.kind === `lesson` || !e.detail ? e.title : e.detail).replace(/[.。]$/, ``);
  }
  function __StreakPage({ onAsk: __ask }) {""")
