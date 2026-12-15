# 18. tur (e) metinlerini l10n/*.json dosyalarına ekler (İngilizce metin → çeviri).
# Ayarlar'da "Sistem" teması ve "Yazı boyutu" seçici; Kurslar sayfasının ekran okuyucu açıklaması.
# Kullanım: python3 dev/l10n_round18e.py   (tekrar çalıştırmak güvenlidir)
import json, os

L10N = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "l10n")
K = ["System", "Text size", "Standard", "Large", "Extra large", "Short lessons that walk you through each step."]
T = {
    "tr": ["Sistem", "Yazı boyutu", "Standart", "Büyük", "Çok büyük", "Her adımda sana yol gösteren kısa dersler."],
    "de": ["System", "Textgröße", "Standard", "Groß", "Sehr groß", "Kurze Lektionen, die dich Schritt für Schritt begleiten."],
    "es": ["Sistema", "Tamaño del texto", "Estándar", "Grande", "Muy grande", "Lecciones cortas que te guían paso a paso."],
    "fr": ["Système", "Taille du texte", "Standard", "Grande", "Très grande", "De courtes leçons qui te guident à chaque étape."],
    "it": ["Sistema", "Dimensione del testo", "Standard", "Grande", "Molto grande", "Brevi lezioni che ti guidano passo dopo passo."],
    "pt": ["Sistema", "Tamanho do texto", "Padrão", "Grande", "Muito grande", "Aulas curtas que te guiam passo a passo."],
    "ru": ["Системная", "Размер текста", "Стандартный", "Крупный", "Очень крупный", "Короткие уроки, которые ведут тебя шаг за шагом."],
    "ar": ["النظام", "حجم النص", "عادي", "كبير", "كبير جدًا", "دروس قصيرة ترشدك خطوة بخطوة."],
    "zh": ["跟随系统", "文字大小", "标准", "大", "特大", "一步步带你完成的简短课程。"],
    "ja": ["システム", "文字サイズ", "標準", "大", "特大", "一歩ずつ案内する短いレッスン。"],
    "ko": ["시스템", "글자 크기", "기본", "크게", "아주 크게", "한 단계씩 안내하는 짧은 강의."],
    "fi": ["Järjestelmä", "Tekstin koko", "Normaali", "Suuri", "Erittäin suuri", "Lyhyitä oppitunteja, jotka opastavat vaihe vaiheelta."],
    "sv": ["System", "Textstorlek", "Standard", "Stor", "Extra stor", "Korta lektioner som guidar dig steg för steg."],
}
for lang, vals in T.items():
    path = os.path.join(L10N, f"{lang}.json")
    d = json.load(open(path, encoding="utf-8"))
    for k, v in zip(K, vals):
        d.setdefault(k, v)
    open(path, "w", encoding="utf-8").write(json.dumps(d, ensure_ascii=False, separators=(",", ":")))
print(f"{len(T)} dil, {len(K)} metin")
