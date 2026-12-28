"""Masa sahnesinin dokuları: sayfa baskısı, saat kadranı, kuru yaprak. python3 masa_doku.py"""
import sys, math, numpy as np
sys.path.insert(0, "/tmp/web/g")
from scipy import ndimage as nd
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from doku2 import gur
C = "/tmp/web/g/n2/"; F = "/tmp/web/g/font/"
def kagit(H, W, t, ton=(243, 234, 216)):
    b = gur(H, W, 900, t)*.5+gur(H, W, 260, t+1)*.35+gur(H, W, 60, t+2)*.12; a = np.ones((H, W, 3), np.float32)*np.array(ton, np.float32); a *= (1+.010*b)[..., None]*np.array([1, 1, 1], np.float32); a[..., 2] *= 1-.012*b
    y, x = np.mgrid[0:H, 0:W].astype(np.float32); k = np.minimum(np.minimum(x, W-x), np.minimum(y, H-y))+gur(H, W, 220, t+3)*40; s = np.exp(-np.clip(k, 0, None)/130.)[..., None]; a *= 1-s*np.array([.05, .10, .19], np.float32)          # kenar sararması
    lif = gur(H, W, 7, t+4)*np.clip(gur(H, W, 40, t+5), 0, 9); a *= (1-.010*np.clip(lif, 0, 3))[..., None]
    r = np.random.default_rng(t)
    for _ in range(46):                                                                                       # tek tük pas lekesi, çoğu kenarda
        cx, cy, q = r.uniform(0, W), r.choice([r.uniform(0, H*.12), r.uniform(H*.88, H), r.uniform(0, H)]), r.uniform(2, 9); x0, x1, y0, y1 = int(max(0, cx-40)), int(min(W, cx+40)), int(max(0, cy-40)), int(min(H, cy+40))
        if x1 > x0 and y1 > y0: d = np.hypot(x[y0:y1, x0:x1]-cx, y[y0:y1, x0:x1]-cy); a[y0:y1, x0:x1] *= 1-(np.exp(-(d/q)**2)*r.uniform(.05, .22))[..., None]*np.array([.4, .8, 1.3], np.float32)
    return a
def sayfalar(ad="masa-sol", gw=1330, y0=250, t=21):
    W, H = 1860, 2620; a = kagit(H, W, t); g = Image.open("/mnt/project-files/academy-donusum/kaynak/KAMPUS/gravur.png"); gh = round(gw*g.height/g.width); g = g.resize((gw, gh), Image.LANCZOS); al = np.asarray(g, np.float32)[..., 3]/255
    yy, xx = np.mgrid[0:gh, 0:gw].astype(np.float32); e = np.minimum(np.minimum(xx/gw, 1-xx/gw)*2.6, (1-yy/gh)*3.4)+.10*gur(gh, gw, 90, 5)+.05*gur(gh, gw, 24, 6); al *= np.clip((e-.10)/.30, 0, 1)**1.2*(.90+.06*gur(gh, gw, 5, 7))
    x0 = (W-gw)//2-10; mur = np.zeros((H, W), np.float32); mur[y0:y0+gh, x0:x0+gw] = np.clip(al, 0, 1)
    a = a*(1-mur[..., None]*.93)+np.array([58, 30, 24], np.float32)*mur[..., None]*.93; Image.fromarray(a.clip(0, 255).astype(np.uint8)).save(C+ad+".png")
    h = np.full((H, W), 200, np.float32); m = 70; h[y0-m:y0+gh+m, x0-m:x0+gw+m] = 150; h = nd.gaussian_filter(h, 4)+mur*26; Image.fromarray(h.clip(0, 255).astype(np.uint8)).save(C+ad+"-h.png")      # klişe izi
    Image.fromarray(kagit(H, W, 44).clip(0, 255).astype(np.uint8)).save(C+"masa-sag.png")
def kadran():
    S = 4096; im = Image.new("RGB", (S, S), (240, 233, 217)); q = ImageDraw.Draw(im); c = S/2; k = (26, 18, 18); R = S*.49
    p = lambda a, r: (c+r*math.sin(a), c-r*math.cos(a))
    for r, w in ((.955, 9), (.905, 9)): q.ellipse((c-R*r, c-R*r, c+R*r, c+R*r), outline=k, width=w)
    for i in range(60): a = i*math.pi/30; q.line((*p(a, R*.905), *p(a, R*.955)), fill=k, width=30 if i % 5 == 0 else 9)
    f = ImageFont.truetype(F+"eb-garamond-latin-500-normal.ttf", 560)
    for i, t in enumerate("XII I II III IIII V VI VII VIII IX X XI".split()):
        if t == "VI": continue
        l = Image.new("L", (1500, 700), 0); ImageDraw.Draw(l).text((750, 350), t, font=f, fill=255, anchor="mm", stroke_width=5); l = l.resize((int(1500*.62), 700)); a = i*30; l = l.rotate(-a, expand=True, resample=Image.BICUBIC); x, y = p(math.radians(a), R*.725); im.paste(Image.new("RGB", l.size, k), (int(x-l.width/2), int(y-l.height/2)), l)
    sx, sy, sr = c, c+R*.50, R*.235; q.ellipse((sx-sr*1.06, sy-sr*1.06, sx+sr*1.06, sy+sr*1.06), fill=(233, 225, 207)); q.ellipse((sx-sr, sy-sr, sx+sr, sy+sr), outline=k, width=7)
    for i in range(60): a = i*math.pi/30; u = sr*(.80 if i % 15 == 0 else .88 if i % 5 == 0 else .94); q.line((sx+u*math.sin(a), sy-u*math.cos(a), sx+sr*math.sin(a), sy-sr*math.cos(a)), fill=k, width=12 if i % 5 == 0 else 6)
    f2 = ImageFont.truetype(F+"eb-garamond-latin-500-normal.ttf", 120)
    for t, a in (("60", 0), ("15", 90), ("30", 180), ("45", 270)): b = math.radians(a); q.text((sx+sr*.62*math.sin(b), sy-sr*.62*math.cos(b)), t, font=f2, fill=k, anchor="mm")
    im = im.resize((2048, 2048), Image.LANCZOS); a = np.asarray(im, np.float32); a *= (1+.006*gur(2048, 2048, 300, 3))[..., None]
    kr = np.abs(gur(2048, 2048, 500, 8)+.5*gur(2048, 2048, 120, 9)-.9); a *= (1-.10*np.exp(-(kr/.006)**2)*(gur(2048, 2048, 700, 10) > .7))[..., None]                                    # minede saç teli çatlak
    Image.fromarray(a.clip(0, 255).astype(np.uint8)).save(C+"kadran.png")
def yaprak(ad, t, renk):
    """Kayın/gürgen yaprağı: orta damar, eğri yan damarlar, dişli kenar, kuruyan renkler"""
    W, H = 2048, 1536; y, x = np.mgrid[0:H, 0:W].astype(np.float32); u = x/W; v = (y/H-.5)*2; n = gur(H, W, 700, t)*.018; v = v+n; av = np.abs(v)
    g = .80*np.sin(np.pi*np.clip(u*.97+.015, 0, 1)**.80)**.78*np.clip((1-u)/.10, 0, 1)**.35*np.clip((u-.010)/.16, 0, 1)**.55; g = np.nan_to_num(g); SR = .072; q = u-.46*av-.10*av*av+.006*gur(H, W, 260, t+1); f = (q/SR) % 1
    ds = np.clip((u-.12)/.3, 0, 1); dis = g*(1-.050*ds*(1-f)**1.4)-.008*ds*(np.sin(q/SR*2*np.pi*3) > .2); mask = nd.gaussian_filter((av < dis).astype(np.float32), 1.0); mask *= (u > .012)
    od = np.abs(v)/(.020*(1-.80*u)+.003); orta = np.exp(-od**2); yd = np.minimum(f, 1-f)*SR; yan = np.exp(-(yd/(.0042*(1-.72*av/np.maximum(g, .05))+.0007))**2)*np.clip(1-av/np.maximum(g, .02)*.92, 0, 1)**.35
    te = ((av*17+gur(H, W, 90, t+2)*.55+u*3) % 1); ince = np.exp(-(np.minimum(te, 1-te)/.055)**2)*.5; gz = gur(H, W, 16, t+3); ag = np.exp(-(np.abs(gz)/.12)**2)*.30; damar = np.clip(np.maximum(orta, yan)+.45*ince*(1-yan)+.3*ag, 0, 1)
    c0, c1, c2 = [np.array(k, np.float32) for k in renk]; ken = np.clip(1-(dis-av)/.20, 0, 1)+.30*gur(H, W, 300, t+4); b = np.clip(.45+.30*gur(H, W, 420, t+5)+.14*gur(H, W, 110, t+6), 0, 1)[..., None]
    a = c0*(1-b)+c1*b; kk = np.clip(ken-.35, 0, 1)[..., None]*.75; a = a*(1-kk)+c2*kk; sd = np.array([196, 142, 78], np.float32); m = np.clip(np.maximum(orta, yan*.62), 0, 1)[..., None]*.62; a = a*(1-m)+sd*m; a *= (1-.13*ince-.16*ag+.05*gur(H, W, 9, t+7))[..., None]
    lk = np.clip((gur(H, W, 46, t+8)-2.25)/.5, 0, 1)[..., None]; a = a*(1-.65*lk)+np.array([42, 20, 12], np.float32)*.65*lk
    Image.fromarray(np.dstack([a.clip(0, 255), mask*255]).astype(np.uint8), "RGBA").save(C+ad+"-r.png"); h = .45+.42*np.maximum(orta, yan*.8)+.14*ince-.16*np.cos((f-.5)*2*np.pi)*.8+.05*gur(H, W, 30, t+9); Image.fromarray((h.clip(0, 1)*65535).astype(np.uint16)).save(C+ad+"-h.png")
if __name__ == "__main__":
    (sayfalar(), sayfalar("masa-sagdar", 1090, 170, 44), sys.exit()) if "s" in sys.argv else 0; kadran(); yaprak("yap1", 31, ((98, 26, 24), (136, 58, 32), (62, 28, 20))); yaprak("yap2", 57, ((140, 84, 40), (172, 116, 58), (86, 48, 28))); yaprak("yap3", 83, ((80, 20, 24), (112, 36, 32), (50, 22, 18)))
