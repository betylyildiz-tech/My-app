# 50. tur: Sıcak (kahve/bej) arayüz renklerini derleme sırasında soğuk nötre çevirir; açıklık (L*) aynı kalır,
# böylece yazı karşıtlığı bozulmaz. Yalnızca CSS'e uygulanır: ten/saç/göz renk listeleri JS'tedir, onlara dokunulmaz.
# Bölge tonları (Granit, Buz) ve sohbet renkleri round50.css içindedir.
import math, re

TON = 265, 1.2  # "Kar": LCh açısı ve doygunluğu
# Dokunulmayanlar: Premium altını, kredi taşı, makyaj bölgesi ve seçilen renk örnekleri
KORU = re.compile(r"data-(premium|gold)=[\"']?true|\.fm-zone|\.adorn-coin|\.swatch")
KORU_AD = re.compile(r"--(gold|flame|spark|beam)")

_f = lambda t: t ** (1 / 3) if t > 0.008856 else 7.787 * t + 16 / 116
_g = lambda t: t ** 3 if t > 0.206893 else (t - 16 / 116) / 7.787


def _lab(c):
    r, g, b = [((v / 255 + 0.055) / 1.055) ** 2.4 if v / 255 > 0.04045 else v / 255 / 12.92 for v in c]
    x = _f((0.4124 * r + 0.3576 * g + 0.1805 * b) / 0.95047)
    y = _f(0.2126 * r + 0.7152 * g + 0.0722 * b)
    z = _f((0.0193 * r + 0.1192 * g + 0.9505 * b) / 1.08883)
    return 116 * y - 16, 500 * (x - y), 200 * (y - z)


def _rgb(L, a, b):
    y = (L + 16) / 116
    X, Y, Z = 0.95047 * _g(y + a / 500), _g(y), 1.08883 * _g(y - b / 200)
    lin = 3.2406 * X - 1.5372 * Y - 0.4986 * Z, -0.9689 * X + 1.8758 * Y + 0.0415 * Z, 0.0557 * X - 0.204 * Y + 1.057 * Z
    return [round(255 * min(1, max(0, 12.92 * v if v <= 0.0031308 else 1.055 * v ** (1 / 2.4) - 0.055))) for v in lin]


def cevir(c):
    """Sıcak ve az doygun renkse yeni rengi, değilse None döner."""
    L, a, b = _lab(c)
    C, h = math.hypot(a, b), math.degrees(math.atan2(b, a)) % 360
    if not (0.8 <= C <= 30 and 15 <= h <= 112):
        return None
    k = TON[1] * (0.22 if L > 93 else 0.45 if L > 80 else 0.8 if L > 50 else 1)
    return _rgb(L, k * math.cos(math.radians(TON[0])), k * math.sin(math.radians(TON[0])))


def _hex(m):
    x = m[1]
    if len(x) in (3, 4):
        x = "".join(q * 2 for q in x)
    if len(x) not in (6, 8):
        return m[0]
    c = cevir([int(x[i:i + 2], 16) for i in (0, 2, 4)])
    return "#" + "".join(f"{v:02x}" for v in c) + x[6:] if c else m[0]


def _fn(m):
    c = cevir([int(m[i]) for i in (2, 4, 5)])
    return f"{m[1]}{c[0]}{m[3]}{c[1]}{m[3]}{c[2]}" if c else m[0]


def _bildirim(d):
    if KORU_AD.match(d.strip()):
        return d
    d = re.sub(r"#([0-9a-fA-F]{3,8})\b", _hex, d)
    return re.sub(r"(rgba?\(\s*)(\d+)(\s*,\s*|\s+)(\d+)(?:\s*,\s*|\s+)(\d+)", _fn, d)


def _kural(m):
    if KORU.search(m[1]):
        return m[0]
    return m[1] + "{" + ";".join(_bildirim(d) for d in m[2].split(";")) + "}"


def recolor(css):
    return re.sub(r"([^{};]*)\{([^{}]*)\}", _kural, css)
