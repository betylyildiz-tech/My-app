# Elli dördüncü turun metinleri: "kendimi beğenmiyorum" diyene altı sıcak cevap.
# Kullanım: python3 dev/l10n_round54.py   (tekrar çalıştırmak güvenlidir)
import json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
kaynak = open(os.path.join(HERE, "patches54.py"), encoding="utf-8").read()
K = [m.replace("\\\\n", "\n") for m in re.findall(r"`([^`]*)`", kaynak[kaynak.index("var __lowTx"):])[:6]]
T = {
    "tr": [
        "Gel, önce birlikte bir nefes alalım. Bazı günler aynaya bakmak gerçekten zor olur ve bunu hissetmen çok insanca. Ama o ses senin gerçeğin değil, sadece yorgun bir günün sesi.\n\nBugün kendine, en sevdiğin arkadaşına davranır gibi davran. O sana bunu söyleseydi, ona sarılırdın. Sen de aynı şefkati hak ediyorsun.\n\nBu his sık sık geliyorsa, güvendiğin birine ya da bir uzmana anlat. Bunu tek başına taşımak zorunda değilsin.",
        "Bunu yazmak kolay olmamıştır, bana anlattığın için teşekkür ederim. Kendini böyle görmek can yakar, seni duyuyorum.\n\nŞunu bilmeni isterim: değerin bir aynaya ya da bir güne sığmaz. Seni sevenler sana baktığında kusur aramıyor, seni görüyor.\n\nŞu an hiçbir şeyi değiştirmen gerekmiyor. Bu his geçmezse sevdiğin birine ya da bir uzmana açılmak sana iyi gelebilir.",
        "Buradayım, acele etme. İnsanın kendine böyle bakması içini acıtır, bunu söylemen cesurcaydı.\n\nAynada gördüğün, senin yalnızca çok küçük bir parçan. Seni seven biri sana baktığında gülüşünü, sesini, inceliğini görüyor.\n\nBugün kendine onun gözünden bakmayı dene. Ağır gelirse güvendiğin birine ya da bir uzmana anlat, tek başına taşıma.",
        "Gel, biraz yavaşlayalım. Böyle hissetmen sende bir yanlışlık olduğu anlamına gelmez. Çoğumuz bazı günler kendimize çok sert davranıyoruz.\n\nŞu an aklından geçenleri sevdiğin biri sana söyleseydi, elini tutardın. Bugün o el senin için olsun.\n\nBu his tekrar tekrar geliyorsa, güvendiğin biri ya da bir uzman yanında yürüyebilir.",
        "Bunu bana anlattığın için teşekkür ederim. Canının yandığını duyuyorum.\n\nBugün güzel hissetmek zorunda değilsin. Değerin aynadan önce de vardı, bugünden sonra da var olacak.\n\nİstersen güvendiğin birine tek bir cümle yaz: \"Bugün zor geçiyor.\" Sık sık böyle oluyorsa bir uzman da yanında olabilir.",
        "Bir nefes al, buradayım. Kendini beğenmediğin bir gün, seni daha az sevilesi yapmaz.\n\nBugünlük aynayla arana biraz mesafe koy ve kendinle en yakın arkadaşınla konuşur gibi konuş: yumuşak ve acele etmeden.\n\nBu his geçmezse sevdiğin birine ya da bir uzmana anlat. Destek istemek de kendine iyi bakmaktır.",
    ],
}
OLD = [
    "I’m sorry it feels heavy right now. Nothing about you needs fixing before you’re allowed to feel good. Something small can help today: a warm shower, a glass of water, a message to someone who likes you. If the feeling stays, talking to a doctor or someone you trust is a good step.",
]
assert len(K) == 6 and all("\n\n" in k for k in K), K
for lang, vals in T.items():
    assert len(vals) == len(K), (lang, len(vals))
    path = os.path.join(HERE, "..", "l10n", f"{lang}.json")
    with open(path, encoding="utf-8") as f:
        d = json.load(f)
    d.update(zip(K, vals))
    with open(path, "w", encoding="utf-8") as f:
        json.dump(d, f, ensure_ascii=False, separators=(",", ":"))
print(f"{len(T)} dil, {len(K)} metin")
