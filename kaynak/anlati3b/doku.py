"""Anlatı sahnesinin dokuları: KAROLIVIA sitesinin gerçek ekranından parçalar, yazısız zemin, çizilen plan, telefon ekranları.
Girdi: img/v3/karolivia-pc.webp (gerçek ekran görüntüsü). Kullanım: python3 doku.py <depo> <çıktı klasörü>"""
import sys, os, math, random
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from fontTools.ttLib import TTFont
DEPO, C = sys.argv[1], sys.argv[2]
INTER = "/usr/share/fonts/opentype/inter/Inter-%s.otf"
random.seed(4); os.makedirs(C, exist_ok=True)

# ---- yazı tipleri: EB Garamond woff2 -> ttf (latin + Türkçe alt küme)
def ttf(ad):
    y = f"{C}/{ad}.ttf"
    if not os.path.exists(y): f = TTFont(f"{DEPO}/font/{ad}.woff2"); f.flavor = None; f.save(y)
    return y
IT = (ttf("eb-garamond-latin-400-italic"), ttf("eb-garamond-tr-400-italic"))
def karisik(d, xy, metin, boy, renk, cift=IT):
    a, b = (ImageFont.truetype(p, boy) for p in cift); x, y = xy
    for h in metin:
        f = b if h in "ğĞşŞİ" else a
        d.text((x, y), h, font=f, fill=renk, anchor="ls"); x += f.getlength(h)
    return x

# ---- sayfa parçaları
ekran = Image.open(f"{DEPO}/img/v3/karolivia-pc.webp").convert("RGB"); W, H = ekran.size
PARCA = {  # ad: (sol, üst, sağ, alt, köşe)
 "menu": (40, 13, 1499, 98, 22), "yer": (84, 378, 300, 414, 4), "ad": (84, 432, 790, 548, 6), "soz": (84, 556, 800, 678, 6),
 "metin": (84, 690, 660, 772, 6), "kesfet": (97, 793, 365, 853, 30), "siparis": (380, 793, 572, 853, 30),
 "foto": (944, 141, 1368, 847, 20), "boy": (996, 870, 1318, 1024, 4)}
a = np.array(ekran); 
def buyut(im, k=2): return im.resize((im.width*k, im.height*k), Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.6, 60, 2))
for ad, (x0, y0, x1, y1, r) in PARCA.items(): buyut(ekran.crop((x0, y0, x1, y1))).save(f"{C}/p-{ad}.png")
# yazısız zemin: parçaların altını çevresinden doldur (parçalar yerine oturunca tamamı örtülür)
m = np.zeros((H, W), np.uint8)
for ad, (x0, y0, x1, y1, r) in PARCA.items(): m[max(0, y0-3):y1+3, max(0, x0-3):x1+3] = 255
k = cv2.resize(a, (W//4, H//4), interpolation=cv2.INTER_AREA); mk = (cv2.resize(m, (W//4, H//4)) > 0).astype(np.uint8)*255
d = cv2.inpaint(k, mk, 9, cv2.INPAINT_TELEA); d = cv2.GaussianBlur(d, (0, 0), 5); d = cv2.resize(d, (W, H), interpolation=cv2.INTER_CUBIC).astype(np.float32)
d += cv2.GaussianBlur(np.random.default_rng(1).normal(0, 5, (H, W, 1)).astype(np.float32), (0, 0), 1.1)[..., None]
y = cv2.GaussianBlur(m, (0, 0), 3).astype(np.float32)[..., None]/255
zemin = Image.fromarray(np.clip(a*(1-y)+d*y, 0, 255).astype(np.uint8)); buyut(zemin).save(f"{C}/zemin.png"); buyut(ekran).save(f"{C}/tam.png")

# ---- plan: metre -> piksel. Sayfa 0,36 x 0,24 m, ortası (0,0)
PX = 7000; X0, X1, Y0, Y1 = -.36, .24, -.24, .16     # doku alanı (m)
S = PX/(X1-X0); PY = int((Y1-Y0)*S)
ink = Image.new("L", (PX, PY), 0); zam = Image.new("I;16", (PX, PY), 65535); di = ImageDraw.Draw(ink); dz = ImageDraw.Draw(zam)
def P(x, y): return ((x-X0)*S, (Y1-y)*S)
SG, SY = .36, .24
def sp(px, py): return (-SG/2+px/W*SG, SY/2-py/H*SY)   # ekran pikseli -> metre
def hat(nk, t0, t1, kal=.00055, titre=.00012):
    """nk noktalarını t0..t1 arasında çizilen tek hat yapar (el titremesiyle)."""
    uz = [0]
    for (x, y), (u, v) in zip(nk, nk[1:]): uz.append(uz[-1]+math.hypot(u-x, v-y))
    if uz[-1] == 0: return
    n = max(2, int(uz[-1]/.0012)); f1, f2 = random.random()*9, random.random()*9; q = []; j = 0
    for i in range(n+1):
        s = uz[-1]*i/n
        while j < len(uz)-2 and s > uz[j+1]: j += 1
        o = (s-uz[j])/max(1e-9, uz[j+1]-uz[j]); x = nk[j][0]+(nk[j+1][0]-nk[j][0])*o; y = nk[j][1]+(nk[j+1][1]-nk[j][1])*o
        q.append((x+titre*math.sin(s*190+f1), y+titre*math.sin(s*160+f2)))
    for i in range(n):
        t = t0+(t1-t0)*i/n; k = kal*1.8*(1+.18*math.sin(i*.21+f1)); a, b = P(*q[i]), P(*q[i+1]); w = max(1, k*S)
        dz.line([a, b], fill=int(t*65000), width=int(w+10)); dz.ellipse([b[0]-w/2-5, b[1]-w/2-5, b[0]+w/2+5, b[1]+w/2+5], fill=int(t*65000))
        di.line([a, b], fill=255, width=int(round(w))); di.ellipse([b[0]-w/2, b[1]-w/2, b[0]+w/2, b[1]+w/2], fill=255)
def egri(p, n=160):
    o = []
    for i in range(n+1):
        t = i/n; o.append(tuple((1-t)**3*p[0][k]+3*(1-t)**2*t*p[1][k]+3*(1-t)*t*t*p[2][k]+t**3*p[3][k] for k in (0, 1)))
    return o
def dik(x0, y0, x1, y1, t0, t1, kal=.0005, tas=.004):
    a, b, c, d = sp(x0, y0), sp(x1, y0), sp(x1, y1), sp(x0, y1); dt = (t1-t0)/4
    hat([(a[0]-tas, a[1]), (b[0]+tas, b[1])], t0, t0+dt, kal); hat([(b[0], b[1]+tas), (c[0], c[1]-tas)], t0+dt, t0+2*dt, kal)
    hat([(c[0]+tas, c[1]), (d[0]-tas, d[1])], t0+2*dt, t0+3*dt, kal); hat([(d[0], d[1]-tas), (a[0], a[1]+tas)], t0+3*dt, t1, kal)
def etiket(x, y, metin, boy, t0, t1, bosluk=False):
    px, py = P(x, y); b = int(boy*1.3*S); g = Image.new("L", (int(b*len(metin)*.7)+40, b*2), 0); w = int(karisik(ImageDraw.Draw(g), (6, int(b*1.3)), metin, b, 255))
    if bosluk: di.rectangle([px-b*.3, py-b*.9, px+w+b*.2, py+b*.45], fill=0)
    ink.paste(255, (int(px), int(py-b*1.3)), g)
    for i in range(24): dz.rectangle([px+w*i/24-1, py-b*1.3, px+w*(i+1)/24+6, py+b*.7], fill=int((t0+(t1-t0)*i/24)*65000))
# mesajdan çıkan hat: telefonun sağından masaya, bir düğümle planın sol üst köşesine
hat(egri([(-.146, -.222), (-.150, -.165), (-.262, -.190), (-.268, -.075)])+egri([(-.268, -.075), (-.272, .010), (-.300, .062), (-.262, .064)])+egri([(-.262, .064), (-.228, .064), (-.240, .020), (-.262, .036)])+egri([(-.262, .036), (-.286, .054), (-.262, SY/2), (-SG/2, SY/2)]), 0, .24, .0016, .00006)
dik(0, 0, W, H, .24, .44, .0009, .008)
dik(*PARCA["menu"][:4], .44, .52); dik(*PARCA["foto"][:4], .52, .62)
fx0, fy0, fx1, fy1 = PARCA["foto"][:4]; hat([sp(fx0, fy0), sp(fx1, fy1)], .62, .65, .0003); hat([sp(fx1, fy0), sp(fx0, fy1)], .65, .68, .0003)
for i, (y0, x1) in enumerate(((455, 770), (500, 740), (585, 780), (640, 340), (712, 632), (748, 420))): hat([sp(97, y0), sp(x1, y0)], .60+i*.03, .63+i*.03, .0011 if i < 2 else .0006)
dik(*PARCA["kesfet"][:4], .78, .83); dik(*PARCA["siparis"][:4], .83, .88)
for i, x in enumerate((1012, 1112, 1212)): dik(x, 933, x+88, 1020, .84+i*.03, .87+i*.03, .0004, .002)
# ölçü çizgileri
olc = .0003
hat([(-SG/2, SY/2+.016), (SG/2, SY/2+.016)], .86, .92, olc); hat([(SG/2+.016, SY/2), (SG/2+.016, -SY/2)], .90, .96, olc)
for x in (-SG/2, SG/2): hat([(x-.003, SY/2+.013), (x+.003, SY/2+.019)], .92, .93, .0005); hat([(x, SY/2+.006), (x, SY/2+.021)], .92, .93, olc)
for y in (-SY/2, SY/2): hat([(SG/2+.013, y-.003), (SG/2+.019, y+.003)], .95, .96, .0005); hat([(SG/2+.006, y), (SG/2+.021, y)], .95, .96, olc)
etiket(-.150, .1035, "menü", .0085, .50, .53); etiket(sp(1068, 520)[0], sp(0, 520)[1]+.004, "fotoğraf", .0100, .66, .70, True); etiket(sp(97, 395)[0], sp(0, 420)[1], "başlık", .0100, .68, .72)
etiket(sp(616, 840)[0], sp(0, 840)[1], "sipariş düğmesi", .0080, .88, .93); etiket(sp(1012, 912)[0], sp(0, 912)[1], "ürünler", .0085, .92, .95)
ink.save(f"{C}/plan-ink.png"); zam.save(f"{C}/plan-zaman.png")

# ---- telefon ekranları (genel bir mesaj düzeni; gerçek bir uygulamanın kopyası değil)
def telefon(yol, koyu, ust, alt, balonlar, buyuk=False):
    w, h = 1280, 2620; z = (34, 14, 15) if koyu else (248, 244, 236); im = Image.new("RGB", (w, h), z); d = ImageDraw.Draw(im)
    yaz = (250, 240, 226) if koyu else (41, 35, 33); sol = (176, 150, 138) if koyu else (107, 95, 88)
    f = lambda k, b: ImageFont.truetype(INTER % k, b)
    d.text((130, 96), "9.41" if not koyu else "23.48", font=f("SemiBold", 54), fill=yaz, anchor="lm")
    d.rounded_rectangle([1050, 74, 1140, 116], 12, outline=yaz, width=5); d.rounded_rectangle([1059, 83, 1120, 107], 5, fill=yaz)
    d.ellipse([90, 230, 230, 370], fill=(101, 13, 32) if not koyu else (74, 92, 46)); d.text((160, 300), ust[0], font=f("Medium", 76), fill=(255, 253, 248), anchor="mm")
    d.text((270, 272), ust, font=f("SemiBold", 62), fill=yaz, anchor="lm"); d.text((270, 340), alt, font=f("Regular", 44), fill=sol, anchor="lm")
    d.line([0, 430, w, 430], fill=(70, 38, 38) if koyu else (226, 216, 200), width=3); y = 540
    for benden, satir in balonlar:
        k_ = 1.95 if buyuk else 1; ff = f("Medium" if buyuk else "Regular", round(72*k_)); bw = min(w-140, max(ff.getlength(s) for s in satir)+110*k_); bh = round((100*len(satir)+84)*k_); x = w-70-bw if benden else 70
        d.rounded_rectangle([x, y, x+bw, y+bh], 58, fill=((243, 227, 198) if buyuk else (101, 13, 32) if benden else ((62, 34, 33) if koyu else (255, 255, 255))))
        for i, s in enumerate(satir): d.text((x+55*k_, y+round((92+100*i)*k_)), s, font=ff, fill=(58, 9, 19) if buyuk else (255, 250, 243) if benden or koyu else yaz, anchor="lm")
        y += bh+44
    d.rounded_rectangle([70, 2400, w-70, 2520], 60, outline=(96, 60, 58) if koyu else (214, 202, 184), width=4); d.text((130, 2460), "Mesaj yazın", font=f("Regular", 54), fill=sol, anchor="lm")
    im.save(yol)
telefon(f"{C}/tel-1.png", False, "VİTRUDİO", "web tasarım", [(True, ["Merhaba, zeytinyağı", "satıyoruz ama sitemiz", "yok."]), (True, ["Elimizde birkaç", "fotoğraf var, olur mu?"]), (False, ["Olur. Fotoğrafları", "gönderin, önce", "planını çizelim."])])
telefon(f"{C}/tel-2.png", True, "Yeni müşteri", "KAROLIVIA sitesinden", [(False, ["5 litrelikten", "iki tane", "alabilir miyim?"])], True)
Image.new("RGB", (1280, 2620), (16, 7, 7)).save(f"{C}/tel-0.png")
