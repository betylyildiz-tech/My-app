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
    "Unlimited answers",
    "Smarter answers",
    "Extended thinking",
    "Advanced AI model",
    "Professional assistant",
    "Makeup artist",
]
T = {
    "tr": ["Paketini seç", "Adorn'un önerisi", "{plan} paketini seç", "Aylık {price}'dan başlar", "Aylık {price}'dan başlar. Mesajlar kredi harcamaz.", "Sınırsız cevap hakkı", "Daha zeki cevaplar", "Geniş düşünme", "İleri model yapay zekâ", "Profesyonel asistan", "Makeup artist"],
    "de": ["Paket wählen", "Adorns Empfehlung", "{plan} wählen", "Ab {price} im Monat", "Ab {price} im Monat. Nachrichten verbrauchen keine Credits.", "Unbegrenzte Antworten", "Klügere Antworten", "Erweitertes Denken", "Fortschrittliches KI-Modell", "Professionelle Assistenz", "Make-up-Artist"],
    "es": ["Elige un plan", "Recomendado por Adorn", "Elegir {plan}", "Desde {price} al mes", "Desde {price} al mes. Los mensajes no gastan créditos.", "Respuestas ilimitadas", "Respuestas más inteligentes", "Pensamiento ampliado", "Modelo de IA avanzado", "Asistente profesional", "Maquillador profesional"],
    "fr": ["Choisir une formule", "Le choix d’Adorn", "Choisir {plan}", "À partir de {price} par mois", "À partir de {price} par mois. Les messages n’utilisent pas de crédits.", "Réponses illimitées", "Réponses plus intelligentes", "Réflexion approfondie", "Modèle d’IA avancé", "Assistant professionnel", "Maquilleur professionnel"],
    "it": ["Scegli un piano", "Consigliato da Adorn", "Scegli {plan}", "Da {price} al mese", "Da {price} al mese. I messaggi non usano crediti.", "Risposte illimitate", "Risposte più intelligenti", "Ragionamento esteso", "Modello di IA avanzato", "Assistente professionale", "Make-up artist"],
    "pt": ["Escolhe um plano", "Escolha da Adorn", "Escolher {plan}", "Desde {price} por mês", "Desde {price} por mês. As mensagens não gastam créditos.", "Respostas ilimitadas", "Respostas mais inteligentes", "Raciocínio alargado", "Modelo de IA avançado", "Assistente profissional", "Maquilhador profissional"],
    "ru": ["Выберите тариф", "Выбор Adorn", "Выбрать {plan}", "От {price} в месяц", "От {price} в месяц. Сообщения не расходуют кредиты.", "Безлимитные ответы", "Более умные ответы", "Расширенное мышление", "Продвинутая модель ИИ", "Профессиональный ассистент", "Визажист"],
    "ar": ["اختر باقة", "اختيار Adorn", "اختر {plan}", "ابتداءً من {price} شهريًا", "ابتداءً من {price} شهريًا. الرسائل لا تستهلك رصيدًا.", "إجابات غير محدودة", "إجابات أذكى", "تفكير موسّع", "نموذج ذكاء اصطناعي متقدم", "مساعد محترف", "خبير مكياج"],
    "zh": ["选择套餐", "Adorn 推荐", "选择 {plan}", "每月 {price} 起", "每月 {price} 起。消息不消耗积分。", "无限回答", "更聪明的回答", "深度思考", "高级 AI 模型", "专业助理", "化妆师"],
    "ja": ["プランを選ぶ", "Adorn のおすすめ", "{plan} を選ぶ", "月額 {price} から", "月額 {price} から。メッセージでクレジットは減りません。", "回答無制限", "より賢い回答", "じっくり考える回答", "高度な AI モデル", "プロのアシスタント", "メイクアップアーティスト"],
    "ko": ["요금제 선택", "Adorn 추천", "{plan} 선택", "월 {price}부터", "월 {price}부터. 메시지는 크레딧을 쓰지 않아요.", "무제한 답변", "더 똑똑한 답변", "깊이 있는 사고", "고급 AI 모델", "전문 어시스턴트", "메이크업 아티스트"],
    "fi": ["Valitse paketti", "Adornin valinta", "Valitse {plan}", "Alkaen {price}/kk", "Alkaen {price}/kk. Viestit eivät kuluta krediittejä.", "Rajattomat vastaukset", "Älykkäämmät vastaukset", "Laajempi ajattelu", "Edistynyt tekoälymalli", "Ammattitason avustaja", "Meikkitaiteilija"],
    "sv": ["Välj ett paket", "Adorns val", "Välj {plan}", "Från {price} i månaden", "Från {price} i månaden. Meddelanden drar inga krediter.", "Obegränsade svar", "Smartare svar", "Utökat tänkande", "Avancerad AI-modell", "Professionell assistent", "Makeupartist"],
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
