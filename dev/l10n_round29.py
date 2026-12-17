# 29. tur: seri sayfasının çevirileri.
# Kullanım: python3 dev/l10n_round29.py   (tekrar çalıştırmak güvenlidir)
import json, os

L10N = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "l10n")
LANGS = ["tr", "de", "es", "fr", "it", "pt", "ru", "ar", "zh", "ja", "ko", "fi", "sv"]

def row(*v):
    return dict(zip(LANGS, v))

NEW = {
    "Check today": row("Bugünü kontrol et", "Heute prüfen", "Revisar hoy", "Vérifier aujourd’hui", "Controlla oggi", "Verificar hoje", "Проверить сегодня", "تحقق من اليوم", "检查今天", "今日をチェック", "오늘 확인하기", "Tarkista tänään", "Kolla idag"),
    "At the end of the year, you’ll see your progress here.": row(
        "Yıl sonunda gelişimini burada göreceksin.",
        "Am Ende des Jahres siehst du hier deine Entwicklung.",
        "A final de año verás aquí tu progreso.",
        "À la fin de l’année, tu verras ici tes progrès.",
        "A fine anno vedrai qui i tuoi progressi.",
        "No fim do ano, você verá seu progresso aqui.",
        "В конце года здесь будет виден твой прогресс.",
        "في نهاية العام سترى تقدّمك هنا.",
        "到年底，你会在这里看到自己的进步。",
        "年末には、ここであなたの成長が見られます。",
        "연말에 여기에서 나의 변화를 볼 수 있어요.",
        "Vuoden lopussa näet kehityksesi täällä.",
        "I slutet av året ser du dina framsteg här."),
}
PLURAL = {
    "tr": {"one": "Bugün {n} adım kaldı", "other": "Bugün {n} adım kaldı"},
    "de": {"one": "Heute fehlt noch {n} Schritt", "other": "Heute fehlen noch {n} Schritte"},
    "es": {"one": "Te queda {n} paso hoy", "other": "Te quedan {n} pasos hoy"},
    "fr": {"one": "Il reste {n} étape aujourd’hui", "other": "Il reste {n} étapes aujourd’hui"},
    "it": {"one": "Oggi manca {n} passo", "other": "Oggi mancano {n} passi"},
    "pt": {"one": "Falta {n} passo hoje", "other": "Faltam {n} passos hoje"},
    "ru": {"one": "Сегодня остался {n} шаг", "few": "Сегодня осталось {n} шага", "many": "Сегодня осталось {n} шагов", "other": "Сегодня осталось {n} шага"},
    "ar": {"zero": "لا خطوات متبقية اليوم", "one": "تبقّت خطوة واحدة اليوم", "two": "تبقّت خطوتان اليوم", "few": "تبقّت {n} خطوات اليوم", "many": "تبقّت {n} خطوة اليوم", "other": "تبقّت {n} خطوة اليوم"},
    "zh": {"other": "今天还剩 {n} 步"},
    "ja": {"other": "今日はあと{n}ステップ"},
    "ko": {"other": "오늘 {n}단계 남았어요"},
    "fi": {"one": "Tänään jäljellä {n} vaihe", "other": "Tänään jäljellä {n} vaihetta"},
    "sv": {"one": "{n} steg kvar idag", "other": "{n} steg kvar idag"},
}
for lang in LANGS:
    path = os.path.join(L10N, f"{lang}.json")
    d = json.load(open(path, encoding="utf-8"))
    for k, tr in NEW.items():
        d[k] = tr[lang]
    d["#plural:{n} steps left today"] = PLURAL[lang]
    open(path, "w", encoding="utf-8").write(json.dumps(d, ensure_ascii=False, separators=(",", ":")))
print("29 çevirileri yazıldı")
