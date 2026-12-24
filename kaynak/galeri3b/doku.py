"""Kadife tüyü ve mermer dokuları: gürültüden hesaplanır, hazır görsel kullanılmaz. Hepsi kenarsız döşenir."""
import numpy as np, sys
from PIL import Image
from scipy import ndimage as nd
K = sys.argv[-1]; rng = np.random.default_rng(11)
def gur(n, sx, sy=None): a = nd.gaussian_filter(rng.standard_normal((n, n)), (sy or sx, sx), mode="wrap"); a -= a.mean(); return a / a.std()
def frak(n, s0, kat=6):
    t = 0
    for i in range(kat): t = t + gur(n, max(.5, s0 / 2 ** i)) * .55 ** i
    return t / t.std()
n = 512
# R: elle taranmış geniş izler, G: ince tüy, B: noktasal parıltı
genis = .7 * frak(n, 46, 4) + .5 * gur(n, 9, 42) + .25 * gur(n, 4, 18)
ince = .6 * gur(n, .7, 1.5) + .5 * gur(n, 1.4, 3.2) + .3 * gur(n, .5)
nokta = np.clip(gur(n, .6) - 1.1, 0, 3)
s = lambda a, g: np.clip(127 + a / a.std() * g, 0, 255)
Image.fromarray(np.dstack([s(genis, 44), s(ince, 44), np.clip(nokta * 110, 0, 255)]).astype("uint8")).save(f"{K}/kadife.webp", quality=82, method=6)
# Mermer: bükülmüş gürültünün sıfır geçişleri damar olur
n = 1024; y, x = np.mgrid[0:n, 0:n].astype(float)
wx, wy = frak(n, 110), frak(n, 110); wx2, wy2 = frak(n, 28), frak(n, 28)
def buk(a, g, h): return nd.map_coordinates(a, [y + wy * g + wy2 * h, x + wx * g + wx2 * h], order=1, mode="grid-wrap")
def damar(s0, en, g, h): a = buk(frak(n, s0, 3), g, h); return np.exp(-np.abs(a) / en)
bulut = buk(frak(n, 90), 50, 14); v1 = damar(120, .035, 60, 16) * np.clip(gur(n, 50) * .5 + .55, 0, 1); v2 = damar(60, .05, 40, 12) * np.clip(gur(n, 34) * .5 + .3, 0, 1); v3 = damar(26, .07, 26, 9) * np.clip(gur(n, 28) * .5 + .15, 0, 1)
ton = .5 + .11 * bulut + .05 * frak(n, 8) - .05 * v3
acik = np.clip(v1 * .8 + v2 * .55 + v3 * .3, 0, 1)
koyu = np.clip(damar(80, .11, 55, 18) * np.clip(gur(n, 60) * .6 + .2, 0, 1), 0, 1)
puruz = np.clip(.45 + .18 * frak(n, 60, 5) + .1 * frak(n, 10, 3), 0, 1)     # cila farkı: yansımanın bulanıklığı
Image.fromarray((np.clip(np.dstack([ton - .25 * koyu, acik, puruz]), 0, 1) * 255).astype("uint8")).save(f"{K}/mermer.webp", quality=80, method=6)
