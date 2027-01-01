# Elli yedinci turun metni: fotoğraf sunucusu notu. Kullanım: python3 dev/l10n_round57.py (tekrar çalıştırmak güvenlidir)
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
K = "Photos can also come from Adorn’s server, which looks the product up in a product catalog. Only the brand, name and type are sent, never your profile."
T = {
    "tr": "Fotoğraflar Adorn’un sunucusundan da gelebilir; sunucu ürünü bir ürün kataloğunda arar. Yalnızca marka, ad ve tür gönderilir, profilin asla gönderilmez.",
    "de": "Fotos können auch vom Adorn-Server kommen, der das Produkt in einem Produktkatalog sucht. Gesendet werden nur Marke, Name und Art, niemals dein Profil.",
    "es": "Las fotos también pueden venir del servidor de Adorn, que busca el producto en un catálogo. Solo se envían la marca, el nombre y el tipo, nunca tu perfil.",
    "fr": "Les photos peuvent aussi venir du serveur d’Adorn, qui recherche le produit dans un catalogue. Seuls la marque, le nom et le type sont envoyés, jamais ton profil.",
    "it": "Le foto possono arrivare anche dal server di Adorn, che cerca il prodotto in un catalogo. Vengono inviati solo marca, nome e tipo, mai il tuo profilo.",
    "pt": "As fotos também podem vir do servidor da Adorn, que procura o produto em um catálogo. Só a marca, o nome e o tipo são enviados, nunca o seu perfil.",
    "ru": "Фото также могут приходить с сервера Adorn, который ищет продукт в каталоге. Отправляются только бренд, название и тип, но никогда не твой профиль.",
    "ar": "قد تأتي الصور أيضًا من خادم Adorn الذي يبحث عن المنتج في كتالوج منتجات. لا يُرسل سوى العلامة والاسم والنوع، ولا يُرسل ملفك الشخصي أبدًا.",
    "zh": "照片也可能来自 Adorn 的服务器，它会在产品目录中查找该产品。只会发送品牌、名称和类型，绝不会发送你的个人资料。",
    "ja": "写真はAdornのサーバーから届くこともあり、サーバーが製品カタログで製品を探します。送信されるのはブランド、名前、種類だけで、プロフィールは送信されません。",
    "ko": "사진은 제품 카탈로그에서 제품을 찾는 Adorn 서버에서 올 수도 있어요. 브랜드, 이름, 종류만 전송되고 프로필은 절대 전송되지 않아요.",
    "fi": "Kuvat voivat tulla myös Adornin palvelimelta, joka etsii tuotteen tuoteluettelosta. Vain merkki, nimi ja tyyppi lähetetään, ei koskaan profiiliasi.",
    "sv": "Bilder kan också komma från Adorns server, som söker upp produkten i en produktkatalog. Bara märke, namn och typ skickas, aldrig din profil.",
}
for lang, v in T.items():
    path = os.path.join(HERE, "..", "l10n", f"{lang}.json")
    with open(path, encoding="utf-8") as f:
        d = json.load(f)
    d[K] = v
    with open(path, "w", encoding="utf-8") as f:
        json.dump(d, f, ensure_ascii=False, separators=(",", ":"))
