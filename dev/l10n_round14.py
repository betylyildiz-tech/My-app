# On dördüncü turun yeni metnini l10n/*.json dosyalarına ekler (İngilizce metin → çeviri).
# Kullanım: python3 dev/l10n_round14.py   (tekrar çalıştırmak güvenlidir)
import json, os

L10N = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "l10n")
K = ["Complete today’s streak"]
T = {
    "tr": ["Bugünkü serini tamamla"],
    "de": ["Schließe die heutige Serie ab"],
    "es": ["Completa la racha de hoy"],
    "fr": ["Termine la série du jour"],
    "it": ["Completa la serie di oggi"],
    "pt": ["Complete a sequência de hoje"],
    "ru": ["Заверши сегодняшнюю серию"],
    "ar": ["أكمل سلسلة اليوم"],
    "zh": ["完成今天的连续打卡"],
    "ja": ["今日の連続記録を達成"],
    "ko": ["오늘의 연속 기록 완료하기"],
    "fi": ["Täytä päivän sarja"],
    "sv": ["Klara dagens streak"],
}
for lang, vals in T.items():
    path = os.path.join(L10N, f"{lang}.json")
    d = json.load(open(path, encoding="utf-8"))
    for k, v in zip(K, vals):
        d.setdefault(k, v)
    open(path, "w", encoding="utf-8").write(json.dumps(d, ensure_ascii=False, separators=(",", ":")))
print(f"{len(T)} dil, {len(K)} metin")
