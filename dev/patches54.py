# 54. tur: "kendimi beğenmiyorum" gibi sözleri daha çok biçimiyle tanır, Türkçe harfsiz yazılanı ve büyük İ'yi anlar.
# patches.py sonundan exec ile çalışır.

# ---------------------------------------------------------------- Türkçe harfsiz yazım
# "kendimi begenmiyorum", "olmek istiyorum": yalnızca tanımak için harfler geri konur, mesaj yazıldığı gibi görünür.
# Kural: "kök:doğrusu"; kök sözcüğün başında aranır, $ ile biten yalnızca tam sözcükte. Uzun kök önce denenir.
p("r54-harf", """  function __soft(a, n) {
    let t = String(a ?? ``).trim().toLowerCase(),""", """  var __trKok =
      `gorunusum:görünüşüm gorunus:görünüş yakisikli:yakışıklı catliyor:çatlıyor yasindayim:yaşındayım yuzum:yüzüm yuzunu:yüzünü gozum:gözüm vucudum:vücudum seye:şeye sey:şey tirnak:tırnak dokuluyor:dökülüyor begen:beğen cirkin:çirkin degersiz:değersiz uzgun:üzgün igrenc:iğrenç agliyor:ağlıyor guzel:güzel degil:değil hic$:hiç cok$:çok gorun:görün gorunce:görünce yuz:yüz vucu:vücu goz:göz alti$:altı sac$:saç sacim:saçım sacl:saçl saci:saçı saca:saça kas$:kaş kaslar:kaşlar kasim:kaşım yagli:yağlı gunes:güneş bakim:bakım fondoten:fondöten kapatici:kapatıcı allik:allık aydinlat:aydınlat firca:fırça sampuan:şampuan dokul:dökül kivircik:kıvırcık kizil:kızıl kizar:kızar kirmizi:kırmızı kasin:kaşın yaniyor:yanıyor aciyor:acıyor sislik:şişlik sisti:şişti tahris:tahriş dokuntu:döküntü catl:çatl dudaklarim:dudaklarım dugun:düğün aksam:akşam gunluk:günlük gunaydin:günaydın urun:ürün oner:öner canta:çanta sirada:sırada almaliyim$:almalıyım alayim$:alayım yapmaliyim$:yapmalıyım yikama:yıkama yakis:yakış nasil:nasıl hazirl:hazırl ihtiyacim:ihtiyacım lazim:lazım tesekkur:teşekkür sagol:sağol nicin:niçin pahali:pahalı kac$:kaç yasinda:yaşında yasim:yaşım yasamak:yaşamak olmek:ölmek oldur:öldür canima:canıma hayatima:hayatıma kiy:kıy uzerinden:üzerinden degerlendir:değerlendir ozguven:özgüven isilti:ışıltı parlakli:parlaklı far$:far fari$:farı tiras:tıraş kucuk:küçük kucult:küçült estetig:estetiğ bosver:boşver karsi:karşı sari$:sarı sarisin:sarışın sikintili:sıkıntılı dogru:doğru misin$:mısın miyim$:miyim`
        .split(` `)
        .sort((e, t) => t.length - e.length)
        .map((e) => {
          let [t, n] = e.split(`:`);
          return [RegExp(`(^|[^a-zçğıöşü])` + t.replace(`$`, `(?=$|[^a-zçğıöşü])`), `g`), `$1` + n];
        }),
    __trTam = (e) => {
      // "İ" küçültülünce noktası ayrı bir işaret olarak kalır; kurallar düz "i" bekler
      let t = String(e ?? ``).replace(/İ/g, `i`);
      if (document.documentElement.lang !== `tr` || /[çğıöşüÇĞÖŞÜ]/.test(t)) return t;
      let r = t.toLowerCase();
      for (let [e, t] of __trKok) r = r.replace(e, t);
      return r.replace(/(var|lazım) mi(?=$|[^a-z])/g, `$1 mı`);
    },
    // Kendini beğenmeme: ana listede olmayan söyleyişler. Saç, cilt ve ürün hakkındaki şikâyet buraya girmez.
    __lowRe =
      /(^|[^a-zçğıöşü])(yüz|burn|vücud|beden|görünüş|görüntü|tip)[a-zçğıöşü]*(im|ım|um|üm)[iıuü] (hiç |çok |artık |pek )?(beğenmi|sevmi)|(^|\\\\s)(yüzüm|burnum|vücudum|görünüşüm|tipim) (çok |ne kadar |hiç )?(çirkin|iğrenç|berbat|güzel değil)|kendimi (hiç |çok |artık |pek )?(güzel|yakışıklı|çekici|iyi) (hissetmi|bulmu|görmü)|kendimden (nefret|tiksin|utan)|(^|\\\\s)(güzel|yakışıklı|çekici) değilim|iğrenç (görün|hissed|biri)|iğrencim|ayna(ya|lara) bak(mak iste|am[ıi]y|ınca (ağl|üzül|nefret|kötü|çirkin))|aynada .{0,20}(ağlı|nefret|utan)|(don.?t|do not|can.?t stand|dislike) ?(like |love )?(myself|how i look|the way i look|my (face|body|looks|appearance|nose))(?=$|[\\\\s,.!?])|(gefalle|mag) (mir|mich) (selbst )?nicht|mag mein (gesicht|aussehen) nicht|no me gusto(?=$|[\\\\s,.!?])|no me gusta mi (cara|cuerpo|aspecto|nariz)|(ne m.aime pas|n.aime pas mon (visage|corps|apparence|nez))|non mi piaccio|non mi piace il mio (viso|corpo|aspetto|naso)|não gosto (de mim|do meu (rosto|corpo|nariz)|da minha aparência)|не нравлюсь себе|не нравится мо[её] (лицо|тело)|لا أحب (نفسي|وجهي|شكلي)|不喜欢(我)?自己|不喜欢我的(脸|样子|长相)|自分(の顔|の見た目)?が好きじゃない|(내 얼굴|내 모습|내 외모)[이가]? ?(마음에 안|싫)|en pidä (itsestäni|kasvoistani|ulkonäöstäni|kehostani)|(gillar|tycker) inte (om )?(mig själv|mitt (ansikte|utseende)|min kropp)/;
  __softT.find((e) => e[0] === `low`)[1] = ((e) => ({ test: (t) => e.test(t) || __lowRe.test(t) }))(__softT.find((e) => e[0] === `low`)[1]);
  function __soft(a, n) {
    let t = __trTam(a).trim().toLowerCase(),""".replace("\\\\", "\\"))
p("r54-lost", """    if (__askOf(a)) return !1;
    let t = String(a ?? ``).trim().toLowerCase();
    return !(""", """    if (__askOf(a)) return !1;
    a = __trTam(a);
    let t = a.trim().toLowerCase();
    return !(""")
p("r54-ucretsiz", """    if (preset) return !1;
    let e = __soft(a);""", """    if (preset) return !1;
    let e = __soft(a);
    __askOf(a) || (a = __trTam(a));""")
p("r54-cevap", """    // 53: hassas konular her şeyden önce; hazır sorular bu süzgece girmez
""", """    __q || e.preset || (a = __trTam(a));
    // 53: hassas konular her şeyden önce; hazır sorular bu süzgece girmez
""")

# ---------------------------------------------------------------- daha sıcak cevap
# Tek cümle yerine altı şefkatli cevap; art arda aynısı çıkmaz.
p("r54-sicak", """      let r = __soft(a, n);
      if (r) return { text: r.text };""", """      let r = __soft(a, n);
      if (r && r.key === `low`) {
        __lowN = (__lowN + 1) % __lowTx.length;
        return { text: I(__lowTx[__lowN]) };
      }
      if (r) return { text: r.text };""")
p("r54-sicak-metin", """  function __soft(a, n) {""", """  var __lowTx = [
      `Come, let’s take a breath together first. Some days, looking in the mirror is really hard, and feeling this way is very human. But that voice isn’t the truth about you, it’s just the voice of a tired day.\\n\\nToday, treat yourself the way you’d treat your dearest friend. If they told you this, you’d hug them. You deserve that same kindness.\\n\\nIf this feeling comes often, tell someone you trust or a professional. You don’t have to carry it alone.`,
      `It can’t have been easy to write that. Thank you for telling me. Seeing yourself this way hurts, and I hear you.\\n\\nI’d like you to know this: your worth doesn’t fit in a mirror or in a single day. When the people who love you look at you, they aren’t looking for flaws, they see you.\\n\\nYou don’t need to change anything right now. If the feeling stays, opening up to someone you love or a professional can help.`,
      `I’m here, take your time. Looking at yourself this way hurts, and it was brave to say it.\\n\\nWhat you see in the mirror is only a very small part of you. Someone who loves you sees your smile, your voice, the way you care.\\n\\nToday, try to look at yourself through their eyes. If it gets heavy, tell someone you trust or a professional, and don’t carry it alone.`,
      `Come, let’s slow down a little. Feeling this way doesn’t mean something is wrong with you. Many of us are very hard on ourselves some days.\\n\\nIf someone you love told you what’s going through your mind right now, you’d hold their hand. Today, let that hand be for you.\\n\\nIf this feeling keeps coming back, someone you trust or a professional can walk beside you.`,
      `Thank you for telling me this. I can hear that it hurts.\\n\\nYou don’t have to feel beautiful today. Your worth was there before the mirror, and it will still be there after today.\\n\\nIf you like, send someone you trust one short line: “Today is a hard day.” If it’s often like this, a professional can be there for you too.`,
      `Take a breath, I’m here. A day when you don’t like yourself doesn’t make you any less lovable.\\n\\nFor today, put a little distance between you and the mirror, and talk to yourself as you would to your closest friend: gently, without hurry.\\n\\nIf the feeling doesn’t pass, tell someone you love or a professional. Asking for support is a way of caring for yourself too.`,
    ],
    __lowN = Math.floor(Math.random() * 6);
  function __soft(a, n) {""")
p("r54-eski-metin", """      low: `I’m sorry it feels heavy right now. Nothing about you needs fixing before you’re allowed to feel good. Something small can help today: a warm shower, a glass of water, a message to someone who likes you. If the feeling stays, talking to a doctor or someone you trust is a good step.`,""", """      low: ``, // metni __lowTx verir""")
