"""Kitaplığın çekmecesi açılırken: raf.py'deki çekmecenin aynısı önden başlar, çekmece çekilir, kamera içine bakar, dört fiş yükselir.
cekmece.py KLASOR ILK SON KARE EN ORNEK -> KLASOR/00.png.. ve yer.json (etiketin ve dört fişin köşeleri, kare kare, görselin yüzdesi)"""
import sys, os, json; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oda import *
KL, ILK, SON, KARE, EN, ORN = sys.argv[1], *map(int, sys.argv[2:7]); os.makedirs(KL, exist_ok=True); BOY = round(EN / 1.1); S = basla(EN, BOY, ORN, ("#3A1A20", .22), .35); R = random.Random(4)
Z0, gen = .175, 1.316 / 8; P = pirinc("#C9AA74"); W = ceviz(.85, "x"); WI = ceviz(1.2, "x")
G = Orgu("govde"); G.kutu(-1.4, 1.4, -.02, .34, Z0 - .026, Z0, ceviz(1.0, "x"), .003); G.boru([(-1.4, -.026, Z0 - .013), (0, -.026, Z0 - .013), (1.4, -.026, Z0 - .013)], .0065, ceviz(1.0, "x")); G.kutu(-1.4, 1.4, -.018, .34, -.09, .012, ceviz(.8, "x"), .003)
G.kutu(-1.4, 1.4, .33, .35, 0, .8, ceviz(.55, "z"))
for i in range(-4, 5): x = (i + .5) * gen; G.kutu(x - .0045, x + .0045, -.004, .34, .010, Z0 - .028, ceviz(.7, "z"))
G.nesne(False)
def on(o, mx, pul=True):                                                       # raf.py'deki ön yüzün aynısı
    a, b = mx - gen / 2, mx + gen / 2; z0, z1 = .016, Z0 - .034; o.kutu(a + .004, b - .004, -.012, .004, z0, z1, W, .0025); o.kutu(a + .013, b - .013, -.0165, -.010, z0 + .009, z1 - .009, ceviz(.92, "x"), .002); e, y0 = .052, z0 + .060; o.kutu(mx - e, mx + e, -.0178, -.0162, y0, y0 + .038, kagit())
    cerceve(o, mx - e - .004, mx + e + .004, y0 - .004, y0 + .042, .005, -.0204, -.0155, P)
    topuz(o, P, mx, -.0165, z0 + .032)
Y = Orgu("yanlar")
for i in (-3, -2, -1, 1, 2, 3): on(Y, i * gen)
Y.nesne(False)
D = Orgu("cekmece"); on(D, 0); a, b, z0, z1, d = -gen / 2 + .006, gen / 2 - .006, .018, Z0 - .044, .30
D.kutu(a, a + .006, 0, d, z0, z1, WI, .001); D.kutu(b - .006, b, 0, d, z0, z1, WI, .001); D.kutu(a, b, d - .006, d, z0, z1, WI, .001); D.kutu(a, b, 0, d, z0, z0 + .004, WI)
cek = D.nesne(False)
@malz("fis")
def fismal(n, c):
    p = n.konum(); a = n.gurultu(30, 6, .65, p); b = n.gurultu(900, 3, .6, p); n.renk(n.kar(n.ara(a, .42, .74, 0, .55), hx(c), hx(c, .62))); n.koy(Roughness=.88, Normal=n.kabart(b, .22, .00015), Subsurface_Weight=.08, Subsurface_Radius=(.002, .0014, .001))
def kart(o, q, e, m, kd=.0032, bom=.0008, eg=0.0, t=.0005):
    """q: alt sol, alt sağ, üst sağ, üst sol"""
    u = q[1] - q[0]; v = q[3] - q[0]; W_, H_ = u.length, v.length; nn = 44; f = R.uniform(0, 6)
    def nok(i, j, arka): a = .5 - .5 * math.cos(PI * i / nn) if nn < 99 else i / nn; x = a * W_; ust = H_ - (kd - math.sqrt(max(0, kd ** 2 - max(0, kd - min(x, W_ - x)) ** 2))) + .00016 * math.sin(a * 23 + f) - .00012 * math.sin(a * 51 + 2 * f); r = min(1, j / 6); return q[0] + u * a + v * (ust / H_ * r) + V((0, bom * math.sin(PI * a) * r + eg * r * r * (a - .5) + (t if arka else 0), 0))
    F_ = [[nok(i, j, 0) for j in range(7)] for i in range(nn + 1)]; A_ = [[nok(i, j, 1) for j in range(7)] for i in range(nn + 1)]; o.izgara(F_, m); o.izgara([r[::-1] for r in A_], m); o.izgara([[F_[i][6], A_[i][6]] for i in range(nn + 1)], m); [o.izgara([[F_[i][j], A_[i][j]] for j in range(7)], m) for i in (0, nn)]
K = Orgu("fisler"); kr = [fismal(c) for c in ("#E6D8B8", "#DCC9A0", "#D2BB8E", "#EADFC4", "#DFC7A6")]; y = .012; w = (b - a) / 2 - .009
FIS = []; sira = 0
while y < d - .02:
    if any(abs(y - q) < .004 for q in (.040, .078, .116, .154)): y += .006; continue
    h = R.uniform(.072, .079); eg = R.uniform(.10, .16); t = .0006; x = R.uniform(-.0012, .0012)
    P0 = [(x - w, y, z0 + .005), (x + w, y, z0 + .005), (x + w, y + h * eg, z0 + .005 + h), (x - w, y + h * eg, z0 + .005 + h)]; m = R.choice(kr); kart(K, [V(p) for p in P0], None, m, R.uniform(.002, .004), R.uniform(-.0004, .0011), R.uniform(-.002, .002))
    if R.random() < .16: tx = R.choice((-.045, -.015, .015, .045)); q = V((x + tx, y + h * eg, z0 + .005 + h)); K.kutu(q.x - .011, q.x + .011, q.y - .0003, q.y + .0009, q.z - .001, q.z + .010, m)
    y += R.uniform(.0022, .0042)
fis = K.nesne(False); fis.parent = cek
kg = fismal("#EFE4CB"); ON = []
for j, yy in enumerate((.040, .078, .116, .154)):                               # okunan dört fiş
    F = Orgu(f"fis{j}"); h, eg = .092, .10; w2 = w - .001; q = [V((-w2, 0, 0)), V((w2, 0, 0)), V((w2, h * eg, h)), V((-w2, h * eg, h))]; e = V((0, .0011, 0)); kart(F, q, e, kg, .0030, .0003, 0, .0007)
    cz = duz("#7A2230", .7); zc = h - .024; F.izgara([[V((-w2 + .004, zc * eg - .0002, zc)), V((w2 - .004, zc * eg - .0002, zc))], [V((-w2 + .004, (zc + .0006) * eg - .0003, zc + .0006)), V((w2 - .004, (zc + .0006) * eg - .0003, zc + .0006))]], cz, False)
    o = F.nesne(False); o.parent = cek; o.location = (0, yy, z0 + .005); ON.append((o, w2, h, eg))
isik("lamba", (-.42, -.95, 1.0), (-.15, .05, .27), .28, 24, "#FFDDB8"); isik("sag", (.95, -1.2, .9), (.35, .1, .3), .35, 13, "#FFDABC"); isik("dolgu", (0, -2.6, .1), (0, 0, .3), 1.8, 3.4, "#E8A79A"); ic = isik("ic", (.10, -.42, .62), (0, -.12, .08), .22, .01, "#FFD9A8")
c = kamera((0, -6.2, .1), (0, 0, .1), 50, EN); yum = lambda u: u * u * (3 - 2 * u); kis = lambda x: min(1, max(0, x)); J = []
def kur(t):
    u = yum(kis(t / .78)); p = yum(kis((t - .10) / .62)); cek.location.y = -.205 * p; tx = V((0, -.015 - .115 * u, .0915 - .004 * u)); A = math.radians(47) * u; ds = math.exp(math.log(6.2) * (1 - u) + math.log(.92) * u); gw = .30 + .012 * u
    c.location = tx + V((0, -math.cos(A) * ds, math.sin(A) * ds)); c.rotation_euler = (tx - c.location).to_track_quat("-Z", "Y").to_euler(); c.data.lens = 36 * ds / gw; c.data.clip_start = .05; ic.data.energy = .01 + 2.6 * u
    for j, (o, w2, h, eg) in enumerate(ON): r = yum(kis((t - .62 - .05 * (3 - j)) / .24)); o.location.z = z0 + .005 - .016 + .038 * r + .010 * j * r
    bpy.context.view_layer.update(); e, y0 = .052, .076; k = [izdus((x, -.0178 + cek.location.y, z)) for x, z in ((-e, y0 + .038), (e, y0 + .038), (e, y0), (-e, y0))]
    return [k] + [[izdus(o.matrix_world @ V((x, (h - dz) * eg - .0004, h - dz))) for x, dz in ((-w2 + .004, .002), (w2 - .004, .002), (w2 - .004, .023), (-w2 + .004, .023))] for o, w2, h, eg in ON]
for i in range(KARE): J.append(kur(i / (KARE - 1)))
json.dump({"oran": EN / BOY, "gen": .30, "kare": J}, open(f"{KL}/yer.json", "w"))
for i in range(ILK, SON):
    kur(i / (KARE - 1)); ciz(f"{KL}/{i:02d}.png")
