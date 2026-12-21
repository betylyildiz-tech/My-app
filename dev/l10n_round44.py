# 44. tur: krediler panelindeki fiyat notunun çevirileri.
# Kullanım: python3 dev/l10n_round44.py   (tekrar çalıştırmak güvenlidir)
import json, os

L10N = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "l10n")
LANGS = ["tr", "de", "es", "fr", "it", "pt", "ru", "ar", "zh", "ja", "ko", "fi", "sv"]

def row(*v):
    return dict(zip(LANGS, v))

NEW = {
    "A message uses 2 credits, a longer one 3, and a product photo 3; a quick hello or thanks uses 1. Each day your balance is topped back up to 12 if it is lower.": row(
        "Bir mesaj 2, uzun bir mesaj 3, ürün fotoğrafı 3 kredi kullanır; kısa bir selam ya da teşekkür 1 kredidir. Bakiyen 12'nin altındaysa her gün 12'ye tamamlanır.",
        "Eine Nachricht kostet 2 Credits, eine längere 3 und ein Produktfoto 3; ein kurzes Hallo oder Danke kostet 1. Liegt dein Guthaben unter 12, wird es jeden Tag wieder auf 12 aufgefüllt.",
        "Un mensaje usa 2 créditos, uno largo 3 y una foto de producto 3; un saludo o un gracias rápido usa 1. Cada día tu saldo vuelve a 12 si está por debajo.",
        "Un message utilise 2 crédits, un message plus long 3 et une photo de produit 3 ; un petit bonjour ou merci en utilise 1. Chaque jour, ton solde remonte à 12 s’il est plus bas.",
        "Un messaggio usa 2 crediti, uno più lungo 3 e la foto di un prodotto 3; un saluto o un grazie veloce ne usa 1. Ogni giorno il saldo torna a 12 se è più basso.",
        "Uma mensagem usa 2 créditos, uma mais longa 3 e a foto de um produto 3; um oi ou obrigado rápido usa 1. Todo dia seu saldo volta para 12 se estiver abaixo.",
        "Сообщение стоит 2 кредита, длинное 3, фото продукта 3; короткое «привет» или «спасибо» стоит 1. Каждый день баланс пополняется до 12, если он ниже.",
        "تستخدم الرسالة رصيدين، والرسالة الأطول 3، وصورة المنتج 3؛ والتحية أو الشكر القصير رصيدًا واحدًا. يُستكمل رصيدك إلى 12 كل يوم إذا كان أقل.",
        "一条消息用 2 个积分，较长的消息用 3 个，产品照片用 3 个；简短的问候或感谢用 1 个。余额低于 12 时，每天会补回 12。",
        "メッセージは 2 クレジット、長めのメッセージは 3、製品写真は 3 クレジットです。短いあいさつやお礼は 1 クレジット。残高が 12 未満なら毎日 12 に戻ります。",
        "메시지는 2크레딧, 긴 메시지는 3, 제품 사진은 3크레딧이에요. 짧은 인사나 감사는 1크레딧이에요. 잔액이 12보다 적으면 매일 12로 채워져요.",
        "Viesti maksaa 2 krediittiä, pidempi 3 ja tuotekuva 3; lyhyt tervehdys tai kiitos maksaa 1. Jos saldosi on alle 12, se täydentyy joka päivä takaisin 12:een.",
        "Ett meddelande kostar 2 krediter, ett längre 3 och ett produktfoto 3; ett kort hej eller tack kostar 1. Varje dag fylls saldot på till 12 om det är lägre.",
    ),
}

for lang in LANGS:
    path = os.path.join(L10N, f"{lang}.json")
    d = json.load(open(path, encoding="utf-8"))
    for k, tr in NEW.items():
        d[k] = tr[lang]
    open(path, "w", encoding="utf-8").write(json.dumps(d, ensure_ascii=False, separators=(",", ":")))
print("44 çevirileri yazıldı")
