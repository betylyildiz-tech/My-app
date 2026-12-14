# 19. tur (g) — ikinci test turunda kalan sorunların düzeltmeleri. patches.py içinden exec ile çalışır.
# Alan: profil seçicileri ve çeviriler.

# ---------------------------------------------------------------- çoklu seçim ayırıcısı
# "Braids, locs or wigs" seçeneğinin içindeki virgül, ", " ile birleştirilen çoklu değeri bölüyordu.
# Değer biçimi aynı kalır (eski kayıtlar bozulmaz); okurken virgüllü seçenekler bütün olarak tanınır
# ve yinelenen parçalar teke indirilir.
p(
    "19g çoklu değer: virgüllü seçenekleri bölmeyen okuyucu",
    """  function __Multi({ label: e, options: t, value: n, none: r, onChange: i }) {
    let a = (n || ``).split(`, `).filter(Boolean);""",
    """  // 19g: ", " ile saklanan çoklu değeri böler; adında virgül olan seçenekler tek parça kalır.
  function __msplit(e) {
    let t = String(e ?? ``),
      n = [__optTreat, __optConcerns, __optSens, Pc, Ac].flat().filter((e) => e.includes(`, `));
    n.forEach((e, n) => {
      t = t.split(e).join(`\\u0000${n}\\u0000`);
    });
    return [
      ...new Set(
        t
          .split(`, `)
          .map((e) => e.replace(/\\u0000(\\d+)\\u0000/g, (e, t) => n[+t]).trim())
          .filter(Boolean),
      ),
    ];
  }
  function __Multi({ label: e, options: t, value: n, none: r, onChange: i }) {
    let a = __msplit(n);""",
)
p(
    "19g çoklu değer: test sonucu parçaları",
    """              : t
                ? t.split(`, `)
                : [],""",
    """              : t
                ? __msplit(t)
                : [],""",
)
p(
    "19g çoklu değer: bölüm başlığı özeti",
    """.flatMap((e) => e.split(`, `))""",
    """.flatMap((e) => __msplit(e))""",
)

# ---------------------------------------------------------------- saç / göz rengi aile sekmesi
# Sekmeye dokunmak o ailenin orta tonunu seçer (aile adıyla aynı ton varsa onu); değer zaten o
# ailedeyse dokunulmaz. Seçim yokken hiçbir sekme seçili görünmez kuralı korunur.
p(
    "19g aile sekmesi: dokununca orta ton seçilir",
    """                onClick: () => {
                  o(i);
                },
                children: e[2] && I(e[0]) === e[0] ? e[2] : I(e[0]),""",
    """                onClick: () => {
                  o(i);
                  if (!e[1].includes(n)) {
                    let t = e[1].filter((e) => S.some((t) => t.name === e)),
                      a = e[2] ?? e[0];
                    t.length && r(t.includes(a) ? a : t[Math.floor((t.length - 1) / 2)]);
                  }
                },
                children: e[2] && I(e[0]) === e[0] ? e[2] : I(e[0]),""",
)

# ---------------------------------------------------------------- kaydetme sorusu
p(
    "19g kaydetme sorusu: değişiklikleri silen düğme net",
    """children: I(`Discard`)""",
    """children: I(`Discard changes`)""",
)

# ---------------------------------------------------------------- ülke adları uygulama dilinde
# Değer yine İngilizce ad olarak saklanır (eski kayıtlar ve eşleştirme için); ekranda yerel ad.
p(
    "19g ülke adı: yerel ad yardımcısı",
    """  function Ic(e) {
    try {
      return new Intl.DisplayNames([`en`], { type: `region` }).of(e) ?? e;
    } catch {
      return e;
    }
  }""",
    """  function Ic(e) {
    try {
      return new Intl.DisplayNames([`en`], { type: `region` }).of(e) ?? e;
    } catch {
      return e;
    }
  }
  // 19g: ülke kodu ya da saklanan İngilizce ad → uygulama dilinde ad
  function __ctry(e) {
    let t = Fc.includes(e) ? e : Fc.find((t) => Ic(t) === e);
    if (!t || O === `en`) return t ? Ic(t) : e;
    try {
      return new Intl.DisplayNames([O], { type: `region` }).of(t) ?? Ic(t);
    } catch {
      return Ic(t);
    }
  }""",
)
p(
    "19g ülke adı: seçici yerel adla ve yerel sırayla",
    """                    Fc.map((e) => Ic(e))
                      .sort()
                      .map((e) =>
                        (0, R.jsx)(`option`, { value: e, children: I(e) }, e),
                      ),""",
    """                    Fc.map((e) => [Ic(e), __ctry(e)])
                      .sort((e, t) => {
                        try {
                          return e[1].localeCompare(t[1], O);
                        } catch {
                          return e[1] < t[1] ? -1 : 1;
                        }
                      })
                      .map(([e, t]) =>
                        (0, R.jsx)(`option`, { value: e, children: t }, e),
                      ),""",
)
p(
    "19g ülke adı: bölüm başlığı özeti",
    """          value: [e.Budget, e.Country].filter(Boolean).join(`, `) || void 0,""",
    """          value:
            [...__msplit(e.Budget).map((e) => I(e)), e.Country ? __ctry(e.Country) : ``]
              .filter(Boolean)
              .join(__sep()) || void 0,""",
)

# ---------------------------------------------------------------- dakika çoğulu, Almanca noktalama
# Arapçada sayıya göre çoğul (#plural:{n} min anahtarı varsa); diğer dillerde eski davranış.
p(
    "19g dakika: çoğul biçim ve Almanca küçük harf",
    """  function __lc(e) {
    let t = String(e ?? ``);
    if (O === `de`) return t;""",
    """  function __minN(e) {
    let t = Number(e) || 0;
    return O !== `en` && k[`#plural:{n} min`] && typeof k[`#plural:{n} min`] == `object`
      ? he(t, `{n} min`, `{n} min`)
      : `${e} ${I(`min`)}`;
  }
  function __lc(e) {
    let t = String(e ?? ``);
    // 19g: Almancada adlar büyük harfle kalır; cümle içinde baştaki sıfat/belirteç küçülür
    // ("für morgendliche Hautpflege", "für deine komplette …").
    if (O === `de`)
      return /^[A-ZÄÖÜ][a-zäöüß]*(e|en|er|es|em)\\s/.test(t) ? t[0].toLowerCase() + t.slice(1) : t;""",
)
p(
    "19g dakika: cümle içi süre",
    """    return String(e ?? ``).replace(/(\\d+)\\s*min\\b/, (e, t) => I(`{n} min`, { n: t }));""",
    """    return String(e ?? ``).replace(/(\\d+)\\s*min\\b/, (e, t) =>
      O !== `en` && k[`#plural:{n} min`] ? he(+t, `{n} min`, `{n} min`) : I(`{n} min`, { n: t }),
    );""",
)
p(
    "19g Almanca: kısaltma noktası ile cümle sonu noktası birleşir",
    """            `Let's make a little space for you. Here's a starting point for {title}, about {time}.`,
            { title: __lc(I(o.title)), time: __min(c) },
          ),""",
    """            `Let's make a little space for you. Here's a starting point for {title}, about {time}.`,
            { title: __lc(I(o.title)), time: __min(c) },
          ).replace(/([^.])\\.\\.(?!\\.)/g, `$1.`),""",
)
p(
    "19g dakika: ders başlığı",
    """children: [(0, R.jsx)(ho, {}), e.minutes, ` `, I(`min`)],""",
    """children: [(0, R.jsx)(ho, {}), __minN(e.minutes)],""",
)
p(
    "19g dakika: ders listesi",
    """children: [t.minutes, ` `, I(`min`)],""",
    """children: [__minN(t.minutes)],""",
)

# ---------------------------------------------------------------- selamlama şablonu
p(
    "19g selamlama: ad ayırıcısı dile göre",
    """                                : `${L(Ve)}${wt ? `, ${wt}` : ``}`,""",
    """                                : wt
                                  ? I(`{greeting}, {name}`, { greeting: L(Ve), name: wt })
                                  : L(Ve),""",
)

# ---------------------------------------------------------------- Portekizce: Brezilya, "você"
p(
    "19g pt sözlüğü: Brezilya Portekizcesi",
    """      pt: {
        "greet.morning": `Bom dia`,
        "greet.afternoon": `Boa tarde`,
        "greet.evening": `Boa noite`,
        "welcome.sub": `Com o que posso ajudar?`,
        "welcome.privacy": `Partilhe só o que se sentir confortável. Pode alterar o perfil a qualquer momento.`,
        "starter.1": `Planear a minha rotina da manhã`,
        "starter.2": `Uma maquilhagem diária fácil`,
        "starter.3": `Ajuda com cabelo seco e com frizz`,
        "starter.4": `O que devo comprar a seguir?`,
        "composer.placeholder": `Pergunte à Adorn`,
        "composer.live": `A Adorn dá conselhos de beleza gerais, não conselhos médicos.`,
        "composer.sample": `Respostas de exemplo. Ligue o Claude para respostas ao vivo.`,
        "tray.more": `Mais ações`,
        "tray.history": `Histórico`,
        "tray.add": `Adicionar`,
        "quick.add": `Adicionar um produto`,
        "quick.camera": `Adicionar com a câmara`,
        "history.title": `As suas conversas`,
        "history.new": `Nova conversa`,
        "history.recent": `Recentes`,
        "history.swipe": `Deslize para a esquerda para apagar`,
        "history.delete": `Apagar`,
        "esc.tip": `Toque no cartão para começar`,
        "esc.trending": `Tendências`,
        "esc.trendingCard": `Os looks mais amados do mês, por ordem.`,
        "esc.trendingOpen": `Toque para ver`,
        "esc.profile": `Perfil`,
        "esc.profileEmpty": `Fale de si à Adorn`,
        "area.Skincare": `Cuidados com a pele`,
        "area.Makeup Prep": `Preparação`,
        "area.Makeup": `Maquilhagem`,
        "area.Post-Makeup": `Desmaquilhagem`,
        "area.Haircare": `Cabelo`,
        "settings.title": `Definições`,
        "settings.appearance": `Aspeto`,
        "settings.theme": `Tema`,
        "settings.light": `Claro`,
        "settings.dark": `Escuro`,
        "settings.language": `Idioma`,
        "settings.languageNote": `Os cursos e notas de produtos ficam em inglês por agora.`,
        "bag.title": `A sua bolsa`,
        "bag.my": `A minha bolsa`,
        "bag.add": `Adicionar um produto`,
        "adder.title": `Adicionar um produto`,
        "glow.today": `Hoje`,
        "trending.title": `Tendências`,
        "trending.how": `Como usar`,
        "trending.products": `Produtos para experimentar`,
        "trending.ask": `Pergunte à Adorn sobre este look`,
        "profile.title": `Perfil`,
        "profile.name": `Como quer que a Adorn lhe chame?`,
        "profile.face": `Formato do rosto`,
        "profile.faceOpen": `Abrir Espelho`,
        "mirror.title": `Espelho`,
      },""",
    """      pt: {
        "greet.morning": `Bom dia`,
        "greet.afternoon": `Boa tarde`,
        "greet.evening": `Boa noite`,
        "welcome.sub": `Como posso ajudar?`,
        "welcome.privacy": `Compartilhe só o que você quiser. Você pode alterar o perfil a qualquer momento.`,
        "starter.1": `Planejar minha rotina da manhã`,
        "starter.2": `Uma maquiagem diária fácil`,
        "starter.3": `Ajuda com cabelo seco e com frizz`,
        "starter.4": `O que devo comprar em seguida?`,
        "composer.placeholder": `Pergunte à Adorn`,
        "composer.live": `A Adorn dá dicas gerais de beleza, não conselhos médicos.`,
        "composer.sample": `Respostas de exemplo. Conecte o Claude para respostas ao vivo.`,
        "tray.more": `Mais ações`,
        "tray.history": `Histórico`,
        "tray.add": `Adicionar`,
        "quick.add": `Adicionar um produto`,
        "quick.camera": `Adicionar com a câmera`,
        "history.title": `Suas conversas`,
        "history.new": `Nova conversa`,
        "history.recent": `Recentes`,
        "history.swipe": `Deslize para a esquerda para apagar`,
        "history.delete": `Apagar`,
        "esc.tip": `Toque no card para começar`,
        "esc.trending": `Tendências`,
        "esc.trendingCard": `Os looks mais amados do mês, em ordem.`,
        "esc.trendingOpen": `Toque para ver`,
        "esc.profile": `Perfil`,
        "esc.profileEmpty": `Conte à Adorn sobre você`,
        "area.Skincare": `Cuidados com a pele`,
        "area.Makeup Prep": `Preparação`,
        "area.Makeup": `Maquiagem`,
        "area.Post-Makeup": `Demaquilagem`,
        "area.Haircare": `Cabelo`,
        "settings.title": `Configurações`,
        "settings.appearance": `Aparência`,
        "settings.theme": `Tema`,
        "settings.light": `Claro`,
        "settings.dark": `Escuro`,
        "settings.language": `Idioma`,
        "settings.languageNote": `Os cursos e as notas de produtos ficam em inglês por enquanto.`,
        "bag.title": `Sua nécessaire`,
        "bag.my": `Minha nécessaire`,
        "bag.add": `Adicionar um produto`,
        "adder.title": `Adicionar um produto`,
        "glow.today": `Hoje`,
        "trending.title": `Tendências`,
        "trending.how": `Como fazer`,
        "trending.products": `Produtos para experimentar`,
        "trending.ask": `Pergunte à Adorn sobre este visual`,
        "profile.title": `Perfil`,
        "profile.name": `Como você quer que a Adorn te chame?`,
        "profile.face": `Formato do rosto`,
        "profile.faceOpen": `Abrir Espelho`,
        "mirror.title": `Espelho`,
      },""",
)
