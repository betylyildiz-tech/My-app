# 45. tur: "Welcome back, {name}" çevirileri; 43. turdaki profil hitap seçiminin artık kullanılmayan metinleri silinir.
# Kullanım: python3 dev/l10n_round45.py   (tekrar çalıştırmak güvenlidir)
import json, os

L10N = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "l10n")
LANGS = ["tr", "de", "es", "fr", "it", "pt", "ru", "ar", "zh", "ja", "ko", "fi", "sv"]

def row(*v):
    return dict(zip(LANGS, v))

NEW = {
    "Welcome back, {name}": row(
        "Hoş geldin, {name}", "Willkommen zurück, {name}", "Qué alegría verte, {name}", "Te revoilà, {name}",
        "Che bello rivederti, {name}", "Que bom te ver, {name}", "С возвращением, {name}", "أهلًا بعودتك، {name}",
        "欢迎回来，{name}", "おかえりなさい、{name}", "다시 만나 반가워요, {name}", "Tervetuloa takaisin, {name}",
        "Välkommen tillbaka, {name}",
    ),
}
OLD = ["A warm word now and then", "Beautiful", "Handsome", "Just my name"]

for lang in LANGS:
    path = os.path.join(L10N, f"{lang}.json")
    d = json.load(open(path, encoding="utf-8"))
    for k in OLD:
        d.pop(k, None)
    for k, tr in NEW.items():
        d[k] = tr[lang]
    open(path, "w", encoding="utf-8").write(json.dumps(d, ensure_ascii=False, separators=(",", ":")))
print("45 çevirileri yazıldı")
