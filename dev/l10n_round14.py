# On dördüncü turun yeni metinlerini l10n/*.json dosyalarına ekler (İngilizce metin → çeviri).
# Kullanım: python3 dev/l10n_round14.py   (tekrar çalıştırmak güvenlidir)
import json, os

L10N = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "l10n")
K = ["Your streak", "Start your streak", "Start a streak"]
T = {
    "tr": ["Serin", "Serini başlat", "Seri başlat"],
    "de": ["Deine Serie", "Starte deine Serie", "Serie starten"],
    "es": ["Tu racha", "Empieza tu racha", "Empezar una racha"],
    "fr": ["Ta série", "Commence ta série", "Commencer une série"],
    "it": ["La tua serie", "Inizia la tua serie", "Inizia una serie"],
    "pt": ["Sua sequência", "Comece sua sequência", "Começar uma sequência"],
    "ru": ["Твоя серия", "Начни свою серию", "Начать серию"],
    "ar": ["سلسلتك", "ابدأ سلسلتك", "ابدأ سلسلة"],
    "zh": ["你的连续打卡", "开始连续打卡", "开始连续打卡"],
    "ja": ["あなたの連続記録", "連続記録をはじめる", "連続記録をはじめる"],
    "ko": ["나의 연속 기록", "연속 기록 시작하기", "연속 기록 시작"],
    "fi": ["Sarjasi", "Aloita sarja", "Aloita sarja"],
    "sv": ["Din streak", "Starta din streak", "Starta en streak"],
}
for lang, vals in T.items():
    path = os.path.join(L10N, f"{lang}.json")
    d = json.load(open(path, encoding="utf-8"))
    for k, v in zip(K, vals):
        d.setdefault(k, v)
    open(path, "w", encoding="utf-8").write(json.dumps(d, ensure_ascii=False, separators=(",", ":")))
print(f"{len(T)} dil, {len(K)} metin")
