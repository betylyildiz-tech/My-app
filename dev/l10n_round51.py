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
    "More answers",
    "More detailed answers",
    "Photo analysis without credits",
    "Smarter answers",
    "Professional training",
    "The most expert answers",
    "Everything in {plan}",
]
T = {
    "tr": ["Paketini seç", "Adorn'un önerisi", "{plan} paketini seç", "Aylık {price}'dan başlar", "Aylık {price}'dan başlar. Mesajlar kredi harcamaz.", "Daha fazla cevap hakkı", "Daha ayrıntılı cevaplar", "Kredisiz fotoğraf analizi", "Daha akıllı cevaplar", "Profesyonel eğitim", "En donanımlı cevaplar", "{plan} paketindeki her şey"],
    "de": ["Paket wählen", "Adorns Empfehlung", "{plan} wählen", "Ab {price} im Monat", "Ab {price} im Monat. Nachrichten verbrauchen keine Credits.", "Mehr Antworten", "Ausführlichere Antworten", "Fotoanalyse ohne Credits", "Klügere Antworten", "Professionelle Kurse", "Antworten auf Expertenniveau", "Alles aus {plan}"],
    "es": ["Elige un plan", "Recomendado por Adorn", "Elegir {plan}", "Desde {price} al mes", "Desde {price} al mes. Los mensajes no gastan créditos.", "Más respuestas", "Respuestas más detalladas", "Análisis de fotos sin créditos", "Respuestas más inteligentes", "Formación profesional", "Las respuestas más expertas", "Todo lo de {plan}"],
    "fr": ["Choisir une formule", "Le choix d’Adorn", "Choisir {plan}", "À partir de {price} par mois", "À partir de {price} par mois. Les messages n’utilisent pas de crédits.", "Plus de réponses", "Réponses plus détaillées", "Analyse photo sans crédits", "Réponses plus intelligentes", "Formation professionnelle", "Les réponses les plus expertes", "Tout le contenu de {plan}"],
    "it": ["Scegli un piano", "Consigliato da Adorn", "Scegli {plan}", "Da {price} al mese", "Da {price} al mese. I messaggi non usano crediti.", "Più risposte", "Risposte più dettagliate", "Analisi foto senza crediti", "Risposte più intelligenti", "Formazione professionale", "Le risposte più esperte", "Tutto ciò che offre {plan}"],
    "pt": ["Escolhe um plano", "Escolha da Adorn", "Escolher {plan}", "Desde {price} por mês", "Desde {price} por mês. As mensagens não gastam créditos.", "Mais respostas", "Respostas mais detalhadas", "Análise de fotos sem créditos", "Respostas mais inteligentes", "Formação profissional", "As respostas mais especializadas", "Tudo o que há no {plan}"],
    "ru": ["Выберите тариф", "Выбор Adorn", "Выбрать {plan}", "От {price} в месяц", "От {price} в месяц. Сообщения не расходуют кредиты.", "Больше ответов", "Более подробные ответы", "Анализ фото без кредитов", "Более умные ответы", "Профессиональное обучение", "Ответы экспертного уровня", "Всё из тарифа {plan}"],
    "ar": ["اختر باقة", "اختيار Adorn", "اختر {plan}", "ابتداءً من {price} شهريًا", "ابتداءً من {price} شهريًا. الرسائل لا تستهلك رصيدًا.", "المزيد من الإجابات", "إجابات أكثر تفصيلًا", "تحليل الصور دون رصيد", "إجابات أذكى", "تدريب احترافي", "الإجابات الأكثر خبرة", "كل ما في باقة {plan}"],
    "zh": ["选择套餐", "Adorn 推荐", "选择 {plan}", "每月 {price} 起", "每月 {price} 起。消息不消耗积分。", "更多回答次数", "更详细的回答", "照片分析不消耗积分", "更聪明的回答", "专业课程", "最专业的回答", "包含 {plan} 的全部内容"],
    "ja": ["プランを選ぶ", "Adorn のおすすめ", "{plan} を選ぶ", "月額 {price} から", "月額 {price} から。メッセージでクレジットは減りません。", "より多くの回答", "より詳しい回答", "写真分析はクレジット不要", "より賢い回答", "プロ向けレッスン", "もっとも専門的な回答", "{plan} のすべての内容"],
    "ko": ["요금제 선택", "Adorn 추천", "{plan} 선택", "월 {price}부터", "월 {price}부터. 메시지는 크레딧을 쓰지 않아요.", "더 많은 답변", "더 자세한 답변", "크레딧 없는 사진 분석", "더 똑똑한 답변", "전문가 교육", "가장 전문적인 답변", "{plan}의 모든 혜택"],
    "fi": ["Valitse paketti", "Adornin valinta", "Valitse {plan}", "Alkaen {price}/kk", "Alkaen {price}/kk. Viestit eivät kuluta krediittejä.", "Enemmän vastauksia", "Yksityiskohtaisemmat vastaukset", "Kuva-analyysi ilman krediittejä", "Älykkäämmät vastaukset", "Ammattitason koulutus", "Asiantuntevimmat vastaukset", "Kaikki, mitä {plan} sisältää"],
    "sv": ["Välj ett paket", "Adorns val", "Välj {plan}", "Från {price} i månaden", "Från {price} i månaden. Meddelanden drar inga krediter.", "Fler svar", "Mer utförliga svar", "Fotoanalys utan krediter", "Smartare svar", "Professionell utbildning", "De mest expertmässiga svaren", "Allt i {plan}"],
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
