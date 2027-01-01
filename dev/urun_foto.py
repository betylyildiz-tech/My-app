# 56. tur: önerilen ürünlerin beyaz zeminli ambalaj fotoğrafları (icons/urun/*.webp).
# Kullanım: python3 dev/urun_foto.py HAM_KLASÖR
#   HAM_KLASÖR içinde <ad>.img / .jpg / .png / .webp dosyaları bulunur; <ad> dev/urun-foto.json'daki dosya adıdır.
# Saydam zemin beyaza oturtulur, açık gri stüdyo zemini beyaza çekilir, boş kenar kırpılır ve
# ürün 240x240 beyaz karede ortalanır. Zemini beyaz olmayan (renkli, gölgeli sahne) fotoğraf kabul edilmez.
import glob, json, os, sys

from PIL import Image, ImageChops

D = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(D, "..", "icons", "urun")
BOY, PAY = 240, 4


def kare(yol):
    m = Image.open(yol).convert("RGBA")
    z = Image.new("RGBA", m.size, "white")
    z.alpha_composite(m)
    m = z.convert("RGB")
    w, h = m.size
    kose = [m.getpixel(p) for p in ((2, 2), (w - 3, 2), (2, h // 3), (w - 3, h // 3))]
    zemin = tuple(sorted(c[i] for c in kose)[1] for i in range(3))
    if min(zemin) < 236 or max(zemin) - min(zemin) > 6:
        raise ValueError(f"zemin beyaz değil: {zemin}")
    if min(zemin) < 254:
        m = Image.merge("RGB", [k.point(lambda v, t=t: min(255, round(v * 255 / t))) for k, t in zip(m.split(), zemin)])
    fark = ImageChops.difference(m, Image.new("RGB", m.size, "white")).convert("L").point(lambda v: 255 if v > 10 else 0)
    m = m.crop(fark.getbbox())
    ic = BOY - 2 * PAY
    o = min(ic / m.width, ic / m.height)
    m = m.resize((max(1, round(m.width * o)), max(1, round(m.height * o))), Image.LANCZOS)
    k = Image.new("RGB", (BOY, BOY), "white")
    k.paste(m, ((BOY - m.width) // 2, (BOY - m.height) // 2))
    return k


def main(ham):
    os.makedirs(OUT, exist_ok=True)
    for ad in sorted(set(json.load(open(os.path.join(D, "urun-foto.json"), encoding="utf-8")).values())):
        yol = glob.glob(os.path.join(glob.escape(ham), ad + ".*"))
        if not yol:
            print("yok:", ad)
            continue
        try:
            kare(yol[0]).save(os.path.join(OUT, ad + ".webp"), quality=84, method=6)
        except ValueError as e:
            print("elendi:", ad, e)


if __name__ == "__main__":
    main(sys.argv[1])
