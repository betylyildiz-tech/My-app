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

NEW.update({
    "You’re doing great!": row("Harika gidiyorsun!", "Du machst das großartig!", "¡Lo estás haciendo genial!", "Tu t’en sors super bien !", "Stai andando alla grande!", "Você está indo muito bem!", "У тебя отлично получается!", "أنت رائع!", "你做得太棒了！", "すごくいい調子！", "정말 잘하고 있어요!", "Mahtavaa menoa!", "Du gör det jättebra!"),
    "Perfect!": row("Mükemmel!", "Perfekt!", "¡Perfecto!", "Parfait !", "Perfetto!", "Perfeito!", "Идеально!", "مثالي!", "完美！", "完璧！", "완벽해요!", "Täydellistä!", "Perfekt!"),
    "Don’t give up!": row("Pes etme!", "Gib nicht auf!", "¡No te rindas!", "N’abandonne pas !", "Non mollare!", "Não desista!", "Не сдавайся!", "لا تستسلم!", "别放弃！", "あきらめないで！", "포기하지 마세요!", "Älä luovuta!", "Ge inte upp!"),
    "Keep shining!": row("Parlamaya devam!", "Strahl weiter!", "¡Sigue brillando!", "Continue de briller !", "Continua a brillare!", "Continue brilhando!", "Продолжай сиять!", "واصل التألق!", "继续闪耀！", "輝き続けて！", "계속 빛나세요!", "Jatka loistamista!", "Fortsätt glöda!"),
    "Look at you go!": row("Bak sen şuna, çok iyisin!", "Schau, wie gut du bist!", "¡Mírate, vas genial!", "Regarde-toi, quelle forme !", "Guarda come vai forte!", "Olha só você!", "Посмотри, как здорово!", "انظر إلى تقدمك!", "看看你多棒！", "その調子！", "정말 멋져요!", "Katso, miten hienosti menee!", "Titta, vad bra du gör!"),
    "Small steps, big glow.": row("Küçük adımlar, büyük ışıltı.", "Kleine Schritte, großes Strahlen.", "Pasos pequeños, gran brillo.", "Petits pas, grand éclat.", "Piccoli passi, grande luce.", "Pequenos passos, grande brilho.", "Маленькие шаги, большое сияние.", "خطوات صغيرة، إشراقة كبيرة.", "小小一步，大大光彩。", "小さな一歩、大きな輝き。", "작은 걸음, 큰 빛.", "Pienet askeleet, suuri hehku.", "Små steg, stor lyster."),
    "You showed up. That counts.": row("Geldin. Bu da sayılır.", "Du bist da. Das zählt.", "Estás aquí. Eso cuenta.", "Tu es là. Ça compte.", "Ci sei. Questo conta.", "Você apareceu. Isso conta.", "Ты здесь. Это важно.", "حضرت، وهذا مهم.", "你来了，这就很重要。", "来てくれた。それが大事。", "오늘도 와 주었네요. 그게 중요해요.", "Tulit paikalle. Se ratkaisee.", "Du dök upp. Det räknas."),
    "Brilliant!": row("Muhteşem!", "Großartig!", "¡Brillante!", "Génial !", "Fantastico!", "Brilhante!", "Блестяще!", "رائع جدًا!", "太出色了！", "素晴らしい！", "훌륭해요!", "Loistavaa!", "Lysande!"),
    "Your flame is growing.": row("Alevin büyüyor.", "Deine Flamme wächst.", "Tu llama está creciendo.", "Ta flamme grandit.", "La tua fiamma cresce.", "Sua chama está crescendo.", "Твоё пламя растёт.", "شعلتك تكبر.", "你的火焰在变大。", "炎が育っています。", "불꽃이 자라고 있어요.", "Liekkisi kasvaa.", "Din låga växer."),
    "Proud of you!": row("Seninle gurur duyuyorum!", "Ich bin stolz auf dich!", "¡Qué orgullo!", "Bravo à toi !", "Che orgoglio!", "Tenho orgulho de você!", "Горжусь тобой!", "فخور بك!", "为你骄傲！", "誇りに思うよ！", "자랑스러워요!", "Olen ylpeä sinusta!", "Stolt över dig!"),
    "Keep going, you’ve got this!": row("Devam et, başarabilirsin!", "Mach weiter, du schaffst das!", "¡Sigue, tú puedes!", "Continue, tu vas y arriver !", "Vai avanti, ce la fai!", "Continue, você consegue!", "Продолжай, у тебя получится!", "واصل، أنت قادر!", "继续，你能行！", "続けよう、きっとできる！", "계속해요, 할 수 있어요!", "Jatka, sinä pystyt tähän!", "Fortsätt, du klarar det!"),
    "Glowing already!": row("Şimdiden ışıl ışılsın!", "Du strahlst schon!", "¡Ya estás brillando!", "Tu rayonnes déjà !", "Brilli già!", "Já está brilhando!", "Ты уже сияешь!", "أنت متألق بالفعل!", "你已经在发光了！", "もう輝いてる！", "벌써 빛나고 있어요!", "Hehkut jo!", "Du lyser redan!"),
    "Congratulations!": row("Tebrikler!", "Herzlichen Glückwunsch!", "¡Felicidades!", "Félicitations !", "Congratulazioni!", "Parabéns!", "Поздравляем!", "تهانينا!", "恭喜！", "おめでとう！", "축하해요!", "Onnittelut!", "Grattis!"),
    "Your {year} in Adorn": row("Adorn’la {year} yılın", "Dein {year} mit Adorn", "Tu {year} en Adorn", "Ton année {year} avec Adorn", "Il tuo {year} con Adorn", "Seu {year} no Adorn", "Твой {year} год с Adorn", "عامك {year} مع Adorn", "你在 Adorn 的 {year} 年", "Adornと過ごした{year}年", "Adorn과 함께한 {year}년", "Vuotesi {year} Adornissa", "Ditt {year} med Adorn"),
    "days you showed up": row("gün geldin", "Tage warst du da", "días que viniste", "jours où tu étais là", "giorni con Adorn", "dias em que você apareceu", "дней с Adorn", "يومًا حضرت فيه", "天你来过", "日 来てくれた", "일 함께했어요", "päivänä tulit paikalle", "dagar du var här"),
    "longest streak": row("en uzun seri", "längste Serie", "racha más larga", "plus longue série", "serie più lunga", "maior sequência", "самая длинная серия", "أطول سلسلة", "最长连续", "最長の連続記録", "가장 긴 연속 기록", "pisin putki", "längsta svit"),
    "steps completed": row("adım tamamlandı", "erledigte Schritte", "pasos completados", "étapes terminées", "passi completati", "passos concluídos", "шагов выполнено", "خطوة مكتملة", "已完成步骤", "完了したステップ", "완료한 단계", "tehtyä vaihetta", "klarade steg"),
    "your strongest month": row("en güçlü ayın", "dein stärkster Monat", "tu mes más fuerte", "ton meilleur mois", "il tuo mese migliore", "seu melhor mês", "твой лучший месяц", "أقوى شهر لك", "你最棒的月份", "いちばん頑張った月", "가장 꾸준했던 달", "vahvin kuukautesi", "din starkaste månad"),
    "You kept showing up for yourself. Here’s to next year!": row(
        "Kendin için gelmeye devam ettin. Haydi, sıradaki yıla!", "Du warst immer wieder für dich da. Auf das nächste Jahr!",
        "Seguiste apareciendo por ti. ¡Por el próximo año!", "Tu as continué à prendre soin de toi. Vivement l’année prochaine !",
        "Hai continuato a esserci per te. All’anno prossimo!", "Você continuou aparecendo por você. Que venha o próximo ano!",
        "Целый год заботы о себе. За следующий год!", "واصلت الحضور من أجل نفسك. إلى عام جديد!",
        "你一直在为自己坚持。为新的一年干杯！", "自分のために続けてきたね。来年もいっしょに！",
        "나를 위해 꾸준히 와 주었어요. 다음 해도 함께해요!", "Pidit huolta itsestäsi koko vuoden. Kohti seuraavaa vuotta!",
        "Du fortsatte att dyka upp för dig själv. Skål för nästa år!"),
    "Your year": row("Yılın", "Dein Jahr", "Tu año", "Ton année", "Il tuo anno", "Seu ano", "Твой год", "عامك", "你的一年", "あなたの一年", "나의 한 해", "Vuotesi", "Ditt år"),
})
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

# 29 (b): sıralı övgüler
EXTRA = {
    "Nice!": row("Güzel!", "Schön!", "¡Bien!", "Bien !", "Bene!", "Boa!", "Отлично!", "جميل!", "不错！", "いいね！", "좋아요!", "Hienoa!", "Snyggt!"),
    "You got it!": row("Kaptın!", "Du hast es drauf!", "¡Lo tienes!", "Tu l’as !", "Ci sei!", "Pegou o jeito!", "Ты справляешься!", "أتقنتها!", "你掌握了！", "その調子！", "감 잡았어요!", "Sinä osaat!", "Du har det!"),
}
for lang in LANGS:
    path = os.path.join(L10N, f"{lang}.json")
    d = json.load(open(path, encoding="utf-8"))
    for k, tr in EXTRA.items():
        d[k] = tr[lang]
    open(path, "w", encoding="utf-8").write(json.dumps(d, ensure_ascii=False, separators=(",", ":")))
