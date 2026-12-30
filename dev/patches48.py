# Kırk sekizinci tur (CSS: round48.css): 30 günlük seriler, mavi alevli kutlama ve "Serilerin" koleksiyonu.
# - Aralıksız her 30 gün bir seridir. Biten seri `adorn:streak` içindeki `fin` listesine yazılır:
#   { start, end, done, total, his } (his: 0 işe yaradı, 1 neredeyse, 2 başka bir yöntem gerekli).
# - Görevlerin altında hedef, ilerleme çubuğu ve kalan gün. 30. günün son görevi bitince alev büyüyüp
#   ekranı maviyle doldurur, tebrik eder ve sorar; cevaptan sonra neyi öğrendiğimizi söyler, alev
#   sayfanın altındaki koleksiyona uçar. 30. gün kaçırılırsa ya da soru ertelenirse kartta düğme bekler.
# - Karşılık cümleleri yalnızca bilinen veriye (hangi adım daha çok yapıldı) dayanır.
# - Gün geçmişi 400 yerine 3700 gün tutulur; yoksa uzun serilerde 30 günlük bölümler kayardı.
# Geri almak için patches.py'deki patches48 exec satırı ve build.sh içindeki round48.css
# çıkarılıp yeniden derlenir.

p("r48-days", """.sort().slice(-400)),""", """.sort().slice(-3700)),""")

# Yıldızların uçları yuvarlak
p("r48-spark", """d: `M0 -7C.9 -1.9 1.9 -.9 7 0C1.9 .9 .9 1.9 0 7C-.9 1.9 -1.9 .9 -7 0C-1.9 -.9 -.9 -1.9 0 -7Z`,""", """d: `M-1.54 -5.46A1.54 1.54 0 0 1 1.54 -5.46Q2.17 -2.17 5.46 -1.54A1.54 1.54 0 0 1 5.46 1.54Q2.17 2.17 1.54 5.46A1.54 1.54 0 0 1 -1.54 5.46Q-2.17 2.17 -5.46 1.54A1.54 1.54 0 0 1 -5.46 -1.54Q-2.17 -2.17 -1.54 -5.46Z`,""")

p("r48-lib", """  function __StreakPage({ onAsk: __ask }) {""", r"""  // 48: biten son 30 günlük bölüm (en çok 30 gün önce bitmiş, henüz değerlendirilmemiş)
  function __serPending(e, t) {
    let n = [...new Set(e.days)].sort(),
      r = ru(),
      i = null;
    for (let e = 0; e < n.length; ) {
      let t = 1;
      for (; e + t < n.length && n[e + t] === iu(n[e], t); ) t++;
      let r = Math.floor(t / 30);
      r && (i = iu(n[e], (r - 1) * 30)), (e += t);
    }
    if (!i) return null;
    let a = iu(i, 29);
    if (a < iu(r, -30) || (a === r && !t) || (e.fin || []).some((e) => e.start === i)) return null;
    return { start: i, end: a };
  }
  function __serStats(e, t) {
    let n = { done: 0, total: 0, morning: 0, night: 0 };
    for (let r = 0; r < 30; r++) {
      let i = iu(t, r),
        a = e.done[i] || [],
        o = Math.max(a.length, (e.tot || {})[i] || 3);
      (n.done += a.length), (n.total += o);
      a.includes(`morning`) && n.morning++, a.includes(`night`) && n.night++;
    }
    return n;
  }
  function __serPct(e) {
    return e.total ? Math.round((e.done / e.total) * 100) : 0;
  }
  function __serTitle(e) {
    return I([`Your skin is calmer`, `Your skin is getting calmer`, `We got to know your skin`][e] || `Your skin is calmer`);
  }
  // Cevaptan ne öğrendik: yalnızca gerçekten bilinen, yani hangi adımın daha düzenli yapıldığı
  function __serLearned(e, t) {
    if (e === 2)
      return I(`These steps weren’t right for you. Your 30 days weren’t wasted, we’ll use what we learned to find your way.`);
    let n = __serPct(t) < 34 || t.morning === t.night ? 0 : t.morning > t.night ? 1 : 2;
    return I(
      e === 0
        ? [
            `Now we know these steps suit you. Let’s keep going.`,
            `Your morning ritual was your steadiest step. Let’s keep it going.`,
            `Your night ritual was your steadiest step. Let’s keep it going.`,
          ][n]
        : [
            `You’re on the right track. A little more time can make the difference.`,
            `You kept up your morning ritual best. Let’s give your nights a little more time.`,
            `You kept up your night ritual best. Let’s give your mornings a little more time.`,
          ][n],
    );
  }
  function __serStill() {
    try {
      return window.matchMedia(`(prefers-reduced-motion: reduce)`).matches;
    } catch {
      return !1;
    }
  }
  // Titreşim dizisi: [titre, bekle, titre, ...]. iPhone'da her "titre" tek bir dokunuş olur.
  function __serBuzz(e) {
    if (__serStill()) return;
    try {
      if (typeof navigator.vibrate == `function`) {
        navigator.vibrate(e);
        return;
      }
      let t = 0;
      e.forEach((e, n) => {
        n % 2 == 0 && window.setTimeout(eo, t), (t += e);
      });
    } catch {}
  }
  // Kutlamanın çizimi: tek tuvalde büyüyen, toplanan ve uçan alev ile pırıltılar.
  // Aşamalar: grow → ask/reply → fly → land; "Sonra" denirse back.
  function __serEngine(c, { onAsk: onAsk, onLand: onLand, onBack: onBack }) {
    let W = window.innerWidth,
      H = window.innerHeight,
      x = c.getContext(`2d`),
      dpr = Math.min(2, window.devicePixelRatio || 1),
      R = Math.random,
      X = W / 2,
      still = __serStill(),
      faz = `grow`,
      t0 = performance.now(),
      gir = 0,
      son = t0,
      kare = 0,
      hedef = null,
      eski = null,
      aci = 0,
      patladi = !1,
      iz = [];
    (c.width = W * dpr), (c.height = H * dpr), x.scale(dpr, dpr);
    let N = [32, 58, 20.6, 58, 13.4, 50.8, 13.4, 41.6, 13.4, 35.6, 15.8, 30.8, 19.2, 26.8, 19.8, 26.1, 20.8, 26.3, 21, 27.2, 21.8, 29.8, 23.2, 32, 25, 32.4, 26.4, 32.7, 27.2, 31.6, 27.2, 30.2, 27.2, 24, 29.2, 17.6, 32.4, 11.8, 32.8, 11.1, 33.8, 11.1, 34.2, 11.8, 36.4, 17.4, 40.8, 22, 44.8, 26.8, 48.6, 31.4, 50.6, 36, 50.6, 41.6, 50.6, 50.8, 43.4, 58, 32, 58],
      YILDIZ = new Path2D(`M-0.22 -0.78A0.22 0.22 0 0 1 0.22 -0.78Q0.31 -0.31 0.78 -0.22A0.22 0.22 0 0 1 0.78 0.22Q0.31 0.31 0.22 0.78A0.22 0.22 0 0 1 -0.22 0.78Q-0.31 0.31 -0.78 0.22A0.22 0.22 0 0 1 -0.78 -0.22Q-0.31 -0.31 -0.22 -0.78Z`),
      kis = (e) => Math.max(0, Math.min(1, e)),
      yum = (e) => (e < 0.5 ? 4 * e * e * e : 1 - (-2 * e + 2) ** 3 / 2),
      cik = (e) => 1 - (1 - e) ** 3,
      us = (e, t, n) => e * (t / e) ** n,
      ara = (e, t, n) => e + (t - e) * n,
      TAM = Math.hypot(X, H / 2) / 11,
      // Alevin çizgisi seri sayfasındakiyle aynı; uçları canlı kıpırdar
      alev = (cx, cy, s, a, kip, t) => {
        let co = Math.cos(a),
          si = Math.sin(a),
          q = (i) => {
            let h = Math.max(0, (46 - N[i + 1]) / 35),
              dx = kip * h * h * (Math.sin(t * 0.011 + h * 3) * 2.4 + Math.sin(t * 0.019 + h * 5)),
              u = (N[i] - 32 + dx) * s,
              v = (N[i + 1] - 42 - kip * h * Math.sin(t * 0.014) * 1.3) * s;
            return [cx + u * co - v * si, cy + u * si + v * co];
          };
        x.beginPath(), x.moveTo(...q(0));
        for (let i = 2; i < N.length; i += 6) x.bezierCurveTo(...q(i), ...q(i + 2), ...q(i + 4));
        x.closePath();
      },
      acik = (cy, s) => {
        let g = x.createLinearGradient(0, cy + 16 * s, 0, cy - 31 * s);
        return g.addColorStop(0, `#2c64aa`), g.addColorStop(0.6, `#4a90dc`), g.addColorStop(1, `#8ac4fa`), g;
      },
      derin = x.createLinearGradient(0, 0, 0, H),
      isik = x.createRadialGradient(X, H * 0.3, 0, X, H * 0.3, Math.max(330, W * 0.45));
    derin.addColorStop(0, `#3b80d2`), derin.addColorStop(0.45, `#3171bd`), derin.addColorStop(1, `#2559a0`);
    isik.addColorStop(0, `rgb(138 196 250 / .34)`), isik.addColorStop(1, `rgb(138 196 250 / 0)`);
    let mavi = () => {
        (x.fillStyle = derin), x.fillRect(0, 0, W, H), (x.fillStyle = isik), x.fillRect(0, 0, W, H);
      },
      yildiz = (px, py, b, o, renk) => {
        x.save(), (x.globalAlpha = o), (x.fillStyle = renk || `#fff`), x.translate(px, py), x.scale(b, b), x.fill(YILDIZ), x.restore();
      },
      parla = (cx, cy, s, o) => {
        let r = 44 * s,
          g = x.createRadialGradient(cx, cy, 0, cx, cy, r);
        g.addColorStop(0, `rgb(138 196 250 / ${o})`), g.addColorStop(1, `rgb(138 196 250 / 0)`);
        (x.fillStyle = g), x.fillRect(cx - r, cy - r, r * 2, r * 2);
      },
      goz = (cx, cy, s, a, o) => {
        x.save(), x.translate(cx, cy), x.rotate(a), x.scale(s, s), x.translate(-12.4, -1), x.rotate(0.28);
        (x.globalAlpha = 0.45 * o), (x.fillStyle = `#fff`), x.beginPath(), x.ellipse(0, 0, 2.2, 5, 0, 0, 6.283), x.fill(), x.restore();
      },
      // Pırıltılar yazının ve düğmelerin üstüne gelmez
      P = [],
      ust = H <= 640 ? 76 : Math.min(232, Math.max(96, H * 0.27)),
      adet = Math.round(46 * Math.min(2.2, Math.max(0.8, (W * H) / 329e3)));
    for (let e = 0; P.length < adet && e < 2500; e++) {
      let px = 14 + R() * (W - 28),
        py = 20 + R() * (H - 40),
        b = P.length < adet / 4 ? 8 + R() * 8 : 2.2 + R() * 4,
        orta = Math.abs(px - X) < 236;
      if ((orta && ((py > ust - 32 && py < ust + 210) || py > H - 300)) || (py < 84 && (px > W - 72 || px < 72))) continue;
      if (P.some((e) => Math.hypot(e.x - px, e.y - py) < 14 + (e.b + b) * 1.3)) continue;
      P.push({ x: px, y: py, b, f: R() * 6.28, h: 0.0011 + R() * 0.0014, g: R() * 260 });
    }
    let pirilti = (t, g, cek) =>
        P.forEach((p) => {
          let k = cik(kis((g - p.g) / 900)),
            q = still ? 0.6 : Math.sin(t * p.h + p.f),
            o = (0.35 + 0.65 * Math.max(0, q)) * Math.min(1, k * 1.6) * (1 - cek),
            mx = ara(X, p.x, k),
            my = ara(H * 0.42, p.y, k) - (still ? 0 : Math.sin(t * 5e-4 + p.f) * 5);
          o > 0.01 && yildiz(ara(mx, X, cek * cek), ara(my, H * 0.4, cek * cek), p.b * (0.7 + 0.3 * q) * (0.4 + 0.6 * k), o);
        }),
      izler = (dt) => {
        (iz = iz.filter((p) => (p.o -= dt * p.d) > 0)),
          iz.forEach((p, i) => {
            (p.x += p.vx * dt), (p.y += p.vy * dt), (p.vx *= 0.98);
            yildiz(p.x, p.y, p.b * Math.min(1, p.o * 1.4), Math.min(1, p.o * 1.2), i % 3 ? `#8ac4fa` : `#4a90dc`);
          });
      },
      bul = (e, yedek) => {
        let t = document.querySelector(e),
          n = t && t.getBoundingClientRect();
        if (!n || !n.height) return yedek;
        return n;
      },
      ev = () => {
        let e = bul(`.stkp .fr-shell`, null),
          s = e ? e.height / 46.7 : 2;
        return e ? { x: e.left + 18.6 * s, y: e.top + 30.7 * s, s } : { x: X, y: H * 0.2, s: 2 };
      },
      yuva = () => {
        let e = bul(`.ser-row.is-new .ser-flame`, null),
          s = e ? e.width / 64 : 0.8;
        return e ? { x: e.left + 32 * s, y: e.top + 42 * s, s } : { x: X, y: H * 0.8, s: 0.8 };
      },
      bas = ev();
    function ciz(e, t, dt) {
      x.clearRect(0, 0, W, H);
      if (faz === `grow`) {
        // 0-340 ms alev gerilir ve titrer, sonra tek nefeste ekranı doldurur
        let g = kis(e / 340),
          k = kis((e - 340) / 620),
          b = k * k * (2.2 - 1.2 * k),
          i = kis((e - 500) / 560),
          s0 = bas.s * (1 - 0.13 * Math.sin(g * 1.57)),
          cx = ara(bas.x, X, cik(k)) + (k === 0 ? Math.sin(e * 0.09) * 2.2 * g : 0),
          cy = ara(bas.y, H * 0.5, cik(k)),
          s = us(s0, TAM, b);
        // Sayfadaki alevden çizilen aleve renk sıçraması olmadan geçilir
        x.globalAlpha = kis(e / 240);
        parla(cx, cy, Math.min(s, 9), 0.3 + 0.45 * g);
        alev(cx, cy, s, 0, 0.5 + 0.7 * g * (1 - k), t), (x.fillStyle = acik(cy, s)), x.fill();
        x.globalAlpha = 1;
        k < 0.5 && goz(cx, cy, s, 0, (1 - k * 2) * kis(e / 240));
        i > 0 && (x.save(), alev(cx, cy, us(s0 * 0.35, TAM, i * i * (2.2 - 1.2 * i)), 0, 0.9 * (1 - i), t + 300), x.clip(), mavi(), x.restore());
        e > 620 && pirilti(t, e - 620, 0);
        if (e > 1090) (gir = t - (e - 620)), set(`ask`), onAsk();
      } else if (faz === `ask`) {
        mavi(), pirilti(t, t - gir, 0);
      } else if (faz === `fly`) {
        hedef || (hedef = yuva());
        let A = { y: H * 0.4, s: 2.7 },
          k = kis(e / 720);
        if (k < 1) {
          // Mavi ekran toplanıp yeniden alev olur
          let b = 1 - (1 - k) ** 2 * (1 + 1.2 * k),
            i = kis(e / 520),
            cy = ara(H * 0.5, A.y, yum(k)),
            s = us(TAM, A.s, Math.min(1, b));
          k > 0.4 && parla(X, cy, Math.min(s, 6), 0.6);
          alev(X, cy, s, 0, k, t), (x.fillStyle = acik(cy, s)), x.fill();
          k > 0.6 && goz(X, cy, s, 0, (k - 0.6) / 0.4);
          i < 1 && (x.save(), alev(X, cy, us(TAM, s * 0.3, 1 - (1 - i) ** 2), 0, i, t + 300), x.clip(), mavi(), x.restore());
          pirilti(t, 9999, kis(e / 480)), (eski = { x: X, y: cy });
          return;
        }
        // Kısa bir duruş, sonra yay çizerek koleksiyondaki yerine süzülür
        let u = kis((e - 860) / 980),
          m = yum(u) * 0.6 + u * u * 0.4,
          n = 1 - m,
          yon = hedef.x > X ? -1 : 1,
          C = { x: X + yon * Math.min(177, W * 0.45), y: A.y - 150 },
          D = { x: hedef.x + yon * 150, y: hedef.y - 210 },
          cx = n * n * n * X + 3 * n * n * m * C.x + 3 * n * m * m * D.x + m * m * m * hedef.x,
          cy = n * n * n * A.y + 3 * n * n * m * C.y + 3 * n * m * m * D.y + m * m * m * hedef.y,
          s = us(A.s, hedef.s, m ** 1.3),
          vx = eski ? (cx - eski.x) / dt : 0;
        eski = { x: cx, y: cy };
        aci = ara(aci, Math.max(-0.75, Math.min(0.75, -vx * 0.9)) * (1 - m ** 6), 0.18);
        if (u > 0 && u < 0.98)
          for (let e = 0; e < 2; e++)
            iz.push({ x: cx + (R() - 0.5) * 22 * s, y: cy + (R() - 0.3) * 24 * s, vx: (R() - 0.5) * 0.05, vy: 0.01 + R() * 0.04, b: 3 + R() * 6, o: 0.95, d: 0.0011 + R() * 9e-4 });
        izler(dt), parla(cx, cy, s, 0.6 * (1 - 0.5 * m));
        alev(cx, cy, s, aci, 1 - 0.8 * m, t), (x.fillStyle = acik(cy, s)), x.fill(), goz(cx, cy, s, aci, 1);
        u >= 1 && (set(`land`), onLand());
      } else if (faz === `back`) {
        let k = kis(e / 620),
          cy = ara(H * 0.5, bas.y, yum(k)),
          cx = ara(X, bas.x, yum(k)),
          s = us(TAM, bas.s, Math.min(1, 1 - (1 - k) ** 2 * (1 + 1.2 * k)));
        alev(cx, cy, s, 0, (1 - k) * 0.8, t), (x.fillStyle = acik(cy, s)), x.fill();
        k >= 1 && (set(`off`), onBack());
      } else if (faz === `land`) {
        if (!patladi) {
          patladi = !0;
          for (let e = 0; e < 16; e++) {
            let t = (e / 16) * 6.283 + R() * 0.3,
              n = 0.05 + R() * 0.09;
            iz.push({ x: hedef.x, y: hedef.y - 6, vx: Math.cos(t) * n, vy: Math.sin(t) * n, b: 4 + R() * 6, o: 1, d: 0.0013 + R() * 6e-4 });
          }
        }
        izler(dt);
      }
    }
    function set(e) {
      (faz = e), (t0 = performance.now());
      // Hareketi azalt: uçuş ve büyüme yok, ekran doğrudan değişir
      if (still) {
        x.clearRect(0, 0, W, H);
        e === `ask` ? (mavi(), pirilti(0, 9999, 0)) : e === `fly` ? onLand() : e === `back` && onBack();
      }
    }
    function dongu(t) {
      let dt = Math.min(40, Math.max(1, t - son));
      (son = t), (kare = requestAnimationFrame(dongu)), ciz(Math.max(0, t - t0), t, dt);
    }
    still ? window.setTimeout(() => (set(`ask`), onAsk()), 0) : (kare = requestAnimationFrame(dongu));
    return { set, stop: () => cancelAnimationFrame(kare) };
  }
  function __SerFest({ stats: __s, onAnswer: __oa, onFly: __of, onLand: __ol, onEnd: __oe }) {
    let [e, t] = (0, y.useState)(`grow`),
      [n, r] = (0, y.useState)(0),
      i = (0, y.useRef)(null),
      a = (0, y.useRef)(null),
      o = (0, y.useRef)(null),
      s = (0, y.useRef)(0);
    (0, y.useEffect)(() => {
      __serBuzz([8, 70, 12, 55, 18, 40, 26, 28, 110, 260, 10, 90, 10]);
      let e = document.activeElement;
      a.current = __serEngine(i.current, {
        onAsk: () => t(`ask`),
        onLand: () => {
          __serBuzz([34, 60, 10]), __ol(), (s.current = window.setTimeout(() => __oe(!0), 1e3));
        },
        onBack: () => __oe(!1),
      });
      return () => {
        a.current.stop(), window.clearTimeout(s.current);
        try {
          e && e.isConnected && e.focus({ preventScroll: !0 });
        } catch {}
      };
    }, []);
    (0, y.useEffect)(() => {
      o.current && o.current.focus({ preventScroll: !0 });
    }, [e]);
    function c() {
      e === `ask` && (to(`tap`), t(`back`), a.current.set(`back`));
    }
    function l(n) {
      e === `ask` && (to(`success`), r(n), t(`reply`), __oa(n));
    }
    function u() {
      e === `reply` && (to(`tap`), t(`fly`), __of(), requestAnimationFrame(() => a.current.set(`fly`)));
    }
    return rt.createPortal(
      (0, R.jsxs)(`div`, {
        className: `ser-fest`,
        role: `dialog`,
        "aria-modal": `true`,
        "aria-label": I(`Congratulations!`),
        onKeyDown: (e) => {
          if (e.key === `Escape`) e.stopPropagation(), c();
          else if (e.key === `Tab`) {
            // Odak kutlamanın içinde kalır
            let t = [...e.currentTarget.querySelectorAll(`button`)],
              n = t.indexOf(document.activeElement);
            t.length && (e.preventDefault(), t[(n + (e.shiftKey ? -1 : 1) + t.length) % t.length].focus());
          }
        },
        children: [
          (0, R.jsx)(`canvas`, { ref: i, "aria-hidden": `true` }),
          e === `ask` &&
            (0, R.jsxs)(
              `div`,
              {
                className: `ser-fest-body`,
                children: [
                  (0, R.jsx)(`h2`, { ref: o, tabIndex: -1, className: `ser-fest-title ${I(`Congratulations!`).split(/\s/).some((e) => e.length > 11) ? `is-long` : ``}`, children: I(`Congratulations!`) }),
                  (0, R.jsx)(`p`, {
                    className: `ser-fest-text`,
                    children: I(__serPct(__s) >= 50 ? `You took great care of yourself for 30 days.` : `You were here for yourself 30 days in a row.`),
                  }),
                  (0, R.jsx)(`h3`, { className: `ser-fest-ask`, children: I(`So, did it do you good?`) }),
                  (0, R.jsx)(`div`, {
                    className: `ser-fest-actions`,
                    children: [`It worked!`, `Almost!`, `I need another way`].map((e, t) =>
                      (0, R.jsx)(`button`, { type: `button`, onClick: () => l(t), children: I(e) }, e),
                    ),
                  }),
                ],
              },
              `ask`,
            ),
          e === `ask` &&
            (0, R.jsx)(`button`, {
              type: `button`,
              className: `ser-fest-close`,
              "aria-label": I(`Answer later`),
              onClick: c,
              children: (0, R.jsx)(No, {}),
            }),
          e === `reply` &&
            (0, R.jsxs)(
              `div`,
              {
                className: `ser-fest-body is-reply`,
                children: [
                  (0, R.jsx)(`h2`, {
                    ref: o,
                    tabIndex: -1,
                    className: `ser-fest-title`,
                    children: I([`Great, it did you good!`, `It’s starting to work!`, `Now we know what doesn’t suit you!`][n]),
                  }),
                  (0, R.jsx)(`p`, { className: `ser-fest-text`, children: __serLearned(n, __s) }),
                  (0, R.jsx)(`div`, {
                    className: `ser-fest-actions`,
                    children: (0, R.jsx)(`button`, { type: `button`, onClick: u, children: I(`Add to my series`) }),
                  }),
                ],
              },
              `reply`,
            ),
        ],
      }),
      document.body,
    );
  }
  // Seri sayfasında görevlerin altındaki kart: hedef ve çubuk, bekleyen değerlendirme ya da biten seri
  function __SerGoal({ day: e, part: t, pending: n, last: r, onOpen: i, onAsk: a }) {
    if (n)
      return (0, R.jsxs)(`section`, {
        className: `ser-goal`,
        children: [
          (0, R.jsx)(`h3`, { children: I(`You finished 30 days`) }),
          (0, R.jsx)(`p`, { children: I(`Your flame is full. Tell us if it did you good and it joins your series.`) }),
          (0, R.jsx)(`button`, { type: `button`, className: `ser-btn`, onClick: i, children: I(`Complete the series`) }),
        ],
      });
    let o = r && r.end === ru(),
      s = 30 - e + (t >= 1 ? 0 : 1),
      // "Başka bir yöntem gerekli" denmişse birkaç gün boyunca yeni yolu birlikte bulma düğmesi
      c =
        r && r.his === 2 && r.end >= iu(ru(), -3) && a
          ? (0, R.jsx)(`button`, {
              type: `button`,
              className: `ser-btn`,
              onClick: () =>
                a(I(`My 30-day skin series didn’t suit me. Using what you know about my skin and my bag, help me find a different approach with fewer steps.`)),
              children: I(`Find a new way with Adorn`),
            })
          : null;
    if (o)
      return (0, R.jsxs)(`section`, {
        className: `ser-goal`,
        children: [
          (0, R.jsx)(`h3`, { children: I(`This series is now in your collection`) }),
          (0, R.jsx)(`p`, { children: I(`A new series starts tomorrow. Taking a little break is a good choice too.`) }),
          c,
        ],
      });
    return (0, R.jsxs)(`section`, {
      className: `ser-goal`,
      children: [
        (0, R.jsx)(`span`, { className: `ser-goal-label`, children: I(`Your goal`) }),
        (0, R.jsx)(`h3`, { children: I(`Calmer, well-hydrated skin`) }),
        (0, R.jsx)(`div`, {
          className: `ser-bar`,
          role: `progressbar`,
          "aria-label": I(`Your goal`),
          "aria-valuemin": 0,
          "aria-valuemax": 30,
          "aria-valuenow": e,
          children: (0, R.jsx)(`i`, { style: { width: `${((e - 1 + t) / 30) * 100}%` } }),
        }),
        (0, R.jsxs)(`div`, {
          className: `ser-goal-row`,
          children: [
            (0, R.jsx)(`span`, { children: I(`Day {n} of 30`, { n: e }) }),
            (0, R.jsx)(`strong`, { children: s <= 0 ? I(`30 days done!`) : e === 30 ? I(`Today is the last day`) : he(s, `{n} day left`, `{n} days left`) }),
          ],
        }),
        (0, R.jsx)(`p`, {
          children: I(
            e === 30
              ? t >= 1
                ? `Your flame is full.`
                : `A few small steps left, then we celebrate!`
              : e >= 24
                ? `You’re in your last week. Most of it is behind you.`
                : e <= 3
                  ? `A lovely start. Just think about today.`
                  : `Small steps add up.`,
          ),
        }),
        c,
      ],
    });
  }
  function __SerFlame({ on: e }) {
    return (0, R.jsxs)(`svg`, {
      className: `ser-flame`,
      viewBox: `0 0 64 64`,
      "aria-hidden": `true`,
      children: [
        (0, R.jsx)(`path`, { d: __FLAME, className: `ser-flame-slot` }),
        e &&
          (0, R.jsxs)(`g`, {
            className: `ser-flame-on`,
            children: [
              (0, R.jsx)(`path`, { d: __FLAME, fill: `url(#ser-fl)` }),
              (0, R.jsx)(`ellipse`, { cx: 19.6, cy: 41, rx: 2.2, ry: 5, transform: `rotate(16 19.6 41)`, fill: `#fff`, opacity: 0.45 }),
            ],
          }),
      ],
    });
  }
  // Biten seriler: en yenisi üstte. "fresh" uçan alevi bekleyen satırdır.
  function __SerList({ list: e, fresh: t, landed: n }) {
    let r = [...e].sort((e, t) => (e.start < t.start ? 1 : -1));
    return (0, R.jsxs)(`section`, {
      className: `ser-list`,
      children: [
        (0, R.jsx)(`svg`, {
          width: 0,
          height: 0,
          "aria-hidden": `true`,
          className: `ser-defs`,
          children: (0, R.jsx)(`defs`, {
            children: (0, R.jsxs)(`linearGradient`, {
              id: `ser-fl`,
              x1: `0`,
              y1: `1`,
              x2: `0`,
              y2: `0`,
              children: [
                (0, R.jsx)(`stop`, { offset: `0`, stopColor: `#2c64aa` }),
                (0, R.jsx)(`stop`, { offset: `.6`, stopColor: `#4a90dc` }),
                (0, R.jsx)(`stop`, { offset: `1`, stopColor: `#8ac4fa` }),
              ],
            }),
          }),
        }),
        (0, R.jsx)(`h3`, { children: I(`Your series`) }),
        r.length
          ? (0, R.jsx)(`ul`, {
              children: r.map((e) => {
                let r = e.start === t,
                  i = !r || n,
                  a = __serPct(e);
                return (0, R.jsxs)(
                  `li`,
                  {
                    className: `ser-row ${r ? `is-new` : ``} ${i ? `` : `is-waiting`} ${r && n ? `is-landed` : ``}`,
                    children: [
                      (0, R.jsx)(__SerFlame, { on: i }),
                      (0, R.jsxs)(`span`, {
                        className: `ser-row-text`,
                        children: [
                          (0, R.jsx)(`small`, { children: I(`Skin series, {month}`, { month: __monthName(Number(e.end.slice(5, 7)) - 1) }) }),
                          (0, R.jsx)(`strong`, { children: __serTitle(e.his) }),
                        ],
                      }),
                      (0, R.jsxs)(`span`, {
                        className: `ser-ring`,
                        children: [
                          (0, R.jsxs)(`svg`, {
                            viewBox: `0 0 62 62`,
                            "aria-hidden": `true`,
                            children: [
                              (0, R.jsx)(`circle`, { cx: 31, cy: 31, r: 27 }),
                              a > 0 &&
                                (0, R.jsx)(`circle`, {
                                  cx: 31,
                                  cy: 31,
                                  r: 27,
                                  className: `is-fill`,
                                  pathLength: 100,
                                  transform: `rotate(-90 31 31)`,
                                  style: { strokeDasharray: `100 200`, strokeDashoffset: i ? 100 - a : 100 },
                                }),
                            ],
                          }),
                          (0, R.jsx)(`b`, { children: __serPctText(a) }),
                        ],
                      }),
                    ],
                  },
                  e.start,
                );
              }),
            })
          : (0, R.jsxs)(`div`, {
              className: `ser-empty`,
              children: [(0, R.jsx)(__SerFlame, {}), (0, R.jsx)(`p`, { children: I(`When you finish 30 days, your flame lands here.`) })],
            }),
      ],
    });
  }
  function __serPctText(e) {
    try {
      return (e / 100).toLocaleString(O === `en` ? `en-US` : O, { style: `percent`, maximumFractionDigits: 0 });
    } catch {
      return `${e}%`;
    }
  }
  function __StreakPage({ onAsk: __ask }) {""")

p("r48-state", """      l = d ? (d >= a.length ? `Perfect!` : d === a.length - 1 ? `Almost there!` : `Nice!`) : ``;
    function p(e) {""", """      l = d ? (d >= a.length ? `Perfect!` : d === a.length - 1 ? `Almost there!` : `Nice!`) : ``,
      // 48: 30 günlük seri
      __cd = ((Math.max(1, i) - 1) % 30) + 1,
      __fin = t.fin || [],
      __pend = __serPending(t, d >= a.length),
      __last = __fin.length ? __fin.reduce((e, t) => (e.start > t.start ? e : t)) : null,
      __auto = (0, y.useRef)(!1),
      [__fest, __setFest] = (0, y.useState)(null),
      [__fresh, __setFresh] = (0, y.useState)({ start: ``, landed: !0 }),
      // Alev koleksiyona uçtuysa bugünün alevi boşalır
      __gone = !!__last && __last.end === r && !(__fest && __fest.phase !== `fly`);
    function __open() {
      if (!__pend || __fest) return;
      let e = document.querySelector(`.stkp-hero`);
      e && e.scrollIntoView({ block: `center`, behavior: `instant` });
      __setFest({ ...__pend, stats: __serStats(__stkRead(), __pend.start), phase: `on` });
    }
    (0, y.useEffect)(() => {
      // Son görev süzülüp kaybolunca kutlama kendiliğinden başlar
      if (!__auto.current || !__pend || __pend.end !== r || s.size < a.length) return;
      __auto.current = !1;
      let e = window.setTimeout(__open, 450);
      return () => window.clearTimeout(e);
    }, [s, t]);
    function p(e) {""")
p("r48-auto", """        n(__stkRead()),
        to(`success`);
    }""", """        n(__stkRead()),
        to(`success`),
        (__auto.current = a.length + 1 >= __tn);
    }""")
p("r48-away", """      className: `glow glow-v2 stkp ${d && d >= a.length ? `is-perfect` : ``} ${""", """      className: `glow glow-v2 stkp ${__fest && __fest.phase === `on` ? `is-away` : ``} ${d && d >= a.length && !__gone ? `is-perfect` : ``} ${""")
p("r48-hero", """              today: a.length ? d / a.length : 0,
              streak: i,
            }),
          ],
        }),
        l &&""", """              today: a.length && !__gone ? d / a.length : 0,
              streak: i,
            }),
          ],
        }),
        l && !__gone &&""")
p("r48-goal", """        (0, R.jsxs)(`section`, {
          className: `stkp-year`,""", """        (0, R.jsx)(__SerGoal, { day: __cd, part: a.length ? d / a.length : 0, pending: __fest ? null : __pend && !__auto.current ? __pend : null, last: __last, onOpen: __open, onAsk: __ask }),
        (0, R.jsxs)(`section`, {
          className: `stkp-year`,""")
p("r48-list", """                (0, R.jsx)(`span`, { children: __monthName(11, `short`) }),
              ],
            }),
          ],
        }),
      ],
    });
  }
  function __GlowCard(""", """                (0, R.jsx)(`span`, { children: __monthName(11, `short`) }),
              ],
            }),
          ],
        }),
        (0, R.jsx)(__SerList, { list: __fin, fresh: __fresh.start, landed: __fresh.landed }),
        __fest &&
          (0, R.jsx)(__SerFest, {
            stats: __fest.stats,
            // Cevap hemen kaydedilir; alev yerine konana kadar satır boş bekler
            onAnswer: (e) => {
              let t = __stkRead(),
                { start: r, end: i, stats: a } = __fest;
              __setFresh({ start: r, landed: !1 });
              __stkWrite({ fin: [...(t.fin || []).filter((e) => e.start !== r), { start: r, end: i, done: a.done, total: a.total, his: e }] });
              n(__stkRead());
            },
            onFly: () => {
              let e = document.querySelector(`.ser-row.is-new`);
              e && e.scrollIntoView({ block: `center`, behavior: `instant` });
              __setFest((e) => ({ ...e, phase: `fly` }));
            },
            onLand: () => __setFresh((e) => ({ ...e, landed: !0 })),
            onEnd: () => __setFest(null),
          }),
      ],
    });
  }
  function __GlowCard(""")
