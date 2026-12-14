# 18. tur (a): dil ve çeviri düzeltmelerini l10n/*.json dosyalarına yazar (İngilizce metin → çeviri).
# - Ten tonu adları bağlamlı anahtarla (tone:Light vb.): "Light" = açık ten, "Rich" = çok koyu ten.
# - Fondöten/allık/ruj ton metinleri, eksik ders özeti, "sensitive".
# - Türkçede glow-up terimi tek: "Glow-up" ("Parlama" yağlanma parlamasıyla karışıyordu).
# - Türkçe, Rusça, Fransızca: uygulama genelinde samimi "sen / ты / tu" (onay ve hesap silme metinleri dahil).
# - Arapça örnek cevap şablonunda "لـال..." birleşme hatası.
# - İngilizce kaynak düzeltmesi: "Slide or tap to choose what fits you…" (eski anahtarın çevirisi taşınır).
# Kullanım: python3 dev/l10n_round18a.py   (tekrar çalıştırmak güvenlidir)
import json, os

L10N = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "l10n")
LANGS = ["tr", "de", "es", "fr", "it", "pt", "ru", "ar", "zh", "ja", "ko", "fi", "sv"]

# ---------------------------------------------------------------- yeni metinler (setdefault)
NEW_K = [
    "{tone} range with a {undertone} undertone",
    "{tone} range",
    "Your range with a {undertone} undertone",
    "Your range",
    "one shade lighter for under-eyes",
    "peach",
    "warm brown-red",
    "rose",
    "sensitive",
    "You need far fewer products than the shop suggests. Seven basics and two tools cover an everyday face.",
]
NEW = {
    "tr": ["{tone} aralığı, alt ton: {undertone}", "{tone} aralığı", "Senin ton aralığın, alt ton: {undertone}", "Senin ton aralığın",
           "göz altı için bir ton açığı", "şeftali", "sıcak kahve-kırmızı", "gül", "hassas",
           "Mağazanın önerdiğinden çok daha az ürüne ihtiyacın var. Yedi temel ürün ve iki araç, günlük bir makyaj için yeterli."],
    "de": ["Bereich {tone}, Unterton: {undertone}", "Bereich {tone}", "Dein Bereich, Unterton: {undertone}", "Dein Bereich",
           "unter den Augen eine Nuance heller", "Pfirsich", "warmes Braunrot", "Rosé", "empfindlich",
           "Du brauchst viel weniger Produkte, als der Laden dir nahelegt. Sieben Basics und zwei Tools reichen für ein Alltags-Make-up."],
    "es": ["Gama {tone}, subtono: {undertone}", "Gama {tone}", "Tu gama, subtono: {undertone}", "Tu gama",
           "un tono más claro para las ojeras", "melocotón", "rojo amarronado cálido", "rosa", "sensible",
           "Necesitas muchos menos productos de los que sugiere la tienda. Siete básicos y dos herramientas bastan para un maquillaje diario."],
    "fr": ["Gamme {tone}, sous-ton : {undertone}", "Gamme {tone}", "Ta gamme, sous-ton : {undertone}", "Ta gamme",
           "une teinte plus claire pour le contour des yeux", "pêche", "rouge-brun chaud", "rose", "sensible",
           "Tu as besoin de bien moins de produits que ce que la boutique suggère. Sept essentiels et deux outils suffisent pour un maquillage du quotidien."],
    "it": ["Gamma {tone}, sottotono: {undertone}", "Gamma {tone}", "La tua gamma, sottotono: {undertone}", "La tua gamma",
           "una tonalità più chiara per il contorno occhi", "pesca", "rosso-bruno caldo", "rosa", "sensibile",
           "Ti servono molti meno prodotti di quanti ne suggerisca il negozio. Sette basi e due strumenti bastano per un trucco di tutti i giorni."],
    "pt": ["Faixa {tone}, subtom: {undertone}", "Faixa {tone}", "Sua faixa, subtom: {undertone}", "Sua faixa",
           "um tom mais claro para as olheiras", "pêssego", "vermelho-acastanhado quente", "rosa", "sensível",
           "Você precisa de muito menos produtos do que a loja sugere. Sete básicos e duas ferramentas bastam para uma maquiagem do dia a dia."],
    "ru": ["Диапазон «{tone}», подтон: {undertone}", "Диапазон «{tone}»", "Твой диапазон, подтон: {undertone}", "Твой диапазон",
           "на тон светлее для зоны под глазами", "персиковый", "тёплый коричнево-красный", "розовый", "чувствительная",
           "Тебе нужно гораздо меньше средств, чем предлагает магазин. Семи базовых продуктов и двух инструментов хватает для повседневного макияжа."],
    "ar": ["درجات {tone}، اللون التحتي: {undertone}", "درجات {tone}", "درجاتك، اللون التحتي: {undertone}", "درجاتك",
           "درجة أفتح لما تحت العينين", "خوخي", "أحمر بني دافئ", "وردي", "حساسة",
           "المنتجات التي تحتاجها أقل بكثير مما يقترحه المتجر. سبعة منتجات أساسية وأداتان تكفي لمكياج يومي."],
    "zh": ["{tone}范围，底调：{undertone}", "{tone}范围", "你的色号范围，底调：{undertone}", "你的色号范围",
           "眼下用浅一号", "蜜桃色", "暖棕红色", "玫瑰色", "敏感",
           "你需要的产品远比商店推荐的少。七件基础单品加两件工具，就足够日常妆容。"],
    "ja": ["{tone}の範囲、アンダートーン：{undertone}", "{tone}の範囲", "あなたの色の範囲、アンダートーン：{undertone}", "あなたの色の範囲",
           "目の下は1トーン明るく", "ピーチ", "ウォームブラウンレッド", "ローズ", "敏感",
           "必要なアイテムは、お店がすすめるよりずっと少なくて大丈夫。ベーシック7つとツール2つで毎日のメイクは完成します。"],
    "ko": ["{tone} 범위, 언더톤: {undertone}", "{tone} 범위", "나에게 맞는 범위, 언더톤: {undertone}", "나에게 맞는 범위",
           "눈 밑은 한 톤 밝게", "피치", "웜 브라운 레드", "로즈", "민감성",
           "매장에서 권하는 것보다 훨씬 적은 제품이면 충분해요. 기본 제품 일곱 가지와 도구 두 가지면 데일리 메이크업이 완성돼요."],
    "fi": ["Sävyalue {tone}, pohjasävy: {undertone}", "Sävyalue {tone}", "Oma sävyalueesi, pohjasävy: {undertone}", "Oma sävyalueesi",
           "silmänalusille sävyä vaaleampi", "persikka", "lämmin ruskeanpunainen", "ruusu", "herkkä",
           "Tarvitset paljon vähemmän tuotteita kuin kauppa antaa ymmärtää. Seitsemän perustuotetta ja kaksi työkalua riittävät arkimeikkiin."],
    "sv": ["Nyansområde {tone}, underton: {undertone}", "Nyansområde {tone}", "Ditt nyansområde, underton: {undertone}", "Ditt nyansområde",
           "en nyans ljusare under ögonen", "persika", "varm brunröd", "rosa", "känslig",
           "Du behöver långt färre produkter än butiken antyder. Sju basprodukter och två verktyg räcker till en vardagssminkning."],
}

# ---------------------------------------------------------------- ten tonu adları (bağlamlı anahtar + düz anahtar düzeltmesi)
# Sıra: Fair, Light, Deep, Rich. "Light" açık ten, "Rich" ise Deep'ten koyu bir ton.
TONE = {
    "tr": ["Çok açık", "Açık", "Koyu", "Derin koyu"],
    "de": ["Sehr hell", "Hell", "Dunkel", "Sehr dunkel"],
    "es": ["Muy clara", "Clara", "Oscura", "Muy oscura"],
    "fr": ["Très clair", "Clair", "Foncé", "Très foncé"],
    "it": ["Molto chiara", "Chiara", "Scura", "Molto scura"],
    "pt": ["Muito clara", "Clara", "Escura", "Muito escura"],
    "ru": ["Очень светлый", "Светлый", "Тёмный", "Очень тёмный"],
    "ar": ["فاتح جدًا", "فاتح", "داكن", "داكن جدًا"],
    "zh": ["白皙", "浅色", "深色", "极深色"],
    "ja": ["フェア", "ライト", "ディープ", "ベリーディープ"],
    "ko": ["페어", "라이트", "딥", "베리 딥"],
    "fi": ["Hyvin vaalea", "Vaalea", "Tumma", "Hyvin tumma"],
    "sv": ["Mycket ljus", "Ljus", "Mörk", "Mycket mörk"],
}

# ---------------------------------------------------------------- var olan çevirilerin düzeltmesi (doğrudan atama)
FIX = {
    "tr": {
        # glow-up terimi tek ve tutarlı
        "Your glow-up": "Glow-up’ın",
        "Start your glow-up": "Glow-up’ını başlat",
        "Skin glow-up": "Cilt glow-up’ı",
        "Makeup glow-up": "Makyaj glow-up’ı",
        "I finished my 30-day skin glow-up. What next?": "30 günlük cilt glow-up’ımı bitirdim. Sırada ne var?",
        "I finished my 30-day makeup glow-up. What next?": "30 günlük makyaj glow-up’ımı bitirdim. Sırada ne var?",
        "What is this glow-up for?": "Bu glow-up ne için?",
        "A 30-day makeup glow-up can take you through it one lesson a day.": "30 günlük makyaj glow-up’ı seni günde bir dersle adım adım götürür.",
        "Start the 30-day glow-up": "30 günlük glow-up’ı başlat",
        "Glow-up, {0} day streak": "Glow-up, {0} günlük seri",
        "Start a glow-up": "Glow-up başlat",
        "Glow": "Glow-up",
        "Adorn’s replies are written by an AI language model. It uses what you share with Adorn, such as your profile, your bag, your glow-up and the current conversation, to tailor its answers.":
            "Adorn’un cevapları bir yapay zeka dil modeli tarafından yazılır. Cevaplarını sana göre ayarlamak için profilin, çantan, glow-up’ın ve o anki sohbet gibi Adorn’la paylaştıklarını kullanır.",
        "Pick a topic, follow your glow-up streak and open your profile.": "Bir konu seç, glow-up serini takip et ve profilini aç.",
        "My glow-up with Adorn": "Adorn ile glow-up yolculuğum",
        "Start a glow-up first": "Önce bir glow-up başlat",
        "Finish today’s glow-up": "Bugünün glow-up görevlerini bitir",
        # sen hitabı ve dilbilgisi
        "To provide the chat and assistant experience, the messages you write and related context data are securely sent to the servers of Anthropic (Claude API), our AI processing partner.":
            "Sohbet ve asistan deneyimini sunabilmek için yazdığın mesajlar ve ilgili bağlam verileri, yapay zeka işleme ortağımız Anthropic’in (Claude API) sunucularına güvenli şekilde iletilir.",
        "Let's make a little space for you. Here's a starting point for {title}, about {time}.":
            "Kendine biraz zaman ayıralım. Başlangıç için önerim: {title}, yaklaşık {time}.",
        "A little care for your hair": "Saçına biraz özen",
        "Hands off": "Yüzüne dokunma",
        "Dissolve the day gently, then care for your skin.": "Günün makyajını nazikçe temizle, sonra cildine bak.",
    },
    "ru": {
        "Ask Adorn": "Спроси Adorn",
        "Fit for you": "Подходит тебе",
        "Fit for your profile: {0} out of 100": "Совместимость с твоим профилем: {0} из 100",
        "Why this order: cleanser clears the way so everything after it sits on clean skin. Serums are thin and concentrated, so they go on first, and moisturiser then seals that water in. In the morning SPF always comes last, because it has to sit on top to do its job. Use about two finger lengths of sunscreen for face and neck, and reapply if you spend long outdoors.":
            "Почему такой порядок: очищающее средство готовит кожу, чтобы всё остальное легло на чистую поверхность. Сыворотки лёгкие и концентрированные, поэтому идут первыми, а крем запечатывает влагу. Утром SPF всегда наносится последним: чтобы работать, он должен оставаться сверху. Используй примерно две длины пальца солнцезащитного средства для лица и шеи и обновляй его, если долго находишься на улице.",
        "Why this order: makeup sits best on skin that is clean, hydrated and settled. Give your moisturiser two or three minutes before primer, otherwise the layers can pill. Use primer only where you need it: a smoothing one on pores around the nose, a gripping one where makeup tends to fade. Less product here means a base that looks like skin and lasts longer.":
            "Почему такой порядок: макияж лучше всего ложится на чистую, увлажнённую и успокоенную кожу. Дай крему две-три минуты перед праймером, иначе слои могут скатываться. Наноси праймер только там, где нужно: выравнивающий на поры у носа, фиксирующий там, где макияж тускнеет. Меньше средства здесь значит основа, которая выглядит как кожа и держится дольше.",
        "How to keep it fresh: build the base thin and add coverage only where you want it, tapping concealer in with a fingertip or damp sponge rather than wiping. Blush goes on the apples of the cheeks, blended up towards the temples, so the face looks lifted. Brows and lashes frame the eyes in seconds, and a lip colour close to your natural tone keeps the look easy for daytime.":
            "Как сохранить свежесть: наноси тон тонким слоем и добавляй плотность только там, где нужно, вбивая консилер подушечкой пальца или влажным спонжем, а не растирая. Румяна наносятся на яблочки щёк и растушёвываются к вискам, так лицо выглядит подтянутым. Брови и ресницы обрамляют глаза за секунды, а цвет губ, близкий к натуральному, делает образ лёгким для дня.",
        "Why two steps: an oil or balm dissolves makeup and sunscreen, then a gentle cleanser removes what is left without stripping your skin. Massage for about a minute, rinse with lukewarm water and pat dry. Apply evening products to slightly damp skin and finish with moisturiser so your skin can recover overnight. Skip scrubs on nights when your skin feels tight.":
            "Почему два шага: масло или бальзам растворяет макияж и солнцезащитный крем, затем мягкое средство убирает остатки, не пересушивая кожу. Массируй около минуты, смой тёплой водой и промокни. Наноси вечерний уход на слегка влажную кожу и завершай кремом, чтобы кожа восстановилась за ночь. Откажись от скрабов в те вечера, когда кожу стягивает.",
        "How to treat it kindly: detangle from the ends upwards so knots slide out instead of snapping. Shampoo is for the scalp, where oil builds up; conditioner goes on mid-lengths and ends, where hair is oldest and driest. Rinse with cooler water to smooth the surface, and always use heat protection before a dryer or straightener, even on low heat.":
            "Как бережно ухаживать: распутывай от кончиков вверх, чтобы узелки расходились, а не рвались. Шампунь для кожи головы, где скапливается себум; кондиционер наносится на длину и кончики, самые старые и сухие участки. Ополаскивай более прохладной водой, чтобы разгладить поверхность, и всегда используй термозащиту перед феном или утюжком, даже на низкой температуре.",
        "To provide the chat and assistant experience, the messages you write and related context data are securely sent to the servers of Anthropic (Claude API), our AI processing partner.":
            "Чтобы обеспечить работу чата и ассистента, сообщения, которые ты пишешь, и связанные с ними контекстные данные безопасно передаются на серверы Anthropic (Claude API) — нашего партнёра по обработке ИИ.",
        "What is sent: your message, the conversation so far, and the profile, bag and preference details Adorn uses to tailor the reply. Photos only when you ask Adorn to look at one.":
            "Что отправляется: твоё сообщение, текущий диалог, а также данные профиля, косметички и предпочтений, которые Adorn использует, чтобы подстроить ответ. Фото — только когда ты просишь Adorn посмотреть на него.",
        "Nothing is sent until you agree.": "Ничего не отправляется, пока ты не согласишься.",
        "You can withdraw your consent any time in Settings → Data & privacy.": "Ты можешь отозвать согласие в любое время в разделе Настройки → Данные и конфиденциальность.",
        "Your account has been deleted": "Твой аккаунт удалён",
        "All of your Adorn data is gone. Adorn will start fresh.": "Все твои данные Adorn удалены. Adorn начнёт с чистого листа.",
        "This permanently deletes your Adorn account and all of its data. This can’t be undone.": "Это навсегда удалит твой аккаунт Adorn и все его данные. Отменить это нельзя.",
        "Your profile, photo and face scan results": "Твой профиль, фото и результаты сканирования лица",
        "Your bag, rituals, glow-up streak and credits": "Твоя косметичка, ритуалы, серия glow-up и кредиты",
        "All chats, settings and your AI consent": "Все чаты, настройки и твоё согласие на ИИ",
        "The link to your Apple or Google sign-in": "Связь с твоим входом через Apple или Google",
        "Your account couldn’t be deleted right now. Check your connection and try again.": "Сейчас не удалось удалить аккаунт. Проверь подключение и попробуй ещё раз.",
        "Nothing is sent to Anthropic without your explicit consent. If you turn AI data sharing off, the assistant stays off until you agree again.":
            "Без твоего явного согласия в Anthropic ничего не отправляется. Если ты отключишь передачу данных ИИ, ассистент останется выключенным, пока ты снова не согласишься.",
        "Your profile, bag, rituals, streak, chats and credits are stored on this device. “Delete account” removes all of it permanently.":
            "Твой профиль, косметичка, ритуалы, серия, чаты и кредиты хранятся на этом устройстве. «Удалить аккаунт» навсегда удаляет всё это.",
        "On. Your messages are sent to Anthropic (Claude API) to write replies.": "Вкл. Твои сообщения отправляются в Anthropic (Claude API) для написания ответов.",
        "Off. The assistant asks for your consent before anything is sent.": "Выкл. Ассистент запросит твоё согласие, прежде чем что-либо отправить.",
        "Permanently deletes your account and all of its data.": "Навсегда удаляет твой аккаунт и все его данные.",
    },
    "fr": {
        "To provide the chat and assistant experience, the messages you write and related context data are securely sent to the servers of Anthropic (Claude API), our AI processing partner.":
            "Pour fournir l’expérience de chat et d’assistant, les messages que tu écris et les données de contexte associées sont transmis de manière sécurisée aux serveurs d’Anthropic (Claude API), notre partenaire de traitement IA.",
        "What is sent: your message, the conversation so far, and the profile, bag and preference details Adorn uses to tailor the reply. Photos only when you ask Adorn to look at one.":
            "Ce qui est envoyé : ton message, la conversation jusqu’ici et les informations de profil, de trousse et de préférences qu’Adorn utilise pour adapter la réponse. Les photos, uniquement quand tu demandes à Adorn d’en regarder une.",
        "Nothing is sent until you agree.": "Rien n’est envoyé tant que tu n’as pas accepté.",
        "You can withdraw your consent any time in Settings → Data & privacy.": "Tu peux retirer ton consentement à tout moment dans Réglages → Données et confidentialité.",
        "Your account has been deleted": "Ton compte a été supprimé",
        "All of your Adorn data is gone. Adorn will start fresh.": "Toutes tes données Adorn ont été effacées. Adorn va repartir de zéro.",
        "Delete your account?": "Supprimer ton compte ?",
        "This permanently deletes your Adorn account and all of its data. This can’t be undone.": "Cela supprime définitivement ton compte Adorn et toutes ses données. Cette action est irréversible.",
        "Your profile, photo and face scan results": "Ton profil, ta photo et les résultats du scan du visage",
        "Your bag, rituals, glow-up streak and credits": "Ta trousse, tes rituels, ta série glow-up et tes crédits",
        "All chats, settings and your AI consent": "Toutes les discussions, les réglages et ton consentement IA",
        "The link to your Apple or Google sign-in": "Le lien avec ta connexion Apple ou Google",
        "Your account couldn’t be deleted right now. Check your connection and try again.": "Ton compte n’a pas pu être supprimé pour le moment. Vérifie ta connexion et réessaie.",
        "Nothing is sent to Anthropic without your explicit consent. If you turn AI data sharing off, the assistant stays off until you agree again.":
            "Rien n’est envoyé à Anthropic sans ton consentement explicite. Si tu désactives le partage de données IA, l’assistant reste désactivé jusqu’à ce que tu acceptes à nouveau.",
        "Your profile, bag, rituals, streak, chats and credits are stored on this device. “Delete account” removes all of it permanently.":
            "Ton profil, ta trousse, tes rituels, ta série, tes discussions et tes crédits sont stockés sur cet appareil. « Supprimer le compte » efface tout définitivement.",
        "On. Your messages are sent to Anthropic (Claude API) to write replies.": "Activé. Tes messages sont envoyés à Anthropic (Claude API) pour rédiger les réponses.",
        "Off. The assistant asks for your consent before anything is sent.": "Désactivé. L’assistant demande ton consentement avant tout envoi.",
        "Permanently deletes your account and all of its data.": "Supprime définitivement ton compte et toutes ses données.",
    },
    "ar": {
        # "لـ" + başlıktaki "ال" → "لـالعناية" hatası; edatsız kurgu
        "Let's make a little space for you. Here's a starting point for {title}, about {time}.":
            "لنخصص لك مساحة صغيرة. إليك نقطة بداية: {title}، تستغرق نحو {time}.",
    },
}

# İngilizce kaynak düzeltmesi: eski anahtarın çevirisi yeni anahtara taşınır (tr için düzeltilmiş hâli)
OLD_SLIDE = "Slide or tap to what fits you. Anything you leave empty stays unknown; Adorn never assumes it."
NEW_SLIDE = "Slide or tap to choose what fits you. Anything you leave empty stays unknown; Adorn never assumes it."
SLIDE_TR = "Sana uyanı seçmek için kaydır ya da dokun. Boş bıraktığın her şey bilinmeyen kalır; Adorn asla varsayımda bulunmaz."

for lang in LANGS:
    path = os.path.join(L10N, f"{lang}.json")
    d = json.load(open(path, encoding="utf-8"))
    for k, v in zip(NEW_K, NEW[lang]):
        d.setdefault(k, v)
    fair, light, deep, rich = TONE[lang]
    for name, v in (("Fair", fair), ("Light", light), ("Deep", deep), ("Rich", rich)):
        d[f"tone:{name}"] = v
    d["Light"] = light
    d["Rich"] = rich
    for k, v in FIX.get(lang, {}).items():
        d[k] = v
    if lang == "tr":
        d[NEW_SLIDE] = SLIDE_TR
    elif OLD_SLIDE in d:
        d.setdefault(NEW_SLIDE, d[OLD_SLIDE])
    open(path, "w", encoding="utf-8").write(json.dumps(d, ensure_ascii=False, separators=(",", ":")))
print(f"{len(LANGS)} dil, {len(NEW_K)} yeni metin, {sum(len(v) for v in FIX.values())} düzeltme")
