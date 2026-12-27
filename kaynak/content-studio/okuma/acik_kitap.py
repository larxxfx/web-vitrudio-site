"""Rehber yazısının içi: açık, boş deri kitap. acik_kitap.py CIKTI.png genis|tek|masa EN ORNEK [renk]  -> png + json (sayfa dikdörtgenleri, görselin yüzdesi)
Kamera paralel izdüşümlü ve 17 derece eğik: sayfalar tam dikdörtgen kalır, kitabın alt kenarı ve kalınlığı görünür. Yazı görselde değil, sayfadadır."""
import sys, os, json; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oda import *
RENK = dict(bordo="#5E1222", taba="#6A3E20", krem="#B59A6C", yesil="#3C3A22", koyu="#3A2117")
ck, tip, EN, ORN = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]); renk = RENK[sys.argv[5] if len(sys.argv) > 5 else "bordo"]; TEK = tip == "tek"
w, h = (.168, .268) if TEK else (.204, .262); GEN, BOY = (.186, .345) if TEK else (.62, .40); EG = math.radians(17); R = random.Random(5)
S = basla(EN, round(EN * BOY / GEN), ORN, ("#3A1A20", .30), .30)
@malz("sayfa")
def sayfa(n, w, h):
    p = n.n("TexCoord").outputs["Object"]; x = n.n("SeparateXYZ", {"Vector": p}); f = lambda a, b, op: n.n("Math", {0: a, 1: b}, operation=op).outputs[0]
    ku = f(f(f(x.outputs[0], 0, "ABSOLUTE"), w, "DIVIDE"), 5.0, "POWER"); kv = f(f(f(x.outputs[1], 0, "ABSOLUTE"), h / 2, "DIVIDE"), 7.0, "POWER"); g = n.gurultu(16, 6, .65, n.konum()); lek = n.gurultu(70, 3, .7, n.konum())
    k = f(f(f(ku, kv, "ADD"), .75, "MULTIPLY"), n.ara(g, .35, .8, 0, .32), "ADD"); r = n.kar(n.ara(k, 0, 1.1), hx("#F0E6CF"), hx("#C9A877")); n.renk(n.kar(n.ara(lek, .68, .80, 0, .22), r, hx("#9A6E3E")))
    n.koy(Roughness=.88, Normal=n.kabart(n.gurultu(620, 4, .6, n.konum()), .16, .00025))
md = deri("#24060F", 0.0); md.node_tree.nodes["Principled BSDF"].inputs["Coat Weight"].default_value = 0; md.node_tree.nodes["Principled BSDF"].inputs["Specular IOR Level"].default_value = .22
M = Orgu("masa"); M.kutu(-1, 1, -.8, .8, -.02, 0, md); M.nesne(False)
def yuk(u, s=1.0): return .0066 + .036 * s * (1 - math.exp(-max(0, u) * 11)) * (1 - .40 * u ** 1.7)
if tip != "masa":
    B = Orgu("kitap"); L, Y = deri(renk, .8), yaldiz(); kg = sayfa(w, h); ke = [duz(c, .9) for c in ("#E6D6B4", "#D3BE96", "#B79C70", "#DCC9A2", "#9C7F55")]; n, m = 56, 18; pay = .0135
    for yon in (-1, 1):
        a, b = sorted((yon * .0045, yon * (w + pay))); B.kutu(a, b, -h / 2 - pay, h / 2 + pay, .0016, .0054, L, .0013)
        q = pay * .22                                                         # kapak kenarında ince yaldız
        for x0, x1, y0, y1 in ((yon * (w + pay - q), yon * (w + pay - q - .0006), -h / 2 - pay + q, h / 2 + pay - q), (yon * .006, yon * (w + pay - q), -h / 2 - pay + q, -h / 2 - pay + q + .0006), (yon * .006, yon * (w + pay - q), h / 2 + pay - q - .0006, h / 2 + pay - q)): B.kutu(min(x0, x1), max(x0, x1), y0, y1, .0053, .00555, Y)
    B.kutu(-.006, .006, -h / 2 - pay, h / 2 + pay, .0008, .0044, L, .0012)
    KAT = 58
    for yon, s in ((-1, .90), (1, 1.0)):
        ust = yuk(1, s)
        for t in range(KAT):                                                  # sayfa sayfa kenar: her yaprak bir tel kalınlığında, biraz içeride ya da dışarıda
            f0, f1 = t / KAT, (t + 1) / KAT; eg = lambda f: (.0095 * (1 - f) ** 1.15, .0042 * (1 - f)); j_ = R.uniform(-.00045, .00045) + (.0009 if R.random() < .05 else 0); dd = {f0: (eg(f0)[0] + j_, eg(f0)[1] + j_), f1: (eg(f1)[0] + j_ - .0001, eg(f1)[1] + j_ - .0001)}; mt = ke[int(R.random() ** 1.5 * 5)]
            z = lambda u, f: .0056 + (yuk(u, s) - .0056) * f
            B.izgara([[(yon * (w + dd[f][0]), y * (h / 2 + dd[f][1]), z(1, f)) for f in (f0, f1)] for y in (-1, 0, 1)], mt, False)
            for e in (-1, 1): B.izgara([[(yon * (w + dd[f][0]) * i / 20, e * (h / 2 + dd[f][1]), z(i / 20, f)) for f in (f0, f1)] for i in range(21)], mt, False)
        def yaprak(dz, kis, kiv, dal): return [[(yon * (w - kis) * i / n, (-h / 2 + h * j / m) * (1 - kis), yuk(i / n, s) + dz + kiv * max(0, i / n - .62) ** 2 * (1 + dal * math.sin(j * .55 + yon))) for j in range(m + 1)] for i in range(n + 1)]
        B.izgara(yaprak(0, 0, 0, 0), kg); B.izgara(yaprak(.0004, .0008, .006, .3), kg); B.izgara(yaprak(.0009, .0004, .013, .35), kg)
    B.nesne(False)
    K = Orgu("kurdele"); yol = []
    for i in range(61):
        t = i / 60; y = h / 2 - t * (h + .062); d = max(0, -y - h / 2) ; x = .0012 + .0012 * math.sin(t * 6) + (.05 * d if d else 0) + .010 * math.sin(d * 34) * (d > 0); z = .0128 if d <= 0 else max(.0010, .0128 - d * .9); yol.append((x, y, z))
    K.izgara([[(x + .0034 * u, y + (.004 * (abs(u) - 1) if i == 60 else 0), z + .0005 * math.sin(i * .5 + u)) for u in (-1, -.5, 0, .5, 1)] for i, (x, y, z) in enumerate(yol)], deri("#470A1A", .1)); K.nesne(False)
c = kamera((0, 0, 1), (0, 0, 0), 50, EN); c.data.type = "ORTHO"; c.data.ortho_scale = max(GEN, BOY); mx = GEN / 2 - .0125 if TEK else 0
yon_ = V((0, -math.sin(EG), math.cos(EG))); my = -.004 if TEK else -.002; c.location = V((mx, my, 0)) + yon_ * 2; c.rotation_euler = (EG, 0, 0)
isik("lamba", (-.50, .46, .50), (.02, .0, 0), .16, 19 if not TEK else 15, "#FFDDB0"); isik("dolgu", (.45, -.75, .55), (0, -.02, 0), .5, 6.5, "#F6CFAE"); isik("tepe", (0, .1, 1.6), (0, 0, 0), .8, 5, "#FFE9D0")
bpy.context.view_layer.update(); J = {"oran": GEN / BOY}
for ad, x0, x1, s in (("sol", -w, 0, .9), ("sag", 0, w, 1.0)): a = izdus((x0, h / 2, yuk(1, s) + .002)); b = izdus((x1, -h / 2, yuk(1, s) + .002)); J[ad] = [a[0], a[1], round(b[0] - a[0], 3), round(b[1] - a[1], 3)]
a = izdus((-w - .0135, h / 2 + .0135, .004)); b = izdus((w + .0135, -h / 2 - .0135, .002)); J["kitap"] = [a[0], a[1], round(b[0] - a[0], 3), round(b[1] - a[1], 3)]
json.dump(J, open(ck.replace(".png", ".json"), "w")); ciz(ck)
