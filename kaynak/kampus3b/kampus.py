"""VİTRUDİO Academy kampüsü: yerleşim, ışık, kamera, render.
Kullanım: ~/bpy/ortam/bin/python kampus.py CIKTI [--boy 1254x706] [--ornek 48] [--kamera ana|ust|yakin|...] [--kil] [--glb] [--blend]
"""
import sys, os, math, random, json, argparse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy
from mathutils import Vector as V
import malzeme, bitki_gercek as bitki
from orgu import Orgu, TAU
import yapilar as Y

A = argparse.ArgumentParser(); A.add_argument("cikti"); A.add_argument("--boy", default="1254x706"); A.add_argument("--ornek", type=int, default=48)
A.add_argument("--kamera", default="ana"); A.add_argument("--kil", action="store_true"); A.add_argument("--glb", action="store_true"); A.add_argument("--blend", action="store_true"); A.add_argument("--sis", action="store_true"); A = A.parse_args()

bpy.ops.wm.read_factory_settings(use_empty=True)
S = bpy.context.scene; S.world = S.world or bpy.data.worlds.new("Dunya")
malzeme.kur(); R = random.Random(7)
def kol(ad): c = bpy.data.collections.new(ad); S.collection.children.link(c); return c
BINA, PEYZAJ, BITKI, ISIK = kol("Binalar"), kol("Peyzaj"), kol("Bitkiler"), kol("Isiklar")

# ---------------------------------------------------------------- binalar
KL = [(5.0, 1.5, 3.1, 1.1, True), (4.3, 1.4, 2.6, .9, False)]                   # klasik iki kat
KU = [(9.6, 2.3, 7.4, .9, True)]                                                # yüksek kemerli salon
K3 = [(4.2, 1.35, 2.4, 1.0, False), (3.8, 1.35, 2.3, .8, False)]
yer = {}
def koy(o, x, y, a):
    ob = o.nesne(BINA) if isinstance(o, Orgu) else o
    ob.location = (x, y, 0); ob.rotation_euler.z = math.radians(a); yer[ob.name] = (x, y, a); return ob
koy(Y.ana_bina(), 0, 0, 0)
W = 17                                                                          # kanatların öne açılma açısı
def kanat(s, d, a=0): t = math.radians(W); return (s * d * math.cos(t), -d * math.sin(t) + 1, -s * W + a)
koy(Y.bina("bati_kanat", 30, 13, K3, 11, cy=2.6, merdiven=0), *kanat(-1, 27.5))
koy(Y.bina("dogu_kanat", 30, 13, K3, 12, cy=2.6, merdiven=0), *kanat(1, 27.5))
koy(Y.bina("deney_merkezi", 25, 23, KU, 13, bay=4.1, cy=3.4, merdiven=12, isiklik=(12, 6, 1.9)), *(lambda x, y, a: (x + 1.5, y - 3, a))(*kanat(-1, 55)))
koy(Y.bina("arac_kutuphanesi", 42, 18, KL, 14, cy=3.8, merdiven=7, alinlik=13, isiklik=(11, 4.5, 1.6)), *(lambda x, y, a: (x, y - 1, a))(*kanat(1, 62)))
koy(Y.bina("arka_bina_bati", 26, 14, KL, 15, cy=3.2), -36, 45, 10)
koy(Y.bina("arka_bina_dogu", 34, 14, KL, 16, cy=3.4, alinlik=12), 58, 44, -10)
koy(Y.sera(), -65, -41, 50)
koy(Y.bina("arastirma_evi", 25, 16, KL[:1] + [(3.6, 1.3, 2.0, .8, False)], 17, cy=4.2, merdiven=5, parapet=False), -38, -66, 24)
koy(Y.bina("dergi_evi", 24, 18, KL, 18, cy=4.4, merdiven=6, parapet=False), 61, -51, -28)
koy(Y.bina("dergi_eki", 13, 13, K3[:1] + [(2.4, 1.2, 1.4, .5, False)], 19, cy=2.6), 45.5, -58.5, -28)

# ---------------------------------------------------------------- peyzaj
def duz(ad, polys, mat, z):
    o = Orgu(ad)
    for p in polys: o.yuz([(x, y, z) for x, y in p], mat, (0, 0, 1))
    return o.nesne(PEYZAJ)
def serit(yol, en):
    """Yumuşak yol: noktalardan geçen eğri boyunca dörtgenler."""
    P = [V(p) for p in yol]; q = []
    for i in range(len(P) - 1):
        a, b, c, d = P[max(0, i - 1)], P[i], P[i + 1], P[min(len(P) - 1, i + 2)]
        for k in range(10): t = k / 10; q.append(.5 * ((2 * b) + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    q.append(P[-1]); sol, sag = [], []
    for i, p in enumerate(q): d = (q[min(len(q) - 1, i + 1)] - q[max(0, i - 1)]).normalized(); n = V((-d.y, d.x)); sol.append(p + n * en / 2); sag.append(p - n * en / 2)
    return sol, sag
def halka(cx, cy, r0, r1, n=72, a0=0, a1=360):
    k = lambda r, i: (cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), cy + r * math.sin(math.radians(a0 + (a1 - a0) * i / n)))
    return [[k(r0, i), k(r1, i), k(r1, i + 1), k(r0, i + 1)] if r0 else [(cx, cy), k(r1, i), k(r1, i + 1)] for i in range(n)]
zm = Orgu("zemin"); zm.donel([(135, 0), (0, 0.0)], "cim", 96, yum=False); zm.nesne(PEYZAJ)
MX, MY, MR = 0, -43, 14                                                         # çeşme meydanı
duz("meydan", halka(MX, MY, 0, MR), "doseme", .06)
o = Orgu("meydan_halkalar")
for r0, r1 in ((5.6, 6.5), (9.4, 9.9), (13.3, 14)): 
    for p in halka(MX, MY, r0, r1): o.yuz([(x, y, .075) for x, y in p], "doseme_acik", (0, 0, 1))
for i in range(16):
    a = TAU * i / 16; c, s = math.cos(a), math.sin(a); o.yuz([(MX + c * r - s * k, MY + s * r + c * k, .072) for r, k in ((6.5, -.18), (13.3, -.3), (13.3, .3), (6.5, .18))], "doseme_acik", (0, 0, 1))
o.nesne(PEYZAJ)
YOL = [([(0, -20), (0, -31)], 12), ([(-9, -31), (-24, -24), (-42, -30), (-47, -34)], 5), ([(9, -31), (24, -24), (42, -31), (52, -34)], 5),
       ([(-10, -53), (-20, -54), (-32, -50), (-44, -48), (-54, -50)], 4.5), ([(-4, -72), (-20, -80), (-32, -80), (-35.5, -76)], 3.2), ([(10, -53), (22, -56), (33, -60), (40, -70)], 4.5), ([(12, -50), (30, -46), (47, -42), (60, -38)], 4.5),
       ([(0, -56), (-1, -68), (-10, -82), (-34, -104), (-70, -132)], 7), ([(3, -62), (14, -72), (32, -84), (60, -98), (100, -116)], 5),
       ([(-17, -8), (-19, -15), (-10, -23), (0, -25)], 4), ([(17, -8), (19, -15), (10, -23), (0, -25)], 4),
       ([(-50, -34), (-72, -26), (-84, -6), (-74, 18), (-52, 30), (-34, 33)], 4.5), ([(60, -36), (84, -34), (92, -10), (84, 18), (70, 32), (56, 34)], 4.5), ([(-34, 33), (-12, 28), (14, 28), (40, 32), (56, 34)], 4.5)]
yp, bd, CIT = [], Orgu("bordur"), []
for yol, en in YOL:
    so, sa = serit(yol, en); yp.append([[so[i], sa[i], sa[i + 1], so[i + 1]] for i in range(len(so) - 1)])
o = Orgu("yollar")
for j in range(len(YOL)):                                                        # üst üste binen yollar aynı düzlemde titremesin
    for q in yp[j]: o.yuz([(x, y, .02 + .004 * j) for x, y in q], "doseme", (0, 0, 1))
o.nesne(PEYZAJ)
bd = Orgu("bordur")
def bordur(pts, w=.16, h=.13):
    for (a, b), (c, d) in zip(pts, pts[1:]):
        e = V((c - a, d - b)); L = e.length
        if L < .05 or yolda((a + c) / 2, (b + d) / 2, -.12, binasiz=True): continue
        with bd.it(a, b, 0, math.degrees(math.atan2(e.y, e.x))): bd.kutu(0, L, -w / 2, w / 2, 0, h, "tas_acik")
def yolda(x, y, pay=0, binasiz=False):
    p = V((x, y))
    if (p - V((MX, MY))).length < MR + pay or p.length < 20 + pay: return True
    for yol, en in YOL_N:
        if min((p - q).length for q in yol) < en / 2 + pay: return True
    if binasiz: return False
    for ad, (bx, by, a) in yer.items():
        d = p - V((bx, by)); t = math.radians(-a); q = (d.x * math.cos(t) - d.y * math.sin(t), d.x * math.sin(t) + d.y * math.cos(t)); L, D = BOY[ad]
        if abs(q[0]) < L / 2 + pay + .6 and -D / 2 - pay - 2.2 < q[1] < D / 2 + pay + .6: return True
    return False
YOL_N = []
for yol, en in YOL: so, sa = serit(yol, en); YOL_N.append(([(p + q) / 2 for p, q in zip(so, sa)], en))
BOY = {o.name: (max(v.co.x for v in o.data.vertices) - min(v.co.x for v in o.data.vertices), max(v.co.y for v in o.data.vertices) - min(v.co.y for v in o.data.vertices)) for o in BINA.objects}
for yol, en in YOL:
    for k in serit(yol, en + .1): bordur([tuple(p) for p in k])
bordur([(MX + (MR + .05) * math.cos(TAU * i / 96), MY + (MR + .05) * math.sin(TAU * i / 96)) for i in range(97)]); bd.nesne(PEYZAJ)
o = Orgu("banklar")                                                              # insan ölçeği
for i in range(12):
    a = 360 * (i + .5) / 12
    if min(abs((a - t + 180) % 360 - 180) for t in (90, 270, 150, 30, 205, 335)) < 14: continue
    with o.it(MX, MY, .06, a): o.kutu(12.1, 12.55, -.95, .95, .38, .46, "dograma", alt=True); o.kutu(12.52, 12.58, -.95, .95, .5, .9, "dograma"); o.kutu(12.15, 12.5, -.8, -.7, 0, .38, "demir"); o.kutu(12.15, 12.5, .7, .8, 0, .38, "demir")
o.nesne(PEYZAJ)
c = Y.cesme().nesne(PEYZAJ); c.location = (MX, MY, .06)
# çitler: meydanın çevresi ve ana yolların kenarı
CITY, DIKIM = [], []
def cit_ekle(ad, pts):
    par, cur = [], []
    for p in pts:
        if yolda(p[0], p[1], .35): 
            if len(cur) > 2: par.append(cur)
            cur = []
        else: cur.append(p)
    if len(cur) > 2: par.append(cur)
    CITY.extend(par)
    for i, q in enumerate(par): ob = bpy.data.objects.new(f"cit_{ad}_{i}", bitki.cit(f"cit_{ad}_{i}", q, tohum=len(CIT))); BITKI.objects.link(ob); CIT.append(ob)
cit_ekle("meydan", [(MX + 15.6 * math.cos(TAU * i / 90), MY + 15.6 * math.sin(TAU * i / 90)) for i in range(91)])
for j, (yol, en) in enumerate(YOL[1:6]):
    so, sa = serit(yol, en + 2.2)
    for k, s in enumerate((so, sa)): cit_ekle(f"yol{j}{k}", [tuple(p) for p in s])

# ---------------------------------------------------------------- bitkiler
AG = [bitki.agac(f"agac_bordo_{i}", "yaprak_bordo", h, r, tohum=i + 3) for i, (h, r) in enumerate(((12, 5.2), (9.5, 4.6), (14, 5.6), (11, 4.4), (12.5, 6)))]
AS = [bitki.agac("agac_sonbahar", "yaprak_sonbahar", 9.5, 4.2, tohum=19, yapraklar=30000)]
SE = [bitki.selvi(f"selvi_{i}", h, r, tohum=i) for i, (h, r) in enumerate(((13.5, 1.15), (11, 1.0), (12.5, 1.3)))]
CA = [bitki.cali("cali_koyu", "yaprak_koyu", 1.0, tohum=1), bitki.cali("cali_bordo", "yaprak_bordo", .9, tohum=2)]
YER = []
sayac = {}
def dik(me, x, y, o=1.0):
    if me.name.startswith('agac'): YER.append((x, y, 4.8 * o))
    DIKIM.append([me.name, round(x, 2), round(y, 2), round(o, 3)])
    sayac[me.name] = sayac.get(me.name, 0) + 1; ob = bpy.data.objects.new(f"{me.name}.{sayac[me.name]:03d}", me); ob.location = (x, y, 0); ob.rotation_euler.z = R.uniform(0, TAU); ob.scale = (o, o, o * R.uniform(.92, 1.1)); BITKI.objects.link(ob)
dolu = []
def onunde(x, y):                                                                # öndeki binaların kameraya bakan yüzünü ağaç kapatmasın
    for ad in ("cam_galeri", "arastirma_evi", "dergi_evi", "dergi_eki"):
        bx, by, _ = yer[ad]; L, D = BOY[ad]
        if abs(x - bx) < L / 2 + 2 and by - 27 < y < by: return True
    return False
def bos(x, y, d): return all((x - a) ** 2 + (y - b) ** 2 > ((d + e) * .5) ** 2 for a, b, e in dolu)
for x, y in ((-19, -33), (19, -34), (26, -36), (-27, -41), (-16, -66), (13, -64), (-6, -66 - 8), (22, -70), (28, -52), (-22, -34.5)):    # avlu ağaçları
    if not yolda(x, y, 1.2) and bos(x, y, 7): dik(R.choice(AG), x, y, R.uniform(.5, .74)); dolu.append((x, y, 7))
for x, y in ((-21, -20), (21, -20), (-24.5, -19), (24.5, -19), (-33, -21), (33, -21), (-8, -29), (8, -29), (-17, -50), (17, -51), (-15, -57), (16, -58), (5, -62), (-8, -63), (39, -47), (42.5, -46), (36, -66), (33, -68.5), (52, -67), (56, -69),
             (-44, -36), (-41, -37), (-66, -34), (-70, -36), (-46, -60), (-43, -72), (-22, -75), (-50, -64), (44, -34), (48, -35), (74, -34), (78, -35), (86, -26), (-75, -14), (-77, -20), (-73, -7), (-14, 24), (16, 24), (30, 26), (-22, 27), (74, -60), (77, -54)):
    if not yolda(x, y, .5) and bos(x, y, 1.6): dik(R.choice(SE), x, y, R.uniform(.8, 1.15)); dolu.append((x, y, 1.6))
i = 0
while i < 6000:                                                                  # çevre korusu: dışa doğru sıklaşır
    i += 1; a = R.uniform(0, TAU); q = R.uniform(30, 122); x, y = q * math.cos(a) * 1.02, q * math.sin(a) * .93 - 3
    e = math.hypot(x / 90, (y + 2) / (82 if y < 0 else 58))
    if e < .9 and R.random() > .02: continue
    d = R.uniform(6, 8.6)
    if yolda(x, y, 2.4) or not bos(x, y, d) or (onunde(x, y) and R.random() < .93) or (y < -72 and abs(x) < 62 and R.random() < .8) or (y < -58 and yolda(x, y, 5)): continue
    dik(R.choice(AG + AG + AS), x, y, R.uniform(.7, 1.12)); dolu.append((x, y, d))
for i in range(900):                                                             # çalı kümeleri
    x, y = R.uniform(-92, 92), R.uniform(-84, 60)
    if yolda(x, y, .9) or not bos(x, y, 2.4) or R.random() > .42: continue
    dik(R.choice(CA), x, y, R.uniform(.6, 1.2)); dolu.append((x, y, 1.6))

RC = random.Random(21)                                                           # cephe dibi çalıları: bina yere otursun
for ad, (bx, by, a) in yer.items():
    if ad in ("ana_bina", "cam_galeri"): continue
    L, D = BOY[ad]; t = math.radians(a); D0 = {"arac_kutuphanesi": 18, "deney_merkezi": 23, "arastirma_evi": 16, "dergi_evi": 18, "arka_bina_dogu": 14}.get(ad, D - .5)
    kapi = {"arac_kutuphanesi": 8.2, "deney_merkezi": 7.2, "arastirma_evi": 3.6, "dergi_evi": 4.2, "arka_bina_dogu": 7}.get(ad, 0)
    for k in range(int(L / 1.25)):
        u = -L / 2 + .7 + k * 1.25 + RC.uniform(-.2, .2)
        if abs(u) < kapi or RC.random() < .12: continue
        w = -D0 / 2 - 1.15 - RC.uniform(0, .35); x, y = bx + u * math.cos(t) - w * math.sin(t), by + u * math.sin(t) + w * math.cos(t)
        if not yolda(x, y, .1, binasiz=True): dik(CA[RC.random() < .22], x, y, RC.uniform(.6, 1.0))
yd = [t for t in YER if math.hypot(t[0], t[1]) < 105]; ob = bpy.data.objects.new("dokuntu", bitki.dokuntu("dokuntu", yd)); BITKI.objects.link(ob)
# ---------------------------------------------------------------- fenerler ve ışık
o = Orgu("fener"); o.donel([(.22, 0), (.22, .25), (.1, .4), (.06, .6), (.05, 3), (.12, 3.1), (.17, 3.2)], "demir", 10); o.donel([(.08, 3.2), (.15, 3.36), (.15, 3.56), (.08, 3.68), (0, 3.72)], "fener_isik", 10)
fo = o.nesne(PEYZAJ); fme = fo.data; bpy.data.objects.remove(fo); FY = []
def lamba(ad, tip, yer_, w, c, **k):
    d = bpy.data.lights.new(ad, tip); d.energy = w; d.color = malzeme.renk(c)[:3]
    for a, b in k.items(): setattr(d, a, b)
    ob = bpy.data.objects.new(ad, d); ob.location = yer_; ISIK.objects.link(ob); return ob
def bak(ob, h): ob.rotation_euler = (V(h) - ob.location).to_track_quat("-Z", "Y").to_euler()
def fener(x, y):
    FY.append((x, y)); ob = bpy.data.objects.new(f"fener.{len(FY):03d}", fme); ob.location = (x, y, 0); PEYZAJ.objects.link(ob); lamba("fener_isigi", "POINT", (x, y, 3.5), 170, "#FFB768", shadow_soft_size=.25)
for i in range(8): a = TAU * (i + .5) / 8; fener(MX + 13.6 * math.cos(a), MY + 13.6 * math.sin(a))
for yol, en in YOL[1:9]:
    so, sa = serit(yol, en + .6)
    for i in range(6, len(so) - 2, 11):
        p = so[i] if (i // 11) % 2 else sa[i]
        if all((p.x - a) ** 2 + (p.y - b) ** 2 > 36 for a, b in FY) and p.length > 20: fener(p.x, p.y)
for ad, (bx, by, a) in yer.items():                                              # cephe dibinden yukarı yıkayan ışık
    if ad in ("ana_bina",):
        for g in range(-150, -29, 20): t = math.radians(g); l = lamba("cephe", "SPOT", (18.2 * math.cos(t), 18.2 * math.sin(t), 2.3), 900, "#FFB56B", spot_size=1.7, spot_blend=.9, shadow_soft_size=.3); bak(l, (12.5 * math.cos(t), 12.5 * math.sin(t), 13))
        for g in range(-170, 0, 34): t = math.radians(g); l = lamba("kasnak", "SPOT", (12 * math.cos(t), 12 * math.sin(t), 19), 480, "#FFB56B", spot_size=1.9, spot_blend=.9, shadow_soft_size=.3); bak(l, (9 * math.cos(t), 9 * math.sin(t), 26))
        continue
    if "sera" in ad or ad == "cam_galeri":
        t = math.radians(a)
        for k in (-10, -6, -2, 2, 6, 10):
            for m_ in (-3.2, 3.2): dik(CA[k % 4 == 0], bx + k * math.cos(t) - m_ * math.sin(t), by + k * math.sin(t) + m_ * math.cos(t), 1.5); bpy.data.objects[f"{CA[k % 4 == 0].name}.{sayac[CA[k % 4 == 0].name]:03d}"].location.z = 1.3
        for k in (-8, 0, 8): lamba("sera_ici", "POINT", (bx + k * math.cos(t), by + k * math.sin(t), 5.5), 420, "#FFBE7C", shadow_soft_size=.8)
        continue
    L, D = BOY[ad]; t = math.radians(a); ux, uy = V((math.cos(t), math.sin(t))), V((-math.sin(t), math.cos(t)))
    for cep, bo, der in ((-uy, ux, D), ((ux if bx < 0 else -ux), uy, L)):
        n = max(2, round((L if der == D else D) / 7))
        for i in range(n):
            p = V((bx, by)) + cep * (der / 2 + 1.2) + bo * ((i + .5) / n - .5) * (L if der == D else D) * .92; q = p - cep * 1.6
            l = lamba("cephe", "SPOT", (p.x, p.y, .5), 330, "#FFB56B", spot_size=2.0, spot_blend=1, shadow_soft_size=.3); bak(l, (q.x, q.y, 8))
gun = lamba("aksam", "SUN", (0, 0, 60), 7.5, "#FFC596", angle=.02); gun.rotation_euler = V((-.90, -.27, .40)).to_track_quat("Z", "Y").to_euler()
gok = lamba("gok_dolgu", "SUN", (0, 0, 60), .32, "#A9A4C4", angle=1.4); gok.rotation_euler = V((.7, -.3, .8)).to_track_quat("Z", "Y").to_euler()
bg = next(n for n in S.world.node_tree.nodes if n.type == "BACKGROUND") if S.world.node_tree else None
bg.inputs[0].default_value = malzeme.renk("#7A7288"); bg.inputs[1].default_value = .6

# ---------------------------------------------------------------- kamera
KAM = {"ana": ((30, -306, 102), (1.5, -11, 6), 63.5), "ust": ((0, -20, 260), (0, -8, 0), 42), "yakin": ((-6, -60, 7), (0.5, 0, 16), 26), "cam": ((-60, -112, 34), (-62, -46, 5), 40), "kitaplik": ((26, -56, 13), (62, -14, 8), 36), "deney": ((-22, -54, 14), (-54, -17, 7), 36)}
kd = bpy.data.cameras.new("Kamera"); ko = bpy.data.objects.new("Kamera", kd); S.collection.objects.link(ko); S.camera = ko
p, h, m = KAM[A.kamera]; ko.location = p; kd.lens = m; kd.clip_end = 1000; bak(ko, h)
if A.kamera == "ust": ko.rotation_euler.z = 0

# ---------------------------------------------------------------- sayım, çıktı
def ucgen(me): return sum(len(p.vertices) - 2 for p in me.polygons)
say = {"bina": {o.name: ucgen(o.data) for o in BINA.objects}, "peyzaj": sum(ucgen(o.data) for o in PEYZAJ.objects), "bitki_tekil": {o.data.name: ucgen(o.data) for o in BITKI.objects if not o.name.startswith("cit")}, "bitki_adet": sayac, "cit": sum(ucgen(o.data) for o in CIT), "bitki_toplam": sum(ucgen(o.data) for o in BITKI.objects), "fener": len(FY)}
say["bina_toplam"] = sum(say["bina"].values()); print("SAYIM", json.dumps(say, ensure_ascii=False))
if A.kil:
    k = bpy.data.materials.new("kil"); next(n for n in k.node_tree.nodes if n.type == "BSDF_PRINCIPLED").inputs[0].default_value = (.55, .5, .46, 1); S.view_layers[0].material_override = k
    for l in ISIK.objects:
        if l.data.type != "SUN": l.hide_render = True
    gun.data.energy = 3.2; gun.data.color = (1, 1, 1); bg.inputs[0].default_value = (.8, .85, 1, 1); bg.inputs[1].default_value = .5
S.view_settings.view_transform = "AgX"; S.view_settings.look = "AgX - Medium High Contrast"; S.view_settings.exposure = 1.1
if A.blend: json.dump({'dikim': DIKIM, 'cit': CITY, 'fener': FY, 'bina': {k: [*yer[k], *BOY[k]] for k in yer}, 'gunes': list(V((-.90, -.27, .40)).normalized())}, open(os.path.join(A.cikti, 'sahne.json'), 'w'))
if A.blend: bpy.ops.wm.save_as_mainfile(filepath=os.path.join(A.cikti, "kampus-kaba.blend"), compress=True)
if A.glb:
    for ob in S.objects: ob.select_set(ob.name in BINA.objects or ob.name in PEYZAJ.objects or ob.name in BITKI.objects)
    bpy.ops.export_scene.gltf(filepath=os.path.join(A.cikti, "kampus-kaba.glb"), export_format="GLB", use_selection=True, export_apply=True, export_gpu_instances=True)
en, by = map(int, A.boy.split("x")); r = S.render; r.engine = "CYCLES"; c = S.cycles; c.device = "CPU"; c.samples = A.ornek; c.use_adaptive_sampling = True; c.adaptive_threshold = .03; c.use_denoising = True
c.max_bounces, c.diffuse_bounces, c.glossy_bounces, c.transmission_bounces, c.transparent_max_bounces = 6, 3, 2, 3, 12; c.sample_clamp_indirect = 4; c.use_light_tree = True
r.resolution_x, r.resolution_y = en, by; r.film_transparent = True; r.image_settings.file_format = "PNG"; r.image_settings.color_mode = "RGBA"
S.view_settings.view_transform = "AgX"; S.view_settings.look = "AgX - Medium High Contrast"; S.view_settings.exposure = 1.1
if A.sis:                                                                       # derinlik geçişi: birlestir.py havayı bununla ekler
    k = bpy.data.materials.new("derinlik"); nt = k.node_tree; nt.nodes.clear(); cd = nt.nodes.new("ShaderNodeCameraData"); mr = nt.nodes.new("ShaderNodeMapRange"); em = nt.nodes.new("ShaderNodeEmission"); ou = nt.nodes.new("ShaderNodeOutputMaterial")
    D0 = (V(p) - V(h)).length; mr.inputs["From Min"].default_value, mr.inputs["From Max"].default_value = D0 - 110, D0 + 150
    nt.links.new(cd.outputs["View Distance"], mr.inputs["Value"]); nt.links.new(mr.outputs[0], em.inputs[0]); nt.links.new(em.outputs[0], ou.inputs[0]); S.view_layers[0].material_override = k
    for l in ISIK.objects: l.hide_render = True
    c.samples = 4; c.use_denoising = False; S.view_settings.view_transform = "Raw"; S.view_settings.look = "None"; S.view_settings.exposure = 0; r.filepath = os.path.join(A.cikti, f"_{A.kamera}-derinlik.png"); bpy.ops.render.render(write_still=True); A.ornek = 0
if A.ornek: 
    r.filepath = os.path.join(A.cikti, f"_{A.kamera}{'-kil' if A.kil else ''}.png"); bpy.ops.render.render(write_still=True)
