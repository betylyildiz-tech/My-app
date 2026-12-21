# 37. tur: "Seni özledim" yerel bildiriminin metinleri.
# Kullanım: python3 dev/l10n_round37.py   (tekrar çalıştırmak güvenlidir)
import json, os

L10N = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "l10n")
LANGS = ["tr", "de", "es", "fr", "it", "pt", "ru", "ar", "zh", "ja", "ko", "fi", "sv"]

def row(*v):
    return dict(zip(LANGS, v))

NEW = {
    "I miss you": row("Seni özledim", "Ich vermisse dich", "Te echo de menos", "Tu me manques", "Mi manchi", "Sinto sua falta", "Я скучаю по тебе", "اشتقتُ إليكِ", "想你了", "会いたいな", "보고 싶어요", "Ikävä sinua", "Jag saknar dig"),
    "Your streak is waiting. Come back for today's ritual.": row(
        "Serin seni bekliyor. Bugünün ritüeli için geri dön.",
        "Deine Serie wartet. Komm zurück zu deinem heutigen Ritual.",
        "Tu racha te espera. Vuelve para el ritual de hoy.",
        "Ta série t'attend. Reviens pour le rituel du jour.",
        "La tua serie ti aspetta. Torna per il rituale di oggi.",
        "Sua sequência está esperando. Volte para o ritual de hoje.",
        "Твоя серия ждёт. Возвращайся к сегодняшнему ритуалу.",
        "سلسلتكِ بانتظاركِ. عودي إلى طقس اليوم.",
        "你的连续记录在等你。回来完成今天的仪式吧。",
        "連続記録が待っています。今日のリチュアルに戻ってきてね。",
        "연속 기록이 기다리고 있어요. 오늘의 리추얼을 하러 돌아오세요.",
        "Putkesi odottaa. Palaa tämän päivän rituaaliin.",
        "Din svit väntar. Kom tillbaka till dagens ritual."),
}

for lang in LANGS:
    path = os.path.join(L10N, f"{lang}.json")
    d = json.load(open(path, encoding="utf-8"))
    for k, tr in NEW.items():
        d[k] = tr[lang]
    open(path, "w", encoding="utf-8").write(json.dumps(d, ensure_ascii=False, separators=(",", ":")))
print("37 çevirileri yazıldı")
