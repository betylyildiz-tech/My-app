# 27. tur (b): "Your rituals" başlığının çevirileri ("beauty" kelimesi çıkarıldı).
# Kullanım: python3 dev/l10n_round27b.py   (tekrar çalıştırmak güvenlidir)
import json, os

L10N = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "l10n")
NEW = {"Your rituals": {"tr": "Ritüellerin", "de": "Deine Rituale", "es": "Tus rituales", "fr": "Tes rituels", "it": "I tuoi rituali", "pt": "Seus rituais", "ru": "Твои ритуалы", "ar": "روتيناتك", "zh": "你的仪式", "ja": "あなたのリチュアル", "ko": "나의 루틴", "fi": "Rituaalisi", "sv": "Dina ritualer"}}
for lang in ["tr", "de", "es", "fr", "it", "pt", "ru", "ar", "zh", "ja", "ko", "fi", "sv"]:
    path = os.path.join(L10N, f"{lang}.json")
    d = json.load(open(path, encoding="utf-8"))
    for k, tr in NEW.items():
        d[k] = tr[lang]
    open(path, "w", encoding="utf-8").write(json.dumps(d, ensure_ascii=False, separators=(",", ":")))
print("27b çevirileri yazıldı")
