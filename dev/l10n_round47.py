# 47. tur: tanıtım turunun kamera adımı ve düzeltilen iki metni; kullanılmayan eski metinler silinir.
# Kullanım: python3 dev/l10n_round47.py   (tekrar çalıştırmak güvenlidir)
import json, os

L10N = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "l10n")
LANGS = ["tr", "de", "es", "fr", "it", "pt", "ru", "ar", "zh", "ja", "ko", "fi", "sv"]

def row(*v):
    assert len(v) == len(LANGS)
    return dict(zip(LANGS, v))

NEW = {
    "Type or speak your question.": row(
        "Sorunu yaz ya da söyle.", "Schreib oder sprich deine Frage.", "Escribe o di tu pregunta.",
        "Écris ou dis ta question.", "Scrivi o di' la tua domanda.", "Escreva ou fale sua pergunta.",
        "Напиши или произнеси вопрос.", "اكتب سؤالك أو قُله.", "输入或说出你的问题。",
        "質問を入力するか、話しかけてください。", "질문을 입력하거나 말해 보세요.",
        "Kirjoita tai sano kysymyksesi.", "Skriv eller säg din fråga.",
    ),
    "Tap the camera and take a photo of a product. Adorn tells you whether it suits you, and why.": row(
        "Kameraya dokun, ürünün fotoğrafını çek. Adorn sana uygun olup olmadığını nedeniyle söyler.",
        "Tippe auf die Kamera und fotografiere ein Produkt. Adorn sagt dir, ob es zu dir passt und warum.",
        "Toca la cámara y haz una foto de un producto. Adorn te dice si va contigo y por qué.",
        "Touche l’appareil photo et prends un produit en photo. Adorn te dit s’il te convient, et pourquoi.",
        "Tocca la fotocamera e fotografa un prodotto. Adorn ti dice se fa per te e perché.",
        "Toque na câmera e tire uma foto de um produto. Adorn diz se ele combina com você e por quê.",
        "Нажми на камеру и сфотографируй продукт. Adorn скажет, подходит ли он тебе и почему.",
        "اضغط على الكاميرا والتقط صورة لمنتج. يخبرك Adorn إن كان يناسبك ولماذا.",
        "点按相机，拍下产品。Adorn 会告诉你它是否适合你，以及原因。",
        "カメラをタップして製品を撮影してください。あなたに合うかどうかを、理由とともにAdornがお伝えします。",
        "카메라를 누르고 제품 사진을 찍어 보세요. 나에게 맞는지, 그 이유까지 Adorn이 알려드려요.",
        "Napauta kameraa ja ota kuva tuotteesta. Adorn kertoo, sopiiko se sinulle ja miksi.",
        "Tryck på kameran och ta ett foto av en produkt. Adorn berättar om den passar dig och varför.",
    ),
    "Each message uses a few credits. Your balance tops back up to 12 every day. Tap here to earn more.": row(
        "Her mesaj birkaç kredi kullanır. Bakiyen her gün 12'ye tamamlanır. Daha fazla kazanmak için buraya dokun.",
        "Jede Nachricht kostet ein paar Credits. Dein Guthaben wird jeden Tag auf 12 aufgefüllt. Tippe hier, um mehr zu verdienen.",
        "Cada mensaje usa unos pocos créditos. Tu saldo se completa hasta 12 cada día. Toca aquí para ganar más.",
        "Chaque message utilise quelques crédits. Ton solde est complété jusqu’à 12 chaque jour. Touche ici pour en gagner plus.",
        "Ogni messaggio usa pochi crediti. Il saldo torna a 12 ogni giorno. Tocca qui per guadagnarne altri.",
        "Cada mensagem usa alguns créditos. Seu saldo é completado até 12 todo dia. Toque aqui para ganhar mais.",
        "Каждое сообщение тратит несколько кредитов. Баланс каждый день пополняется до 12. Нажми здесь, чтобы заработать больше.",
        "تستخدم كل رسالة بضعة أرصدة. يُستكمل رصيدك إلى 12 كل يوم. اضغط هنا لكسب المزيد.",
        "每条消息使用少量积分。你的余额每天补足到 12。点按这里赚取更多。",
        "メッセージごとに数クレジットを使います。残高は毎日12まで補充されます。ここをタップするともっと獲得できます。",
        "메시지마다 크레딧을 조금 써요. 잔액은 매일 12까지 채워져요. 여기를 눌러 더 모아 보세요.",
        "Jokainen viesti käyttää muutaman krediitin. Saldosi täydennetään 12:een joka päivä. Napauta tästä ansaitaksesi lisää.",
        "Varje meddelande kostar några krediter. Ditt saldo fylls på till 12 varje dag. Tryck här för att tjäna fler.",
    ),
}
OLD = [
    "Type or speak your question. You can add a photo too.",
    "Live answers use a few credits per message, and sample replies are free. Your balance tops back up to 12 every day. Tap the coin to earn more.",
]

for lang in LANGS:
    path = os.path.join(L10N, f"{lang}.json")
    d = json.load(open(path, encoding="utf-8"))
    for k in OLD:
        d.pop(k, None)
    for k, tr in NEW.items():
        d[k] = tr[lang]
    open(path, "w", encoding="utf-8").write(json.dumps(d, ensure_ascii=False, separators=(",", ":")))
print("47 çevirileri yazıldı")
