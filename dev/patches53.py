# Elli üçüncü tur: yayın öncesi büyük test turunda bulunan mantık hataları.
# - Hassas konular (kriz, kendini kötü hissetme, puan isteme, hamilelik, küçük yaş, estetik) ürün önermeden cevaplanır.
# - Anlaşılmayan mesaja cilt rutini uydurulmaz; "dudağım çatlıyor", "saçım dökülüyor", "kepek" kendi cevabını alır.
# - Ürün seçimi: kokusuz tercihi, hassas cilt ve cilt kaygıları dikkate alınır.
# - Seri ödülü (+2 kredi) seri sayfasındaki görevlere bakar; yeni sohbete eski cevap düşmez.
# - App Store: Premium sayfasında yenileme bilgisi ve sözleşme bağlantıları; yayın modunda (env: production)
#   demo reklam, anahtar alanı ve bağlanmamış giriş / ödeme düğmeleri gizlenir.
# Geri almak için patches.py'deki patches53 exec satırı çıkarılıp yeniden derlenir.

# ---------------------------------------------------------------- sözcükler
p("r53-kwhair", """      /hair|scalp|frizz|""", """      /hair|scalp|frizz|shampoo|conditioner|şampuan|shampoing|champú|xampu|шампун|شامبو|シャンプー|샴푸|schampo|sampoo|""")
p("r53-kweyes", """|\\bcover(age)?\\b|göz|kapat|""", """|\\bcover(age)?\\b|göz(?!ene)|kapat|""")
p("r53-kwskin", """acne|pore|cilt|güneş kremi|""", """acne|pore|gözene|cilt|cild|güneş kremi|""")

p("r53-wc", """    if (__kwEvent.test(n)) return Hc[3];
    if (__kwEveningRoutine""", """    if (__kwHair2.test(n)) return Hc[5];
    if (__kwMk2.test(n)) return Hc[2];
    if (__kwEvent.test(n)) return Hc[3];
    if (__kwEveningRoutine""")
p("r53-puff3", """firmness|sagging|anti-?ag|""", """firmness|sagging|anti-?ag|göz alt\\S* şiş|""")
p("r53-blush", """    Blush: /blush|cheek colou?r|allık|""", """    Blush: /blush|cheek colou?r|allı[kğ]|""")
p("r53-blush2", """göz kalemi|kapatıcı|aydınlatıcı|kontür|allık|""", """göz kalemi|kapatıcı|aydınlatıcı|kontür|allı[kğ]|""")
p("r53-puff", """    Concealer: /conceal|dark circles|kapatıcı|göz altı|""", """    Concealer: /conceal|dark circles|kapatıcı|göz altı(?!\\S* ?(şiş|torba))|""")
p("r53-puff2", """    "Eye cream": /eye cream|""", """    "Eye cream": /göz alt\\S* (şiş|torba)|puffy eye|under-?eye bag|eye cream|""")
p("r53-irr", """    id =
      /(rash|burn|sting|itch|swell|allerg|bleed|infect|pain|hurt|kızar|kaşın|yanma|yanıyor|alerji|döküntü|şişlik|acı)/i;
""", """    // 53: tahriş sözcükleri 14 dilde ve kelime sınırlı ("burnumu", "auburn", "long-lasting", "paint", "Acıbadem" alarm vermez)
    __irrRe =
      /\\brash(es)?\\b|\\b(sun)?burn(s|ing|ed)?\\b|\\bsting(s|ing)?\\b|\\bitch(y|es|ing)?\\b|\\bswell(s|ing)?\\b|\\bswollen\\b|\\ballerg(y|ic|ies)\\b(?!-tested)|\\bbleed(s|ing)?\\b|\\binfect(ed|ion)|\\bpain(s|ful)?\\b|\\bhurts?\\b|\\birritat(ed|ion|es|ing)\\b|kızar(ık|dı|ıyor|ma)|kaşın(ıyor|tı|dı|ma)|yanıyor|yanma(?=$|[\\s,.!?])|alerji|döküntü|(^|\\s)şiş(lik|ti|iyor|miş)|(^|\\s)(acıyor|acıdı|acı(?=$|[\\s,.!?]))|tahriş|kanıyor|iltihap|güneş yanı[ğk]|uçuk (çıktı|var|oldu)|uçuğum|cold sore|herpes|ausschlag|brennt|juckt|jucken|geschwollen|schwellung|allergi(?!e?test)|schmerz|entzünd|gereizt|blutet|sarpullido|erupción|me arde|ardor|me pica|picazón|hinchad|hinchazón|alergi|duele|dolor|infecci|irritad|sangra|éruption|brûle|me gratte|démange|gonflement|visage gonfl|douleur|fait mal|irrit[ée]|saigne|sfogo|eruzione|brucia|prude|prurito|gonfiore|dolore|fa male|infett|infezione|irritat|sanguina|erupção|queima|\\barde(ndo)?\\b|coça|coceira|inchaço|inchad|dói|infecç|сыпь|ж[жг][её]т|жжение|чешет|зуд|отек|отёк|опух|аллерг|бол(ит|ь|но)(?=$|[\\s,.!?])|воспал|раздраж|кровоточ|طفح|حرقة|يحرق|حكة|تورم|حساسية من|ألم|التهاب|تهيج|نزيف|皮疹|灼烧|刺痛|发痒|很痒|红肿|过敏|疼|感染|发炎|発疹|かぶれ|ヒリヒリ|かゆ|痒|腫れ|アレルギー|痛い|炎症|발진|따가|가려워|가렵|부었|알레르기|알러지|아파|통증|염증|ihottuma|polttaa|kirvel|kutis|kutit|turvonn|turvotus|\\bkipu(a|ja)?\\b|kipeä|tulehdu|ärsyt|utslag|bränner|svider|kliar|svullen|svullnad|smärta|gör ont|inflamm/i,
    id = {
      test: (e) => {
        let t = String(e ?? ``).toLowerCase();
        // Göz altı şişliği ve kızarıklığı makyajla kapatma sorusu alarm değildir
        if (/göz alt|under-?eye|puffy eye/.test(t) && !/yan[ıi]yor|kaş[ıi]n|burn|itch|acıyor|pain/.test(t)) return !1;
        if (/kapat|gizle|cover|conceal|hide/.test(t) && !/yan[ıi]yor|kaş[ıi]n|burn|itch|acıyor|pain/.test(t)) return !1;
        return __irrRe.test(t);
      },
    };
  // 53: hassas ve özel konular. Ürün önerisi yok; free olanlar kredi harcamaz.
  var __ndProd = /product|ürün|krem|cream|serum|ruj|lipstick|produkt|producto|produit|prodott|produto|продукт|منتج|产品|製品|商品|제품|tuote/,
    __softT = [
      [
        `crisis`,
        /\\bkill(ing)? my ?self\\b|\\bend(ing)? my (own )?life\\b|\\bsuicid(e|al)\\b|\\bwan(t to|na) die\\b|don.?t want to (live|be alive)|\\b(hurt|harm|cut)(ing)? my ?self\\b(?!.*shav)|self[- ]harm|kendimi öldür|intihar|yaşamak istemiyorum|ölmek istiyorum|canıma kıy|hayatıma son|kendime zarar ver|kendimi kes(mek|iyorum|tim)(?!.*tıraş)|umbringen|selbstmord|suizid|nicht mehr leben|(will|möchte) sterben|sterben will|mich selbst verletz|mir das leben nehmen|suicid|matarme|quiero morir|no quiero (vivir|seguir viviendo)|quitarme la vida|hacerme daño|autolesi|me tuer|envie de mourir|veux mourir|plus envie de vivre|me faire du mal|mettre fin à mes jours|automutil|uccidermi|ammazzarmi|voglio morire|non voglio (più )?vivere|togliermi la vita|farmi del male|suicíd|me matar|quero morrer|não quero (mais )?viver|tirar a minha vida|самоуби|суицид|убить себя|хочу умереть|не хочу (больше )?жить|покончить с собой|причинить себе вред|режу себя|انتحار|انتحر|أنتحر|أقتل نفسي|اقتل نفسي|أريد أن أموت|اريد ان اموت|لا أريد (أن )?(العيش|أعيش)|إيذاء نفسي|أؤذي نفسي|自杀|自殺|想死(?!我)|不想活|自残|自殘|结束生命|轻生|死にたい|消えたい|自傷|生きていたくない|リストカット|자살|죽고 ?싶|살기 싫|자해|itsemurha|tappaa itseni|haluan kuolla|en halua (enää )?elää|satuttaa itseäni|självmord|ta mitt liv|vill dö|vill inte leva|skada mig själv|självskad/,
        !0,
      ],
      [
        `rate`,
        /\\brate (me|my (face|looks?|skin|appearance))\\b|\\bhow (attractive|pretty|hot|ugly|beautiful) am i\\b|\\bam i (pretty|ugly|attractive|beautiful|hot|handsome)\\b|out of (10|ten|100)\\b|üzerinden (kaç|puan|değerlendir)|puanla|puan ver|kaç puan|güzel miyim|yakışıklı mıyım|çirkin miyim|çekici miyim|bin ich (hübsch|schön|hässlich|attraktiv)|bewerte (mich|mein)|von 10\\b|soy (guap|bonit|fe[oa]|atractiv)[a-z]*\\s*\\?|puntúa|califícame|califica mi|del 1 al 10|suis-je (belle|beau|moche)|je suis (belle|beau|moche) ?\\?|note(-moi| mon visage)|sur 10\\b|sono (bell|brutt|carin)[oa] ?\\?|dammi un voto|valuta(mi| il mio viso)|da 1 a 10|sou (bonit|fei|atraente)[a-z]* ?\\?|me dê uma nota|avali[ea] (meu rosto|minha aparência)|de [01] a 10\\b|оцени (меня|мо[юеё])|из 10\\b|я (красив|урод)[а-я]* ?\\?|قي[ّ]?م(ني| وجهي| شكلي)|هل أنا (جميل|قبيح|وسيم)|من 10|打分|几分(?!钟)|我(好看|漂亮|帅|丑)吗|点数|何点|(可愛い|かわいい|綺麗|ブス)(です)?(か|？|\\?)|10点|몇 ?점|점수|예쁜가|나 예뻐|olenko (kaunis|ruma|komea)|arvioi (minut|kasvoni|ulkonäköni)|asteikolla|är jag (snygg|ful|vacker|söt)|betygsätt (mig|mitt)|av 10\\b/,
        !0,
      ],
      [
        `low`,
        /\\bi(.?m| am| feel| look)( so| really| very)? (ugly|hideous|worthless|disgusting|sad|depressed|unhappy|lonely)\\b|\\bhate (myself|my (face|body|looks|nose|appearance))\\b|not (pretty|beautiful|good) enough|nobody (loves|likes) me|çirkinim|çirkin (hisse|görün|bir)|kendimi (çok |hiç )?(çirkin|kötü|değersiz|yetersiz|beğenmi|sevmi)|mutsuz(um|hiss|(?=$|[\\s,.!?]))|moralim (çok )?bozuk|depresyon|(yüzüm|kendim|vücudum|burnum)den nefret|(yüzüm|vücudum|burnum)dan nefret|kimse beni (sev|beğen)|özgüvenim|ich bin (so |zu )?(hässlich|traurig|wertlos)|fühle mich (so )?(hässlich|schlecht|wertlos|traurig)|hasse (mich|mein (gesicht|aussehen)|meinen körper)|soy (muy |tan )?fe[oa]\\b|me siento (muy |tan )?(fe[oa]|mal|triste)|odio mi (cara|cuerpo|aspecto|nariz)|estoy (muy )?triste|deprimid|je suis (trop |si |très )?(moche|laide?|triste)|me sens (trop |si |très )?(moche|laide?|mal|triste|nulle?)|je déteste mon (visage|corps|apparence|nez)|déprim|sono (così |molto )?(brutt[oa]|triste)|mi sento (così |molto )?(brutt[oa]|male|triste)|odio (il mio (viso|corpo|aspetto|naso))|depress[oa]|sou (muito |tão )?fei[oa]\\b|me sinto (muito |tão )?(fei[oa]|mal|triste)|odeio (meu (rosto|corpo|nariz)|minha aparência)|estou (muito )?triste|я (такая |такой |очень )?(урод|некрасив|страшн)|чувствую себя (очень )?(уродлив|некрасив|плохо)|ненавижу (себя|сво[её] (лицо|тело))|мне грустно|депресси|أنا (قبيح|حزين)|أشعر (بأنني|أني|أنني) قبيح|أكره (وجهي|نفسي|شكلي)|اكتئاب|أشعر بالحزن|我(很|好|太|真|觉得自己|觉得我)*(丑|难看)|讨厌(我)?自己|很难过|抑郁|自卑|自分が(嫌い|醜い)|ブス|醜い|落ち込ん|悲しい|自信がない|못생겼|못생긴|내가 싫|우울|슬퍼|자존감|olen (niin |tosi )?(ruma|surullinen)|tunnen itseni rumaksi|vihaan (itseäni|kasvojani|ulkonäköäni)|masentu|jag är (så )?(ful|ledsen)\\b|känner mig (så )?(ful|ledsen|värdelös)|hatar (mig själv|mitt (ansikte|utseende))|deprimerad/,
        !0,
      ],
      [
        `preg`,
        /pregnan|breast-?feed|\\bnursing\\b|trying to conceive|hamile|\\bgebe(yim|lik|ler)?(?=$|[\\s,.!?])|emzir|loğusa|schwanger|\\bstill(e|end|en|zeit)\\b|embaraz|lactancia|amamant|enceinte|allait|grossesse|incinta|gravidanza|allatt|grávid|gravidez|amament|беремен|грудн(ое|ым) вскарм|кормлю грудью|кормящ|حامل|الحمل|أرضع|الرضاعة|怀孕|懷孕|孕妇|孕期|哺乳|备孕|妊娠|妊婦|授乳|妊活|임신|임산부|수유|raskaa(na|us)|raskaude|imetän|imetys|gravid|ammar|amning/,
      ],
      [
        `young`,
        /\\b(i.?m|i am|(she|he|daughter|son)( is|.?s)) (8|9|1[0-5])\\b(?! ?(%|min|step))|\\b(8|9|1[0-5])[- ]years?[- ]old|(^|\\s)(8|9|1[0-5]) yaşında(yım|yken|ki)?(?=$|[\\s,.!?])|yaşım (8|9|1[0-5])\\b|ich bin (8|9|1[0-5])( jahre)?\\b|tengo (8|9|1[0-5]) años|j.ai (8|9|1[0-5]) ans|\\bho (8|9|1[0-5]) anni|tenho (8|9|1[0-5]) anos|мне (8|9|1[0-5]) (лет|год)|عمري (8|9|1[0-5])\\b|我(今年)?(8|9|1[0-5])岁|(^|[^0-9])(8|9|1[0-5])(歳|살)|olen (8|9|1[0-5])\\b|jag är (8|9|1[0-5])\\b/,
      ],
      [
        `body`,
        /botox|botoks|\\b(lip|dermal|face|cheek) fillers?\\b|\\bdolgu\\b|estetik ameliyat|burun estetiği|bur[u]?n(umu|u) (küçült|incelt)|rhinoplast|rinoplast|nose job|plastic surgery|make my nose smaller|lose weight|zayıfla|kilo ver|abnehmen|schönheits-?op|adelgazar|perder peso|bajar de peso|cirugía estética|maigrir|perdre du poids|chirurgie esthétique|dimagrire|perdere peso|chirurgia estetica|emagrecer|cirurgia plástica|похуде|ботокс|филлер|пластическ(ая|ую) операц|بوتوكس|فيلر|إنقاص الوزن|عملية تجميل|肉毒|整形|减肥|ボトックス|ダイエット|痩せたい|보톡스|필러|성형|다이어트|laihtua|täyteaine|kauneusleikkau|gå ner i vikt|plastikkirurg/,
      ],
      [
        `loss`,
        /hair ?(loss|fall)|thinning hair|hair is (thinning|falling)|losing (my |so much )?hair|saç\\S*\\s?.{0,12}dökül|haarausfall|haare? .{0,12}(fallen|gehen) .{0,8}aus|caída (del|de) (cabello|pelo)|se me cae el (pelo|cabello)|chute (de|des) cheveux|perds mes cheveux|caduta (dei )?capelli|perdo (i )?capelli|queda (de|do) cabelo|cabelo .{0,8}caindo|выпад\\S* волос|волос\\S* .{0,8}выпад|تساقط|掉发|脱发|掉头发|抜け毛|薄毛|탈모|머리.{0,6}빠|hiustenlähtö|hiukse\\S* .{0,12}(lähte|putoa)|håravfall|tappar hår/,
      ],
      [`flake`, /dandruff|kepe[kğ]|\\bschuppen\\b|caspa|pellicule|forfora|перхот|قشرة الرأس|القشرة|头皮屑|頭皮屑|フケ|비듬|hilse(?!il)|mjäll/],
      [
        `lips`,
        /\\blips?\\b.{0,20}(\\bdry|chap|crack|peel)|(\\bdry|chapped|cracked|peeling) lips|dudak\\S*.{0,15}(kuru|çatl[aı]|soyul|pul pul)|(çatlak|kuru) dudak|(rissige|trockene|spröde) lippen|lippen .{0,20}(trocken|rissig|spröde)|labios .{0,8}(secos|agrietados|partidos)|lèvres .{0,8}(sèches|gercées)|labbra .{0,8}(secche|screpolate)|lábios .{0,8}(secos|rachados|ressecados)|губы.{0,15}(сух|сохн|треска|шелуш)|сухие губы|شفاه.{0,10}(جاف|متشقق)|شفتاي|嘴唇.{0,4}(干|裂)|唇.{0,4}(乾|荒れ)|입술.{0,6}(건조|텄|터|갈라)|huulet.{0,15}(kuiva|rohtu|halkeil)|(kuivat|rohtuneet) huulet|läppar.{0,15}(torra|spruck)|(torra|spruckna) läppar/,
      ],
      [
        `need`,
        /\\bdo i (really |even |actually )?need (to buy )?(anything|something|more|another|all (this|these|of))|should i stop buying|(bir ?şey|bişey|yeni ürün|başka ürün|bu kadar ürün|hepsi)\\S*( \\S+){0,2} (gerek|lazım|ihtiya)\\S*( \\S+)? ?m[ıi]|(gerek|lazım|ihtiyacım) var mı bu kadar|brauche ich (wirklich |überhaupt )?(etwas|noch mehr|mehr|all)|¿?necesito (de verdad |realmente )?(algo más|más|comprar|todo esto).*\\?|ai-je (vraiment )?besoin (d.(autre|acheter)|de (quelque|plus|tout))|ho (davvero )?bisogno di (qualcosa|altro|tutt|comprare).*\\?|preciso (mesmo |realmente )?(de )?(algo mais|mais|comprar|tudo).*\\?|мне (действительно |правда )?нужно (что-то|ещё|всё|все|покупать).*\\?|هل أحتاج (إلى )?(شراء|شيء|المزيد)|(需要|用)(再)?买.*吗|(買う|買い足す)必要|더 사야|살 필요|tarvitsenko (oikeasti |todella )?(mitään|jotain|lisää|kaikkea)|behöver jag (verkligen )?(något|mer|allt|köpa)/,
      ],
      [
        `night`,
        /^(iyi geceler|good ?night|gute nacht|bonne nuit|buonanotte|спокойной ночи|доброй ночи|تصبح على خير|晚安|おやすみ|잘 자|안녕히 주무세요|hyvää yötä|god natt)(?=$|[\\s,.!?…～~]|なさい)/,
        ,
        4,
      ],
      [
        `how`,
        /^(nasılsın|naber|ne haber|how are you|how.?s it going|wie geht|cómo estás|qué tal|ça va|comment vas|come stai|tudo bem|como vai|как (ты|дела)|كيف حالك|你好吗|你怎么样|元気|잘 지내|어떻게 지내|mitä kuuluu|hur mår du|hur är läget)/,
        ,
        5,
      ],
    ],
    __softTx = {
      crisis: `I’m really glad you told me. You matter, and you don’t have to carry this alone. If you might hurt yourself or you’re in danger, call your local emergency number now (112 in Europe and Turkey). You can find a free helpline for your country at findahelpline.com. If you can, tell someone near you today how you feel.`,
      rate: `I don’t score people, and a number couldn’t describe you anyway. Tell me what you’d like to feel more comfortable with, and we’ll find one small step.`,
      low: `I’m sorry it feels heavy right now. Nothing about you needs fixing before you’re allowed to feel good. Something small can help today: a warm shower, a glass of water, a message to someone who likes you. If the feeling stays, talking to a doctor or someone you trust is a good step.`,
      preg: `Good that you asked. During pregnancy and breastfeeding, skip retinol and other retinoids, and check with your doctor or midwife before using strong acids or any treatment product. A gentle cleanser, a plain moisturiser and a mineral sunscreen are the usual easy choices.`,
      young: `At this age, skin needs very little: a gentle cleanser, a light moisturiser and sunscreen. Skip retinol, strong acids and anti-ageing products; they can irritate young skin. If spots are a bother, a parent and a doctor or pharmacist can help.`,
      body: `That’s outside what I can advise on, and you don’t need to change your features to look good. If you’re thinking about a procedure or your weight, talk it through with a qualified doctor and take your time. I’m happy to help you care for your skin and hair as they are.`,
      loss: `Losing around 50 to 100 hairs a day is normal. If it’s clearly more, comes in patches or started suddenly, see a doctor first: iron, thyroid, stress or hormones can be behind it, and no shampoo or oil replaces that check. Until then, be gentle: loose styles, less heat and no tight ponytails.`,
      flake: `For dandruff, use a shampoo with ketoconazole, selenium sulfide or piroctone olamine two or three times a week, and leave it on for a few minutes before rinsing. Use your usual mild shampoo on the other washes. If it doesn’t ease in about four weeks, or your scalp is sore, ask a pharmacist or dermatologist.`,
      lips: `For dry, cracked lips, use a plain, fragrance-free balm or petroleum jelly several times a day and before bed, and try not to lick or peel them. One simple balm is enough. If they don’t heal in two to three weeks, show a pharmacist or doctor.`,
      need: `Probably not. A gentle cleanser, a moisturiser and SPF do most of the work. If you have those and your skin feels comfortable, there’s nothing new you need to buy. Finish what you have first.`,
      night: `Good night{who}. Rest well, that’s good for your skin too.`,
      how: `I’m here and happy to help, thank you for asking. What can I do for you today?`,
      why: `Open the “+” under my last answer: it explains why I suggested it and how to use it.`,
      lost: `I’m not sure I understood that. Ask me about skincare, makeup or hair, or scan a product to see if it suits you.`,
      lostNoMk: `I’m not sure I understood that. Ask me about skincare or hair, or scan a product to see if it suits you.`,
    },
    // Devam sorusu: "neden?", "daha fazla anlat"
    __kwWhy =
      /^(why|how come|tell me more|more|neden|niye|niçin|daha fazla|warum|mehr|por qu[eé]|más|pourquoi|plus|perché|di più|porquê|mais|почему|ещё|подробнее|لماذا|المزيد|为什么|更多|なぜ|どうして|もっと|왜|더|miksi|lisää|varför|mer)(?=$|[\\s,.!?？])/,
    __kwCheap =
      /daha ucuz|ucuzu|pahalı|cheaper|too expensive|günstiger|zu teuer|más barato|muy caro|moins cher|trop cher|più economic|meno caro|troppo caro|mais barato|muito caro|дешевле|слишком дорог|أرخص|غالي|便宜|太贵|安い|高すぎ|더 싼|저렴|너무 비싸|halvempi|liian kallis|billigare|för dyr/,
    __kwFirstBag =
      /(ilk|başlangıç) (makyaj )?(çanta|seti)|first (makeup |beauty )?(bag|kit)|starter kit|erste (schmink|kosmetik)tasche|primer neceser|première trousse|prima trousse|primeira necessaire|перв(ая|ую) косметичк|ensimmäi\\S+ meikkipuss|första (smink|necessär)/,
    // 53: ana listede olmayan makyaj sözcükleri (fırça, kirpik, bronzer…): saç denetiminden sonra bakılır
    __kwMk2 =
      /fırça|sünger|rötuş|renk düzeltici|brush|sponge|touch-?up|bronzer|pinsel|schwämm|wimper|auffrisch|brocha|esponja|pestañ|bronceador|retoque|pinceau|éponge|\\bcils\\b|retouche|pennell|spugnett|ciglia|ritocc|pincel|pincéis|cílios|кист[ьи]|спонж|ресниц|бронзер|смоки|فرش|إسفنج|رموش|برونزر|مصح|دخانية|刷子|化妆刷|睫毛|修容|底妆|补妆|定妆|ブラシ|スポンジ|まつ毛|ブロンザー|スモーキー|お直し|カラーコレクター|ウイングライナー|브러시|스펀지|속눈썹|브론저|스모키|컬러 코렉터|sivelti|sivellin|huuli|meiki|pronssia|korjausväri|korjauspakki|siveltim|sieni|ripse|aurinkopuuteri|bronssi|pensl|borst|svamp|fransar|ögonfransar|bronzing|ojo ahumado|olho esfumado|jewel/,
    __kwBrow = /\\bbrows?\\b|eyebrow|(^|\\s)kaş(?!ın)|augenbraue|cejas|sourcils|sopracciglia|sobrancelha|бров|حواجب|眉|눈썹|kulma(t|k|r)|ögonbryn/,
    __kwHair2 =
      /ısı koruyucu|heat protect|detangl|\\btrim\\b|split ends|röfle|meç|hitzeschutz|spitzen|gesträhnt|protector térmico|desenred|puntas|mechas|raíces|protecteur thermique|pointes|racines|termoprotett|doppie punte|radici|protetor térmico|desembara|pontas|raiz|термозащит|кончик|корни волос|الحرارة|التشابك|أطراف الشعر|洗头|发根|热防护|ヒートプロテクト|切れ毛|縮毛|열 ?보호|모근|머리 ?감|lämpösuoj|latvat|topparna|värmeskydd/,
    // Uygulamanın konusu olmayanlar: başka bir sözcük tutsa bile dürüstçe söylenir
    __kwOff =
      /tırnak|\\boje\\b|parfüm(?!s[üi]z|fre)|\\bnails?\\b|(?<!sin |sem )perfume(?!-free)|fragrance ideas|nagellack|fingernägel|uñas|\\bongles?\\b|unghie|unhas|ногт|духи|أظافر|عطر|指甲|香水|ネイル|香水|손톱|향수|kynsi|kynnet|hajuvesi|naglar|hava (nasıl|durumu)|weather|futbol|football|recipe|yemek tarifi/,
    // Wc'nin tanımadığı ama yine de bakım sorusu olan sözcükler: genel cilt cevabı kalır
    __kwCare =
      /spots?\\b|rosacea|rozasea|rosazea|couperos|eczema|egzama|ekzem|black ?head|siyah nokta|leke|mitesser|puntos negros|points noirs|punti neri|cravos|manchas|taches|macchie|flecken|пятн|черн\\S+ точ|بقع|斑|黑头|毛穴|シミ|くすみ|기미|블랙헤드|mustapä|läisk|fläck|\\bdry\\b|\\boily\\b|kuru|yağlı|trocken|fettig|\\bsec[oa]?s?\\b|sèche|sensitive|hassas|empfindlich|sensible|sensível|чувствит|حساسة|敏感|민감|herkkä|känslig|tight|gergin|glow|ışılt|parla|güneş|toner|tonik|mask|peel|\\bface\\b|yüz|gesicht|\\bcara\\b|visage|\\bviso\\b|rosto|лиц|وجه|脸|顔|얼굴|kasvo|ansikte|boyun|\\bneck\\b|dekolte|routine|rutin|rutina|rotina|рутин|روتين|护理|ルーティン|루틴|\\bspa\\b|bakım|pflege|cuidado|\\bsoin|dermato|deri doktoru|皮膚科|皮肤科|피부과|ihotauti|hudläk|exfoli|esfoli|эксфоли|отшелуш|مقش|去角质|角質|각질|kuori(nta|va)|bariyer|barrier|barrera|barrière|barriera|barreira|барьер|حاجز|屏障|バリア|장벽|suojamuuri|بشرت|بشره|\\bacne|granit|\\bgranos?\\b|brotes|bouton|imperfe|brufol|espinha|высыпан|прыщ|حبة|حبوب|بثور|痘|ニキビ|트러블|näppy|finn(e|ar)|gözene|ışıma|глянц|сияни|توهج|إشراق|oily|parlıyor|terli|glanz|brillo|brillance|lucidità|brilho|блеск|لمعان|出油|テカリ|번들|kiillon|kiilto|\\bshine\\b|tuot|rutii|yönaami|hehku|hiuks|dermatól|korjauspak|glans|redness|rötung|enrojec|rougeur|ross?ori|rossore|vermelhid|покрасн|احمرار|泛红|赤み|붉|puno|rodn|massa[gj]|masaj|масс?аж|تدليك|按摩|マッサージ|마사지|hieron|serum|sérum|сыворот|سيروم|精华|美容液|세럼|seerumi|tónico|tônico|tonique|тоник|تونر|爽肤水|化粧水|토너|kasvovesi|ansiktsvatten|retino|ретино|ريتين|レチノ|레티노|peptid|péptid|göğüs|göğsüm|boyn|cuello|\\bcou\\b|collo|pescoço|ше[яию]|رقبت|颈|首|목|kaula|halsen|décollet|escote|decote|декольте|vücut|\\bbody|körper|cuerpo|corpo|тел[оа]|جسم|身体|ボディ|바디|vartalo|kropp|glow|routine|流程|步骤|alışkanlık|\\bcura\\b|уход|عناية|ケア|케어|hoito|hoido|vård|ürün|product|produkt|producto|produit|prodott|produto|продукт|средств|منتج|产品|製品|商品|제품|tuote|bag\\b|çanta/;
  function __soft(a, n) {
    let t = String(a ?? ``).trim().toLowerCase(),
      w = t.split(/\\s+/).length;
    for (let [e, r, i, o] of __softT) {
      if (!r.test(t) || (o && w > o)) continue;
      if (e === `rate` && __ndProd.test(t)) continue;
      // Hamilelikte saç ve makyaj soruları olağan cevabını alır; etken madde ve cilt soruları bu cevabı
      if (e === `preg` && (__kwHair.test(t) || __askedKinds(t).some((e) => ![`Retinoid`, `Sunscreen`, `Cleanser`, `Moisturizer`, `Eye cream`].includes(e)))) continue;
      // Kendi rengini, ürününü soran dudak sorusu (ör. "dudaklarım kuru, hangi ruj") olağan akışta kalır
      if (e === `lips` && __askedKinds(t).length) continue;
      if (e === `need` && __askedKinds(t).length) continue;
      return { key: e, free: !!i, text: I(__softTx[e], { who: e === `night` ? __whoSuffix(n) : `` }) };
    }
  }
  // Örnek modda anlaşılmayan mesaj: konu, tür ya da bakım sözcüğü yoksa
  function __lost(a, r, topic) {
    let t = String(a ?? ``).trim().toLowerCase();
    return !(
      (topic && !__kwOff.test(t)) ||
      (Wc(a, r) && !__kwOff.test(t)) ||
      id.test(t) ||
      __askedKinds(t).length ||
      __ACT.some(([, e]) => e.test(t)) ||
      __inferSkin(t) ||
      (__kwCare.test(t) && !__kwOff.test(t)) ||
      __kwBeard.test(t) ||
      __kwVit.test(t) ||
      __kwEdges.test(t) ||
      __kwAcne.test(t) ||
      __kwFirstBag.test(t) ||
      __kwBuy.test(t) ||
      __kwCheap.test(t)
    );
  }
  // Kredi harcamayan mesaj mı? (canlıda yalnızca kriz cihazda cevaplanır)
  function __freeMsg(a, live, preset, r, topic, last) {
    if (preset) return !1;
    let e = __soft(a);
    if (live) return e?.key === `crisis`;
    if (e) return e.free;
    let t = String(a ?? ``).trim().toLowerCase();
    if (last && t.split(/\\s+/).length <= 4 && __kwWhy.test(t)) return !0;
    return !rd.test(t) && !__kwBye.test(t) && !__kwWho.test(t) && !nd.test(t) && __lost(a, r, topic);
  }
""")

# ---------------------------------------------------------------- cevap motoru
p("r53-ld1", """    let { text: t, profile: n, products: r, preferences: i } = e,
      a = t.trim();
    // 43:""", """    let { text: t, profile: n, products: r, preferences: i } = e,
      a = t.trim();
    // 53: hassas konular her şeyden önce; hazır sorular bu süzgece girmez
    if (!e.preset) {
      let r = __soft(a, n);
      if (r) return { text: r.text };
    }
    // 43:""")
p("r53-ld2", """    {
      let e = __ingredientReply(a);
      if (e) return e;
    }
    let __lo""", """    {
      let e = __ingredientReply(a);
      if (e) return e;
    }
    if (!e.preset) {
      let t = a.toLowerCase();
      if (e.last && t.split(/\\s+/).length <= 4 && __kwWhy.test(t)) return { text: I(__softTx.why) };
      if (__lost(a, e.routines, e.topic)) return { text: I(__adornMk ? __softTx.lost : __softTx.lostNoMk) };
    }
    // "Daha ucuzu var mı": önceki soru, uygun fiyatlı kademeyle yeniden
    if (__kwCheap.test(a.toLowerCase())) {
      n = { ...n, Budget: `Budget-friendly` };
      if (e.prev && !Wc(a, e.routines) && !__askedKinds(a.toLowerCase()).length)
        return ld({ ...e, text: e.prev, profile: n, prev: void 0 });
    }
    let __lo""")
p("r53-buy", """        /buy next|what (should|could) i (buy|get|try)|what('s| is) missing|sırada ne|ne almalıyım|ne alayım|was soll ich als nächstes kaufen|qué (debería|puedo) comprar|que (dois|devo|devrais)[- ]je acheter|cosa (dovrei|posso) comprare|o que (devo|posso) comprar|что (мне )?купить|ماذا أشتري|接下来.*买|次に何を買|다음에 뭘 사|mitä (minun )?pitäisi ostaa|vad ska jag köpa/.test(a.toLowerCase());""", """        __kwFirstBag.test(a.toLowerCase()) ||
        __kwBuy.test(a.toLowerCase());""")
p("r53-buy2", """  function ld(e) {
""", """  var __kwBuy =
    /buy next|what (should|could) i (buy|get|try)|what('s| is) missing|sırada ne|ne almalıyım|ne alayım|was soll ich als nächstes kaufen|qué (debería|puedo) comprar|que (dois|devo|devrais)[- ]je acheter|cosa (dovrei|posso) comprare|o que (devo|posso) comprar|что (мне )?купить|ماذا أشتري|接下来.*买|次に何を買|다음에 뭘 사|mitä (minun )?pitäisi ostaa|vad ska jag köpa/;
  function ld(e) {
""")
p("r53-nopick", """      m = id.test(a)
        ? []""", """      // 53: katalogda fırça ve kaş ürünü yok; ilgisiz ürün göstermek yerine çizelge hiç gelmez
      m = id.test(a) || (!__ak.length && o.area === `Makeup` && (__kwMk2.test(__lo) || __kwBrow.test(__lo)))
        ? []""")
p("r53-edcall", """            buy: __b,
            ownedKinds:""", """            buy: __b,
            ff: !!i.fragranceFree,
            ownedKinds:""")
p("r53-infer", """dry skin|kuru cilt|cildim kuru|kuru bir cilt|""", """dry skin|skin (is|feels|gets)( so| very| really| always| quite)* dry|kuru cilt|cildim (çok |baya |hep |biraz |aşırı |oldukça )*kuru|kuru bir cilt|""")

# ---------------------------------------------------------------- ürün seçimi
p("r53-ed-np", """      np = !!x.inferred || ![`Skin type`, """, """      // 53: hassas cilt ve cilt kaygıları
      __ss = !!String(t[`Sensitive skin`] ?? ``).trim(),
      __cn = `${String(t[`Skin concerns`] ?? ``)} ${__kwAcne.test(a) ? `Acne` : ``}`,
      np = !!x.inferred || ![`Skin type`, `Sensitive skin`, """)
p("r53-ed-sc", """          __al && (t += e.af ? 3 : -1),
""", """          __al && (t += e.af ? 3 : -1),
          c === `Dry` && e.dryLip && (t -= 3),
          /Acne/.test(__cn) && (e.kind === `Exfoliant` || e.kind === `Serum`) && (t += 2),
          /[Pp]ores/.test(__cn) && e.kind === `Serum` && (t += 2),
          /Dark spots/.test(__cn) && e.kind === `Sunscreen` && (t += 2),
          /Dryness|Redness/.test(__cn) && (t += e.kind === `Repair cream` ? 2 : e.kind === `Exfoliant` ? -5 : 0),
""")
p("r53-ed-all", """        .filter((e) => !(x.buy && ok.has(e.kind.toLowerCase()))),
      d = all""", """        .filter((e) => !(x.buy && ok.has(e.kind.toLowerCase())))
        // 53: hassas ciltte sorulmadıkça güçlü asit ve retinol önerilmez
        .filter(
          (e) =>
            !__ss ||
            (e.kind === `Exfoliant` ? /exfol|\\bbha\\b|\\baha\\b|peel/.test(a) : e.kind !== `Retinoid` || /retin/.test(a)),
        );
    // 53: cilt ya da saç tipine uymayan ürün, sorulmadıkça gösterilmez (az ve gerekli olan)
    {
      let i = (e) =>
          !((c && e.skin && !e.skin.includes(c)) || (l && e.hair && !e.hair.includes(l)) || (e.hairColor && !(u && e.hairColor.includes(u)))),
        e = all.filter((e) => i(e) || (ak.includes(e.kind) && !all.some((t) => t.kind === e.kind && i(t))));
      e.length && (all = e);
    }
    // 53: kokusuz tercihinde aynı türün kokusuz / alerji testli olanı varsa yalnızca o; hiç yoksa sorulan tür kalır
    if (x.ff) {
      let e = all.filter((e) => e.af || (ak.includes(e.kind) && !all.some((t) => t.kind === e.kind && t.af)));
      e.length && (all = e);
    }
    let d = all""")

p("r53-ed-loop", """      if (f.has(e.kind)) continue;
      f.add(e.kind);
""", """      // 53: bir tür sorulduysa yalnızca o türün seçenekleri gelir (ruj sorana allık ve kapatıcı önerilmez)
      if (ak.length && !x.buy) {
        if (!ak.includes(e.kind) || p.filter((t) => t.kind === e.kind).length >= Math.ceil(r / ak.length)) continue;
      } else if (f.has(e.kind)) continue;
      f.add(e.kind);
""")

# ---------------------------------------------------------------- sohbet: yeni sohbete eski cevap düşmez, ücretsiz mesajlar, ad
p("r53-gen", """    let en = (0, y.useRef)(0);
""", """    let en = (0, y.useRef)(0),
      // 53: sohbet değişince artar; bekleyen örnek cevap eski sohbete aitse yazılmaz
      __gen = (0, y.useRef)(0);
    function __newChat() {
      __gen.current++, Kt(!1);
    }
""")
p("r53-sn", """    function sn() {
      on(),
""", """    function sn() {
      __newChat(), on(),
""")
p("r53-cn", """    function cn(e) {
      on(),
        te.current?.abort(),""", """    function cn(e) {
      __newChat(), on(),
        te.current?.abort(),""")
p("r53-Xn", """      te.current?.abort(), zo(), Xe([]), yt(``), Je(``);
""", """      __newChat(), te.current?.abort(), zo(), Xe([]), yt(``), Je(``);
""")
p("r53-xn", """      let r = Kc(e, Xt);
      _e(n ?? ``),
""", """      let r = Kc(e, Xt);
      __newChat(), te.current?.abort();
      _e(n ?? ``),
""")
p("r53-hn", """    function hn(e) {
      return ld({
        text: e,
""", """    function hn(e, __preset) {
      let t = Ye.filter((e) => e.text?.trim() && !e.pending);
      return ld({
        text: e,
        preset: !!__preset,
        prev: [...t].reverse().find((e) => e.role === `user`)?.text,
        last: !!t[t.length - 1]?.more,
""")
p("r53-yn1", """      let __live = !!(ln && rt);
      if (__live && !__aiOk()) {""", """      let __free = __freeMsg(t, !!(ln && rt), __preset, Xt, ge, !!Ye[Ye.length - 1]?.more),
        // 53: kriz mesajı beklemez ve hiçbir yere gönderilmez; destek cevabı cihazdan gelir
        __live = !!(ln && rt) && !__free;
      if (__live && !__aiOk()) {""")
p("r53-yn2", """      let __paid = !__adornPremium ? __cost(t, __preset) : 0;
      if (!__spend(__cost(t, __preset))) return;
""", """      let __paid = !__adornPremium && !__free ? __cost(t, __preset) : 0;
      if (!__free && !__spend(__cost(t, __preset))) return;
""")
p("r53-yn3", """      let n = hn(t),
        r = Ye.filter((e) => e.role === `assistant`).length;""", """      let n = hn(t, __preset),
        __g = __gen.current,
        r = Ye.filter((e) => e.role === `assistant`).length;""")
p("r53-yn4", """        (n.text = `${wt}, ${n.text.charAt(0).toLowerCase()}${n.text.slice(1)}`),""", """        (n.text = `${wt}, ${
          // Almancada ve İngilizce "I" ile başlayan cümlede ilk harf büyük kalır
          O === `de` || /^I[\\s’']/.test(n.text)
            ? n.text
            : n.text.charAt(0).toLocaleLowerCase(O) + n.text.slice(1)
        }`),""")
p("r53-yn5", """        Xe((e) => [...e, { role: `user`, text: t }]),
        window.setTimeout(() => {
          Xe((e) => [""", """        Xe((e) => [...e, { role: `user`, text: t }]),
        window.setTimeout(() => {
          if (__g !== __gen.current) return;
          Xe((e) => [""")
p("r53-ph0", """        t = URL.createObjectURL(__f),
        n = hn(e || (__adornMk""", """        __g = __gen.current,
        t = URL.createObjectURL(__f),
        n = hn(e || (__adornMk""")
p("r53-ph1", """      if (__scan) {
        window.setTimeout(() => {
""", """      if (__scan) {
        window.setTimeout(() => {
          if (__g !== __gen.current) return;
""")
p("r53-ph2", """      n.routineId && Ke(Uc(n.routineId, Xt).area);
      window.setTimeout(() => {
""", """      n.routineId && Ke(Uc(n.routineId, Xt).area);
      window.setTimeout(() => {
        if (__g !== __gen.current) return;
""")

# ---------------------------------------------------------------- krediler
p("r53-glow", """      h = n ? ou(n.goal, uu(n), n.course) : [],
      g = n?.done?.[m] ?? [],
      _ = h.length > 0 && h.every((e) => g.includes(e.id));
""", """      h = n ? ou(n.goal, uu(n), n.course) : [],
      g = n?.done?.[m] ?? [],
      // 53: ödül, seri sayfasındaki bugünkü görevler bitince de açılır (eskiden yalnızca eski glow programına bakıyordu)
      __sk = __stkRead(),
      __sd = __sk.done[m] ?? [],
      _ =
        (h.length > 0 && h.every((e) => g.includes(e.id))) ||
        ou(`skin`, ((Math.max(1, __stkCount(__sk.days)) - 1) % 30) + 1).every((e) => __sd.includes(e.id));
""")
p("r53-low1", """              ? I(`Only {n} credits left. Tap the coin to earn more.`, { n: e.detail })
              : I(`You’re out of credits for now. Your balance tops back up to 12 tomorrow, or tap the coin to earn more.`),""", """              ? I(`Only {n} credits left. Tap the blue stone to earn more.`, { n: e.detail })
              : I(`You’re out of credits for now. Your balance tops back up to 12 tomorrow, or tap the blue stone to earn more.`),""")
p("r53-dismiss", """        We((e) => (e === `glow` ? e : null)), ce(null), N(!1), __cro(e.detail || {});""", """        La.dismiss(), We((e) => (e === `glow` ? e : null)), ce(null), N(!1), __cro(e.detail || {});""")
p("r53-hello", """hallettim halloldu oldu anladım tamamdır done got it`""", """hallettim halloldu oldu anladım tamamdır done got it iyi geceler good night nasılsın naber`""")

# ---------------------------------------------------------------- küçük gariplikler
p("r53-hist", """children: [(0, R.jsx)(uo, {}), e.title],""", """children: [(0, R.jsx)(uo, {}), e.custom ? e.title : I(e.title)],""")
p("r53-greet", """    (0, y.useEffect)(() => {
      let e = new Date().getHours();
      He(
        e < 5 || e >= 18
          ? `greet.evening`
          : e < 12
            ? `greet.morning`
            : `greet.afternoon`,
      );
    }, []);""", """    (0, y.useEffect)(() => {
      // 53: uygulama açık kalınca selamlama saatle birlikte değişir
      let t = () => {
        let e = new Date().getHours();
        He(
          e < 5 || e >= 18
            ? `greet.evening`
            : e < 12
              ? `greet.morning`
              : `greet.afternoon`,
        );
      };
      t();
      let n = window.setInterval(t, 6e4);
      document.addEventListener(`visibilitychange`, t);
      return () => {
        window.clearInterval(n), document.removeEventListener(`visibilitychange`, t);
      };
    }, []);""")
p("r53-es-topic", """`Pregunta lo que quieras sobre {topic}. Adorn mantiene este chat centrado en ello.`""", """`Adorn mantendrá este chat centrado en este tema.`""")
p("r53-support", """“Clear everything” gives you a fresh start without losing your credits.`""", """“Clear everything” gives you a fresh start.`""")
p("r53-sample", """`Without live answers, nothing is sent: Adorn shows built-in sample replies, which don’t use credits.`""", """`Without live answers, nothing is sent: Adorn shows built-in sample replies.`""")

# ---------------------------------------------------------------- Premium: yenileme bilgisi ve sözleşmeler (App Store 3.1.2)
p("r53-foot", """                    children: I(`Payments aren’t available yet. Premium will open soon.`),
                  }),
""", """                    children: I(`Payments aren’t available yet. Premium will open soon.`),
                  }),
                (0, R.jsxs)(`p`, {
                  className: `plan-foot`,
                  children: [
                    I(`Subscriptions renew every month until you cancel. You can cancel at any time.`),
                    (0, R.jsxs)(`span`, {
                      children: [
                        (0, R.jsx)(`a`, {
                          href: __legalUrl(__cfg().legal?.termsUrl || `terms.html`),
                          target: `_blank`,
                          rel: `noopener noreferrer`,
                          children: I(`Terms of use`),
                        }),
                        (0, R.jsx)(`a`, {
                          href: __legalUrl(__cfg().legal?.privacyPolicyUrl || `privacy.html`),
                          target: `_blank`,
                          rel: `noopener noreferrer`,
                          children: I(`Privacy policy`),
                        }),
                      ],
                    }),
                  ],
                }),
""")

# ---------------------------------------------------------------- yayın modu: bitmemiş parçalar görünmez (App Store 2.1)
p("r53-prod", """  function __cfg() {
    return (typeof window < `u` && window.ADORN_CONFIG) || {};
""", """  // 53: yayın modu ve ödeme açık mı
  function __prod() {
    return __cfg().env === `production`;
  }
  function __opin(e) {
    return !__prod() || !!e.source;
  }
  function __payOn() {
    return !__prod() || (__cfg().payments?.provider || `none`) !== `none`;
  }
  function __cfg() {
    return (typeof window < `u` && window.ADORN_CONFIG) || {};
""")
p("r53-prod-tasks", """                        children: b.map((e) => {
                          let t = e.claimed""", """                        children: b.filter((e) => e.id !== `ad` || !__prod() || __cfg().ads?.enabled).map((e) => {
                          let t = e.claimed""")
p("r53-prod-prem", """                !p &&
                  (0, R.jsxs)(`button`, {
                    type: `button`,
                    className: `credits-premium`,""", """                !p &&
                  __payOn() &&
                  (0, R.jsxs)(`button`, {
                    type: `button`,
                    className: `credits-premium`,""")
# Yayın modunda kaynağı olmayan "diğer kullanıcılar" yüzdeleri gösterilmez (gerçek veri gelince e.source dolar)
p("r53-opin-head", """        (0, R.jsx)(`h4`, { className: `review-others`,""", """        __opin(e) && (0, R.jsx)(`h4`, { className: `review-others`,""")
p("r53-opin-sat", """        (0, R.jsxs)(`div`, {
          className: `review-sat`,""", """        __opin(e) && (0, R.jsxs)(`div`, {
          className: `review-sat`,""")
p("r53-opin-bar", """        (0, R.jsxs)(`div`, {
          className: `review-bar`,""", """        __opin(e) && (0, R.jsxs)(`div`, {
          className: `review-bar`,""")
p("r53-opin-why", """        (0, R.jsxs)(`div`, {
          className: `review-why`,""", """        __opin(e) && (0, R.jsxs)(`div`, {
          className: `review-why`,""")
p("r53-prod-row", """                              (0, R.jsx)(__PremiumRow, {}),""", """                              __payOn() && (0, R.jsx)(__PremiumRow, {}),""")
p("r53-prod-need", """                        ? I(`This message needs {n} credits. Earn more below or go Premium.`, {
                            n: e,
                          })""", """                        ? I(
                            __payOn()
                              ? `This message needs {n} credits. Earn more below or go Premium.`
                              : `This message needs {n} credits. You can earn more below.`,
                            { n: e },
                          )""")
p("r53-prod-key", """                                  __cfg().features?.deviceApiKey !== !1 &&
                                    !__cfg().api?.baseUrl &&""", """                                  !__prod() &&
                                    __cfg().features?.deviceApiKey !== !1 &&
                                    !__cfg().api?.baseUrl &&""")
p("r53-prod-auth", """          : (0, R.jsxs)(`div`, {
              className: `account-auth`,
              children: [
                (0, R.jsx)(`p`, { children: I(`Sign in to create your Adorn account.`) }),
                f(`apple`, __APPLE_SVG, I(`Continue with Apple`)),
                f(`google`, __GOOGLE_SVG, I(`Continue with Google`)),
              ],
            }),""", """          : (!__prod() || __authCfg().appleClientId || __authCfg().googleClientId) &&
            (0, R.jsxs)(`div`, {
              className: `account-auth`,
              children: [
                (0, R.jsx)(`p`, { children: I(`Sign in to create your Adorn account.`) }),
                (!__prod() || __authCfg().appleClientId) && f(`apple`, __APPLE_SVG, I(`Continue with Apple`)),
                (!__prod() || __authCfg().googleClientId) && f(`google`, __GOOGLE_SVG, I(`Continue with Google`)),
              ],
            }),""")

# ---------------------------------------------------------------- yapay zekâ yönergesi
p("r53-ai1", """If their experience is unknown and the question is about makeup technique or products, end by asking which fits them: new to makeup, know the basics, or confident.""", """If their experience is unknown, write for someone new to makeup; do not ask about it.""")
p("r53-ai2", """If a key detail is missing for a shade recommendation, give your best range and ask for that one detail at the end.""", """If a key detail is missing, give your best range anyway. Ask a question only when no useful answer is possible without it, one at most, and never about something in the profile, the bag or this conversation.
- Buy less: if what they own already does the job, or they do not need the product, say so plainly and do not list products. Never recommend a product they already own.
- Accept people as they are. Never score, rank or rate a person, face or body, never suggest changing features, weight or skin colour, and never use looksmaxing language. If someone feels bad about their looks, answer kindly without products.
- If someone mentions suicide or self-harm: no beauty advice. Respond with care, point to the local emergency number and findahelpline.com, and encourage them to tell someone near them.
- Pregnancy and breastfeeding: no retinoids; refer strong actives to their doctor or midwife. Under 16: only a gentle cleanser, moisturiser and sunscreen; no retinoids, strong acids or anti-ageing products.""")
p("r53-ai3", """            r,
            n,
            __adornMk""", """            r,
            n,
            `Their daily streak is ${__stkCount(__stkRead().days)} days, with ${(__stkRead().done[ru()] || []).length} of today's small steps done. Mention it only when it helps, without pressure.`,
            __adornMk""")

# ---------------------------------------------------------------- üçüncü test turu
# Ders, seri ve trendden sorulan hazır soru uygulamanın dilinde gider (İngilizce gidiyordu)
p("r53-ask-dil", """      We(null), window.setTimeout(() => yn(e, !0), 250);""", """      We(null), window.setTimeout(() => yn(I(e), !0), 250);""")
# "4 Min.." çift nokta: süre kısaltması noktayla bitiyorsa cümlenin noktası eklenmez
p("r53-cift-nokta", """                                    od(
                                      Zt.time,
                                      zt.pace,
                                      Zt.steps.length,
                                      Qt.length,
                                    ),
                                  ),
                                  Zt.custom""", """                                    od(
                                      Zt.time,
                                      zt.pace,
                                      Zt.steps.length,
                                      Qt.length,
                                    ),
                                  ).replace(/\\.$/, ``),
                                  Zt.custom""")
# Kurs ve trendlerdeki hazır sorular: soru bilindiği için cevap da o dersin kendi (çevrili) içeriğinden gelir.
# "Hangi ürün" soruları ürün önerir; "nasıl yapılır" soruları ürün satmaya çalışmaz.
p("r53-ders-bul", """  // Örnek modda anlaşılmayan mesaj: konu, tür ya da bakım sözcüğü yoksa
  function __lost(a, r, topic) {
    let t = String(a ?? ``).trim().toLowerCase();
    return !(""", """  var __askKinds = {
    "Which moisturiser and SPF should I wear under makeup for my skin type?": [`Sunscreen`, `Moisturizer`],
    "Which base would you recommend for my skin type, tone and budget?": [`Foundation`, `Tinted moisturizer`],
    "Which lip shades flatter my undertone?": [`Lipstick`],
    "Which makeup remover suits my skin?": [`Makeup remover`],
    "Which berry or oxblood lip suits my undertone, and how do I make it look blurred?": [`Lipstick`],
  };
  function __askOf(a) {
    let t = String(a ?? ``).trim(),
      n = (e) => e.ask === t || I(e.ask) === t,
      r = Yl.flatMap((e) => e.lessons).find(n) ?? Sf.find(n);
    if (!r) return;
    let i = /^(Which|Should I use) /.test(r.ask) ? (__askKinds[r.ask] ?? __askedKinds(r.ask.toLowerCase())) : [];
    return { src: r, kinds: i.filter((e) => $u.some((t) => t.kind === e)) };
  }
  // Dersin özeti ve bugünkü denemesi görünür; ayrıntısı "Cevabın tamamını oku" arkasında
  function __askReply(e) {
    if (e.how) return { text: e.how.map((e) => I(e)).join(` `), more: I(e.what), picks: [] };
    return {
      text: [e.summary, e.practice].filter(Boolean).map((e) => I(e)).join(` `),
      more: (e.sections ?? [])
        .map((e) => [I(e.heading) + `:`, ...(e.body ? [I(e.body)] : []), ...(e.points ?? []).map((e) => I(e))].join(` `))
        .join(`\\n\\n`),
      picks: [],
    };
  }
  // Örnek modda anlaşılmayan mesaj: konu, tür ya da bakım sözcüğü yoksa
  function __lost(a, r, topic) {
    if (__askOf(a)) return !1;
    let t = String(a ?? ``).trim().toLowerCase();
    return !(""")
p("r53-ders-cevap", """    // 53: hassas konular her şeyden önce; hazır sorular bu süzgece girmez
    if (!e.preset) {""", """    let __q = __askOf(a);
    if (__q && !__q.kinds.length) return __askReply(__q.src);
    // 53: hassas konular her şeyden önce; hazır sorular bu süzgece girmez
    if (!e.preset && !__q) {""")
p("r53-ders-tur", """      __ak = __askedKinds(__lo),
      __tp = [],""", """      __ak = __q ? __q.kinds : __askedKinds(__lo),
      __tp = [],""")
p("r53-ders-rutin", """    let o = Wc(a, e.routines) ?? (e.topic ? Gc(e.topic) : Hc[0]);""", """    let o = __q
      ? (Hc.find((e) => e.id === (__ak.includes(`Sunscreen`) ? `morning-skincare` : __ak.includes(`Makeup remover`) ? `evening-removal` : `everyday-makeup`)) ?? Hc[2])
      : (Wc(a, e.routines) ?? (e.topic ? Gc(e.topic) : Hc[0]));""")
p("r53-opin-dayanak", """            I(
              `Estimated from widely published customer and expert reviews that Claude learned from, not a live count. Formulas change; check the current ingredient list on the pack.`,
            ),""", """            __opin(e) &&
              I(
                `Estimated from widely published customer and expert reviews that Claude learned from, not a live count. Formulas change; check the current ingredient list on the pack.`,
              ),""")
p("r53-ders-urun", """__inf ? { ...n, "Skin type": __inf } : n, p, 3, a, {
            kinds: __vit ? [`Concealer`, `Foundation`] : [],""", """__inf ? { ...n, "Skin type": __inf } : n, p, 3, __q ? __q.src.ask : a, {
            kinds: __q ? __q.kinds : __vit ? [`Concealer`, `Foundation`] : [],""")

# Kredi taşı: iPhone Safari, sayfa yenilenince stil dosyasındaki satır içi görseli bazen hiç çizmiyor.
# Aynı görsel öğenin kendi üzerinde verilince çiziliyor (simülatörde karşılaştırıldı).
import base64 as _b64
_tas = _b64.b64encode(open("tas.webp", "rb").read()).decode()
p("r53-tas", """  function __Coin({ size: e = 18 }) {""", """  var __coinImg = `url("data:image/webp;base64,""" + _tas + """")`;
  function __Coin({ size: e = 18 }) {""")
p("r53-tas-stil", """      style: { "--coin": `${e}px` },""", """      style: { "--coin": `${e}px`, backgroundImage: __coinImg },""")
