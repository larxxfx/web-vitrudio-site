"""Okuma odası: ortak malzemeler ve kitap. raf.py ve masa.py kullanır. Ölçüler metre."""
import bpy, bmesh, math, random, os
from mathutils import Vector as V, Matrix
PI = math.pi
def hx(h, k=1): h = h.lstrip("#"); f = lambda c: (c / 12.92 if c <= .04045 else ((c + .055) / 1.055) ** 2.4) * k; return tuple(f(int(h[i:i + 2], 16) / 255) for i in (0, 2, 4)) + (1,)
class N:
    """Kısa düğüm yazımı"""
    def __init__(s, m): m.use_nodes = True; s.t = m.node_tree; s.o = [n for n in s.t.nodes if n.type == "OUTPUT_MATERIAL"][0]; s.b = [n for n in s.t.nodes if n.type == "BSDF_PRINCIPLED"][0]
    def n(s, tip, giris={}, **oz):
        d = s.t.nodes.new("ShaderNode" + tip)
        for k, v in oz.items(): setattr(d, k, v)
        for k, v in giris.items():
            g = d.inputs[k]
            if isinstance(v, bpy.types.NodeSocket): s.t.links.new(v, g)
            else: g.default_value = v
        return d
    def bag(s, a, b): s.t.links.new(a, b)
    def ara(s, a, f0, f1, t0=0, t1=1): return s.n("MapRange", {"Value": a, "From Min": f0, "From Max": f1, "To Min": t0, "To Max": t1}).outputs[0]
    def kar(s, f, a, b, mod="MIX"):
        d = s.n("Mix", data_type="RGBA", blend_type=mod); d.inputs[0].default_value = 1
        for i, v in ((0, f), (6, a), (7, b)): s.bag(v, d.inputs[i]) if isinstance(v, bpy.types.NodeSocket) else setattr(d.inputs[i], "default_value", v)
        return d.outputs[2]
    def renk(s, v): s.bag(v, s.b.inputs["Base Color"]) if isinstance(v, bpy.types.NodeSocket) else setattr(s.b.inputs["Base Color"], "default_value", v)
    def koy(s, **k):
        for a, v in k.items(): g = s.b.inputs[a.replace("_", " ")]; s.bag(v, g) if isinstance(v, bpy.types.NodeSocket) else setattr(g, "default_value", v)
    def konum(s, olcek=1): return s.n("Mapping", {"Vector": s.n("TexCoord").outputs["Object"], "Scale": (olcek,) * 3 if not isinstance(olcek, tuple) else olcek}).outputs[0]
    def gurultu(s, olcek, ayr=4, puruz=.55, v=None): return s.n("TexNoise", {"Scale": olcek, "Detail": ayr, "Roughness": puruz, **({"Vector": v} if v else {})}).outputs[0]
    def kenar(s, r=.002):                                                     # aşınan kenar: pahlı normal ile yüzey normali arasındaki fark
        b = s.n("Bevel", {"Radius": r}, samples=6).outputs[0]; g = s.n("NewGeometry").outputs["Normal"]; d = s.n("VectorMath", {0: b, 1: g}, operation="DOT_PRODUCT").outputs["Value"]; return s.ara(d, .97, .80)
    def kabart(s, h, guc, mes=.001, n=None): return s.n("Bump", {"Height": h, "Strength": guc, "Distance": mes, **({"Normal": n} if n else {})}).outputs[0]
_M = {}
def malz(ad):
    def d(f):
        def g(*a):
            k = (ad,) + a
            if k not in _M: _M[k] = bpy.data.materials.new(ad + "".join("-" + str(x) for x in a)); f(N(_M[k]), *a)
            return _M[k]
        return g
    return d
@malz("deri")
def deri(n, c, asinma=.5):
    p = n.konum(); a = n.gurultu(9, 6, .6, p); b = n.gurultu(60, 3, .6, p); taban = n.kar(n.ara(a, .35, .7), hx(c, .62), hx(c, 1.12)); lek = n.kar(n.ara(b, .5, .75, 0, .35), taban, hx(c, .4))
    k = n.n("Math", {0: n.kenar(.0022), 1: n.ara(n.gurultu(38, 5, .7, p), .42, .62)}, operation="MULTIPLY").outputs[0]; k = n.n("Math", {0: k, 1: asinma}, operation="MULTIPLY").outputs[0]
    n.renk(n.kar(k, lek, hx("#A9764B"))); v = n.n("TexVoronoi", {"Scale": 900, "Vector": p}, feature="DISTANCE_TO_EDGE").outputs[0]
    n.koy(Roughness=n.ara(a, .3, .7, .36, .58), Normal=n.kabart(n.n("Math", {0: n.ara(v, 0, .25), 1: n.gurultu(150, 3, .6, p)}, operation="ADD").outputs[0], .32, .0006), Coat_Weight=.18, Coat_Roughness=.3)
@malz("yaldiz")
def yaldiz(n):
    p = n.konum(); a = n.gurultu(220, 4, .7, p); n.renk(n.kar(n.ara(a, .62, .72), hx("#D9AE62"), hx("#4A2A14"))); n.koy(Metallic=n.ara(a, .72, .62), Roughness=n.ara(a, .3, .7, .24, .5), Normal=n.kabart(a, .15, .0003))
@malz("pirinc")
def pirinc(n, c="#B98A45"):
    p = n.konum(); a = n.gurultu(30, 6, .65, p); k = n.kenar(.0015); n.renk(n.kar(k, n.kar(n.ara(a, .4, .7), hx(c), hx(c, .38)), hx("#F0CE8C"))); n.koy(Metallic=1.0, Roughness=n.ara(a, .3, .75, .2, .48), Normal=n.kabart(n.gurultu(400, 2, .5, p), .04, .0002))
DOKU = os.environ.get("DOKU", "/tmp/web/g/n2/")                             # ahsap.py çıktısı: cevizd-r/h/p.png (1 m x .75 m, tahta aralıksız)
@malz("ceviz")
def ceviz(n, k=1.0, yon="x"):
    """Yıllık halkalı gerçek ölçekli ceviz. Damar parçanın boyunca akar, her parça kütüğün başka yerinden kesilir."""
    ko = n.n("SeparateXYZ", {0: n.n("TexCoord").outputs["Object"]}).outputs; m = lambda op, a, b: n.n("Math", {0: a, 1: b}, operation=op).outputs[0]; ra = n.n("NewGeometry").outputs["Random Per Island"]
    x, y, z = ko; u, v = {"x": (x, m("ADD", z, y)), "z": (z, m("ADD", x, y)), "y": (y, m("ADD", x, z))}[yon]; u = m("ADD", u, m("MULTIPLY", ra, 37.7)); v = m("ADD", m("DIVIDE", v, .75), m("MULTIPLY", ra, 91.3)); uv = n.n("CombineXYZ", {0: u, 1: v}).outputs[0]
    def gor(ek, renk=False):
        t = n.n("TexImage", {"Vector": uv}, interpolation="Cubic", extension="MIRROR"); t.image = bpy.data.images.load(DOKU + "cevizd-" + ek + ".png", check_existing=True)
        if not renk: t.image.colorspace_settings.name = "Non-Color"
        return t.outputs[0]
    a = n.gurultu(7, 5, .6, n.konum()); t = n.kar(1.0, gor("r", True), n.kar(ra, hx("#BCA698", k), hx("#8A786C", k)), "MULTIPLY"); t = n.kar(n.ara(a, .4, .72, 0, .35), t, hx("#1A0B07", k)); n.renk(n.kar(n.n("Math", {0: n.kenar(.002), 1: .38}, operation="MULTIPLY").outputs[0], t, hx("#6A4630", k)))
    h = n.kabart(gor("h"), .55, .0003, n.kabart(a, .10, .003)); n.koy(Roughness=n.ara(gor("p"), .3, .95, .30, .62), Normal=h, Coat_Weight=.30, Coat_Roughness=n.ara(a, .3, .7, .10, .26), Coat_Normal=n.kabart(gor("h"), .18, .0003))
@malz("kagit")
def kagit(n, cizgi=False):
    p = n.konum(); a = n.gurultu(14, 5, .6, p); r = n.kar(n.ara(a, .35, .75), hx("#E9DCC0"), hx("#CDB48C"))
    if cizgi: w = n.gurultu(1, 3, .6, n.konum((1400, 3, 3))); r = n.kar(n.ara(w, .42, .62, 0, .7), r, hx("#7E6242")); n.koy(Normal=n.kabart(w, .5, .0006))
    else: n.koy(Normal=n.kabart(n.gurultu(500, 3, .6, p), .12, .0002))
    n.renk(r); n.koy(Roughness=.85)
@malz("mermer")
def mermer(n, a="#D8CBB8", d="#7A6A5C"):
    """Bulutlu zemin, kalınlığı değişen soluk ana damar, saç teli yan damarlar"""
    p = n.konum(2.6); kay = lambda g, o: n.n("VectorMath", {0: p, 1: n.n("VectorMath", {0: n.n("TexNoise", {"Scale": g, "Detail": 7, "Roughness": .6, "Vector": p}).outputs[1], 1: (o,) * 3}, operation="MULTIPLY").outputs[0]}, operation="ADD").outputs[0]
    def dam(g, o, sc, ince): x = n.gurultu(sc, 3, .5, kay(g, o)); y = n.n("Math", {0: n.n("Math", {0: x, 1: .5}, operation="SUBTRACT").outputs[0]}, operation="ABSOLUTE").outputs[0]; return n.ara(y, 0, ince, 1, 0)
    m = lambda x, y: n.n("Math", {0: x, 1: y}, operation="MULTIPLY").outputs[0]; ana = m(dam(1.1, .9, 1.3, .020), n.ara(n.gurultu(1.6, 4, .6, p), .42, .66, .05, .75)); yan = m(dam(2.3, .7, 3.4, .009), n.ara(n.gurultu(3.1, 4, .6, p), .50, .68, 0, .45))
    z = n.kar(n.ara(n.gurultu(3, 8, .62, kay(1.2, .6)), .32, .68), hx(a), hx(a, .70)); z = n.kar(n.ara(n.gurultu(14, 6, .6, p), .45, .75, 0, .30), z, hx("#C9A98A")); n.renk(n.kar(yan, n.kar(ana, z, hx(d)), hx(d, .8))); n.koy(Roughness=n.ara(ana, 0, 1, .20, .34), Coat_Weight=.3, Coat_Roughness=.08, Subsurface_Weight=.10, Subsurface_Radius=(.01, .006, .004), Normal=n.kabart(ana, .08, .0004))
@malz("duz")
def duz(n, c, puruz=.6, metal=0.0): n.renk(hx(c)); n.koy(Roughness=puruz, Metallic=metal)
@malz("kum")
def kum(n):
    p = n.konum(); a = n.gurultu(2600, 2, .7, p); n.renk(n.kar(n.ara(a, .35, .65), hx("#B99A6E"), hx("#EAD9B6"))); n.koy(Roughness=.95, Normal=n.kabart(a, .8, .0005))
@malz("cam")
def cam(n): n.renk(hx("#F6F0E6")); n.koy(Roughness=.02, Transmission_Weight=1.0, IOR=1.46)

class Orgu:
    def __init__(s, ad): s.ad, s.bm, s.m, s.M = ad, bmesh.new(), [], Matrix.Identity(4)
    def mi(s, m):
        if m not in s.m: s.m.append(m)
        return s.m.index(m)
    def yuz(s, ps, m, yum=False):
        f = s.bm.faces.new([s.bm.verts.new(s.M @ V(p)) for p in ps]); f.material_index = s.mi(m); f.smooth = yum; return f
    def izgara(s, P, m, yum=True, kapat=(False, False)):                      # P[i][j] nokta ızgarası
        vs = [[s.bm.verts.new(s.M @ V(p)) for p in r] for r in P]; a, b = len(vs), len(vs[0]); k = s.mi(m)
        for i in range(a if kapat[0] else a - 1):
            for j in range(b if kapat[1] else b - 1):
                q = [vs[i][j], vs[(i + 1) % a][j], vs[(i + 1) % a][(j + 1) % b], vs[i][(j + 1) % b]]
                if len({*q}) == 4 and s.bm.faces.get(q) is None: f = s.bm.faces.new(q); f.material_index = k; f.smooth = yum
        return vs
    def kutu(s, x0, x1, y0, y1, z0, z1, m, pah=0.0):
        if os.environ.get("MOD") == "orgu": pah = 0
        t = bmesh.new(); bmesh.ops.create_cube(t, size=1, matrix=Matrix.Translation(((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2)) @ Matrix.Diagonal((x1 - x0, y1 - y0, z1 - z0, 1)))
        if pah: bmesh.ops.bevel(t, geom=t.edges[:], offset=pah, segments=2, profile=.6, affect="EDGES")
        s.ekle(t, m)
    def ekle(s, t, m, yum=False):
        k = s.mi(m); e = {v: s.bm.verts.new(s.M @ v.co) for v in t.verts}
        for f in t.faces:
            g = s.bm.faces.new([e[v] for v in f.verts]); g.material_index = k; g.smooth = yum or f.smooth
        t.free()
    def donel(s, prof, m, n=48, mer=(0, 0, 0), eks="z"):
        A = {"z": Matrix.Identity(4), "y": Matrix.Rotation(-PI / 2, 4, "X"), "x": Matrix.Rotation(PI / 2, 4, "Y")}[eks]; T = Matrix.Translation(mer) @ A
        s.izgara([[T @ V((r * math.cos(2 * PI * i / n), r * math.sin(2 * PI * i / n), z)) for r, z in prof] for i in range(n)], m, True, (True, False))
    def boru(s, yol, r, m, n=12, kapali=False):
        yol = [V(p) for p in yol]; P = []; k = len(yol); ust = V((0, 0, 1))
        for i, p in enumerate(yol):
            a, b = yol[(i - 1) % k if kapali else max(0, i - 1)], yol[(i + 1) % k if kapali else min(k - 1, i + 1)]; t = (b - a).normalized(); u = t.cross(ust); u = u.normalized() if u.length > 1e-4 else V((1, 0, 0)); w = u.cross(t); q = r[i] if isinstance(r, (list, tuple)) else r
            P.append([p + (u * math.cos(2 * PI * j / n) + w * math.sin(2 * PI * j / n)) * q for j in range(n)])
        s.izgara(P, m, True, (kapali, True))
    def nesne(s, birlestir=True, pah=None):
        if birlestir: bmesh.ops.remove_doubles(s.bm, verts=s.bm.verts, dist=1e-5)
        bmesh.ops.recalc_face_normals(s.bm, faces=s.bm.faces); me = bpy.data.meshes.new(s.ad); s.bm.to_mesh(me); s.bm.free()
        for m in s.m: me.materials.append(m)
        o = bpy.data.objects.new(s.ad, me); bpy.context.scene.collection.objects.link(o); me.set_sharp_from_angle(angle=math.radians(40))
        if pah: b = o.modifiers.new("pah", "BEVEL"); b.width = pah; b.segments = 2; b.limit_method = "ANGLE"; b.angle_limit = math.radians(50); b.harden_normals = True
        return o

def kitap(ad, w, h, d, renk, etiket=None, asinma=.5, susu=True):
    """Dik duran deri cilt; sırtı -y'ye bakar, tabanı z=0. Sırtın ortası yazı için boş: etiket derisi ve yaldız çerçeve."""
    o = Orgu(ad); L = deri(renk, asinma); Y = yaldiz(); kb = .0032; bel = w * .17; n = 18
    def sirt(z, t=0.0): return [(-(w / 2 + t) * math.cos(PI * j / n), -(bel + t) * math.sin(PI * j / n), z) for j in range(n + 1)]
    zz = [0, .002] + [h * i / 24 for i in range(1, 24)] + [h - .002, h]; o.izgara([sirt(z, -.0015 if z in (0, h) else 0) for z in zz], L)
    for x in (-1, 1):
        a, b = sorted((x * w / 2, x * (w / 2 - kb))); o.kutu(a, b, -.0005, d, 0, h, L, .0011)
    o.kutu(-w / 2 + kb, w / 2 - kb, .004, d - .005, .004, h - .0045, kagit(True)); 
    def serit(z0, z1, t, m): o.izgara([sirt(z0, 0), sirt(z0 + .0006, t), sirt(z1 - .0006, t), sirt(z1, 0)], m)
    for f in (.055, .15, .85, .945): serit(h * f - .0042, h * f + .0042, .0026, L); serit(h * f - .0075, h * f - .0062, .0005, Y); serit(h * f + .0062, h * f + .0075, .0005, Y)
    if susu:
        for f in (.1, .9):                                                    # bölmede baklava ve noktalar
            z = h * f; q = lambda x, dz, t=.0006: (-(w / 2 + t) * math.cos(PI / 2 + x / w * 2), -(bel + t) * math.sin(PI / 2 + x / w * 2), z + dz)
            r = min(.0085, w * .14); o.yuz([q(-r, 0), q(0, -r * 1.15), q(r, 0), q(0, r * 1.15)], Y); [o.yuz([q(s * r * 1.9 + .0016 * math.cos(a), .0016 * math.sin(a)) for a in [PI * i / 4 for i in range(8)]], Y) for s in (-1, 1)]
    e0, e1 = h * .185, h * .815; jj = [PI * (.12 + .76 * j / n) for j in range(n + 1)]; yay = lambda z, t, J=jj: [(-(w / 2 + t) * math.cos(a), -(bel + t) * math.sin(a), z) for a in J]
    if etiket: o.izgara([yay(z, .0006) for z in [e0 + (e1 - e0) * i / 20 for i in range(21)]], deri(etiket, .3))
    for a, b in ((e0, e0 + .0012), (e1 - .0012, e1)): o.izgara([yay(a, .0011), yay(b, .0011)], Y)
    for a in (jj[0], jj[-1]): da = .0012 / w * 2; o.izgara([yay(z, .0011, [a - da, a + da]) for z in (e0, (e0 + e1) / 2, e1)], Y)
    return o.nesne(False)

def cerceve(o, x0, x1, z0, z1, w, yo, ya, m):
    """köşeleri gönyeli ince pirinç çerçeve (önü yo, arkası ya)"""
    P = [(0, ya), (0, yo + .0009), (.0003, yo + .0003), (.0009, yo), (w * .5, yo - .0004), (w - .0009, yo), (w - .0003, yo + .0003), (w, yo + .0009), (w, ya)]
    o.izgara([[V((x0 + i, y, z0 + i)), V((x1 - i, y, z0 + i)), V((x1 - i, y, z1 - i)), V((x0 + i, y, z1 - i)), V((x0 + i, y, z0 + i))] for i, y in P], m, False)
def topuz(o, m, mx, y0, z):
    """Çekmece topuzu: yumuşak dönel kesit"""
    P = [V((a, b, 0)) for a, b in ((0, -.0246), (.0034, -.0243), (.0066, -.0230), (.0086, -.0205), (.0088, -.0180), (.0074, -.0152), (.0046, -.0126), (.0034, -.0100), (.0034, -.0070), (.0042, -.0046), (.0070, -.0034), (.0088, -.0022), (.0092, -.0008), (.0092, 0))]; q = []
    for i in range(len(P) - 1):
        a, b, c, d = P[max(0, i - 1)], P[i], P[i + 1], P[min(len(P) - 1, i + 2)]
        for t in range(5): t /= 5; w = .5 * ((2 * b) + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3); q.append((max(0, w.x), w.y))
    o.donel(q + [(.0092, 0)], m, 64, (mx, y0, z), "y")
def isik(ad, yer, hedef, boy, guc, renk="#FFD9A8", sekil="RECTANGLE", boy2=None):
    l = bpy.data.lights.new(ad, "AREA"); l.shape = sekil; l.size = boy; l.size_y = boy2 or boy; l.energy = guc; l.color = hx(renk)[:3]; o = bpy.data.objects.new(ad, l); bpy.context.scene.collection.objects.link(o); o.location = yer; o.rotation_euler = (V(hedef) - V(yer)).to_track_quat("-Z", "Y").to_euler(); return o
def basla(en, boy, ornek, dunya=("#2A1218", .25), poz=0.0):
    bpy.ops.wm.read_factory_settings(use_empty=True); _M.clear(); S = bpy.context.scene; S.render.engine = "CYCLES"; S.cycles.device = "CPU"; S.cycles.samples = ornek; S.cycles.use_denoising = True; S.cycles.denoiser = "OPENIMAGEDENOISE"; S.cycles.use_adaptive_sampling = True; S.cycles.adaptive_threshold = .02; S.cycles.max_bounces = 6; S.cycles.sample_clamp_indirect = 6
    S.render.resolution_x, S.render.resolution_y = en, boy; S.view_settings.view_transform = "AgX"; S.view_settings.look = "AgX - Medium High Contrast"; S.view_settings.exposure = poz; W = bpy.data.worlds.new("w"); S.world = W; W.use_nodes = True; W.node_tree.nodes["Background"].inputs[0].default_value = hx(dunya[0]); W.node_tree.nodes["Background"].inputs[1].default_value = dunya[1]; return S
def kamera(yer, hedef, mm, en, ust="Y"):
    c = bpy.data.cameras.new("k"); c.lens = mm; c.sensor_width = 36; o = bpy.data.objects.new("k", c); bpy.context.scene.collection.objects.link(o); o.location = yer; o.rotation_euler = (V(hedef) - V(yer)).to_track_quat("-Z", ust).to_euler(); bpy.context.scene.camera = o; return o
def izdus(p):
    from bpy_extras.object_utils import world_to_camera_view as w; q = w(bpy.context.scene, bpy.context.scene.camera, V(p)); return round(q.x * 100, 3), round((1 - q.y) * 100, 3)
def ciz(yol):
    b = os.environ.get("BANT")                                                  # x0,x1,ust,alt (yüzde): yalnız o bölgeyi çizer
    if b: r = bpy.context.scene.render; x0, x1, u, a = [float(q) / 100 for q in b.split(",")]; r.use_border = True; r.use_crop_to_border = False; r.border_min_x, r.border_max_x, r.border_min_y, r.border_max_y = x0, x1, 1 - a, 1 - u
    bpy.context.scene.render.filepath = yol; bpy.ops.render.render(write_still=True)
