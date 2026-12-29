"""Bir mesajdan vitrine: kaydırdıkça ilerleyen anlatının sahnesi. Blender 5.3 (bpy, Cycles, işlemci).
T: 0 mesaj, 1 plan, 2 yerine oturan sayfa, 3 gece vitrini, 4 sipariş, 5 sabah.
Kullanım: python3 sahne.py <depo> <doku klasörü> <çıktı klasörü> <genis|dik> <en> <örnek> <T,T,...|a:b:n> [--sira k/n]"""
import sys, os, math, random, time
DEPO, D, C, BICIM, EN, ORNEK, TL = sys.argv[1:8]; EN, ORNEK = int(EN), int(ORNEK)
sys.path[:0] = [f"{DEPO}/.claude/skills/blender-studyo/scripts", f"{DEPO}/kaynak/satis3b"]
import numpy as np, bpy, studyo as s, cihaz as c
from mathutils import Vector, Matrix, Euler
random.seed(7); rng = np.random.default_rng(7)
def yum(a, b, x): x = min(1, max(0, (x-a)/(b-a))); return x*x*x*(x*(6*x-15)+10)
def kar(a, b, t): return a+(b-a)*t
s.temiz_sahne(); sc = bpy.context.scene
SG, SY = .36, .24; W, H = 1536, 1024

# ---- masa ve arkadaki duvar: tek parça, köşesiz
def masa():
    v, f = [], []; pr = [(-3, 0)]+[(1.5+.9*math.sin(a), .9-.9*math.cos(a)) for a in np.linspace(0, math.pi/2, 24)]+[(2.4, 5)]
    for y, z in pr: v += [(-6, y, z), (6, y, z)]
    f = [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(len(pr)-1)]
    me = bpy.data.meshes.new("Masa"); me.from_pydata(v, [], f); [setattr(p, "use_smooth", True) for p in me.polygons]
    o = bpy.data.objects.new("Masa", me); sc.collection.objects.link(o); return o
km = s.malzeme("Kagit", "#F4F3EF", 0, .82, **{"Specular IOR Level": .25}); N, L, B = c.dugum(km); mas = masa(); s.ata(mas, km)
ko = N.new("ShaderNodeTexCoord").outputs["Object"]
def n_(tip, **k):
    n = N.new(tip)
    for a, b in k.items(): setattr(n, a, b)
    return n
def islem(op, a, b=0.0, d=None, kis=False):
    n = n_("ShaderNodeMath", operation=op, use_clamp=kis)
    for i, x in enumerate((a, b, d)):
        if x is None: continue
        if hasattr(x, "links"): L.new(x, n.inputs[i])
        else: n.inputs[i].default_value = x
    return n.outputs[0]
g1 = n_("ShaderNodeTexNoise"); g1.inputs["Scale"].default_value = 900; g1.inputs["Detail"].default_value = 4; L.new(ko, g1.inputs["Vector"])
bu = n_("ShaderNodeBump"); bu.inputs["Strength"].default_value = .10; bu.inputs["Distance"].default_value = .0003; L.new(g1.outputs[0], bu.inputs["Height"]); L.new(bu.outputs[0], B.inputs["Normal"])
X0, X1, Y0, Y1 = -.36, .24, -.24, .16
mp = n_("ShaderNodeMapping"); mp.inputs["Location"].default_value = (-X0/(X1-X0), -Y0/(Y1-Y0), 0); mp.inputs["Scale"].default_value = (1/(X1-X0), 1/(Y1-Y0), 1); L.new(ko, mp.inputs["Vector"])
def dok(yol, veri=True, ara="Cubic"):
    t = n_("ShaderNodeTexImage", interpolation=ara, extension="CLIP"); t.image = bpy.data.images.load(yol, check_existing=True)
    if veri: t.image.colorspace_settings.name = "Non-Color"
    L.new(mp.outputs[0], t.inputs["Vector"]); return t.outputs[0]
ink, zam = dok(f"{D}/plan-ink.png"), dok(f"{D}/plan-zaman.png", ara="Closest")
PT = n_("ShaderNodeValue"); NAB = n_("ShaderNodeValue"); NG = n_("ShaderNodeValue")     # çizim anı, ışık nabzının yeri, nabız gücü
cizili = islem("MULTIPLY", ink, islem("LESS_THAN", zam, PT.outputs[0]))
mx = n_("ShaderNodeMix", data_type="RGBA"); mx.inputs[6].default_value = s.renk("#F4F3EF"); mx.inputs[7].default_value = s.renk("#650D20"); L.new(cizili, mx.inputs[0]); L.new(mx.outputs[2], B.inputs["Base Color"])
# nabız: 0,24'ten (sayfa) 0'a (telefon) akan ışık; geçtiği yerde iz kalır
hatta = islem("LESS_THAN", zam, .24); izli = islem("GREATER_THAN", zam, NAB.outputs[0]); bas = islem("SUBTRACT", 1, islem("MULTIPLY", islem("ABSOLUTE", islem("SUBTRACT", zam, NAB.outputs[0])), 22), None, True)
isik = islem("MULTIPLY", islem("MULTIPLY", cizili, hatta), islem("ADD", islem("MULTIPLY", izli, .30), bas))
B.inputs["Emission Color"].default_value = s.renk("#FFC27A"); L.new(islem("MULTIPLY", isik, NG.outputs[0]), B.inputs["Emission Strength"])

# ---- sayfa: alt kenarından dönen boş nesneye bağlı parçalar
men = bpy.data.objects.new("Mentese", None); men.location = (0, -SY/2, 0); sc.collection.objects.link(men)
PARCA = {"menu": (40, 13, 1499, 98, 22), "yer": (84, 378, 300, 414, 4), "ad": (84, 432, 790, 548, 6), "soz": (84, 556, 800, 678, 6), "metin": (84, 690, 660, 772, 6),
 "kesfet": (97, 793, 365, 853, 30), "siparis": (380, 793, 572, 853, 30), "foto": (944, 141, 1368, 847, 20), "boy": (996, 870, 1318, 1024, 4)}
kenar = s.malzeme("Kenar", "#F3ECDF", 0, .55); alt_k = s.malzeme("Bordo kenar", "#5B0C1D", 0, .32, **{"Coat Weight": .6, "Coat Roughness": .12}); ISIK = []
def yuz(ad, yol, puruz=.36):
    m = s.malzeme(ad, "#808080", 0, puruz, **{"Specular IOR Level": .35, "Coat Weight": .25, "Coat Roughness": .22}); n, l, b = c.dugum(m)
    t = n.new("ShaderNodeTexImage"); t.image = bpy.data.images.load(yol, check_existing=True); t.interpolation = "Cubic"; t.extension = "EXTEND"
    l.new(t.outputs[0], b.inputs["Base Color"]); l.new(t.outputs[0], b.inputs["Emission Color"]); ISIK.append(b.inputs["Emission Strength"]); return m
def plaka(ad, w, h, r, kal, yol, km_, col=sc.collection):
    kok = bpy.data.objects.new(ad, None); col.objects.link(kok); pah = min(.0006, kal*.25)
    g = c.loft(ad+" govde", [(w-2*pah, h-2*pah, r, 0), (w, h, r, pah), (w, h, r, kal-pah), (w-2*pah, h-2*pah, r, kal)], mat=km_, col=col)
    u = c.levha(ad+" yuz", w-2*pah, h-2*pah, r, kal+.00004, yuz(ad, yol), col); g.parent = u.parent = kok; return kok
KZ = .0065; zem = plaka("zemin", SG, SY, .004, KZ, f"{D}/zemin.png", alt_k); zem.parent = men
par = {}
for ad, (x0, y0, x1, y1, r) in PARCA.items():
    o = plaka(ad, (x1-x0)/W*SG, (y1-y0)/H*SY, max(r, 5)/W*SG, .0030, f"{D}/p-{ad}.png", kenar); o.parent = men
    par[ad] = (o, ((x0+x1)/2/W*SG-SG/2, SY-(y0+y1)/2/H*SY))
# ad: (giriş anı, asılı durduğu yükseklik, kayma x, y, eğim x, y, iniş anı)
YOL = {"menu": (1.10, .085, -.012, .040, -7, 4, 1.72), "foto": (1.16, .150, .050, .016, 9, -13, 1.80), "ad": (1.22, .112, -.030, .010, -9, 7, 1.86), "soz": (1.27, .078, -.010, -.004, 6, -5, 1.89),
 "yer": (1.24, .150, -.055, .020, -12, 10, 1.84), "metin": (1.31, .052, -.040, -.012, -6, 8, 1.92), "kesfet": (1.35, .090, -.050, -.034, 10, 9, 1.95), "siparis": (1.38, .068, .020, -.040, -9, -10, 1.98), "boy": (1.33, .070, .046, -.030, 8, -9, 1.94)}

GOM = {"menu": -.0022, "foto": -.0012, "kesfet": -.0010, "siparis": -.0014, "boy": -.0029, "ad": -.0029, "soz": -.0029, "yer": -.0029, "metin": -.0029}
# ---- zeytinler ve yapraklar
def zeytin_mat(i):
    m = s.malzeme(f"Zeytin{i}", "#7E8B2C", 0, .22, **{"Coat Weight": .5, "Coat Roughness": .08, "Subsurface Weight": .12, "Subsurface Scale": .004}); n, l, b = c.dugum(m)
    k = n.new("ShaderNodeTexCoord"); t = n.new("ShaderNodeTexNoise"); t.inputs["Scale"].default_value = 90; t.inputs["Detail"].default_value = 5; r = n.new("ShaderNodeValToRGB")
    a, z = [("#8E9A34", "#66752A"), ("#A3A744", "#73802C"), ("#6C7A2A", "#4C5A22")][i]; r.color_ramp.elements[0].position = .35; r.color_ramp.elements[1].position = .7
    r.color_ramp.elements[0].color = s.renk(z); r.color_ramp.elements[1].color = s.renk(a); l.new(k.outputs["Object"], t.inputs["Vector"]); l.new(t.outputs[0], r.inputs[0]); l.new(r.outputs[0], b.inputs["Base Color"]); return m
ZM = [zeytin_mat(i) for i in range(3)]; SAP = s.malzeme("Sap", "#5C5A2E", 0, .7)
def zeytin(i):
    p = [(.0072*math.sin(a)*(1+.05*math.cos(a)), .0094*-math.cos(a)) for a in np.linspace(0, math.pi, 26)]; p[0] = (0, p[0][1]); p[-1] = (0, p[-1][1]-.0009); p[-2] = (p[-2][0], p[-2][1]-.0002)
    o = s.donel(f"zeytin{i}", p, 40); s.ata(o, ZM[i % 3]); return o
def yaprak(i, uz=.052, en=.0115):
    v, f = [], []; n = 18; bu_ = rng.uniform(-.5, .9)
    for k in range(n+1):
        t = k/n; w = en/2*(math.sin(math.pi*t**.86)**.8)+.0002; x = (t-.5)*uz; z = abs(bu_)*.006*(2*t-1)**2
        v += [(x, -w, z+w*.28), (x, 0, z), (x, w, z+w*.28)]
    for k in range(n): a = 3*k; f += [(a, a+3, a+4, a+1), (a+1, a+4, a+5, a+2)]
    me = bpy.data.meshes.new(f"yaprak{i}"); me.from_pydata(v, [], f); [setattr(p, "use_smooth", True) for p in me.polygons]
    o = bpy.data.objects.new(f"yaprak{i}", me); sc.collection.objects.link(o); md = o.modifiers.new("k", "SOLIDIFY"); md.thickness = .0004; me.materials.append(YM); return o
YM = s.malzeme("Yaprak", "#4B5E2E", 0, .42, **{"Coat Weight": .15}); n, l, b = c.dugum(YM); ge = n.new("ShaderNodeTexCoord"); sp_ = n.new("ShaderNodeSeparateXYZ"); r = n.new("ShaderNodeValToRGB")
l.new(ge.outputs["Normal"], sp_.inputs[0]); l.new(sp_.outputs[2], r.inputs[0]); r.color_ramp.elements[0].position = .0; r.color_ramp.elements[0].color = s.renk("#8E9A78"); r.color_ramp.elements[1].position = .1; r.color_ramp.elements[1].color = s.renk("#46592A"); l.new(r.outputs[0], b.inputs["Base Color"])

# zeytin benzetimi: fotoğrafın çevresinde asılı, sonra düşer, seker, yuvarlanır. Sayfanın üstünde duran elenir.
ZN, ZR, ADIM, SURE = 40, .0082, 220, 1.5
fx, fy = par["foto"][1]; fy -= SY/2
p0 = np.stack([fx+rng.normal(.02, .075, ZN), fy+rng.normal(-.03, .075, ZN), rng.uniform(.08, .22, ZN)], 1); v0 = np.stack([rng.normal(.01, .16, ZN), rng.normal(-.17, .16, ZN), rng.uniform(-.1, .25, ZN)], 1)
def benzet():
    p, v = p0.copy(), v0.copy(); q = [Euler(rng.uniform(0, 6.28, 3)).to_quaternion() for _ in range(ZN)]; ekse = [Vector(rng.normal(size=3)).normalized() for _ in range(ZN)]; hz = rng.uniform(4, 11, ZN); iz = [(p.copy(), [x.copy() for x in q])]; dt = SURE/ADIM/6
    for a in range(ADIM):
        for _ in range(6):
            v[:, 2] -= 5.2*dt; p += v*dt
            ic = (abs(p[:, 0]) < SG/2+.004) & (abs(p[:, 1]) < SY/2+.004); yer = np.where(ic, KZ+.003, 0)+ZR; d = p[:, 2] < yer
            for i in np.where(d)[0]:
                p[i, 2] = yer[i]
                if v[i, 2] < 0: v[i, 2] *= -.34 if v[i, 2] < -.12 else 0
                if ic[i]: v[i, :2] += dt*2.2*np.sign([p[i, 0]-fx*.6, p[i, 1]+.10 if p[i, 1] < .03 else 1])*[.5, 1]
                else: v[i, :2] *= math.exp(-2.1*dt)
            for i in range(ZN):
                for j in range(i):
                    k = p[i]-p[j]; u = np.linalg.norm(k)
                    if 1e-9 < u < 2*ZR: k /= u; o = (2*ZR-u)/2; p[i] += k*o; p[j] -= k*o; b_ = np.dot(v[i]-v[j], k); 
                    else: continue
                    if b_ < 0: v[i] -= k*b_*.6; v[j] += k*b_*.6
        for i in range(ZN):
            h = np.linalg.norm(v[i, :2]); 
            if d[i] and h > 1e-4: q[i] = Matrix.Rotation(h/ZR*dt*6, 4, Vector((-v[i, 1], v[i, 0], 0)).normalized()).to_quaternion() @ q[i]
            elif not d[i]: q[i] = Matrix.Rotation(hz[i]*dt*6, 4, ekse[i]).to_quaternion() @ q[i]
        iz.append((p.copy(), [x.copy() for x in q]))
    return iz
IZ = benzet(); son = IZ[-1][0]
tut = [i for i in range(ZN) if not (abs(son[i, 0]) < SG/2+.012 and abs(son[i, 1]) < SY/2+.012) and np.linalg.norm(son[i, :2]-[-.150, -.300]) > .105 and son[i, 0] < .42 and son[i, 1] < .13 and not (son[i, 0] > .20 and son[i, 1] > -.20)][:26]
ZY = {i: zeytin(i) for i in tut}
YP = []
for i in range(15):
    a = rng.uniform(-2.2, .9); r_ = rng.uniform(.0, .10); hx, hy = (SG/2+.02+r_, rng.uniform(-.25, -.14)) if i % 2 else (rng.uniform(-.12, .20), -SY/2-.035-r_*.8)
    YP.append((yaprak(i, rng.uniform(.040, .058)), Vector((hx, hy, 0)), rng.uniform(0, 6.28), rng.uniform(0, 6.28), rng.uniform(1.5, 1.72), rng.uniform(.14, .30)))
print("zeytin", len(tut), flush=True)

# ---- telefon
mm = c.malzemeler(); tk, _, tc = c.telefon(mm, f"{D}/tel-1.png", 1.0); te = [o for o in tc.objects if "ekran" in o.name][0]; tm = te.data.materials[0]
ti = [n for n in tm.node_tree.nodes if n.type == "TEX_IMAGE"][0]; tb = s._bsdf(tm); IM = [bpy.data.images.load(f"{D}/tel-{i}.png") for i in (1, 2, 0)]

# ---- ışık: pencereden güneş, gökyüzü, gece sayfanın kendi ışığı
gu = bpy.data.lights.new("Gunes", "SUN"); gu.angle = math.radians(1.6); go = bpy.data.objects.new("Gunes", gu); sc.collection.objects.link(go)
pk = s.malzeme("Pencere", "#808080"); PEN = bpy.data.objects.new("Pencere", None); sc.collection.objects.link(PEN)
def cita(x, y, w, h):
    o = s.kutu("cita", (w, h, .01), (x, y, 0)); s.ata(o, pk); o.parent = PEN; o.visible_camera = o.visible_glossy = o.visible_diffuse = False
for x in (-.95, -.32, .32, .95): cita(x, 0, .055, 2.4)
for y in (-1.1, -.25, .55, 1.2): cita(0, y, 2.0, .055)
cita(-3, 0, 4.05, 6); cita(3, 0, 4.05, 6); cita(0, 2.7, 2, 3); cita(0, -2.6, 2, 3)
def alan(ad, w, h, renk):
    a = bpy.data.lights.new(ad, "AREA"); a.shape = "RECTANGLE"; a.size, a.size_y = w, h; a.color = s.renk(renk)[:3]; o = bpy.data.objects.new(ad, a); sc.collection.objects.link(o); o.visible_camera = o.visible_glossy = False; return o
dol = alan("Dolgu", 2.2, 1.6, "#FFFBF5"); dol.location = (-.2, -1.6, 1.9); s._bak(dol, (0, 0, 0))
on = alan("Vitrin on", SG*.94, SY*.9, "#FFE6C0"); on.parent = men; on.location = (0, SY/2, .016); on.rotation_euler = (math.pi, 0, 0)
ar = alan("Vitrin arka", SG*1.0, SY*.7, "#FFCF9E"); ar.parent = men; ar.location = (0, SY/2, -.012)
du = alan("Duvar", 4, 1.2, "#FFFDF9"); du.location = (0, .2, 2.6); s._bak(du, (0, 2.4, .9))
dn = bpy.data.worlds.new("Dunya"); sc.world = dn; bg = dn.node_tree.nodes.get("Background") if dn.node_tree else None
if not bg: dn.use_nodes = True; bg = dn.node_tree.nodes["Background"]

# ---- kamera. (hedef, uzaklık, yatay açı, dikey açı)
KAM = {"genis": {0: ((-.150, -.300, 0), .62, -8, 62), 1: ((-.004, .002, 0), 1.24, -3, 58), 1.5: ((.012, .000, .050), 1.34, 11, 34), 2: ((.004, -.020, .0), 1.26, 5, 48), 3: ((.000, -.12, .108), 1.32, -13, 7), 4: ((-.040, -.200, .070), 1.34, -9, 26), 5: ((-.010, -.110, .066), 1.50, -7, 21)},
 "dik": {0: ((-.150, -.300, 0), .43, -8, 62), 1: ((-.006, .010, 0), .98, -3, 60), 1.5: ((.006, .000, .045), 1.12, 11, 38), 2: ((.012, -.012, 0), 1.02, 5, 52), 3: ((.000, -.12, .112), .97, -10, 8), 4: ((-.060, -.200, .072), 1.02, -11, 29), 5: ((-.005, -.115, .075), 1.16, -7, 22)}}[BICIM]
cam = bpy.data.cameras.new("Kamera"); ck = bpy.data.objects.new("Kamera", cam); sc.collection.objects.link(ck); sc.camera = ck; cam.sensor_width = 36; cam.lens = 60 if BICIM == "genis" else 78
cam.sensor_fit = "HORIZONTAL"; cam.shift_x, cam.shift_y = (.165, .0) if BICIM == "genis" else (0, .20)
cam.dof.use_dof = True; cam.dof.aperture_fstop = 5.6 if BICIM == "genis" else 7
FS = cam.dof.aperture_fstop
def kamera(T):
    ks = sorted(KAM); i = max(0, min(len(ks)-2, next((j for j in range(len(ks)-1) if T <= ks[j+1]), len(ks)-2))); a, b = ks[i], ks[i+1]; t = (T-a)/(b-a)
    # 1,5 ara durak: duraklarda yavaşla, arada akıcı geç (Hermite)
    def al(k): h, u, y, d = KAM[k]; return np.array([*h, u, y, d], float)
    def eg(k):
        if k in (0, 1, 2, 3, 4, 5): return np.zeros(6)
        j = ks.index(k); return (al(ks[j+1])-al(ks[j-1]))/(ks[j+1]-ks[j-1])
    g = b-a; v = (2*t**3-3*t*t+1)*al(a)+(t**3-2*t*t+t)*g*eg(a)+(-2*t**3+3*t*t)*al(b)+(t**3-t*t)*g*eg(b)
    h = Vector(v[:3]); u, y, d = v[3], math.radians(v[4]), math.radians(v[5])
    ck.location = h+Vector((math.sin(y)*math.cos(d), -math.cos(y)*math.cos(d), math.sin(d)))*u; ck.rotation_euler = (h-ck.location).to_track_quat("-Z", "Y").to_euler(); cam.dof.focus_distance = u
def renk_(a, b, t): return tuple(kar(x, y, t) for x, y in zip(s.renk(a)[:3], s.renk(b)[:3]))

h_yazi = lambda ad: ad in ("yer", "ad", "soz", "metin", "boy")   # yerine oturan yazının çevresinde kenar çizgisi kalmasın
KB = s._bsdf(kenar)
# sayfa ayağa kalkarken önündeki zeytinler öne yuvarlanır
ITEN = {i for i in ZY if abs(son[i, 0]) < SG/2 and -SY/2-.045 < son[i, 1] < -SY/2+.01}; print('itilen', len(ITEN), flush=True)
def durum(T):
    KB.inputs['Base Color'].default_value = (*renk_('#F3ECDF', '#22332A', yum(1.72, 1.96, T)), 1)
    kamera(T); cam.dof.aperture_fstop = kar(FS, 16, yum(3.1, 3.8, T))
    PT.outputs[0].default_value = kar(-.01, 1.01, yum(.10, 1.0, T)*.35+min(1, max(0, (T-.10)/.88))*.65)
    # sayfa
    z = yum(1.02, 1.42, T); zem.location = (0, SY/2, kar(1.15, 0, z)); zem.hide_render = zem.hide_viewport = T < 1.02
    for o in zem.children: o.hide_render = T < 1.02
    for ad, (o, (x, y)) in par.items():
        g, h, dx, dy, ex, ey, inis = YOL[ad]; a = yum(g-.06, g+.22, T); b = yum(inis-.30, inis, T); sal = math.sin(T*9+h*60)*.004*(1-b)
        o.location = (x+dx*(1-b), y+dy*(1-b), KZ+kar(kar(.80, h, a), GOM[ad], b)+sal); o.rotation_euler = (math.radians(ex)*(1-b)*kar(2.2, 1, a), math.radians(ey)*(1-b)*kar(2.2, 1, a), 0)
        for q in o.children: q.hide_render = T < g-.06 or (b >= 1 and h_yazi(ad) and 'govde' in q.name)
    men.rotation_euler.x = math.radians(83)*yum(2.08, 2.92, T)
    # zeytin ve yaprak
    bz = (T-1.60)/.40; k = min(ADIM, max(0, bz*ADIM*1.0)); i0 = int(k); ka = k-i0; i1 = min(ADIM, i0+1)
    for i, o in ZY.items():
        p = IZ[i0][0][i]*(1-ka)+IZ[i1][0][i]*ka; gir = yum(1.12+.004*i, 1.50, T); o.location = (p[0], p[1], p[2]+.5*(1-gir)); o.rotation_mode = "QUATERNION"; o.rotation_quaternion = IZ[i0][1][i].slerp(IZ[i1][1][i], ka)
        o.hide_render = T < 1.12+.004*i
        if i in ITEN: git_ = .048*yum(2.10, 2.60, T); o.location.y -= git_; o.rotation_quaternion = Matrix.Rotation(git_/ZR, 4, 'X').to_quaternion() @ o.rotation_quaternion
    for o, h, aci, fa, ba, yk in YP:
        gir = yum(ba-.40, ba-.05, T); t = min(1, max(0, (T-ba+.04)/.46)); d = 1-(1-t)**1.7; sl = (1-d)
        o.location = (h.x+math.sin(d*9+fa)*.022*sl, h.y+math.cos(d*8+fa)*.018*sl, .0022+yk*sl+.5*(1-gir)); o.rotation_euler = (math.sin(d*10+fa)*.8*sl, math.cos(d*9+fa)*.6*sl, aci+d*2.2); o.hide_render = T < ba-.40
    # telefon
    tit = math.sin((T-3.42)*150)*.0011*(1 if 3.42 < T < 3.56 else 0)
    tk.location = (-.138+tit, -.372, .0082); tk.rotation_euler = (-math.pi/2, 0, math.radians(8)); ti.image = IM[0] if T < 2.55 else IM[2] if T < 3.36 else IM[1]
    ekr = 1-yum(2.15, 2.6, T) if T < 2.75 else yum(3.36, 3.48, T); tb.inputs["Emission Strength"].default_value = ekr*kar(.80, 1.15, yum(2.8, 3.2, T)*(1-yum(4.2, 4.9, T)))
    # gün: öğleden akşama, gece, sabah
    ak = yum(2.0, 2.62, T); ge_ = yum(2.18, 2.86, T); sa = yum(4.12, 4.95, T); gece = ge_*(1-sa)
    if T < 3.6: yuk, yat, gc, rk = kar(50, 7, ak), kar(-46, -78, ak), 2.55*(1-yum(2.28, 2.74, T)), renk_("#FFFBF5", "#FF9A4E", ak)
    else: yuk, yat, gc, rk = kar(16, 40, sa), kar(62, 48, sa), 2.35*yum(4.05, 4.8, T), renk_("#FFC58C", "#FFFAF3", sa)
    gu.energy = gc; gu.color = rk; e, a = math.radians(yuk), math.radians(yat); yon = Vector((math.sin(a)*math.cos(e), math.cos(a)*math.cos(e)*.55, math.sin(e))).normalized()
    go.rotation_euler = yon.to_track_quat("Z", "Y").to_euler(); PEN.location = yon*2.6; PEN.rotation_euler = yon.to_track_quat("Z", "Y").to_euler()
    bg.inputs[0].default_value = (*renk_("#FDFAF6", "#2A1418", gece), 1); bg.inputs[1].default_value = kar(.56, .030, gece); dol.data.energy = kar(9, .12, gece); du.data.energy = 32*(1-gece); tb.inputs['Coat Weight'].default_value = kar(1, .10, yum(2.6, 3.2, T))
    for g_ in ISIK: g_.default_value = kar(kar(.10, .34, yum(4.2, 4.9, T)), 1.25, gece)
    on.data.energy = 1.5*gece; ar.data.energy = 1.1*gece
    NAB.outputs[0].default_value = kar(.27, -.06, min(1, max(0, (T-3.04)/.40))); NG.outputs[0].default_value = 5.5*yum(3.02, 3.10, T)*(1-yum(4.1, 4.5, T))

r = sc.render; r.engine = "CYCLES"; cy = sc.cycles; cy.device = "CPU"; cy.samples = ORNEK; cy.use_adaptive_sampling = True; cy.adaptive_threshold = .03; cy.use_denoising = True; cy.denoiser = "OPENIMAGEDENOISE"; cy.seed = 3
cy.max_bounces = 5; cy.diffuse_bounces = 3; cy.glossy_bounces = 2; cy.transmission_bounces = 1; cy.caustics_reflective = cy.caustics_refractive = False; r.use_persistent_data = True
r.resolution_x = EN; r.resolution_y = round(EN*2/3) if BICIM == "genis" else round(EN*2); r.resolution_percentage = 100; r.film_transparent = False
vs = sc.view_settings; vs.view_transform = "Khronos PBR Neutral"; vs.look = "None"; vs.exposure = 0
r.image_settings.file_format = "PNG"; r.image_settings.color_depth = "8"
if TL.endswith(".json"): import json; T_ = json.load(open(TL)); ad_ = lambda i, T: f"{i:03d}"
elif ":" in TL: a, b, n = TL.split(":"); T_ = [float(a)+(float(b)-float(a))*i/(int(n)-1) for i in range(int(n))]; ad_ = lambda i, T: f"{i:03d}"
else: T_ = [float(x) for x in TL.split(",")]; ad_ = lambda i, T: f"T{T:.2f}"
if "--sira" in sys.argv: k, m = map(int, sys.argv[sys.argv.index("--sira")+1].split("/"))
else: k, m = 0, 1
os.makedirs(C, exist_ok=True)
def ACIK(T):
    if "--acik" not in sys.argv: return
    kamera(T)
    for o in list(ZY.values())+[y[0] for y in YP]: o.hide_render = True
for i, T in enumerate(T_):
    y = f"{C}/{ad_(i, T)}.png"
    if i % m != k or os.path.exists(y): continue
    t0 = time.time(); durum(2.0 if "--acik" in sys.argv else T); ACIK(T); r.filepath = y; bpy.ops.render.render(write_still=True); print(f"KARE {i} T={T:.3f} {time.time()-t0:.1f}s", flush=True)
