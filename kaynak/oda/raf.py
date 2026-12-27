"""Son yayınlar kitaplığı. raf.py CIKTI.png EN ORNEK [--blend YOL] [--bos: iki grup kitap olmadan, çekilen cildin yeri için]   -> CIKTI.png ve CIKTI.json (kitap ve çekmece yerleri, görselin yüzdesi)"""
import sys, os, json; sys.path.insert(0, os.path.dirname(__file__))
from oda import *
ck, EN, ORN = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); GEN, BOY = 1.42, .71; S = basla(EN, round(EN * BOY / GEN), ORN, ("#3A1A20", .22), .35); R = random.Random(7)
# sıra: dergi yazıları bordo, rehberler serilerine göre
D = [("d1", .078, .345, "#5A0F1E", None), ("d2", .096, .362, "#6A1626", "#2A070D"), ("d3", .072, .330, "#4A0C18", None), ("d4", .082, .352, "#641322", "#2A070D"), ("d5", .086, .338, "#54101D", None)]
G = [("r1", .074, .335, "#7A4A28", "#3A0B14"), ("r2", .080, .356, "#C9B083", "#5A0F1E"), ("r3", .070, .326, "#3C3A22", None), ("r4", .090, .348, "#8A5A33", "#3A0B14"), ("r5", .084, .360, "#3A2117", None), ("r6", .078, .332, "#BFA478", "#5A0F1E")]
Z0, ZY = .175, .435; yer = {"kitap": {}, "cekmece": {}}
A = Orgu("dolap"); cx, cz, cy = ceviz(1.0, "x"), ceviz(1.0, "z"), ceviz(.55, "z"); DR = .34
A.kutu(-1.4, 1.4, DR, DR + .02, 0, 1.0, cy); A.kutu(-1.4, 1.4, -.02, DR, Z0 - .026, Z0, cx, .003); A.kutu(-1.4, 1.4, -.02, DR, Z0 + ZY, Z0 + ZY + .03, cx, .003)
for z, y in ((Z0 - .013, -.026), (Z0 + ZY + .015, -.026)): A.boru([(-1.4, y, z), (0, y, z), (1.4, y, z)], .0065, cx)
for x in (-.70, .70):
    A.kutu(x - .042, x + .042, -.034, DR, -.05, .75, cz, .004)
    for dx in (-.022, 0, .022): A.boru([(x + dx, -.035, .02), (x + dx, -.035, .56)], .0052, cz, 10)
    A.kutu(x - .052, x + .052, -.046, 0, -.05, .012, cz, .004); A.kutu(x - .05, x + .05, -.044, 0, .572, .592, cz, .003)
A.nesne(False)
K_ = Orgu("saçak"); 
for i in range(60): x = -1.4 + i * .048; K_.kutu(x, x + .028, -.040, -.02, Z0 + ZY + .034, Z0 + ZY + .056, ceviz(1.0, "z"), .002)
K_.kutu(-1.4, 1.4, -.055, DR, Z0 + ZY + .058, Z0 + ZY + .078, ceviz(1.0, "x"), .003); K_.kutu(-1.4, 1.4, -.03, DR, Z0 + ZY + .03, Z0 + ZY + .058, ceviz(.8, "x")); K_.nesne(False)
def diz(L, x, bos=.0012):
    for ad, w, h, c, e in L:
        o = kitap(ad, w, h, .235, c, e, R.uniform(.7, 1.0)); y = -.004 + R.uniform(-.006, .012); o.location = (x + w / 2, y + .02, Z0 + .0002); o.rotation_euler = (0, R.uniform(-.004, .004), 0); yer["kitap"][ad] = (x + w / 2, y + .02 - w * .17, w, h); x += w + bos + R.uniform(0, .0015)
    return x
x = diz(D, -.475); x += .175; diz(G, x)
bos0 = x - .175                                                                # iki grup arasında kum saati ve yatık kitaplar
def yatik(ad, w, h, d, c, z, x, aci, y=.16):
    o = kitap(ad, w, h, d, c, None, .8); o.matrix_world = Matrix.Translation((x, y, z)) @ Matrix.Rotation(aci, 4, "Z") @ Matrix.Translation((-h / 2, -d / 2, w / 2)) @ Matrix.Rotation(PI / 2, 4, "Y") @ Matrix.Identity(4); return o
def kumsaati(x, y, z, k=1.0):
    o = Orgu("kumsaati"); P = pirinc(); W = ceviz(1.2, "z"); r = .044 * k; H = .185 * k
    for a in (0, H - .012): o.donel([(0, a), (r, a), (r * 1.06, a + .003), (r * 1.06, a + .009), (r, a + .012), (0, a + .012)], W, 48, (x, y, z)); o.donel([(r * 1.05, a + .004), (r * 1.09, a + .006), (r * 1.05, a + .008)], P, 48, (x, y, z))
    for i in range(3): t = 2 * PI * i / 3 + .5; q = (x + r * .86 * math.cos(t), y + r * .86 * math.sin(t)); o.donel([(.0028, .012), (.0042, H * .2), (.0024, H * .3), (.0052, H * .5), (.0024, H * .7), (.0042, H * .8), (.0028, H - .012)], P, 14, (*q, z))
    b = [(.030, .014), (.033, .03), (.031, .055), (.020, .078), (.0035, .0925), (.020, .107), (.031, .13), (.033, .155), (.030, .171)]; o.donel([(a * k, c * k) for a, c in b], cam(), 48, (x, y, z)); o.donel([(0, .0145 * k), (.0290 * k, .0145 * k), (.0315 * k, .03 * k), (.029 * k, .036 * k), (.012 * k, .046 * k), (0, .052 * k)], duz("#B9824A", .9), 40, (x, y, z)); o.donel([(.002 * k, .094 * k), (.018 * k, .108 * k), (.026 * k, .118 * k), (.02 * k, .121 * k), (0, .117 * k)], duz("#B9824A", .9), 40, (x, y, z)); o.donel([(.0008, .05 * k), (.0008, .094 * k)], duz("#B9824A", .9), 6, (x, y, z)); return o.nesne()
m = (bos0 + x) / 2; yatik("y1", .034, .150, .20, "#3A2117", Z0, m, .05); yatik("y2", .028, .138, .19, "#8A5A33", Z0 + .0345, m - .003, -.06); kumsaati(m, .075, Z0 + .063, .98)
def kure(x, y, z, r=.075):
    o = Orgu("kure"); P = pirinc(); W = ceviz(1.2, "z"); T = Matrix.Translation((x, y, z)); o.donel([(0, 0), (.058, 0), (.062, .006), (.05, .014), (.03, .02), (.012, .03), (.009, .05), (.014, .058), (.008, .066), (.006, .075)], W, 48, (x, y, z)); c = (x, y, z + .075 + r + .008)
    o.boru([(c[0] + (r + .009) * math.sin(a), c[1], c[2] + (r + .009) * math.cos(a)) for a in [2 * PI * i / 64 for i in range(64)]], .0032, P, 10, True); ob = o.nesne()
    m = bpy.data.materials.new("kure"); n = N(m); import urllib; im = bpy.data.images.load(os.path.join(os.path.dirname(__file__), "dunya.png")); t = n.n("TexImage", {"Vector": n.n("TexCoord").outputs["UV"]}); t.image = im; n.renk(t.outputs[0]); n.koy(Roughness=.34, Coat_Weight=.5, Coat_Roughness=.12); bpy.ops.mesh.primitive_uv_sphere_add(segments=96, ring_count=48, radius=r, location=c, rotation=(.0, .41, -.9)); s = bpy.context.object; s.data.materials.append(m); s.data.shade_smooth(); return ob
kure(-.572, .11, Z0)
# çekmeceler: sekiz araç türü
C = Orgu("cekmece"); n = 8; gen = 1.316 / n; P = pirinc(); 
for i in range(n):
    a = -.658 + i * gen; b = a + gen; z0, z1 = .016, Z0 - .034; C.kutu(a + .004, b - .004, -.012, .05, z0, z1, ceviz(1.15, "x"), .0025); C.kutu(a + .013, b - .013, -.0165, -.010, z0 + .009, z1 - .009, ceviz(1.35, "x"), .002)
    mx = (a + b) / 2; e, y0 = .052, z0 + .060; C.kutu(mx - e, mx + e, -.0178, -.0162, y0, y0 + .038, kagit()); 
    for q in ((mx - e - .004, mx + e + .004, y0 - .004, y0 + .001), (mx - e - .004, mx + e + .004, y0 + .037, y0 + .042), (mx - e - .004, mx - e + .001, y0 - .004, y0 + .042), (mx + e - .001, mx + e + .004, y0 - .004, y0 + .042)): C.kutu(q[0], q[1], -.0208, -.0160, q[2], q[3], P, .0008)
    C.donel([(0, 0), (.009, 0), (.009, .002), (.004, .004), (.0035, .010), (.0085, .015), (.009, .019), (.006, .023), (0, .0242)], P, 28, (mx, -.0165, z0 + .033), "y") if False else C.donel([(0, -.0242), (.006, -.023), (.009, -.019), (.0085, -.015), (.0035, -.010), (.004, -.004), (.009, -.002), (.009, 0)], P, 28, (mx, -.0165, z0 + .032), "y")
    yer["cekmece"][i] = (mx, -.0178, e, y0)
C.kutu(-1.4, 1.4, .0, .3, -.05, .015, ceviz(.8, "x"), .002); C.nesne(False)
for s_ in (-1, 1):                                                            # yan gözler
    x = s_ * .752 if s_ > 0 else -1.28
    for i in range(7): w = R.uniform(.05, .085); o = kitap(f"yan{s_}{i}", w, R.uniform(.3, .37), .23, R.choice(["#5A0F1E", "#7A4A28", "#3A2117", "#3C3A22"]), None, .7); o.location = (x + w / 2, .02, Z0); x += w + .002
c = kamera((0, -6.2, .385), (0, 0, .355), 36 * 6.2 / GEN, EN); c.data.lens = 36 * 6.185 / GEN; c.rotation_euler = (PI / 2, 0, 0); c.location.z = .345
isik("lamba", (-.42, -.95, 1.0), (-.15, .05, .27), .28, 24, "#FFCB92"); isik("sag", (.95, -1.2, .9), (.35, .1, .3), .35, 13, "#FFC79A"); isik("dolgu", (0, -2.6, .1), (0, 0, .3), 1.8, 3.4, "#E8A79A"); isik("raf", (0, .02, Z0 + ZY - .004), (0, .06, 0), 1.2, 1.5, "#FFC07A", "RECTANGLE", .03)
bpy.context.view_layer.update(); J = {"oran": GEN / BOY, "kitap": {}, "cekmece": []}
for ad, (x, y, w, h) in yer["kitap"].items(): a = izdus((x - w / 2, y + w * .10, Z0 + h)); b = izdus((x + w / 2, y + w * .10, Z0)); J["kitap"][ad] = [a[0], a[1], round(b[0] - a[0], 3), round(b[1] - a[1], 3)]
for i, (mx, y, e, z) in yer["cekmece"].items(): a = izdus((mx - e, y, z + .038)); b = izdus((mx + e, y, z)); J["cekmece"].append([a[0], a[1], round(b[0] - a[0], 3), round(b[1] - a[1], 3)])
json.dump(J, open(ck.replace(".png", ".json"), "w"), indent=1)
if "--blend" in sys.argv: bpy.ops.wm.save_as_mainfile(filepath=sys.argv[sys.argv.index("--blend") + 1])
if "--bos" in sys.argv:
    for ad in yer["kitap"]: bpy.data.objects[ad].hide_render = True
ciz(ck)
