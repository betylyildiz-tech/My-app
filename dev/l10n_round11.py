# On birinci turun yeni metinlerini l10n/*.json dosyalarına ekler (İngilizce metin → çeviri).
# Kullanım: python3 dev/l10n_round11.py   (tekrar çalıştırmak güvenlidir)
import json, os

L10N = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "l10n")
K = ["Tap the shade closest to yours"]
T = {
    "tr": ["Sana en yakın tona dokun"],
    "de": ["Tippe auf den Ton, der deinem am nächsten ist"],
    "es": ["Toca el tono más parecido al tuyo"],
    "fr": ["Touche la nuance la plus proche de la tienne"],
    "it": ["Tocca la tonalità più vicina alla tua"],
    "pt": ["Toque no tom mais próximo do seu"],
    "ru": ["Нажми на оттенок, ближайший к твоему"],
    "ar": ["اضغط على الدرجة الأقرب إلى لونك"],
    "zh": ["点选最接近你的色调"],
    "ja": ["あなたに一番近い色をタップ"],
    "ko": ["나와 가장 가까운 색을 눌러 줘"],
    "fi": ["Napauta sävyä, joka on lähimpänä omaasi"],
    "sv": ["Tryck på nyansen som liknar din mest"],
}
for lang, vals in T.items():
    path = os.path.join(L10N, f"{lang}.json")
    d = json.load(open(path, encoding="utf-8"))
    for k, v in zip(K, vals):
        d.setdefault(k, v)
    open(path, "w", encoding="utf-8").write(json.dumps(d, ensure_ascii=False, separators=(",", ":")))
print(f"{len(T)} dil, {len(K)} metin")
