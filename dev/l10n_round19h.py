# 19. tur (h): onay paneli yaş ipucu, menü etiketi, sohbet cevabı duyurusu ve geçmişteki "Open now" çevirileri.
# "Open now" geçmiş listesinde durum etiketidir ("şu an açık"); eski çeviriler emir kipindeydi ("Şimdi aç"),
# bu yüzden doğrudan atanır.
# Kullanım: python3 dev/l10n_round19h.py   (tekrar çalıştırmak güvenlidir)
import json, os

L10N = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "l10n")
LANGS = ["tr", "de", "es", "fr", "it", "pt", "ru", "ar", "zh", "ja", "ko", "fi", "sv"]

NEW_K = ["Confirm your age to continue", "Saved", "Adorn is replying…", "Adorn replied:"]
NEW = {
    "tr": ["Devam etmek için yaşını onayla", "Kayıtlı", "Adorn yanıtlıyor…", "Adorn yanıtladı:"],
    "de": ["Bestätige dein Alter, um fortzufahren", "Gespeichert", "Adorn antwortet…", "Adorn hat geantwortet:"],
    "es": ["Confirma tu edad para continuar", "Guardado", "Adorn está respondiendo…", "Adorn ha respondido:"],
    "fr": ["Confirme ton âge pour continuer", "Enregistré", "Adorn répond…", "Adorn a répondu :"],
    "it": ["Conferma la tua età per continuare", "Salvati", "Adorn sta rispondendo…", "Adorn ha risposto:"],
    "pt": ["Confirma a tua idade para continuar", "Guardados", "A Adorn está a responder…", "A Adorn respondeu:"],
    "ru": ["Подтверди свой возраст, чтобы продолжить", "Сохранённое", "Adorn отвечает…", "Adorn ответил:"],
    "ar": ["أكّد عمرك للمتابعة", "المحفوظات", "Adorn يكتب الرد…", "ردّ Adorn:"],
    "zh": ["请确认你的年龄以继续", "已保存", "Adorn 正在回复…", "Adorn 回复："],
    "ja": ["続けるには年齢を確認してください", "保存済み", "Adorn が回答中…", "Adorn の回答："],
    "ko": ["계속하려면 나이를 확인해 주세요", "저장됨", "Adorn이 답하는 중…", "Adorn의 답변:"],
    "fi": ["Vahvista ikäsi jatkaaksesi", "Tallennetut", "Adorn vastaa…", "Adorn vastasi:"],
    "sv": ["Bekräfta din ålder för att fortsätta", "Sparat", "Adorn svarar…", "Adorn svarade:"],
}
FIX = {
    "Open now": {
        "tr": "Şu an açık", "de": "Gerade geöffnet", "es": "Abierta ahora", "fr": "Ouverte maintenant",
        "it": "Aperta ora", "pt": "Aberta agora", "ru": "Открыта сейчас", "ar": "مفتوحة الآن",
        "zh": "当前打开", "ja": "表示中", "ko": "현재 열림", "fi": "Auki nyt", "sv": "Öppen nu",
    },
}

for lang in LANGS:
    path = os.path.join(L10N, f"{lang}.json")
    with open(path, encoding="utf-8") as f:
        d = json.load(f)
    for k, v in zip(NEW_K, NEW[lang]):
        d.setdefault(k, v)
    for k, m in FIX.items():
        d[k] = m[lang]
    open(path, "w", encoding="utf-8").write(json.dumps(d, ensure_ascii=False, separators=(",", ":")))
print("19h çevirileri yazıldı")
