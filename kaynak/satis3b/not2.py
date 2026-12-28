"""Hizmetler, son bölüm: keten örtüde açık defter, dolma kalem, Türk kahvesi (28 Aralık). python not2.py CIKTI EN BOY ORNEK [genis|dik|yakin:kalem|yakin:fincan|yakin:yazi]
Dokular n2/doku2.py, örtünün kırışıkları n2/ortu.py (gerçek kumaş hesabı)."""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy, numpy as np
from mathutils import Vector, noise, Matrix
import studyo as s, malz as z, cihaz as c, dogal as d
N2 = "/home/claude/is/n2/"; CIK, EN, BOY, ORN = sys.argv[1], *map(int, sys.argv[2:5]); KADRAJ = sys.argv[5] if len(sys.argv) > 5 else "genis"
sc = s.temiz_sahne(); col = sc.collection; R = random.Random(5); ata = s.ata
def gor(N, L, yol, uv=None, renk=True):
    t = N.new("ShaderNodeTexImage"); t.image = bpy.data.images.load(N2+yol); t.interpolation = "Cubic"; t.extension = "MIRROR"
    if not renk: t.image.colorspace_settings.name = "Non-Color"
    if uv is not None: L.new(uv, t.inputs[0])
    return t.outputs[0]
def uvd(N): return N.new("ShaderNodeTexCoord").outputs["UV"]
def yum(a): a = min(1, max(0, a)); return a*a*(3-2*a)
# ---------- keten örtü
DEF, DDON = Vector((.150, .0, 0)), -7.0   # defterin yeri ve dönüşü
FIN = Vector((.342, .150, 0))
D = np.load(N2+"ortu.npz"); q = D["q"].copy(); nx, ny = int(D["nx"])+0, int(D["ny"])+0
if len(q) != nx*ny: nx += 1; ny += 1
zt = q[:, 2]-q[:, 2].min(); KAL = .0010
rd = math.radians(-DDON); lx = (q[:, 0]-DEF.x)*math.cos(rd)-(q[:, 1]-DEF.y)*math.sin(rd); ly = (q[:, 0]-DEF.x)*math.sin(rd)+(q[:, 1]-DEF.y)*math.cos(rd)
uz = np.maximum(np.maximum(np.abs(lx)-.153, np.abs(ly)-.110), 0); k1 = np.clip(uz/.035, 0, 1); k2 = np.clip((np.hypot(q[:, 0]-FIN.x, q[:, 1]-FIN.y)-.030)/.040, 0, 1); k = np.minimum(k1, k2); k = k*k*(3-2*k)
zt = np.minimum(zt, .016)*k; me = bpy.data.meshes.new("Keten"); V = [(float(a), float(b), float(h)) for (a, b, _), h in zip(q, zt)]
me.from_pydata(V, [], [(j*nx+i, j*nx+i+1, (j+1)*nx+i+1, (j+1)*nx+i) for j in range(ny-1) for i in range(nx-1)]); uv = me.uv_layers.new(name="UV")
for l in me.loops: a = V[l.vertex_index]; uv.data[l.index].uv = (a[0]/1.1+.5, a[1]/.825+.5)
for p in me.polygons: p.use_smooth = True
ortu = bpy.data.objects.new("Keten", me); col.objects.link(ortu); sb = ortu.modifiers.new("s", "SUBSURF"); sb.levels = 0; sb.render_levels = 2
mk = s.malzeme("Keten", "#EDE3D2", 0, .92, **{"Specular IOR Level": .18, "Sheen Weight": .25, "Sheen Roughness": .5}); N, L, B = d.dn(mk); u = uvd(N); L.new(gor(N, L, "keten-r.png", u), B.inputs["Base Color"]); L.new(d._bump(N, L, gor(N, L, "keten-h.png", u, False), .9, .00034), B.inputs["Normal"]); ata(ortu, mk)
# ---------- defter
W, H = .148, .210; T = {1: .0088, -1: .0112}; K0 = .0026
def prof(sg, t, u_, v, ust=False):
    """u_: sırttan uzaklık (yay), v: 0..1 aşağıdan yukarı"""
    T_ = T[sg]; h = t*T_*(1-math.exp(-(u_/.0105)**1.25))+t*.0021*math.exp(-((u_-.030)/.021)**2)
    h += t*.00045*math.sin(v*5.1+sg)*u_/W+t*.0006*(u_/W)**2*math.sin(v*2.6+.6)
    return h
def yaprak(sg, t, boy=W, ny_=9, nx_=44, kiv=None, y0=-H/2, y1=H/2, mat=None, ad="Yaprak", ek=0):
    us = [boy*(i/(nx_-1))**1.35 for i in range(nx_)]; v = []; 
    for j in range(ny_):
        w = j/(ny_-1); x = 0; ph = prof(sg, t, 0, w)
        for i, a in enumerate(us):
            h = prof(sg, t, a, w)
            if i: x += math.sqrt(max((us[i]-us[i-1])**2-(h-ph)**2, 1e-12))
            ph = h; e = kiv(a/boy, w) if kiv else 0; v.append((sg*(x-e*.25), y0+(y1-y0)*w, K0+h+ek+e))
    f = [(j*nx_+i, j*nx_+i+1, (j+1)*nx_+i+1, (j+1)*nx_+i) for j in range(ny_-1) for i in range(nx_-1)]
    if sg < 0: f = [p[::-1] for p in f]
    m = bpy.data.meshes.new(ad); m.from_pydata(v, [], f); uv = m.uv_layers.new(name="UV")
    for l in m.loops: k = l.vertex_index; a = us[k % nx_]/boy; uv.data[l.index].uv = (a if sg > 0 else 1-a, (k//nx_)/(ny_-1))
    for p in m.polygons: p.use_smooth = True
    o = bpy.data.objects.new(ad, m); col.objects.link(o); m.materials.append(mat); so = o.modifiers.new("k", "SOLIDIFY"); so.thickness = .00011; so.offset = 1; return o
def sayfa_mat(ad, res, mur=None):
    mt = s.malzeme(ad, "#F3ECDD", 0, .80, **{"Specular IOR Level": .28, "Subsurface Weight": .12, "Subsurface Scale": .0008}); N, L, B = d.dn(mt); u = uvd(N); L.new(gor(N, L, res, u), B.inputs["Base Color"]); ko = d._ko(N)
    n = z._nz(N, L, ko, 1500, 5, .5, .65); n2 = z._nz(N, L, ko, 60, 5); h = d._bump(N, L, n.outputs[0], .20, .00012, d._bump(N, L, n2.outputs[0], .16, .0006))
    if mur:
        i = gor(N, L, mur, u, False); iv = N.new("ShaderNodeInvert"); L.new(i, iv.inputs[1]); h = d._bump(N, L, iv.outputs[0], .55, .00010, h)
        mr = N.new("ShaderNodeMapRange"); mr.inputs["To Min"].default_value = .80; mr.inputs["To Max"].default_value = .46; L.new(i, mr.inputs["Value"]); L.new(mr.outputs[0], B.inputs["Roughness"])
    L.new(h, B.inputs["Normal"]); return mt
kb = s.malzeme("Kagit blok", "#EFE6D3", 0, .88, **{"Specular IOR Level": .2}); N, L, B = d.dn(kb); L.new(z._ramp(N, L, N.new("ShaderNodeObjectInfo").outputs["Random"], [(0, "#D8CCB4"), (.5, "#EDE3CF"), (1, "#F6EEDF")]).outputs[0], B.inputs["Base Color"]); P = []
for sg in (1, -1):
    n = int(T[sg]/.00021); of = 0
    for i in range(n):
        if i % 8 == 0: of = R.gauss(0, .00042); oy = R.gauss(0, .00026)
        t = (i+R.uniform(-.2, .2)+(.45 if i % 8 == 0 else 0))/n; b = W+of+R.gauss(0, .00010)-.0007; P.append(yaprak(sg, t, b, 7, 30, None, -H/2+oy+R.gauss(0, .00005), H/2+oy+R.gauss(0, .00005), kb))
# sağ üst sayfa: alt köşesi hafif kalkık; altında boş bir sayfa daha görünüyor
kiv = lambda a, w: .0135*yum((a-.52)/.62)**1.6*yum((.62-w)/.72)**1.3
kiv2 = lambda a, w: .0035*yum((a-.55)/.6)**1.6*yum((.6-w)/.7)**1.3
P += [yaprak(1, 1, W+.0001, 60, 90, kiv2, ek=.00012, mat=sayfa_mat("Sayfa bos", "sayfa-bos.png"), ad="Bos sayfa"), yaprak(1, 1, W-.0002, 90, 120, kiv, ek=.00030, mat=sayfa_mat("Sayfa sag", "sayfa-sag.png", "murekkep-sag.png"), ad="Sag sayfa")]
kivs = lambda a, w: .0030*yum((a-.5)/.6)**1.5*yum((w-.3)/.8)
P += [yaprak(-1, 1, W-.0001, 90, 120, kivs, ek=.00020, mat=sayfa_mat("Sayfa sol", "sayfa-sol.png", "murekkep-sol.png"), ad="Sol sayfa")]
dr = d.deri("Kapak derisi", "#3F0A17", "#6A1F2C", 900, .50, .30); kp = c.loft("Kapak", [(2*W+.0070, H+.0070, .0050, 0), (2*W+.0082, H+.0082, .0056, .0006), (2*W+.0082, H+.0082, .0056, .0018), (2*W+.0072, H+.0072, .0051, .0025)], mat=dr); P.append(kp)
# dikiş ipi: ortadaki iki uzun dikiş
ip = s.malzeme("Iplik", "#EFE7D8", 0, .8)
for y0, y1 in ((.018, .052), (-.052, -.018)):
    cu = bpy.data.curves.new("Dikis", "CURVE"); cu.dimensions = "3D"; cu.bevel_depth = .00032; sp = cu.splines.new("POLY"); sp.points.add(11)
    for i, p in enumerate(sp.points): t = i/11; p.co = (.0001, y0+(y1-y0)*t, K0+.00045-.0010*(abs(2*t-1)**8), 1)
    o = bpy.data.objects.new("Dikis", cu); col.objects.link(o); cu.materials.append(ip); P.append(o)
# şerit ayraç: olukta yatar, alttan örtüye düşer
sm = s.malzeme("Serit", "#5A0F1E", 0, .42, **{"Sheen Weight": .4, "Anisotropic": .5}); N, L, B = d.dn(sm); mp = N.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (1, 3, 9000); w_ = N.new("ShaderNodeTexWave"); w_.inputs["Scale"].default_value = 26; w_.bands_direction = "X"; L.new(uvd(N), w_.inputs[0]); L.new(d._bump(N, L, w_.outputs[0], .25, .0001), B.inputs["Normal"])
yol = [(.0062, .1052, K0+.0043), (.0060, .06, K0+.0040), (.0068, 0, K0+.0042), (.0072, -.06, K0+.0044), (.0078, -.100, K0+.0047), (.0084, -.1078, K0+.0040), (.0094, -.1125, .0036), (.0120, -.124, .0024), (.0190, -.142, .0022), (.0300, -.158, .0024), (.0370, -.170, .0030)]
cu = bpy.data.curves.new("Serit", "CURVE"); cu.dimensions = "3D"; sp = cu.splines.new("NURBS"); sp.points.add(len(yol)-1); sp.order_u = 4; sp.use_endpoint_u = True; sp.resolution_u = 16; cu.extrude = .0026; cu.bevel_depth = .00006; cu.twist_mode = "Z_UP"
for p, a in zip(sp.points, yol): p.co = (*a, 1); p.tilt = math.radians(90 if a[2] < .0035 else 52)
so_ = bpy.data.objects.new("Serit", cu); col.objects.link(so_); cu.materials.append(sm); P.append(so_)
g = d.grup("Defter", *P, konum=(DEF.x, DEF.y, KAL), don=DDON)
bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get()
def yuzey_z(p):
    ok, k, *_ = sc.ray_cast(dg, Vector((p[0], p[1], .3)), Vector((0, 0, -1))); return k.z
# ---------- dolma kalem
def kalem():
    rc = s.malzeme("Recine", "#3A0912", 0, .07, **{"Coat Weight": 1.0, "Coat Roughness": .02, "Specular IOR Level": .55}); N, L, B = d.dn(rc); ko = d._ko(N); mp = N.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (90, 90, 26); L.new(ko, mp.inputs[0]); a = z._nz(N, L, mp.outputs[0], 1, 6, 1.6, .62); L.new(z._ramp(N, L, a.outputs[0], [(.34, "#160206"), (.54, "#2E060E"), (.70, "#4E101D")]).outputs[0], B.inputs["Base Color"])
    iz = z._nz(N, L, ko, 420, 6, .3, .7); mr = N.new("ShaderNodeMapRange"); mr.inputs["To Min"].default_value = .04; mr.inputs["To Max"].default_value = .16; L.new(iz.outputs[0], mr.inputs["Value"]); L.new(mr.outputs[0], B.inputs["Roughness"])
    al = z.pirinc("Kalem pirinc", "#D3B07A", .17, .12); ce = s.malzeme("Uc celik", "#D9D2C4", 1, .16); eb = s.malzeme("Ebonit", "#0B0909", 0, .28, **{"Coat Weight": .2}); O = []
    dn_ = lambda ad, p, m, n=96: O.append(ata(s.donel(ad, p, n), m))
    dn_("Govde", [(.00505, .0440), (.00575, .0452), (.0062, .0470), (.00645, .060), (.0065, .078), (.0063, .098), (.0057, .116), (.0050, .1262), (.0044, .1300), (.0030, .1325), (.0012, .1334), (0, .1335)], rc)
    dn_("Dip halka", [(.00508, .1240), (.00535, .1243), (.00530, .1258), (.0050, .1261)], al)
    dn_("Bogaz", [(.00300, .0178), (.00385, .0182), (.00415, .0194), (.00400, .0210), (.00415, .026), (.00440, .034), (.00455, .0372)], rc)
    dis = [(.00455, .0372)]+[(.00452+(.00022 if i % 2 else 0), .0374+i*.00030) for i in range(18)]+[(.0046, .0429)]; dn_("Vida", dis, al); dn_("Halka", [(.0046, .0428), (.00585, .0430), (.00605, .0434), (.00605, .0441), (.00585, .0445), (.0050, .0446)], al); dn_("On halka", [(.0030, .0170), (.0037, .0171), (.0039, .0175), (.0038, .0181), (.0031, .0183)], al)
    # uç: kıvrık levha, omuzlu, yarık ve hava deliği
    n, k = 61, 25; v = []; Lu = .0215
    def gen(t): return .00325*(1-yum((t-.18)/.86)**.92)+.00026 if t > .18 else .00325+.00015*math.sin(t/.18*math.pi)
    for i in range(n):
        t = i/(n-1); w = gen(t); ac = 1.28-.55*t
        for j in range(k): a = (j/(k-1)-.5)*2; th = a*ac; r = w/math.sin(ac); v.append((r*math.sin(th), r*(math.cos(th)-math.cos(ac))*.95+.0006-.0010*t*t, .0205-t*Lu))
    f = [(i*k+j, i*k+j+1, (i+1)*k+j+1, (i+1)*k+j) for i in range(n-1) for j in range(k-1) if not (i > 21 and i < 26 and j in (11, 12))]
    m = bpy.data.meshes.new("Uc"); m.from_pydata(v, [], f); [setattr(p, "use_smooth", True) for p in m.polygons]; o = bpy.data.objects.new("Uc", m); col.objects.link(o); m.materials.append(al); so = o.modifiers.new("k", "SOLIDIFY"); so.thickness = .00028; O.append(o)
    yr = [(0, .00001+(lambda t: (gen(t)/math.sin(1.28-.55*t))*(1-math.cos(1.28-.55*t))*.95+.0006-.0010*t*t+.00012)(t), .0205-t*Lu) for t in [ .40+.60*i/20 for i in range(21)]]; cu = bpy.data.curves.new("Yarik", "CURVE"); cu.dimensions = "3D"; cu.bevel_depth = .00012; sp = cu.splines.new("POLY"); sp.points.add(20); [setattr(p, "co", (*a, 1)) for p, a in zip(sp.points, yr)]; o = bpy.data.objects.new("Yarik", cu); col.objects.link(o); cu.materials.append(eb); O.append(o)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=.00042, segments=24, ring_count=16, location=(0, .0004-.0010, .0205-Lu-.0001)); o = bpy.context.object; [setattr(p, "use_smooth", True) for p in o.data.polygons]; ata(o, ce); O.append(o)
    t = .38; bpy.ops.mesh.primitive_uv_sphere_add(radius=.00062, segments=24, ring_count=12, location=(0, (gen(t)/math.sin(1.28-.55*t))*(1-math.cos(1.28-.55*t))*.95+.0006-.0010*t*t+.00008, .0205-t*Lu)); o = bpy.context.object; o.scale = (1, .30, 1); [setattr(p, "use_smooth", True) for p in o.data.polygons]; ata(o, eb); O.append(o)
    dn_("Damar", [(0, .0010), (.0007, .0035), (.0016, .009), (.0024, .015), (.0029, .0180)], eb, 48); O[-1].location.y = -.0010
    return O
def yatir(O, uc, son, r1=.0062, z1=.047, r2=.0050, z2=.125, ad="Kalem", bak=(0, 0, 1)):
    """uc ve son: kalemin ucu ile dibinin masadaki izdüşümü. İki değme noktasını yüzeyden ölçer, kalem gerçekten üstüne yatar."""
    a, b = Vector((*uc, 0)), Vector((*son, 0)); y = (b-a).normalized(); p1 = a+y*z1; p2 = a+y*z2; h = {}
    # en yüksek değme: gövde boyunca tara
    ad_ = [(zz, yuzey_z(a+y*zz)) for zz in np.linspace(z1, z2, 27)]; rr = lambda zz: float(np.interp(zz, [.044, .047, .060, .078, .098, .116, .126, .1335], [.0058, .0062, .00645, .0065, .0063, .0057, .0053, .001])); H_ = [(zz, q+rr(zz)) for zz, q in ad_]
    en_iyi = None
    for i in range(len(H_)):
        for j in range(i+4, len(H_)):
            e = (H_[j][1]-H_[i][1])/(H_[j][0]-H_[i][0]); k = H_[i][1]-e*H_[i][0]
            if all(k+e*zz >= q-2e-5 for zz, q in H_) and H_[i][0] <= .082 <= H_[j][0]+.02: en_iyi = (k, e) if en_iyi is None or k+e*.08 < en_iyi[0]+en_iyi[1]*.08 else en_iyi
    k, e = en_iyi or (max(q for _, q in H_), 0); ek = Vector((y.x, y.y, e)).normalized(); ust = (Vector((0, 0, 1))-ek*ek.z).normalized(); yan = ust.cross(ek)
    G = bpy.data.objects.new(ad, None); col.objects.link(G); G.matrix_world = Matrix(((yan.x, ust.x, ek.x, a.x), (yan.y, ust.y, ek.y, a.y), (yan.z, ust.z, ek.z, k), (0, 0, 0, 1)))
    for o in O: o.parent = G
    print("kalem egim", round(math.degrees(math.atan(e)), 2), "yükseklik", round(k*1000, 2)); return G
yd = lambda x, y: (Vector((DEF.x, DEF.y))+Matrix.Rotation(math.radians(DDON), 2)@Vector((x, y)))
yatir(kalem(), yd(.036, -.052), yd(.146, -.012))
# ---------- fincan
kf = s.malzeme("Porselen", "#F1ECE2", 0, .13, **{"Coat Weight": .5, "Coat Roughness": .03, "Subsurface Weight": .22, "Subsurface Scale": .0022, "Specular IOR Level": .5}); N, L, B = d.dn(kf); ko = d._ko(N); L.new(d._bump(N, L, z._nz(N, L, ko, 34, 3).outputs[0], .05, .0012), B.inputs["Normal"])
ki = kf.copy(); ki.name = "Porselen ic"; N, L, B = d.dn(ki); ko = d._ko(N); sx = N.new("ShaderNodeSeparateXYZ"); L.new(ko, sx.inputs[0]); nn = z._nz(N, L, ko, 130, 6, .6, .7); hh = z._mat(N, L, "ADD", sx.outputs[2], z._mat(N, L, "MULTIPLY", z._mat(N, L, "SUBTRACT", nn.outputs[0], .5), .0034)); mr = N.new("ShaderNodeMapRange"); mr.inputs["From Min"].default_value = .0484; mr.inputs["From Max"].default_value = .0516; L.new(hh, mr.inputs["Value"]); L.new(z._ramp(N, L, mr.outputs[0], [(.0, "#5A3015"), (.25, "#8E5C30"), (.42, "#D9BE98"), (.62, "#F1ECE2")]).outputs[0], B.inputs["Base Color"])
ic = [(0, .0060), (.012, .0062), (.0185, .0085), (.0235, .0160), (.0272, .0270), (.0296, .0390), (.0309, .0480), (.0316, .0522)]; dis = [(.0321, .0528), (.0326, .0524), (.0327, .0515), (.0318, .0470), (.0305, .0385), (.0284, .0265), (.0248, .0150), (.0200, .0075), (.0172, .0050), (.0166, .0030), (.0164, .0012), (.0158, .0008), (.0150, .0014), (.0146, .0034), (0, .0036)]
def sik(p, k=5):
    P_ = [Vector((a, b, 0)) for a, b in p]; o = []
    for i in range(len(P_)-1):
        p0, p1, p2, p3 = P_[max(0, i-1)], P_[i], P_[i+1], P_[min(len(P_)-1, i+2)]
        for t in range(k): t /= k; q = .5*((2*p1)+(p2-p0)*t+(2*p0-5*p1+4*p2-p3)*t*t+(3*p1-p0-3*p2+p3)*t**3); o.append((max(0, q.x), q.y))
    return o+[p[-1]]
F_ = [ata(s.donel("Fincan ic", sik(ic)+[(.0321, .0528)], 192), ki), ata(s.donel("Fincan dis", sik(dis), 192), kf)]
for o in F_:
    for p in o.data.polygons: p.use_smooth = True
kh = s.malzeme("Kopuk", "#6B3B1C", 0, .34, **{"Coat Weight": .35, "Coat Roughness": .12, "Subsurface Weight": .15, "Subsurface Scale": .0012}); N, L, B = d.dn(kh); u = uvd(N); L.new(gor(N, L, "kopuk-r.png", u), B.inputs["Base Color"]); L.new(d._bump(N, L, gor(N, L, "kopuk-h.png", u, False), .8, .00055), B.inputs["Normal"])
SEV = .0490; RK = .03125; v = []; n, m_ = 60, 192
for i in range(n+1):
    r = RK*i/n; h = SEV+.0011*math.exp(-(RK-r)/.0011)
    for j in range(m_): a = 2*math.pi*j/m_; v.append((r*math.cos(a), r*math.sin(a), h+.00012*noise.noise(Vector((r*math.cos(a)*160, r*math.sin(a)*160, 1)))))
me = bpy.data.meshes.new("Kahve"); me.from_pydata(v, [], [(i*m_+j, i*m_+(j+1) % m_, (i+1)*m_+(j+1) % m_, (i+1)*m_+j)[::-1] for i in range(n) for j in range(m_)]); uv = me.uv_layers.new(name="UV"); [setattr(uv.data[l.index], "uv", (v[l.vertex_index][0]/RK/2+.5, v[l.vertex_index][1]/RK/2+.5)) for l in me.loops]; [setattr(p, "use_smooth", True) for p in me.polygons]; o = bpy.data.objects.new("Kahve", me); col.objects.link(o); me.materials.append(kh); F_.append(o)
# kulp: kalınlığı değişen süpürme
yk = [Vector(p) for p in ((.0298, 0, .0410), (.0370, 0, .0440), (.0440, 0, .0425), (.0468, 0, .0350), (.0440, 0, .0265), (.0365, 0, .0205), (.0262, 0, .0175))]; v = []; ns, nr = 72, 28
for i in range(ns+1):
    t = i/ns*(len(yk)-1); k = min(int(t), len(yk)-2); w = t-k; p0, p1, p2, p3 = yk[max(0, k-1)], yk[k], yk[k+1], yk[min(len(yk)-1, k+2)]; q_ = .5*((2*p1)+(p2-p0)*w+(2*p0-5*p1+4*p2-p3)*w*w+(3*p1-p0-3*p2+p3)*w**3); tg = (.5*((p2-p0)+2*(2*p0-5*p1+4*p2-p3)*w+3*(3*p1-p0-3*p2+p3)*w*w)).normalized(); nr_ = Vector((-tg.z, 0, tg.x)); u_ = i/ns; uc_ = max(math.exp(-u_*13), math.exp(-(1-u_)*13)); a_, b_ = .0016+.0016*uc_, .0027+.0022*uc_
    for j in range(nr): th = 2*math.pi*j/nr; v.append(q_+nr_*a_*math.cos(th)+Vector((0, 1, 0))*b_*math.sin(th))
me = bpy.data.meshes.new("Kulp"); me.from_pydata(v, [], [(i*nr+j, i*nr+(j+1) % nr, (i+1)*nr+(j+1) % nr, (i+1)*nr+j) for i in range(ns) for j in range(nr)]); [setattr(p, "use_smooth", True) for p in me.polygons]; o = bpy.data.objects.new("Kulp", me); col.objects.link(o); me.materials.append(kf); F_.append(o)
for o in F_: o.location.z += .0040
tb = ata(s.donel("Tabak", sik([(0, .0040), (.0150, .0040), (.0172, .0043), (.0185, .0052), (.0260, .0060), (.0400, .0088), (.0520, .0128), (.0560, .0146)])+sik([(.0566, .0151), (.0571, .0147), (.0566, .0138), (.0520, .0110), (.0400, .0066), (.0310, .0042), (.0300, .0012), (.0290, .0006), (.0278, .0012), (.0272, .0026), (0, .0028)]), 256), kf); [setattr(p, "use_smooth", True) for p in tb.data.polygons]
# tabağa düşmüş bir damla
dm = s.malzeme("Damla", "#3A1A0A", 0, .06, **{"Transmission Weight": .25, "Coat Weight": .6}); bpy.ops.mesh.primitive_uv_sphere_add(radius=.0019, segments=48, ring_count=24, location=(-.0320, -.0190, .0079)); o = bpy.context.object; o.scale = (1.25, 1, .34); [setattr(p, "use_smooth", True) for p in o.data.polygons]; ata(o, dm)
d.grup("Kahve takimi", *F_, tb, o, konum=(FIN.x, FIN.y, KAL), don=38)
# ---------- ışık ve kamera
poz = float(os.environ.get("POZ", "0")); d.gun((-.60, .50, .60), float(os.environ.get("GUC", "4.2")), yumusak=.9, ortam=float(os.environ.get("ORT", ".55")), hdr=os.environ.get("HDR", "lobby"), don=float(os.environ.get("HDON", "0")), golge=None)
DES = os.environ.get("DES", "")
if DES:
    y_ = Vector((-.60, .50, .60)).normalized(); e1 = Vector((0, 0, 1)).cross(y_).normalized(); e2 = y_.cross(e1).normalized(); kr = s.malzeme("Golge", "#17120F", 0, 1)
    def iz(px, py, uzak): return Vector((px, py, 0))+y_*uzak
    def cubuk(a, b, en, uzak):
        A, B_ = iz(*a, uzak), iz(*b, uzak); u_ = (B_-A); q = ata(s.kutu("Kasa", (u_.length, en, .01)), kr); q.matrix_world = Matrix.Translation((A+B_)/2)@Matrix((u_.normalized(), y_.cross(u_.normalized()), y_)).transposed().to_4x4(); q.visible_camera = q.visible_glossy = q.visible_diffuse = False
    if "p" in DES: cubuk((.03, .60), (.75, -.30), .030, 1.1); cubuk((-.10, .16), (.80, .46), .026, 1.1)
    if "k" in DES: cubuk((.30, .62), (1.10, -.40), .36, 1.2)
    if "d" in DES:
        for k_, pts in enumerate((((.44, .40), (.28, .285), (.14, .215), (-.02, .185)), ((.62, .16), (.52, .06), (.43, -.04), (.36, -.16)), ((.60, .34), (.50, .24), (.44, .15), (.40, .07)))):
            for q in d.dal([iz(*p_, .42+.05*k_)+e2*.02*math.sin(i_*2) for i_, p_ in enumerate(pts)], 11, 0, .0022, 20+k_, 1.35): q.visible_camera = q.visible_glossy = q.visible_diffuse = False
def cam(kam, hedef, mm, f, odak, kay=(0, 0)): return d.kamera(kam, hedef, mm, f, odak, EN, BOY, kay)
OD = (*yd(.06, .02), .012)
if KADRAJ == "genis": cam((.150, -1.00, 1.16), (.150, .034, .0), 79, 11, OD, (-.172, .0))
elif KADRAJ == "dik": cam((.262, -.62, .80), (.262, .040, .0), 108, 11, OD)
elif KADRAJ == "yakin:kalem": cam((.26, -.42, .42), (*yd(.09, -.03), .012), 90, 11, (*yd(.05, -.047), .014))
elif KADRAJ == "yakin:fincan": cam((.38, -.32, .42), (FIN.x, FIN.y, .02), 100, 11, (FIN.x, FIN.y-.02, .045))
elif KADRAJ == "yakin:yazi": cam((.2, -.32, .42), (*yd(.06, .03), .01), 90, 11, (*yd(.06, .03), .012))
if "--blend" in sys.argv: s.kaydet(CIK.replace(".png", ".blend"))
d.cek(CIK, EN, BOY, ORN, poz)
