"""Ana sayfa, öne çıkan yazının masası (28 Aralık, yeniden). python masa2.py CIKTI.png genis|dar EN ORNEK [yakin:x,y,en]
Ceviz masa, kenarı dikişli bordo deri sümen, yaprakları tek tek kitap, gerçek kadranlı cep saati. Dokular masa_doku.py ve ahsap.py."""
import sys, os, math, random, json, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy, numpy as np
from mathutils import Vector as V, Matrix, noise
import studyo as s, malz as z, cihaz as c, dogal as d
sc = s.temiz_sahne()
import gercek as g
CIK, TIP, EN, ORN = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]); GENIS = TIP == "genis"; GEN, BOYU = (.86, .46) if GENIS else (.25, .40); BOY = round(EN*BOYU/GEN); YAK = next((a[6:].split(",") for a in sys.argv if a.startswith("yakin:")), None)
R = random.Random(8); ata, yum, N2 = s.ata, g.yum, g.N2; PI = math.pi
def T(x, y, z_=0, a=0): return Matrix.Translation((x, y, z_)) @ Matrix.Rotation(a, 4, "Z")
def koy(M, *O):
    G = bpy.data.objects.new("G", None); g.bag(G); G.matrix_world = M
    for o in O: o.parent = G
    return G
def boru(ad, P, r, m, kapali=False, cz=10):
    cu = bpy.data.curves.new(ad, "CURVE"); cu.dimensions = "3D"; cu.bevel_depth = 1; cu.bevel_resolution = cz; cu.use_fill_caps = True; sp = cu.splines.new("POLY"); sp.points.add(len(P)-1); sp.use_cyclic_u = kapali
    for i, p in enumerate(P): sp.points[i].co = (*p, 1); sp.points[i].radius = r[i] if hasattr(r, "__len__") else r
    sp.use_smooth = True; o = bpy.data.objects.new(ad, cu); g.bag(o); cu.materials.append(m); return o
def cam(ad="Cam", hx="#FFFFFF", ior=1.5, koyu=.86):
    """Gölgesi simsiyah düşmeyen cam: gölge ışınında geçirgen"""
    m = bpy.data.materials.new(ad); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; N.clear(); o = N.new("ShaderNodeOutputMaterial"); k = N.new("ShaderNodeBsdfGlass"); k.inputs["Color"].default_value = s.renk(hx); k.inputs["Roughness"].default_value = 0; k.inputs["IOR"].default_value = ior; t = N.new("ShaderNodeBsdfTransparent"); t.inputs[0].default_value = (koyu, koyu*.98, koyu*.95, 1); lp = N.new("ShaderNodeLightPath"); mx = N.new("ShaderNodeMixShader"); L.new(lp.outputs["Is Shadow Ray"], mx.inputs[0]); L.new(k.outputs[0], mx.inputs[1]); L.new(t.outputs[0], mx.inputs[2]); L.new(mx.outputs[0], o.inputs[0]); return m
CAM = cam(); PR = z.pirinc("Pirinc", "#C9A063", .20, .45); PR2 = z.pirinc("Pirinc parlak", "#D6B47C", .13, .25)
# ---------- masa ve sümen
MASA = g.ahsap_mat("koyu", (.13, .31, 0), 0, .16, (.34, .72), .6); g.duzlem("Masa", 1.6, 1.2, MASA)
deri = d.deri("Sumen derisi", "#33060F", "#4A0E1B", 760, .46, .42); SW, SH, SK = (.335, .30, .0032) if GENIS else (.20, .30, .0032)
def levha(ad, w, h, k, m, pah=.0011):
    n = 26; v = []; hal = [(0, 0), (0, k*.45), (pah*.35, k*.82), (pah, k), (pah*3.4, k+.00012), (pah*5, k-.00012), (pah*7, k)]
    q = c.loft(ad, [(2*(w-a), 2*(h-a), .006, b) for a, b in hal], mat=m); return q
sm = levha("Sumen", SW, SH, SK, deri)
ip = s.malzeme("Dikis ipi", "#8A5A3A", 0, .62, **{"Sheen Weight": .3})
for sg in (-1, 1):                                                                     # sağ ve sol kenarda gerçek dikiş
    x = sg*(SW-.0068); y = -BOYU/2-.01
    while y < BOYU/2+.01: L_ = .0036+R.uniform(-.0002, .0002); boru("Dikis", [(x+R.uniform(-1, 1)*.00006, y+L_*t, SK-.0002+.00050*math.sin(PI*t)**.6) for t in (0, .12, .3, .5, .7, .88, 1)], .00036, ip, cz=4); y += L_+.0011
yl = z.pirinc("Yaldiz", "#B98A45", .34, .8)
for sg in (-1, 1):
    for dx, e in ((.0150, .00055), (.0172, .00020)): o = g.duzlem("Cizgi", e*2, 2*SH-.02, yl, (sg*(SW-dx), 0, SK+.00003))
# ---------- kitap
W, H = .186, .262; KB = {1: .0150, -1: .0118}; K0 = SK+.0030; KX, KY = (0, 0) if GENIS else (-.093, -.040)
def prof(sg, t, a, w):
    T_ = KB[sg]; h = t*T_*(1-math.exp(-(a/.0125)**1.25))+t*.0030*math.exp(-((a-.036)/.026)**2)
    return h+t*.00055*math.sin(w*5.1+sg)*a/W+t*.0008*(a/W)**2*math.sin(w*2.6+.6)-t*.0016*(a/W)**3
def sayfa(sg, t, boy, ny, nx, mat, kiv=None, y0=-H/2, y1=H/2, ek=0, kal=.00012):
    us = [boy*(i/(nx-1))**1.3 for i in range(nx)]; v = []
    for j in range(ny):
        w = j/(ny-1); x = 0; ph = prof(sg, t, 0, w)
        for i, a in enumerate(us):
            h = prof(sg, t, a, w)
            if i: x += math.sqrt(max((us[i]-us[i-1])**2-(h-ph)**2, 1e-12))
            ph = h; e = kiv(a/boy, w) if kiv else 0; v.append((sg*(x-e*.22), y0+(y1-y0)*w, K0+h+ek+e))
    f = [(j*nx+i, j*nx+i+1, (j+1)*nx+i+1, (j+1)*nx+i) for j in range(ny-1) for i in range(nx-1)]; f = [q[::-1] for q in f] if sg < 0 else f
    me = bpy.data.meshes.new("Sayfa"); me.from_pydata(v, [], f); uv = me.uv_layers.new(name="UV")
    for l in me.loops: k = l.vertex_index; a = us[k % nx]/boy; uv.data[l.index].uv = (a if sg > 0 else 1-a, (k//nx)/(ny-1))
    o = g.yumusak(g.bag(bpy.data.objects.new("Sayfa", me))); me.materials.append(mat); so = o.modifiers.new("k", "SOLIDIFY"); so.thickness = kal; so.offset = 1; return o
def sayfa_mat(ad, res, ka=None):
    m = s.malzeme(ad, "#F3ECDD", 0, .82, **{"Specular IOR Level": .26, "Subsurface Weight": .12, "Subsurface Scale": .0008}); N, L, B = d.dn(m); u = g.uvd(N); L.new(g.gor(N, L, res, u), B.inputs["Base Color"]); ko = d._ko(N); a = z._nz(N, L, ko, 1500, 5, .5, .65); b = z._nz(N, L, ko, 55, 5); h = d._bump(N, L, a.outputs[0], .20, .00012, d._bump(N, L, b.outputs[0], .16, .0007))
    if ka: h = d._bump(N, L, g.gor(N, L, ka, u, False), .6, .00045, h)
    L.new(h, B.inputs["Normal"]); return m
kb = s.malzeme("Kagit blok", "#E9DEC6", 0, .9, **{"Specular IOR Level": .2}); N, L, B = d.dn(kb); L.new(z._ramp(N, L, N.new("ShaderNodeObjectInfo").outputs["Random"], [(0, "#C9B893"), (.5, "#E2D4B6"), (1, "#EFE4CC")]).outputs[0], B.inputs["Base Color"]); KT = []
for sg in (1, -1):
    n = int(KB[sg]/.00026); of = oy = 0
    for i in range(n):
        if i % 8 == 0: of = R.gauss(0, .00050); oy = R.gauss(0, .00030)
        t = (i+R.uniform(-.2, .2)+(.45 if i % 8 == 0 else 0))/n; yy = oy+R.gauss(0, .00007); KT.append(sayfa(sg, t, W+of+R.gauss(0, .00013)-.0009, 7, 30, kb, None, -H/2+yy, H/2+yy))
kr = lambda a, w: .0120*yum((a-.62)/.52)**1.7*yum((.42-w)/.50)**1.4+.0016*yum((a-.6)/.5)
kr2 = lambda a, w: .0045*yum((a-.62)/.52)**1.7*yum((.44-w)/.50)**1.4+.0005*yum((a-.6)/.5)
kl = lambda a, w: .0050*yum((a-.60)/.55)**1.6*yum((w-.45)/.7)
SG = sayfa_mat("Sayfa sag", "masa-sag.png"); KT += [sayfa(1, 1, W-.0003, 50, 90, SG, kr2, ek=.00014), sayfa(1, 1, W, 90, 130, SG if GENIS else sayfa_mat("Sayfa dar", "masa-sagdar.png", "masa-sagdar-h.png"), kr, ek=.00034), sayfa(-1, 1, W-.0004, 30, 80, SG, None, ek=.00012), sayfa(-1, 1, W, 90, 130, sayfa_mat("Sayfa sol", "masa-sol.png", "masa-sol-h.png"), kl, ek=.00030)]
kd = d.deri("Kapak derisi", "#430917", "#651828", 900, .42, .45); kp = c.loft("Kapak", [(2*W+.0095, H+.0090, .0040, 0), (2*W+.0110, H+.0105, .0046, .0006), (2*W+.0110, H+.0105, .0046, .0021), (2*W+.0098, H+.0093, .0040, .0029)], mat=kd); kp.location.z = SK; KT.append(kp)
ib = s.malzeme("Siraz ipegi", "#6B1626", 0, .5, **{"Sheen Weight": .5})                                    # şiraze
for sy in (-1, 1): KT.append(boru("Siraze", [(x*.0011, sy*(H/2+.0002), K0+.0008+.0030*(1-abs(x)/9)**.5) for x in range(-9, 10)], .0011, ib, cz=5))
# kurdele: olukta yatar, alttan sümene iner
km = s.malzeme("Serit", "#5A0F1E", 0, .40, **{"Sheen Weight": .5, "Anisotropic": .5}); N, L, B = d.dn(km); w_ = N.new("ShaderNodeTexWave"); w_.inputs["Scale"].default_value = 60; w_.bands_direction = "X"; L.new(g.uvd(N), w_.inputs[0]); L.new(d._bump(N, L, w_.outputs[0], .3, .0001), B.inputs["Normal"])
yol = [(.0075, H/2+.0006, K0+.0050), (.0078, .10, K0+.0060), (.0082, .03, K0+.0060), (.0080, -.05, K0+.0060), (.0088, -.115, K0+.0062), (.0094, -H/2-.0005, K0+.0055), (.0102, -H/2-.0055, SK+.0052), (.0118, -H/2-.012, SK+.0010), (.0160, -H/2-.026, SK+.0007), (.0250, -H/2-.044, SK+.0008), (.0310, -H/2-.060, SK+.0012), (.0300, -H/2-.078, SK+.0007)]
cu = bpy.data.curves.new("Serit", "CURVE"); cu.dimensions = "3D"; sp = cu.splines.new("NURBS"); sp.points.add(len(yol)-1); sp.order_u = 4; sp.use_endpoint_u = True; sp.resolution_u = 18; cu.extrude = .0033; cu.bevel_depth = .00007; cu.twist_mode = "Z_UP"
for p, a in zip(sp.points, yol): p.co = (*a, 1); p.tilt = math.radians(90 if a[2] < .009 else 58)
o = g.bag(bpy.data.objects.new("Serit", cu)); cu.materials.append(km); KT.append(o)
koy(T(KX, KY), *KT); bpy.context.view_layer.update()
yz = g.yuzey_z
def oturt(O, x, y, aci, r):
    """Üç noktadan yüzeye oturur: gerçek değme düzlemi"""
    P = [V((x+r*math.cos(a), y+r*math.sin(a), 0)) for a in np.linspace(0, 2*PI, 48, endpoint=False)]; Z = np.array([[p.x-x, p.y-y, 1] for p in P]); h = np.array([yz(p) for p in P]); A, B_, C_ = np.linalg.lstsq(Z, h, rcond=None)[0]; kay = max(h-(Z@np.array([A, B_, C_]))); n = V((-A, -B_, 1)).normalized(); q = V((0, 0, 1)).rotation_difference(n); return koy(Matrix.Translation((x, y, C_+kay+2e-5)) @ q.to_matrix().to_4x4() @ Matrix.Rotation(aci, 4, "Z"), *O)
# ---------- cep saati
def saat(x, y, aci, r):
    kd_ = s.malzeme("Mine", "#EFE8D8", 0, .16, **{"Coat Weight": .7, "Coat Roughness": .05, "Subsurface Weight": .1, "Subsurface Scale": .001}); N, L, B = d.dn(kd_); L.new(g.gor(N, L, "kadran.png", g.uvd(N)), B.inputs["Base Color"])
    ce = s.malzeme("Mavi celik", "#141C38", 1, .18); O = []; dn = lambda ad, p, m, n=160: O.append(ata(s.donel(ad, [(a*r, b*r) for a, b in p], n), m))
    dn("Kasa", [(0, .0), (.70, .0), (.86, .020), (.955, .070), (.985, .120), (.990, .150)], PR2); dn("Kusak", [(.990, .150), (1.0, .160), (1.0, .235), (.990, .245)], PR); dn("Cember", [(.990, .245), (.996, .262), (.985, .300), (.955, .328), (.915, .338), (.885, .330), (.868, .306), (.862, .276), (.862, .250)], PR2)
    me = O[-2]; n_ = 200
    for i in range(n_): a = 2*PI*i/n_; O.append(boru("Tirtil", [(1.0008*r*math.cos(a), 1.0008*r*math.sin(a), q*r) for q in (.166, .229)], .0040*r, PR, cz=1))
    K = .262*r; m_ = d.ag("Kadran", 97, 3, lambda u, v: (v*.864*r*math.cos(2*PI*u), v*.864*r*math.sin(2*PI*u), K), kd_)
    for l in m_.data.loops: q = m_.data.vertices[l.vertex_index].co; m_.data.uv_layers[0].data[l.index].uv = (q.x/(.864*r)*.5*.985+.5, q.y/(.864*r)*.5*.985+.5)
    O.append(m_)
    def ibre(a, P_, h, m, x0=0, y0=0): v = [(x_*r, y_*r, h*r) for x_, y_ in P_]; o = s._nesne("Ibre", v+[(q[0], q[1], q[2]-.004*r) for q in v], [tuple(range(len(v)))[::-1]]+[(i, (i+1) % len(v), (i+1) % len(v)+len(v), i+len(v)) for i in range(len(v))], (0, 0, 0)); ata(o, m); o.rotation_euler.z = -a; o.location = (x0*r, y0*r, 0); O.append(o)
    halka = lambda y_, q, k=20, ters=False: [(q*math.sin(b), y_+q*math.cos(b)) for b in np.linspace(0, 2*PI, k)]
    akrep = [(-.018, -.10), (-.013, .26), (-.050, .335), (-.055, .375), (-.030, .415), (-.008, .43), (0, .54), (.008, .43), (.030, .415), (.055, .375), (.050, .335), (.013, .26), (.018, -.10)]; yel = [(-.016, -.13), (-.010, .56), (-.026, .60), (-.022, .64), (0, .80), (.022, .64), (.026, .60), (.010, .56), (.016, -.13)]
    ibre(2*PI*(10+9/60)/12, akrep, .290, ce); ibre(2*PI*9/60, yel, .302, ce); ibre(2*PI*.37, [(-.006, -.06), (-.003, .19), (.003, .19), (.006, -.06)], .276, ce, 0, -.864*.985*.98*.50); dn("Mil", [(.022, .27), (.022, .312), (.014, .318), (0, .319)], PR2, 32)
    dn("Kristal", [(.868, .300), (.80, .338), (.62, .372), (.36, .392), (0, .400), (0, .388), (.36, .380), (.62, .360), (.80, .326), (.862, .292)], cam("Kristal", ior=1.46, koyu=.97), 128)
    ku = ata(s.donel("Kurma", [(0, 0), (.045*r, 0), (.045*r, .05*r), (.072*r, .06*r)]+[(.100*r, .075*r), (.104*r, .10*r), (.104*r, .17*r), (.098*r, .195*r), (.06*r, .215*r), (0, .222*r)], 64), PR); ku.rotation_euler.x = -PI/2; ku.location = (0, .985*r, .20*r); O.append(ku)
    for i in range(26): a = 2*PI*i/26; O.append(boru("Dis", [(.106*r*math.cos(a), (1.09+q)*r, .20*r+.106*r*math.sin(a)) for q in (0, .072)], .0075*r, PR, cz=1))
    b = [( .205*r*math.sin(a), 1.235*r-.215*r*math.cos(a), .20*r-.10*r*(1-math.cos(a))*.5) for a in np.linspace(.42, 2*PI-.42, 60)]; O.append(boru("Halka", b, .030*r, PR2, cz=8)); return oturt(O, x, y, aci, r*.70)
def zincir(P_, n0=0):
    """Halka halka zincir, her bakla altındaki yüzeye değer"""
    nk = [V((*p, 0)) for p in P_]; q = []
    for i in range(len(nk)-1):
        p0, p1, p2, p3 = nk[max(0, i-1)], nk[i], nk[i+1], nk[min(len(nk)-1, i+2)]
        for t in np.linspace(0, 1, 40, endpoint=False): q.append(.5*((2*p1)+(p2-p0)*t+(2*p0-5*p1+4*p2-p3)*t*t+(3*p1-p0-3*p2+p3)*t**3))
    bo = [0]; [bo.append(bo[-1]+(q[i]-q[i-1]).length) for i in range(1, len(q))]; t = 0; k = 0; me = None; ad = .00365
    h = [yz(p) for p in q]; h = [max(h[max(0, i-5):i+6]) for i in range(len(h))]; h = np.convolve(np.pad(h, 6, mode="edge"), np.ones(13)/13, "valid"); h = np.maximum(h, [yz(p) for p in q])
    while t < bo[-1]:
        i = min(len(q)-2, int(np.searchsorted(bo, t))); c_ = q[i]; e = (q[min(len(q)-1, i+3)]-q[max(0, i-3)]); e.z = (h[min(len(q)-1, i+3)]-h[max(0, i-3)]); e.normalize(); yan = V((-e.y, e.x, 0)).normalized(); u = e.cross(yan); a = (.32 if k % 2 else -.95)+R.uniform(-.18, .18); y1 = yan*math.cos(a)+u*math.sin(a); z1 = yan*-math.sin(a)+u*math.cos(a)
        o = boru("Bakla", [V((c_.x, c_.y, h[i]+.0010+.0008*abs(math.sin(a))))+e*.00285*math.cos(b)*(1 if abs(math.cos(b)) < 2 else 1)+y1*.00170*math.sin(b)+z1*.00032*math.sin(2*b) for b in np.linspace(0, 2*PI, 22, endpoint=False)], .00050, PR, True, 5); t += ad; k += 1
if GENIS: S = (-.112, -.066, .34, .0265+.0095)
else: S = (KX+.146, KY+.189, .25, .0275)
saat(*S); bpy.context.view_layer.update(); a_ = S[2]; tx, ty = S[0]-1.45*S[3]*math.sin(a_), S[1]+1.45*S[3]*math.cos(a_)
if GENIS: zincir([(tx, ty), (tx-.020, ty+.012), (tx-.046, ty+.004), (tx-.066, ty-.026), (tx-.086, ty-.060), (tx-.112, ty-.074), (tx-.140, ty-.058), (tx-.168, ty-.066), (tx-.176, ty-.092)])
else: zincir([(tx, ty), (tx-.014, ty+.010), (tx-.04, ty+.012), (tx-.07, ty+.004), (tx-.10, ty+.012), (tx-.14, ty+.02)])
# ---------- büyüteç
def buyutec(x, y, aci, r):
    O = [ata(s.donel("Mercek", [(0, .0062), (r*.4, .0058), (r*.8, .0046), (r*.985, .0036), (r*.985, .0030), (r*.8, .0020), (r*.4, .0008), (0, .0004)], 160), cam("Mercek", ior=1.52, koyu=.93)), ata(s.donel("Cember", [(r*.965, .0050), (r*.985, .0068), (r*1.03, .0074), (r*1.075, .0066), (r*1.09, .0040), (r*1.075, .0010), (r*1.03, .0), (r*.985, .0006), (r*.965, .0022), (r*.975, .0036), (r*.965, .0050)], 200), PR2)]
    sa = g.ahsap_mat("ceviz", (.4, .2, 0), 90, .55, (.18, .42), .35, "#8A5A48"); sp_ = lambda ad, p, m: (lambda o: (setattr(o, "rotation_euler", (0, PI/2, 0)), setattr(o, "location", (r*1.07, 0, .0062)), O.append(ata(o, m))))(s.donel(ad, p, 72)); sp_("Boyun", [(0, 0), (.0034, 0), (.0034, .006), (.0052, .0075), (.0056, .010), (.0052, .0125), (.0040, .014), (.0052, .0155), (.0062, .018), (.0062, .0235), (.0056, .025)], PR2); sp_("Sap", [(.0056, .0245), (.0064, .030), (.0080, .050), (.0088, .072), (.0082, .096), (.0066, .112), (.0060, .1165)], sa); sp_("Dip", [(.0061, .116), (.0070, .1175), (.0072, .121), (.0060, .1245), (.0030, .1265), (0, .127)], PR2)
    G = koy(T(x, y, 0, aci), *O); bpy.context.view_layer.update(); ex = V((math.cos(aci), math.sin(aci), 0)); a = V((x, y, 0))-ex*r; b = V((x, y, 0))+ex*(r*1.07+.085); return G, a, b
def buyutec_koy(x, y, aci, r):
    za = max(yz((x+r*math.cos(t), y+r*math.sin(t))) for t in np.linspace(0, 2*PI, 24)); G, a, b = buyutec(x, y, aci, r); G.location.z = za; e = math.asin((.0088-.0062)/(r*2+.09)); G.rotation_euler = (Matrix.Rotation(aci, 4, "Z") @ Matrix.Rotation(-e, 4, "Y")).to_euler(); G.location.z += r*math.sin(e)
# ---------- yaprak
def yaprak(ad, x, y, aci, boy, kiv, t):
    m = s.malzeme("Yaprak "+ad+str(t), "#6E1A20", 0, .50, **{"Specular IOR Level": .38, "Subsurface Weight": .10, "Subsurface Scale": .0010}); N, L, B = d.dn(m); u = g.uvd(N); q = N.new("ShaderNodeTexImage"); q.image = bpy.data.images.load(N2+ad+"-r.png", check_existing=True); q.interpolation = "Cubic"; L.new(u, q.inputs[0]); L.new(q.outputs[0], B.inputs["Base Color"]); L.new(q.outputs[1], B.inputs["Alpha"]); L.new(d._bump(N, L, g.gor(N, L, ad+"-h.png", u, False), .9, .00055), B.inputs["Normal"])
    en = boy*.75
    def f(u_, v_):
        a = u_-.5; b = (v_-.5)*2; k = kiv*(.012*abs(b)**1.7*(1+.5*math.sin(u_*5+t))+.010*yum((u_-.62)/.42)**1.5+.006*yum((.25-u_)/.3))+.0011*math.sin(u_*17+b*5+t)*abs(b)+.0009*math.sin(b*9+t*2)*u_-.0014*math.exp(-(b/.10)**2); return (boy*a*(1-.05*kiv), en*.5*b*(1-.12*kiv*abs(b)), k)
    o = d.ag("Yaprak", 90, 70, f, m); P_ = [(-boy*.5+.001-boy*.30*q_, .006*q_**2*(1 if t % 2 else -1), kiv*.0022*(1-q_)+.0004) for q_ in np.linspace(0, 1, 14)]; sp = boru("Sap", P_, [.00062+.00035*q_**3 for q_ in np.linspace(0, 1, 14)], s.malzeme("Yaprak sapi", "#4A2A1A", 0, .55)); G = koy(T(x, y, 0, aci), o, sp); bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get()
    al = min((o.matrix_world @ q_.co).z for q_ in o.data.vertices if abs(q_.co.y) < en*.33 and abs(q_.co.x) < boy*.44); o.hide_viewport = True; h = max(yz((x+boy*.4*math.cos(aci)*w_, y+boy*.4*math.sin(aci)*w_)) for w_ in (-1, -.5, 0, .5, 1)); o.hide_viewport = False; G.location.z = h-al+.0001; return G
# ---------- mürekkep hokkası: köşeli kalın cam
def hokka(x, y, aci):
    gl = cam("Hokka cami", "#F4F6F2", 1.5, .55); mu = s.malzeme("Murekkep", "#0B0710", 0, .05, **{"Specular IOR Level": .6}); e = .052
    di = c.loft("Hokka", [(e*.96, e*.96, .008, 0), (e, e, .009, .0012), (e, e, .009, .030), (e*.96, e*.96, .010, .034), (e*.80, e*.80, .014, .0375), (.0300, .0300, .0149, .0395), (.0290, .0290, .0144, .0420), (.0290, .0290, .0144, .0500), (.0300, .0300, .0149, .0508), (.0300, .0300, .0149, .0525), (.0285, .0285, .0142, .0530), (.0230, .0230, .0114, .0530), (.0225, .0225, .0112, .0522), (.0225, .0225, .0112, .0390), (e*.76, e*.76, .012, .0350), (e*.80, e*.80, .010, .030), (e*.80, e*.80, .010, .0062), (e*.76, e*.76, .010, .0052)], mat=gl)
    ic = c.loft("Murekkep", [(e*.758, e*.758, .010, .00525), (e*.798, e*.798, .010, .0063), (e*.798, e*.798, .010, .0240)], mat=mu); return koy(T(x, y, max(yz((x+a, y+b)) for a in (-.02, 0, .02) for b in (-.02, 0, .02)), aci), di, ic)
def kapak(x, y): O = [ata(s.donel("Kapak", [(0, 0), (.0165, 0), (.0172, .0008), (.0172, .0110), (.0164, .0124), (.0135, .0128), (.0128, .0122), (.0060, .0122), (.0052, .0130), (0, .0131)], 128), PR)]+[boru("Dis", [(.0173*math.cos(a), .0173*math.sin(a), h) for h in (.0014, .0104)], .00040, PR, cz=1) for a in np.linspace(0, 2*PI, 80, endpoint=False)]; return koy(T(x, y, yz((x, y))), *O)
if GENIS:
    buyutec_koy(-.322, .070, -1.02, .046); hokka(.292, .138, .22); kapak(.352, .098); bpy.context.view_layer.update()
    g.yatir(g.kalem(), (.262, .022), (.312, -.108))
    yaprak("yap1", -.372, -.142, 2.75, .078, 1.0, 1); yaprak("yap2", -.300, -.176, .55, .060, .8, 2); yaprak("yap3", .372, -.150, .95, .070, 1.1, 3)
    # köşede kapalı cilt
    kz = [c.loft("Alt kapak", [(.236, .168, .003, 0), (.238, .170, .003, .0006), (.238, .170, .003, .0024), (.236, .168, .003, .0030)], mat=d.deri("Taba deri", "#43230F", "#6B4022", 780, .42, .50))]; ust = kz[0].copy(); ust.data = kz[0].data; g.bag(ust); ust.location.z = .0225; kz.append(ust)
    for i in range(70): a = R.gauss(0, .0003); o = g.duzlem("Yaprak", .230+a, .162+R.gauss(0, .0002), kb, (.001+a, 0, .0031+i*.000276)); so = o.modifiers.new("k", "SOLIDIFY"); so.thickness = .00016; kz.append(o)
    st = ata(s.kutu("Sirt", (.236, .006, .0255), (0, -.0835, .01275), .0028), kz[0].data.materials[0]); kz.append(st)
    for i in range(5): kz.append(boru("Kabara", [(-.09+i*.045, -.0868, h) for h in np.linspace(.002, .0235, 8)], .0016, kz[0].data.materials[0], cz=5))
    for a, e in ((.006, .0005), (.0078, .0002)):
        for sx, sy, l1, l2 in ((0, 1, .119-a, 0), (0, -1, .119-a, 0), (1, 0, 0, .085-a), (-1, 0, 0, .085-a)): kz.append(g.duzlem("Yaldiz", l1*2 if l1 else e*2, l2*2 if l2 else e*2, yl, (sx*(.119-a), sy*(.085-a), .02553)))
    koy(T(-.398, .205, 0, .20), *kz)
else:
    bpy.context.view_layer.update(); yaprak("yap2", .072, -.187, 2.7, .040, .9, 2)
# ---------- ışık ve kamera
for q in [o for o in sc.objects if o.type == "LIGHT"]: bpy.data.objects.remove(q)
d.gun((-.66, .46, .60), float(os.environ.get("GUC", ".5")), "#FFE3C4", 2.2, float(os.environ.get("ORT", ".13")), os.environ.get("HDR", "interior"), float(os.environ.get("HDON", "40")), None)
def alan(yer, hedef, boy, guc, renk): l = bpy.data.lights.new("Alan", "AREA"); l.shape = "DISK"; l.size = boy; l.energy = guc; l.color = s.renk(renk)[:3]; o = g.bag(bpy.data.objects.new("Alan", l)); o.location = yer; o.rotation_euler = (V(hedef)-V(yer)).to_track_quat("-Z", "Y").to_euler(); o.visible_camera = False; return o
if GENIS: alan((-.86, .62, .62), (.02, .0, 0), .16, float(os.environ.get("LAM", "26")), "#FFDDB4"); alan((.9, .9, 1.3), (.1, 0, 0), .9, 5, "#D9D6E6")
else: alan((-.50, .46, .46), (.0, .0, 0), .10, float(os.environ.get("LAM", "9")), "#FFDDB4"); alan((.5, .5, .9), (0, 0, 0), .5, 1.6, "#D9D6E6")
UZ = 2.6; kam = d.kamera((0, 0, UZ), (0, 0, .012), 36*(UZ-.012)/max(GEN, BOYU), 11, (0, .02, .02), EN, BOY); kam.rotation_euler = (0, 0, 0)
if YAK: x, y, e = map(float, YAK); kam.location = (x, y, UZ); kam.data.lens = 36*UZ/e; kam.data.dof.use_dof = False
from bpy_extras.object_utils import world_to_camera_view as wv
bpy.context.view_layer.update(); iz = lambda p: (lambda q: (round(q.x*100, 3), round((1-q.y)*100, 3)))(wv(sc, kam, V(p)))
ust = KY+(H/2-.030 if GENIS else -.004); a = iz((KX+.026, ust, K0+.015)); b = iz((KX+W-.020, KY-H/2+(.030 if GENIS else .010), K0+.015)); json.dump({"oran": GEN/BOYU, "sayfa": [a[0], a[1], round(b[0]-a[0], 3), round(b[1]-a[1], 3)]}, open(CIK.replace(".png", ".json"), "w"))
s.render_ayar(EN, BOY, ORN, "AgX - Medium High Contrast"); cy = sc.cycles; cy.max_bounces = 10; cy.transmission_bounces = 10; cy.transparent_max_bounces = 12; cy.caustics_reflective = cy.caustics_refractive = False; cy.adaptive_threshold = .015; cy.sample_clamp_indirect = 6; sc.view_settings.exposure = float(os.environ.get("POZ", "0")); sc.render.threads_mode = "FIXED"; sc.render.threads = 4
if "--blend" in sys.argv: s.kaydet(CIK.replace(".png", ".blend"))
t = time.time(); print(s.render(CIK), round(time.time()-t, 1), flush=True)
