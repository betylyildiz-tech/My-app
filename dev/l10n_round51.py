# Elli birinci turun yeni metinlerini l10n/*.json dosyalarına ekler (İngilizce metin → çeviri).
# Kullanım: python3 dev/l10n_round51.py   (tekrar çalıştırmak güvenlidir)
import json, os

L10N = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "l10n")
K = [
    "Choose a plan", "{n} answers a month", "{n} of them in-depth", "For everyday questions", "For regular use",
    "The most detailed answers", "Adorn’s pick", "Subscribe for {price} a month", "From {price} a month",
    "From {price} a month. Messages don’t use credits.",
]
T = {
    "tr": ["Paketini seç", "Ayda {n} cevap", "{n} ayrıntılı", "Günlük sorular için", "Düzenli kullanım için", "En ayrıntılı cevaplar", "Adorn'un önerisi", "Aylık {price} ile abone ol", "Aylık {price}'dan başlar", "Aylık {price}'dan başlar. Mesajlar kredi harcamaz."],
    "de": ["Paket wählen", "{n} Antworten im Monat", "davon {n} ausführlich", "Für alltägliche Fragen", "Für regelmäßige Nutzung", "Die ausführlichsten Antworten", "Adorns Empfehlung", "Für {price} im Monat abonnieren", "Ab {price} im Monat", "Ab {price} im Monat. Nachrichten verbrauchen keine Credits."],
    "es": ["Elige un plan", "{n} respuestas al mes", "{n} de ellas detalladas", "Para preguntas del día a día", "Para uso habitual", "Las respuestas más detalladas", "Recomendado por Adorn", "Suscribirse por {price} al mes", "Desde {price} al mes", "Desde {price} al mes. Los mensajes no gastan créditos."],
    "fr": ["Choisir une formule", "{n} réponses par mois", "dont {n} approfondies", "Pour les questions du quotidien", "Pour un usage régulier", "Les réponses les plus détaillées", "Le choix d’Adorn", "S’abonner pour {price} par mois", "À partir de {price} par mois", "À partir de {price} par mois. Les messages n’utilisent pas de crédits."],
    "it": ["Scegli un piano", "{n} risposte al mese", "di cui {n} approfondite", "Per le domande di ogni giorno", "Per un uso regolare", "Le risposte più dettagliate", "Consigliato da Adorn", "Abbonati a {price} al mese", "Da {price} al mese", "Da {price} al mese. I messaggi non usano crediti."],
    "pt": ["Escolhe um plano", "{n} respostas por mês", "{n} delas detalhadas", "Para perguntas do dia a dia", "Para uso regular", "As respostas mais detalhadas", "Escolha da Adorn", "Subscrever por {price} por mês", "Desde {price} por mês", "Desde {price} por mês. As mensagens não gastam créditos."],
    "ru": ["Выберите тариф", "{n} ответов в месяц", "из них {n} подробных", "Для повседневных вопросов", "Для регулярного использования", "Самые подробные ответы", "Выбор Adorn", "Подписаться за {price} в месяц", "От {price} в месяц", "От {price} в месяц. Сообщения не расходуют кредиты."],
    "ar": ["اختر باقة", "{n} إجابة شهريًا", "منها {n} مفصّلة", "للأسئلة اليومية", "للاستخدام المنتظم", "الإجابات الأكثر تفصيلًا", "اختيار Adorn", "اشترك مقابل {price} شهريًا", "ابتداءً من {price} شهريًا", "ابتداءً من {price} شهريًا. الرسائل لا تستهلك رصيدًا."],
    "zh": ["选择套餐", "每月 {n} 次回答", "其中 {n} 次为详细回答", "适合日常提问", "适合经常使用", "最详细的回答", "Adorn 推荐", "以每月 {price} 订阅", "每月 {price} 起", "每月 {price} 起。消息不消耗积分。"],
    "ja": ["プランを選ぶ", "月 {n} 回の回答", "うち {n} 回は詳しい回答", "日常の質問に", "普段使いに", "もっとも詳しい回答", "Adorn のおすすめ", "月額 {price} で登録", "月額 {price} から", "月額 {price} から。メッセージでクレジットは減りません。"],
    "ko": ["요금제 선택", "월 {n}회 답변", "그중 {n}회는 자세한 답변", "일상적인 질문용", "꾸준히 사용하는 분께", "가장 자세한 답변", "Adorn 추천", "월 {price}로 구독", "월 {price}부터", "월 {price}부터. 메시지는 크레딧을 쓰지 않아요."],
    "fi": ["Valitse paketti", "{n} vastausta kuukaudessa", "joista {n} perusteellisia", "Arjen kysymyksiin", "Säännölliseen käyttöön", "Kaikkein perusteellisimmat vastaukset", "Adornin valinta", "Tilaa hintaan {price}/kk", "Alkaen {price}/kk", "Alkaen {price}/kk. Viestit eivät kuluta krediittejä."],
    "sv": ["Välj ett paket", "{n} svar i månaden", "varav {n} utförliga", "För vardagliga frågor", "För regelbunden användning", "De mest utförliga svaren", "Adorns val", "Prenumerera för {price} i månaden", "Från {price} i månaden", "Från {price} i månaden. Meddelanden drar inga krediter."],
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
