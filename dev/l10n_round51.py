# Elli birinci turun yeni metinlerini l10n/*.json dosyalarına ekler (İngilizce metin → çeviri).
# Kullanım: python3 dev/l10n_round51.py   (tekrar çalıştırmak güvenlidir)
import json, os

L10N = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "l10n")
K = [
    "Choose a plan",
    "Adorn’s pick",
    "Choose {plan}",
    "From {price} a month",
    "From {price} a month. Messages don’t use credits.",
    "Your daily questions never stop halfway",
    "Snap a product, see if it suits you",
    "Know before you buy, waste no money",
    "Ask whenever it crosses your mind, no limit",
    "Answers that know your skin, hair and bag",
    "Get ready together for work, parties and trips",
    "Learn professional makeup at home, step by step",
    "Stuck? Send a photo and hear the next step",
    "By your side from start to finish, no limit",
]
T = {
    "tr": ["Paketini seç", "Adorn'un önerisi", "{plan} paketini seç", "Aylık {price}'dan başlar", "Aylık {price}'dan başlar. Mesajlar kredi harcamaz.", "Günlük soruların yarıda kalmaz", "Ürünü çek, sana uyar mı hemen gör", "Almadan önce bil, boşa para harcama", "Aklına geldikçe sor, sınırı yok", "Cildini, saçını, çantanı bilen cevaplar", "İşe, davete, tatile birlikte hazırlanın", "Profesyonel makyajı evinde adım adım öğren", "Takıldın mı? Fotoğraf at, sıradaki adımı söylesin", "Baştan sona yanında, sınırsız sor"],
    "de": ["Paket wählen", "Adorns Empfehlung", "{plan} wählen", "Ab {price} im Monat", "Ab {price} im Monat. Nachrichten verbrauchen keine Credits.", "Deine täglichen Fragen bleiben nie offen", "Produkt fotografieren und sehen, ob es passt", "Vor dem Kauf Bescheid wissen, Geld sparen", "Frag, wann immer dir etwas einfällt, ohne Limit", "Antworten, die Haut, Haar und Tasche kennen", "Macht euch gemeinsam fertig für Job, Feier, Reise", "Profi-Make-up zu Hause Schritt für Schritt lernen", "Kommst du nicht weiter? Foto senden, nächster Schritt kommt", "Von Anfang bis Ende dabei, ohne Limit"],
    "es": ["Elige un plan", "Recomendado por Adorn", "Elegir {plan}", "Desde {price} al mes", "Desde {price} al mes. Los mensajes no gastan créditos.", "Tus preguntas diarias no se quedan a medias", "Haz una foto al producto y mira si te va", "Infórmate antes de comprar y no malgastes", "Pregunta cuando se te ocurra, sin límite", "Respuestas que conocen tu piel, pelo y neceser", "Preparaos juntos para el trabajo, fiestas y viajes", "Aprende maquillaje profesional en casa, paso a paso", "¿Te atascas? Envía una foto y sabrás el siguiente paso", "A tu lado de principio a fin, sin límite"],
    "fr": ["Choisir une formule", "Le choix d’Adorn", "Choisir {plan}", "À partir de {price} par mois", "À partir de {price} par mois. Les messages n’utilisent pas de crédits.", "Vos questions du jour ne restent plus en suspens", "Photographiez un produit, voyez s’il vous va", "Savoir avant d’acheter, sans gaspiller", "Demandez dès que vous y pensez, sans limite", "Des réponses qui connaissent peau, cheveux et trousse", "Préparez-vous ensemble : travail, fête, voyage", "Apprenez le maquillage pro chez vous, pas à pas", "Bloqué ? Envoyez une photo pour l’étape suivante", "À vos côtés du début à la fin, sans limite"],
    "it": ["Scegli un piano", "Consigliato da Adorn", "Scegli {plan}", "Da {price} al mese", "Da {price} al mese. I messaggi non usano crediti.", "Le domande di ogni giorno non restano a metà", "Fotografa un prodotto e vedi se fa per te", "Sai prima di comprare, non sprechi soldi", "Chiedi quando ti viene in mente, senza limiti", "Risposte che conoscono pelle, capelli e trousse", "Preparatevi insieme per lavoro, feste e viaggi", "Impara il trucco professionale a casa, passo dopo passo", "Qualche dubbio? Manda una foto e scopri il passo dopo", "Al tuo fianco dall’inizio alla fine, senza limiti"],
    "pt": ["Escolhe um plano", "Escolha da Adorn", "Escolher {plan}", "Desde {price} por mês", "Desde {price} por mês. As mensagens não gastam créditos.", "As tuas perguntas do dia não ficam a meio", "Fotografa um produto e vê se te fica bem", "Sabe antes de comprar e não gastes à toa", "Pergunta sempre que quiseres, sem limite", "Respostas que conhecem a tua pele, cabelo e bolsa", "Preparem-se juntos para trabalho, festas e viagens", "Aprende maquilhagem profissional em casa, passo a passo", "Ficaste a meio? Envia uma foto e vê o passo seguinte", "Ao teu lado do início ao fim, sem limite"],
    "ru": ["Выберите тариф", "Выбор Adorn", "Выбрать {plan}", "От {price} в месяц", "От {price} в месяц. Сообщения не расходуют кредиты.", "Ежедневные вопросы не остаются без ответа", "Снимите продукт и узнайте, подходит ли он", "Узнайте до покупки и не тратьте зря", "Спрашивайте когда угодно, без лимита", "Ответы, которые знают кожу, волосы и косметичку", "Вместе соберётесь на работу, праздник, в поездку", "Учитесь профессиональному макияжу дома, по шагам", "Не выходит? Отправьте фото и узнайте следующий шаг", "Рядом от начала до конца, без лимита"],
    "ar": ["اختر باقة", "اختيار Adorn", "اختر {plan}", "ابتداءً من {price} شهريًا", "ابتداءً من {price} شهريًا. الرسائل لا تستهلك رصيدًا.", "أسئلتك اليومية لا تتوقف في منتصفها", "صوّر المنتج واعرف إن كان يناسبك", "اعرف قبل أن تشتري ولا تهدر مالك", "اسأل كلما خطر ببالك، بلا حدود", "إجابات تعرف بشرتك وشعرك وحقيبتك", "استعدّا معًا للعمل والحفلات والسفر", "تعلّم المكياج الاحترافي في المنزل خطوة بخطوة", "توقفت؟ أرسل صورة واعرف الخطوة التالية", "بجانبك من البداية إلى النهاية، بلا حدود"],
    "zh": ["选择套餐", "Adorn 推荐", "选择 {plan}", "每月 {price} 起", "每月 {price} 起。消息不消耗积分。", "每天的问题不再问到一半", "拍下产品，马上知道适不适合你", "买之前先了解，不花冤枉钱", "想到就问，没有上限", "懂你的皮肤、头发和化妆包", "上班、聚会、旅行，一起准备", "在家一步步学会专业化妆", "卡住了？发张照片，告诉你下一步", "从头到尾陪着你，没有上限"],
    "ja": ["プランを選ぶ", "Adorn のおすすめ", "{plan} を選ぶ", "月額 {price} から", "月額 {price} から。メッセージでクレジットは減りません。", "毎日の質問が途中で止まりません", "商品を撮れば、合うかすぐわかる", "買う前にわかるから、ムダ買いしない", "思いついたらいつでも、制限なし", "肌も髪もポーチも知っている回答", "仕事も、パーティーも、旅行も一緒に準備", "プロのメイクを自宅で一歩ずつ学べる", "迷ったら写真を送るだけ。次の一手がわかる", "最初から最後までそばに、制限なし"],
    "ko": ["요금제 선택", "Adorn 추천", "{plan} 선택", "월 {price}부터", "월 {price}부터. 메시지는 크레딧을 쓰지 않아요.", "매일 하는 질문이 중간에 끊기지 않아요", "제품을 찍으면 나에게 맞는지 바로 알아요", "사기 전에 알고, 돈 낭비는 그만", "생각날 때마다 물어보세요, 제한 없이", "내 피부, 머리, 파우치를 아는 답변", "출근도 파티도 여행도 함께 준비해요", "집에서 차근차근 배우는 프로 메이크업", "막혔나요? 사진을 보내면 다음 단계를 알려줘요", "처음부터 끝까지 곁에, 제한 없이"],
    "fi": ["Valitse paketti", "Adornin valinta", "Valitse {plan}", "Alkaen {price}/kk", "Alkaen {price}/kk. Viestit eivät kuluta krediittejä.", "Arjen kysymykset eivät jää kesken", "Kuvaa tuote ja näe, sopiiko se sinulle", "Tiedä ennen ostoa, älä tuhlaa rahaa", "Kysy aina kun tulee mieleen, rajatta", "Vastaukset, jotka tuntevat ihosi, hiuksesi ja laukkusi", "Valmistaudutaan yhdessä töihin, juhliin ja matkoille", "Opi ammattimeikki kotona askel askeleelta", "Jäitkö jumiin? Lähetä kuva ja kuule seuraava vaihe", "Vierelläsi alusta loppuun, rajatta"],
    "sv": ["Välj ett paket", "Adorns val", "Välj {plan}", "Från {price} i månaden", "Från {price} i månaden. Meddelanden drar inga krediter.", "Dina vardagsfrågor stannar aldrig halvvägs", "Fota en produkt och se om den passar dig", "Vet innan du köper, slösa inga pengar", "Fråga när du vill, utan gräns", "Svar som känner din hud, ditt hår och din väska", "Gör er redo ihop för jobb, fest och resa", "Lär dig proffsmakeup hemma, steg för steg", "Kört fast? Skicka en bild och få nästa steg", "Vid din sida från början till slut, utan gräns"],
}
for lang, vals in T.items():
    assert len(vals) == len(K), lang
    path = os.path.join(L10N, f"{lang}.json")
    with open(path, encoding="utf-8") as f:
        d = json.load(f)
    for k, v in zip(K, vals):
        d.setdefault(k, v)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(d, f, ensure_ascii=False, separators=(",", ":"))
print(f"{len(T)} dil, {len(K)} metin")
