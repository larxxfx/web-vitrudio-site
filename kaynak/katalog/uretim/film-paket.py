"""Kareleri siteye paketler: python3 film-paket.py <kare klasörü> <örnek>/film [q]
Kare klasöründe: genis/<T>.png, dik/<T>.png (T 0.000 biçiminde, örn. 2.350.png) ve durak-genis/<i>.png, durak-dik/<i>.png (büyük, keskin duraklar).
<b>.bin: [4 bayt başlık boyu][JSON: en, boy, T, sira][webp...]. Sıra: duraklar, sonra 8, 4, 2, 1 aralıklı."""
import sys, json, struct, io, os
from PIL import Image
K, O = sys.argv[1:3]; Q = int(sys.argv[3]) if len(sys.argv) > 3 else 78; os.makedirs(O, exist_ok=True)
def webp(im, q): b = io.BytesIO(); im.save(b, "WEBP", quality=q, method=6); return b.getvalue()
ac = lambda y: Image.open(y).convert("RGB")
for b in ("genis", "dik"):
    D = f"{K}/{b}"; F = sorted((f for f in os.listdir(D) if f.endswith(".png")), key=lambda f: float(f[:-4])) if os.path.isdir(D) else []
    if F:
        T = [float(f[:-4]) for f in F]; ks = [webp(ac(f"{D}/{f}"), Q) for f in F]; en, boy = ac(f"{D}/{F[0]}").size
        sira = [i for i, t in enumerate(T) if t == int(t)]
        for a in (8, 4, 2, 1): sira += [i for i in range(0, len(T), a) if i not in sira]
        bas = json.dumps({"en": en, "boy": boy, "T": T, "sira": [[i, len(ks[i])] for i in sira]}, separators=(",", ":")).encode()
        with open(f"{O}/{b}.bin", "wb") as f: f.write(struct.pack("<I", len(bas)) + bas); [f.write(ks[i]) for i in sira]
        print(b, len(T), "kare", os.path.getsize(f"{O}/{b}.bin") // 1024, "KB")
    i = 0
    while os.path.exists(f"{K}/durak-{b}/{i}.png"):
        im = ac(f"{K}/durak-{b}/{i}.png"); open(f"{O}/{b}-{i}.webp", "wb").write(webp(im, 82))
        if b == "genis": open(f"{O}/{b}-{i}-o.webp", "wb").write(webp(im.resize((1440, round(1440 * im.height / im.width)), Image.LANCZOS), 82))
        i += 1
print(sum(os.path.getsize(f"{O}/{f}") for f in os.listdir(O)) // 1024, "KB toplam")
