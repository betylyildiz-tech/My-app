# On üçüncü turun yeni metinlerini l10n/*.json dosyalarına ekler (İngilizce metin → çeviri).
# Kullanım: python3 dev/l10n_round13.py   (tekrar çalıştırmak güvenlidir)
import json, os

L10N = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "l10n")
K = [
    "Every 24 hours",
    "Available again in {h} h {m} min",
    "Link copied. Credits come only when you share it.",
]
T = {
    "tr": ["24 saatte bir", "{h} sa {m} dk sonra tekrar", "Bağlantı kopyalandı. Kredi yalnızca paylaşınca verilir."],
    "de": ["Alle 24 Stunden", "Wieder in {h} Std. {m} Min.", "Link kopiert. Credits gibt es nur, wenn du ihn teilst."],
    "es": ["Cada 24 horas", "Disponible de nuevo en {h} h {m} min", "Enlace copiado. Los créditos llegan solo cuando lo compartes."],
    "fr": ["Toutes les 24 heures", "De nouveau dans {h} h {m} min", "Lien copié. Les crédits arrivent seulement quand tu le partages."],
    "it": ["Ogni 24 ore", "Di nuovo tra {h} h {m} min", "Link copiato. I crediti arrivano solo quando lo condividi."],
    "pt": ["A cada 24 horas", "Disponível de novo em {h} h {m} min", "Link copiado. Os créditos só vêm quando você compartilha."],
    "ru": ["Раз в 24 часа", "Снова через {h} ч {m} мин", "Ссылка скопирована. Кредиты начисляются только после отправки."],
    "ar": ["كل 24 ساعة", "متاح مجددًا بعد {h} س {m} د", "تم نسخ الرابط. تُمنح الأرصدة فقط عند مشاركته."],
    "zh": ["每 24 小时一次", "{h} 小时 {m} 分钟后可再次领取", "链接已复制。只有分享后才会获得积分。"],
    "ja": ["24時間ごと", "あと{h}時間{m}分で受け取れます", "リンクをコピーしました。クレジットはシェアしたときだけもらえます。"],
    "ko": ["24시간마다", "{h}시간 {m}분 후 다시 받기", "링크를 복사했어요. 크레딧은 공유해야만 받을 수 있어요."],
    "fi": ["24 tunnin välein", "Taas {h} t {m} min päästä", "Linkki kopioitu. Krediitit tulevat vain, kun jaat sen."],
    "sv": ["Var 24:e timme", "Igen om {h} h {m} min", "Länken kopierad. Krediter får du bara när du delar den."],
}
for lang, vals in T.items():
    path = os.path.join(L10N, f"{lang}.json")
    d = json.load(open(path, encoding="utf-8"))
    for k, v in zip(K, vals):
        d.setdefault(k, v)
    open(path, "w", encoding="utf-8").write(json.dumps(d, ensure_ascii=False, separators=(",", ":")))
print(f"{len(T)} dil, {len(K)} metin")
