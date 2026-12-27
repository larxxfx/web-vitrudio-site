"""3B Galeri'nin gerçek zamanlı modelleri. eser.py CIKTI_KLASORU [ad...] : her eser için GLB (köşe renginde AO) ve .blend. Malzeme adları sitede görünüşe çevrilir."""
import sys, os, json; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
KAY = [0.0]
from oda import *
CK = sys.argv[1]; SEC = sys.argv[2:]
MERKEZ = {}                                                                 # dönen parçaların ekseni (x, y): siteye bin başlığıyla gider
def m(ad): return bpy.data.materials.get(ad) or bpy.data.materials.new(ad)
def cember(r, z, n=72, x=0, y=0): return [(x + r * math.cos(2 * PI * i / n), y + r * math.sin(2 * PI * i / n), z) for i in range(n)]
def levha(o, dis, ic, z0, z1, mat, n=120, mer=(0, 0)):                        # delikli yuvarlak levha
    o.donel([(ic, z0), (dis - .0004, z0), (dis, z0 + .0004), (dis, z1 - .0004), (dis - .0004, z1), (ic, z1), (ic, z0)], mat, n, (*mer, 0))
def serit(o, yol, en, z0, z1, mat):                                          # düz yol boyunca dikdörtgen kesit
    P = []; n = len(yol)
    for i, p in enumerate(yol):
        a, b = V(yol[max(0, i - 1)]), V(yol[min(n - 1, i + 1)]); t = (b - a).normalized(); s = V((-t.y, t.x)); e = en[i] if isinstance(en, list) else en; p = V(p); q, r = p + s * e / 2, p - s * e / 2; P.append([(*q, z0), (*q, z1), (*r, z1), (*r, z0)])
    o.izgara(P, mat, False, (False, True)); o.yuz(P[0], mat); o.yuz(P[-1][::-1], mat)
yayci = lambda r, a0, a1, n=48, x=0, y=0: [(x + r * math.cos(a0 + (a1 - a0) * i / n), y + r * math.sin(a0 + (a1 - a0) * i / n)) for i in range(n + 1)]

class Parcali:                                                               # parçalarına ayrılabilen eser: p(ad) yeni parça açar
    def __init__(s, ad): s.L = [Orgu(ad)]
    def p(s, ad): s.L.append(Orgu(ad))
    def __getattr__(s, a): return getattr(s.L[-1], a)
    def bitir(s): return [o.nesne(False) for o in s.L if len(o.bm.faces)]

RO = ["XII", "I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI"]
def rakamlar(o, h0, h1, z, C, n=12, k=1.0):                                  # roma rakamları: çizgilerden, tepede XII
    W_ = {"I": .0016 * k, "V": .0034 * k, "X": .0036 * k}; t1, t2, e = .00042 * k, .00022 * k, .0011 * k
    for i in range(n):
        s = RO[i % 12]; a = 2 * PI * i / n; x = -sum(W_[q] for q in s) / 2
        for q in s:
            w = W_[q]; cx = x + w / 2; x += w
            for (p, r, t) in {"I": [(0, 0, t1)], "V": [(-e, 0, t1), (e, 0, t2)], "X": [(-e, e, t1), (e, -e, t2)]}[q]:
                u0, u1 = V((cx + p, h1)), V((cx + r, h0)); f = lambda v: (v.x * math.cos(a) + v.y * math.sin(a), -v.x * math.sin(a) + v.y * math.cos(a), z); o.yuz([f(V((u0.x - t, u0.y))), f(V((u1.x - t, u1.y))), f(V((u1.x + t, u1.y))), f(V((u0.x + t, u0.y)))], C)

def arka_yuz(o, R, A, B, C):
    """Usturlabın arkası: derece çemberi, ay halkası, eşit olmayan saat yayları, gölge karesi ve nişangâhlı cetvel. Çizimler klasik kuruluşa göre."""
    o.L.append(o.L[0]); zb, z = -.004, -.00425; levha(o, R, R * .90, -.0052, zb, A); ze = -.00545                                   # kabarık dış çember
    def cz(r0, r1, a, t, zz): t *= 1.5; c, s = math.cos(a), math.sin(a); o.yuz([(c * r0 - s * t, s * r0 + c * t, zz), (c * r1 - s * t, s * r1 + c * t, zz), (c * r1 + s * t, s * r1 - c * t, zz), (c * r0 + s * t, s * r0 - c * t, zz)], C)
    def yay(yol, en, zz=z): en *= 1.6; [o.yuz([(*(V(p) + n), zz), (*(V(q) + n), zz), (*(V(q) - n), zz), (*(V(p) - n), zz)], C) for p, q in zip(yol, yol[1:]) for n in [V((-(q[1] - p[1]), q[0] - p[0])).normalized() * en / 2]]
    for i in range(180): cz(R * (.915 if i % 15 == 0 else .932 if i % 5 == 0 else .950), R * .972, 2 * PI * i / 180, .0004 if i % 15 == 0 else .00026 if i % 5 == 0 else .00015, ze)
    for r, t in ((.978, .0003), (.909, .0003)): o.donel([(R * r - t, ze), (R * r + t, ze)], C, 120)
    for r, t in ((.885, .0003), (.80, .0003), (.785, .00016)): o.donel([(R * r - t, z), (R * r + t, z)], C, 120)                          # ay halkası: on iki bölme, bölmede altı adım
    for i in range(72): cz(R * (.80 if i % 6 == 0 else .858), R * .885, 2 * PI * i / 72, .0004 if i % 6 == 0 else .00016, z)
    for i in range(12):                                                       # her bölmede küçük bir işaret: bir, iki, üç nokta
        a = 2 * PI * (i + .5) / 12
        for j in range(i % 3 + 1): b = a + (j - (i % 3) / 2) * .045; o.donel([(0, z), (.0011, z)], C, 12, (R * .829 * math.cos(b), R * .829 * math.sin(b), 0))
    r0 = R * .775; yay([(-r0, 0), (r0, 0)], .0005); yay([(0, -r0), (0, r0)], .0005)
    for n in range(1, 7):                                                     # eşit olmayan saatler: merkezden geçen yaylar, uçları on beşer derecede
        al = math.radians(15 * n); c = r0 / (2 * math.sin(al)); b1 = 2 * al
        for sx in (-1, 1): yay([(sx * c * math.sin(b1 * i / 40), c - c * math.cos(b1 * i / 40)) for i in range(41)], .00042)
    k = r0 * .66; yay([(-k, 0), (-k, -k), (k, -k), (k, 0)], .0006); k2 = k * .90; yay([(-k2, 0), (-k2, -k2), (k2, -k2), (k2, 0)], .0003)      # gölge karesi: on ikişer bölme
    for i in range(1, 12): q = k * i / 12; u = k * (.82 if i % 3 == 0 else .90); yay([(-k, -q), (-u, -q)], .0003 if i % 3 else .0005); yay([(k, -q), (u, -q)], .0003 if i % 3 else .0005); yay([(-q, -k), (-q, -u)], .0003 if i % 3 else .0005); yay([(q, -k), (q, -u)], .0003 if i % 3 else .0005)
    o.L.pop(); o.p("arka_cetvel"); aci = math.radians(41); M = Matrix.Rotation(aci, 4, "Z"); o.L[-1].M = M; z0, z1 = -.0074, -.0058                # cetvel 41 derecede: İstanbul'un göğündeki Kutup Yıldızı yüksekliği
    serit(o, [(-R * .93, 0), (-R * .80, 0), (-R * .62, 0), (-.013, 0)], [.0028, .0092, .0062, .0100], z0, z1, A); serit(o, [(.013, 0), (R * .62, 0), (R * .80, 0), (R * .93, 0)], [.0100, .0062, .0092, .0028], z0, z1, A)
    levha(o, .0150, .0026, z0 - .0002, z1, A, 60); o.donel([(.0112, z0 - .00035), (.0118, z0 - .00035)], C, 60); [serit(o, [(.0045 * math.cos(a), .0045 * math.sin(a)), (.0075 * math.cos(a), .0075 * math.sin(a)), (.0105 * math.cos(a), .0105 * math.sin(a))], [.0008, .0026, .0006], z0 - .0006, z0 - .0001, B) for a in [2 * PI * i / 8 for i in range(8)]]
    for x in (-R * .71, R * .71):                                             # nişangâhlar: iki delikli dik levha
        for y0, y1, a, b in ((-.0075, .0075, -.0088, z0), (-.0075, -.0011, -.0122, -.0088), (.0011, .0075, -.0122, -.0088), (-.0075, .0075, -.0144, -.0122), (-.0058, -.0008, -.0162, -.0144), (.0008, .0058, -.0162, -.0144), (-.0040, .0040, -.0178, -.0162)): o.kutu(x - .0009, x + .0009, y0, y1, a, b, A)
    o.donel([(0, -.0112), (.0032, -.0108), (.0046, -.0096), (.0046, -.0082), (.0075, -.0078), (.0078, z0)], A, 32); o.L[-1].M = Matrix.Identity(4)

def usturlap():
    MERKEZ.update(ag=(0, 0), cetvel=(0, 0)); o = Parcali("ana_govde"); A, B, C = m("ana"), m("ikinci"), m("cizgi"); R = .1
    o.donel([(R * q / 10, -.0025) for q in range(11)] + [(R, -.004)] + [(R * q / 10, -.004) for q in range(9, -1, -1)], A, 120); levha(o, R, R * .885, -.0028, .0042, A); 
    for i in range(96):                                                       # dış halka: saat halkası, her uzun çizgi bir saat
        a = 2 * PI * i / 96; k = R * (.967 if i % 4 == 0 else .976); c, s = math.cos(a), math.sin(a); t = .0002 if i % 4 else .0004; o.yuz([(c * k - s * t, s * k + c * t, .00425), (c * k + s * t, s * k - c * t, .00425), (c * R * .990 + s * t, s * R * .990 - c * t, .00425), (c * R * .990 - s * t, s * R * .990 + c * t, .00425)], C)
    rakamlar(o, R * .908, R * .952, .00425, C, 24, .82)
    for r, t in ((.962, .00022), (.898, .0003)): o.donel([(R * r - t, .00425), (R * r + t, .00425)], C, 120)
    o.p("levha"); levha(o, R * .883, .004, -.0024, .0004, B); o.donel([(R * .883 * q / 16 + .0015, .00042) for q in range(1, 17)][:-1] + [(R * .882, .00042)], B, 120)
    z = .00045                                                                # iklim levhası: ufuk ve yükseklik halkaları (stereografik izdüşüm, 41. enlem)
    f = math.radians(41); q = R * .87 / math.tan(math.radians((90 + 23.44) / 2)) * math.tan(math.radians(45)); q = R * .87 / math.tan(math.radians(56.72)); 
    for h in range(0, 90, 10):
        hh = math.radians(h); p = math.sin(f) + math.sin(hh); yc, rr = q * math.cos(f) / p, q * math.cos(hh) / p; pts = [(rr * math.cos(a), yc + rr * math.sin(a)) for a in [2 * PI * i / 160 for i in range(161)]]; par = []
        for t in pts + [None]:
            if t and math.hypot(*t) < R * .868: par.append(t)
            else:
                if len(par) > 3: serit(o, par, .0005 if h else .0010, z - .0002, z + .0002, C)
                par = []
    for d in (23.44, 0, -23.44): r = q * math.tan(math.radians(45 - d / 2)); o.donel([(r - .0004, z + .0001), (r + .0004, z + .0001)], C, 120)
    o.p("ag")
    # ağ: burçlar halkası, dış yay, yıldız uçları
    z0, z1 = .0009, .0026; rb = q * math.tan(math.radians(45 + 23.44 / 2)); re, ye = q / math.cos(math.radians(23.44)), q * math.tan(math.radians(23.44)); levha(o, re, re * .86, z0, z1 + .00008, A, 120, (0, ye))
    for i in range(12): a = 2 * PI * i / 12; o.kutu(*sorted((0, .0001)), 0, .0001, z0, z0 + .0001, A); c, s = math.cos(a), math.sin(a); serit(o, [(c * re * .865, ye + s * re * .865), (c * re * .99, ye + s * re * .99)], .0007, z1 - .0001, z1 + .0002, C)
    serit(o, [(-rb * .965, 0), (-re * .9, .0)], .0045, z0, z1, A); serit(o, [(rb * .965, 0), (re * .9, .0)], .0045, z0, z1, A); 
    serit(o, [(0, -rb * .965), (0, ye - re * .93)], .0045, z0 + .00005, z1 - .00012, A); serit(o, [(-re * .9, 0), (re * .9, 0)], .0036, z0 + .00008, z1 - .0002, A); levha(o, .010, .003, z0, z1 + .0006, A, 48)
    levha(o, rb * .985, rb * .945, z0 + .0001, z1 - .00025, A, 120); g2 = math.radians
    for mx_, my_, r_, a, yon_, b in ((0, 0, rb * .95, 205, .5, .019), (0, 0, rb * .95, 232, -.5, .017), (0, 0, rb * .95, 312, .5, .017), (0, 0, rb * .95, 336, -.5, .019), (0, 0, rb * .95, 20, .6, .015), (0, 0, rb * .95, 160, -.6, .015), (0, ye, re * .87, 62, .5, .020), (0, ye, re * .87, 118, -.5, .020), (0, ye, re * .87, 25, -.5, .016), (0, ye, re * .87, 155, .5, .016), (0, ye, re * .99, 235, -.5, .018), (0, ye, re * .99, 305, .5, .018)):
        ic_ = -1 if r_ < re or r_ == rb * .95 else 1; ic_ = 1 if r_ == re * .99 else -1; t0 = g2(a) + (PI if ic_ < 0 else 0) + yon_; x, y = mx_ + r_ * math.cos(g2(a)), my_ + r_ * math.sin(g2(a)); p = V((x, y)); yol = [p.copy()]
        for q in range(16): p = p + V((math.cos(t0 - yon_ * 3.2 * (q / 15) ** 1.4), math.sin(t0 - yon_ * 3.2 * (q / 15) ** 1.4))) * b / 15; yol.append(p.copy())
        serit(o, [tuple(v) for v in yol], [.0058 * (1 - q / 16) ** .7 + .0004 for q in range(17)], z0, z1, A); levha(o, .0029, .0010, z0, z1 + .0002, A, 20, tuple(yol[5]))
    o.p("cetvel")
    serit(o, [(-R * .86, 0), (-.012, 0)], [.0035, .0085], z1 + .0004, z1 + .0018, A); serit(o, [(.012, 0), (R * .86, 0)], [.0085, .0035], z1 + .0004, z1 + .0018, A); levha(o, .0125, .0028, z1 + .0004, z1 + .0018, A, 48); o.donel([(0, .0072), (.0026, .007), (.0036, .006), (.0036, .0046), (.0064, .0044), (.0066, .0030)], A, 32); o.donel([(0, -.0072), (.004, -.007), (.0062, -.006), (.0062, -.004)], A, 32)
    arka_yuz(o, R, A, B, C)
    o.L.append(o.L[0])
    # taht ve askı
    tah = [(-.030, R * .955), (-.034, R * 1.02), (-.026, R * 1.09), (-.018, R * 1.12), (-.016, R * 1.18), (-.008, R * 1.235), (0, R * 1.25), (.008, R * 1.235), (.016, R * 1.18), (.018, R * 1.12), (.026, R * 1.09), (.034, R * 1.02), (.030, R * .955)]
    for zz, t in ((.0036, 1), (-.0036, 0)): o.yuz([(x, y, zz) for x, y in (tah if not t else tah[::-1])], A)
    o.izgara([[(x, y, -.0036), (x, y, .0036)] for x, y in tah], A, False); 
    for x, y, r in ((0, R * 1.10, .0065), (-.017, R * 1.045, .0042), (.017, R * 1.045, .0042)): o.donel([(r - .0007, .0038), (r + .0007, .0038)], C, 32, (x, y, 0)); o.donel([(0, .0044), (r * .5, .0040), (r * .6, .0036)], A, 24, (x, y, 0)); o.donel([(r - .0007, -.0038), (r + .0007, -.0038)], C, 32, (x, y, 0)); o.donel([(0, -.0044), (r * .5, -.0040), (r * .6, -.0036)], A, 24, (x, y, 0))
    o.boru([(.0085 * math.sin(a), R * 1.265 + .0085 * math.cos(a), 0) for a in [2 * PI * i / 36 for i in range(36)]], .0016, A, 10, True); o.boru([(0, R * 1.40 + .020 * math.cos(a), .020 * math.sin(a)) for a in [2 * PI * i / 56 for i in range(56)]], .0021, A, 12, True)
    o.L.pop(); return o.bitir(), (PI / 2, 0, 0)

def yerkure():
    o = Parcali("kaide"); A, W, H_ = m("ana"), m("ahsap"), m("harita"); r = .1; c = V((0, 0, .235)); eg = math.radians(23.44)
    o.donel([(0, 0), (.082, 0), (.086, .003), (.086, .010), (.080, .014), (.070, .017), (.060, .024), (.040, .028), (.024, .033), (.017, .042), (.015, .052)], W, 72); o.donel([(.0855, .0045), (.0872, .0052), (.0872, .0068), (.0855, .0075)], A, 72)
    o.donel([(.015, .050), (.020, .053), (.021, .058), (.016, .062), (.010, .068), (.008, .076), (.012, .086), (.0165, .092), (.012, .098), (.008, .102), (.0075, .112), (.012, .117), (.012, .121), (0, .122)], A, 48)
    o.p("halka"); ax = V((math.sin(eg), 0, math.cos(eg))); R2 = r + .012; pts = [c + V((math.sin(a), 0, math.cos(a))) * R2 for a in [2 * PI * i / 120 for i in range(120)]]; P = []
    for i, p in enumerate(pts): d = (p - c).normalized(); P.append([p + d * a + V((0, b, 0)) for a, b in ((-.0035, -.0022), (-.0035, .0022), (.0035, .0022), (.0035, -.0022))])
    o.izgara(P, A, False, (True, True)); cz = m("cizgi")
    for i in range(72):
        a = 2 * PI * i / 72 + eg; d = V((math.sin(a), 0, math.cos(a))); s = V((math.cos(a), 0, -math.sin(a))) * .0004; k = .0015 if i % 6 else -.001
        for y in (-.00228, .00228): o.yuz([(c + d * (R2 + k) + s) + V((0, y, 0)), (c + d * (R2 + k) - s) + V((0, y, 0)), (c + d * (R2 + .0033) - s) + V((0, y, 0)), (c + d * (R2 + .0033) + s) + V((0, y, 0))], cz)
    for s in (1, -1): p = c + ax * s * (r + .001); o.boru([p, p + ax * s * .008, p + ax * s * .016], .0028, A, 16); o.boru([p + ax * s * .0155, p + ax * s * .019, p + ax * s * .0215], [.0050, .0052, .002], A, 20)
    o.L[0].kutu(-.006, .006, -.006, .006, .118, .1215, A, .001); g = o.bitir(); bpy.ops.mesh.primitive_uv_sphere_add(segments=96, ring_count=64, radius=r, location=c, rotation=(0, eg, 0)); k = bpy.context.object; k.name = "kure"; k.data.materials.append(H_); k.data.shade_smooth(); return [*g, k], None

def baslik():
    """İyon sütun başlığı: salyangoz kıvrımlar, yumurta dizisi, yivli gövde"""
    o = Parcali("govde"); T = m("ana"); n = 24; rg = .092; P = []
    for z in (0, .012, .10, .112, .118): P.append([( (rg - (.0085 * abs(math.sin(n * a / 2)) ** .8 if .01 < z < .115 else 0)) * math.cos(a), (rg - (.0085 * abs(math.sin(n * a / 2)) ** .8 if .01 < z < .115 else 0)) * math.sin(a), z) for a in [2 * PI * i / (n * 8) for i in range(n * 8)]])
    o.izgara(P, T, True, (False, True)); o.donel([(0, 0), (rg, 0)], T, 96); o.p("dizi"); o.donel([(rg, .118), (rg + .006, .119), (rg + .009, .123), (rg + .006, .127), (rg + .001, .128), (rg + .001, .131)], T, 96)
    for i in range(44):                                                       # inci dizisi
        a = 2 * PI * i / 44; t = bmesh.new(); bmesh.ops.create_uvsphere(t, u_segments=10, v_segments=8, radius=.0052, matrix=Matrix.Translation(((rg + .005) * math.cos(a), (rg + .005) * math.sin(a), .1345)) @ Matrix.Rotation(a, 4, "Z") @ Matrix.Diagonal((.8, 1.15, .8, 1))); o.ekle(t, T, True)
    o.donel([(rg, .138), (rg + .004, .139), (rg + .018, .160), (rg + .022, .168), (rg + .022, .172), (0, .172)], T, 96)
    for i in range(24):                                                       # yumurtalar
        a = 2 * PI * (i + .5) / 24; t = bmesh.new(); bmesh.ops.create_uvsphere(t, u_segments=18, v_segments=12, radius=1, matrix=Matrix.Rotation(a, 4, "Z") @ Matrix.Translation((rg + .0125, 0, .1555)) @ Matrix.Rotation(.55, 4, "Y") @ Matrix.Diagonal((.0075, .0088, .0150, 1))); o.ekle(t, T, True)
        b = 2 * PI * i / 24; o.boru([((rg + .006 + .018 * q) * math.cos(b), (rg + .006 + .018 * q) * math.sin(b), .141 + .028 * q) for q in (0, .5, 1)], [.0012, .0022, .0026], T, 8)
    def kivrim(sx, sy):
        cx, cz, R0 = .118 * sx, .150, .052; tur = 2.75; N_ = 150; y0, y1 = (.062, .108) if sy > 0 else (-.108, -.062)
        yol = [(cx - sx * R0 * (.12 + .88 * (1 - i / N_) ** 1.25) * math.sin(-2 * PI * tur * i / N_), cz + R0 * (.12 + .88 * (1 - i / N_) ** 1.25) * math.cos(2 * PI * tur * i / N_), i / N_) for i in range(N_ + 1)]; on = y1 if sy > 0 else y0; ar = y0 if sy > 0 else y1; P = []
        for x, z, t in yol: b = .0105 * (1 - t) ** .8 + .0022; d = V((cx - x, 0, cz - z)); d = d.normalized() if d.length > 1e-6 else V((0, 0, 1)); q = V((x, 0, z)); c_ = on + sy * .004 * t; P.append([q + V((0, ar, 0)), q + V((0, c_, 0)), q + d * b * .22 + V((0, c_ + sy * .0022, 0)), q + d * b * .78 + V((0, c_ + sy * .0022, 0)), q + d * b + V((0, c_, 0)), q + d * b + V((0, ar, 0))])
        o.izgara(P, T, True); t = bmesh.new(); bmesh.ops.create_uvsphere(t, u_segments=24, v_segments=16, radius=.0098, matrix=Matrix.Translation((cx, on + sy * .003, cz)) @ Matrix.Diagonal((1, .7, 1, 1))); o.ekle(t, T, True); disk = [(cx + R0 * .96 * math.cos(a), on - sy * .006, cz + R0 * .96 * math.sin(a)) for a in [2 * PI * i / 48 for i in range(48)]]; o.yuz(disk if sy < 0 else disk[::-1], T)
    o.p("kivrim")
    for sx in (-1, 1):
        for sy in (-1, 1): kivrim(sx, sy)
        P = []                                                                # yanlardaki yastık
        for i in range(25): y = -.066 + .132 * i / 24; k = .050 - .017 * math.cos(y / .066 * PI / 2) ** .7 if abs(y) < .066 else .050; P.append([(.118 * sx + k * math.cos(a), y, .150 + k * math.sin(a)) for a in [2 * PI * j / 48 for j in range(48)]])
        o.izgara(P, T, True, (False, True)); [o.boru([(.118 * sx + .0345 * math.cos(a), y, .150 + .0345 * math.sin(a)) for a in [2 * PI * j / 48 for j in range(48)]], .0032, T, 10, True) for y in (-.009, 0, .009)]
    for sy in (-1, 1):                                                        # kıvrımları bağlayan kuşak
        P = []
        for i in range(41): x = -.118 + .236 * i / 40; s_ = -.006 * (1 - (x / .118) ** 2); on = sy * .108; P.append([(x, sy * .06, .2020 + s_ * .0), (x, on, .2020), (x, on + sy * .0022, .1995), (x, on + sy * .0022, .1935 + s_), (x, on, .1912 + s_), (x, sy * .10, .1760 + s_), (x, sy * .06, .1760 + s_)])
        o.izgara(P, T, True)
    o.p("tabla")
    for z0, z1, a, b in ((.202, .207, .112, .118), (.207, .216, .118, .128), (.216, .228, .130, .130)):
        q = [(a, z0), (b, z1)]; vs = [[(sx * r, sy * r, z) for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))] for r, z in q]; o.izgara(vs, T, False, (False, True))
    o.yuz([(-.130, -.130, .228), (.130, -.130, .228), (.130, .130, .228), (-.130, .130, .228)], T); o.yuz([(-.112, .112, .202), (.112, .112, .202), (.112, -.112, .202), (-.112, -.112, .202)], T); o.yuz([(-.130, .130, .216), (.130, .130, .216), (.130, -.130, .216), (-.130, -.130, .216)], T)
    return o.bitir(), None

def kapak_arkasi(o, r, A, C):
    """Cep saatinin arkası: menteşe, dönel oyma halkası, ortada kampüsün kubbesi"""
    pr = [(0, -.0085), (r * .5, -.0083), (r * .86, -.0060), (r * .98, -.0025)]
    def zz(x, y):
        q = math.hypot(x, y)
        for (a, za), (b, zb) in zip(pr, pr[1:]):
            if q <= b: return za + (zb - za) * (q - a) / (b - a) - .00016
        return -.0025
    def cz(yol, en, ad=3):
        P = []
        for p, q in zip(yol, yol[1:]): P += [V(p).lerp(V(q), i / ad) for i in range(ad)]
        P.append(V(yol[-1]))
        for p, q in zip(P, P[1:]): n = V((-(q.y - p.y), q.x - p.x)).normalized() * en / 2; o.yuz([(*w, zz(*w)) for w in (p + n, q + n, q - n, p - n)], C)
    cem = lambda q, n=72, x=0, y=0: [(x + q * math.cos(2 * PI * i / n), y + q * math.sin(2 * PI * i / n)) for i in range(n + 1)]
    for q, e in ((.835, .0003), (.80, .00012), (.52, .00012), (.495, .0004)): cz(cem(r * q), e, 1)
    for i in range(36): a = 2 * PI * i / 36; cz(cem(r * .134, 40, r * .66 * math.cos(a), r * .66 * math.sin(a)), .00009, 1)                          # makine oyması: kesişen halkalar
    u = r * .0135; X = lambda x0, x1, y, e: cz([(x0 * u, y * u), (x1 * u, y * u)], e * u, 4); K_ = lambda x, y0, y1, e: cz([(x * u, y0 * u), (x * u, y1 * u)], e * u, 3)
    X(-26, 26, -20, 2); X(-23.5, 23.5, -16.6, 1.6); [K_(-20 + 40 * i / 7, -15, -1, 1.7) for i in range(8)]; X(-23.5, 23.5, 1, 1.8); X(-21, 21, 3.6, 1); [K_(-13.5 + 27 * i / 9, 5, 11, 1.2) for i in range(10)]; X(-16, 16, 12.8, 1.7)
    for f in (1, .62, .22): cz([(15 * f * math.cos(PI * i / 24) * u, (14.5 + 14 * math.sin(PI * i / 24)) * u) for i in range(25)], 1.05 * u, 1)
    K_(0, 14.5, 28, .9); K_(0, 28.5, 33.5, 1.6); cz([(-2.2 * u, 31 * u), (2.2 * u, 31 * u)], .8 * u, 2)
    for y0, y1 in ((-.0078, -.0028), (-.0025, .0025), (.0028, .0078)): o.donel([(0, y0), (.0019, y0), (.0021, y0 + .0004), (.0021, y1 - .0004), (.0019, y1), (0, y1)], A, 20, (-r - .0012, 0, -.0022), "y")
    o.donel([(0, -.0084), (.0012, -.0083), (.0012, .0083), (0, .0084)], A, 14, (-r - .0012, 0, -.0022), "y")

def kronometre():
    o = Parcali("kasa"); A, K_, C, X, D = m("ana"), m("kadran"), m("cizgi"), m("cam"), m("cark"); r = .05
    o.donel([(0, -.0085), (r * .5, -.0083), (r * .86, -.0060), (r * .98, -.0025), (r, .001), (r * .985, .0042), (r * .93, .0042), (r * .92, -.0020), (r * .82, -.0048), (0, -.0066)], A, 128)
    for i in range(96): a = 2 * PI * i / 96; o.boru([((r + .0002) * math.cos(a), (r + .0002) * math.sin(a), -.0015), ((r + .0002) * math.cos(a), (r + .0002) * math.sin(a), .0030)], .0009, A, 6)
    kapak_arkasi(o, r, A, C)
    o.p("cark")                                                               # içindeki dişli takımı: köprü levha, dört çark, denge çarkı
    o.donel([(0, -.0046), (r * .84, -.0046), (r * .86, -.0040), (r * .84, -.0036), (0, -.0036)], D, 96)
    def disli(x, y, R_, dis, z0, z1, kol=5):
        P = []
        for i in range(dis):
            for f, q in ((0, .90), (.22, .91), (.38, 1), (.62, 1), (.78, .91)): a = 2 * PI * (i + f) / dis; P.append((R_ * q * math.cos(a), R_ * q * math.sin(a)))
        n_ = len(P); ic = [(R_ * .74 * math.cos(2 * PI * i / n_), R_ * .74 * math.sin(2 * PI * i / n_)) for i in range(n_)]; o.izgara([[(x + a, y + b, z0) for a, b in ic], [(x + a, y + b, z0) for a, b in P], [(x + a, y + b, z1) for a, b in P], [(x + a, y + b, z1) for a, b in ic], [(x + a, y + b, z0) for a, b in ic]], A, False, (False, True))
        for i in range(kol): a = 2 * PI * i / kol; serit(o, [(x + R_ * .1 * math.cos(a), y + R_ * .1 * math.sin(a)), (x + R_ * .77 * math.cos(a), y + R_ * .77 * math.sin(a))], [R_ * .13, R_ * .09], z0, z1, A)
        levha(o, R_ * .22, .0001, z0 - .0002, z1 + .0002, A, 28, (x, y)); o.donel([(0, z1 + .0010), (.0007, z1 + .0008), (.0009, z1), (.0009, -.0036)], C, 16, (x, y, 0)); levha(o, .0021, .0007, -.0036, -.0032, m("yakut"), 24, (x, y))
    for i, v in enumerate(((.006, .008, .0165, 60, -.0022, -.0014), (-.0185, .004, .0100, 40, -.0010, -.0003, 4), (-.018, -.0155, .0088, 34, -.0022, -.0015, 4), (.0225, -.0105, .0082, 30, -.0010, -.0003, 4))): o.p(f"cark{i + 1}"); MERKEZ[f"cark{i + 1}"] = v[:2]; disli(*v)
    o.p("denge"); MERKEZ["denge"] = (.0035, -.0245); levha(o, .0098, .0084, -.0016, -.0006, A, 72, (.0035, -.0245)); serit(o, [(.0035 - .0088, -.0245), (.0035 + .0088, -.0245)], .0012, -.0014, -.0008, A); o.boru([(.0035 + (.0012 + .0050 * i / 150) * math.cos(i * .25), -.0245 + (.0012 + .0050 * i / 150) * math.sin(i * .25), -.0004) for i in range(151)], .00014, C, 5)
    o.L.append(o.L[1])
    for i in range(6): a = 2 * PI * i / 6 + .4; o.donel([(0, -.0031), (.0013, -.0032), (.0014, -.0036)], C, 18, (r * .75 * math.cos(a), r * .75 * math.sin(a), 0))
    o.L.pop(); o.p("kadran"); o.donel([(0, .0026), (r * .86, .0026), (r * .862, .0034)] + [(r * .862 * q / 12, .0034) for q in range(11, -1, -1)], K_, 96); z = .00355
    def ci(a, r0, r1, t, zz=z): c, s = math.sin(a), math.cos(a); o.yuz([(c * r0 + s * t, s * r0 - c * t, zz), (c * r1 + s * t, s * r1 - c * t, zz), (c * r1 - s * t, s * r1 + c * t, zz), (c * r0 - s * t, s * r0 + c * t, zz)], C)
    for i in range(60): ci(2 * PI * i / 60, r * (.79 if i % 5 else .75), r * .83, .0001 if i % 5 else .00035)
    o.donel([(r * .832, z), (r * .838, z)], C, 120)
    rakamlar(o, r * .60, r * .72, z, C)
    o.donel([(r * .20, z), (r * .206, z)], C, 60, (0, -r * .42, 0)); [ci(2 * PI * i / 12, 0, 0, 0) for i in ()]
    def ibre(a, b, t, zz, gen, mer=(0, 0)):
        c, s = math.sin(a), math.cos(a); g = lambda u, v, h: (mer[0] + c * u + s * v, mer[1] + s * u - c * v, zz + h); prof = [(-b * .16, t * .8), (0, t * 1.3), (b * .5, t * .8), (b * .62, gen), (b * .72, t * .7), (b, .00008)]; o.izgara([[g(u, -w, 0), g(u, 0, .0004), g(u, w, 0)] for u, w in prof], C, False)
    o.p("akrep"); ibre(math.radians(305), r * .52, .0007, .0040, .0022); o.p("yelkovan"); ibre(math.radians(48), r * .74, .00055, .0046, .0016); o.p("saniye"); ibre(math.radians(150), r * .17, .0003, .0040, .0003, (0, -r * .42)); MERKEZ.update(akrep=(0, 0), yelkovan=(0, 0), saniye=(0, -r * .42)); o.p("mil"); o.donel([(0, .0056), (.0012, .0055), (.0016, .0049), (.0016, .0036)], A, 24)
    o.p("cam"); o.donel([(r * .965, .0043), (r * .985, .0045), (r * .965, .0058), (r * .95, .0052), (r * .93, .0068), (r * .88, .0070), (r * .865, .0050), (r * .86, .0036)], A, 128); o.donel([(r * .90, .0068), (r * .7, .0088), (r * .4, .0101), (0, .0106)], X, 96); o.L.append(o.L[0]); o.donel([(.0052, 0), (.0052, .004), (.0066, .0048), (.0066, .0125), (.0055, .0140), (0, .0145)], A, 32, (0, r * .985, 0), "y")
    for i in range(20): a = 2 * PI * i / 20; o.boru([(.0066 * math.cos(a), r * .985 + .0052, .0066 * math.sin(a)), (.0066 * math.cos(a), r * .985 + .0122, .0066 * math.sin(a))], .0005, A, 6)
    o.boru([(.0125 * math.sin(a), r + .0175 - .0125 * math.cos(a) * .95, 0) for a in [.35 + (2 * PI - .7) * i / 48 for i in range(49)]], .0014, A, 12); [o.donel([(0, -.0026), (.0022, -.002), (.0026, 0), (.0022, .002), (0, .0026)], A, 16, (sx * .0055, r + .0055, 0)) for sx in (-1, 1)]
    o.L.pop(); return o.bitir(), (PI / 2, 0, 0)

def kubbe():
    """Kampüsün ana binası, masa maketi olarak ceviz kaide üstünde"""
    sys.path.insert(0, "/mnt/project-files/3b-kampus/kaynak"); import yapilar as Y          # kampüsün kendi bina kodu, aynı ölçülerle
    import re; kay = open("/mnt/project-files/3b-kampus/kaynak/yapilar.py", encoding="utf-8").read(); [m(q) for q in set(re.findall(r'"([a-z_0-9]{3,20})"', kay))]
    [m(q) for q in ("tas_acik", "tas_alt", "tas", "kursun", "demir", "cati", "cam_isikli0", "cam_isikli1", "cam_isikli2", "cam_los", "cam_koyu", "altin", "logo", "sancak", "su", "kirma", "doseme_acik", "kapi", "ahsap_kapi")]
    b_ = Y.ana_bina(); [m(q) for q in b_.mat]; bpy.context.view_layer.objects.active = b_.nesne(); bpy.context.view_layer.objects.active.select_set(True)
    x = bpy.context.view_layer.objects.active; k = .0058; x.data.transform(Matrix.Translation((0, 0, .022)) @ Matrix.Scale(k, 4)); esle = {}
    for i, s in enumerate(x.material_slots): a = s.material.name.lower(); s.material = m("cati" if "kursun" in a or "cati" in a else "pencere" if "cam" in a or "isik" in a or "perde" in a or "demir" in a or "kapi" in a else "altin" if "altin" in a or "logo" in a or "sancak" in a else "ana"); esle[a] = s.material.name
    print(esle, len(x.data.polygons)); o = Orgu("kaide"); W = m("ahsap"); r = max(math.hypot(v.co.x, v.co.y) for v in x.data.vertices) * 1.10; o.donel([(0, 0), (r - .002, 0), (r, .002), (r, .012), (r - .004, .016), (r - .008, .0175), (r - .010, .0215), (r - .0115, .022), (0, .022)], W, 128); o.donel([(r + .0001, .005), (r + .0014, .0055), (r + .0014, .0075), (r + .0001, .008)], m("altin"), 128); kb = o.nesne(False)
    bpy.context.view_layer.objects.active = x; bpy.ops.object.select_all(action="DESELECT"); x.select_set(True); bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.select_all(action="SELECT"); bpy.ops.mesh.remove_doubles(threshold=1e-5); bpy.ops.object.mode_set(mode="OBJECT")
    b = bmesh.new(); b.from_mesh(x.data); gor = set(); ust = 0; b.faces.ensure_lookup_table(); esik = json.loads(os.environ.get("KUBBE", "0.118"))
    for f0 in b.faces:
        if f0 in gor: continue
        ada = [f0]; gor.add(f0)
        for f in ada:
            for e in f.edges:
                for g_ in e.link_faces:
                    if g_ not in gor: gor.add(g_); ada.append(g_)
        z0 = min(v.co.z for f in ada for v in f.verts); d_ = max(math.hypot(v.co.x, v.co.y) for f in ada for v in f.verts)
        for f in ada: f.select = z0 > esik and d_ < .075
        ust += z0 > esik
    print("ada üstte", ust, "yükseklik", max(v.co.z for v in b.verts)); b.to_mesh(x.data); b.free(); bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.separate(type="SELECTED"); bpy.ops.object.mode_set(mode="OBJECT"); y = [q for q in bpy.context.selected_objects if q != x]; x.name = "bina"
    for q in y: q.name = "ust"
    return [kb, x, *y], None

def paketle(ad, ns, ck):
    """Siteye giden biçim: her parça ve malzeme için konum u16, normal i8 (sekizyüzlü), AO u8, gerekirse uv u16; fark alınıp bayt düzlemlerine ayrılır, gzip. vitrin3b.js geri çözer."""
    import numpy as np, gzip, struct
    bas, govde = {"p": []}, []; hep = np.array([n.matrix_world @ v.co for n in ns for v in n.data.vertices]); mn, mx = hep.min(0), hep.max(0); ol = float((mx - mn).max()); bas["mk"] = {q: [round(float(x / ol), 5), round(float((y + KAY[0]) / ol), 5)] for q, (x, y) in MERKEZ.items()}; bas["mn"], bas["ol"], bas["boy"] = [round(float(x), 5) for x in mn], round(ol, 5), [round(float(x), 5) for x in mx - mn]
    def duzlem(a, bt):
        d = np.diff(a.astype(np.int64), axis=0, prepend=0); d = ((d + 32768) % 65536) - 32768 if bt == 2 else d; z = ((d << 1) ^ (d >> 63)).astype(np.uint64)
        if bt == 1: govde.append((np.diff(a.astype(np.int64), axis=0, prepend=0) & 255).astype(np.uint8).tobytes()); return
        for b in range(bt): govde.append(((z >> (8 * b)) & 255).astype(np.uint8).tobytes())
    for n in ns:
        me = n.data; me.calc_loop_triangles(); t = np.empty(len(me.loop_triangles) * 3, np.int32); me.loop_triangles.foreach_get("loops", t); tm = np.empty(len(me.loop_triangles), np.int32); me.loop_triangles.foreach_get("material_index", tm); L = len(me.loops); lv = np.empty(L, np.int32); me.loops.foreach_get("vertex_index", lv); co = np.empty(len(me.vertices) * 3, "f4"); me.vertices.foreach_get("co", co); M = np.array(n.matrix_world); co = co.reshape(-1, 3) @ M[:3, :3].T + M[:3, 3]; nr = np.empty(L * 3, "f4"); me.corner_normals.foreach_get("vector", nr); nr = nr.reshape(-1, 3) @ M[:3, :3].T; ao = np.empty(L * 4, "f4"); me.color_attributes["Color"].data.foreach_get("color", ao); ao = ao.reshape(-1, 4)[:, 0]
        q = np.round((co[lv] - mn) / ol * 65535).astype(np.int64); nr /= np.abs(nr).sum(1, keepdims=True) + 1e-9; o = nr[:, :2].copy(); a = nr[:, 2] < 0; o[a] = (1 - np.abs(nr[a][:, 1::-1])) * np.where(nr[a][:, :2] >= 0, 1, -1); o = np.round(o * 127).astype(np.int64)
        for mi, mt in enumerate(me.materials):
            tri = t.reshape(-1, 3)[tm == mi].ravel()
            if not len(tri): continue
            uvli = mt.name == "harita"; K = [q[tri], o[tri]]
            if uvli: uv = np.empty(L * 2, "f4"); me.uv_layers[0].data.foreach_get("uv", uv); uv = np.round(np.clip(uv.reshape(-1, 2), 0, 1) * 65535).astype(np.int64); K.append(uv[tri])
            K = np.concatenate(K, 1); U, ilk, ters = np.unique(K, axis=0, return_index=True, return_inverse=True); ters = ters.ravel(); s_ = np.argsort(ilk); yer = np.empty(len(s_), np.int64); yer[s_] = np.arange(len(s_)); U = U[s_]; ix = yer[ters]; A = np.zeros(len(U)); C = np.zeros(len(U)); np.add.at(A, ix, ao[tri]); np.add.at(C, ix, 1); A = np.round(np.sqrt(np.clip(A / C, 0, 1)) * 63).astype(np.int64) * 4
            if mt.name in ("cizgi", "cam"): A[:] = 252                                   # ince çizgilerin yüzü içe bakabilir
            g = ix.reshape(-1, 3); g = g[(g[:, 0] != g[:, 1]) & (g[:, 1] != g[:, 2]) & (g[:, 0] != g[:, 2])]; ix = g.ravel(); bas["p"].append({"ad": n.name.split(".")[0], "m": mt.name, "n": len(U), "i": len(ix), **({"uv": 1} if uvli else {})})
            for e in range(3): duzlem(U[:, e], 2)
            duzlem(U[:, 3], 1); duzlem(U[:, 4], 1); duzlem(A, 1)
            if uvli: duzlem(U[:, 5], 2); duzlem(U[:, 6], 2)
            duzlem(ix, 3)
    j = json.dumps(bas, separators=(",", ":")).encode(); j += b" " * (-len(j) % 4); z = gzip.compress(struct.pack("<I", len(j)) + j + b"".join(govde), 9); open(f"{ck}/{ad}.bin", "wb").write(z); return len(z) // 1024, sum(p["i"] for p in bas["p"]) // 3

LIST = dict(usturlap=usturlap, yerkure=yerkure, baslik=baslik, cepsaati=kronometre, kubbe=kubbe)
if __name__ == "__main__":
    import json; bil = {}
    for ad, f in LIST.items():
        if SEC and ad not in SEC: continue
        MERKEZ.clear(); S = basla(64, 64, 32); ns, don = f(); ns = ns if isinstance(ns, list) else [ns]
        if don:
            for n in ns: n.data.transform(Matrix.Rotation(don[0], 4, "X"))
        alt = min((n.matrix_world @ v.co).z for n in ns for v in n.data.vertices); W = S.world.node_tree.nodes["Background"]; W.inputs[0].default_value = (1, 1, 1, 1); W.inputs[1].default_value = 1; S.cycles.samples = 48; KAY[0] = -alt
        for n in ns: n.data.transform(Matrix.Translation((0, 0, -alt)) if n.matrix_world.is_identity else n.matrix_world.inverted() @ Matrix.Translation((0, 0, -alt)) @ n.matrix_world); [n.data.color_attributes.remove(c) for c in list(n.data.color_attributes)]
        zem = None
        for n in ns:                                                          # AO köşe rengine
            c = n.data.color_attributes.new("Color", "BYTE_COLOR", "CORNER"); n.data.color_attributes.active_color = c; n.data.color_attributes.render_color_index = 0
            for mt in n.data.materials: N(mt)
            bpy.ops.object.select_all(action="DESELECT"); n.select_set(True); bpy.context.view_layer.objects.active = n; S.world.light_settings.distance = .06; [setattr(q, "hide_render", q != n and ad != "kubbe") for q in ns]; bpy.ops.object.bake(type="AO", target="VERTEX_COLORS")
        [setattr(q, "hide_render", False) for q in ns]; bpy.ops.object.select_all(action="SELECT"); d = [max((n.matrix_world @ v.co)[i] for n in ns for v in n.data.vertices) - min((n.matrix_world @ v.co)[i] for n in ns for v in n.data.vertices) for i in range(3)]; tri = sum(len(p.vertices) - 2 for n in ns for p in n.data.polygons)
        bpy.ops.export_scene.gltf(filepath=f"{CK}/{ad}.glb", export_format="GLB", export_vertex_color="ACTIVE", export_all_vertex_colors=False, export_active_vertex_color_when_no_material=True, export_yup=True, export_texcoords=True, export_materials="EXPORT", use_selection=True); kb, ucg = paketle(ad, ns, CK); bpy.ops.wm.save_as_mainfile(filepath=f"{CK}/{ad}.blend"); bil[ad] = dict(ucgen=ucg, kb=kb, olcu=[round(x, 3) for x in d]); print("ESER", ad, bil[ad], os.path.getsize(f"{CK}/{ad}.glb") // 1024, "KB")
    y = f"{CK}/bilgi.json"; onc = json.load(open(y)) if os.path.exists(y) else {}; onc.update(bil); json.dump(onc, open(y, "w"))
