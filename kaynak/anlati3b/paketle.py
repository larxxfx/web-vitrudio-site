"""Çekilen kareleri siteye hazırlar. Kullanım: python3 paketle.py <kare klasörü> <T klasörü> <depo>
<b>.bin: [4 bayt başlık boyu][başlık JSON][webp, webp, ...]. Başlık: en, boy, T listesi ve paketteki sıra (duraklar, sonra 8, 4, 2, 1 aralıklı)."""
import sys, json, struct, io, os
from PIL import Image, ImageFilter
K, TK, R = sys.argv[1:4]; O = f"{R}/img/anlati"; os.makedirs(O, exist_ok=True)
def webp(im, q): b = io.BytesIO(); im.save(b, "WEBP", quality=q, method=6); return b.getvalue()
def ac(y): return Image.open(y).convert("RGB")
for b, q in (("genis", 74), ("dik", 72)):
    T = json.load(open(f"{TK}/T-{b}.json")); var = [i for i in range(len(T)) if os.path.exists(f"{K}/{b}/{i:03d}.png")]
    if not var: continue
    T = [T[i] for i in var]; ks = [webp(ac(f"{K}/{b}/{i:03d}.png"), q) for i in var]; en, boy = ac(f"{K}/{b}/{var[0]:03d}.png").size
    sira = [i for i, t in enumerate(T) if t == int(t)]
    for a in (8, 4, 2, 1): sira += [i for i in range(0, len(T), a) if i not in sira]
    bas = json.dumps({"en": en, "boy": boy, "T": T, "sira": [[i, len(ks[i])] for i in sira]}, separators=(",", ":")).encode()
    with open(f"{O}/{b}.bin", "wb") as f: f.write(struct.pack("<I", len(bas))+bas); [f.write(ks[i]) for i in sira]
    print(b, len(T), "kare", os.path.getsize(f"{O}/{b}.bin")//1024, "KB")
    for i in range(6):
        y = f"{K}/durak-{b}/T{i:.2f}.png"
        if not os.path.exists(y): continue
        im = ac(y)
        if b == "genis": open(f"{O}/genis-{i}.webp", "wb").write(webp(im, 80)); open(f"{O}/genis-{i}-o.webp", "wb").write(webp(im.resize((1440, 960), Image.LANCZOS), 82))
        else: open(f"{O}/dik-{i}.webp", "wb").write(webp(im, 80)); open(f"{O}/dik-{i}-d.webp", "wb").write(webp(im.crop((0, 740, 1080, 1820)), 78))
if os.path.exists(f"{K}/acik-dik/T1.00.png"): open(f"{O}/bitmis-d.webp", "wb").write(webp(ac(f"{K}/acik-dik/T1.00.png").resize((900, 1800), Image.LANCZOS), 76))
if os.path.exists(f"{K}/acik/T1.00.png"): open(f"{O}/bitmis.webp", "wb").write(webp(ac(f"{K}/acik/T1.00.png").resize((1500, 1000), Image.LANCZOS), 78))
print(sum(os.path.getsize(f"{O}/{f}") for f in os.listdir(O))//1024, "KB toplam")
