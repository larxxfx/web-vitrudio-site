"""Çizilen kareleri siteye taşır. python paketle.py KARE_KLASORU HEDEF ad
Her hediye için: ad.bin (960), ad-k.bin (640, telefon), ad-kapali/acik.webp (durgun, 1440), ad-kucuk.webp (seçim)."""
import sys, io, json, struct, os
from PIL import Image
K, O, ad = sys.argv[1:4]; F = sorted(f for f in os.listdir(f'{K}/{ad}') if f.startswith('k')); os.makedirs(O, exist_ok=True)
assert len(F) == 116, len(F)
def paket(yol, w, q):
    B = []
    for f in F:
        im = Image.open(f'{K}/{ad}/{f}').convert('RGB'); im = im if im.width == w else im.resize((w, w), Image.LANCZOS); b = io.BytesIO(); im.save(b, 'WEBP', quality=q, method=6); B.append(b.getvalue())
    h = json.dumps(dict(n=len(B), w=w, h=w, b=[len(x) for x in B]), separators=(',', ':')).encode()
    open(yol, 'wb').write(struct.pack('<I', len(h)) + h + b''.join(B)); print(yol, sum(map(len, B)) // 1024, 'KB')
paket(f'{O}/{ad}.bin', 960, 76); paket(f'{O}/{ad}-k.bin', 640, 70)
for hal, f in (('kapali', 'k000.png'), ('acik', 'k115.png')):
    b = f'{K}/{ad}-{hal}.png'; im = Image.open(b if os.path.exists(b) else f'{K}/{ad}/{f}').convert('RGB'); im.save(f'{O}/{ad}-{hal}.webp', quality=82, method=6)
    if hal == 'kapali': w = im.width; im.crop((int(w * .1), int(w * .12), int(w * .9), int(w * .92))).resize((240, 240), Image.LANCZOS).save(f'{O}/{ad}-kucuk.webp', quality=80, method=6)
