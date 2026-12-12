# On ikinci turun yeni metinlerini l10n/*.json dosyalarına ekler (İngilizce metin → çeviri).
# "eyefam.brown" bir anahtardır: İngilizcede sekmede "Brown" yazar.
# Kullanım: python3 dev/l10n_round12.py   (tekrar çalıştırmak güvenlidir)
import json, os

L10N = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "l10n")
K = ["eyefam.brown", "One quick question. Your answer fills this in for you."]
T = {
    "tr": ["Kahve", "Tek kısa soru. Cevabın burayı senin için doldurur."],
    "de": ["Braun", "Eine kurze Frage. Deine Antwort füllt das für dich aus."],
    "es": ["Marrón", "Una pregunta rápida. Tu respuesta lo completa por ti."],
    "fr": ["Marron", "Une question rapide. Ta réponse remplit ceci pour toi."],
    "it": ["Marrone", "Una domanda veloce. La tua risposta lo compila per te."],
    "pt": ["Castanho", "Uma pergunta rápida. Sua resposta preenche isto para você."],
    "ru": ["Карие", "Один короткий вопрос. Ответ заполнит это за тебя."],
    "ar": ["بني", "سؤال واحد سريع. إجابتك تملأ هذا عنك."],
    "zh": ["棕色", "一个小问题。你的回答会帮你填好这里。"],
    "ja": ["ブラウン", "質問はひとつだけ。答えるとここが自動で埋まります。"],
    "ko": ["갈색", "짧은 질문 하나. 답하면 여기가 채워져요."],
    "fi": ["Ruskea", "Yksi nopea kysymys. Vastauksesi täyttää tämän puolestasi."],
    "sv": ["Brun", "En snabb fråga. Ditt svar fyller i det här åt dig."],
}
for lang, vals in T.items():
    path = os.path.join(L10N, f"{lang}.json")
    d = json.load(open(path, encoding="utf-8"))
    for k, v in zip(K, vals):
        d.setdefault(k, v)
    open(path, "w", encoding="utf-8").write(json.dumps(d, ensure_ascii=False, separators=(",", ":")))
print(f"{len(T)} dil, {len(K)} metin")
