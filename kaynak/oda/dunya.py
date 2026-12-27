"""Eski usul yerküre haritası. Kıyılar: Natural Earth (kamu malı), world-atlas paketi. dunya.py ATLAS_KLASORU CIKTI.png EN"""
import json, sys, numpy as np
from PIL import Image, ImageDraw, ImageFilter
D, ck, W = sys.argv[1], sys.argv[2], int(sys.argv[3]); H = W // 2; SS = 2; w, h = W * SS, H * SS
def halka(f, ad):
    j = json.load(open(f"{D}/{f}")); s, t = j["transform"]["scale"], j["transform"]["translate"]; A = [(np.cumsum(np.array(a), 0) * s + t) for a in j["arcs"]]
    def yay(i): return A[i] if i >= 0 else A[~i][::-1]
    out = []
    for g in j["objects"][ad]["geometries"]:
        for p in ([g["arcs"]] if g["type"] == "Polygon" else g["arcs"]): out.append([np.concatenate([yay(i) for i in r]) for r in p])
    return out
px = lambda r: [((x + 180) / 360 * w, (90 - y) / 180 * h) for x, y in r]
kara = Image.new("L", (w, h)); d = ImageDraw.Draw(kara)
for p in halka("land-50m.json", "land"):
    d.polygon(px(p[0]), fill=255); [d.polygon(px(r), fill=0) for r in p[1:]]
rs = np.random.RandomState(3); 
def gur(k): return np.asarray(Image.fromarray((rs.rand(k // 2, k) * 255).astype("u1")).resize((w, h), Image.BICUBIC)).astype("f4") / 255 - .5
le = sum(gur(k) * a for k, a in ((8, .5), (32, .3), (160, .25), (900, .2)))[..., None]
K = np.asarray(kara).astype("f4")[..., None] / 255; ic = np.asarray(kara.filter(ImageFilter.GaussianBlur(w / 260))).astype("f4")[..., None] / 255
deniz = np.array([92, 26, 34], "f4"); kum = np.array([222, 196, 150], "f4"); koyu = np.array([168, 118, 70], "f4")
im = deniz * (1 - K) * (1 + .35 * le) + np.array([120, 60, 48], "f4") * (1 - K) * ic * .9 + (kum * ic + koyu * (1 - ic)) * K * (1 + .3 * le); im = Image.fromarray(np.clip(im, 0, 255).astype("u1")); d = ImageDraw.Draw(im, "RGBA")
for p in halka("countries-110m.json", "countries"): [d.line(px(r), fill=(96, 52, 34, 120), width=2 * SS // 2) for r in p]
for x in range(0, 360, 15): d.line([(x / 360 * w, 0), (x / 360 * w, h)], fill=(214, 172, 104, 90), width=SS)
for y in range(-75, 90, 15): d.line([(0, (90 - y) / 180 * h), (w, (90 - y) / 180 * h)], fill=(214, 172, 104, 170 if y == 0 else 90), width=SS * (2 if y == 0 else 1))
for p in halka("land-50m.json", "land"): [d.line(px(r), fill=(70, 30, 20, 220), width=SS) for r in p]
im.resize((W, H), Image.LANCZOS).save(ck)
