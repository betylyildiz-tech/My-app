# 40. tur: ürün kartında puan yerine kişiye uyum özeti ve demodaki örnek kart.
# Kullanım: python3 dev/l10n_round40.py   (tekrar çalıştırmak güvenlidir)
import json, os

L10N = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "l10n")
LANGS = ["tr", "de", "es", "fr", "it", "pt", "ru", "ar", "zh", "ja", "ko", "fi", "sv"]

def row(*v):
    return dict(zip(LANGS, v))

NEW = {
    "Is this product right for me?": row(
        "Bu ürün bana uygun mu?", "Passt dieses Produkt zu mir?", "¿Este producto es para mí?",
        "Ce produit me convient-il ?", "Questo prodotto fa per me?", "Este produto é para mim?",
        "Подходит ли мне этот продукт?", "هل هذا المنتج مناسب لي؟", "这个产品适合我吗？",
        "この製品は私に合っていますか？", "이 제품이 나에게 맞을까요?", "Sopiiko tämä tuote minulle?",
        "Passar den här produkten mig?"),
    "How it suits you": row(
        "Sana uygunluğu", "Wie es zu dir passt", "Cómo te va", "Ce qu’il vaut pour toi",
        "Quanto fa per te", "Como combina com você", "Насколько тебе подходит", "مدى ملاءمته لك",
        "适合你的程度", "あなたへの相性", "나와의 궁합", "Miten se sopii sinulle", "Hur den passar dig"),
    "Suits you": row(
        "Sana uygun", "Passt zu dir", "Te va bien", "Te convient", "Fa per te", "Combina com você",
        "Подходит", "يناسبك", "适合你", "相性よし", "잘 맞아요", "Sopii sinulle", "Passar dig"),
    "Partly suits you": row(
        "Kısmen uygun", "Passt teilweise", "Te va en parte", "Te convient en partie",
        "Fa per te in parte", "Combina em parte", "Подходит частично", "يناسبك جزئيًا",
        "部分适合", "ある程度合う", "어느 정도 맞아요", "Sopii osittain", "Passar delvis"),
    "Not a great fit": row(
        "Pek uygun değil", "Passt eher nicht", "No es lo ideal", "Pas idéal pour toi",
        "Non è l’ideale", "Não é o ideal", "Не лучший выбор", "ليس الأنسب", "不太适合",
        "あまり合わない", "잘 맞지 않아요", "Ei paras valinta", "Inte det bästa valet"),
    "Why buy it": row(
        "Neden almalısın", "Warum kaufen", "Por qué comprarlo", "Pourquoi l’acheter",
        "Perché comprarlo", "Por que comprar", "Почему стоит купить", "لماذا تشترينه",
        "为什么值得买", "買う理由", "사야 하는 이유", "Miksi ostaa", "Varför köpa den"),
    "Why skip it": row(
        "Neden almamalısın", "Warum nicht", "Por qué no", "Pourquoi s’en passer",
        "Perché no", "Por que não comprar", "Почему не стоит", "لماذا لا تشترينه",
        "为什么不买", "買わない理由", "사지 말아야 하는 이유", "Miksi jättää väliin", "Varför avstå"),
    "What other users say": row(
        "Diğer kullanıcılar ne diyor", "Was andere sagen", "Qué dicen otros usuarios",
        "Ce qu’en disent les autres", "Cosa dicono gli altri", "O que outras pessoas dizem",
        "Что говорят другие", "ماذا يقول المستخدمون الآخرون", "其他用户怎么说",
        "ほかのユーザーの声", "다른 사용자들의 의견", "Mitä muut sanovat", "Vad andra säger"),
    "I can’t see photos here yet, so this is a sample of how a product check looks. With the live connection, Adorn reads the product in your photo and weighs it against your profile.": row(
        "Burada henüz fotoğrafları göremiyorum, bu yüzden bir ürün değerlendirmesinin nasıl göründüğüne dair bir örnek gösteriyorum. Canlı bağlantıda Adorn fotoğraftaki ürünü okur ve profiline göre değerlendirir.",
        "Ich kann hier noch keine Fotos sehen, daher ist dies ein Beispiel für einen Produktcheck. Mit der Live-Verbindung liest Adorn das Produkt auf deinem Foto und gleicht es mit deinem Profil ab.",
        "Aún no puedo ver fotos aquí, así que este es un ejemplo de cómo se ve una revisión de producto. Con la conexión en vivo, Adorn lee el producto de tu foto y lo compara con tu perfil.",
        "Je ne peux pas encore voir les photos ici, voici donc un exemple d’analyse de produit. Avec la connexion en direct, Adorn lit le produit sur ta photo et le compare à ton profil.",
        "Qui non posso ancora vedere le foto, quindi questo è un esempio di analisi di un prodotto. Con la connessione live, Adorn legge il prodotto nella foto e lo valuta in base al tuo profilo.",
        "Ainda não consigo ver fotos aqui, então este é um exemplo de como fica uma análise de produto. Com a conexão ao vivo, a Adorn lê o produto da sua foto e o compara com o seu perfil.",
        "Здесь я пока не вижу фото, поэтому это пример проверки продукта. При подключении Adorn распознаёт продукт на фото и сравнивает его с твоим профилем.",
        "لا يمكنني رؤية الصور هنا بعد، لذا هذا مثال على شكل تقييم المنتج. مع الاتصال المباشر، تقرأ Adorn المنتج في صورتك وتقارنه بملفك الشخصي.",
        "这里还无法查看照片，所以这是产品评估的示例。连接后，Adorn 会识别照片中的产品并根据你的资料进行评估。",
        "ここではまだ写真を見られないため、製品チェックの見本を表示しています。ライブ接続では、Adorn が写真の製品を読み取り、あなたのプロフィールと照らし合わせます。",
        "여기서는 아직 사진을 볼 수 없어서 제품 확인 예시를 보여 드려요. 실시간 연결 시 Adorn이 사진 속 제품을 읽고 프로필에 맞춰 평가해요.",
        "En voi vielä nähdä kuvia täällä, joten tämä on esimerkki tuotearviosta. Live-yhteydellä Adorn tunnistaa kuvan tuotteen ja vertaa sitä profiiliisi.",
        "Jag kan inte se foton här än, så det här är ett exempel på hur en produktkoll ser ut. Med liveanslutningen läser Adorn produkten på ditt foto och väger den mot din profil."),
    "A rich, fragrance-free cream with ceramides. A good fit if your skin is dry or easily irritated; it may feel heavy if your skin is oily or you wear it under makeup.": row(
        "Seramid içeren, parfümsüz, zengin bir krem. Cildin kuru ya da kolay tahriş oluyorsa sana iyi gelir; yağlı ciltte veya makyaj altında ağır hissettirebilir.",
        "Eine reichhaltige, parfümfreie Creme mit Ceramiden. Gut, wenn deine Haut trocken oder leicht gereizt ist; auf fettiger Haut oder unter Make-up kann sie schwer wirken.",
        "Una crema rica, sin perfume y con ceramidas. Te va bien si tu piel es seca o se irrita con facilidad; puede sentirse pesada en piel grasa o bajo el maquillaje.",
        "Une crème riche, sans parfum, aux céramides. Idéale si ta peau est sèche ou s’irrite facilement ; elle peut sembler lourde sur peau grasse ou sous le maquillage.",
        "Una crema ricca, senza profumo, con ceramidi. Ottima se la pelle è secca o si irrita facilmente; può risultare pesante su pelle grassa o sotto il trucco.",
        "Um creme rico, sem fragrância, com ceramidas. Combina se sua pele é seca ou se irrita fácil; pode pesar em pele oleosa ou sob a maquiagem.",
        "Плотный крем без отдушки с церамидами. Хорош для сухой или легко раздражающейся кожи; на жирной коже или под макияжем может ощущаться тяжёлым.",
        "كريم غني خالٍ من العطور يحتوي على السيراميدات. مناسب إذا كانت بشرتك جافة أو سريعة التهيج؛ وقد يبدو ثقيلًا على البشرة الدهنية أو تحت المكياج.",
        "一款含神经酰胺、无香精的滋润面霜。适合干性或易敏感肌肤；油性肌肤或妆前使用可能偏厚重。",
        "セラミド配合の無香料でリッチなクリーム。乾燥肌や刺激を受けやすい肌に向いています。脂性肌やメイク下では重く感じることがあります。",
        "세라마이드가 든 무향의 리치한 크림이에요. 건조하거나 쉽게 자극받는 피부에 잘 맞고, 지성 피부나 메이크업 전에는 무겁게 느껴질 수 있어요.",
        "Täyteläinen, hajusteeton voide, jossa on keramideja. Sopii, jos ihosi on kuiva tai ärtyy helposti; rasvaisella iholla tai meikin alla se voi tuntua raskaalta.",
        "En fyllig, parfymfri kräm med ceramider. Passar om din hud är torr eller lättirriterad; den kan kännas tung på fet hud eller under smink."),
    "Fragrance-free and gentle on sensitive skin": row(
        "Parfümsüz, hassas cilde nazik", "Parfümfrei und sanft zu empfindlicher Haut",
        "Sin perfume y suave con la piel sensible", "Sans parfum et douce pour les peaux sensibles",
        "Senza profumo e delicata sulla pelle sensibile", "Sem fragrância e suave com pele sensível",
        "Без отдушки, мягкий для чувствительной кожи", "خالٍ من العطور ولطيف على البشرة الحساسة",
        "无香精，温和不刺激", "無香料で敏感肌にやさしい", "무향이라 민감한 피부에 순해요",
        "Hajusteeton ja hellävarainen herkälle iholle", "Parfymfri och mild mot känslig hud"),
    "Ceramides support a weak skin barrier": row(
        "Seramidler zayıf cilt bariyerini destekler", "Ceramide stärken eine geschwächte Hautbarriere",
        "Las ceramidas refuerzan una barrera débil", "Les céramides soutiennent une barrière fragilisée",
        "I ceramidi sostengono una barriera indebolita", "Ceramidas reforçam a barreira da pele",
        "Церамиды поддерживают ослабленный барьер", "السيراميدات تدعم حاجز البشرة الضعيف",
        "神经酰胺帮助修护薄弱屏障", "セラミドが弱ったバリアを支える", "세라마이드가 약해진 장벽을 도와요",
        "Keramidit tukevat heikkoa ihoestettä", "Ceramider stärker en svag hudbarriär"),
    "A large tub at a budget price": row(
        "Uygun fiyata büyük kutu", "Große Dose zum kleinen Preis", "Envase grande a buen precio",
        "Grand pot à petit prix", "Barattolo grande a prezzo contenuto", "Pote grande a preço acessível",
        "Большая банка по доступной цене", "عبوة كبيرة بسعر مناسب", "大容量，价格实惠",
        "大容量でお手頃価格", "대용량에 착한 가격", "Iso purkki edulliseen hintaan", "Stor burk till lågt pris"),
    "Can feel heavy on oily skin": row(
        "Yağlı ciltte ağır gelebilir", "Kann sich auf fettiger Haut schwer anfühlen",
        "Puede sentirse pesada en piel grasa", "Peut sembler lourde sur peau grasse",
        "Può risultare pesante su pelle grassa", "Pode pesar em pele oleosa",
        "Может быть тяжёлым для жирной кожи", "قد يبدو ثقيلًا على البشرة الدهنية",
        "油性肌肤可能觉得厚重", "脂性肌には重く感じることも", "지성 피부엔 무거울 수 있어요",
        "Voi tuntua raskaalta rasvaisella iholla", "Kan kännas tung på fet hud"),
    "Thick texture under makeup": row(
        "Makyaj altında kalın doku", "Dicke Textur unter Make-up", "Textura espesa bajo el maquillaje",
        "Texture épaisse sous le maquillage", "Texture densa sotto il trucco", "Textura grossa sob a maquiagem",
        "Плотная текстура под макияжем", "قوام كثيف تحت المكياج", "妆前质地偏厚", "メイク下では重いテクスチャー",
        "메이크업 전엔 제형이 두꺼워요", "Paksu koostumus meikin alla", "Tjock konsistens under smink"),
    "Ceramides": row(
        "Seramidler", "Ceramide", "Ceramidas", "Céramides", "Ceramidi", "Ceramidas", "Церамиды",
        "السيراميدات", "神经酰胺", "セラミド", "세라마이드", "Keramidit", "Ceramider"),
    "barrier repair": row(
        "bariyer onarımı", "Barriere-Reparatur", "repara la barrera", "répare la barrière",
        "ripara la barriera", "repara a barreira", "восстановление барьера", "إصلاح الحاجز",
        "修护屏障", "バリア修復", "장벽 회복", "ihoesteen korjaus", "reparerar barriären"),
    "Hyaluronic acid": row(
        "Hyalüronik asit", "Hyaluronsäure", "Ácido hialurónico", "Acide hyaluronique",
        "Acido ialuronico", "Ácido hialurônico", "Гиалуроновая кислота", "حمض الهيالورونيك",
        "透明质酸", "ヒアルロン酸", "히알루론산", "Hyaluronihappo", "Hyaluronsyra"),
    "holds moisture": row(
        "nemi tutar", "bindet Feuchtigkeit", "retiene la hidratación", "retient l’hydratation",
        "trattiene l’idratazione", "retém a hidratação", "удерживает влагу", "يحبس الرطوبة",
        "锁住水分", "うるおいを保つ", "수분을 잡아 줘요", "sitoo kosteutta", "binder fukt"),
    "Calms dry, tight skin": row(
        "Kuru, gergin cildi rahatlatır", "Beruhigt trockene, spannende Haut", "Calma la piel seca y tirante",
        "Apaise la peau sèche qui tiraille", "Calma la pelle secca e che tira", "Acalma pele seca e repuxando",
        "Успокаивает сухую, стянутую кожу", "يهدئ البشرة الجافة المشدودة", "舒缓干燥紧绷",
        "乾燥やつっぱりを和らげる", "건조하고 당기는 피부를 진정해요", "Rauhoittaa kuivaa, kiristävää ihoa",
        "Lugnar torr, stram hud"),
    "No scent": row(
        "Kokusuz", "Kein Duft", "Sin olor", "Sans odeur", "Senza odore", "Sem cheiro", "Без запаха",
        "بلا رائحة", "无气味", "香りなし", "향이 없어요", "Ei tuoksua", "Ingen doft"),
    "Lasts a long time": row(
        "Uzun süre yetiyor", "Hält lange", "Dura mucho", "Dure longtemps", "Dura a lungo", "Rende bastante",
        "Надолго хватает", "يدوم طويلًا", "很耐用", "長持ちする", "오래 써요", "Riittää pitkään", "Räcker länge"),
    "Greasy feel for some": row(
        "Bazılarına yağlı geliyor", "Für manche zu fettig", "Grasosa para algunos", "Grasse pour certains",
        "Untuosa per alcuni", "Oleosa para alguns", "Некоторым кажется жирным", "دهني لدى البعض",
        "部分人觉得油腻", "べたつくと感じる人も", "일부는 번들거린다고 해요", "Osan mielestä rasvainen",
        "Känns fet för vissa"),
    "Tub is less hygienic than a pump": row(
        "Kavanoz, pompaya göre daha az hijyenik", "Tiegel ist weniger hygienisch als ein Spender",
        "El tarro es menos higiénico que un dosificador", "Le pot est moins hygiénique qu’une pompe",
        "Il vasetto è meno igienico di un dosatore", "Pote é menos higiênico que válvula",
        "Банка менее гигиенична, чем дозатор", "العلبة أقل نظافة من المضخة", "罐装不如按压瓶卫生",
        "ジャーはポンプより衛生面で劣る", "통 용기는 펌프보다 덜 위생적이에요",
        "Purkki on vähemmän hygieeninen kuin pumppu", "Burken är mindre hygienisk än en pump"),
}

for lang in LANGS:
    path = os.path.join(L10N, f"{lang}.json")
    d = json.load(open(path, encoding="utf-8"))
    for k, tr in NEW.items():
        d[k] = tr[lang]
    open(path, "w", encoding="utf-8").write(json.dumps(d, ensure_ascii=False, separators=(",", ":")))
print("40 çevirileri yazıldı")
