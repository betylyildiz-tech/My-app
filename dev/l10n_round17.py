# On yedinci turun yeni metnini l10n/*.json dosyalarına ekler (İngilizce metin → çeviri).
# Ürün ekleme alanının yer tutucusu artık marka örneği vermez, yalnızca ürün adını ister.
# Kullanım: python3 dev/l10n_round17.py   (tekrar çalıştırmak güvenlidir)
import json, os

L10N = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "l10n")
K = ["Product name"]
T = {
    "tr": ["Ürün adı"],
    "de": ["Produktname"],
    "es": ["Nombre del producto"],
    "fr": ["Nom du produit"],
    "it": ["Nome del prodotto"],
    "pt": ["Nome do produto"],
    "ru": ["Название продукта"],
    "ar": ["اسم المنتج"],
    "zh": ["产品名称"],
    "ja": ["製品名"],
    "ko": ["제품 이름"],
    "fi": ["Tuotteen nimi"],
    "sv": ["Produktnamn"],
}
for lang, vals in T.items():
    path = os.path.join(L10N, f"{lang}.json")
    d = json.load(open(path, encoding="utf-8"))
    for k, v in zip(K, vals):
        d.setdefault(k, v)
    open(path, "w", encoding="utf-8").write(json.dumps(d, ensure_ascii=False, separators=(",", ":")))
print(f"{len(T)} dil, {len(K)} metin")
