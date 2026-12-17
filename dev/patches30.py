# Otuzuncu tur (CSS: round30.css): sade sohbet kutusu ve GitHub tarzı yıl ızgarası.
# - Yıl ızgarasında her gün tonla gösterilir: hiç girilmeyen gün boş, yalnızca uygulamaya
#   girilen gün açık mavi, adımların bir kısmı yapılan gün orta mavi, hepsi yapılan gün koyu mavi.
# - Bunun için yapılan adımlar artık 30 değil 400 gün saklanır; o günün adım sayısı da `tot`
#   altında tutulur.
# Not: ızgaranın map çağrısında `t` gün sırasıdır; durum `__st` ile okunur.
# Geri almak için patches.py'deki patches30 exec satırı çıkarılıp yeniden derlenir.

p("r30-tn", """      a = ou(`skin`, ((Math.max(1, i) - 1) % 30) + 1),
      o = t.done[r] || [],""", """      a = ou(`skin`, ((Math.max(1, i) - 1) % 30) + 1),
      __tn = a.length,
      __st = t,
      o = t.done[r] || [],""")

p("r30-keep", """        o = iu(r, -30),
        s = {};
      if (a.includes(e)) return;
      Object.keys(t.done).forEach((e) => e >= o && (s[e] = t.done[e]));""", """        o = iu(r, -400),
        s = {},
        __tt = {};
      if (a.includes(e)) return;
      Object.keys(t.done).forEach((e) => e >= o && (s[e] = t.done[e]));
      Object.keys(t.tot || {}).forEach((e) => e >= o && (__tt[e] = t.tot[e]));
      __tt[r] = __tn;""")

p("r30-keep-write", """        __stkWrite({ done: { ...s, [r]: [...a, e] }, steps: c }),""", """        __stkWrite({ done: { ...s, [r]: [...a, e] }, tot: __tt, steps: c }),""")

p("r30-grid", """                return (0, R.jsx)(`i`, { className: `${h.has(n) ? `is-on` : ``} ${t === b ? `is-today` : ``}` }, t);""", """                // GitHub gibi ton: girildi → l1, adımların bir kısmı → l2, hepsi → l3
                let k = (__st.done[n] || []).length,
                  T = (__st.tot || {})[n] || (n === r ? __tn : 3),
                  L = h.has(n) ? (k ? (k >= T ? 3 : 2) : 1) : 0;
                return (0, R.jsx)(`i`, { className: `${L ? `is-on l${L}` : ``} ${t === b ? `is-today` : ``}` }, t);""")
