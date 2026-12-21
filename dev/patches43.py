# 43. tur: 1000 sanal kullanıcı testinin düzeltmeleri (sohbet ve sıcak hitap).
# - "tamam, hallettim, teşekkürler" gibi kapanış mesajları ürün listesi yerine kısa, sıcak bir cevap alır;
#   ara sıra adıyla ya da profilde seçtiği hitapla ("güzellik" / "yakışıklı") seslenir. 1 kredi.
# - "Sen kimsin / ne yapabilirsin" sorusu sabah rutini yerine Adorn'u tanıtan kısa bir cevap alır.
# - Profilde adın altında isteğe bağlı hitap seçimi: Güzellik / Yakışıklı / Sadece adım. Cinsiyet varsayılmaz;
#   seçilmezse yalnızca ad kullanılır. Ana sayfa selamlaması gün aşırı bu hitabı kullanır.
# - Her alt pencerenin ekran okuyucu açıklaması "Manage your Adorn beauty experience." değil, pencerenin kendisi.
# Geri almak için patches.py'deki patches43 exec satırı çıkarılıp yeniden derlenir.

# --- kapanış ve tanıtım cevapları (örnek cevap modu)
p("r43-bye", """    if (rd.test(a))
      return {
        text: I(
          `It's a pleasure. Come back whenever you'd like to adjust a ritual or plan the next one.`,
        ),
      };""", """    // 43: kapanış mesajı (teşekkürler, tamam, hallettim…): ürün önerisi yok, kısa ve sıcak cevap
    if (rd.test(a) || (__kwBye.test(a) && a.split(/\\s+/).length <= 4 && !Wc(a, e.routines)))
      return {
        text: I(
          __kwDone.test(a)
            ? `Lovely work{who}. One small step at a time is plenty.`
            : `It's a pleasure{who}. Come back whenever you'd like to adjust a ritual or plan the next one.`,
          { who: __whoSuffix(n) },
        ),
      };
    // 43: "sen kimsin / ne yapabilirsin" sorusuna tanıtım
    if (__kwWho.test(a) && a.split(/\\s+/).length <= 6)
      return {
        text: __adornMk
          ? I(`I’m Adorn, your beauty assistant. I remember your profile and your bag, so you rarely have to explain yourself twice. Ask about skincare, makeup or hair, or scan a product to see if it suits you.`)
          : I(`I’m Adorn, your beauty assistant. I remember your profile and your bag, so you rarely have to explain yourself twice. Ask about skincare or hair, or scan a product to see if it suits you.`),
      };""")

p("r43-kw", """    rd = /^(thanks|thank you|ty|teşekkür|sağ ol|sagol)/i,""", """    rd = /^(thanks|thank you|ty|teşekkür|sağ ol|sagol)/i,
    // 43: kısa kapanış mesajları (Türkçe harfler \\b ile çalışmadığı için sonu ayrıca denetlenir)
    __kwBye =
      /^(ok(ay)?|tamam(dır)?|hallettim|halloldu|oldu|anladım|süper|harika|eyvallah|done|got it|perfect|great|cool|merci|danke|gracias|grazie|obrigad[oa]|спасибо|понятно|شكرا|谢谢|好的|ありがとう|감사|kiitos|tack)(?=$|[\\s,.!?…])/i,
    __kwDone = /hallettim|halloldu|bitirdim|yaptım|\\bdone\\b|finished|did it|erledigt|geschafft|hecho|terminé|fatto|feito|готово|سويت|完成|できた|했어|valmis|klart/i,
    __kwWho =
      /^(who are you|what are you|what can you do|what do you do|sen kimsin|kimsin|ne yapabilirsin|neler yapabilirsin|ne işe yarıyorsun|wer bist du|was kannst du|quién eres|qué puedes hacer|qui es-tu|que peux-tu faire|chi sei|cosa sai fare|quem é você|o que você (faz|pode fazer)|кто ты|что ты умеешь|من أنت|ماذا تستطيع|你是谁|你能做什么|あなたは誰|何ができる|넌 누구|너는 누구|뭘 할 수 있어|kuka olet|mitä osaat|vem är du|vad kan du)/i,""")

# --- hitap yardımcıları: çeviri yoksa (ör. Japonca) hitap sözcüğü kullanılmaz, yalnızca ad
p("r43-help", """  function __greetBr(s, n) {""", """  // 43: profilde seçilen sıcak hitap ("Beautiful" / "Handsome"); çevirisi olmayan dilde boş döner
  function __addrWord(e) {
    let a = String(e?.Address ?? ``),
      w = a === `Beautiful` ? `beautiful` : a === `Handsome` ? `handsome` : ``;
    if (!w) return ``;
    if (O === `en`) return w;
    let t = ae[w] ?? k[w];
    return typeof t == `string` && t !== w ? t : ``;
  }
  function __addrOk() {
    let t = O === `en` ? `x` : (ae[`beautiful`] ?? k[`beautiful`]);
    return typeof t == `string`;
  }
  // Kapanış cevabında ara sıra: bazen hitap, bazen ad, bazen hiçbiri
  function __whoSuffix(e) {
    if (![`en`, `tr`, `de`, `es`, `fr`, `it`, `pt`, `ru`].includes(O)) return ``;
    let w = __addrWord(e),
      n = __cleanName(e?.Name ?? ``).trim().split(/\\s+/)[0] ?? ``,
      r = Math.random();
    if (r < 0.3) return ``;
    let s = w && n ? (r < 0.65 ? w : n) : w || n;
    return s ? `, ${s}` : ``;
  }
  // Ana sayfa selamlaması: hitap seçildiyse gün aşırı hitap, diğer günler ad
  function __greetWho(e, n) {
    let w = __addrWord(e);
    if (!w) return n;
    let d = Math.floor((Date.now() - new Date().getTimezoneOffset() * 6e4) / 864e5);
    return d % 2 || !n ? w : n;
  }
  function __greetBr(s, n) {""")

p("r43-greet", """                                : wt
                                  ? __greetBr(I(`{greeting}, {name}`, { greeting: L(Ve), name: wt }), wt)
                                  : L(Ve),""", """                                : __greetWho(St, wt)
                                  ? __greetBr(I(`{greeting}, {name}`, { greeting: L(Ve), name: __greetWho(St, wt) }), __greetWho(St, wt))
                                  : L(Ve),""")

# --- profil: adın altında isteğe bağlı hitap seçimi
p("r43-prof", """              placeholder: o(`profile.namePlaceholder`),
            }),
          ],
        }),""", """              placeholder: o(`profile.namePlaceholder`),
            }),
          ],
        }),
        // 43: sıcak hitap (isteğe bağlı; seçilmezse yalnızca ad). Hitap sözcüğü çevrilmemiş dilde gizli.
        __addrOk() &&
          (0, R.jsxs)(`div`, {
            className: `profile-address`,
            children: [
              (0, R.jsx)(__Sub, { children: I(`A warm word now and then`) }),
              (0, R.jsx)(Cl, {
                label: I(`A warm word now and then`),
                options: [`Beautiful`, `Handsome`, `Just my name`],
                value: e.Address ?? ``,
                onPick: s(`Address`),
              }),
            ],
          }),""")

# --- kapanış sözcükleri 1 kredi
p("r43-hello", """moi hei kiitos hej tack`.split(""", """moi hei kiitos hej tack hallettim halloldu oldu anladım tamamdır done got it`.split(""")

# --- alt pencerelerin ekran okuyucu açıklaması
p("r43-desc", """                          children: I(
                            z === `course`
                              ? `Short lessons that walk you through each step.`
                              : `Manage your Adorn beauty experience.`,
                          ),""", """                          children:
                            z === `course`
                              ? I(`Short lessons that walk you through each step.`)
                              : z === `settings`
                                ? I(`Manage your Adorn beauty experience.`)
                                : z
                                  ? tr[z]
                                  : ``,""")

# --- ürün ekleme listesinde tür ve alan çevrilmiyordu ("Moisturizer, şuraya eklendi: Skincare")
p("r43-adder", """                              children: [
                                e.kind || I(`Beauty product`),
                                I(`, added to`),
                                ` `,
                                e.category,
                              ],""", """                              children: [
                                e.kind ? I(e.kind) : I(`Beauty product`),
                                I(`, added to`),
                                ` `,
                                I(e.category),
                              ],""")

# --- profilde "Makeup" başlığı iki kez çevriliyordu (wl başlığı zaten I() ile çevirir); İsveççede İngilizce kalıyordu
p("r43-mk-title", """          title: I(`Makeup`),""", """          title: `Makeup`,""")
