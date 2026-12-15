# 20. tur (l): tepsi etiketleri, menüde kredi kısayolu, boş uyum hücresi ve yenilemeden sonra fotoğraf notu.
# Kullanım: python3 dev/l10n_round20l.py   (tekrar çalıştırmak güvenlidir)
import json, os

L10N = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "l10n")
LANGS = ["tr", "de", "es", "fr", "it", "pt", "ru", "ar", "zh", "ja", "ko", "fi", "sv"]

NEW_K = ["History", "Credits", "No profile yet", "Photo shown only during that visit"]
NEW = {
    "tr": ["Geçmiş", "Krediler", "Profil yok", "Fotoğraf yalnızca o ziyarette gösterildi"],
    "de": ["Verlauf", "Credits", "Kein Profil", "Foto nur bei diesem Besuch angezeigt"],
    "es": ["Historial", "Créditos", "Sin perfil", "La foto solo se mostró en esa visita"],
    "fr": ["Historique", "Crédits", "Pas de profil", "Photo affichée uniquement lors de cette visite"],
    "it": ["Cronologia", "Crediti", "Nessun profilo", "Foto mostrata solo in quella visita"],
    "pt": ["Histórico", "Créditos", "Sem perfil", "A foto só foi mostrada nessa visita"],
    "ru": ["История", "Кредиты", "Нет профиля", "Фото показывалось только в тот визит"],
    "ar": ["السجل", "الرصيد", "لا ملف شخصي", "عُرضت الصورة في تلك الزيارة فقط"],
    "zh": ["记录", "积分", "暂无资料", "照片仅在那次访问中显示"],
    "ja": ["履歴", "クレジット", "プロフィールなし", "写真はその訪問中のみ表示されました"],
    "ko": ["기록", "크레딧", "프로필 없음", "사진은 그 방문에서만 표시되었어요"],
    "fi": ["Historia", "Krediitit", "Ei profiilia", "Kuva näytettiin vain sillä käynnillä"],
    "sv": ["Historik", "Krediter", "Ingen profil", "Fotot visades bara under det besöket"],
}

for lang in LANGS:
    path = os.path.join(L10N, f"{lang}.json")
    with open(path, encoding="utf-8") as f:
        d = json.load(f)
    for k, v in zip(NEW_K, NEW[lang]):
        d.setdefault(k, v)
    open(path, "w", encoding="utf-8").write(json.dumps(d, ensure_ascii=False, separators=(",", ":")))
print("20l çevirileri yazıldı")
