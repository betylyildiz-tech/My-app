# 26. tur: öneri listesi etiketi, yeni ürün türleri ve yeni kredi notu.
# Kullanım: python3 dev/l10n_round26.py   (tekrar çalıştırmak güvenlidir)
import json, os

L10N = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "l10n")
LANGS = ["tr", "de", "es", "fr", "it", "pt", "ru", "ar", "zh", "ja", "ko", "fi", "sv"]
NEW = {
    "Suggestions": ["Öneriler", "Vorschläge", "Sugerencias", "Suggestions", "Suggerimenti", "Sugestões", "Подсказки", "اقتراحات", "建议", "候補", "추천", "Ehdotukset", "Förslag"],
    "Body cream": ["Vücut kremi", "Körpercreme", "Crema corporal", "Crème pour le corps", "Crema corpo", "Creme corporal", "Крем для тела", "كريم الجسم", "身体霜", "ボディクリーム", "바디 크림", "Vartalovoide", "Kroppskräm"],
    "Face mist": ["Yüz spreyi", "Gesichtsspray", "Bruma facial", "Brume visage", "Acqua spray viso", "Bruma facial", "Спрей для лица", "رذاذ الوجه", "面部喷雾", "フェイスミスト", "페이스 미스트", "Kasvosuihke", "Ansiktsspray"],
    "Conditioner": ["Saç kremi", "Spülung", "Acondicionador", "Après-shampooing", "Balsamo", "Condicionador", "Кондиционер", "بلسم", "护发素", "コンディショナー", "컨디셔너", "Hoitoaine", "Balsam"],
    "Leave-in conditioner": ["Durulanmayan saç kremi", "Leave-in-Pflege", "Acondicionador sin aclarado", "Soin sans rinçage", "Balsamo senza risciacquo", "Leave-in", "Несмываемый кондиционер", "بلسم بدون شطف", "免洗护发素", "洗い流さないトリートメント", "리브인 컨디셔너", "Jätettävä hoitoaine", "Leave-in-balsam"],
    "Hair treatment": ["Saç bakım kürü", "Haarkur", "Tratamiento capilar", "Soin capillaire", "Trattamento capelli", "Tratamento capilar", "Уход для волос", "علاج الشعر", "护发精华", "ヘアトリートメント", "헤어 트리트먼트", "Hiushoito", "Hårinpackning"],
    "Heat protectant": ["Isı koruyucu", "Hitzeschutz", "Protector térmico", "Protecteur de chaleur", "Termoprotettore", "Protetor térmico", "Термозащита", "واقي الحرارة", "热防护", "ヒートプロテクト", "열 보호제", "Lämpösuoja", "Värmeskydd"],
    "Dry shampoo": ["Kuru şampuan", "Trockenshampoo", "Champú en seco", "Shampooing sec", "Shampoo secco", "Shampoo a seco", "Сухой шампунь", "شامبو جاف", "干洗喷雾", "ドライシャンプー", "드라이 샴푸", "Kuivashampoo", "Torrschampo"],
    "Spot treatment": ["Sivilce bandı", "Pickelpflaster", "Tratamiento localizado", "Soin localisé", "Trattamento localizzato", "Tratamento localizado", "Точечное средство", "علاج موضعي", "祛痘贴", "スポットケア", "스팟 케어", "Paikallishoito", "Punktbehandling"],
    "Face oil": ["Yüz yağı", "Gesichtsöl", "Aceite facial", "Huile visage", "Olio viso", "Óleo facial", "Масло для лица", "زيت الوجه", "面部精油", "フェイスオイル", "페이스 오일", "Kasvoöljy", "Ansiktsolja"],
    "Live answers use 4 credits for a suggested question or a short message and 6 for a longer one; a quick hello or thanks uses 1. Sample replies are free. Each day your balance is topped back up to 12 if it is lower.": [
        "Canlı cevaplar hazır bir soru ya da kısa bir mesaj için 4, daha uzun bir mesaj için 6 kredi kullanır; kısa bir selam ya da teşekkür 1 kredidir. Örnek cevaplar ücretsizdir. Bakiyen 12'nin altındaysa her gün 12'ye tamamlanır.",
        "Live-Antworten kosten 4 Credits für eine vorgeschlagene Frage oder eine kurze Nachricht und 6 für eine längere; ein kurzes Hallo oder Danke kostet 1. Beispielantworten sind kostenlos. Liegt dein Guthaben darunter, wird es jeden Tag wieder auf 12 aufgefüllt.",
        "Las respuestas en directo usan 4 créditos por una pregunta sugerida o un mensaje corto y 6 por uno más largo; un hola o gracias rápido usa 1. Las respuestas de ejemplo son gratis. Cada día tu saldo vuelve a 12 si es menor.",
        "Les réponses en direct utilisent 4 crédits pour une question suggérée ou un message court et 6 pour un message plus long ; un petit bonjour ou merci en utilise 1. Les réponses d’exemple sont gratuites. Chaque jour, ton solde remonte à 12 s’il est plus bas.",
        "Le risposte dal vivo usano 4 crediti per una domanda suggerita o un messaggio breve e 6 per uno più lungo; un saluto o un grazie veloce ne usa 1. Le risposte di esempio sono gratuite. Ogni giorno il saldo torna a 12 se è più basso.",
        "Respostas ao vivo usam 4 créditos para uma pergunta sugerida ou uma mensagem curta e 6 para uma mais longa; um oi ou obrigado rápido usa 1. Respostas de exemplo são grátis. Todo dia seu saldo volta a 12 se estiver abaixo.",
        "Живые ответы стоят 4 кредита за предложенный вопрос или короткое сообщение и 6 за длинное; короткое «привет» или «спасибо» стоит 1. Примеры ответов бесплатны. Каждый день баланс пополняется до 12, если он ниже.",
        "تستخدم الإجابات المباشرة 4 أرصدة لسؤال مقترح أو رسالة قصيرة و6 لرسالة أطول؛ والتحية أو الشكر السريع يستخدم 1. الإجابات النموذجية مجانية. كل يوم يعود رصيدك إلى 12 إذا كان أقل.",
        "实时回答：推荐问题或短消息使用 4 个积分，较长的消息使用 6 个；简单的问候或感谢使用 1 个。示例回答免费。如果余额低于 12，每天会补回到 12。",
        "ライブ回答は、おすすめの質問か短いメッセージで4クレジット、長いメッセージで6クレジットを使います。あいさつやお礼だけなら1です。サンプル回答は無料です。残高が12未満なら毎日12まで戻ります。",
        "실시간 답변은 추천 질문이나 짧은 메시지에 4크레딧, 긴 메시지에 6크레딧을 사용해요. 간단한 인사나 감사는 1크레딧이에요. 샘플 답변은 무료예요. 잔액이 12보다 적으면 매일 12로 채워져요.",
        "Live-vastaukset käyttävät 4 krediittiä ehdotettuun kysymykseen tai lyhyeen viestiin ja 6 pidempään; lyhyt moi tai kiitos käyttää 1. Esimerkkivastaukset ovat ilmaisia. Saldosi täydentyy joka päivä 12:een, jos se on alempi.",
        "Livesvar använder 4 krediter för en föreslagen fråga eller ett kort meddelande och 6 för ett längre; ett snabbt hej eller tack använder 1. Exempelsvar är gratis. Varje dag fylls ditt saldo på till 12 om det är lägre.",
    ],
}
for i, lang in enumerate(LANGS):
    path = os.path.join(L10N, f"{lang}.json")
    d = json.load(open(path, encoding="utf-8"))
    for k, tr in NEW.items():
        d.setdefault(k, tr[i])
    open(path, "w", encoding="utf-8").write(json.dumps(d, ensure_ascii=False, separators=(",", ":")))
print("26 çevirileri yazıldı")
