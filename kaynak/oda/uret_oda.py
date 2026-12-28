"""Blender çıktısından web dosyaları. uret_oda.py RAF.png MASA.png DAR.png KAPAK_KLASORU HEDEF"""
import sys, json, os
from PIL import Image
raf, masa, dar, kp, H = sys.argv[1:]; os.makedirs(H, exist_ok=True)
def yaz(im, ad, en, q): im = im.resize((en, round(im.height * en / im.width)), Image.LANCZOS); im.save(f"{H}/{ad}.webp", quality=q, method=6); print(ad, im.size, os.path.getsize(f"{H}/{ad}.webp") // 1024, "KB")
def bordo(im, k=.035, i=.76):                                                                # tuğla kırmızısını bordoya çeker (ton 0-14° arası, ahşaba dokunmaz)
    import numpy as np
    from PIL import Image as I
    a = np.asarray(im.convert("RGB")).astype("f4") / 255; mx, mn = a.max(2), a.min(2); d = mx - mn + 1e-5; r, g, b = a[..., 0], a[..., 1], a[..., 2]
    ton = np.where(mx == r, 60 * (g - b) / d, 90); w = np.clip((15 - ton) / 9, 0, 1) * np.clip((d / (mx + 1e-5) - .35) / .25, 0, 1) * (mx == r)
    h = np.stack([r * i, g * .74, g * .74 + r * k], 2); o = a * (1 - w[..., None]) + h * w[..., None]; o = I.fromarray((np.clip(o, 0, 1) * 255).astype("u1"))
    if im.mode == "RGBA": o.putalpha(im.getchannel("A"))
    return o
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) + "/../gercek"); from paket import isle
r = bordo(Image.open(raf).convert("RGB")); r.save("/tmp/_raf.png"); isle("/tmp/_raf.png", f"{H}/raf", ["3840:-g", "2400:", "1700:-k"], 80)
isle(masa, f"{H}/masa", ["3840:-g", "2880:-b", "2000:", "1280:-k"], 82); isle(dar, f"{H}/masa-dar", ["1800:-b", "1100:"], 80)
if kp != "-":
  for f in ("bordo", "taba", "krem", "yesil", "koyu"): yaz(bordo(Image.open(f"{kp}/kapak-{f}.png").convert("RGBA"), .05, .86) if f == "bordo" else Image.open(f"{kp}/kapak-{f}.png"), "kapak-" + f, 560, 78)
J = json.load(open(raf.replace(".png", ".json"))); css = "/* raf.py ve masa.py ölçülerinden üretildi (uret_oda.py). Elle değiştirmeyin. */\n"
for ad, (x, y, w, h) in J["kitap"].items(): css += f".rf-k.{ad}{{left:{x}%;top:{y}%;width:{w}%;height:{h}%;transform-origin:{(50 - x) / w * 100:.0f}% {(49 - y) / h * 100:.0f}%}}.rf-k.{ad}::before{{background-size:{1e4 / w:.2f}% {1e4 / h:.2f}%;background-position:{x / (100 - w) * 100:.3f}% {y / (100 - h) * 100:.3f}%}}\n"
for i, (x, y, w, h) in enumerate(J["cekmece"]): css += f".rf-c.c{i}{{left:{x}%;top:{y}%;width:{w}%;height:{h}%}}\n"
for yol, on, son in ((masa, "", ""), (dar, "@media(max-width:760px){", "}")): x, y, w, h = json.load(open(yol.replace(".png", ".json")))["sayfa"]; css += f"{on}.od-sayfa{{left:{x}%;top:{y}%;width:{w}%;height:{h}%}}{son}\n"
open(f"{H}/oda-yer.css", "w").write(css)
