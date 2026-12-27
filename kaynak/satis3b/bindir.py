"""Ekran görüntüsünü karedeki köşelere oturtur (sayfadaki ile aynı hesap): python bindir.py KARE PC TEL KOSE EN BOY X0 Y0 CIKTI"""
import sys, json, numpy as np
from PIL import Image, ImageDraw
def homog(src, dst):
    A = []; 
    for (x, y), (u, v) in zip(dst, src): A += [[x, y, 1, 0, 0, 0, -u*x, -u*y, u], [0, 0, 0, x, y, 1, -v*x, -v*y, v]]
    A = np.array(A, float); return np.linalg.solve(A[:, :8], A[:, 8])
def bindir(kare, isler, en, boy, x0, y0, yari=(.0145, .115)):
    b = Image.open(kare).convert("RGB"); S = 2; W, H = b.size; ust = Image.new("RGB", (W, H))
    for (g, kose), r in zip(isler, yari):
        im = Image.open(g).convert("RGB"); w, h = im.size; m = Image.new("L", (w, h), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, w-1, h-1), r*w, 255); k = Image.new("RGB", (w, h)); k.paste(im, (0, 0), m)
        d = [((x*en-x0*en)*S, (y*boy-y0*boy)*S) for x, y in kose]; c = homog([(0, 0), (w, 0), (w, h), (0, h)], d)
        t = k.transform((W*S, H*S), Image.PERSPECTIVE, tuple(c), Image.BICUBIC).resize((W, H), Image.LANCZOS); ust = Image.fromarray(np.maximum(np.array(ust), np.array(t)))
    a, u = np.array(b, float)/255, np.array(ust, float)/255*.96
    return Image.fromarray(((1-(1-a)*(1-u))*255).astype("uint8"))
if __name__ == "__main__":
    k = json.load(open("/home/claude/is/cikti/kare/koseler.json"))[0]; d = "/home/claude/is/doku/"
    bindir("/home/claude/is/cikti/kare/000.png", [(d+"roveta-pc.png", k["pc"]), (d+"roveta-tel.png", k["tel"])], 2000, 1125, .33, .19).save("/home/claude/is/cikti/t.png")
