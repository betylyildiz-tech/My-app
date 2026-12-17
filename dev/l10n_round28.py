# 28. tur: menüdeki seri kartının çevirileri ("{n} days" çoğul biçimleri).
# Kullanım: python3 dev/l10n_round28.py   (tekrar çalıştırmak güvenlidir)
import json, os

L10N = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "l10n")
LANGS = ["tr", "de", "es", "fr", "it", "pt", "ru", "ar", "zh", "ja", "ko", "fi", "sv"]

def row(*v):
    return dict(zip(LANGS, v))

NEW = {
    "Your streak": row("Serin", "Deine Serie", "Tu racha", "Ta série", "La tua serie", "Sua sequência", "Твоя серия", "سلسلتك", "你的连续记录", "あなたの連続記録", "나의 연속 기록", "Putkesi", "Din svit"),
}
KEEP = set()

PLURAL = {
    "tr": {"one": "{n} gün", "other": "{n} gün"},
    "de": {"one": "{n} Tag", "other": "{n} Tage"},
    "es": {"one": "{n} día", "other": "{n} días"},
    "fr": {"one": "{n} jour", "other": "{n} jours"},
    "it": {"one": "{n} giorno", "other": "{n} giorni"},
    "pt": {"one": "{n} dia", "other": "{n} dias"},
    "ru": {"one": "{n} день", "few": "{n} дня", "many": "{n} дней", "other": "{n} дня"},
    "ar": {"zero": "{n} يوم", "one": "يوم واحد", "two": "يومان", "few": "{n} أيام", "many": "{n} يومًا", "other": "{n} يوم"},
    "zh": {"other": "{n} 天"},
    "ja": {"other": "{n}日"},
    "ko": {"other": "{n}일"},
    "fi": {"one": "{n} päivä", "other": "{n} päivää"},
    "sv": {"one": "{n} dag", "other": "{n} dagar"},
}

for lang in LANGS:
    path = os.path.join(L10N, f"{lang}.json")
    d = json.load(open(path, encoding="utf-8"))
    for k, tr in NEW.items():
        if k in KEEP and k in d:
            continue
        d[k] = tr[lang]
    d["#plural:{n} days"] = PLURAL[lang]
    open(path, "w", encoding="utf-8").write(json.dumps(d, ensure_ascii=False, separators=(",", ":")))
print("28 çevirileri yazıldı")
