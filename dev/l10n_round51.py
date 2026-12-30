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
    "Say hi and let’s start!",
    "By your side every day!",
    "The biggest one of all!",
    "{n} questions every month!",
    "About {n} every day",
    "{n} of them get a super answer",
    "Adorn explains it all, step by step",
    "Snap, ask, discover!",
    "Photos don’t use credits",
    "Shine like gold",
    "The whole app turns golden for you",
]
T = {
    "tr": ["Paketini seç", "Adorn'un önerisi", "{plan} paketini seç", "Aylık {price}'dan başlar", "Aylık {price}'dan başlar. Mesajlar kredi harcamaz.", "Merhaba de, başlayalım!", "Her gün yanında!", "En büyüğü bu!", "Her ay {n} soru senin!", "Her gün yaklaşık {n} tane", "{n} tanesine süper cevap", "Adorn her şeyi adım adım anlatır", "Çek, sor, keşfet!", "Fotoğraflar kredi harcamaz", "Altın gibi parla", "Uygulama senin için altın rengi olur"],
    "de": ["Paket wählen", "Adorns Empfehlung", "{plan} wählen", "Ab {price} im Monat", "Ab {price} im Monat. Nachrichten verbrauchen keine Credits.", "Sag Hallo, los geht’s!", "Jeden Tag an deiner Seite!", "Das größte von allen!", "Jeden Monat {n} Fragen!", "Etwa {n} jeden Tag", "{n} davon mit Superantwort", "Adorn erklärt alles Schritt für Schritt", "Knipsen, fragen, staunen!", "Fotos kosten keine Credits", "Glänze wie Gold", "Die ganze App wird golden"],
    "es": ["Elige un plan", "Recomendado por Adorn", "Elegir {plan}", "Desde {price} al mes", "Desde {price} al mes. Los mensajes no gastan créditos.", "¡Di hola y empezamos!", "¡Contigo cada día!", "¡El más grande de todos!", "¡{n} preguntas cada mes!", "Unas {n} cada día", "{n} con superrespuesta", "Adorn lo explica todo paso a paso", "¡Foto, pregunta, descubre!", "Las fotos no gastan créditos", "Brilla como el oro", "Toda la app se vuelve dorada"],
    "fr": ["Choisir une formule", "Le choix d’Adorn", "Choisir {plan}", "À partir de {price} par mois", "À partir de {price} par mois. Les messages n’utilisent pas de crédits.", "Dites bonjour, c’est parti !", "À vos côtés chaque jour !", "La plus grande de toutes !", "{n} questions chaque mois !", "Environ {n} chaque jour", "Dont {n} super réponses", "Adorn explique tout, étape par étape", "Photo, question, surprise !", "Les photos sont sans crédits", "Brillez comme l’or", "Toute l’appli devient dorée"],
    "it": ["Scegli un piano", "Consigliato da Adorn", "Scegli {plan}", "Da {price} al mese", "Da {price} al mese. I messaggi non usano crediti.", "Di’ ciao e si parte!", "Con te ogni giorno!", "Il più grande di tutti!", "{n} domande ogni mese!", "Circa {n} ogni giorno", "{n} con super risposta", "Adorn spiega tutto passo dopo passo", "Scatta, chiedi, scopri!", "Le foto non usano crediti", "Brilla come l’oro", "Tutta l’app diventa dorata"],
    "pt": ["Escolhe um plano", "Escolha da Adorn", "Escolher {plan}", "Desde {price} por mês", "Desde {price} por mês. As mensagens não gastam créditos.", "Diz olá e começamos!", "Ao teu lado todos os dias!", "O maior de todos!", "{n} perguntas todos os meses!", "Cerca de {n} por dia", "{n} com super-resposta", "A Adorn explica tudo passo a passo", "Fotografa, pergunta, descobre!", "As fotos não gastam créditos", "Brilha como ouro", "A app toda fica dourada"],
    "ru": ["Выберите тариф", "Выбор Adorn", "Выбрать {plan}", "От {price} в месяц", "От {price} в месяц. Сообщения не расходуют кредиты.", "Скажите привет — и начнём!", "Рядом каждый день!", "Самый большой!", "{n} вопросов каждый месяц!", "Примерно {n} каждый день", "{n} из них с суперответом", "Adorn объяснит всё по шагам", "Снимите, спросите, узнайте!", "Фото не тратят кредиты", "Сияйте как золото", "Всё приложение станет золотым"],
    "ar": ["اختر باقة", "اختيار Adorn", "اختر {plan}", "ابتداءً من {price} شهريًا", "ابتداءً من {price} شهريًا. الرسائل لا تستهلك رصيدًا.", "قل مرحبًا ولنبدأ!", "بجانبك كل يوم!", "الأكبر على الإطلاق!", "{n} سؤال كل شهر!", "حوالي {n} كل يوم", "منها {n} بإجابة رائعة", "يشرح Adorn كل شيء خطوة بخطوة", "صوّر، اسأل، اكتشف!", "الصور لا تستهلك رصيدًا", "تألّق كالذهب", "يصبح التطبيق كله ذهبيًا"],
    "zh": ["选择套餐", "Adorn 推荐", "选择 {plan}", "每月 {price} 起", "每月 {price} 起。消息不消耗积分。", "打个招呼，马上开始！", "每天都陪着你！", "最大的一个！", "每个月 {n} 个问题！", "每天大约 {n} 个", "其中 {n} 个有超棒回答", "Adorn 一步一步全讲清楚", "拍一拍，问一问，发现新惊喜！", "照片不消耗积分", "像金子一样闪亮", "整个应用为你变成金色"],
    "ja": ["プランを選ぶ", "Adorn のおすすめ", "{plan} を選ぶ", "月額 {price} から", "月額 {price} から。メッセージでクレジットは減りません。", "まずは「こんにちは」から！", "毎日そばに！", "いちばん大きなプラン！", "毎月 {n} 回質問できます！", "毎日およそ {n} 回", "うち {n} 回はスーパー回答", "Adorn がぜんぶ順番に説明します", "撮って、聞いて、発見！", "写真はクレジット不要", "金色にかがやこう", "アプリ全体が金色になります"],
    "ko": ["요금제 선택", "Adorn 추천", "{plan} 선택", "월 {price}부터", "월 {price}부터. 메시지는 크레딧을 쓰지 않아요.", "인사하고 바로 시작해요!", "매일 곁에 있어요!", "가장 큰 요금제예요!", "매달 질문 {n}번!", "매일 약 {n}번", "그중 {n}번은 슈퍼 답변", "Adorn이 하나하나 차근차근 설명해요", "찍고, 묻고, 발견해요!", "사진은 크레딧을 쓰지 않아요", "금처럼 반짝여요", "앱 전체가 금색으로 변해요"],
    "fi": ["Valitse paketti", "Adornin valinta", "Valitse {plan}", "Alkaen {price}/kk", "Alkaen {price}/kk. Viestit eivät kuluta krediittejä.", "Sano moi, niin aloitetaan!", "Vierelläsi joka päivä!", "Kaikista suurin!", "{n} kysymystä joka kuukausi!", "Noin {n} joka päivä", "Niistä {n} saa supervastauksen", "Adorn selittää kaiken askel askeleelta", "Kuvaa, kysy, löydä!", "Kuvat eivät kuluta krediittejä", "Loista kuin kulta", "Koko sovellus muuttuu kultaiseksi"],
    "sv": ["Välj ett paket", "Adorns val", "Välj {plan}", "Från {price} i månaden", "Från {price} i månaden. Meddelanden drar inga krediter.", "Säg hej så börjar vi!", "Vid din sida varje dag!", "Störst av alla!", "{n} frågor varje månad!", "Ungefär {n} varje dag", "{n} av dem får supersvar", "Adorn förklarar allt steg för steg", "Fota, fråga, upptäck!", "Foton drar inga krediter", "Gläns som guld", "Hela appen blir gyllene"],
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
