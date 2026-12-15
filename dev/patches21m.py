# 21. tur (m) — dördüncü test turunda kalan küçük sorunlar. patches.py içinden exec ile çalışır.

# ---------------------------------------------------------------- tepsi: gizle etiketi yer kaplar, komşu etiketle çakışmaz
# Etiketin gerçek genişliği ölçülür (--hlw); öğeler bu kadar sola kayar. Uzun dillerde (de, ru, pt) çakışma
# ve ekran dışına taşma olmaz. "Close" sohbeti kapatır gibi okunuyordu: yalnızca tepsiyi gizlediği için "Hide".
p("21m-tepsi-olcum", """    (0, y.useEffect)(() => {
      n.current && i(n.current.scrollWidth + gf);
    }, [e.length]),""",
"""    (0, y.useEffect)(() => {
      n.current && i(n.current.scrollWidth + gf);
    }, [e.length]),
      // 21m: gizle etiketinin genişliği ölçülür; CSS öğeleri bu kadar uzağa yerleştirir.
      (0, y.useLayoutEffect)(() => {
        let e = n.current?.closest(`.header-tray`),
          t = e?.querySelector(`.tray-handle-label`);
        t && e.style.setProperty(`--hlw`, `${Math.ceil(t.getBoundingClientRect().width)}px`);
        n.current && i(n.current.scrollWidth + gf);
      }, [a, l]),""")
p("21m-tepsi-gizle", """children: I(`Close`) }),
          ],
        }),
      ],
    });
  }""",
"""children: I(`Hide`) }),
          ],
        }),
      ],
    });
  }""")

# ---------------------------------------------------------------- tur: kart dışı dokunuş yalnızca yazı alanına geçer
# 20l'de dış dokunuş turu kapatıp alttaki öğeye geçiyordu; Quick start kartına denk gelince istemeden soru
# gönderiliyordu. Artık yalnızca yazı alanının kendisine (düğmelerine değil) dokunuş geçer; başka her yerde
# dokunuş turu kapatır ve ardından gelen tıklama yutulur.
p("21m-tur-dis-dokunus", """      let t = (t) => {
          t.target instanceof Element && !t.target.closest(`.tour-card`) && e();
        },""",
"""      let t = (t) => {
          if (!(t.target instanceof Element) || t.target.closest(`.tour-card`)) return;
          let n = t.target.closest(`.composer`) && !t.target.closest(`button, a, label, [role=button], input[type=file]`);
          if (!n) {
            // Bu dokunuşun tıklaması alttaki öğeye ulaşmasın (bir sonraki dokunuşa kadar, en çok 1 sn).
            let r = (e) => {
                e.stopPropagation(), e.preventDefault(), a();
              },
              i = () => window.setTimeout(a, 0),
              o = window.setTimeout(() => a(), 1000),
              a = () => {
                window.clearTimeout(o),
                  window.removeEventListener(`click`, r, !0),
                  window.removeEventListener(`pointerdown`, i, !0);
              };
            t.pointerType !== `mouse` && t.preventDefault(),
              window.addEventListener(`click`, r, !0),
              window.setTimeout(() => window.addEventListener(`pointerdown`, i, !0), 0);
          }
          e();
        },""")

# ---------------------------------------------------------------- tur: açılmadan önceki 1,4 sn'de yazılan kaybolmaz
# Karşılama kapanınca odak menü düğmesinde kalıyordu; o arada basılan harfler kayboluyor, boşluk menüyü açıyordu.
# Bekleme sırasında basılan ilk harf yazı alanına yönlenir; kullanıcı yazmaya başladığı için tur açılmaz.
p("21m-tur-bekleme-yazma", """      let t = window.setTimeout(() => {
        // Kullanıcı yazma alanına odaklandıysa turu araya sokma
        document.activeElement?.closest?.(`.composer`) || __tour(!0);
      }, 1400);
      return () => window.clearTimeout(t);""",
"""      let t = window.setTimeout(() => {
          // Kullanıcı yazma alanına odaklandıysa turu araya sokma
          document.activeElement?.closest?.(`.composer`) || __tour(!0);
        }, 1400),
        n = (e) => {
          if (e.defaultPrevented || e.ctrlKey || e.metaKey || e.altKey || e.isComposing || e.key.length !== 1) return;
          if (document.activeElement?.matches?.(`input, textarea, select, [contenteditable=true]`)) return;
          let t = document.querySelector(`.composer textarea`);
          t && !t.disabled && t.focus({ preventScroll: !0 });
        };
      window.addEventListener(`keydown`, n, !0);
      return () => {
        window.clearTimeout(t), window.removeEventListener(`keydown`, n, !0);
      };""")

# ---------------------------------------------------------------- örnek cevap: açılış cümlesi soruya uyar
# - "Good question." yalnızca soru işaretiyle biten isteklerde.
# - Ürün türü sorulduysa (far, göz kalemi, ruj…) rutin adı yerine doğrudan o türe dönük açılış;
#   "Let's make a little space for you" yalnızca rutin/genel isteklerde kalır.
# - Göz çevresi kırışıklığı, ton uyumu (fotoğraflı fondöten sorusu dahil), sabah + akşam ve sakal için kendi açılışı.
p("21m-acilis-havuz", """  function __opPick(e) {
    let t = __hash(e) % __ops.length;
    return t === __opLast && (t = (t + 1) % __ops.length), (__opLast = t), __ops[t];
  }""",
"""  function __opPick(e, q) {
    let s = q ? __ops : __ops.filter((e) => !e.startsWith(`Good question`)),
      t = __hash(e) % s.length;
    return s[t] === __ops[__opLast] && (t = (t + 1) % s.length), (__opLast = __ops.indexOf(s[t])), s[t];
  }
  var __kwBeard = /beard|stubble|moustache|mustache|sakal|bıyık|\\bbart|barba|barbe|бород|усы|лицевые волосы|لحية|لحيت|胡子|胡须|ひげ|髭|수염|\\bparta|skägg/,
    __kwAM = /morning|\\bam\\b|sabah|morgen|mañana|matin|mattin|manhã|утр|صباح|早上|早晨|朝|아침|aamu|morgon/,
    __kwPM = /evening|night|\\bpm\\b|akşam|gece|abend|nacht|noche|soir|sera|notte|noite|вечер|ноч|مساء|ليل|晚上|夜|저녁|밤|ilta|kväll/,
    __kwShade = /\\bshade|\\bmatch|undertone|renk ton|\\btonum|\\btonu|uyar mı|farbton|nuance|\\btono\\b|teinte|tonalità|оттен|درجة|色号|色味|호수|sävy|nyans/,
    __kwUnderQ = /undertone|alt ton|unterton|subtono|subtom|sous-ton|sottotono|подтон|اللون الأساسي|底调|底色|冷暖|アンダートーン|언더톤|pohjasävy|underton/,
    // Sakal: sakal altı cilt, yağ, tarama, tahriş.
    __tipBeard = `Wash your beard and the skin underneath with a gentle cleanser, then massage a few drops of beard oil into the skin while it is still slightly damp. Comb it through every day to spread the oil and lift ingrown hairs. If the skin gets red or itchy, trim instead of shaving close and skip alcohol-heavy aftershaves.`,
    __tipBeardOily = `With oily skin, choose a light, non-comedogenic oil such as jojoba or squalane, or a light gel instead of a heavy balm, and wash the beard area morning and evening.`,
    __moreBeard = `Once a week, trim to keep the shape and gently exfoliate the skin around the beard to prevent ingrown hairs. Patch test a new beard oil on your jaw for a day or two first.`,
    // Ruj rengi: profildeki alt ton.
    __lipUnder = {
      Warm: `With your warm undertone, coral, terracotta, brick and warm red are the easiest lipstick shades.`,
      Cool: `With your cool undertone, berry, plum, rose and blue-red are the easiest lipstick shades.`,
      Neutral: `With your neutral undertone, most shades work; dusty rose, mauve and a true red are especially easy.`,
      Olive: `With your olive undertone, terracotta, rosy brown, warm berry and brick red suit you best; very pale or cool pinks can look grey.`,
    };
  function __opening(a, e, o, c, k) {
    let q = /[?？؟]\\s*$/.test(a);
    if (__kwBeard.test(e)) return I(`For beard care, look after the skin underneath as well as the hair.`);
    if ((o.id === `morning-skincare` || o.id === `evening-removal`) && __kwAM.test(e) && __kwPM.test(e))
      return I(`Here's a simple plan for both: {morning} to start the day, and {evening} at night.`, {
        morning: __lc(I(Hc[0].title)),
        evening: __lc(I(Hc[4].title)),
      });
    let s = [`Foundation`, `Concealer`, `Tinted moisturizer`, `Setting powder`];
    if (__kwShade.test(e) && !__kwUnderQ.test(e) && (k.some((e) => s.includes(e)) || (!k.length && Jc(o).includes(`Makeup`))))
      return I(`Let's check your shade match.`);
    if (k.length) {
      let t = k.includes(`Eye cream`) ? `Eye cream` : k[0];
      if (t === `Eye cream` && __kwFine.test(e))
        return I(`For fine lines around the eyes, a gentle eye cream and daily SPF are the best place to start.`);
      return I(q ? `Good question. Let's find the right {kind} for you.` : `Let's find the right {kind} for you.`, {
        kind: __lc(I(t)),
      });
    }
    return I(__opPick(e, q), { title: __lc(I(o.title)), time: __min(c) }).replace(/([^.])\\.\\.(?!\\.)/g, `$1.`);
  }""")
p("21m-acilis-kullan", """            : I(__opPick(__lo), { title: __lc(I(o.title)), time: __min(c) }).replace(/([^.])\\.\\.(?!\\.)/g, `$1.`),""",
"""            : __opening(a, __lo, o, c, __ak),""")

# ---------------------------------------------------------------- "ne almalıyım": çantadaki tüm türler sayılır
# İlk üç tür sayılıyordu (dördüncü tür, ör. serum, eksik görünüyordu). En çok altı tür adıyla; fazlası "N more".
p("21m-canta-giris", """    let t = [...new Set(e.map((e) => e.kind).filter(Boolean))].slice(0, 3).map((e) => __lc(I(e)));""",
"""    let t = [...new Set(e.map((e) => e.kind).filter(Boolean))].map((e) => __lc(I(e)));
    t.length > 6 && (t = [...t.slice(0, 5), I(`{n} more`, { n: t.length - 5 })]);""")

# ---------------------------------------------------------------- ruj + alt ton, sakal ipuçları
p("21m-ipucu-ruj-sakal", """      __vit && __tp.unshift(I(__tipVit));
      __edg && t && __tp.unshift(I(__tipEdges));""",
"""      __vit && __tp.unshift(I(__tipVit));
      __edg && t && __tp.unshift(I(__tipEdges));
      // 21m: ruj / dudak rengi sorusunda profildeki alt ton renk ailesine uygulanır.
      {
        let e = String(n.Undertone ?? ``).trim();
        (__ak.includes(`Lipstick`) || __ak.includes(`Lip gloss`)) &&
          (__lipUnder[e]
            ? __tp.unshift(I(__lipUnder[e]))
            : __kwUnderQ.test(__lo) && __tp.push(I(`Not sure of your undertone? The short test in your profile can tell you.`)));
      }
      // 21m: sakal sorusu: sakal altı cilt, yağ, tarama, tahriş.
      __kwBeard.test(__lo) &&
        (__tp.unshift(I(__tipBeard)),
        (/Oily|Combination/.test(String(n[`Skin type`] ?? ``)) || __inf === `Oily` || /oily|greasy|yağlı|fettig|grasa|grasse|grassa|oleosa|жирн|دهني|油|脂性|오일리|지성|rasvai|fet/.test(__lo)) &&
          __tp.splice(1, 0, I(__tipBeardOily)));""")
p("21m-govde-sakal", """          r = __b
            ? [__whyBuy]
            : __vit""",
"""          r = __b
            ? [__whyBuy]
            : __kwBeard.test(__lo)
              ? [__moreBeard]
              : __vit""")
