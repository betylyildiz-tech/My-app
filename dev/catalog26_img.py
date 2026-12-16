# 26. tur: katalogdaki her ürün için Open Beauty Facts'ten resmi ambalaj fotoğrafı bulur.
# Uygulamadaki kuralın aynısı: marka tutmalı, ad kelimelerinin en az %60'ı tutmalı, zemin beyaz olmalı.
# Kullanım: python3 dev/catalog26_img.py   (catalog26-img.json'u yazar; bulunanlar korunur)
# Bulunan fotoğraflar gözle denetlenir; yanlış ürünü gösterenlerin değeri "-" yapılır (bir daha aranmaz).
import io, json, os, re, sys, time, unicodedata, urllib.parse, urllib.request

from PIL import Image

D = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(D, "catalog26-img.json")
UA = {"User-Agent": "AdornPrototype/1.0 (catalog build)"}


def norm(s):
    s = unicodedata.normalize("NFKD", str(s or "").lower())
    s = "".join(c for c in s if not unicodedata.combining(c))
    return re.sub(r"[^a-z0-9]+", " ", s).strip()


def get(url, tries=3):
    for i in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=25) as r:
                return r.read()
        except Exception:
            time.sleep(2 + i * 3)
    return None


def white(data):
    try:
        im = Image.open(io.BytesIO(data)).convert("RGB").resize((48, 48))
    except Exception:
        return False
    px = im.load()
    w = 48

    def side(f):
        n = 0
        for i in range(w):
            for k in (0, 1):
                x, y = f(i, k)
                r, g, b = px[x, y]
                n += r > 225 and g > 225 and b > 225
        return n / (2 * w)

    v = [side(lambda i, k: (k, i)), side(lambda i, k: (w - 1 - k, i)), side(lambda i, k: (i, k)), side(lambda i, k: (i, w - 1 - k))]
    return sum(v) / 4 >= 0.6 and max(v) >= 0.9


GENERIC = {"mascara", "foundation", "lipstick", "shampoo", "conditioner", "serum", "cream", "concealer", "primer", "powder", "the"}


def find(brand, name):
    r = find1(brand, name, f"{brand} {name}", 0.6)
    if r == "":
        dist = [x for x in norm(name).split(" ") if x not in GENERIC and (len(x) > 2 or re.search(r"\d", x))]
        if dist:
            # ikinci deneme: marka + ayırt edici ilk iki kelime, daha esnek eşleşme (sonra gözle denetlenir)
            r = find1(brand, name, f"{brand} {' '.join(dist[:2])}", 0.5)
    return r


def find1(brand, name, query, need):
    b = norm(brand).split(" ")[0]
    words = [x for x in norm(name).split(" ") if len(x) > 2 or re.search(r"\d", x)]
    q = urllib.parse.urlencode({"search_terms": query, "json": "1", "page_size": "20",
                                "fields": "product_name,brands,image_front_url,image_front_small_url"})
    raw = get("https://world.openbeautyfacts.org/cgi/search.pl?" + q)
    if not raw:
        return None
    try:
        prods = json.loads(raw).get("products", [])
    except Exception:
        return None
    cands = []
    for p in prods:
        t = norm(p.get("product_name")) + " " + norm(p.get("brands"))
        n = sum(1 for x in words if x in t)
        # ayırt edici (genel olmayan) kelimelerin tutması şart
        dist = [x for x in words if x not in GENERIC]
        nd = sum(1 for x in dist if x in t)
        ok = b in t and words and n / len(words) >= need and (not dist or nd / len(dist) >= need) and (not dist or nd >= 1)
        u = p.get("image_front_small_url") or p.get("image_front_url")
        if ok and u and u.startswith("https://images.openbeautyfacts.org/"):
            cands.append((n, u))
    cands.sort(key=lambda e: -e[0])
    for _, u in cands[:5]:
        data = get(u)
        if data and white(data):
            return u
    return ""


def main():
    rows = []
    for line in open(os.path.join(D, "catalog26.txt"), encoding="utf-8"):
        if line.strip() and not line.startswith("#"):
            b, n, *_ = [x.strip() for x in line.split("|")]
            rows.append((b, n))
    out = json.load(open(OUT, encoding="utf-8")) if os.path.exists(OUT) else {}
    for b, n in rows:
        k = f"{b}|{n}"
        if out.get(k):
            continue
        u = find(b, n)
        if u is None:
            print("ağ hatası:", k, file=sys.stderr)
            continue
        out[k] = u
        print(("✓ " if u else "· ") + k, flush=True)
        time.sleep(0.4)
    json.dump(out, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=0, sort_keys=True)
    print(sum(1 for v in out.values() if v), "/", len(rows), "fotoğraf")


main()
