#!/usr/bin/env python3
"""Telefonda inen küçük görselleri üretir. Büyük görsel değişince çalıştırın: python3 kaynak/kucult.py
Çıkanlar aynı klasörde ad-k.webp adıyla durur; hangi genişlikte üretildiği aşağıdadır. uret.py onları srcset'e kendisi ekler."""
import glob, os
from PIL import Image

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KOKLER = (KOK, os.path.join(KOK, "academy"))  # satış sitesi ve Academy
ISLER = {"img/evren/dergi-*.webp": 750, "img/evren/ofice-*.webp": 800, "img/evren/kats-*.webp": 800, "img/evren/cizhocam-*.webp": 800,
         "img/evren/karolivia-*.webp": 800, "img/evren/arac-duvar.webp": 1100, "img/evren/iletisim.webp": 800,
         "img/v3/*-pc.webp": 800, "img/v3/*-tel.webp": 400}
# Content Studio'nun dik kategori görselleri: 540 ile 1080 arasında bir ara boy
ARA = {f"img/cs/{a}.webp": 800 for a in ("bilgi", "donusum", "akis", "gelecek", "proje")}

def yap(kaynak, en, ek):
    im = Image.open(kaynak)
    if im.width <= en * 1.25: return
    hedef = kaynak[:-5] + ek + ".webp"
    im.convert("RGBA" if im.mode in ("RGBA", "LA", "P") else "RGB").resize((en, round(im.height * en / im.width)), Image.LANCZOS).save(hedef, quality=80, method=6)
    if os.path.getsize(hedef) > os.path.getsize(kaynak) * .85: os.remove(hedef); return  # kazanç yoksa gerek yok
    print(os.path.relpath(hedef, KOK), en, os.path.getsize(kaynak) // 1024, "->", os.path.getsize(hedef) // 1024, "KB")

for kok in KOKLER:
    for desen, en in ISLER.items():
        for f in sorted(glob.glob(os.path.join(kok, desen))):
            if not f.endswith("-k.webp"): yap(f, en, "-k")
    for f, en in ARA.items():
        if os.path.exists(os.path.join(kok, f)): yap(os.path.join(kok, f), en, "-o")
