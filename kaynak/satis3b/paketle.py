"""Çekilen kareleri sitenin klasörlerine koyar: python paketle.py acilis|vitrin|sokak|kitap|hizmet"""
import sys, json, os, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageFilter, ImageEnhance
from bindir import bindir
from renk import bordo
from ekranlar import keskin
C = "/home/claude/is/cikti/"; R = os.environ.get("SITE", "/home/claude/web-vitrudio-site")+"/img/"; D = "/home/claude/is/doku/"
def kay(im, yol, q=80, en=None):
    if en and en != im.width: im = im.resize((en, round(im.height*en/im.width)), Image.LANCZOS)
    os.makedirs(os.path.dirname(yol), exist_ok=True); im.convert("RGB").save(yol, quality=q, method=6); return os.path.getsize(yol)//1024
def ton(im):
    """Tezgâh sahnelerinde ahşabın turuncusunu biraz kırar, orta tonları açar."""
    im = ImageEnhance.Color(im.convert("RGB")).enhance(.84); return im.point([round(255*(i/255)**.90) for i in range(256)]*3)
if "acilis" in sys.argv:
    k = json.load(open(C+"kare/koseler.json")); top = 0; topk = 0
    json.dump({"surum": 1, "ilk": 3, "dinlenme": [3, 14], "koseler": [{t: [round(v, 5) for p in q[t] for v in p] for t in ("pc", "tel")} for q in k]}, open(R+"sahne/acilis.json", "w") if os.path.isdir(R+"sahne") else (os.makedirs(R+"sahne"), open(R+"sahne/acilis.json", "w"))[1], separators=(",", ":"))
    for i in range(len(k)):
        im = bordo(Image.open(f"{C}kare/{i:03d}.png")); top += kay(im, f"{R}sahne/a-{i:02d}.webp", 80); topk += kay(im, f"{R}sahne/ak-{i:02d}.webp", 76, 800)
    bordo(Image.open(C+"plaka.png")).save(C+"plaka2.png"); pl = bindir(C+"plaka2.png", [(D+"luevra-pc.png", k[3]["pc"]), (D+"luevra-tel.png", k[3]["tel"])], 2000, 1125, 0, 0)
    print("kareler", top, "KB, telefon", topk, "KB, ilk", [kay(pl, f"{R}sahne/ilk-{e}.webp", 80, e) for e in (2000, 1400, 1000)]); pl.save(C+"ilk.png")
def tane(im, y, g=2.6):
    """Fotoğraf tanesi: gürültü gidermenin pürüzsüzlüğünü kırar. Ekranın içine dokunmaz."""
    import numpy as np
    m = Image.open(y[:-4]+"-maske.png").convert("RGB"); m = 1-np.asarray(m, float).max(2)/255; r = np.random.default_rng(7).normal(0, 1, (im.height, im.width))
    n = np.asarray(Image.fromarray((r*32+128).clip(0, 255).astype("uint8")).filter(ImageFilter.GaussianBlur(.7)), float)-128; n = n/n.std()*g; a = np.asarray(im, float); isik = a.mean(2)/255
    return Image.fromarray((a+(n*m*(.45+1.1*np.sqrt(isik)*(1-isik)))[..., None]+.5).clip(0, 255).astype("uint8"))
if "h2" in sys.argv:
    H = os.environ.get("H2", C+"h2")
    def al(a): y = f"{H}/{a}.png"; return tane(keskin(y), y, 2.2) if os.path.exists(y[:-4]+"-maske.png") else Image.open(y)
    for a, kl, enler in (("sise", "h2", (1600, 800)), ("kutu", "h2", (1600, 800)), ("berber", "h2", (1600, 800)), ("muhur", "h2", (1600, 800)), ("mektup", "iletisim", (1150, 720))):
        if os.path.exists(f"{H}/{a}.png"): im = al(a); print(a, [f"{e}: {kay(im, f'{R}{kl}/{a}{s_}.webp', 88, e)} KB" for e, s_ in zip(enler, ("", "-k"))])
    if os.path.exists(f"{H}/mektup.png"): im = al("mektup"); w, h = im.size; print("mektup-d", kay(im.crop((round(w*.148), round(h*.2), round(w*.87), round(h*.2)+round(w*.722*760/900))), f"{R}iletisim/mektup-d.webp", 88, 900))
    if os.path.exists(f"{H}/not.png"): im = al("not"); print("not", [kay(im, f"{R}h2/not-{e}.webp", 88, e) for e in (2000, 1200)])
    if os.path.exists(f"{H}/not-d.png"): print("not-d", kay(al("not-d"), f"{R}h2/not-d.webp", 88, 900))
if "vitrin" in sys.argv:
    V = os.environ.get("VITRIN", C+"vitrin")
    for a in ("luevra", "karolivia", "kats", "roveta", "cizhocam"):
        for ek, enler in (("", ((1600, ""), (1000, "-o"))), ("-d", ((900, "-d"),))):
            y = f"{V}/{a}{ek}.png"
            if os.path.exists(y): im = tane(keskin(y), y); print(a, [f"{e}: {kay(im, f'{R}vitrin2/{a}{s_}.webp', 80, e)} KB" for e, s_ in enler])
if "sokak" in sys.argv:
    for a in ("luevra", "karolivia", "kats", "roveta", "cizhocam"):
        for kl, ad, enler in (("pasajson", "", ((1760, ""), (1200, "-o"))), ("dikeyson", "-d", ((880, ""),))):
            y = f"{C}{kl}/{a}.png"
            if os.path.exists(y): im = keskin(y); print(a, ad, [kay(im, f"{R}sokak/{a}{ad}{s_}.webp", 80, e) for e, s_ in enler])
    t = 0
    for y in glob.glob(C+"yol/*.png"): b = os.path.basename(y); t += kay(Image.open(y), f"{R}sokak/y{b[0]}-{int(b[3:5])}.webp", 72)
    print("yol", t, "KB")
if "kitap" in sys.argv:
    t = 0
    for y in glob.glob(C+"kitapfilm/*.png"): t += kay(Image.open(y), f"{R}kitap/k-{os.path.basename(y)[:2]}.webp", 72)
    print("film", t, [kay(Image.open(C+"kitapson/k100.png"), f"{R}kitap/son-{e}.webp", 80, e) for e in (2000, 1200)], kay(Image.open(C+"kitapson/d100.png"), R+"kitap/son-d.webp", 80))
if "hizmet" in sys.argv:
    for a in ("acik", "paket", "defter", "onay"): im = ton(bordo(keskin(f"{C}hz/{a}.png"), .56)) if a == "acik" else ton(keskin(f"{C}hz/{a}.png")); print(a, [kay(im, f"{R}hizmet/{a}{s_}.webp", 80, e) for e, s_ in ((1280, ""), (720, "-k"))])
    im = ton(Image.open(C+"hz/not.png")); print("not", [kay(im, f"{R}hizmet/not-{e}.webp", 80, e) for e in (2000, 1200)], kay(ton(Image.open(C+"hz/not-d.png")), R+"hizmet/not-d.webp", 80))
    for a in ("luevra", "cizhocam", "roveta", "karolivia", "kats", "ofice"): im = ton(bordo(keskin(f"{C}hz/p-{a}.png"), .565)); print(a, [kay(im, f"{R}proje/{a}{s_}.webp", 80, e) for e, s_ in ((1120, ""), (640, "-k"))])
