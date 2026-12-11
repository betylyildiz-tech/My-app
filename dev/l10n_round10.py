# Onuncu turun yeni metinlerini l10n/*.json dosyalarına ekler (İngilizce metin → çeviri).
# Kullanım: python3 dev/l10n_round10.py   (tekrar çalıştırmak güvenlidir)
import json, os

L10N = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "l10n")
K = ["Next badge", "Your 30 days", "{0} of {1} days complete"]
T = {
    "tr": ["Sonraki rozet", "30 günlük takvimin", "{0}/{1} gün tamam"],
    "de": ["Nächstes Abzeichen", "Deine 30 Tage", "{0} von {1} Tagen geschafft"],
    "es": ["Próxima insignia", "Tus 30 días", "{0} de {1} días completados"],
    "fr": ["Prochain badge", "Tes 30 jours", "{0} jours sur {1} terminés"],
    "it": ["Prossimo badge", "I tuoi 30 giorni", "{0} giorni su {1} completati"],
    "pt": ["Próximo selo", "Seus 30 dias", "{0} de {1} dias concluídos"],
    "ru": ["Следующий значок", "Твои 30 дней", "Выполнено дней: {0} из {1}"],
    "ar": ["الشارة التالية", "أيامك الثلاثون", "اكتمل {0} من {1} يومًا"],
    "zh": ["下一个徽章", "你的 30 天", "已完成 {0}/{1} 天"],
    "ja": ["次のバッジ", "あなたの30日間", "{1}日中{0}日達成"],
    "ko": ["다음 배지", "나의 30일", "{1}일 중 {0}일 완료"],
    "fi": ["Seuraava merkki", "Sinun 30 päivääsi", "{0}/{1} päivää tehty"],
    "sv": ["Nästa märke", "Dina 30 dagar", "{0} av {1} dagar klara"],
}
for lang, vals in T.items():
    path = os.path.join(L10N, f"{lang}.json")
    d = json.load(open(path, encoding="utf-8"))
    for k, v in zip(K, vals):
        d.setdefault(k, v)
    open(path, "w", encoding="utf-8").write(json.dumps(d, ensure_ascii=False, separators=(",", ":")))
print(f"{len(T)} dil, {len(K)} metin")
