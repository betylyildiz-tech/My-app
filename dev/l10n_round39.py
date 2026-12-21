# 39. tur: tarama düğmesiyle sohbete giden ürün fotoğrafının notu.
# Kullanım: python3 dev/l10n_round39.py   (tekrar çalıştırmak güvenlidir)
import json, os

L10N = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "l10n")
LANGS = ["tr", "de", "es", "fr", "it", "pt", "ru", "ar", "zh", "ja", "ko", "fi", "sv"]

def row(*v):
    return dict(zip(LANGS, v))

NEW = {
    "Is this product right for me? Rate it out of 10 and tell me why.": row(
        "Bu ürün bana uygun mu? 10 üzerinden puanla ve nedenini söyle.",
        "Passt dieses Produkt zu mir? Bewerte es von 1 bis 10 und sag mir, warum.",
        "¿Este producto es adecuado para mí? Puntúalo del 1 al 10 y dime por qué.",
        "Ce produit me convient-il ? Note-le sur 10 et dis-moi pourquoi.",
        "Questo prodotto fa per me? Dagli un voto su 10 e dimmi perché.",
        "Este produto é certo para mim? Dê uma nota de 0 a 10 e me diga por quê.",
        "Подходит ли мне этот продукт? Оцени его по 10-балльной шкале и объясни почему.",
        "هل هذا المنتج مناسب لي؟ قيّميه من 10 وأخبريني لماذا.",
        "这个产品适合我吗？请按10分制打分并告诉我原因。",
        "この製品は私に合っていますか？10点満点で評価して、理由を教えてください。",
        "이 제품이 나에게 맞을까요? 10점 만점으로 평가하고 이유를 알려 주세요.",
        "Sopiiko tämä tuote minulle? Anna arvosana asteikolla 1–10 ja kerro miksi.",
        "Passar den här produkten mig? Betygsätt den av 10 och berätta varför."),
}

for lang in LANGS:
    path = os.path.join(L10N, f"{lang}.json")
    d = json.load(open(path, encoding="utf-8"))
    for k, tr in NEW.items():
        d[k] = tr[lang]
    open(path, "w", encoding="utf-8").write(json.dumps(d, ensure_ascii=False, separators=(",", ":")))
print("39 çevirileri yazıldı")
