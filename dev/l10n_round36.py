# 36. tur: seri sayfasında sondan bir önceki adımın övgüsü "Almost there!" çevirileri.
# Kullanım: python3 dev/l10n_round36.py   (tekrar çalıştırmak güvenlidir)
import json, os

L10N = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "l10n")
LANGS = ["tr", "de", "es", "fr", "it", "pt", "ru", "ar", "zh", "ja", "ko", "fi", "sv"]

def row(*v):
    return dict(zip(LANGS, v))

NEW = {
    "Almost there!": row("Az kaldı!", "Fast geschafft!", "¡Ya casi!", "Presque !", "Ci sei quasi!", "Quase lá!", "Почти готово!", "اقتربتِ!", "就快好了！", "あと少し！", "거의 다 왔어요!", "Melkein valmista!", "Nästan klart!"),
}

for lang in LANGS:
    path = os.path.join(L10N, f"{lang}.json")
    d = json.load(open(path, encoding="utf-8"))
    for k, tr in NEW.items():
        d[k] = tr[lang]
    open(path, "w", encoding="utf-8").write(json.dumps(d, ensure_ascii=False, separators=(",", ":")))
print("36 çevirileri yazıldı")
