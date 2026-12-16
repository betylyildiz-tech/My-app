# 27. tur: menüdeki gruplu listenin (e) grup başlıkları.
# Kullanım: python3 dev/l10n_round27.py   (tekrar çalıştırmak güvenlidir)
import json, os

L10N = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "l10n")
LANGS = ["tr", "de", "es", "fr", "it", "pt", "ru", "ar", "zh", "ja", "ko", "fi", "sv"]
NEW = {
    "Discover": ["Keşfet", "Entdecken", "Descubrir", "Découvrir", "Scopri", "Descobrir", "Обзор", "اكتشف", "发现", "見つける", "둘러보기", "Löydä", "Upptäck"],
    "Care": ["Bakım", "Pflege", "Cuidado", "Soins", "Cura", "Cuidados", "Уход", "العناية", "护理", "ケア", "케어", "Hoito", "Vård"],
    "Makeup steps": ["Makyaj adımları", "Make-up-Schritte", "Pasos de maquillaje", "Étapes maquillage", "Passaggi trucco", "Etapas da maquiagem", "Этапы макияжа", "خطوات المكياج", "化妆步骤", "メイクのステップ", "메이크업 단계", "Meikin vaiheet", "Sminksteg"],
}
for i, lang in enumerate(LANGS):
    path = os.path.join(L10N, f"{lang}.json")
    with open(path, encoding="utf-8") as f:
        d = json.load(f)
    for en, tr in NEW.items():
        d[en] = tr[i]
    with open(path, "w", encoding="utf-8") as f:
        json.dump(d, f, ensure_ascii=False, separators=(",", ":"))
print("l10n_round27: tamam")
