"""Gerçekçi sahneler, üçüncü tur (28 Aralık). python hizmet3.py SAHNE CIKTI EN BOY ORNEK [yakin:x,y,z,mm]"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy
from mathutils import Vector, Matrix, noise
import studyo as s, malz as z, cihaz as c, dogal as d, gercek as g
from gercek import *
SAHNE, CIK, EN, BOY, ORN = sys.argv[1], sys.argv[2], *map(int, sys.argv[3:6]); YAK = next((a for a in sys.argv[6:] if a.startswith("yakin:")), None)
E2 = {"__file__": os.path.abspath(__file__)}
if SAHNE in ("sise", "berber", "kutu"): k_ = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "hizmet2.py")).read(); exec(k_[:k_.index("hdr, poz =")], E2)   # eski modeller (şişe, tabak, kılıf)
else: s.temiz_sahne()
col = bpy.context.scene.collection; random.seed(3); R = random.Random(8); poz = 0
def isik(yon, guc, ort, renk_="#FFEBD6", yum_=.9, hdr="lobby", hdon=0): return d.gun(yon, guc, renk_, yum_, ort, hdr, hdon, None)
def golgelik(yon, cubuklar=(), dallar=(), uzak=1.1, dal_uzak=.42, olcek=1.35, n=11):
    """Işığın önüne pencere çubuğu ya da dal koyar. Noktalar gölgenin masada düşeceği yer (x, y)."""
    y_ = Vector(yon).normalized(); e2 = y_.cross(Vector((0, 0, 1)).cross(y_).normalized()).normalized(); kr = s.malzeme("Golge", "#17120F", 0, 1); iz = lambda p, u: Vector((p[0], p[1], 0))+y_*u
    for a, b, en in cubuklar:
        A, B_ = iz(a, uzak), iz(b, uzak); u = B_-A; q = ata(s.kutu("Kasa", (u.length, en, .01)), kr); u.normalize(); q.matrix_world = Matrix.Translation((A+B_)/2)@Matrix((u, y_.cross(u), y_)).transposed().to_4x4(); q.visible_camera = q.visible_glossy = q.visible_diffuse = False
    for k, pts in enumerate(dallar):
        for q in d.dal([iz(p, dal_uzak+.05*k)+e2*.02*math.sin(i*2) for i, p in enumerate(pts)], n, 0, .0022, 20+k, olcek): q.visible_camera = q.visible_glossy = q.visible_diffuse = False
def dikis(yol, mt, adim=.0052, kal=.00042, dolu=.62, kapali=True):
    """Deriye batan tek tek dikişler. yol: noktalar"""
    P = [Vector(p) for p in yol]; P = P+[P[0]] if kapali else P; L_ = [0]
    for a, b in zip(P, P[1:]): L_.append(L_[-1]+(b-a).length)
    def nk(t):
        i = max(0, min(len(L_)-2, next((k-1 for k, l in enumerate(L_) if l > t), len(L_)-2))); return P[i].lerp(P[i+1], (t-L_[i])/max(1e-9, L_[i+1]-L_[i]))
    cu = bpy.data.curves.new("Dikis", "CURVE"); cu.dimensions = "3D"; cu.bevel_depth = kal; cu.bevel_resolution = 3
    for i in range(int(L_[-1]/adim)):
        t = i*adim; sp = cu.splines.new("POLY"); sp.points.add(4)
        for k, q in enumerate(sp.points): w = k/4; p = nk(t+adim*dolu*w); q.co = (p.x, p.y, p.z+kal*(.9-2.4*abs(2*w-1)**3), 1); q.radius = 1-.25*abs(2*w-1)
    o = bag(bpy.data.objects.new("Dikis", cu)); cu.materials.append(mt); return o
def koseli(w, h, r, k=0, n=10):
    P = []
    for cx, cy, a0 in ((w/2-r, h/2-r, 0), (-w/2+r, h/2-r, 90), (-w/2+r, -h/2+r, 180), (w/2-r, -h/2+r, 270)): P += [(cx+r*math.cos(math.radians(a0+90*i/n)), cy+r*math.sin(math.radians(a0+90*i/n)), k) for i in range(n+1)]
    return P
def kagit_yaprak(ad, w, h, mt, konum, don, dalga, tohum=1, yirtik=.00035, kal=.00016, nx=150, ny=200):
    """El yapımı kâğıt: kenarı hafif düzensiz, yüzeyi düz değil. dalga(x, y) -> z"""
    def f(u, v):
        x, y = (u-.5)*w, (v-.5)*h; e = lambda a, b: yirtik*(noise.noise(Vector((a*260, b*260, tohum)))+.6*noise.noise(Vector((a*900, b*900, tohum+3)))); kx = max(0, abs(2*u-1)-.97)/.03; ky = max(0, abs(2*v-1)-.98)/.02
        return (x+math.copysign(e(y, tohum)*kx, x), y+math.copysign(e(x, tohum+5)*ky, y), dalga(x, y))
    o = d.ag(ad, nx, ny, f, mt); so = o.modifiers.new("k", "SOLIDIFY"); so.thickness = kal; so.offset = 1; o.location = konum; o.rotation_euler.z = math.radians(don); return o
def hokka(konum, r=.0225, h=.040):
    """Mürekkep şişesi: kalın cam, içinde koyu mavi mürekkep, siyah vidalı kapak"""
    cm = s.malzeme("Hokka cam", "#FFFFFF", 0, .0, **{"Transmission Weight": 1.0, "IOR": 1.5}); mr = s.malzeme("Murekkep", "#060B1E", 0, .02, **{"Coat Weight": .6}); eb = s.malzeme("Kapak", "#0E0C0C", 0, .34, **{"Coat Weight": .15}); O = []
    O.append(ata(s.donel("Hokka", [(0, .0012), (r*.55, .0010), (r*.86, 0), (r, .0030), (r, h*.70), (r*.93, h*.80), (r*.66, h*.90), (r*.58, h*.94), (r*.58, h*1.04), (r*.47, h*1.04), (r*.47, h*.92), (r*.60, h*.86), (r*.82, h*.76), (r*.86, h*.68), (r*.86, .0075), (r*.70, .0052), (0, .0046)], 128), cm))
    O.append(ata(s.donel("Murekkep", [(0, .0048), (r*.695, .0054), (r*.853, .0076), (r*.853, h*.52), (r*.84, h*.53), (0, h*.528)], 128), mr))
    dis = [(r*.70*(1+(.018 if i % 2 else 0)), h*(.95+.0)+i*0) for i in range(1)]; n = 180; v = []; Z = (h*.93, h*.945, h*1.20, h*1.225); q = [r*.70, r*.72, r*.72, r*.69]
    for zz, rr in zip(Z, q): v += [((rr+(.00028 if i % 4 < 2 else 0))*math.cos(2*math.pi*i/n), (rr+(.00028 if i % 4 < 2 else 0))*math.sin(2*math.pi*i/n), zz) for i in range(n)]
    v.append((0, 0, h*1.225)); fz = [(k*n+i, k*n+(i+1) % n, (k+1)*n+(i+1) % n, (k+1)*n+i) for k in range(3) for i in range(n)]+[(3*n+i, 3*n+(i+1) % n, 4*n) for i in range(n)]; k = s._nesne("Kapak", v, fz, (0, 0, 0)); O.append(ata(k, eb))
    d.grup("Hokka", *O, konum=(*konum, 0)); return O
m_ = None
def tel_yatay(ad, konum, don, guc=1.1):
    global m_
    m_ = m_ or c.malzemeler(); k, _, cl = c.telefon(m_, f"/home/claude/is/doku/{ad}-tel.png", guc, "TEL"); k.rotation_euler = (math.radians(-90), 0, 0); k.location = (0, -.0735, .0080); q = d.grup("Tel", konum=konum, don=don); k.parent = q; return q
def damga2(konum, don, k=1.0):
    pr = z.pirinc("Damga pirinc", "#B58D52", .26, .7); ah = ahsap_mat("ceviz", (.3, .1, 0), 90, .55, (.22, .45), .25, "#A08474"); t = lambda ad, p, m: ata(s.donel(ad, p, 160), m)
    P = [t("Baski", [(0, 0), (.0098, 0), (.0104, .0003), (.0108, .0010), (.0108, .0043), (.0104, .0049), (.0090, .0056), (.0066, .0072), (.0054, .0100), (.0050, .0145), (.0054, .0168), (.0070, .0180), (.0079, .0190), (.0079, .0215), (.0074, .0223), (.0062, .0226), (.0060, .0235)], pr), t("Sap", [(.0058, .0232), (.0070, .0238), (.0074, .0252), (.0066, .0290), (.0066, .0330), (.0078, .0420), (.0104, .0540), (.0124, .0650), (.0126, .0720), (.0112, .0790), (.0082, .0842), (.0044, .0868), (0, .0875)], ah)]
    for o in P: yumusak(o)
    return d.grup("Damga", *P, konum=konum, don=don, olcek=k)
def cubuk(konum, don, mt):
    """Mum çubuğu: yuvarlatılmış köşeli, bir ucu erimiş, fitilli"""
    def f(u, v):
        a = 2*math.pi*u; ce = math.cos(a); se = math.sin(a); e = 4.5; r = .0054*(abs(ce)**e+abs(se)**e)**(-1/e); y = (v-.5)*.092; er = max(0, (y-.030)/.016); r *= 1-.42*er**1.6+.05*noise.noise(Vector((ce*2, se*2, y*220)))*er-.02*noise.noise(Vector((ce, se, y*60))); r *= math.sqrt(max(0, 1-max(0, (abs(v-.5)-.490)/.010)**2))
        return (r*ce, y, .0053+r*se*.98-.0010*er)
    o = d.ag("Mum cubuk", 96, 160, f, mt); ft = d.ag("Fitil", 12, 20, lambda u, v: (.0005*math.cos(6.283*u)+.0012*v*v, .0445+.007*v, .0043+.0005*math.sin(6.283*u)+.0016*v), s.malzeme("Fitil", "#1A1210", 0, .95)); q = d.grup("Cubuk", o, ft, konum=konum, don=don); return q
def karton_mat(hx="#B08C63"):
    m = s.malzeme("Karton", hx, 0, .90, **{"Specular IOR Level": .2}); N, L, B = d.dn(m); ko = d._ko(N); a = z._nz(N, L, ko, 1100, 4, .4, .6); b = z._nz(N, L, ko, 9, 6); l_ = z._nz(N, L, ko, 300, 3, 2.8, .6)
    r = z._ramp(N, L, a.outputs[0], [(.30, "#94714B"), (.48, hx), (.72, "#C3A078")]).outputs[0]; r = z._mix(N, L, .28, r, z._ramp(N, L, b.outputs[0], [(.36, "#D5C6B2"), (.62, "#FFFFFF")]).outputs[0], "MULTIPLY"); r = z._mix(N, L, .22, r, z._ramp(N, L, l_.outputs[0], [(.34, "#7E6040"), (.42, "#FFFFFF")]).outputs[0], "MULTIPLY"); L.new(r, B.inputs["Base Color"]); L.new(d._bump(N, L, a.outputs[0], .14, .00018, d._bump(N, L, b.outputs[0], .10, .003)), B.inputs["Normal"]); return m
def oluklu(ad, en, boy, mt, kal=.0036, adim=.0068, kivrim=None, iz=.00005):
    """Oluklu mukavva levha: iki astar, arada gerçek dalga. Oluklar boy yönünde; üst kenardan dalga görünür. Yerel: x en, y boy (0..boy), z kalınlık."""
    O = []; T_ = .00035
    dl = lambda x, y: iz*math.cos(2*math.pi*x/adim)+.0005*noise.noise(Vector((x*14, y*14, en*9)))
    for zz, sg in ((0, -1), (kal, 1)): o = d.ag(ad+" astar", max(20, int(en/adim*8)), 24, lambda u, v, zz=zz: ((u-.5)*en, v*boy, zz+dl((u-.5)*en, v*boy)), mt); q = o.modifiers.new("k", "SOLIDIFY"); q.thickness = T_; q.offset = 1 if sg < 0 else -1; O.append(o)
    o = d.ag(ad+" dalga", max(20, int(en/adim*14)), 6, lambda u, v: ((u-.5)*en, .0004+v*(boy-.0008), kal/2+(kal/2-T_*1.4)*math.sin(2*math.pi*(u-.5)*en/adim)), mt); q = o.modifiers.new("k", "SOLIDIFY"); q.thickness = T_; q.offset = 0; O.append(o); return O
def kargo_kutusu(konum, don, W=.300, D_=.205, H=.082):
    mt = karton_mat(); K = .0036; O = []; def_ = []
    def yer(ob, ad, loc, rot): q = d.grup(ad, *ob); q.location = loc; q.rotation_euler = rot; O.append(q); return q
    R90 = math.radians(90)
    yer(oluklu("On", W, H, mt), "On", (0, -D_/2, 0), (R90, 0, 0)); yer(oluklu("Arka", W, H, mt), "Arka", (0, D_/2+K, 0), (R90, 0, 0)); yer(oluklu("Sol", D_, H, mt), "Sol", (-W/2, 0, 0), (R90, 0, R90)); yer(oluklu("Sag", D_, H, mt), "Sag", (W/2-K, 0, 0), (R90, 0, R90)); O.append(ata(s.kutu("Dip", (W-.002, D_-.002, K), (0, 0, K/2+.0005)), mt))
    # kapaklar: dışa açık; açı dikeyden dışa
    fl = D_*.48
    yer(oluklu("K on", W-.003, fl, mt), "K on", (0, -D_/2-.0010, H-.0003), (math.radians(90+128), 0, 0)); ark = yer(oluklu("K arka", W-.003, fl, mt), "K arka", (0, D_/2+K-.001, H), (math.radians(90-24), 0, 0))
    yer(oluklu("K sol", D_-.004, fl, mt), "K sol", (-W/2+K, 0, H), (math.radians(90+66), 0, -R90)); yer(oluklu("K sag", D_-.004, fl, mt), "K sag", (W/2-K, 0, H), (math.radians(90+74), 0, R90))
    # ipek kâğıt: buruşuk, kutunun içini doldurur, uçları kenardan taşar
    ik = s.malzeme("Ipek kagit", "#5E0E1D", 0, .52, **{"Specular IOR Level": .35, "Subsurface Weight": .10, "Subsurface Scale": .001, "Sheen Weight": .2}); N, L, B = d.dn(ik); n = z._nz(N, L, d._ko(N), 120, 6, .6, .6); L.new(d._bump(N, L, n.outputs[0], .25, .0012), B.inputs["Normal"])
    def kir(x, y, t):
        t_ = 0; g_ = 1
        for o_ in range(5): v = noise.noise(Vector((x*(16*1.9**o_)+t, y*(16*1.9**o_)-t, t*1.7+o_))); t_ += g_*(1-abs(v)*2.2); g_ *= .5
        return t_
    for t, h0, a, sx, sy, ox, oy, rz in ((1.3, .010, .0105, 1.12, 1.20, 0, 0, 4), (4.1, .017, .0110, .86, .92, -.035, .012, 23), (7.7, .018, .0100, .80, .78, .060, .022, -17)):
        def f(u, v):
            x, y = (u-.5)*W*sx, (v-.5)*D_*sy; h = h0+a*kir(x, y, t)*.9; X, Y = x*math.cos(math.radians(rz))-y*math.sin(math.radians(rz))+ox, x*math.sin(math.radians(rz))+y*math.cos(math.radians(rz))+oy; kx = max(0, abs(X)-(W/2-.022)); ky = max(0, abs(Y)-(D_/2-.022)); yk = 1.7*max(kx, ky)+.006*yum((max(kx, ky)-.004)/.02)
            lx, ly = W/2-.0052, D_/2-.0052; return (max(-lx, min(lx, X)), max(-ly, min(ly, Y)), min(h+yk, H-.006+.010*noise.noise(Vector((x*30, y*30, t)))))
        O.append(d.ag("Ipek", 260, 190, f, ik))
    kl = E2['kilif']; a = kl("Kilif krem", "#D9D0C0", "#F0E9DB", (-.050, .030, .0480), 9, 82, 1.0); b = kl("Kilif bordo", "#4A0A17", "#7A1E2D", (.028, -.022, .0520), 5, 80, 1.0); O += [a, b]
    m = d.grup("Kargo kutusu", *O, konum=konum, don=don)
    im = Image.new("RGBA", (2400, 400), (0, 0, 0, 0)); q = ImageDraw.Draw(im); ft = ImageFont.truetype(F+"EBG-500.ttf", 200); x = 60
    for h in "CASE DE LUEVRA": q.text((x, 290), h, font=ft, fill=(38, 20, 16, 235), anchor="ls"); x += q.textlength(h, font=ft)+26
    al = np.asarray(im).astype(float); nn = np.random.default_rng(4).random(al.shape[:2]); import scipy.ndimage as nd; nn = nd.gaussian_filter(nn, 1.6); nn = (nn-nn.mean())/nn.std(); al[..., 3] *= np.clip(1.02-.5*np.clip(nn-1.0, 0, 1), 0, 1); im = Image.fromarray(al.astype("uint8")).crop((0, 100, int(x)+40, 340)); im.save("/home/claude/is/n2/luevra-baski.png")
    mb = s.malzeme("Baski", "#26140F", 0, .8); N, L, B = d.dn(mb); t = N.new("ShaderNodeTexImage"); t.image = bpy.data.images.load("/home/claude/is/n2/luevra-baski.png"); L.new(uvd(N), t.inputs[0]); L.new(t.outputs[1], B.inputs["Alpha"]); en_ = .150; o = d.ag("Baski", 40, 4, lambda u, v: ((u-.5)*en_, .048+(v-.5)*en_*im.height/im.width, K+.00030), mb); o.parent = ark; return m
def pecete(en, boy, konum, don, tohum=1, boya=None):
    """Dörde katlanmış keten peçete: yumuşak kat kenarı, hafif dalga"""
    mt = keten_mat(boya, 1/1.1, .9, uv=False); O = []
    for i in range(3):
        k = .0026*i; e = en-.004*i-.002*(i == 1); b_ = boy-.003*i
        def f(u, v, k=k, i=i):
            a = 2*math.pi*v; ce, se = math.cos(a), math.sin(a); y = b_/2*math.copysign(abs(ce)**.10, ce); zz = .0013*math.copysign(abs(se)**.6, se); x = (u-.5)*e; w = .0022*noise.noise(Vector((x*13+tohum, y*13, i*.35)))+.0012*noise.noise(Vector((x*34, y*34, i*.5+tohum)))
            return (x+.0009*noise.noise(Vector((y*60, i, 1))), y+.0009*noise.noise(Vector((x*60, i, 2))), max(.0002, .0014+k+zz+max(-.001, w)*(1+.4*i)))
        O.append(d.ag("Pecete", 150, 220, f, mt))
    return d.grup("Pecete", *O, konum=konum, don=don)
def supur(ad, yol, kesit, mt, kapali=False):
    """yol: (nokta, yan yön), kesit(t) -> [(yan, üst)]"""
    V = []; n = len(yol); m = None
    for i, (q, yn) in enumerate(yol):
        ks = kesit(i/(n-1)); m = len(ks); V += [Vector(q)+Vector(yn)*a+Vector((0, 0, 1))*b for a, b in ks]
    f = [(i*m+j, i*m+(j+1) % m, (i+1)*m+(j+1) % m, (i+1)*m+j) for i in range(n-1) for j in range(m)]
    f += [tuple(range(m))[::-1], tuple(range((n-1)*m, n*m))]; me = bpy.data.meshes.new(ad); me.from_pydata(V, [], f); o = yumusak(bag(bpy.data.objects.new(ad, me))); me.materials.append(mt); me.set_sharp_from_angle(angle=math.radians(38)); return o
def makas(konum, don, aci=11, olcek=1.0):
    """Berber makası: içi oyuk namlu, ince boyun, oval parmak halkası, parmak desteği, vida"""
    ce = d.celik("Makas celik", "#CFCDC9", .16); pr = z.pirinc("Vida pirinc", "#C09A5E", .20, .4); Y = []
    for sg in (1, -1):
        N_ = 60; nam = [((.098*i/(N_-1), 0, 0), (0, sg, 0)) for i in range(N_)]
        def kn(t): g_ = .0056*(1-t)**.62*(1+.10*math.sin(t*3))+.0004; h = .0021*(1-t)**.5+.0005; return [(-.0014*(1-t), 0), (g_*.55-.0014, 0), (g_-.0014, .0002), (g_-.0012, h*.35), (g_*.62-.0014, h), (g_*.25-.0014, h*.92), (-.0014*(1-t)-.0001, h*.30)]
        a = supur("Namlu", nam, kn, ce); P_ = []; M = 50
        for i in range(M+1): t = i/M; x = -.052*t; y = sg*(-.0008-.0040*t-.0030*t*t); P_.append(((x, y, 0), Vector((sg*(.0040+.0060*t)/.052*0, 1, 0))))
        def kb(t): w = .0046-.0020*math.sin(math.pi*min(1, t*1.15))**.8; h = .0032-.0006*t; return [(w*.5*math.cos(q), h/2+h/2*math.sin(q)) for q in [2*math.pi*j/20 for j in range(20)]]
        b = supur("Boyun", P_, kb, ce); hl = d.ag("Halka", 97, 25, lambda u, v: ((.0128+.0026*math.cos(6.2832*v)*(1+.25*math.cos(6.2832*u)))*math.cos(6.2832*u)*1.16, (.0108+.0026*math.cos(6.2832*v))*math.sin(6.2832*u), .0017+.0021*math.sin(6.2832*v)), ce); hl.location = (-.0655, sg*(-.0128), 0); hl.rotation_euler.z = math.radians(8*sg)
        O = [a, b, hl]
        if sg > 0:
            ds = [((-.0800-.020*t, -.0145-.0075*t*t-.001, 0), Vector((.45*t, 1, 0)).normalized()) for t in [i/20 for i in range(21)]]; O.append(supur("Destek", ds, lambda t: [((.0021-.0004*t)*math.cos(q)*(math.sqrt(max(.02, 1-max(0, (t-.86)/.14)**2))), .0017+(.0015-.0003*t)*math.sin(q)*(math.sqrt(max(.02, 1-max(0, (t-.86)/.14)**2)))) for q in [2*math.pi*j/18 for j in range(18)]], ce))
        g_ = d.grup("Yari", *O); g_.rotation_euler.z = math.radians(aci/2*sg); g_.location.z = .0006+(.0023 if sg > 0 else 0); Y.append(g_)
    vd = ata(s.donel("Vida", [(0, .0062), (.0008, .0063), (.0030, .0062), (.0038, .0057), (.0041, .0049), (.0041, .0030)], 72), pr); yv = ata(s.kutu("Vida yarik", (.0064, .0008, .0006), (0, 0, .0062)), s.malzeme("Yarik", "#1A1410", 0, .6)); yv.rotation_euler.z = .7
    return d.grup("Makas", *Y, vd, yv, konum=konum, don=don, olcek=olcek)
def tarak(konum, don):
    bg = s.malzeme("Kaplumbaga", "#2E150A", 0, .14, **{"Coat Weight": .7, "Coat Roughness": .05, "Subsurface Weight": .25, "Subsurface Scale": .004}); N, L, B = d.dn(bg); n = z._nz(N, L, d._ko(N), 62, 5, 1.8, .6); L.new(z._ramp(N, L, n.outputs[0], [(.36, "#1A0B05"), (.52, "#43200D"), (.66, "#9A5A24"), (.78, "#B8782F")]).outputs[0], B.inputs["Base Color"]); O = []
    O.append(c.loft("Sirt", [(.176, .0085, .0040, .0004), (.1772, .0097, .0046, .0010), (.1772, .0097, .0046, .0024), (.176, .0085, .0040, .0031)], mat=bg)); O[-1].location.y = .0120
    for sx in (-1, 1): u = c.loft("Uc dis", [(.0034, .0285, .0015, .0005), (.0042, .0293, .0018, .0011), (.0042, .0293, .0018, .0023), (.0034, .0285, .0015, .0030)], mat=bg); u.location = (sx*.0865, .0022, 0); O.append(u)
    def dis(w):
        V = []; n = 12; ns = 10; f = []
        for i in range(ns+1):
            t = i/ns; k = (1-.55*t)*math.sqrt(max(.03, 1-max(0, (t-.88)/.12)**2)); a, b_ = w/2*k, .00125*(1-.35*t)*math.sqrt(max(.03, 1-max(0, (t-.88)/.12)**2)); V += [(a*math.cos(q), .0085-.0215*t, .00175+b_*math.sin(q)) for q in [2*math.pi*j/n for j in range(n)]]
        f = [(i*n+j, (i+1)*n+j, (i+1)*n+(j+1) % n, i*n+(j+1) % n) for i in range(ns) for j in range(n)]+[tuple(range(ns*n, ns*n+n))]; me = bpy.data.meshes.new("Dis"); me.from_pydata(V, [], f); [setattr(p, "use_smooth", True) for p in me.polygons]; me.materials.append(bg); return me
    ka, in_ = dis(.0019), dis(.0011); x = -.0828
    while x < .0830:
        k = x < -.004; o = bag(bpy.data.objects.new("Dis", ka if k else in_)); o.location.x = x; O.append(o); x += .0031 if k else .0019
    return d.grup("Tarak", *O, konum=konum, don=don)
def ciltli(konum, don, W=.170, D_=.235, H=.024, yazi="RANDEVU"):
    """Bez ciltli defter: yuvarlak sırt oluğu, tek tek sayfalar, yaldız baskı, kurdele"""
    bz = keten_mat("#451020", 1/1.1*1.9, .7, uv=False, tuy=.1); O = []; KP = .0028
    for zz in (0, H-KP): O.append(c.loft("Kapak", [(W-.0008, D_-.0008, .0022, zz), (W, D_, .0026, zz+.0005), (W, D_, .0026, zz+KP-.0005), (W-.0008, D_-.0008, .0022, zz+KP)], mat=bz))
    def sirt(u, v): a = math.pi*(v-.5); return (-W/2+.004-.0052*math.cos(a), (u-.5)*(D_-.0006), H/2+(H/2)*math.sin(a))
    o = d.ag("Sirt", 60, 30, sirt, bz); so = o.modifiers.new("k", "SOLIDIFY"); so.thickness = .0016; so.offset = 0; O.append(o)
    kb = s.malzeme("Sayfa kenari", "#EADFC9", 0, .88); N, L, B = d.dn(kb); L.new(z._ramp(N, L, N.new("ShaderNodeObjectInfo").outputs["Random"], [(0, "#D3C6AD"), (.5, "#EADFC9"), (1, "#F5ECDB")]).outputs[0], B.inputs["Base Color"]); n = int((H-2*KP)/.00019); of = 0
    for i in range(n):
        if i % 10 == 0: of = R.gauss(0, .00022)
        q = s.kutu("Yaprak", (W-.0075, D_-.0075+R.gauss(0, .00012), .00013), (.0003+of+R.gauss(0, .00007), of*.7, KP+(i+.5)*(H-2*KP)/n)); O.append(ata(q, kb))
    vr = z.pirinc("Yaldiz", "#B9924F", .34, .8); t = c.yaz("Baslik", yazi, .0125, F+"EBG-500.ttf", vr, col, (.002, -D_/2+.032, H+.00006), kalin=.00004); t.data.space_character = 1.28; O.append(t)
    for a, b in (((W-.022, .0005), (0, D_/2-.011)), ((W-.022, .0005), (0, -D_/2+.011)), ((.0005, D_-.0215), (W/2-.011, 0)), ((.0005, D_-.0215), (-W/2+.011, 0))): O.append(ata(s.kutu("Cizgi", (*a, .00006), (*b, H+.00004)), vr))
    def kur(u, v): return (.030+(u-.5)*.006+.010*v*v, -D_/2+.02-v*.080, H*.40*(1-v)**1.6+.0010+.0036*abs(math.sin(v*5.0))*(1-v)+.0002)
    k = d.ag("Kurdele", 9, 80, kur, s.malzeme("Saten", "#4E0C19", 0, .40, **{"Sheen Weight": .3})); k.modifiers.new("K", "SOLIDIFY").thickness = .0002; O.append(k)
    return d.grup("Defter", *O, konum=konum, don=don)
if SAHNE == "mektup":
    # tepeden: boş kâğıt, yazıyı sayfa yazar. Kâğıdın yeri ve kamera eskisiyle aynı (satis.css .il-kagit ona göre).
    duzlem("Masa", 1.6, 1.6, ahsap_mat("ceviz", (.17, .31, 0), 0, boya="#A8968C"))
    dr = d.deri("Sumen", "#360813", "#571724", 780, .46, .42); ata(c.loft("Sumen", [(.330, .430, .009, 0), (.3335, .4335, .0105, .0007), (.334, .434, .0108, .0018), (.3335, .4335, .0105, .0030), (.3318, .4318, .0098, .0036)], mat=dr), dr)
    dikis(koseli(.322, .422, .0065, .0036), s.malzeme("Dikis ipi", "#B48A5E", 0, .7))
    km = kagit_mat("Mektup kagidi", "#F2E9D8", None, .24, .12, 46)
    kagit_yaprak("Alt kagit", .236, .330, km, (-.0105, .0045, .0039), -.7, lambda x, y: .0003+.0006*yum((x-.06)/.06)*yum((y+.05)/-.1), 9)
    dl = lambda x, y: .00055+.0005*math.sin(x*21+y*9)+.0006*noise.noise(Vector((x*9, y*9, 2)))*.6+.0085*yum((x+.030)/-.095)**1.5*yum((y+.085)/-.085)**1.5+.0050*yum((x-.055)/.07)**1.5*yum((y-.10)/.07)**1.5+.0014*yum((x-.07)/.05)*yum((y+.11)/-.06)
    kagit_yaprak("Mektup", .236, .330, km, (-.012, .006, .0043), -1.6, dl, 4)
    zk = kagit_mat("Zarf kagidi", "#E6D8BF", None, .26, .06); G = d.grup("Zarf", *zarf(.165, .112, zk, 4), konum=(.128, .188, .0062), don=-24); G.rotation_euler.x = math.radians(-.7)
    bpy.context.view_layer.update(); a = math.radians(157); uc = Vector((.118, -.085)); y = Vector((-math.sin(a), math.cos(a))); K = yatir(kalem(), (.1105, -.1120), (.1105+.0525, -.1120+.1235))
    yon = (-.60, .48, .62); isik(yon, 4.9, .36, yum_=.8); hokka((-.196, .248)); golgelik(yon, dallar=(((-.36, -.02), (-.27, -.09), (-.21, -.17), (-.18, -.27)),), n=10); poz = .30
    KAM = lambda: d.kamera((0, 0, 1.6), (0, .0001, 0), 90, 11, None, EN, BOY)
elif SAHNE == "muhur":
    # bordo keten üstünde üst üste binen zarflar, akşam ışığı sağdan
    ortu([(-.02, .02, .17, .20, 0, .10), (.165, -.035, .03, .05)], keten_mat("#3E0A16", 1.0, .9, tuy=.10), .010, (.10, .0), 180)
    zk = [kagit_mat("Zarf kagidi %d" % i, h, None, .26, .06, c_) for i, (h, c_) in enumerate((("#EFE5D2", 40), ("#E8DBC3", 0), ("#F1E8D7", 0), ("#E9DDC8", 40), ("#EEE3CF", 0)))]; w, h = .165, .112; mm_ = mum_mat(("#3E0610", "#640E1E"))
    for i in range(5):
        P = zarf(w, h, zk[i], i+3, .0020+.0008*R.random(), mm_, .0128)
        if i == 4: bpy.data.objects.remove(P.pop())
        th = math.asin(.0034/(h*.62)) if i else 0; e = d.grup("Zarf%d" % i, *P, konum=(-.145+i*.050, .180-i*.078, .0012+h/2*math.sin(th)+.0002*i), don=-13+R.uniform(-2.2, 2.2)); e.rotation_euler.x = th
    damga2((.158, -.052, .001), 20, 1.3); q = muhur(.0128, 9, mm_); q.location = (.178, .046, .0011); q.rotation_euler.z = -.5; cubuk((.118, .100, .001), -34, mm_)
    yon = (.66, .34, .50); isik(yon, 5.4, .30, "#FFDDBB", .8, "sunset", 40); poz = .28; KAM = lambda: d.kamera((.030, -.70, .56), (.020, -.004, .008), 66, 9, (.04, -.03, .01), EN, BOY)
elif SAHNE == "kutu":
    duzlem("Masa", 2.4, 2.4, ahsap_mat("mese", (.1, .2, 0), 0, .10, (.42, .82), .6))
    kargo_kutusu((-.075, .035, 0), 11); tel = tel_yatay("luevra", (.205, -.045, 0), -14, 1.15)
    yon = (-.55, -.10, .60); isik(yon, 4.4, .55, "#FFF1E0", 1.1, "apartment", 90); poz = .20; KAM = lambda: d.kamera((.06, -.78, .70), (.035, .012, .025), 64, 9, (-.03, -.03, .05), EN, BOY)
elif SAHNE == "sise":
    duzlem("Masa", 2.6, 1.7, ahsap_mat("ceviz", (.42, .55, 0), 0, .30, (.26, .60), .5, "#C2AE9E"), (0, .05, 0)); dv = duzlem("Duvar", 4, 2.6, z.siva("Duvar", "#D9CDBB", "#CDBFA9", .30, 1.0, .92), (0, .66, 1.1)); dv.rotation_euler = (math.radians(90), 0, 0)
    E2["sise"]((-.135, .000, 0), 9); m_ = E2["m"]; k, _, cl, _ = c.dizustu(m_, "/home/claude/is/font/Inter-500.ttf", 108, "/home/claude/is/doku/karolivia-pc.png", 1.10); k.location = (.085, .115, 0); k.rotation_euler.z = math.radians(-13)
    pecete(.150, .118, (-.262, .030, 0), 17, 3, "#F4EEE2"); E2["tabak"]((-.258, .038, .0088), .046); zm = d.zeytin_mat()
    for i in range(15):
        a = i*2.4; r = .0085*math.sqrt(i) if i < 11 else .010*(i-11); bpy.ops.mesh.primitive_uv_sphere_add(radius=.0085, segments=40, ring_count=26, location=(-.258+r*math.cos(a), .038+r*math.sin(a), .0088+.0155+(0 if i < 11 else .0125)-.0010*(r/.028)+R.uniform(-.001, .001))); o = yumusak(bpy.context.object); o.scale = (1, 1.24, 1); o.rotation_euler = (R.uniform(-.5, .5), R.uniform(-.5, .5), R.uniform(0, 6)); ata(o, zm)
    d.dal([(-.330, -.085, .006), (-.27, -.092, .012), (-.21, -.108, .016), (-.15, -.128, .012), (-.095, -.150, .008)], 13, 4, .0021, 4)
    yon = (-.58, -.34, .60); isik(yon, 4.6, .42, "#FFE9D0", .8, "lobby", 60); golgelik(yon, dallar=(((-.62, .66), (-.40, .62), (-.18, .60), (.05, .62)),), n=11, dal_uzak=.6, olcek=1.8); poz = .22; KAM = lambda: d.kamera((-.02, -.86, .34), (-.012, .03, .105), 62, 8, (-.13, -.03, .1), EN, BOY)
elif SAHNE == "berber":
    duzlem("Tezgah", 2.2, 2.2, ahsap_mat("koyu", (.2, .4, 0), 0, .12, (.40, .78), .6)); m_ = E2["m"]
    ciltli((-.060, .010, 0), 12); tel_yatay("roveta", (-.056, .028, .0242), 3, 1.1); makas((.122, .070, 0), 62, 12); tarak((.150, -.082, 0), 15)
    yon = (.30, .62, .55); isik(yon, 5.6, .42, "#FFE4C8", .9, "apartment", 0); poz = .42; KAM = lambda: d.kamera((.012, -.60, .66), (.016, .006, .006), 66, 9, (-.03, -.02, .02), EN, BOY)
if YAK: v = [float(a) for a in YAK[6:].split(",")]; o = d.kamera((v[0], v[1]-.18, .5), (v[0], v[1], v[2]), v[3], 9, None, EN, BOY)
else:
    o = KAM()
    if SAHNE == "mektup": o.rotation_euler = (0, 0, 0)
if "--blend" in sys.argv: s.kaydet(CIK.replace(".png", ".blend"))
d.cek(CIK, EN, BOY, ORN, float(os.environ.get("POZ", poz)))
