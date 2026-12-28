"""Gerçekçi sahne parçaları: keten, ahşap, kâğıt, kalem, zarf, mum, porselen. (28 Aralık, tarif: GERCEKLIK-LISTESI.md)"""
import bpy, math, random, numpy as np, bmesh
from mathutils import Vector, noise, Matrix
import studyo as s, malz as z, cihaz as c, dogal as d
from PIL import Image, ImageDraw, ImageFont, ImageFilter
N2 = "/home/claude/is/n2/"; F = "/home/claude/is/font/"; ata = s.ata
def sc(): return bpy.context.scene
def bag(o): sc().collection.objects.link(o); return o
def yumusak(o):
    for p in o.data.polygons: p.use_smooth = True
    return o
def yum(a): a = min(1, max(0, a)); return a*a*(3-2*a)
def gor(N, L, yol, uv=None, renk=True):
    t = N.new("ShaderNodeTexImage"); t.image = bpy.data.images.load(yol if yol[0] == "/" else N2+yol, check_existing=True); t.interpolation = "Cubic"; t.extension = "MIRROR"
    if not renk: t.image.colorspace_settings.name = "Non-Color"
    if uv is not None: L.new(uv, t.inputs[0])
    return t.outputs[0]
def uvd(N): return N.new("ShaderNodeTexCoord").outputs["UV"]
def esle(N, L, uv, olcek=(1, 1, 1), kay=(0, 0, 0), don=0):
    m = N.new("ShaderNodeMapping"); m.inputs["Scale"].default_value = olcek; m.inputs["Location"].default_value = kay; m.inputs["Rotation"].default_value[2] = math.radians(don); L.new(uv, m.inputs[0]); return m.outputs[0]
def aralik(N, L, x, a, b, c0=0, c1=1):
    m = N.new("ShaderNodeMapRange"); m.inputs[1].default_value, m.inputs[2].default_value, m.inputs[3].default_value, m.inputs[4].default_value = a, b, c0, c1; L.new(x, m.inputs["Value"]); return m.outputs[0]
def carp(N, L, renk_, hx): return z._mix(N, L, 1.0, renk_, s.renk(hx), "MULTIPLY")
def ahsap_mat(ad="ceviz", kay=(0, 0, 0), don=0, cila=.22, puruz=(.30, .72), kab=.5, boya=None):
    """1 metrelik doku; UV yerine nesne koordinatı: uv=(x, y) metre"""
    m = s.malzeme("Ahsap "+ad, "#6b4a30", 0, .5, **{"Specular IOR Level": .4, "Coat Weight": cila, "Coat Roughness": .22}); N, L, B = d.dn(m); u = esle(N, L, d._ko(N), (1, 1/.75, 1), kay, don)
    r = gor(N, L, ad+"-r.png", u); r = carp(N, L, r, boya) if boya else r; L.new(r, B.inputs["Base Color"]); L.new(aralik(N, L, gor(N, L, ad+"-p.png", u, False), .3, .95, *puruz), B.inputs["Roughness"]); h = d._bump(N, L, gor(N, L, ad+"-h.png", u, False), kab, .00030)
    n = z._nz(N, L, d._ko(N), 9, 4); h = d._bump(N, L, n.outputs[0], .05, .004, h); L.new(h, B.inputs["Normal"]); L.new(h, B.inputs["Coat Normal"]); return m
def duzlem(ad, en, boy, mt, konum=(0, 0, 0)):
    o = s._nesne(ad, [(-en/2, -boy/2, 0), (en/2, -boy/2, 0), (en/2, boy/2, 0), (-en/2, boy/2, 0)], [(0, 1, 2, 3)], konum); return ata(o, mt)
def keten_mat(boya=None, olcek=1.0, kab=.9, uv=True, tuy=.25):
    m = s.malzeme("Keten", "#EDE3D2", 0, .92, **{"Specular IOR Level": .18, "Sheen Weight": tuy, "Sheen Roughness": .5}); N, L, B = d.dn(m); u = uvd(N) if uv else d._ko(N)
    if olcek != 1: u = esle(N, L, u, (olcek,)*3)
    r = gor(N, L, "keten-r.png", u); L.new(carp(N, L, r, boya) if boya else r, B.inputs["Base Color"]); L.new(d._bump(N, L, gor(N, L, "keten-h.png", u, False), kab, .00034), B.inputs["Normal"]); return m
def ortu(engeller=(), mt=None, tavan=.016, kay=(0, 0), don=0, ek=0, k_olcek=1):
    """Kırışık kumaş. engeller: (x, y, yarı en, yarı boy, dönüş°, geçiş) dikdörtgen ya da (x, y, r, geçiş) daire: altında kumaş düz kalır"""
    D = np.load(N2+"ortu.npz"); q = D["q"].copy(); q[:, :2] = (q[:, :2]-(q[:, :2].max(0)+q[:, :2].min(0))/2)*k_olcek if k_olcek != 1 else q[:, :2]; nx, ny = int(D["nx"]), int(D["ny"])
    if len(q) != nx*ny: nx += 1; ny += 1
    zt = np.minimum(q[:, 2]-q[:, 2].min(), tavan); a = math.radians(don); X = q[:, 0]*math.cos(a)-q[:, 1]*math.sin(a)+kay[0]; Y = q[:, 0]*math.sin(a)+q[:, 1]*math.cos(a)+kay[1]; k = np.ones(len(q))
    for e in engeller:
        if len(e) == 4: u = np.hypot(X-e[0], Y-e[1])-e[2]; g = e[3]
        else: b = math.radians(-e[4]); lx = (X-e[0])*math.cos(b)-(Y-e[1])*math.sin(b); ly = (X-e[0])*math.sin(b)+(Y-e[1])*math.cos(b); u = np.maximum(np.abs(lx)-e[2-0], np.abs(ly)-e[3]); g = e[5]
        k = np.minimum(k, np.clip(u/g, 0, 1))
    k = k*k*(3-2*k); V = [(float(x), float(y), float(h)) for x, y, h in zip(X, Y, zt*k)]; me = bpy.data.meshes.new("Keten"); me.from_pydata(V, [], [(j*nx+i, j*nx+i+1, (j+1)*nx+i+1, (j+1)*nx+i) for j in range(ny-1) for i in range(nx-1)]); uv = me.uv_layers.new(name="UV")
    for l in me.loops: p = q[l.vertex_index]; uv.data[l.index].uv = (p[0]/1.1+.5, p[1]/.825+.5)
    o = yumusak(bag(bpy.data.objects.new("Keten", me))); sb = o.modifiers.new("s", "SUBSURF"); sb.levels = 0; sb.render_levels = 2; return ata(o, mt or keten_mat())
def kagit_mat(ad, hx="#F1E8D8", res=None, kab=.22, sss=.10, cizgi=0):
    """Kâğıt: iki boy lif, hafif dalga; cizgi>0 ise vergé (ince paralel su çizgileri)"""
    m = s.malzeme(ad, hx, 0, .82, **{"Specular IOR Level": .26, "Subsurface Weight": sss, "Subsurface Scale": .0008}); N, L, B = d.dn(m); ko = d._ko(N); a = z._nz(N, L, ko, 1500, 5, .5, .65); b = z._nz(N, L, ko, 60, 5); l_ = z._nz(N, L, esle(N, L, ko, (1, 1, 1)), 380, 3, 2.5, .6)
    r = gor(N, L, res, uvd(N)) if res else s.renk(hx); r = z._mix(N, L, .10, r, z._ramp(N, L, b.outputs[0], [(.35, "#DCCFB9"), (.65, "#FFFFFF")]).outputs[0], "MULTIPLY"); r = z._mix(N, L, .10, r, z._ramp(N, L, l_.outputs[0], [(.36, "#C9B79A"), (.46, "#FFFFFF")]).outputs[0], "MULTIPLY"); L.new(r, B.inputs["Base Color"])
    h = d._bump(N, L, a.outputs[0], kab, .00012, d._bump(N, L, b.outputs[0], .16, .0006))
    if cizgi: w = N.new("ShaderNodeTexWave"); w.bands_direction = "Y"; w.inputs["Scale"].default_value = cizgi; w.inputs["Distortion"].default_value = .4; L.new(ko, w.inputs[0]); h = d._bump(N, L, w.outputs[0], .10, .00006, h)
    L.new(h, B.inputs["Normal"]); return m
def mum_mat(hx=("#470815", "#6A1022")):
    m = s.malzeme("Mum", hx[1], 0, .36, **{"Specular IOR Level": .45, "Subsurface Weight": .22, "Subsurface Scale": .0022, "Coat Weight": .15, "Coat Roughness": .3}); N, L, B = d.dn(m); a = z._nz(N, L, d._ko(N), 170, 6); b = z._nz(N, L, d._ko(N), 1300, 4); L.new(d._bump(N, L, b.outputs[0], .10, .00012, d._bump(N, L, a.outputs[0], .16, .0008)), B.inputs["Normal"]); L.new(z._ramp(N, L, a.outputs[0], [(.3, hx[0]), (.7, hx[1])]).outputs[0], B.inputs["Base Color"]); L.new(aralik(N, L, a.outputs[0], .3, .7, .26, .50), B.inputs["Roughness"]); return m
def muhur(r=.0125, tohum=1, mt=None):
    """Erimiş mum: taşmış düzensiz kenar, ortada kalıbın düz tabanı ve V kabartması"""
    S_ = 384; im = Image.new("L", (S_, S_), 0); q = ImageDraw.Draw(im); q.text((S_/2, S_/2+6), "V", font=ImageFont.truetype(F+"EBG-500.ttf", 250), fill=255, anchor="mm"); q.ellipse((20, 20, S_-20, S_-20), outline=210, width=8); im = im.filter(ImageFilter.GaussianBlur(2.6)); px = np.asarray(im, float)/255; R = random.Random(tohum); fz = [(R.uniform(.03, .085)/(1+.18*k), R.uniform(0, 6.28), k) for k in (1, 2, 3, 4, 6, 9)]; ex, ey = R.uniform(-.05, .05), R.uniform(-.05, .05)
    def g(u, v):
        a = 2*math.pi*u; dis = 1+sum(b*math.sin(k*a+p) for b, p, k in fz); ic = .70
        if v < ic: t = v/ic; x, y = t*math.cos(a), t*math.sin(a); e = px[min(S_-1, max(0, int((.5-y*.5)*(S_-1)))), min(S_-1, max(0, int((x*.5+.5)*(S_-1))))]; ra = t*r*.68; h = .0013+.0008*e; return (ra*math.cos(a)+ex*r, ra*math.sin(a)+ey*r, h)
        t = (v-ic)/(1-ic); ra = r*.68+(r*dis-r*.68)*(1-(1-t)**1.25); tepe = .0013+.0017*(1+.25*math.sin(3*a+tohum)); h = .0013+(tepe-.0013)*yum(t/.22) if t < .22 else tepe*math.sqrt(max(0, 1-((t-.22)/.78)**2.6)); e_ = 1-t; return (ra*math.cos(a)+ex*r*e_, ra*math.sin(a)+ey*r*e_, h)
    return d.ag("Muhur", 241, 130, g, mt or mum_mat())
def zarf(w, h, mt, tohum=1, sis=.0022, muhur_mt=None, r=.0125, kapak=True):
    """Kapalı zarfın arkası: ince kâğıt katları, içi hafif dolu, kapak kenarı kalkık. Alt sol köşe orijin değil, merkez."""
    R = random.Random(tohum); bx = lambda x, y: sis*max(0, 1-abs(2*x/w)**3.2)*max(0, 1-abs(2*y/h)**3.2)+.00035*noise.noise(Vector((x*22+tohum, y*22, tohum)))*max(0, 1-abs(2*x/w)**6); O = []; K = .00016
    def kat(ad, nx, ny, xy, lay, kalk=lambda u, v: 0):
        def g(u, v): x, y = xy(u, v); return (x, y, .0004+bx(x, y)+lay*K*1.5+kalk(u, v))
        o = d.ag(ad, nx, ny, g, mt); so = o.modifiers.new("k", "SOLIDIFY"); so.thickness = K; so.offset = -1; O.append(o); return o
    kr = .0012; W, H = w/2, h/2
    def dikd(u, v): return ((u-.5)*w, (v-.5)*h)
    on = d.ag("On yuz", 60, 44, lambda u, v: ((u-.5)*w, (v-.5)*h, .00015+.05*bx((u-.5)*w, (v-.5)*h)), mt); O.append(on); kat("Ic", 60, 44, dikd, 0)
    ucg = lambda t: max(0, 1-t)**.94
    for sg in (-1, 1): kat("Yan", 40, 60, lambda u, v, sg=sg: (sg*(W-u*W*.80*(1-abs(2*v-1)**1.15*.0)*ucg(abs(2*v-1))), (v-.5)*h*.996), 1, lambda u, v: .00012*yum((u-.8)/.2))
    kat("Alt", 90, 50, lambda u, v: ((u-.5)*w*.996*(1-v*.985 if v < .93 else .0839*math.sqrt(max(0, 1-((v-.93)/.07)**2))), -H+v*h*.60), 2, lambda u, v: .00025*yum((v-.7)/.3)+.00012)
    if kapak:
        tepe = h*.60; e0, e1 = R.uniform(.0004, .0012), R.uniform(.0004, .0012)
        kat("Kapak", 110, 60, lambda u, v: ((u-.5)*w*.998*(1-v*.985 if v < .92 else .0938*math.sqrt(max(0, 1-((v-.92)/.08)**2))), H-v*tepe), 3, lambda u, v: .0002+(e0*yum((.5-u)*2)+e1*yum((u-.5)*2))*math.sin(math.pi*min(1, v*1.05))*.9+.0002*v)
        m = muhur(r, tohum, muhur_mt); m.location = (R.uniform(-.001, .001), H-tepe*.93, .0004+bx(0, H-tepe*.93)+4*K*1.5+.0007); m.rotation_euler.z = R.uniform(-.25, .25); O.append(m)
    return O
def yuzey_z(p):
    ok, k, *_ = sc().ray_cast(bpy.context.evaluated_depsgraph_get(), Vector((p[0], p[1], 1.0)), Vector((0, 0, -1))); return k.z if ok else 0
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
    m = bpy.data.meshes.new("Uc"); m.from_pydata(v, [], f); [setattr(p, "use_smooth", True) for p in m.polygons]; o = bpy.data.objects.new("Uc", m); sc().collection.objects.link(o); m.materials.append(al); so = o.modifiers.new("k", "SOLIDIFY"); so.thickness = .00028; O.append(o)
    yr = [(0, .00001+(lambda t: (gen(t)/math.sin(1.28-.55*t))*(1-math.cos(1.28-.55*t))*.95+.0006-.0010*t*t+.00012)(t), .0205-t*Lu) for t in [ .40+.60*i/20 for i in range(21)]]; cu = bpy.data.curves.new("Yarik", "CURVE"); cu.dimensions = "3D"; cu.bevel_depth = .00012; sp = cu.splines.new("POLY"); sp.points.add(20); [setattr(p, "co", (*a, 1)) for p, a in zip(sp.points, yr)]; o = bpy.data.objects.new("Yarik", cu); sc().collection.objects.link(o); cu.materials.append(eb); O.append(o)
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
    G = bpy.data.objects.new(ad, None); sc().collection.objects.link(G); G.matrix_world = Matrix(((yan.x, ust.x, ek.x, a.x), (yan.y, ust.y, ek.y, a.y), (yan.z, ust.z, ek.z, k), (0, 0, 0, 1)))
    for o in O: o.parent = G
    print("kalem egim", round(math.degrees(math.atan(e)), 2), "yükseklik", round(k*1000, 2)); return G
# ---------- fincan (not2.py ile aynı)
def fincan_takimi(konum, don):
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
    me = bpy.data.meshes.new("Kahve"); me.from_pydata(v, [], [(i*m_+j, i*m_+(j+1) % m_, (i+1)*m_+(j+1) % m_, (i+1)*m_+j)[::-1] for i in range(n) for j in range(m_)]); uv = me.uv_layers.new(name="UV"); [setattr(uv.data[l.index], "uv", (v[l.vertex_index][0]/RK/2+.5, v[l.vertex_index][1]/RK/2+.5)) for l in me.loops]; [setattr(p, "use_smooth", True) for p in me.polygons]; o = bpy.data.objects.new("Kahve", me); sc().collection.objects.link(o); me.materials.append(kh); F_.append(o)
    # kulp: kalınlığı değişen süpürme
    yk = [Vector(p) for p in ((.0298, 0, .0410), (.0370, 0, .0440), (.0440, 0, .0425), (.0468, 0, .0350), (.0440, 0, .0265), (.0365, 0, .0205), (.0262, 0, .0175))]; v = []; ns, nr = 72, 28
    for i in range(ns+1):
        t = i/ns*(len(yk)-1); k = min(int(t), len(yk)-2); w = t-k; p0, p1, p2, p3 = yk[max(0, k-1)], yk[k], yk[k+1], yk[min(len(yk)-1, k+2)]; q_ = .5*((2*p1)+(p2-p0)*w+(2*p0-5*p1+4*p2-p3)*w*w+(3*p1-p0-3*p2+p3)*w**3); tg = (.5*((p2-p0)+2*(2*p0-5*p1+4*p2-p3)*w+3*(3*p1-p0-3*p2+p3)*w*w)).normalized(); nr_ = Vector((-tg.z, 0, tg.x)); u_ = i/ns; uc_ = max(math.exp(-u_*13), math.exp(-(1-u_)*13)); a_, b_ = .0016+.0016*uc_, .0027+.0022*uc_
        for j in range(nr): th = 2*math.pi*j/nr; v.append(q_+nr_*a_*math.cos(th)+Vector((0, 1, 0))*b_*math.sin(th))
    me = bpy.data.meshes.new("Kulp"); me.from_pydata(v, [], [(i*nr+j, i*nr+(j+1) % nr, (i+1)*nr+(j+1) % nr, (i+1)*nr+j) for i in range(ns) for j in range(nr)]); [setattr(p, "use_smooth", True) for p in me.polygons]; o = bpy.data.objects.new("Kulp", me); sc().collection.objects.link(o); me.materials.append(kf); F_.append(o)
    for o in F_: o.location.z += .0040
    tb = ata(s.donel("Tabak", sik([(0, .0040), (.0150, .0040), (.0172, .0043), (.0185, .0052), (.0260, .0060), (.0400, .0088), (.0520, .0128), (.0560, .0146)])+sik([(.0566, .0151), (.0571, .0147), (.0566, .0138), (.0520, .0110), (.0400, .0066), (.0310, .0042), (.0300, .0012), (.0290, .0006), (.0278, .0012), (.0272, .0026), (0, .0028)]), 256), kf); [setattr(p, "use_smooth", True) for p in tb.data.polygons]
    return d.grup("Kahve takimi", *F_, tb, konum=konum, don=don)
