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
p("r54-sicak", """      low: `I’m sorry it feels heavy right now. Nothing about you needs fixing before you’re allowed to feel good. Something small can help today: a warm shower, a glass of water, a message to someone who likes you. If the feeling stays, talking to a doctor or someone you trust is a good step.`,""", """      low: `It can’t have been easy to write that. Thank you for telling me. Some days, looking in the mirror is really hard, and feeling this way is very human. But that voice isn’t the truth about you, it’s just the voice of a tired day.\\n\\nTreat yourself the way you’d treat your dearest friend. If they told you this, you’d hug them and hold their hand. Today, let that hand be for you. You deserve that same kindness.\\n\\nIf this feeling comes often, tell someone you trust or a professional. You don’t have to carry it alone.`,""")
