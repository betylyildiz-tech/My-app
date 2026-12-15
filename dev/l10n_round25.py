# 25. tur: Çantam listesindeki "Not rated" metni ve ürün fotoğrafı kaynak notu.
# Kullanım: python3 dev/l10n_round25.py   (tekrar çalıştırmak güvenlidir)
import json, os

L10N = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "l10n")
NEW = {
    "Not rated": {
        "tr": "Puanlanmadı", "de": "Nicht bewertet", "es": "Sin valorar", "fr": "Pas noté", "it": "Non valutato",
        "pt": "Sem avaliação", "ru": "Без оценки", "ar": "بلا تقييم", "zh": "未评分", "ja": "未評価", "ko": "평가 없음",
        "fi": "Ei arvioitu", "sv": "Inte betygsatt",
    },
    "To show product photos, Adorn looks up the brand and name of products in your bag on Open Beauty Facts. Photos: Open Beauty Facts contributors, CC BY-SA.": {
        "tr": "Ürün fotoğraflarını göstermek için Adorn, çantandaki ürünlerin marka ve adını Open Beauty Facts'te arar. Fotoğraflar: Open Beauty Facts katkıcıları, CC BY-SA.",
        "de": "Um Produktfotos zu zeigen, sucht Adorn Marke und Namen der Produkte in deiner Tasche bei Open Beauty Facts. Fotos: Open Beauty Facts-Mitwirkende, CC BY-SA.",
        "es": "Para mostrar fotos de productos, Adorn busca la marca y el nombre de los productos de tu neceser en Open Beauty Facts. Fotos: colaboradores de Open Beauty Facts, CC BY-SA.",
        "fr": "Pour afficher les photos des produits, Adorn recherche la marque et le nom des produits de ta trousse sur Open Beauty Facts. Photos : contributeurs d’Open Beauty Facts, CC BY-SA.",
        "it": "Per mostrare le foto dei prodotti, Adorn cerca marca e nome dei prodotti della tua borsa su Open Beauty Facts. Foto: contributori di Open Beauty Facts, CC BY-SA.",
        "pt": "Para mostrar fotos dos produtos, o Adorn procura a marca e o nome dos produtos da sua nécessaire no Open Beauty Facts. Fotos: colaboradores do Open Beauty Facts, CC BY-SA.",
        "ru": "Чтобы показать фото продуктов, Adorn ищет бренд и название продуктов из твоей косметички в Open Beauty Facts. Фото: участники Open Beauty Facts, CC BY-SA.",
        "ar": "لعرض صور المنتجات، يبحث Adorn عن العلامة التجارية واسم المنتجات في حقيبتك على Open Beauty Facts. الصور: مساهمو Open Beauty Facts، بترخيص CC BY-SA.",
        "zh": "为显示产品照片，Adorn 会在 Open Beauty Facts 上查找你化妆包中产品的品牌和名称。照片：Open Beauty Facts 贡献者，CC BY-SA。",
        "ja": "商品写真を表示するため、Adorn はバッグ内のアイテムのブランド名と商品名を Open Beauty Facts で検索します。写真：Open Beauty Facts の協力者、CC BY-SA。",
        "ko": "제품 사진을 보여 주기 위해 Adorn은 백에 있는 제품의 브랜드와 이름을 Open Beauty Facts에서 찾습니다. 사진: Open Beauty Facts 기여자, CC BY-SA.",
        "fi": "Näyttääkseen tuotekuvat Adorn hakee laukkusi tuotteiden merkin ja nimen Open Beauty Factsista. Kuvat: Open Beauty Factsin osallistujat, CC BY-SA.",
        "sv": "För att visa produktbilder söker Adorn upp märke och namn på produkterna i din väska på Open Beauty Facts. Bilder: Open Beauty Facts bidragsgivare, CC BY-SA.",
    },
}
for lang in ["tr", "de", "es", "fr", "it", "pt", "ru", "ar", "zh", "ja", "ko", "fi", "sv"]:
    path = os.path.join(L10N, f"{lang}.json")
    d = json.load(open(path, encoding="utf-8"))
    for k, tr in NEW.items():
        d.setdefault(k, tr[lang])
    open(path, "w", encoding="utf-8").write(json.dumps(d, ensure_ascii=False, separators=(",", ":")))
print("25 çevirileri yazıldı")
