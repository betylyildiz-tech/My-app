# On birinci turun yeni metinlerini l10n/*.json dosyalarına ekler (İngilizce metin → çeviri).
# Kullanım: python3 dev/l10n_round11.py   (tekrar çalıştırmak güvenlidir)
import json, os

L10N = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "l10n")
K = ["Brunette", "Ginger", "Darker", "Lighter"]
T = {
    "tr": ["Kahve", "Kızıl", "Koyu", "Açık"],
    "de": ["Braun", "Rot", "Dunkler", "Heller"],
    "es": ["Castaño", "Pelirrojo", "Más oscuro", "Más claro"],
    "fr": ["Brun", "Roux", "Plus foncé", "Plus clair"],
    "it": ["Castano", "Rosso", "Più scuro", "Più chiaro"],
    "pt": ["Castanho", "Ruivo", "Mais escuro", "Mais claro"],
    "ru": ["Каштан", "Рыжий", "Темнее", "Светлее"],
    "ar": ["بني", "أحمر", "أغمق", "أفتح"],
    "zh": ["棕色", "红色", "更深", "更浅"],
    "ja": ["ブラウン", "レッド", "濃い", "明るい"],
    "ko": ["브라운", "레드", "어둡게", "밝게"],
    "fi": ["Ruskea", "Punainen", "Tummempi", "Vaaleampi"],
    "sv": ["Brunt", "Rött", "Mörkare", "Ljusare"],
}
for lang, vals in T.items():
    path = os.path.join(L10N, f"{lang}.json")
    d = json.load(open(path, encoding="utf-8"))
    for k, v in zip(K, vals):
        d.setdefault(k, v)
    open(path, "w", encoding="utf-8").write(json.dumps(d, ensure_ascii=False, separators=(",", ":")))
print(f"{len(T)} dil, {len(K)} metin")

# Türkçede saç rengi "Red" → "Kızıl" (Kırmızı saç için doğal değil).
p = os.path.join(L10N, "tr.json")
d = json.load(open(p, encoding="utf-8"))
d["Red"] = "Kızıl"
open(p, "w", encoding="utf-8").write(json.dumps(d, ensure_ascii=False, separators=(",", ":")))
