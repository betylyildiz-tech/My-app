# 43. tur: kapanış cevapları, tanıtım cevabı ve sıcak hitap seçiminin çevirileri.
# Kullanım: python3 dev/l10n_round43.py   (tekrar çalıştırmak güvenlidir)
# Hitap sözcükleri ("beautiful" / "handsome") yalnızca doğal bir karşılığı olan dillere yazılır;
# Japonca, Korece, Fince ve İsveççede hitap seçimi gizlenir ve yalnızca ad kullanılır.
import json, os

L10N = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "l10n")
LANGS = ["tr", "de", "es", "fr", "it", "pt", "ru", "ar", "zh", "ja", "ko", "fi", "sv"]

def row(*v):
    return dict(zip(LANGS, v))

NEW = {
    "Lovely work{who}. One small step at a time is plenty.": row(
        "Harika iş çıkardın{who}. Küçük adımlar fazlasıyla yeter.",
        "Toll gemacht{who}. Ein kleiner Schritt nach dem anderen reicht völlig.",
        "Buen trabajo{who}. Un pequeño paso cada vez es más que suficiente.",
        "Bravo{who}. Un petit pas à la fois, c’est largement assez.",
        "Ottimo lavoro{who}. Un piccolo passo alla volta è più che sufficiente.",
        "Mandou bem{who}. Um pequeno passo de cada vez já é bastante.",
        "Отличная работа{who}. Маленького шага за раз вполне достаточно.",
        "عمل رائع{who}. خطوة صغيرة كل مرة تكفي تمامًا.",
        "做得很好{who}。一次一小步就足够了。",
        "よくできました{who}。小さな一歩ずつで十分です。",
        "잘했어요{who}. 한 번에 한 걸음이면 충분해요.",
        "Hienoa työtä{who}. Pieni askel kerrallaan riittää hyvin.",
        "Snyggt jobbat{who}. Ett litet steg i taget räcker gott.",
    ),
    "It's a pleasure{who}. Come back whenever you'd like to adjust a ritual or plan the next one.": row(
        "Rica ederim{who}. Bir ritüeli değiştirmek ya da sonrakini planlamak istediğinde istediğin zaman gel.",
        "Sehr gern{who}. Komm jederzeit wieder, wenn du ein Ritual anpassen oder das nächste planen möchtest.",
        "Un placer{who}. Vuelve cuando quieras para ajustar un ritual o planificar el siguiente.",
        "Avec plaisir{who}. Reviens quand tu veux pour ajuster un rituel ou préparer le prochain.",
        "Con piacere{who}. Torna quando vuoi per modificare un rituale o pianificare il prossimo.",
        "Foi um prazer{who}. Volte quando quiser ajustar um ritual ou planejar o próximo.",
        "Всегда пожалуйста{who}. Возвращайся, когда захочешь скорректировать ритуал или спланировать следующий.",
        "يسعدني ذلك{who}. عُد متى شئت لتعديل روتين أو للتخطيط للتالي.",
        "别客气{who}。想调整仪式或规划下一个时，随时回来找我。",
        "どういたしまして{who}。リチュアルを調整したいときや、次のリチュアルを計画したいときは、いつでも戻ってきてください。",
        "별말씀을요{who}. 루틴을 조정하거나 다음 루틴을 계획하고 싶을 때 언제든 다시 오세요.",
        "Ilolla{who}. Palaa milloin tahansa, kun haluat muokata rituaalia tai suunnitella seuraavaa.",
        "Det var så lite{who}. Kom tillbaka när du vill justera en ritual eller planera nästa.",
    ),
    "I’m Adorn, your beauty assistant. I remember your profile and your bag, so you rarely have to explain yourself twice. Ask about skincare, makeup or hair, or scan a product to see if it suits you.": row(
        "Ben Adorn, güzellik asistanın. Profilini ve çantanı hatırlarım, bu yüzden kendini iki kez anlatman pek gerekmez. Cilt bakımı, makyaj ya da saç hakkında sor veya bir ürünü tarayıp sana uyup uymadığına bak.",
        "Ich bin Adorn, deine Beauty-Assistenz. Ich merke mir dein Profil und deine Tasche, damit du dich selten zweimal erklären musst. Frag mich zu Hautpflege, Make-up oder Haaren oder scanne ein Produkt, um zu sehen, ob es zu dir passt.",
        "Soy Adorn, tu asistente de belleza. Recuerdo tu perfil y tu neceser, así que casi nunca tendrás que explicarte dos veces. Pregúntame sobre cuidado de la piel, maquillaje o cabello, o escanea un producto para ver si te va bien.",
        "Je suis Adorn, ton assistante beauté. Je me souviens de ton profil et de ta trousse, tu as donc rarement besoin de te répéter. Pose-moi une question sur la peau, le maquillage ou les cheveux, ou scanne un produit pour voir s’il te convient.",
        "Sono Adorn, la tua assistente di bellezza. Ricordo il tuo profilo e la tua pochette, così raramente dovrai spiegarti due volte. Chiedimi di skincare, trucco o capelli, oppure scansiona un prodotto per vedere se fa per te.",
        "Eu sou a Adorn, sua assistente de beleza. Lembro do seu perfil e da sua necessaire, então você quase nunca precisa se explicar duas vezes. Pergunte sobre pele, maquiagem ou cabelo, ou escaneie um produto para ver se combina com você.",
        "Я Adorn, твой помощник по красоте. Я помню твой профиль и косметичку, поэтому объяснять дважды почти не придётся. Спрашивай об уходе за кожей, макияже или волосах или отсканируй продукт, чтобы узнать, подходит ли он тебе.",
        "أنا Adorn، مساعدتك للجمال. أتذكر ملفك وحقيبتك، لذلك نادرًا ما تحتاجين إلى الشرح مرتين. اسألي عن العناية بالبشرة أو المكياج أو الشعر، أو امسحي منتجًا لتعرفي إن كان يناسبك.",
        "我是 Adorn，你的美妆助手。我记得你的资料和化妆包，所以你很少需要重复说明。问我护肤、彩妆或头发的问题，或扫描一件产品看看是否适合你。",
        "Adorn です。あなたのビューティーアシスタントです。プロフィールとバッグの中身を覚えているので、同じ説明を二度する必要はほとんどありません。スキンケア、メイク、ヘアについて聞くか、製品をスキャンして合うか確かめてください。",
        "저는 Adorn, 당신의 뷰티 어시스턴트예요. 프로필과 파우치를 기억하니 같은 설명을 두 번 할 일은 거의 없어요. 스킨케어, 메이크업, 헤어에 대해 물어보거나 제품을 스캔해 잘 맞는지 확인해 보세요.",
        "Olen Adorn, kauneusavustajasi. Muistan profiilisi ja meikkipussisi, joten sinun tarvitsee harvoin selittää asioita kahdesti. Kysy ihonhoidosta, meikistä tai hiuksista tai skannaa tuote nähdäksesi, sopiiko se sinulle.",
        "Jag är Adorn, din skönhetsassistent. Jag kommer ihåg din profil och din necessär, så du behöver sällan förklara dig två gånger. Fråga om hudvård, smink eller hår, eller skanna en produkt för att se om den passar dig.",
    ),
    "I’m Adorn, your beauty assistant. I remember your profile and your bag, so you rarely have to explain yourself twice. Ask about skincare or hair, or scan a product to see if it suits you.": row(
        "Ben Adorn, güzellik asistanın. Profilini ve çantanı hatırlarım, bu yüzden kendini iki kez anlatman pek gerekmez. Cilt bakımı ya da saç hakkında sor veya bir ürünü tarayıp sana uyup uymadığına bak.",
        "Ich bin Adorn, deine Beauty-Assistenz. Ich merke mir dein Profil und deine Tasche, damit du dich selten zweimal erklären musst. Frag mich zu Hautpflege oder Haaren oder scanne ein Produkt, um zu sehen, ob es zu dir passt.",
        "Soy Adorn, tu asistente de belleza. Recuerdo tu perfil y tu neceser, así que casi nunca tendrás que explicarte dos veces. Pregúntame sobre cuidado de la piel o cabello, o escanea un producto para ver si te va bien.",
        "Je suis Adorn, ton assistante beauté. Je me souviens de ton profil et de ta trousse, tu as donc rarement besoin de te répéter. Pose-moi une question sur la peau ou les cheveux, ou scanne un produit pour voir s’il te convient.",
        "Sono Adorn, la tua assistente di bellezza. Ricordo il tuo profilo e la tua pochette, così raramente dovrai spiegarti due volte. Chiedimi di skincare o capelli, oppure scansiona un prodotto per vedere se fa per te.",
        "Eu sou a Adorn, sua assistente de beleza. Lembro do seu perfil e da sua necessaire, então você quase nunca precisa se explicar duas vezes. Pergunte sobre pele ou cabelo, ou escaneie um produto para ver se combina com você.",
        "Я Adorn, твой помощник по красоте. Я помню твой профиль и косметичку, поэтому объяснять дважды почти не придётся. Спрашивай об уходе за кожей или волосах или отсканируй продукт, чтобы узнать, подходит ли он тебе.",
        "أنا Adorn، مساعدتك للجمال. أتذكر ملفك وحقيبتك، لذلك نادرًا ما تحتاجين إلى الشرح مرتين. اسألي عن العناية بالبشرة أو الشعر، أو امسحي منتجًا لتعرفي إن كان يناسبك.",
        "我是 Adorn，你的美妆助手。我记得你的资料和化妆包，所以你很少需要重复说明。问我护肤或头发的问题，或扫描一件产品看看是否适合你。",
        "Adorn です。あなたのビューティーアシスタントです。プロフィールとバッグの中身を覚えているので、同じ説明を二度する必要はほとんどありません。スキンケアやヘアについて聞くか、製品をスキャンして合うか確かめてください。",
        "저는 Adorn, 당신의 뷰티 어시스턴트예요. 프로필과 파우치를 기억하니 같은 설명을 두 번 할 일은 거의 없어요. 스킨케어나 헤어에 대해 물어보거나 제품을 스캔해 잘 맞는지 확인해 보세요.",
        "Olen Adorn, kauneusavustajasi. Muistan profiilisi ja meikkipussisi, joten sinun tarvitsee harvoin selittää asioita kahdesti. Kysy ihonhoidosta tai hiuksista tai skannaa tuote nähdäksesi, sopiiko se sinulle.",
        "Jag är Adorn, din skönhetsassistent. Jag kommer ihåg din profil och din necessär, så du behöver sällan förklara dig två gånger. Fråga om hudvård eller hår, eller skanna en produkt för att se om den passar dig.",
    ),
    "A warm word now and then": row(
        "Arada bir sıcak bir hitap", "Ab und zu ein liebes Wort", "De vez en cuando, una palabra cariñosa",
        "Un mot doux de temps en temps", "Ogni tanto una parola gentile", "De vez em quando, uma palavra carinhosa",
        "Иногда тёплое слово", "كلمة لطيفة بين حين وآخر", "偶尔一句暖心的称呼",
        "ときどき温かいひとこと", "가끔 다정한 한마디", "Silloin tällöin lämmin sana", "Ett varmt ord ibland",
    ),
    "Just my name": row(
        "Sadece adım", "Nur mein Name", "Solo mi nombre", "Juste mon prénom", "Solo il mio nome", "Só meu nome",
        "Только по имени", "اسمي فقط", "只叫我的名字", "名前だけ", "이름만", "Vain nimeni", "Bara mitt namn",
    ),
}

# Hitap sözcükleri ve seçenek adları: yalnızca doğal karşılığı olan diller
ADDR = {
    "beautiful": {"tr": "güzellik", "de": "meine Schöne", "es": "guapa", "fr": "ma belle", "it": "bella", "pt": "linda", "ru": "красавица", "ar": "يا جميلة", "zh": "美女"},
    "handsome": {"tr": "yakışıklı", "de": "mein Hübscher", "es": "guapo", "fr": "beau gosse", "it": "bello", "pt": "lindo", "ru": "красавчик", "ar": "يا وسيم", "zh": "帅哥"},
    "Beautiful": {"tr": "Güzellik", "de": "Schöne", "es": "Guapa", "fr": "Ma belle", "it": "Bella", "pt": "Linda", "ru": "Красавица", "ar": "جميلة", "zh": "美女"},
    "Handsome": {"tr": "Yakışıklı", "de": "Hübscher", "es": "Guapo", "fr": "Beau gosse", "it": "Bello", "pt": "Lindo", "ru": "Красавчик", "ar": "وسيم", "zh": "帅哥"},
}

for lang in LANGS:
    path = os.path.join(L10N, f"{lang}.json")
    d = json.load(open(path, encoding="utf-8"))
    for k, tr in NEW.items():
        d[k] = tr[lang]
    for k, tr in ADDR.items():
        if lang in tr:
            d[k] = tr[lang]
        else:
            d.pop(k, None)
    open(path, "w", encoding="utf-8").write(json.dumps(d, ensure_ascii=False, separators=(",", ":")))
print("43 çevirileri yazıldı")
