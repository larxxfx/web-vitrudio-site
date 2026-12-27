"""Kendi kampüs görselimizden kazıma (gravür) baskı. gravur.py KAYNAK.png CIKTI.png"""
import sys, numpy as np
from PIL import Image
from scipy import ndimage as nd
im = Image.open(sys.argv[1]).convert("RGB"); w, h = im.size; im = im.crop((int(w * .17), 0, int(w * .83), h)); im = im.resize((2000, int(2000 * im.height / im.width)), Image.LANCZOS); a = np.asarray(im).astype("f4") / 255; g = a @ [.3, .55, .15]
gok = (a[..., 0] < .22) & (g < .085); gok = nd.binary_opening(gok, iterations=3); et, n = nd.label(gok); ust = set(np.unique(et[:12])) - {0}; gok = nd.gaussian_filter(np.isin(et, list(ust)).astype("f4"), 2)
t = np.clip(nd.gaussian_filter(g, 1.2) / .62, 0, 1) ** .62; y, x = np.mgrid[:t.shape[0], :t.shape[1]]; f = nd.gaussian_filter(t, 6)
c1 = np.abs(((y + 10 * np.sin(x / 90) + f * 22) / 9) % 1 - .5) * 2; c2 = np.abs(((x * .6 + y) / 11) % 1 - .5) * 2
kal = 1 - t; m = np.clip((kal * 1.15 - .06 - c1) * 5, 0, 1); m = np.maximum(m, np.clip((kal * 1.3 - .72 - c2) * 5, 0, 1)); k = np.hypot(nd.gaussian_gradient_magnitude(t, 1.6), 0); m = np.maximum(m, np.clip((k - .028) * 34, 0, 1)); m *= 1 - np.clip(gok * 1.4, 0, 1)
X, Y = (x / t.shape[1] - .5) / .5, (y / t.shape[0] - .5) / .5; r = np.maximum(np.abs(X) ** 3, np.clip(Y, 0, 1) ** 5); m *= np.clip((1 - r) / .35, 0, 1); m = nd.gaussian_filter(m, .7) * (.78 + .3 * nd.gaussian_filter(np.random.RandomState(1).rand(*m.shape), 2.5))
o = np.zeros(m.shape + (4,), "u1"); o[..., :3] = (64, 26, 20); o[..., 3] = np.clip(m, 0, 1) * 235; Image.fromarray(o).save(sys.argv[2])
