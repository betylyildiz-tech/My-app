# 44. tur: krediler panelindeki fiyat notunun çevirileri (mesaj 3, uzun 5, fotoğraf 4).
# Kullanım: python3 dev/l10n_round44.py   (tekrar çalıştırmak güvenlidir)
import json, os

L10N = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "l10n")
LANGS = ["tr", "de", "es", "fr", "it", "pt", "ru", "ar", "zh", "ja", "ko", "fi", "sv"]

def row(*v):
    return dict(zip(LANGS, v))

NEW = {
    "A message uses 3 credits, a longer one 5, and a product photo 4; a quick hello or thanks uses 1. Each day your balance is topped back up to 12 if it is lower.": row(
        "Bir mesaj 3, uzun bir mesaj 5, ürün fotoğrafı 4 kredi kullanır; kısa bir selam ya da teşekkür 1 kredidir. Bakiyen 12'nin altındaysa her gün 12'ye tamamlanır.",
        "Eine Nachricht kostet 3 Credits, eine längere 5 und ein Produktfoto 4; ein kurzes Hallo oder Danke kostet 1. Liegt dein Guthaben unter 12, wird es jeden Tag wieder auf 12 aufgefüllt.",
        "Un mensaje usa 3 créditos, uno largo 5 y una foto de producto 4; un saludo o un gracias rápido usa 1. Cada día tu saldo vuelve a 12 si está por debajo.",
        "Un message utilise 3 crédits, un message plus long 5 et une photo de produit 4 ; un petit bonjour ou merci en utilise 1. Chaque jour, ton solde remonte à 12 s’il est plus bas.",
        "Un messaggio usa 3 crediti, uno più lungo 5 e la foto di un prodotto 4; un saluto o un grazie veloce ne usa 1. Ogni giorno il saldo torna a 12 se è più basso.",
        "Uma mensagem usa 3 créditos, uma mais longa 5 e a foto de um produto 4; um oi ou obrigado rápido usa 1. Todo dia seu saldo volta para 12 se estiver abaixo.",
        "Сообщение стоит 3 кредита, длинное 5, фото продукта 4; короткое «привет» или «спасибо» стоит 1. Каждый день баланс пополняется до 12, если он ниже.",
        "تستخدم الرسالة 3 أرصدة، والرسالة الأطول 5، وصورة المنتج 4؛ والتحية أو الشكر القصير رصيدًا واحدًا. يُستكمل رصيدك إلى 12 كل يوم إذا كان أقل.",
        "一条消息用 3 个积分，较长的消息用 5 个，产品照片用 4 个；简短的问候或感谢用 1 个。余额低于 12 时，每天会补回 12。",
        "メッセージは 3 クレジット、長めのメッセージは 5、製品写真は 4 クレジットです。短いあいさつやお礼は 1 クレジット。残高が 12 未満なら毎日 12 に戻ります。",
        "메시지는 3크레딧, 긴 메시지는 5, 제품 사진은 4크레딧이에요. 짧은 인사나 감사는 1크레딧이에요. 잔액이 12보다 적으면 매일 12로 채워져요.",
        "Viesti maksaa 3 krediittiä, pidempi 5 ja tuotekuva 4; lyhyt tervehdys tai kiitos maksaa 1. Jos saldosi on alle 12, se täydentyy joka päivä takaisin 12:een.",
        "Ett meddelande kostar 3 krediter, ett längre 5 och ett produktfoto 4; ett kort hej eller tack kostar 1. Varje dag fylls saldot på till 12 om det är lägre.",
    ),
}

OLD = ["A message uses 4 credits, a longer one 6, and a product photo 5; a quick hello or thanks uses 1. Each day your balance is topped back up to 12 if it is lower.", "A message uses 2 credits, a longer one 3, and a product photo 3; a quick hello or thanks uses 1. Each day your balance is topped back up to 12 if it is lower."]

for lang in LANGS:
    path = os.path.join(L10N, f"{lang}.json")
    d = json.load(open(path, encoding="utf-8"))
    for k in OLD:
        d.pop(k, None)
    for k, tr in NEW.items():
        d[k] = tr[lang]
    open(path, "w", encoding="utf-8").write(json.dumps(d, ensure_ascii=False, separators=(",", ":")))
print("44 çevirileri yazıldı")
