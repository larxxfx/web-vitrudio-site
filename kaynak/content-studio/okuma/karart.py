"""Masa zemini sayfa zeminine erir. karart.py GIRDI.png CIKTI(uzantısız) genis|tek EN:KALITE ..."""
import sys, os, json, numpy as np
from PIL import Image, ImageFilter
g, c, tip, *en = sys.argv[1:]; im = Image.open(g).convert("RGB"); A = np.asarray(im).astype(float) / 255; H, W = A.shape[:2]; J = json.load(open(g.replace(".png", ".json"))) if tip != "masa" else None
Y, X = np.mgrid[0:H, 0:W]; x, y = X / W, Y / H; z = np.array([0x1f, 0x07, 0x0d]) / 255
gx = np.minimum(x, 1 - x) if tip != "tek" else np.full_like(x, .5); gy = np.minimum(y, 1 - y); s = lambda v, a, b: (lambda t: t * t * (3 - 2 * t))(np.clip((v - a) / (b - a), 0, 1))
r = np.hypot((x - .5) / .5 if tip != 'tek' else x * 0, (y - .5) / .5); m = s(gx, .0, .17) * s(gy, .0, .15) * (1 - .55 * s(r, .75, 1.3))
if tip == 'masa': m = m * .36                                         # kitap kapalıyken görünen zemin, açık kitabın çevresi kadar koyu
if J: k = J["kitap"]; ic = ((x > k[0] / 100 - .002) & (x < (k[0] + k[2]) / 100 + .002) & (y > k[1] / 100 - .002) & (y < (k[1] + k[3]) / 100 + .002)).astype(float); m = np.maximum(m * .92, np.asarray(Image.fromarray((ic * 255).astype("uint8")).filter(ImageFilter.GaussianBlur(W / 900))) / 255)
T = A * np.array([1.04, .74, .86]); A = A * ic[..., None] + T * (1 - ic[..., None]) if J else T
o = Image.fromarray((np.clip(A * m[..., None] + z * (1 - m[..., None]), 0, 1) * 255 + .5).astype("uint8"))
for e in en: w, q = map(int, e.split(":")); q_ = o.resize((w, round(H * w / W)), Image.LANCZOS); y_ = f"{c}{'' if e == en[0] else '-k'}.webp"; q_.save(y_, quality=q, method=6); print(y_, q_.size, os.path.getsize(y_) // 1024, "KB")
