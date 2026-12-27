"""Öne çıkan yazı: çalışma masası, tepeden. masa.py CIKTI.png genis|dar EN ORNEK -> png + json (yazı alanı, görselin yüzdesi)"""
import sys, os, json; sys.path.insert(0, os.path.dirname(__file__))
from oda import *
ck, tip, EN, ORN = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]); GEN, BOY = (.86, .46) if tip == "genis" else (.25, .40); S = basla(EN, round(EN * BOY / GEN), ORN, ("#3A1A20", .3), .3); R = random.Random(4)
P, Y, W = pirinc(), yaldiz(), ceviz(1.0, "x")
# masa: ceviz çerçeve, bordo deri sümen
M = Orgu("masa"); M.kutu(-1.2, 1.2, -.8, .8, -.04, 0, W); M.kutu(-.62, .62, -.235, .235, 0, .003, deri("#3D0B15", .8), .0012); q = .222
for a, b, c, d in ((-.607, .607, q - .0009, q + .0009), (-.607, .607, -q - .0009, -q + .0009), (-.607, .607, q - .0062, q - .0056), (-.607, .607, -q + .0056, -q + .0062), (-.608, -.6062, -q, q), (.6062, .608, -q, q)): M.kutu(a, b, c, d, .003, .0034, Y)
M.nesne(False)
# açık kitap: sayfalar cilde doğru kıvrılır
B = Orgu("kitap"); w, h = .186, .262; n, m = 40, 16
def yuk(u, s): return .006 + .030 * s * min(1, max(0, u / .17)) ** .42 * (1 - .42 * u ** 2.2)
def yaprak(yon, s, dz=0, kis=0, kiv=0): return [[(yon * (w - kis) * i / n, -h / 2 + h * j / m, yuk(i / n, s) + dz + kiv * max(0, i / n - .55) ** 2 * (1 + .5 * math.sin(j * .4))) for j in range(m + 1)] for i in range(n + 1)]
kg = kagit()
B.kutu(-w - .006, w + .006, -h / 2 - .006, h / 2 + .006, .003, .0062, deri("#5A0F1E", .9), .0014)
for yon, s in ((-1, .82), (1, 1.0)):
    B.izgara(yaprak(yon, s), kg)
    kn = kagit(True)
    for t in range(9): f = (t + .5) / 9; B.izgara([[(yon * (w - .0007 * (t % 3)) * 1, -h / 2 + h * j / m, .0062 + (yuk(1, s) - .0062) * k) for j in range(m + 1)] for k in (t / 9, (t + 1) / 9)], kg)
    for e in (-1, 1): B.izgara([[(yon * w * i / n, e * h / 2, z) for z in (.0062, max(.0063, yuk(i / n, s)))] for i in range(n + 1)], kg)
B.izgara(yaprak(1, 1.0, .0011, .0015, .012), kg); B.izgara(yaprak(-1, .82, .0012, .002, .010), kg)
B.kutu(-.004, .004, -h / 2 - .035, h / 2 + .004, .004, .0046, deri("#7A1A2A", .2)) if False else None
bk = B.nesne(False)
gm = bpy.data.materials.new("gravur"); gn = N(gm); gi = bpy.data.images.load(os.path.join(os.path.dirname(os.path.abspath(__file__)), "gravur.png")); gt = gn.n("TexImage", {"Vector": gn.n("TexCoord").outputs["UV"]}); gt.image = gi; gn.renk(gt.outputs[0]); gn.koy(Alpha=gt.outputs[1], Roughness=.8)
DAR = tip == "dar"; gw = .108 if DAR else .146; gh = gw * gi.size[1] / gi.size[0]; gx, gy = (.093 - gw / 2 + .004, h / 2 - .014 - gh) if DAR else (-.024 - gw, .006); G = Orgu("gravur"); G.izgara([[(gx + gw * i / 24, gy + gh * j / 8, (yuk((gx + gw * i / 24) / w, 1.0) + .0011 + .012 * max(0, (gx + gw * i / 24) / w - .55) ** 2 * 1.4 + .0006) if DAR else yuk(-(gx + gw * i / 24) / w, .82) + .0016) for j in range(9)] for i in range(25)], gm); g_ = G.nesne(False); ul = g_.data.uv_layers.new(name="UV")
for l in g_.data.loops: v = g_.data.vertices[l.vertex_index].co; ul.data[l.index].uv = ((v.x - gx) / gw, (v.y - gy) / gh)
k = Orgu("kurdele"); yy = [(.012 + .006 * math.sin(t * 5), h / 2 - .004 - t * (h + .055), .0345 if t < .8 else .0345 - (t - .8) * .15) for t in [i / 40 for i in range(41)]]
k.izgara([[(x + .0045 * u, y, z + .0007 * math.sin(i * .55 + u) + .0004 * u * u) for u in (-1, -.5, 0, .5, 1)] for i, (x, y, z) in enumerate(yy)], deri("#4A0A18", .35)); o = k.nesne(False)
if DAR: o.hide_render = True
# cep saati: sol sayfada, "Dört saniyeden bire" ve her yazı için zaman
def saat(x, y, z, r=.040):
    s = Orgu("saat"); s.M = Matrix.Translation((x, y, z)) @ Matrix.Rotation(.35, 4, "Z") @ Matrix.Rotation(math.radians(3), 4, "X"); m_ = duz("#EFE6D2", .35); kr = duz("#1C1210", .4)
    s.donel([(0, 0), (r * .8, 0), (r * .98, .003), (r, .007), (r * .98, .011), (r * .93, .0135), (r * .87, .0135), (r * .85, .0105)], P, 96); s.donel([(0, .0104), (r * .86, .0104)], m_, 72)
    for i in range(60):
        a = 2 * PI * i / 60; u, v = (r * .80, r * .74) if i % 5 else (r * .80, r * .68); t = .0002 if i % 5 else .0006; c, d = math.sin(a), math.cos(a); s.yuz([(c * u + d * t, d * u - c * t, .01055), (c * u - d * t, d * u + c * t, .01055), (c * v - d * t, d * v + c * t, .01055), (c * v + d * t, d * v - c * t, .01055)], kr)
    def ibre(a, b, t, ren, z_): c, d = math.sin(a), math.cos(a); s.yuz([(-c * r * .12 + d * t, -d * r * .12 - c * t, z_), (-c * r * .12 - d * t, -d * r * .12 + c * t, z_), (c * b, d * b, z_)], ren)
    ibre(-.95, r * .44, .0014, kr, .0112); ibre(.35, r * .66, .0010, kr, .0116); ibre(2.4, r * .72, .0004, duz("#7A1020", .4), .0120); s.donel([(0, .0126), (.0016, .0125), (.0018, .011)], P, 20)
    s.donel([(r * .86, .0128), (r * .6, .0146), (r * .3, .0154), (0, .0157)], cam(), 64)
    s.donel([(.0042, 0), (.0042, .003), (.0066, .0035), (.0066, .010), (.004, .0112), (0, .0115)], P, 24, (0, r * .985, .007), "y") ; s.boru([(.0105 * math.sin(a), r + .0165 - .0105 * math.cos(a), .0075) for a in [2 * PI * i / 32 for i in range(32)]], .0013, P, 10, True); mt = s.M; o = s.nesne(False)
    z_ = Orgu("zincir"); yol = [(x - .017, y + r + .022, z + .004), (x - .040, y + r + .030, z - .001), (x - .066, y + r + .012, z - .004), (x - .080, y + .012, z - .006), (x - .092, y - .018, z - .026), (x - .118, y - .040, z - .0285), (x - .160, y - .020, z - .0285)]
    nk = []; 
    for i in range(len(yol) - 1):
        for t in range(10): f = t / 10; nk.append(V(yol[i]).lerp(V(yol[i + 1]), f))
    for _ in range(6): nk = [nk[0]] + [(nk[i - 1] + nk[i] * 2 + nk[i + 1]) / 4 for i in range(1, len(nk) - 1)] + [nk[-1]]
    bo = [0]; [bo.append(bo[-1] + (nk[i] - nk[i - 1]).length) for i in range(1, len(nk))]; t = 0; i = 0; sira = 0
    while t < bo[-1]:
        while bo[i + 1] < t: i += 1
        c = nk[i].lerp(nk[i + 1], (t - bo[i]) / (bo[i + 1] - bo[i])); e = (nk[i + 1] - nk[i]).normalized(); yan = V((-e.y, e.x, 0)).normalized() if sira % 2 else V((0, 0, 1)); z_.boru([c + e * .0030 * math.cos(a) + yan * .0017 * math.sin(a) + V((0, 0, .0018)) for a in [2 * PI * q / 14 for q in range(14)]], .00055, P, 6, True); t += .0043; sira += 1
    z_.nesne(False)
saat(-.104, -.062, .0330, .038) if tip == "genis" else saat(-.050, .158, .0036, .031)
# dolma kalem
def kalem(x, y, aci, z=.0095):
    s = Orgu("kalem"); s.M = Matrix.Translation((x, y, z)) @ Matrix.Rotation(aci, 4, "Z"); g = duz("#2A070D", .12); s.donel([(0, -.072), (.0045, -.070), (.0058, -.062), (.0064, -.02), (.0066, .012), (.0060, .034), (.0050, .040)], g, 40, (0, 0, 0), "x"); s.donel([(.0067, .008), (.0071, .009), (.0071, .013), (.0067, .014)], P, 40, (0, 0, 0), "x"); s.donel([(.0066, -.02), (.0069, -.0195), (.0069, -.0165), (.0066, -.016)], P, 40, (0, 0, 0), "x"); s.donel([(.0050, .040), (.0042, .05), (.0040, .056)], duz("#120506", .2), 32, (0, 0, 0), "x")
    s.izgara([[(.054 + .024 * i / 10, (.0036 * (1 - i / 10) ** .8) * math.sin(t), .0035 * math.cos(t) * (1 - i / 14) - .0) for t in [-1.3 + 2.6 * j / 8 for j in range(9)]] for i in range(11)], P); return s.nesne(False)
# büyüteç
def buyutec(x, y, aci, r=.047):
    s = Orgu("buyutec"); s.M = Matrix.Translation((x, y, .0036)) @ Matrix.Rotation(aci, 4, "Z"); s.boru([(r * math.cos(a), r * math.sin(a), .006) for a in [2 * PI * i / 80 for i in range(80)]], .0044, P, 14, True); s.donel([(0, .0032), (r * .5, .0038), (r * .96, .006), (r * .5, .0082), (0, .0088)], cam(), 72); s.donel([(.0035, .0), (.0052, .004), (.0045, .014), (.0062, .018), (.0062, .022), (.0074, .026), (.0088, .06), (.0082, .095), (.006, .104), (.0, .107)], ceviz(1.1, "x"), 32, (r + .003, 0, .008), "x"); s.donel([(.0064, .018), (.0070, .0185), (.0070, .0235), (.0064, .024)], P, 32, (r + .003, 0, .008), "x"); return s.nesne(False)
def yaprak2(x, y, z, aci, b, c):
    s = Orgu("yaprak"); s.M = Matrix.Translation((x, y, z)) @ Matrix.Rotation(aci, 4, "Z") @ Matrix.Rotation(R.uniform(-.15, .15), 4, "X"); P_ = []
    for i in range(15):
        t = i / 14; g = b * .33 * math.sin(PI * t ** .8) * (1 + .12 * (i % 2)); P_.append([(b * (t - .5), g * v, .004 * v * v + .005 * (t - .5) ** 2 * 4 + .0006 * math.sin(t * 20)) for v in (-1, -.5, 0, .5, 1)])
    s.izgara(P_, duz(c, .55)); s.boru([(b * (t - .5), 0, .0005) for t in (0, .5, 1, 1.28)], [.0004, .0007, .0009, .0008], duz("#3A1210", .6), 6); return s.nesne(False)
if tip == "genis":
    kalem(.285, -.055, 1.25); buyutec(-.325, .072, -1.05); c = (.335, .115)
    H = Orgu("hokka"); H.donel([(0, 0), (.030, 0), (.034, .004), (.034, .034), (.028, .042), (.015, .046), (.014, .056), (.0125, .056), (.0125, .044), (0, .040)], cam(), 48, (*c, .003)); H.donel([(0, .004), (.029, .004), (.0305, .008), (.0305, .030), (0, .030)], duz("#1A0508", .05), 48, (*c, .003)); H.donel([(.0165, .050), (.0185, .050), (.0185, .058), (.0165, .058)], P, 48, (*c, .003)); H.nesne(False); H = Orgu("kapak"); H.donel([(0, 0), (.017, 0), (.0185, .002), (.0185, .012), (.016, .015), (.004, .016), (.003, .02), (.0045, .024), (0, .026)], P, 48, (c[0] + .052, c[1] - .048, .0034)); H.nesne(False)
    for a in ((-.36, -.135, .008, .5, .062, "#6E1224"), (-.312, -.165, .006, 2.3, .05, "#8A4A22"), (.375, -.14, .008, 4.0, .058, "#5A0F1E"), (.255, .19, .006, 1.1, .046, "#7A2A20")): yaprak2(*a)
    kz = kitap("yan", .036, .23, .165, "#7A4A28", None, .9); kz.matrix_world = Matrix.Translation((-.44, .205, .003)) @ Matrix.Rotation(.18, 4, "Z") @ Matrix.Translation((-.115, -.08, .018)) @ Matrix.Rotation(PI / 2, 4, "Y")
else:
    kalem(.062, .150, .30); yaprak2(.108, -.183, .006, 2.6, .040, "#8A4A22")
if tip == "dar": 
    for q_ in (bk, o, g_): q_.location.x = -.093; q_.location.y = -.040
dx, dy = (-.093, -.040) if tip == "dar" else (0, 0)
c = kamera((0, 0, 3.2), (0, 0, 0), 36 * 3.17 / max(GEN, BOY), EN); c.rotation_euler = (0, 0, 0)
isik("lamba", (-.56, .42, .34), (.05, 0, 0), .13, 11, "#FFE2BC"); isik("pencere", (.8, .6, .8), (.05, 0, 0), .5, 5.5, "#FFD2B0"); isik("dolgu", (0, -.6, 1.6), (0, 0, 0), 1.5, 4.0, "#EFC4B4")
bpy.context.view_layer.update(); a = izdus((dx + .024, (gy + dy - .006) if DAR else dy + h / 2 - .03, .032)); b = izdus((dx + w - .018, dy - h / 2 + (.006 if DAR else .028), .032)); json.dump({"oran": GEN / BOY, "sayfa": [a[0], a[1], round(b[0] - a[0], 3), round(b[1] - a[1], 3)]}, open(ck.replace(".png", ".json"), "w")); ciz(ck)
