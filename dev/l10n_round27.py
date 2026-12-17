# 27. tur: sohbetteki "Scan" kapsülünün metni ve erişilebilirlik etiketi.
# Kullanım: python3 dev/l10n_round27.py   (tekrar çalıştırmak güvenlidir)
import json, os

L10N = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "l10n")
LANGS = ["tr", "de", "es", "fr", "it", "pt", "ru", "ar", "zh", "ja", "ko", "fi", "sv"]
NEW = {
    "Scan": ["Tara", "Scannen", "Escanear", "Scanner", "Scansiona", "Escanear", "Сканировать", "مسح", "扫描", "スキャン", "스캔", "Skannaa", "Skanna"],
    "Scan a product": ["Ürün tara", "Produkt scannen", "Escanear un producto", "Scanner un produit", "Scansiona un prodotto", "Escanear um produto", "Сканировать продукт", "مسح منتج", "扫描产品", "製品をスキャン", "제품 스캔", "Skannaa tuote", "Skanna en produkt"],
}
for i, lang in enumerate(LANGS):
    path = os.path.join(L10N, f"{lang}.json")
    d = json.load(open(path, encoding="utf-8"))
    for k, tr in NEW.items():
        d.setdefault(k, tr[i])
    open(path, "w", encoding="utf-8").write(json.dumps(d, ensure_ascii=False, separators=(",", ":")))
print("27 çevirileri yazıldı")
