"""Rehberler: kubbeli arşiv salonu. salon.py CIKTI.png genis|dar EN ORNEK  -> png + json (beş kemerin yeri, görselin yüzdesi)
MOD ortam değişkeni web katmanlarını üretir: arka (öndekiler gizli), pay (ışık payları), yakin0..4 (kemerin önü), orgu (web için sade ağ). Bkz. salon_web.sh"""
import sys, os, json; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oda import *
ck, tip, EN, ORN = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]); GENIS = tip == "genis"; BOY = round(EN * (.5 if GENIS else 1.24)); S = basla(EN, BOY, ORN, ("#2A1418", .10), .30); R = random.Random(11); S.cycles.max_bounces = 7
MOD = os.environ.get("MOD", ""); ONDE = []; CILT = []
R0, NB = 7.0, 12; W = 2 * R0 * math.tan(PI / NB); Z1, Z2, Z3 = 3.75, 4.35, 7.05
def m(ad, c, p, me=0.0): x = bpy.data.materials.get(ad) or bpy.data.materials.new(ad); n = N(x); q = n.n("TexNoise", {"Vector": n.n("TexCoord").outputs["Object"], "Scale": 1.6, "Detail": 8}); a = hx(c); mx = n.n("Mix"); mx.data_type = "RGBA"; mx.inputs[6].default_value = [v * .72 for v in a[:3]] + [1]; mx.inputs[7].default_value = [min(1, v * 1.12) for v in a[:3]] + [1]; n.nt.links.new(q.outputs[0], mx.inputs[0]) if hasattr(n, "nt") else x.node_tree.links.new(q.outputs[0], mx.inputs[0]); n.renk(mx.outputs[2]); n.koy(Roughness=p, Metallic=me); return x
TAS, KOYU, CEV, CEVK, PIR, MER = m("tas", "#C9B391", .62), m("tas2", "#A88F6E", .7), ceviz(.5, "z"), ceviz(.35, "x"), pirinc(), mermer()
BOR = mermer("#4A101A", "#8A4A4A"); KRE = mermer("#C4AE8C", "#8E7758"); ACK = mermer("#DCCDB2", "#A08C70"); KIT = [deri(c, a_) for c, a_ in (("#4E1420", .35), ("#5E1A28", .5), ("#6B4630", .6), ("#B9A27C", .55), ("#35231B", .4), ("#38392A", .5), ("#7C5638", .65), ("#3A1219", .4))]; ETK = [deri("#241512", .3), deri("#5A1622", .3), deri("#2E3326", .3)]; SAY = duz("#C9B48E", .9); YAL = yaldiz()
def isl(c, g):
    x = bpy.data.materials.new("isik"); x.use_nodes = True; b = x.node_tree.nodes["Principled BSDF"]; b.inputs["Emission Color"].default_value = hx(c); b.inputs["Emission Strength"].default_value = g; return x
DUV = m("duvar", "#4C101B", .75); LMB = isl("#FFC98A", 7)
def cilt(o, x, w, y, ya, z, h, m):
    """raftaki cilt: yuvarlak sırt, kapak taşması, sırtta bantlar ve yaldız"""
    n = 7; bel = min(.014, w * .30); fk = lambda t, dz: [(x + w / 2 - (w / 2 + t) * math.cos(PI * i / n), y + bel - (bel + t) * math.sin(PI * i / n), z + dz) for i in range(n + 1)]
    o.izgara([fk(-.0015, 0), fk(0, .003), fk(0, h - .003), fk(-.0015, h)], m); o.kutu(x, x + .0025, y + bel, ya, z, z + h, m); o.kutu(x + w - .0025, x + w, y + bel, ya, z, z + h, m); o.kutu(x + .002, x + w - .002, y + bel * .6, ya - .004, z + .003, z + h - .005, SAY)
    r_ = random.Random(round(x * 9973 + z * 7919 + w * 1e5)); b = r_.random(); bn = (.14, .32, .50, .68, .86) if b < .55 else (.16, .82)
    if w > .03: [o.izgara([fk(0, h * q - .003), fk(.0022, h * q - .0018), fk(.0022, h * q + .0018), fk(0, h * q + .003)], m) for q in bn]
    for q in (bn if b < .3 else (bn[0], bn[-1])):
        for u in (-.0065, .0065): o.izgara([fk(.0006, h * q + u - .0009), fk(.0006, h * q + u + .0009)], YAL)
    if w > .036 and b > .4: e = r_.choice(ETK); q = .74 if b < .55 else .66; o.izgara([fk(.0007, h * (q - .055)), fk(.0007, h * (q + .055))], e); [o.izgara([fk(.0010, h * (q + u) - .0008), fk(.0010, h * (q + u) + .0008)], YAL) for u in (-.045, .045)]
def goz(k):
    """bir göz: altta kemerli kitaplık, üstte galeri katı"""
    a = PI / 2 - 2 * PI * k / NB; T = Matrix.Rotation(a - PI / 2, 4, "Z") @ Matrix.Translation((0, R0 * math.cos(0), 0)); o = Orgu(f"goz{k}"); o.M = T; su = Orgu(f"sutun{k}"); su.M = T; kk = Orgu(f"korkuluk{k}"); kk.M = T; hw = W / 2; r, zs, d = 1.16, 2.18, .46   # yerel: x yana, y dışarı (duvarın arkası +), z yukarı
    kem = [(-r, .32)] + [(-r, zs)] + [(-r * math.cos(PI * i / 28), zs + r * math.sin(PI * i / 28)) for i in range(1, 28)] + [(r, zs), (r, .32)]; dis = [(-hw, .32), (-hw, zs)] + [(max(-hw, min(hw, -hw * 1.35 * math.cos(PI * i / 28))), Z1 if 5 < i < 23 else zs + (Z1 - zs) * min(1, i / 6 if i < 14 else (28 - i) / 6)) for i in range(1, 28)] + [(hw, zs), (hw, .32)]
    o.izgara([[(x, 0, z), (u, 0, v)] for (x, z), (u, v) in zip(kem, dis)], DUV, False); o.izgara([[(x, 0, z), (x, d, z)] for x, z in kem], KOYU, True)
    sil = [(0, .0), (-.05, .02), (-.05, .10), (-.02, .14), (0, .15)]; o.izgara([[(x * (1 + q / r), y, z if z <= zs else zs + (z - zs) * (1 + q / r)) for y, q in sil] for x, z in kem], TAS, True)
    o.kutu(-hw, hw, -.08, .5, 0, .32, KOYU, .01); o.kutu(-.13, .13, -.12, .02, zs + r - .04, zs + r + .34, TAS, .02)                                  # süpürgelik, kilit taşı
    def raf(x0, x1f, z0, z1, dy, kat):
        h = (z1 - z0) / kat; o.kutu(-x0, x0, dy + .32, dy + .34, z0, z1, CEVK)
        for i in range(kat):
            zz = z0 + i * h; xm = x1f(zz + h * .82)
            if xm < .25: continue
            o.kutu(-x1f(zz), x1f(zz), dy, dy + .32, zz - .028, zz, CEVK, .004); xs = -xm + .03
            for bol in (-.42, .42): (o.kutu(bol * x0 - .015, bol * x0 + .015, dy, dy + .32, zz, zz + h - .028, CEVK) if xm > .5 * x0 else None)
            while xs < xm - .07:
                w = R.uniform(.028, .062); hh = h * R.uniform(.62, .84); mt = KIT[int(R.random() ** 1.3 * 8)]; ge = R.uniform(.02, .06)
                if abs(abs(xs + w / 2) - .42 * x0) < .045: xs += .05; continue
                if R.random() < .035: xs += R.uniform(.06, .18); continue
                CILT.append((k, 0 if z0 < 1 else 1, xs, dy + ge, zz, w - .002, hh))
                if MOD == "orgu": xs += w; continue
                cilt(o, xs, w - .002, dy + ge, dy + .26, zz, hh, mt)
                xs += w
    raf(r - .02, lambda z: r - .02 if z < zs else math.sqrt(max(0, r * r - (z - zs) ** 2)) - .02, .36, zs + r, .12, 8)
    o.kutu(-hw, hw, -.10, .5, Z1, Z1 + .16, TAS, .01); o.kutu(-hw - .02, hw + .02, -.24, .5, Z1 + .16, Z1 + .30, TAS, .02); o.kutu(-hw - .04, hw + .04, -.36, .5, Z1 + .30, Z1 + .40, TAS, .015); [o.kutu(-hw + (i + .3) * W / 15, -hw + (i + .75) * W / 15, -.30, -.2, Z1 + .19, Z1 + .29, TAS) for i in range(15)]
    o.kutu(-hw, hw, -.34, .5, Z2 - .08, Z2, KOYU)                                                                                                 # galeri döşemesi ve korkuluk
    for i in range(22): x = -hw + (i + .5) * W / 22; kk.donel([(.012, 0), (.020, .05), (.010, .16), (.022, .32), (.010, .52), (.018, .70), (.012, .78)], PIR, 8, (x, -.28, Z2))
    kk.kutu(-hw, hw, -.32, -.24, Z2 + .78, Z2 + .84, CEV, .012); kk.kutu(-hw, hw, -.30, -.26, Z2, Z2 + .03, PIR)
    o.kutu(-hw, -1.42, .1, .5, Z2, Z3, DUV); o.kutu(1.42, hw, .1, .5, Z2, Z3, DUV); raf(1.42, lambda z: 1.42, Z2 + .05, Z3 - .25, .16, 6); o.kutu(-1.42, 1.42, .1, .5, Z3 - .25, Z3, DUV); [o.kutu(q - .05, q + .05, .06, .2, Z2, Z3 - .2, TAS, .01) for q in (-1.45, 1.45)]; o.kutu(-1.5, 1.5, .05, .2, Z3 - .28, Z3 - .18, TAS, .01)
    o.kutu(-hw, hw, -.02, .5, Z3, Z3 + .14, TAS, .01); o.kutu(-hw - .03, hw + .03, -.16, .5, Z3 + .14, Z3 + .32, TAS, .02)
    for s, zb, zu, rr in ((-1, .0, Z1, .215), (-1, Z2, Z3, .15)):                                                                                    # köşe sütunları
        H = zu - zb; c = (s * hw, -.20 if zb == 0 else -.02, zb); mt = MER if zb == 0 else TAS; su.kutu(c[0] - rr * 1.45, c[0] + rr * 1.45, c[1] - rr * 1.45, c[1] + rr * 1.45, zb, zb + .12, TAS, .01)
        su.donel([(rr * 1.35, .12), (rr * 1.42, .16), (rr * 1.3, .21), (rr * 1.12, .24), (rr * 1.2, .29), (rr, .33), (rr * .985, H * .4), (rr * .87, H - .30), (rr * .95, H - .28), (rr * .88, H - .25), (rr * 1.05, H - .20), (rr * 1.3, H - .12)], mt, 40, c)
        for u in (-1, 1): su.donel([(0, -rr * 1.25), (rr * .42, -rr * 1.2), (rr * .30, 0), (rr * .42, rr * 1.2), (0, rr * 1.25)], TAS, 20, (c[0] + u * rr * 1.05, c[1], zb + H - .15), "y")
        su.kutu(c[0] - rr * 1.5, c[0] + rr * 1.5, c[1] - rr * 1.5, c[1] + rr * 1.5, zb + H - .08, zb + H, TAS, .01)
    if abs(k) < 4: su.boru([(-hw, -.42, 2.35), (-hw, -.58, 2.30), (-hw, -.62, 2.42)], .014, PIR, 10); su.donel([(.035, 0)] + [(.094 * math.sin(t), .098 - .098 * math.cos(t)) for t in [.38 + (PI - .38) * i / 12 for i in range(13)]], LMB, 56, (-hw, -.62, 2.43))
    o.nesne(False); ONDE.extend([su.nesne(False), kk.nesne(False)]); return T
Ts = {k: goz(k) for k in range(-4, 5)}
# kubbe: kasetli, ortası açık
K = Orgu("kubbe"); zk = Z3 + .3; P = []; nk = NB * 2
prof = lambda t: (R0 * math.cos(t) * 1.02, zk + R0 * .92 * math.sin(t)); tt = [PI / 2 * .80 * i / 5 for i in range(6)]
K.donel([prof(PI / 2 * .8 * i / 30) for i in range(31)] + [(1.7, zk + R0 * .92 * math.sin(PI / 2 * .8) + .1)], KOYU, 96)
for i in range(nk):
    a = 2 * PI * (i + .5) / nk
    K.izgara([[((prof(t)[0] - q) * math.cos(a + s / max(prof(t)[0], .5)), (prof(t)[0] - q) * math.sin(a + s / max(prof(t)[0], .5)), prof(t)[1] - q * .4) for s, q in ((-.11, 0), (-.09, .14), (.09, .14), (.11, 0))] for t in [PI / 2 * .8 * j / 24 for j in range(25)]], TAS, False)
for t in tt[1:]: r_, z_ = prof(t); K.donel([(r_ + .02, z_ - .10), (r_ - .13, z_ - .12), (r_ - .15, z_ + .06), (r_ + .02, z_ + .10)], TAS, 96)
K.nesne(False)
# zemin: iki renk mermer, halka ve dilim
F = Orgu("zemin"); rs = [0, .9, 1.05, 2.3, 2.42, 4.2, 4.34, 6.0, 6.14, 8.4]
for j in range(9):
    for i in range(48):
        a0, a1 = 2 * PI * i / 48, 2 * PI * (i + 1) / 48; mt = BOR if j % 2 else (KRE if (i // 2 + j // 2) % 2 else ACK); F.yuz([(rs[j] * math.cos(a0), rs[j] * math.sin(a0), 0), (rs[j + 1] * math.cos(a0), rs[j + 1] * math.sin(a0), 0), (rs[j + 1] * math.cos(a1), rs[j + 1] * math.sin(a1), 0), (rs[j] * math.cos(a1), rs[j] * math.sin(a1), 0)] if rs[j] else [(0, 0, 0), (rs[1] * math.cos(a0), rs[1] * math.sin(a0), 0), (rs[1] * math.cos(a1), rs[1] * math.sin(a1), 0)], mt)
F.nesne(False)
# okuma masası, lambalar, açık kitaplar
mx, my = (.0, 1.3) if GENIS else (.0, 1.6); M = Orgu("masa"); M.donel([(0, 0), (.62, 0), (.66, .05), (.60, .11), (.30, .16), (.17, .24), (.14, .42), (.20, .52), (.16, .60), (.34, .68), (1.18, .715), (1.24, .73), (1.25, .765), (1.23, .78), (0, .78)], CEV, 96, (mx, my, 0)); M.donel([(0, .781), (1.02, .781), (1.02, .783), (0, .783)], deri("#4A101C", .4), 72, (mx, my, 0)); M.donel([(1.02, .781), (1.035, .784), (1.05, .781)], YAL, 96, (mx, my, 0))
for a in (.7, 2.45): lx, ly = mx + .62 * math.cos(a), my + .62 * math.sin(a); M.donel([(0, .78), (.09, .785), (.085, .80), (.02, .82), (.014, 1.10), (.03, 1.12), (0, 1.13)], PIR, 28, (lx, ly, 0)); M.donel([(.055, 1.24), (.15, 1.10), (.148, 1.10), (.05, 1.236)], isl("#FFC98A", 3.2), 40, (lx, ly, 0)); bpy.data.lights.new("l", "POINT"); L = bpy.data.objects.new("l", bpy.data.lights[-1]); L.data.energy = 14; L.data.color = hx("#FFC98A")[:3]; L.data.shadow_soft_size = .05; L.location = (lx, ly, 1.08); bpy.context.scene.collection.objects.link(L)
kg = kagit()
for bx, by, ac, s in ((-.20, -.62, .12, 1.35), (.55, -.42, -.35, 1.0)):
    for yon in (-1, 1): q = Matrix.Translation((mx + bx, my + by, .784)) @ Matrix.Rotation(ac, 4, "Z"); M.izgara([[q @ V((yon * .19 * s * i / 10, y_, .012 + .035 * min(1, i / 2.5) ** .5 * (1 - .5 * (i / 10) ** 2))) for y_ in (-.14 * s, .14 * s)] for i in range(11)], kg)
ONDE.append(M.nesne(False))
for x, y, z, w, h, c, a in ((-.62, .10, .784, .05, .30, "#5A0F1E", .3), (-.60, .10, .835, .04, .27, "#7A4A28", -.1), (.10, .55, .784, .045, .3, "#3A2117", 1.2)): b = kitap("m", w, h, .21, c, None, .6); ONDE.append(b); b.matrix_world = Matrix.Translation((mx + x, my + y, z)) @ Matrix.Rotation(a, 4, "Z") @ Matrix.Translation((-h / 2, -.1, w / 2)) @ Matrix.Rotation(PI / 2, 4, "Y")
# büyük yerküre: vitrindeki modelin aynısı
def getir(ad, k, yer, aci, mal):
    with bpy.data.libraries.load(f"/tmp/web/eser/{ad}.blend") as (a, b): b.objects = [q for q in a.objects]
    for q in b.objects:
        if q.type != "MESH": continue
        ONDE.append(q); bpy.context.scene.collection.objects.link(q); q.matrix_world = Matrix.Translation(yer) @ Matrix.Rotation(aci, 4, "Z") @ Matrix.Scale(k, 4) @ q.matrix_basis
        for i, t in enumerate(q.data.materials): q.data.materials[i] = mal.get(t.name.split(".")[0], PIR)
hr = bpy.data.materials.new("hrt"); n = N(hr); t = n.n("TexImage", {"Vector": n.n("TexCoord").outputs["UV"]}); t.image = bpy.data.images.load(os.path.join(os.path.dirname(os.path.abspath(__file__)), "dunya.png")); n.renk(t.outputs[0]); n.koy(Roughness=.3)
getir("yerkure", 5.2, (3.05, .35, 0) if GENIS else (1.75, .6, 0), 2.5, dict(ana=PIR, ahsap=CEV, harita=hr, cizgi=duz("#1a0e0c", .5)))
# tekerlekli merdiven
Lz = Ts[1]; G = Orgu("merdiven"); G.M = Lz
for s in (-.24, .24): G.boru([(.45 + s, -.95, 0), (.45 + s, .02, 3.05)], .026, CEV, 10)
for i in range(11): t = (i + 1) / 12; G.kutu(.45 - .24, .45 + .24, -.95 + .97 * t - .05, -.95 + .97 * t + .05, 3.05 * t - .012, 3.05 * t + .012, CEV)
G.boru([(-1.1, -.06, 3.02), (1.1, -.06, 3.02)], .016, PIR, 10); ONDE.append(G.nesne(False))
# havadaki toz: tepeden inen ışık görünür
bpy.ops.mesh.primitive_cylinder_add(radius=3.4, depth=16, location=(0, .4, 8.03)); hv = bpy.context.object; vm = bpy.data.materials.new("hava"); vm.use_nodes = True; vt = vm.node_tree; vt.nodes.clear(); vo = vt.nodes.new("ShaderNodeOutputMaterial"); vs_ = vt.nodes.new("ShaderNodeVolumeScatter"); vs_.inputs["Density"].default_value = .016; vs_.inputs["Color"].default_value = hx("#FFE8CC"); vs_.inputs["Anisotropy"].default_value = .35; vt.links.new(vs_.outputs[0], vo.inputs["Volume"]); hv.data.materials.append(vm)
# ışık: tepeden gün, raflarda sıcak
isik("tepe", (0, 0, zk + R0 * .92 + 1.2), (0, .6, 0), 2.6, 1150, "#FFE9CC"); isik("on", (0, -5.5, 5.2), (0, 3, 2.0), 3.5, 95, "#FFD6A8")
for k in range(-3, 4): p = Ts[k] @ V((0, -1.1, 3.3)); h = Ts[k] @ V((0, .3, 1.5)); isik(f"r{k}", p, h, .8, 30, "#FFC27E"); p = Ts[k] @ V((0, -.9, Z3 - .1)); h = Ts[k] @ V((0, .4, Z2 + .8)); isik(f"u{k}", p, h, .9, 30, "#FFC98C")
if GENIS: kamera((0, -6.5, 1.75), (0, 6.5, 3.62), 20, EN)
else: kamera((0, -5.9, 1.95), (0, 6.5, 3.35), 25, EN)
bpy.context.view_layer.update(); J = {"oran": EN / BOY, "kemer": {}}
for k in range(-2, 3): a = izdus(Ts[k] @ V((-1.16, -.05, 3.34))); b = izdus(Ts[k] @ V((1.16, -.05, .32))); u = izdus(Ts[k] @ V((0, -.36, Z1 + .2))); J["kemer"][k + 2] = [min(a[0], b[0]), a[1], abs(b[0] - a[0]), b[1] - a[1], u[0], u[1]]
json.dump(J, open(ck.replace(".png", ".json"), "w"))
if MOD: import salon_web; salon_web.yap(MOD, ck, globals())
else: ciz(ck)
