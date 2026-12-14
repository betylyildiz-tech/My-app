# 19. tur (g): profil seçicileri ve çeviri düzeltmeleri l10n/*.json dosyalarına (İngilizce metin → çeviri).
# - "Discard" yerine net "Discard changes" düğmesi (13 dil)
# - Selamlamada ad ayırıcısı dile göre: "{greeting}, {name}" şablonu
# - Arapça dakika çoğulu: "#plural:{n} min"
# - Rusça kalan "вы" dizeleri "ты"; Portekizce baştan sona Brezilya Portekizcesi ve "você"
# - Türkçe "Makyaj parlaması" kalıntısı → "glow-up"
# Var olan yanlış çeviriler doğrudan atanır (setdefault değil).
# Kullanım: python3 dev/l10n_round19g.py   (tekrar çalıştırmak güvenlidir)
import json, os

L10N = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "l10n")

SET = {
    "tr": {
        "Discard changes": "Değişiklikleri sil",
        "{greeting}, {name}": "{greeting}, {name}",
        "Your makeup glow-up is running": "Makyaj glow-up’ın sürüyor",
    },
    "de": {"Discard changes": "Änderungen verwerfen", "{greeting}, {name}": "{greeting}, {name}"},
    "es": {"Discard changes": "Descartar cambios", "{greeting}, {name}": "{greeting}, {name}"},
    "fr": {"Discard changes": "Annuler les modifications", "{greeting}, {name}": "{greeting}, {name}"},
    "it": {"Discard changes": "Scarta le modifiche", "{greeting}, {name}": "{greeting}, {name}"},
    "pt": {
        "Discard changes": "Descartar alterações",
        "{greeting}, {name}": "{greeting}, {name}",
        "Keep editing": "Continuar editando",
        "Save your changes?": "Salvar as alterações?",
        "Save": "Salvar",
        "You changed your profile. If you close now, those changes are lost.": "Você alterou seu perfil. Se fechar agora, essas alterações serão perdidas.",
        "Fit for you": "Combina com você",
        "Fit for your profile: {0} out of 100": "Compatibilidade com seu perfil: {0} de 100",
        "Fill in your profile and I’ll show how well each one fits you.": "Preencha seu perfil e eu mostro o quanto cada um combina com você.",
        "I couldn’t find a {kind} within your budget, so the closest one is a step above it:": "Não encontrei {kind} dentro do seu orçamento, então o mais próximo está um nível acima:",
        "That doesn’t look like a product name. Type the name from the pack.": "Isso não parece o nome de um produto. Digite o nome que está na embalagem.",
        "I don’t recognise “{name}”. Which area is it for?": "Não reconheço “{name}”. É para qual área?",
        "Which colours make your face look brightest?": "Quais cores deixam seu rosto mais luminoso?",
        "Your answers were mixed, so this is the closest fit. You can change it above.": "Suas respostas foram variadas, então este é o resultado mais próximo. Você pode alterá-lo acima.",
        "Does your skin feel less firm or bouncy than it used to?": "Você sente a pele menos firme ou elástica do que antes?",
        "Not for days, and my scalp feels fine": "Só depois de vários dias, e meu couro cabeludo fica bem",
        "Do you use a relaxer, texturiser or perm?": "Você usa alisante, texturizador ou permanente?",
        "Do you often wear braids, locs, twists or wigs?": "Você costuma usar tranças, locs, twists ou perucas?",
        "Relaxed or texturised": "Alisado ou texturizado",
        "I can’t see them clearly": "Não consigo ver direito",
        "Both, but my skin can look a little grey or green": "Os dois, mas minha pele pode ficar um pouco acinzentada ou esverdeada",
        "Pink, rosy or red-brown": "Rosada, rosa ou marrom-avermelhada",
        "Golden, peachy or yellow-brown": "Dourada, pêssego ou marrom-amarelada",
        "Slightly grey, green or ashy": "Levemente acinzentada, esverdeada ou opaca",
        "Both kinds look fine": "Os dois ficam bem em mim",
        "Olive skin can look grey in pink-based shades; neutral-to-golden shades with a hint of green usually match best.": "A pele oliva pode ficar acinzentada em tons de base rosada; tons neutros a dourados com um toque de verde costumam combinar melhor.",
        "With a neutral undertone you can wear both pink- and golden-based shades; shades marked N are the easiest match.": "Com subtom neutro você pode usar tons de base rosada e dourada; os marcados com N são os mais fáceis de acertar.",
        "On deep skin, choose a base with a red or golden undertone rather than a grey one, and set it with a powder made for deep tones so it never looks ashy.": "Em pele escura, escolha uma base com subtom vermelho ou dourado em vez de acinzentado e fixe com um pó para tons escuros, para nunca ficar acinzentada.",
        "For {eye} eyes, eyeshadow in {shadow} makes them stand out, and a {liner} liner looks softer than black.": "Para olhos {eye}, uma sombra em {shadow} os realça, e um delineador {liner} fica mais suave do que o preto.",
        "look for a red or golden base, never grey": "procure uma base vermelha ou dourada, nunca acinzentada",
        "warm brown-red": "vermelho-amarronzado quente",
        "plum or brown": "ameixa ou marrom",
        "brown or bronze": "marrom ou bronze",
        "soft coral or rose-brown": "coral suave ou marrom-rosado",
        "deep rose-brown": "marrom-rosado intenso",
        "mauve-brown or brick": "malva-amarronzado ou tijolo",
        "A creamy powder blush that blends easily and builds up on every skin tone.": "Um blush em pó cremoso que esfuma fácil e se intensifica em qualquer tom de pele.",
        "A sponge-tip concealer for under-eyes, in a wide shade range.": "Um corretivo com aplicador de esponja para a área dos olhos, em uma ampla gama de tons.",
        "Pat the lid shade on with a flat brush, then blend a deeper shade into the crease with small circles.": "Aplique a cor da pálpebra com toques de um pincel chato e esfume um tom mais escuro no côncavo com pequenos círculos.",
        "Draw short dashes along the lash line from the inner corner outward, then join them.": "Desenhe pequenos traços ao longo da linha dos cílios, do canto interno para fora, e depois una os traços.",
        "Why this order: cleanser clears the way so everything after it sits on clean skin. Serums are thin and concentrated, so they go on first, and moisturiser then seals that water in. In the morning SPF always comes last, because it has to sit on top to do its job. Use about two finger lengths of sunscreen for face and neck, and reapply if you spend long outdoors.": "Por que esta ordem: o gel de limpeza prepara o terreno para que todo o resto fique em pele limpa. Os séruns são leves e concentrados, por isso vêm primeiro, e o hidratante sela essa água. De manhã o FPS sempre vem por último, porque precisa ficar por cima para funcionar. Use cerca de dois dedos de protetor para rosto e pescoço, e reaplique se passar muito tempo ao ar livre.",
        "Why this order: makeup sits best on skin that is clean, hydrated and settled. Give your moisturiser two or three minutes before primer, otherwise the layers can pill. Use primer only where you need it: a smoothing one on pores around the nose, a gripping one where makeup tends to fade. Less product here means a base that looks like skin and lasts longer.": "Por que esta ordem: a maquiagem fica melhor em pele limpa, hidratada e assentada. Dê dois ou três minutos ao hidratante antes do primer, senão as camadas podem embolar. Use primer só onde precisar: um alisante nos poros em volta do nariz, um fixador onde a maquiagem costuma sair. Menos produto aqui significa uma base com cara de pele que dura mais.",
        "How to keep it fresh: build the base thin and add coverage only where you want it, tapping concealer in with a fingertip or damp sponge rather than wiping. Blush goes on the apples of the cheeks, blended up towards the temples, so the face looks lifted. Brows and lashes frame the eyes in seconds, and a lip colour close to your natural tone keeps the look easy for daytime.": "Como manter o visual leve: faça uma base fina e acrescente cobertura só onde quiser, aplicando o corretivo com batidinhas da ponta do dedo ou de uma esponja úmida em vez de arrastar. O blush vai nas maçãs do rosto, esfumado em direção às têmporas, para um rosto mais levantado. Sobrancelhas e cílios emolduram o olhar em segundos, e uma cor de boca próxima do seu tom natural deixa o visual fácil para o dia.",
        "Why two steps: an oil or balm dissolves makeup and sunscreen, then a gentle cleanser removes what is left without stripping your skin. Massage for about a minute, rinse with lukewarm water and pat dry. Apply evening products to slightly damp skin and finish with moisturiser so your skin can recover overnight. Skip scrubs on nights when your skin feels tight.": "Por que dois passos: um óleo ou bálsamo dissolve a maquiagem e o protetor, e depois um gel suave remove o resto sem ressecar a pele. Massageie por cerca de um minuto, enxágue com água morna e seque com batidinhas. Aplique os produtos da noite na pele levemente úmida e termine com hidratante para a pele se recuperar durante a noite. Evite esfoliar nas noites em que a pele repuxa.",
        "Short lessons that walk you through each step.": "Aulas curtas que guiam você passo a passo.",
        "Your bag at a glance": "Sua nécessaire em um relance",
        "Dark brown": "Castanho-escuro",
        "Light brown": "Castanho-claro",
    },
    "ru": {
        "Discard changes": "Не сохранять изменения",
        "{greeting}, {name}": "{greeting}, {name}",
        "You changed your profile. If you close now, those changes are lost.": "В профиле есть несохранённые изменения. Если закрыть сейчас, они пропадут.",
        "I couldn’t find a {kind} within your budget, so the closest one is a step above it:": "В твоём бюджете не нашлось продукта «{kind}», ближайший вариант на ступень выше:",
        "Fill in your profile and I’ll show how well each one fits you.": "Заполни профиль, и я покажу, насколько каждый продукт тебе подходит.",
        "Do you use a relaxer, texturiser or perm?": "Делаешь химическое выпрямление или завивку?",
        "Do you often wear braids, locs, twists or wigs?": "Часто носишь косички, локи, твисты или парики?",
        "On deep skin, choose a base with a red or golden undertone rather than a grey one, and set it with a powder made for deep tones so it never looks ashy.": "Для тёмной кожи выбирай тон с красным или золотистым, а не серым подтоном, и фиксируй пудрой для тёмных оттенков, чтобы не было пепельного эффекта.",
        "look for a red or golden base, never grey": "ищи красную или золотистую основу, не серую",
        "Pat the lid shade on with a flat brush, then blend a deeper shade into the crease with small circles.": "Нанеси оттенок на веко плоской кистью похлопывающими движениями, затем растушуй более тёмный в складке маленькими кругами.",
        "Draw short dashes along the lash line from the inner corner outward, then join them.": "Нарисуй короткие штрихи вдоль линии ресниц от внутреннего уголка наружу, затем соедини их.",
        "That doesn’t look like a product name. Type the name from the pack.": "Это не похоже на название продукта. Введи название с упаковки.",
    },
    "ar": {
        "Discard changes": "تجاهل التغييرات",
        "{greeting}, {name}": "{greeting}، {name}",
        "#plural:{n} min": {
            "zero": "{n} دقيقة",
            "one": "دقيقة واحدة",
            "two": "دقيقتان",
            "few": "{n} دقائق",
            "many": "{n} دقيقة",
            "other": "{n} دقيقة",
        },
    },
    "zh": {"Discard changes": "放弃更改", "{greeting}, {name}": "{greeting}，{name}"},
    "ja": {"Discard changes": "変更を破棄", "{greeting}, {name}": "{greeting}、{name}さん"},
    "ko": {"Discard changes": "변경 사항 버리기", "{greeting}, {name}": "{greeting}, {name}님"},
    "fi": {"Discard changes": "Hylkää muutokset", "{greeting}, {name}": "{greeting}, {name}"},
    "sv": {"Discard changes": "Släng ändringarna", "{greeting}, {name}": "{greeting}, {name}"},
}

n = 0
for lang, vals in SET.items():
    path = os.path.join(L10N, f"{lang}.json")
    d = json.load(open(path, encoding="utf-8"))
    for k, v in vals.items():
        d[k] = v
        n += 1
    open(path, "w", encoding="utf-8").write(json.dumps(d, ensure_ascii=False, separators=(",", ":")))
print(f"{len(SET)} dil, {n} metin")
