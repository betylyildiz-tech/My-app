# 21. tur (m): tepsi "Hide" etiketi, yeni örnek cevap metinleri, Arapçada kalan dişil hitapların düzeltmesi
# ve yasal sayfaların dar ekran düzeltmesi (sayfalar 20k'nin üreticisiyle yeniden üretilir).
# Kullanım: python3 dev/l10n_round21m.py   (tekrar çalıştırmak güvenlidir)
import json, os

L10N = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "l10n")
LANGS = ["tr", "de", "es", "fr", "it", "pt", "ru", "ar", "zh", "ja", "ko", "fi", "sv"]

NEW = {
    "Hide": {
        "tr": "Gizle", "de": "Ausblenden", "es": "Ocultar", "fr": "Masquer", "it": "Nascondi", "pt": "Ocultar",
        "ru": "Скрыть", "ar": "إخفاء", "zh": "隐藏", "ja": "隠す", "ko": "숨기기", "fi": "Piilota", "sv": "Dölj",
    },
    "{n} more": {
        "tr": "{n} tür daha", "de": "{n} weitere", "es": "{n} más", "fr": "{n} autres", "it": "altri {n}", "pt": "mais {n}",
        "ru": "ещё {n}", "ar": "{n} أخرى", "zh": "另外{n}种", "ja": "ほか{n}種類", "ko": "그 외 {n}가지", "fi": "{n} muuta", "sv": "{n} till",
    },
    # Açılış: ürün türü sorulduysa
    "Let's find the right {kind} for you.": {
        "tr": "Sana uygun {kind} seçimini birlikte yapalım.",
        "de": "Finden wir heraus, was bei {kind} zu dir passt.",
        "es": "Veamos qué {kind} te va mejor.",
        "fr": "Voyons ce qui te va le mieux en {kind}.",
        "it": "Vediamo quale {kind} ti sta meglio.",
        "pt": "Vamos ver qual {kind} combina mais com você.",
        "ru": "Подберём, что тебе подойдёт: {kind}.",
        "ar": "لنختر معًا ما يناسبك من {kind}.",
        "zh": "我们一起找到适合你的{kind}。",
        "ja": "あなたに合う{kind}を一緒に探しましょう。",
        "ko": "잘 맞는 {kind} 제품을 함께 찾아볼게요.",
        "fi": "Etsitään sinulle sopiva: {kind}.",
        "sv": "Vi hittar rätt {kind} för dig.",
    },
    "Good question. Let's find the right {kind} for you.": {
        "tr": "Güzel soru. Sana uygun {kind} seçimini birlikte yapalım.",
        "de": "Gute Frage. Finden wir heraus, was bei {kind} zu dir passt.",
        "es": "Buena pregunta. Veamos qué {kind} te va mejor.",
        "fr": "Bonne question. Voyons ce qui te va le mieux en {kind}.",
        "it": "Bella domanda. Vediamo quale {kind} ti sta meglio.",
        "pt": "Boa pergunta. Vamos ver qual {kind} combina mais com você.",
        "ru": "Хороший вопрос. Подберём, что тебе подойдёт: {kind}.",
        "ar": "سؤال جميل. لنختر معًا ما يناسبك من {kind}.",
        "zh": "好问题。我们一起找到适合你的{kind}。",
        "ja": "いい質問ですね。あなたに合う{kind}を一緒に探しましょう。",
        "ko": "좋은 질문이에요. 잘 맞는 {kind} 제품을 함께 찾아볼게요.",
        "fi": "Hyvä kysymys. Etsitään sinulle sopiva: {kind}.",
        "sv": "Bra fråga. Vi hittar rätt {kind} för dig.",
    },
    "For fine lines around the eyes, a gentle eye cream and daily SPF are the best place to start.": {
        "tr": "Göz çevresindeki ince çizgiler için en iyi başlangıç nazik bir göz kremi ve her gün güneş koruyucu.",
        "de": "Bei feinen Linien um die Augen sind eine sanfte Augencreme und täglicher Sonnenschutz der beste Anfang.",
        "es": "Para las líneas finas alrededor de los ojos, lo mejor para empezar es un contorno de ojos suave y protector solar a diario.",
        "fr": "Pour les ridules autour des yeux, un soin contour des yeux doux et une protection solaire quotidienne sont le meilleur point de départ.",
        "it": "Per le linee sottili intorno agli occhi, il punto di partenza migliore è un contorno occhi delicato con la protezione solare ogni giorno.",
        "pt": "Para linhas finas ao redor dos olhos, o melhor começo é um creme para os olhos suave e protetor solar todos os dias.",
        "ru": "При мелких морщинках вокруг глаз лучше всего начать с мягкого крема для век и ежедневного SPF.",
        "ar": "لخطوط العين الرفيعة، أفضل بداية كريم لطيف لمحيط العين وواقي شمس يوميًا.",
        "zh": "针对眼周细纹，最好从温和的眼霜和每天防晒开始。",
        "ja": "目もとの小じわには、やさしいアイクリームと毎日の日焼け止めから始めるのがいちばんです。",
        "ko": "눈가 잔주름에는 순한 아이크림과 매일 바르는 자외선 차단제로 시작하는 게 가장 좋아요.",
        "fi": "Silmänympärysten juonteisiin paras alku on hellävarainen silmänympärysvoide ja päivittäinen aurinkosuoja.",
        "sv": "För fina linjer runt ögonen är en mild ögonkräm och dagligt solskydd den bästa början.",
    },
    "Let's check your shade match.": {
        "tr": "Ton uyumuna birlikte bakalım.",
        "de": "Schauen wir, ob der Farbton zu dir passt.",
        "es": "Veamos si el tono te queda bien.",
        "fr": "Vérifions si la teinte te correspond.",
        "it": "Vediamo se la tonalità è giusta per te.",
        "pt": "Vamos ver se o tom combina com você.",
        "ru": "Проверим, подходит ли тебе оттенок.",
        "ar": "لنتحقق من تطابق الدرجة مع بشرتك.",
        "zh": "我们来看看色号是否适合你。",
        "ja": "色が合っているか一緒に確かめましょう。",
        "ko": "호수가 잘 맞는지 함께 확인해 볼게요.",
        "fi": "Katsotaan, sopiiko sävy sinulle.",
        "sv": "Vi kollar om nyansen passar dig.",
    },
    "Here's a simple plan for both: {morning} to start the day, and {evening} at night.": {
        "tr": "İkisi için basit bir plan: güne {morning} ile başla, günü {evening} ile kapat.",
        "de": "Ein einfacher Plan für beides: „{morning}“ zum Start in den Tag und „{evening}“ am Abend.",
        "es": "Un plan sencillo para ambos: {morning} para empezar el día y {evening} por la noche.",
        "fr": "Un plan simple pour les deux : {morning} pour commencer la journée, et {evening} le soir.",
        "it": "Un piano semplice per entrambi: {morning} per iniziare la giornata e {evening} la sera.",
        "pt": "Um plano simples para os dois: {morning} para começar o dia e {evening} à noite.",
        "ru": "Простой план на утро и вечер: «{morning}» в начале дня и «{evening}» вечером.",
        "ar": "خطة بسيطة للوقتين: {morning} لبدء اليوم، و{evening} في المساء.",
        "zh": "早晚都有简单计划：早上做{morning}，晚上做{evening}。",
        "ja": "朝と夜のシンプルなプラン：朝は{morning}、夜は{evening}。",
        "ko": "아침과 저녁을 위한 간단한 계획: 아침에는 {morning}, 밤에는 {evening}.",
        "fi": "Yksinkertainen suunnitelma molempiin: {morning} päivän aluksi ja {evening} illalla.",
        "sv": "En enkel plan för båda: {morning} när dagen börjar och {evening} på kvällen.",
    },
    # Sakal
    "For beard care, look after the skin underneath as well as the hair.": {
        "tr": "Sakal bakımında sakalın altındaki cilde de kıllar kadar özen göster.",
        "de": "Bei der Bartpflege zählt die Haut darunter genauso wie das Haar.",
        "es": "Para cuidar la barba, atiende tanto la piel de debajo como el pelo.",
        "fr": "Pour l’entretien de la barbe, prends soin de la peau en dessous autant que des poils.",
        "it": "Per la cura della barba, occupati della pelle sotto tanto quanto dei peli.",
        "pt": "No cuidado com a barba, cuide da pele por baixo tanto quanto dos fios.",
        "ru": "Ухаживая за бородой, заботься и о коже под ней, а не только о волосах.",
        "ar": "عند العناية باللحية، اهتم بالبشرة تحتها كما تهتم بالشعر.",
        "zh": "护理胡子时，胡子下面的皮肤和胡子本身一样重要。",
        "ja": "ひげのお手入れでは、毛だけでなくその下の肌もケアしましょう。",
        "ko": "수염 관리는 수염만큼 그 아래 피부도 함께 챙기는 게 중요해요.",
        "fi": "Parran hoidossa iho parran alla on yhtä tärkeä kuin karvat.",
        "sv": "Vid skäggvård är huden under lika viktig som håret.",
    },
    "Wash your beard and the skin underneath with a gentle cleanser, then massage a few drops of beard oil into the skin while it is still slightly damp. Comb it through every day to spread the oil and lift ingrown hairs. If the skin gets red or itchy, trim instead of shaving close and skip alcohol-heavy aftershaves.": {
        "tr": "Sakalını ve altındaki cildi nazik bir temizleyiciyle yıka, sonra cilt hâlâ hafif nemliyken birkaç damla sakal yağını cilde masaj yaparak yedir. Yağı yaymak ve batık kılları kaldırmak için her gün tara. Cilt kızarır ya da kaşınırsa dipten tıraş yerine düzelt ve alkolü yüksek tıraş losyonlarından kaçın.",
        "de": "Wasche Bart und Haut darunter mit einem milden Reiniger und massiere dann ein paar Tropfen Bartöl in die noch leicht feuchte Haut ein. Kämme den Bart jeden Tag durch, um das Öl zu verteilen und eingewachsene Haare zu lösen. Wird die Haut rot oder juckt sie, lieber trimmen statt glatt rasieren und auf stark alkoholhaltiges Aftershave verzichten.",
        "es": "Lava la barba y la piel de debajo con un limpiador suave y luego masajea unas gotas de aceite para barba en la piel mientras sigue un poco húmeda. Péinala cada día para repartir el aceite y levantar los pelos encarnados. Si la piel se enrojece o pica, recórtala en lugar de afeitarla al ras y evita los aftershaves con mucho alcohol.",
        "fr": "Lave ta barbe et la peau en dessous avec un nettoyant doux, puis masse quelques gouttes d’huile à barbe sur la peau encore légèrement humide. Peigne-la chaque jour pour répartir l’huile et dégager les poils incarnés. Si la peau rougit ou démange, taille plutôt que de raser de près et évite les après-rasages très alcoolisés.",
        "it": "Lava la barba e la pelle sotto con un detergente delicato, poi massaggia qualche goccia di olio da barba sulla pelle ancora leggermente umida. Pettinala ogni giorno per distribuire l’olio e sollevare i peli incarniti. Se la pelle si arrossa o prude, regola la barba invece di raderla a zero ed evita i dopobarba ricchi di alcol.",
        "pt": "Lave a barba e a pele por baixo com um limpador suave e depois massageie algumas gotas de óleo para barba na pele ainda levemente úmida. Penteie todos os dias para espalhar o óleo e soltar os pelos encravados. Se a pele ficar vermelha ou coçar, apare em vez de raspar rente e evite loções pós-barba com muito álcool.",
        "ru": "Мой бороду и кожу под ней мягким очищающим средством, затем вотри несколько капель масла для бороды в ещё слегка влажную кожу. Расчёсывай бороду каждый день, чтобы распределить масло и освободить вросшие волоски. Если кожа краснеет или чешется, лучше подравнивай, а не брей начисто, и откажись от лосьонов после бритья с большим количеством спирта.",
        "ar": "اغسل لحيتك والبشرة تحتها بغسول لطيف، ثم دلّك بضع قطرات من زيت اللحية في البشرة وهي ما زالت رطبة قليلًا. سرّحها كل يوم لتوزيع الزيت ورفع الشعر النامي تحت الجلد. إذا احمرّت البشرة أو شعرت بحكة، فهذّب اللحية بدل الحلاقة القريبة وتجنّب منتجات ما بعد الحلاقة الغنية بالكحول.",
        "zh": "用温和的洁面产品清洗胡子和下面的皮肤，趁皮肤还微湿时，把几滴胡须油按摩进皮肤。每天梳理，让油分布均匀并带起内生毛。如果皮肤发红或发痒，改为修剪而不是贴肤剃净，并避免酒精含量高的须后水。",
        "ja": "ひげとその下の肌をやさしい洗顔料で洗い、肌がまだ少し湿っているうちにひげ用オイルを数滴なじませます。毎日とかしてオイルを行き渡らせ、埋没毛を起こしましょう。赤みやかゆみが出たら深剃りせずに整える程度にし、アルコールの多いアフターシェーブは避けましょう。",
        "ko": "순한 클렌저로 수염과 그 아래 피부를 씻은 뒤, 피부가 살짝 촉촉할 때 수염 오일 몇 방울을 피부에 마사지하듯 발라 주세요. 매일 빗어서 오일을 고루 펴고 파고드는 털을 세워 주세요. 피부가 붉어지거나 가려우면 바짝 면도하는 대신 다듬기만 하고, 알코올이 많은 애프터셰이브는 피하세요.",
        "fi": "Pese parta ja sen alla oleva iho miedolla puhdistusaineella ja hiero sitten muutama tippa partaöljyä vielä hieman kosteaan ihoon. Kampaa parta joka päivä, jotta öljy levittyy ja sisäänkasvaneet karvat nousevat. Jos iho punoittaa tai kutisee, trimmaa mieluummin kuin ajat tarkasti, ja vältä runsaasti alkoholia sisältäviä partavesiä.",
        "sv": "Tvätta skägget och huden under med en mild rengöring och massera sedan in några droppar skäggolja i huden medan den fortfarande är lätt fuktig. Kamma igenom skägget varje dag för att fördela oljan och lyfta inåtväxande hår. Om huden blir röd eller kliar, trimma i stället för att raka tätt och undvik rakvatten med mycket alkohol.",
    },
    "With oily skin, choose a light, non-comedogenic oil such as jojoba or squalane, or a light gel instead of a heavy balm, and wash the beard area morning and evening.": {
        "tr": "Yağlı ciltte jojoba ya da skualan gibi hafif, gözenek tıkamayan bir yağ ya da ağır bir balm yerine hafif bir jel seç; sakal bölgesini sabah ve akşam yıka.",
        "de": "Bei fettiger Haut ein leichtes, nicht komedogenes Öl wie Jojoba oder Squalan oder ein leichtes Gel statt eines schweren Balsams wählen und die Bartpartie morgens und abends waschen.",
        "es": "Con piel grasa, elige un aceite ligero y no comedogénico como el de jojoba o el escualano, o un gel ligero en lugar de un bálsamo denso, y lava la zona de la barba por la mañana y por la noche.",
        "fr": "Avec une peau grasse, choisis une huile légère et non comédogène comme le jojoba ou le squalane, ou un gel léger plutôt qu’un baume riche, et lave la zone de la barbe matin et soir.",
        "it": "Con la pelle grassa, scegli un olio leggero e non comedogeno come jojoba o squalano, oppure un gel leggero al posto di un balsamo ricco, e lava la zona della barba mattina e sera.",
        "pt": "Com pele oleosa, escolha um óleo leve e não comedogênico, como jojoba ou esqualano, ou um gel leve em vez de um bálsamo pesado, e lave a área da barba de manhã e à noite.",
        "ru": "При жирной коже выбирай лёгкое некомедогенное масло, например жожоба или сквалан, или лёгкий гель вместо плотного бальзама, и умывай зону бороды утром и вечером.",
        "ar": "مع البشرة الدهنية، اختر زيتًا خفيفًا لا يسد المسام مثل الجوجوبا أو السكوالان، أو جلًا خفيفًا بدل البلسم الثقيل، واغسل منطقة اللحية صباحًا ومساءً.",
        "zh": "油性皮肤可选荷荷巴油或角鲨烷这类轻薄、不致痘的油，或用清爽的啫喱代替厚重的胡须膏，并早晚清洗胡子区域。",
        "ja": "脂性肌なら、ホホバやスクワランのような軽くてノンコメドジェニックなオイルか、重いバームの代わりに軽いジェルを選び、ひげのまわりを朝晩洗いましょう。",
        "ko": "지성 피부라면 호호바나 스쿠알란처럼 가볍고 모공을 막지 않는 오일, 또는 무거운 밤 대신 가벼운 젤을 고르고, 수염 부위를 아침저녁으로 씻어 주세요.",
        "fi": "Rasvaiselle iholle valitse kevyt, ihohuokosia tukkimaton öljy, kuten jojoba tai skvalaani, tai raskaan balmin sijaan kevyt geeli, ja pese parta-alue aamuin illoin.",
        "sv": "Med fet hud, välj en lätt, icke-komedogen olja som jojoba eller skvalan, eller en lätt gel i stället för en tung balm, och tvätta skäggområdet morgon och kväll.",
    },
    "Once a week, trim to keep the shape and gently exfoliate the skin around the beard to prevent ingrown hairs. Patch test a new beard oil on your jaw for a day or two first.": {
        "tr": "Haftada bir, şeklini korumak için düzelt ve batık kılları önlemek için sakal çevresindeki cildi nazikçe arındır. Yeni bir sakal yağını önce bir iki gün çene hattında dene.",
        "de": "Einmal pro Woche den Bart in Form trimmen und die Haut rund um den Bart sanft peelen, um eingewachsenen Haaren vorzubeugen. Teste ein neues Bartöl zuerst ein, zwei Tage am Kiefer.",
        "es": "Una vez a la semana, recórtala para mantener la forma y exfolia con suavidad la piel alrededor de la barba para evitar pelos encarnados. Prueba primero un aceite para barba nuevo en la mandíbula durante uno o dos días.",
        "fr": "Une fois par semaine, taille-la pour garder la forme et exfolie doucement la peau autour de la barbe pour éviter les poils incarnés. Teste d’abord une nouvelle huile à barbe sur la mâchoire pendant un ou deux jours.",
        "it": "Una volta a settimana, regolala per mantenere la forma ed esfolia delicatamente la pelle intorno alla barba per prevenire i peli incarniti. Prova prima un nuovo olio da barba sulla mandibola per un giorno o due.",
        "pt": "Uma vez por semana, apare para manter o formato e esfolie com delicadeza a pele ao redor da barba para evitar pelos encravados. Teste um óleo para barba novo na mandíbula por um ou dois dias antes.",
        "ru": "Раз в неделю подравнивай бороду, чтобы сохранить форму, и мягко отшелушивай кожу вокруг неё, чтобы не было вросших волосков. Новое масло для бороды сначала проверь на линии челюсти в течение дня-двух.",
        "ar": "مرة في الأسبوع، هذّب اللحية للحفاظ على شكلها وقشّر البشرة حولها بلطف لتجنّب الشعر النامي تحت الجلد. جرّب أي زيت لحية جديد على خط الفك يومًا أو يومين أولًا.",
        "zh": "每周修剪一次保持造型，并温和去除胡子周围的角质，预防内生毛。新的胡须油先在下颌处试用一两天。",
        "ja": "週に一度は形を整えるようにトリミングし、ひげのまわりの肌をやさしく角質ケアして埋没毛を防ぎましょう。新しいひげ用オイルは、まずあごのラインで1〜2日試してください。",
        "ko": "일주일에 한 번은 모양을 다듬고, 수염 주변 피부를 부드럽게 각질 관리해 파고드는 털을 예방하세요. 새 수염 오일은 먼저 턱선에 하루이틀 테스트해 보세요.",
        "fi": "Kerran viikossa trimmaa parta muotoonsa ja kuori parran ympäryksen iho hellävaraisesti, jotta karvat eivät kasva sisään. Testaa uutta partaöljyä ensin leukalinjalla päivän tai kaksi.",
        "sv": "En gång i veckan, trimma för att behålla formen och exfoliera huden runt skägget varsamt för att förebygga inåtväxande hår. Testa en ny skäggolja på käklinjen en dag eller två först.",
    },
    # Ruj + profil alt tonu
    "With your warm undertone, coral, terracotta, brick and warm red are the easiest lipstick shades.": {
        "tr": "Sıcak alt tonunla en kolay ruj renkleri mercan, terakota, kiremit ve sıcak kırmızı.",
        "de": "Zu deinem warmen Unterton passen Koralle, Terrakotta, Ziegelrot und warmes Rot am leichtesten.",
        "es": "Con tu subtono cálido, los tonos de labial más fáciles son coral, terracota, ladrillo y rojo cálido.",
        "fr": "Avec ton sous-ton chaud, les teintes de rouge à lèvres les plus faciles sont le corail, le terracotta, le brique et le rouge chaud.",
        "it": "Con il tuo sottotono caldo, i colori di rossetto più facili sono corallo, terracotta, mattone e rosso caldo.",
        "pt": "Com seu subtom quente, os tons de batom mais fáceis são coral, terracota, tijolo e vermelho quente.",
        "ru": "При тёплом подтоне проще всего носить помаду кораллового, терракотового, кирпичного и тёплого красного оттенков.",
        "ar": "مع لون بشرتك الأساسي الدافئ، أسهل ألوان أحمر الشفاه هي المرجاني والتيراكوتا والطوبي والأحمر الدافئ.",
        "zh": "你是暖调肤色，最容易驾驭的口红色是珊瑚色、陶土色、砖红色和暖红色。",
        "ja": "ウォームのアンダートーンなら、コーラル、テラコッタ、レンガ色、温かみのあるレッドの口紅が取り入れやすいです。",
        "ko": "웜 언더톤이라면 코럴, 테라코타, 브릭, 웜 레드 립스틱이 가장 쉽게 어울려요.",
        "fi": "Lämpimällä pohjasävyllä helpoimmat huulipunasävyt ovat koralli, terrakotta, tiilenpunainen ja lämmin punainen.",
        "sv": "Med din varma undertoning är korall, terrakotta, tegel och varmt rött de enklaste läppstiftsnyanserna.",
    },
    "With your cool undertone, berry, plum, rose and blue-red are the easiest lipstick shades.": {
        "tr": "Soğuk alt tonunla en kolay ruj renkleri böğürtlen, mürdüm, gül ve mavi alt tonlu kırmızı.",
        "de": "Zu deinem kühlen Unterton passen Beere, Pflaume, Rosé und blaustichiges Rot am leichtesten.",
        "es": "Con tu subtono frío, los tonos de labial más fáciles son frutos rojos, ciruela, rosa y rojo azulado.",
        "fr": "Avec ton sous-ton froid, les teintes de rouge à lèvres les plus faciles sont les baies, la prune, le rose et le rouge bleuté.",
        "it": "Con il tuo sottotono freddo, i colori di rossetto più facili sono frutti di bosco, prugna, rosa e rosso bluastro.",
        "pt": "Com seu subtom frio, os tons de batom mais fáceis são frutas vermelhas, ameixa, rosa e vermelho azulado.",
        "ru": "При холодном подтоне проще всего носить помаду ягодных, сливовых, розовых и красных с синим подтоном оттенков.",
        "ar": "مع لون بشرتك الأساسي البارد، أسهل ألوان أحمر الشفاه هي التوتي والبرقوقي والوردي والأحمر المائل للأزرق.",
        "zh": "你是冷调肤色，最容易驾驭的口红色是莓果色、梅子色、玫瑰色和蓝调红。",
        "ja": "クールのアンダートーンなら、ベリー、プラム、ローズ、青みのレッドの口紅が取り入れやすいです。",
        "ko": "쿨 언더톤이라면 베리, 플럼, 로즈, 블루 레드 립스틱이 가장 쉽게 어울려요.",
        "fi": "Viileällä pohjasävyllä helpoimmat huulipunasävyt ovat marjainen, luumu, roosa ja sinertävä punainen.",
        "sv": "Med din kalla undertoning är bär, plommon, rosa och blåröd de enklaste läppstiftsnyanserna.",
    },
    "With your neutral undertone, most shades work; dusty rose, mauve and a true red are especially easy.": {
        "tr": "Nötr alt tonunla çoğu renk olur; gül kurusu, leylak ve tam kırmızı özellikle kolay.",
        "de": "Mit deinem neutralen Unterton passen die meisten Farben; Altrosa, Mauve und ein klassisches Rot sind besonders leicht.",
        "es": "Con tu subtono neutro te van casi todos los tonos; el rosa palo, el malva y un rojo puro son especialmente fáciles.",
        "fr": "Avec ton sous-ton neutre, la plupart des teintes fonctionnent ; le vieux rose, le mauve et un vrai rouge sont particulièrement faciles.",
        "it": "Con il tuo sottotono neutro va bene quasi ogni colore; rosa antico, malva e un rosso puro sono particolarmente facili.",
        "pt": "Com seu subtom neutro, quase todos os tons funcionam; rosa antigo, malva e um vermelho clássico são especialmente fáceis.",
        "ru": "При нейтральном подтоне подходит большинство оттенков; особенно легко носить пыльную розу, лиловый и чистый красный.",
        "ar": "مع لون بشرتك الأساسي المحايد تناسبك معظم الألوان؛ والوردي الترابي والموف والأحمر الصريح سهلة بشكل خاص.",
        "zh": "你是中性调肤色，大多数颜色都适合；豆沙玫瑰、淡紫色和正红色尤其容易驾驭。",
        "ja": "ニュートラルのアンダートーンならほとんどの色が似合います。くすみローズ、モーブ、真っ赤は特に取り入れやすいです。",
        "ko": "뉴트럴 언더톤이라면 대부분의 색이 잘 어울려요. 말린 장미, 모브, 정통 레드는 특히 쉬워요.",
        "fi": "Neutraalilla pohjasävyllä useimmat sävyt sopivat; himmeä roosa, malva ja puhdas punainen ovat erityisen helppoja.",
        "sv": "Med din neutrala undertoning fungerar de flesta nyanser; gammelrosa, mauve och ett klassiskt rött är extra enkla.",
    },
    "With your olive undertone, terracotta, rosy brown, warm berry and brick red suit you best; very pale or cool pinks can look grey.": {
        "tr": "Zeytin alt tonuna en çok terakota, gül kahvesi, sıcak böğürtlen ve kiremit kırmızısı yakışır; çok açık ya da soğuk pembeler gri görünebilir.",
        "de": "Zu deinem Oliv-Unterton passen Terrakotta, Rosenholz, warme Beere und Ziegelrot am besten; sehr helle oder kühle Rosatöne können grau wirken.",
        "es": "Con tu subtono oliva te favorecen más el terracota, el marrón rosado, los frutos rojos cálidos y el rojo ladrillo; los rosas muy claros o fríos pueden verse grisáceos.",
        "fr": "Avec ton sous-ton olive, le terracotta, le brun rosé, les baies chaudes et le rouge brique te vont le mieux ; les roses très pâles ou froids peuvent paraître gris.",
        "it": "Con il tuo sottotono oliva ti stanno meglio terracotta, marrone rosato, frutti di bosco caldi e rosso mattone; i rosa molto chiari o freddi possono sembrare grigi.",
        "pt": "Com seu subtom oliva, terracota, marrom rosado, frutas vermelhas quentes e vermelho tijolo combinam mais; rosas muito claros ou frios podem parecer acinzentados.",
        "ru": "При оливковом подтоне лучше всего подходят терракотовый, розово-коричневый, тёплый ягодный и кирпично-красный; очень светлые или холодные розовые могут выглядеть сероватыми.",
        "ar": "مع لون بشرتك الأساسي الزيتوني، تناسبك أكثر ألوان التيراكوتا والبني الوردي والتوتي الدافئ والأحمر الطوبي؛ أما الوردي الفاتح جدًا أو البارد فقد يبدو رماديًا.",
        "zh": "你是橄榄调肤色，最适合陶土色、玫瑰棕、暖莓果色和砖红色；很浅或偏冷的粉色可能显得发灰。",
        "ja": "オリーブのアンダートーンには、テラコッタ、ローズブラウン、温かみのあるベリー、レンガレッドがいちばん似合います。とても淡いピンクや青みピンクはくすんで見えることがあります。",
        "ko": "올리브 언더톤에는 테라코타, 로지 브라운, 웜 베리, 브릭 레드가 가장 잘 어울려요. 아주 연하거나 쿨한 핑크는 칙칙해 보일 수 있어요.",
        "fi": "Oliivisella pohjasävyllä sinulle sopivat parhaiten terrakotta, ruusunruskea, lämmin marja ja tiilenpunainen; hyvin vaaleat tai viileät pinkit voivat näyttää harmailta.",
        "sv": "Med din olivfärgade undertoning passar terrakotta, rosabrunt, varmt bär och tegelrött bäst; mycket ljusa eller kalla rosa kan se gråa ut.",
    },
    "Not sure of your undertone? The short test in your profile can tell you.": {
        "tr": "Alt tonundan emin değil misin? Profilindeki kısa test söyleyebilir.",
        "de": "Unsicher bei deinem Unterton? Der kurze Test in deinem Profil verrät es dir.",
        "es": "¿No sabes cuál es tu subtono? El test breve de tu perfil te lo dice.",
        "fr": "Tu ne connais pas ton sous-ton ? Le petit test de ton profil peut te le dire.",
        "it": "Non conosci il tuo sottotono? Il breve test nel tuo profilo te lo dice.",
        "pt": "Não sabe qual é seu subtom? O teste rápido no seu perfil mostra.",
        "ru": "Не знаешь свой подтон? Короткий тест в профиле подскажет.",
        "ar": "لست متأكدًا من لون بشرتك الأساسي؟ الاختبار القصير في ملفك الشخصي يخبرك به.",
        "zh": "不确定自己的底调？资料里的小测试可以告诉你。",
        "ja": "自分のアンダートーンがわからない？プロフィールの簡単なテストでわかります。",
        "ko": "내 언더톤을 잘 모르겠다면 프로필의 짧은 테스트로 알 수 있어요.",
        "fi": "Etkö tiedä pohjasävyäsi? Profiilisi lyhyt testi kertoo sen.",
        "sv": "Osäker på din undertoning? Det korta testet i din profil kan visa det.",
    },
}
# Var olan yanlış çeviriler: doğrudan atanır.
FIX = {}
# ar: 20k hitabı genel/eril emir kipine getirdi; kalan dişil dizeler (anahtar başlangıcı → yeni metin).
AR = [
    ("Cleanse, retinoid or peptide care, a nourishing cream.", "نظّف، عناية بالريتينويد أو الببتيدات، كريم مغذٍّ."),
    ("How I chose: I left out", "كيف اخترت: استبعدت ما في حقيبتك بالفعل والتزمت بميزانيتك. أضف منتجًا جديدًا واحدًا في كل مرة لتعرف ما يناسب بشرتك."),
    ("Because you noted a cosmetic allergy", "لأنك ذكرت حساسية من مستحضرات التجميل، قدّمت المنتجات الخالية من العطور والمختبرة ضد الحساسية. جرّب أي منتج جديد على باطن الذراع بضعة أيام وراجع قائمة المكونات بحثًا عمّا يسبب لك ردّ فعل."),
    ("Since your lips are sensitive, I chose", "لأن شفتيك حساستان، قدّمت التركيبات الناعمة الشبيهة بالبلسم. أحمر الشفاه السائل المطفأ طويل الثبات قد يجفف الشفاه، فضع تحته طبقة رقيقة من البلسم وأزل لون الشفاه بلطف ليلًا."),
    ("Whether to cover vitiligo", "تغطية البهاق أو عدمها قرارك وحدك؛ كثيرون يظهرون بقعهم بفخر. إن أردت توحيد اللون، اختر كريم الأساس على درجتك الأغمق، وربّت كونسيلر مطابقًا على البقع الفاتحة فقط بطبقات رقيقة، ثم ثبّت بقليل من البودرة. البقع الفاتحة تحترق بسهولة، فضع عليها واقي الشمس يوميًا."),
    ("Step by step: moisturise, then apply foundation", "خطوة بخطوة: رطّب البشرة، ثم ضع كريم الأساس بدرجتك الأغمق في كل مكان عدا البقع. بفرشاة صغيرة ربّت الكونسيلر أو كريم الأساس نفسه على كل بقعة فاتحة وادمج الأطراف فقط. اضغط البودرة فوقه. لتغطية أقوى وأطول ثباتًا ابحث عن كونسيلر تمويه مقاوم للماء، وأزله بلطف ليلًا ببلسم منظف."),
    ("To keep your edges and braids", "لإبعاد الشعر الخفيف عند المنابت والضفائر، مشّط الشعر عند المنابت أولًا، ثم اربط وشاحًا من الساتان أو عصابة عريضة فوق خط الشعر والضفائر قبل البدء. أبقِ كريم الأساس والبودرة على بعد بضعة مليمترات من خط الشعر، وامسح ما يتجاوزه بعود قطن مبلل."),
    ("Afterwards: take the scarf off", "بعد ذلك: انزع الوشاح وأعد ترتيب الشعر عند المنابت إن لزم. قد يتراكم كريم الأساس والبودرة في الضفائر وعند خط الشعر، فنظّف فروة الرأس وخط الشعر بلطف يوم الغسل، وتجنّب شدّ الشعر نفسه بقوة لفترة طويلة."),
    ("Finding your match: swatch", "إيجاد درجتك: جرّب درجتين أو ثلاثًا على خط الفك وانظر إليها في ضوء النهار؛ الدرجة الصحيحة تختفي في بشرتك. الإسفنجة المبللة تعطي أكثر لمسة طبيعية، والفرشاة تغطية أكبر. إن بدت جافة بحلول الظهر، رطّب أكثر أو جرّب تركيبة ساتان."),
    ("Choosing one: a sheer tint", "كيف تختار: اللون الخفيف يناسب البشرة المتجانسة إلى حد ما، وكريم CC يضيف تغطية أكثر قليلًا ويصحح اللون. اختره على لون رقبتك لا يدك، وضع واقي الشمس تحته حتى لو احتوى على SPF."),
    ("Making it disappear:", "اجعله غير مرئي: ضع نقطة صغيرة حيث تحتاج، وانتظر ثواني حتى يدفأ، ثم ربّت الأطراف فقط بطرف إصبعك أو إسفنجة مبللة. تحت العينين اكتفِ بالزاوية الداخلية وثبّته بقليل جدًا من البودرة كي لا يتجمع في الخطوط."),
    ("Placing blush:", "مكان أحمر الخدود: ابتسم وضعه على أعلى نقطة في الخدين وادمجه نحو الصدغين. أحمر الخدود الكريمي قبل البودرة، والبودرة بعدها. ابدأ بنقطة أو لمسة خفيفة؛ الإضافة أسهل من الإزالة."),
    ("Choosing a lip shade:", "اختيار لون الشفاه: درجة أو درجتان أغمق من لون شفتيك الطبيعي هو الخيار الأسهل يوميًا، وللمساء اختر لونًا أعمق. الدرجات الدافئة تناسبها ألوان المرجان والطوبي والأحمر الدافئ، والباردة ألوان التوت والبرقوق والأحمر المائل للأزرق. جفّف بمنديل وضع طبقة ثانية ليدوم."),
    ("Getting the most from it: curl lashes", "للحصول على أفضل نتيجة: لفّ الرموش قبل الماسكارا لا بعدها. أمسك الفرشاة عموديًا للرموش الصغيرة في الزاويتين، وغيّر الماسكارا كل ثلاثة أشهر أو أبكر إن تغيرت رائحتها أو تفتتت."),
    ("Building an eye look:", "بناء مكياج العين: درجة فاتحة على الجفن كله، ودرجة متوسطة في ثنية الجفن بفرشاة ناعمة، ودرجة أغمق في الزاوية الخارجية. ادمج الأطراف حتى لا يبقى خط حاد، ثم كرّر الدرجة الأغمق بخفة تحت الرموش السفلية."),
    ("Drawing liner:", "رسم الآيلاينر: أسند مرفقك على الطاولة وانظر إلى الأسفل في المرآة وارسم خطوطًا قصيرة قرب الرموش ثم صِلها. القلم المدموج بفرشاة صغيرة هو الأسهل، وللذيل اتبع خط الرموش السفلية نحو الأعلى."),
    ("Choosing a powder:", "اختيار البودرة: البودرة الشفافة تناسب البشرة الفاتحة، أما على البشرة المتوسطة والداكنة فالبودرة الملونة تمنع المظهر الرمادي. البودرة السائبة تثبّت أفضل، والمضغوطة أسهل للتعديلات خلال اليوم. تجنّب المناطق الجافة."),
]

for lang in LANGS:
    path = os.path.join(L10N, f"{lang}.json")
    with open(path, encoding="utf-8") as f:
        d = json.load(f)
    for k, tr in NEW.items():
        d.setdefault(k, tr[lang])
    for k, v in FIX.get(lang, {}).items():
        d[k] = v
    if lang == "ar":
        for head, v in AR:
            ks = [k for k in d if k.startswith(head)]
            if len(ks) != 1:
                raise SystemExit(f"ar: '{head}' için {len(ks)} anahtar bulundu")
            d[ks[0]] = v
    open(path, "w", encoding="utf-8").write(json.dumps(d, ensure_ascii=False, separators=(",", ":")))
print("21m çevirileri yazıldı")

# ---------------------------------------------------------------- yasal sayfalar: dar ekran (%200 yakınlaştırma)
# Sayfalar 20k'nin üreticisiyle yeniden üretilir; yalnızca stil değişir. 20k'nin çeviri yazma döngüsü
# burada kapatılır (yukarıdaki düzeltmeler ezilmesin diye), yalnızca sayfa üretimi çalışır.
# - Başlık satırı sarılabilir: dil seçici sığmazsa alt satıra iner, sayfa yatay taşmaz.
# - Uzun sözcükler (de "Datenschutzerklärung") satıra sığmazsa bölünür.
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, "l10n_round20k.py"), encoding="utf-8").read()


def sub1(s, a, b):
    if s.count(a) != 1:
        raise SystemExit(f"21m: 20k üreticisinde beklenen metin yok: {a[:50]}")
    return s.replace(a, b)


src = sub1(src, """    save(lang, d)
print(f"{len(LANGS)} dil güncellendi")""", """    pass""")
src = sub1(src, "header{display:flex;align-items:center;justify-content:space-between;gap:12px;margin-bottom:28px}",
           "header{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:12px;margin-bottom:28px}")
src = sub1(src, ".lang{position:relative;display:inline-flex;",
           ".lang{position:relative;display:inline-flex;max-width:100%;")
src = sub1(src, ".lang select{appearance:none;-webkit-appearance:none;",
           ".lang select{max-width:100%;text-overflow:ellipsis;appearance:none;-webkit-appearance:none;")
src = sub1(src, "html,body{margin:0;background:var(--bg);color:var(--ink)}",
           "html,body{margin:0;background:var(--bg);color:var(--ink)}\nh1,h2,p,li,footer a{overflow-wrap:break-word;hyphens:auto}")
src = sub1(src, "// Bu sayfa l10n/*.json'daki uygulama içi metinlerden dev/l10n_round20k.py ile üretilir; elle düzenleme.",
           "// Bu sayfa l10n/*.json'daki uygulama içi metinlerden dev/l10n_round20k.py (stil: dev/l10n_round21m.py) ile üretilir; elle düzenleme.")
exec(compile(src, "l10n_round20k.py", "exec"), {"__file__": os.path.join(HERE, "l10n_round20k.py"), "__name__": "l10n_round20k"})
