# 28. tur: menüdeki seri kartı ve "Set a goal" metinlerinin çevirileri.
# Kullanım: python3 dev/l10n_round28.py   (tekrar çalıştırmak güvenlidir; var olan
# "Your goal" / "Change goal" çevirilerine dokunmaz)
import json, os

L10N = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "l10n")
LANGS = ["tr", "de", "es", "fr", "it", "pt", "ru", "ar", "zh", "ja", "ko", "fi", "sv"]

def row(*v):
    return dict(zip(LANGS, v))

NEW = {
    "Streak": row("Seri", "Serie", "Racha", "Série", "Serie", "Sequência", "Серия", "سلسلة", "连续", "連続", "연속", "Putki", "Svit"),
    "today": row("bugün", "heute", "hoy", "aujourd’hui", "oggi", "hoje", "сегодня", "اليوم", "今天", "今日", "오늘", "tänään", "idag"),
    "Open Adorn": row("Adorn’u aç", "Adorn öffnen", "Abrir Adorn", "Ouvrir Adorn", "Apri Adorn", "Abrir o Adorn", "Открыть Adorn", "افتح Adorn", "打开 Adorn", "Adornを開く", "Adorn 열기", "Avaa Adorn", "Öppna Adorn"),
    "Set your goal": row("Hedefini belirle", "Lege dein Ziel fest", "Define tu objetivo", "Fixe ton objectif", "Fissa il tuo obiettivo", "Defina sua meta", "Поставь цель", "حدّد هدفك", "设定你的目标", "目標を決める", "목표 정하기", "Aseta tavoite", "Sätt ditt mål"),
    "Your streak": row("Serin", "Deine Serie", "Tu racha", "Ta série", "La tua serie", "Sua sequência", "Твоя серия", "سلسلتك", "你的连续记录", "あなたの連続記録", "나의 연속 기록", "Putkesi", "Din svit"),
    "Today’s tasks": row("Bugünün görevleri", "Heutige Aufgaben", "Tareas de hoy", "Tâches du jour", "Attività di oggi", "Tarefas de hoje", "Задачи на сегодня", "مهام اليوم", "今日任务", "今日のタスク", "오늘의 할 일", "Tämän päivän tehtävät", "Dagens uppgifter"),
    "Mark {0} done": row("{0} tamamlandı olarak işaretle", "{0} als erledigt markieren", "Marcar {0} como hecho", "Marquer {0} comme fait", "Segna {0} come fatto", "Marcar {0} como feito", "Отметить «{0}» выполненным", "وضع علامة على {0} كمكتمل", "将{0}标记为完成", "{0}を完了にする", "{0} 완료로 표시", "Merkitse {0} tehdyksi", "Markera {0} som klar"),
    "Set a goal": row("Bir hedef belirle", "Setz dir ein Ziel", "Ponte un objetivo", "Fixe-toi un objectif", "Datti un obiettivo", "Defina uma meta", "Поставь цель", "حدّد هدفًا", "设定一个目标", "目標を決めよう", "목표를 정해 보세요", "Aseta tavoite", "Sätt ett mål"),
    "Your goal": row("Hedefin", "Dein Ziel", "Tu objetivo", "Ton objectif", "Il tuo obiettivo", "Sua meta", "Твоя цель", "هدفك", "你的目标", "あなたの目標", "나의 목표", "Tavoitteesi", "Ditt mål"),
    "Change goal": row("Hedefi değiştir", "Ziel ändern", "Cambiar objetivo", "Changer d’objectif", "Cambia obiettivo", "Mudar meta", "Изменить цель", "تغيير الهدف", "更改目标", "目標を変える", "목표 바꾸기", "Vaihda tavoite", "Byt mål"),
    "Sample ritual. Connect Claude for one made just for you.": row(
        "Örnek ritüel. Sana özel bir ritüel için Claude’u bağla.",
        "Beispielritual. Verbinde Claude für eins, das nur für dich gemacht ist.",
        "Ritual de ejemplo. Conecta Claude para uno hecho solo para ti.",
        "Rituel d’exemple. Connecte Claude pour en obtenir un rien que pour toi.",
        "Rituale di esempio. Collega Claude per averne uno fatto apposta per te.",
        "Ritual de exemplo. Conecte o Claude para ter um feito só para você.",
        "Пример ритуала. Подключи Claude, чтобы получить ритуал именно для тебя.",
        "روتين تجريبي. اربط Claude لتحصل على روتين مصمم لك وحدك.",
        "示例仪式。连接 Claude，获得专为你定制的仪式。",
        "サンプルのリチュアルです。Claudeにつなぐと、あなただけのリチュアルを作れます。",
        "예시 루틴이에요. Claude를 연결하면 나만을 위한 루틴을 만들 수 있어요.",
        "Esimerkkirituaali. Yhdistä Claude, niin saat juuri sinulle tehdyn.",
        "Exempelritual. Anslut Claude för en som är gjord just för dig."),
    "Write it in your own words. Adorn turns it into a ritual.": row(
        "Kendi sözlerinle yaz. Adorn onu bir ritüele dönüştürsün.",
        "Schreib es in deinen eigenen Worten. Adorn macht daraus ein Ritual.",
        "Escríbelo con tus palabras. Adorn lo convierte en un ritual.",
        "Écris-le avec tes mots. Adorn en fait un rituel.",
        "Scrivilo con parole tue. Adorn lo trasforma in un rituale.",
        "Escreva com suas palavras. O Adorn transforma em um ritual.",
        "Напиши своими словами. Adorn превратит это в ритуал.",
        "اكتبه بكلماتك. سيحوّله Adorn إلى روتين.",
        "用你自己的话写下来，Adorn 会把它变成一个仪式。",
        "自分の言葉で書いてね。Adornがリチュアルにします。",
        "내 말로 적어 보세요. Adorn이 루틴으로 만들어 드려요.",
        "Kirjoita omin sanoin. Adorn tekee siitä rituaalin.",
        "Skriv med egna ord. Adorn gör en ritual av det."),
    "e.g. Calmer, clearer skin by summer": row(
        "ör. Yaza kadar daha sakin, daha temiz bir cilt",
        "z. B. Bis zum Sommer ruhigere, klarere Haut",
        "p. ej. Una piel más calmada y limpia para el verano",
        "ex. Une peau plus apaisée et nette d’ici l’été",
        "es. Pelle più calma e pulita entro l’estate",
        "ex.: Pele mais calma e limpa até o verão",
        "например, Спокойная, чистая кожа к лету",
        "مثلًا: بشرة أهدأ وأنقى بحلول الصيف",
        "例如：夏天前让皮肤更平静、更清透",
        "例：夏までに落ち着いた、すっきりした肌に",
        "예: 여름까지 더 차분하고 맑은 피부",
        "esim. Rauhallisempi, kirkkaampi iho kesään mennessä",
        "t.ex. Lugnare, klarare hy till sommaren"),
    "Creating your ritual…": row("Ritüelin hazırlanıyor…", "Dein Ritual wird erstellt…", "Creando tu ritual…", "Création de ton rituel…", "Sto creando il tuo rituale…", "Criando seu ritual…", "Создаём твой ритуал…", "جارٍ إنشاء روتينك…", "正在创建你的仪式…", "リチュアルを作成中…", "루틴을 만드는 중…", "Luodaan rituaaliasi…", "Skapar din ritual…"),
    "Create my ritual": row("Ritüelimi oluştur", "Mein Ritual erstellen", "Crear mi ritual", "Créer mon rituel", "Crea il mio rituale", "Criar meu ritual", "Создать мой ритуал", "أنشئ روتيني", "创建我的仪式", "リチュアルを作る", "내 루틴 만들기", "Luo rituaalini", "Skapa min ritual"),
    "That didn’t work this time. Please try again.": row(
        "Bu sefer olmadı. Lütfen tekrar dene.", "Das hat diesmal nicht geklappt. Bitte versuch es noch einmal.",
        "Esta vez no funcionó. Inténtalo de nuevo.", "Ça n’a pas marché cette fois. Réessaie.",
        "Stavolta non ha funzionato. Riprova.", "Não deu certo desta vez. Tente de novo.",
        "В этот раз не получилось. Попробуй ещё раз.", "لم ينجح ذلك هذه المرة. حاول مرة أخرى.",
        "这次没有成功，请再试一次。", "今回はうまくいきませんでした。もう一度お試しください。",
        "이번에는 잘 안 됐어요. 다시 시도해 주세요.", "Tällä kertaa ei onnistunut. Yritä uudelleen.",
        "Det fungerade inte den här gången. Försök igen."),
    "Follow your streak, set a goal and open your profile.": row(
        "Serini takip et, bir hedef belirle ve profilini aç.",
        "Verfolge deine Serie, setz dir ein Ziel und öffne dein Profil.",
        "Sigue tu racha, ponte un objetivo y abre tu perfil.",
        "Suis ta série, fixe-toi un objectif et ouvre ton profil.",
        "Segui la tua serie, datti un obiettivo e apri il tuo profilo.",
        "Acompanhe sua sequência, defina uma meta e abra seu perfil.",
        "Следи за серией, ставь цель и открывай профиль.",
        "تابع سلسلتك، وحدّد هدفًا، وافتح ملفك الشخصي.",
        "查看连续记录、设定目标，并打开你的个人资料。",
        "連続記録を確認し、目標を決めて、プロフィールを開けます。",
        "연속 기록을 확인하고, 목표를 정하고, 프로필을 열어 보세요.",
        "Seuraa putkeasi, aseta tavoite ja avaa profiilisi.",
        "Följ din svit, sätt ett mål och öppna din profil."),
}
KEEP = {"Your goal", "Change goal"}  # varsa eski çeviri kalır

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
