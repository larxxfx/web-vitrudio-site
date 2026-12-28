"""Raftan gelen cildin büyük ekran kapakları: kapak.py'nin 1120 px çıktısı, sitedeki küçük kapağın renginde. kapak_buyuk.py PNG_KLASORU ODA_KLASORU"""
import sys, os
import numpy as np
from PIL import Image, ImageFilter
kp, h = sys.argv[1:]
for r in ("bordo", "taba", "krem", "yesil", "koyu"):
    k = Image.open(f"{h}/kapak-{r}.webp").convert("RGBA"); b = Image.open(f"{kp}/kapak-{r}.png").convert("RGBA"); W = k.width * 2, k.height * 2; b = b.resize(W, Image.LANCZOS)
    kr = k.convert("RGB"); kb = b.resize(k.size, Image.LANCZOS).convert("RGB"); f = lambda i: np.asarray(i.filter(ImageFilter.GaussianBlur(24)).resize(W, Image.BICUBIC)).astype("f4") + 2
    o = np.clip(np.asarray(b.convert("RGB")).astype("f4") * f(kr) / f(kb), 0, 255).astype("u1"); o = Image.fromarray(o); o.putalpha(b.getchannel("A")); y = f"{h}/kapak-{r}-b.webp"; o.save(y, quality=62, method=6); print(r, o.size, os.path.getsize(y) // 1024, "KB")
