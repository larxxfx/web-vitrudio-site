"""Hizmetler sayfasının gün ışığı sahneleri. python hizmet2.py SAHNE CIKTI EN BOY ORNEK
sise (web tasarım), kutu (e-ticaret), berber (özel yazılım), muhur (yapay zekâ), not (çağrı), mektup (iletişim, tepeden)"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy
from mathutils import Vector, noise
import studyo as s, malz as z, cihaz as c, dogal as d
from PIL import Image, ImageDraw, ImageFont, ImageFilter
KL = "/home/claude/is/"; F = KL+"font/"; SAHNE, CIK, EN, BOY, ORN = sys.argv[1], sys.argv[2], *map(int, sys.argv[3:6])
sc = s.temiz_sahne(); col = sc.collection; random.seed(3); m = c.malzemeler(); pr = z.pirinc("Pirinc", "#C8A063", .20, .3)
f_ = lambda ad, b: ImageFont.truetype(F+ad, b); EBG = "EBG-500.ttf"; CAV = "Caveat-500.ttf"; INT = "Inter-600.ttf"
def ata(o, mt): return s.ata(o, mt)
def tel_yatay(ad, konum, don, guc=1.1):
    k, _, cl = c.telefon(m, f"{KL}doku/{ad}-tel.png", guc, "TEL"); k.rotation_euler = (math.radians(-90), 0, 0); k.location = (0, -.0735, .0080); g = d.grup("Tel", konum=konum, don=don); k.parent = g; return g
def tel_dik(ad, konum, don, egim=-14, guc=1.1):
    k, _, cl = c.telefon(m, f"{KL}doku/{ad}-tel.png", guc, "TEL"); k.rotation_euler = (math.radians(egim), 0, math.radians(don)); k.location = konum; return k
def yuz():
    a = os.environ.get("YUZ")
    if not a: return None
    sys.path.insert(0, "/mnt/project-files/oyun-grafik-araclari/doku"); from doku import yuzey; return yuzey(a, en=.52, kab=.07, cila=.03, koyu=.84) if a == "ceviz" else yuzey(a, en=1.4, don=90, cila=0)
def masa(mt=None, duvar="#E9DFD0", dy=.85):
    ata(s.kutu("Masa", (6, 3, .05), (0, .3, -.025), .003), mt or yuz() or d.tas())
    if duvar: dv_ = ata(s.kutu("Duvar", (6, .05, 3), (0, dy, 1.2)), z.siva("Duvar", duvar, "#DDD0BD", .18, .8, .9)); dv_.visible_shadow = False
def dolma_kalem(konum, don, govde="#3F0B17", olcek=1.0):
    g = s.malzeme("Recine", govde, 0, .10, **{"Coat Weight": 1.0, "Coat Roughness": .03}); al = z.pirinc("Uc altin", "#D9B36E", .16, .1); L_ = 0
    P = [ata(s.donel("Govde", [(.0044, .034), (.0052, .040), (.0062, .046), (.0066, .075), (.0063, .110), (.0050, .128), (.0030, .133), (0, .134)], 72), g), ata(s.donel("Boyun", [(.0036, .016), (.0040, .018), (.0046, .034)], 64), g), ata(s.donel("Halka", [(.0053, .0395), (.0065, .040), (.0067, .0425), (.0065, .046), (.0060, .0465)], 64), al), ata(s.donel("Halka2", [(.0036, .0155), (.0041, .0160), (.0041, .0175), (.0036, .018)], 64), al)]
    def uc(u, v): t = v; w = .0034*(1-t)**.75*(1 if t < .98 else .3)+.00015; a = (u-.5)*2*1.25; return (w*math.sin(a)/math.sin(1.25), w*math.cos(a)*.7-.0018*0, .018-t*.018)
    P.append(d.ag("Uc", 21, 40, uc, al)); P.append(ata(s.donel("Damar", [(0, .001), (.0008, .004), (.0024, .012), (.0030, .018)], 32), s.malzeme("Ebonit", "#0C0A0A", 0, .3)))
    k = d.grup("Dolma kalem", *P, olcek=olcek); k.rotation_euler = (math.radians(90), 0, math.radians(don)); k.location = Vector(konum)+Vector((0, 0, .0066*olcek)); return k
def etiket_karolivia():
    W, H = 900, 1900; im = Image.new("RGBA", (W*2, H*2), (0, 0, 0, 0)); q = ImageDraw.Draw(im)
    def cerceve(p, renk, dolgu=None, en=0):
        a = p; r = 120; pts = []; X0, X1, Y0, Y1 = a, W*2-a, a+150, H*2-a-150
        for i in range(0, 91, 3): t = math.radians(i); pts.append((X0+r-r*math.cos(t)*1, Y0-0+r-r*math.sin(t)))
        n = 40
        for i in range(n+1): t = i/n; x = X0+r+60+(X1-X0-2*r-120)*t; pts.append((x, Y0-150*math.sin(math.pi*t)**.8))
        for i in range(90, -1, -3): t = math.radians(i); pts.append((X1-r+r*math.cos(t), Y0+r-r*math.sin(t)))
        alt = [(x, Y0+Y1-y) for x, y in reversed(pts)]; pts += alt
        if dolgu: q.polygon(pts, fill=dolgu)
        if en: q.line(pts+[pts[0], pts[1]], fill=renk, width=en, joint="curve")
    cerceve(4, None, (240, 229, 198, 255)); cerceve(46, (120, 98, 44, 255), None, 14); cerceve(76, (150, 128, 70, 255), None, 5)
    ye = (46, 52, 26, 255); ort = W
    def yz(t, y, f, b): q.text((ort, y), t, font=f_(f, b), fill=ye, anchor="mm")
    yz("KAROLIVIA", 820, EBG, 300); yz("BY KARAKUŞ FAMILY", 1010, EBG, 112); q.line((ort-150, 1130, ort+150, 1130), fill=(120, 98, 44, 255), width=7)
    q.line([(1190, 1300), (1040, 1395), (880, 1450), (640, 1475)], fill=(96, 78, 44, 255), width=16, joint="curve")
    def yap(x, y, a, L, w, r):
        t = Image.new("RGBA", (L+20, w+20), (0, 0, 0, 0)); e = ImageDraw.Draw(t); p = [(10+L*i/30, 10+w/2-w/2*math.sin(math.pi*(i/30)**.85)) for i in range(31)]+[(10+L*i/30, 10+w/2+w/2*math.sin(math.pi*(i/30)**.85)) for i in range(30, -1, -1)]; e.polygon(p, fill=r); e.line((10, 10+w/2, 10+L, 10+w/2), fill=(190, 196, 130, 255), width=4); t = t.rotate(a, expand=True, resample=Image.BICUBIC); im.alpha_composite(t, (int(x-t.width/2), int(y-t.height/2)))
    for x, y, a, L, w, r in ((700, 1390, 12, 250, 70, (84, 100, 42, 255)), (690, 1530, -14, 240, 66, (64, 82, 36, 255)), (900, 1360, 22, 250, 66, (74, 92, 40, 255)), (1010, 1510, -62, 230, 62, (84, 100, 42, 255)), (1230, 1420, -48, 220, 60, (64, 82, 36, 255))): yap(x, y, a, L, w, r)
    for x, y in ((830, 1570), (1090, 1560)): q.ellipse((x-62, y-78, x+62, y+78), fill=(118, 128, 44, 255)); q.ellipse((x-34, y-54, x-6, y-14), fill=(196, 200, 120, 255))
    yz("ZEYTİNYAĞI", 1850, EBG, 236); q.line((ort-150, 2010, ort+150, 2010), fill=(120, 98, 44, 255), width=7)
    q.text((ort, 2170), "Ayvalık Cinsi", font=f_("EBGaramond-Italic.ttf", 190), fill=ye, anchor="mm"); q.text((ort, 2350), "Erken Hasat", font=f_("EBGaramond-Italic.ttf", 160), fill=ye, anchor="mm")
    q.line((ort-150, 2480, ort+150, 2480), fill=(120, 98, 44, 255), width=7); q.text((ort, 2640), "Mut / Mersin", font=f_("EBGaramond-Italic.ttf", 160), fill=ye, anchor="mm"); q.line((ort-150, 2780, ort+150, 2780), fill=(120, 98, 44, 255), width=7); yz("1 L", 2960, EBG, 170)
    y = KL+"doku/etiket-karolivia.png"; im.resize((W, H), Image.LANCZOS).save(y); return y
def sise(konum, don, k=1.0):
    cm = s.malzeme("Sise camı koyu", "#5F6B1E", 0, .0, **{"Transmission Weight": 1.0, "IOR": 1.5, "Coat Weight": .3}); cm.name = "Cam yesil"; N, L, B = d.dn(cm); B.inputs["Base Color"].default_value = s.renk("#7C8A2C"); hac = N.new("ShaderNodeVolumeAbsorption"); hac.inputs[0].default_value = s.renk("#5C6A14"); hac.inputs[1].default_value = 38; L.new(hac.outputs[0], next(n for n in N if n.type == "OUTPUT_MATERIAL").inputs["Volume"])
    w = .070; a = [(w-.014, w-.014, .012, .0035), (w-.006, w-.006, .015, .0), (w-.001, w-.001, .0165, .004), (w, w, .017, .010), (w, w, .017, .190), (w-.001, w-.001, .0172, .200), (w-.006, w-.006, .0195, .209), (w-.017, w-.017, .0215, .2175), (w-.030, w-.030, .0195, .2245), (.0325, .0325, .0162, .232), (.0300, .0300, .0150, .242), (.0300, .0300, .0150, .268)]
    g = c.loft("Sise", a, True, True, cm, None, 60); hv = c.loft("Hava", [(.024, .024, .012, .2635), (.024, .024, .012, .243), (.034, .034, .015, .2275), (.048, .048, .0165, .2165), (.0600, .0600, .0150, .206), (.0600, .0600, .0150, .2035)], True, True, None, None, 60)
    hv.data.materials.append(s.cam("Cam hava", "#FFFFFF", 0, 1/1.47)); hv.scale = (.985,)*3
    kp = s.malzeme("Kapak folyo", "#2F3A1C", .35, .34, **{"Coat Weight": .3}); al = z.pirinc("Kapak halka", "#C9A65A", .25, .1)
    K = [ata(s.donel("Folyo", [(.0153, .234), (.0156, .2345), (.0156, .262), (.0152, .2625)], 96), kp), ata(s.donel("Halka", [(.0157, .2352), (.0160, .2354), (.0160, .2372), (.0157, .2374)], 96), al)]
    pf = [(.0168, .2630), (.0172, .2634), (.0172, .2720)]+[p for i in range(3) for p in ((.0166, .2726+i*.0016), (.0172, .2732+i*.0016))]+[(.0172, .2890), (.0166, .2900), (0, .2902)]; K.append(ata(s.donel("Kapak", pf, 96), kp))
    E = c.levha("Etiket", .0560, .1330, .004, 0, None or s.malzeme("Etiket kagit", "#EFE6CC", 0, .62), col); mt = E.data.materials[0]; mt.name = "Etiket kagit"; N, L, B = d.dn(mt); t = N.new("ShaderNodeTexImage"); t.image = bpy.data.images.load(etiket_karolivia()); t.interpolation = "Cubic"; L.new(t.outputs[0], B.inputs["Base Color"]); L.new(t.outputs[1], B.inputs["Alpha"])
    nn = z._nz(N, L, d._ko(N), 1400, 4); L.new(d._bump(N, L, nn.outputs[0], .12, .0002), B.inputs["Normal"]); E.rotation_euler = (math.radians(90), 0, 0); E.location = (0, -w/2-.0003, .105)
    return d.grup("Zeytinyagi", g, hv, *K, E, konum=konum, don=don, olcek=k)
def tabak(konum, r=.048, h=.016, hx="#EFE8DB"):
    mt = s.malzeme("Seramik", hx, 0, .28, **{"Coat Weight": .5, "Coat Roughness": .08}); N, L, B = d.dn(mt); n = z._nz(N, L, d._ko(N), 60, 6); L.new(d._bump(N, L, n.outputs[0], .12, .0012), B.inputs["Normal"]); q = z._nz(N, L, d._ko(N), 700, 3); L.new(z._ramp(N, L, q.outputs[0], [(.27, "#8E775C"), (.33, hx)]).outputs[0], B.inputs["Base Color"])
    return ata(s.donel("Tabak", [(0, .003), (r*.55, .003), (r*.62, 0), (r*.68, .0005), (r*.72, .004), (r*.92, h*.72), (r, h), (r*.985, h+.0008), (r*.955, h*.98), (r*.86, h*.72), (r*.62, .0062), (0, .0055)], 128, konum), mt)
def kilif(ad, hx, acik, konum, don, yat=0, k=1.0):
    """CASE DE LUEVRA kılıfı: baklava dikişli deri, siyah kenar biyesi, kapak çizgisi, yarım ay çentik."""
    L_, H_, T_ = .118, .050, .030; mt = d.deri(ad, hx, acik, 1500, .42, .22); N, L, B = d.dn(mt); ko = N.new("ShaderNodeUVMap"); ko.uv_map = "UV"; sx = N.new("ShaderNodeSeparateXYZ"); L.new(ko.outputs[0], sx.inputs[0])
    ck = None
    for i in (1, -1):
        t = z._mat(N, L, "ADD", z._mat(N, L, "MULTIPLY", sx.outputs[0], 4.6), z._mat(N, L, "MULTIPLY", sx.outputs[1], 5.4*i)); t = z._mat(N, L, "ABSOLUTE", z._mat(N, L, "SUBTRACT", z._mat(N, L, "FRACT", t), .5))
        l_ = z._ramp(N, L, t, [(.0, "#000000"), (.03, "#777777"), (.10, "#FFFFFF")]).outputs[0]; ck = l_ if ck is None else z._mix(N, L, 1.0, ck, l_, "MULTIPLY")
    es = B.inputs["Normal"].links[0].from_socket; L.new(d._bump(N, L, ck, .75, .0016, es), B.inputs["Normal"])
    sy = s.malzeme("Biye", "#0D0B0C", 0, .45, .05, .2, 900); n = 128
    def kesit(a): e = 2.7; cs, sn = math.cos(a), math.sin(a); return (T_/2*abs(cs)**(2/e)*(1 if cs > 0 else -1), H_/2*abs(sn)**(2/e)*(1 if sn > 0 else -1))
    def gv(u, v): y, zz = kesit(2*math.pi*v); q = abs(u-.5)*2; r = 1-.05*max(0, (q-.93)/.07)**2; return ((u-.5)*L_, y*r, zz*r)
    P = [d.ag("Kilif govde", 60, n+1, gv, mt)]
    for sg in (-1, 1):
        cu = bpy.data.curves.new("Biye", "CURVE"); cu.dimensions = "3D"; cu.bevel_depth = .0013; sp = cu.splines.new("POLY"); sp.points.add(95); sp.use_cyclic_u = True
        for i, q in enumerate(sp.points): y, zz = kesit(2*math.pi*i/96); q.co = (sg*(L_/2), y*.97, zz*.97, 1)
        o = bpy.data.objects.new("Biye", cu); col.objects.link(o); cu.materials.append(sy); P.append(o)
        kp = s._nesne("Uc", [(sg*(L_/2-.0004), *[q*.965 for q in kesit(2*math.pi*i/64)]) for i in range(64)], [tuple(range(64))], (0, 0, 0)); ata(kp, mt); P.append(kp)
    # kapak kenarı: ön yüzde boydan boya siyah çizgi, ortada yarım ay
    cu = bpy.data.curves.new("Kapak cizgi", "CURVE"); cu.dimensions = "3D"; cu.bevel_depth = .00085; sp = cu.splines.new("POLY"); sp.points.add(60); a0 = math.pi+.28
    for i, q in enumerate(sp.points): y, zz = kesit(a0); q.co = ((i/60-.5)*L_, y*1.003, zz, 1)
    o = bpy.data.objects.new("Kapak cizgi", cu); col.objects.link(o); cu.materials.append(sy); P.append(o)
    ay = [(0, 0)]; y, zz = kesit(a0); pts = [(.0105*math.cos(t), -.0068*math.sin(t)) for t in [math.pi*i/24 for i in range(25)]]; o = s._nesne("Centik", [(px, y-.0003, zz+pz) for px, pz in pts], [tuple(range(25))], (0, 0, 0)); ata(o, sy); P.append(o)
    g = d.grup(ad, *P, konum=konum, don=don, olcek=k); g.rotation_euler.x = math.radians(yat); return g
def kraft(ad="Kraft", hx="#B29474"):
    mt = s.malzeme(ad, hx, 0, .88, **{"Specular IOR Level": .2}); N, L, B = d.dn(mt); ko = d._ko(N); n = z._nz(N, L, ko, 900, 4, .2, .6); n2 = z._nz(N, L, ko, 7, 5); mp = N.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (40, 900, 900); L.new(ko, mp.inputs[0]); n3 = z._nz(N, L, mp.outputs[0], 1, 3)
    r = z._ramp(N, L, n.outputs[0], [(.28, "#A08464"), (.46, hx), (.75, "#BD9F7E")]).outputs[0]; r = z._mix(N, L, .35, r, z._ramp(N, L, n2.outputs[0], [(.35, "#DACDBB"), (.6, "#FFFFFF")]).outputs[0], "MULTIPLY"); r = z._mix(N, L, .25, r, z._ramp(N, L, n3.outputs[0], [(.3, "#C9BAA5"), (.6, "#FFFFFF")]).outputs[0], "MULTIPLY"); L.new(r, B.inputs["Base Color"]); L.new(d._bump(N, L, n3.outputs[0], .10, .0006), B.inputs["Normal"]); return mt
def zarf(ad, w, h, mt, ic=None, acik=False, kal=.0016):
    P = [ata(s.kutu(ad, (w, h, kal), (0, 0, kal/2), .0004), mt)]; zt = kal+.0002
    if not acik:
        def kap(u, v): x = (u-.5)*w*.992; tepe = h*.5-.0008; al = tepe-(h*.58)*(1-abs(u-.5)*2)**.96; y = tepe+(al-tepe)*v; return (x, y, zt+.0011*math.sin(math.pi*v)*(1-abs(u-.5)*2)+.0002+.0004*v)
        k = d.ag("Kapak", 81, 30, kap, mt); so = k.modifiers.new("K", "SOLIDIFY"); so.thickness = .00035; so.offset = 1; P.append(k)
    return P
def muhur(r=.0135, yol=None, tohum=1, mt=None):
    """Bal mumu mühür: dışa taşmış düzensiz kenar, ortada V baskısı."""
    S_ = 256; im = Image.new("L", (S_, S_), 0); q = ImageDraw.Draw(im); q.text((S_/2, S_/2+4), "V", font=f_(EBG, 168), fill=255, anchor="mm"); q.ellipse((14, 14, S_-14, S_-14), outline=200, width=6); im = im.filter(ImageFilter.GaussianBlur(2.2)); px = im.load(); R = random.Random(tohum); fz = [(R.uniform(.02, .06), R.uniform(0, 6.28), k) for k in (2, 3, 5, 7)]
    def g(u, v):
        a = 2*math.pi*u; dis = 1+sum(b*math.sin(k*a+p) for b, p, k in fz); rr = v; ic = .74
        if rr < ic: q_ = rr/ic; x, y = q_*math.cos(a), q_*math.sin(a); e = px[min(S_-1, max(0, int((x*.5+.5)*(S_-1)))), min(S_-1, max(0, int((.5-y*.5)*(S_-1))))]/255; h = .0011+.00085*e; ra = q_*r*.70
        else: q_ = (rr-ic)/(1-ic); ra = r*.70+(r*dis-r*.70)*q_; h = .0011+.0017*math.sin(math.pi*min(1, q_*1.12))**.7*(1-q_)**.18 if q_ < .89 else .0022*max(0, 1-((q_-.89)/.11)**1.6)
        return (ra*math.cos(a), ra*math.sin(a), h)
    mt = mt or mum(); return d.ag("Muhur", 241, 120, g, mt)
_mum = None
def mum():
    global _mum
    if _mum: return _mum
    _mum = s.malzeme("Muhur mumu", "#5A0C1B", 0, .50, **{"Specular IOR Level": .35, "Subsurface Weight": .18, "Subsurface Scale": .002, "Coat Weight": 0}); N, L, B = d.dn(_mum); n = z._nz(N, L, d._ko(N), 160, 6); L.new(d._bump(N, L, n.outputs[0], .12, .0008), B.inputs["Normal"]); L.new(z._ramp(N, L, n.outputs[0], [(.3, "#470815"), (.7, "#6A1022")]).outputs[0], B.inputs["Base Color"]); return _mum
def damga(konum, don, yat=False, k=1.0):
    ah = z.ahsap("Ceviz sap", "#6B432B", "#2E170C", 6, .22, "Z", .8); P = [ata(s.donel("Baski", [(0, .0), (.0100, .0), (.0108, .0008), (.0108, .0045), (.0098, .0060), (.0058, .0085), (.0050, .0150), (.0062, .0180), (.0078, .0190), (.0078, .0225), (.0060, .0235)], 128), pr),
        ata(s.donel("Sap", [(.0058, .0232), (.0072, .0250), (.0064, .0310), (.0078, .0420), (.0112, .0560), (.0128, .0670), (.0120, .0770), (.0084, .0845), (.0040, .0872), (0, .0877)], 128), ah)]
    g = d.grup("Damga", *P, konum=konum, don=don, olcek=k)
    if yat: g.rotation_euler = (math.radians(90-4), 0, math.radians(don)); g.location.z += .0125*k
    return g

hdr, poz = "lobby", .06
if SAHNE == "sise":
    masa(); sise((-.135, .000, 0), 9); k, _, cl, _ = c.dizustu(m, F+"Inter-500.ttf", 108, KL+"doku/karolivia-pc.png", 1.05); k.location = (.085, .115, 0); k.rotation_euler.z = math.radians(-13)
    d.dal([(-.330, -.085, .006), (-.27, -.092, .012), (-.21, -.108, .016), (-.15, -.128, .012), (-.095, -.150, .008)], 13, 4, .0021, 4); tabak((-.255, .035, 0), .046)
    zm = d.zeytin_mat(); R = random.Random(5)
    for i in range(15):
        a = i*2.4; r = .0085*math.sqrt(i) if i < 11 else .010*(i-11); bpy.ops.mesh.primitive_uv_sphere_add(radius=.0085, segments=40, ring_count=24, location=(-.255+r*math.cos(a), .035+r*math.sin(a), .0145 if i < 11 else .026)); o = bpy.context.object; o.scale = (1, 1.25, 1); o.rotation_euler = (R.uniform(-.5, .5), R.uniform(-.5, .5), R.uniform(0, 3))
        for p in o.data.polygons: p.use_smooth = True
        ata(o, zm)
    d.gun((-.74, -.34, .58), 4.4, golge="pencere", merkez=(-.02, .05, .08), golge_dal=True); d.kamera((-.04, -1.0, .32), (-.008, .02, .112), 66, 7.1, (-.10, -.02, .1), EN, BOY)
elif SAHNE == "kutu":
    masa(); kr = kraft(); W, D, H, t = .235, .170, .062, .003
    P = [ata(s.kutu("Taban", (W, D, t), (0, 0, t/2), .0008), kr)]
    for b, p in (((W, t, H), (0, -D/2+t/2, H/2)), ((W, t, H), (0, D/2-t/2, H/2)), ((t, D, H), (-W/2+t/2, 0, H/2)), ((t, D, H), (W/2-t/2, 0, H/2))): P.append(ata(s.kutu("Yan", b, p, .0009), kr))
    kpk = d.grup("Kapak kok", konum=(0, D/2-t/2, H), don=0); q = [ata(s.kutu("Kapak", (W-.002, D-.002, t), (0, (D-.002)/2, 0), .0009), kr), ata(s.kutu("Kapak dil", (W-.012, t, .048), (0, D-.004, -.024), .0009), kr)]+[ata(s.kutu("Kapak kulak", (t, D*.72, .040), (sg*(W/2-.004), D*.42, -.020), .0009), kr) for sg in (-1, 1)]
    for o in q: o.parent = kpk
    kpk.rotation_euler.x = math.radians(118); P.append(kpk); lg = c.yaz("Logo", "CASE DE LUEVRA", .0125, F+EBG, s.malzeme("Baski murekkep", "#3B0D17", 0, .7), col, (0, -D/2-.0002, H*.50), kalin=.00005); lg.rotation_euler = (math.pi/2, 0, 0); lg.data.space_character = 1.2; P.append(lg)
    pm = s.malzeme("Ipek kagit", "#5C1120", 0, .62, **{"Subsurface Weight": .12, "Subsurface Scale": .002, "Specular IOR Level": .35}); pm.use_backface_culling = False
    def buru(u, v):
        x = (u-.5)*(W+.050); y = (v-.5)*(D+.055); ex = max(0, abs(x)-(W/2-.012)); ey = max(0, abs(y)-(D/2-.012)); kn = min(1, max(ex/.02, ey/.02)); p = Vector((x*8.5+y*2.5, y*10-x*2, 2.3)); r = 1-abs(noise.noise(p)); r2 = 1-abs(noise.noise(p*2.3+Vector((5, 1, 0)))); r3 = 1-abs(noise.noise(p*5.1)); h = .015*r**3+.0045*r2**2.5+.0008*r3**2
        xx = max(-W/2+.006, min(W/2-.006, x)) if kn > 0 else x; yy = max(-D/2+.006, min(D/2-.006, y)) if kn > 0 else y; yuk = .020+h+kn*.034*(.82+.34*noise.noise(Vector((x*13, y*13, 9)))); ori = 1-math.exp(-((x/.075)**2+(y/.05)**2)*1.1); return (xx, yy, yuk*(.55+.45*ori) if kn == 0 else yuk)
    kg = d.ag("Ipek", 260, 210, buru, pm); so = kg.modifiers.new("K", "SOLIDIFY"); so.thickness = .0002; P.append(kg)
    P.append(kilif("Kilif krem", "#E9E4D6", "#F3EEE2", (-.012, .036, .058), 7, -52)); P.append(kilif("Kilif bordo", "#551421", "#702531", (.012, -.026, .056), -6, -40))
    d.grup("Kutu", *P, konum=(-.075, .015, 0), don=16); tel_dik("luevra", (.150, .045, 0), -16, -16)
    y = c.loft("Stant", [(.060, .040, .008, 0), (.064, .044, .010, .001), (.064, .044, .010, .009), (.060, .040, .008, .010)], mat=pr); y.location = (.150, .050, 0); y.rotation_euler.z = math.radians(-16)
    d.gun((-.70, -.30, .62), 4.4, golge="pencere", merkez=(-.02, .02, .05)); d.kamera((.03, -.86, .60), (.012, .045, .062), 62, 7.1, (-.06, -.01, .06), EN, BOY)
elif SAHNE == "berber":
    masa(); dr = d.deri("Defter deri", "#3C0A15", "#5A1A27", 1050, .56, .24); W, D, H = .165, .225, .024
    kp = [ata(s.kutu("Kapak ust", (W, D, .003), (0, 0, H-.0015), .0013), dr), ata(s.kutu("Kapak alt", (W, D, .003), (0, 0, .0015), .0013), dr), ata(s.kutu("Sirt", (.004, D, H), (-W/2+.002, 0, H/2), .0018), dr)]
    sy = s.malzeme("Sayfa kenari", "#E3D6BC", 0, .9); N, L, B = d.dn(sy); mp = N.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (4, 4, 3400); L.new(d._ko(N), mp.inputs[0]); n = z._nz(N, L, mp.outputs[0], 1, 3); L.new(z._ramp(N, L, n.outputs[0], [(.35, "#B8A98A"), (.55, "#EADFC8")]).outputs[0], B.inputs["Base Color"]); L.new(d._bump(N, L, n.outputs[0], .5, .0004), B.inputs["Normal"]); kp.append(ata(s.kutu("Sayfalar", (W-.008, D-.008, H-.006), (0, 0, H/2), .0006), sy))
    vr = z.pirinc("Yaldiz", "#C9A25E", .30, .5); t = c.yaz("Randevu", "RANDEVU", .0125, F+EBG, vr, col, (.002, -D/2+.030, H+.00008), kalin=.00006); t.data.space_character = 1.25; kp.append(t)
    for a, b in (((W-.020, .0005), (0, D/2-.010)), ((W-.020, .0005), (0, -D/2+.010)), ((.0005, D-.020), (W/2-.010, 0)), ((.0005, D-.020), (-W/2+.010, 0))): kp.append(ata(s.kutu("Cizgi", (*a, .0001), (*b, H+.00005)), vr))
    def kur(u, v): return (.030+(u-.5)*.007, -D/2+.02-v*.085, H*.42*(1-v)**1.6+.0008+.004*math.sin(v*5.5)*(1-v)+.0004)
    kr_ = d.ag("Kurdele", 9, 60, kur, s.malzeme("Saten", "#470A15", 0, .42, **{"Sheen Weight": .2})); kr_.modifiers.new("K", "SOLIDIFY").thickness = .0003; kp.append(kr_)
    d.grup("Defter", *kp, konum=(-.060, .010, 0), don=12); tel_yatay("roveta", (-.056, .028, H), 3, 1.0)
    ce = d.celik(); 
    def bicak(sg):
        kx = [(0, .004), (.030, .0052), (.098, .0009), (.100, 0), (.098, -.0004), (0, -.0032)]; v = [(x, y*sg, zz) for zz in (0, .0013) for x, y in kx]; n = len(kx); f = [tuple(reversed(range(n))), tuple(range(n, 2*n))]+[(i, (i+1) % n, (i+1) % n+n, i+n) for i in range(n)]; o = s._nesne("Bicak", v, f, (0, 0, 0)); b = o.modifiers.new("B", "BEVEL"); b.width = .0004; b.segments = 2; ata(o, ce)
        cu = bpy.data.curves.new("Sap", "CURVE"); cu.dimensions = "3D"; cu.bevel_depth = .0025; cu.bevel_resolution = 6; sp = cu.splines.new("BEZIER"); P_ = [(.004, .0004*sg), (-.030, -.0020*sg), (-.056, -.0045*sg)]; sp.bezier_points.add(2)
        for q, p in zip(sp.bezier_points, P_): q.co = (*p, .0010); q.handle_left_type = q.handle_right_type = "AUTO"
        a = bpy.data.objects.new("Sap", cu); col.objects.link(a); cu.materials.append(ce); bpy.ops.mesh.primitive_torus_add(major_radius=.0118, minor_radius=.0024, major_segments=96, minor_segments=20, location=(-.0675, -.0075*sg, .0010)); h = bpy.context.object; h.scale = (1.12, .96, .8); ata(h, ce)
        for p in h.data.polygons: p.use_smooth = True
        g = d.grup("Makas yari", o, a, h); g.rotation_euler.z = math.radians(9*sg); g.location.z = .0016+(.0015 if sg > 0 else 0); return g
    d.grup("Makas", bicak(1), bicak(-1), ata(s.donel("Vida", [(0, .0060), (.0007, .0060), (.0007, .0064), (.0036, .0062), (.0043, .0054), (.0043, 0)], 64), pr), konum=(.120, .072, 0), don=64)
    bg = s.malzeme("Kaplumbaga", "#2E150A", 0, .16, **{"Coat Weight": .8, "Subsurface Weight": .3, "Subsurface Scale": .004}); N, L, B = d.dn(bg); n = z._nz(N, L, d._ko(N), 70, 4, 1.4); L.new(z._ramp(N, L, n.outputs[0], [(.38, "#1C0C06"), (.54, "#43200D"), (.70, "#8A4E1E")]).outputs[0], B.inputs["Base Color"])
    tr = [ata(s.kutu("Tarak sirt", (.178, .010, .0034), (0, .0125, .0017), .0014), bg), ata(s.kutu("Tarak uc", (.004, .026, .0030), (-.087, .003, .0016), .0012), bg), ata(s.kutu("Tarak uc", (.004, .026, .0030), (.087, .003, .0016), .0012), bg)]; x = -.082
    while x < .083: ge = .0015 if x < 0 else .0009; tr.append(ata(s.kutu("Dis", (ge, .024, .0024), (x, -.003, .0016), .0004), bg)); x += ge*2.35
    d.grup("Tarak", *tr, konum=(.150, -.078, 0), don=17)
    d.gun((-.70, .40, .58), 4.0, golge="pencere", merkez=(.0, .0, .0)); d.kamera((.012, -.60, .66), (.016, .006, .006), 66, 8, (-.05, .0, .03), EN, BOY)
elif SAHNE == "muhur":
    masa(); kt = d.kagit("Zarf kagit", "#EADFCB", None, .3); kt2 = d.kagit("Zarf kagit 2", "#E2D3BA", None, .3); w, h = .165, .112
    for i in range(5):
        P = zarf("Zarf", w, h, kt if i % 2 else kt2)
        if i < 4: q = muhur(.0128, tohum=i+3); q.location = (random.uniform(-.001, .001), -.0095, .0043); q.rotation_euler.z = random.uniform(-.25, .25); P.append(q)
        e = d.grup("Zarf%d" % i, *P, konum=(-.150+i*.050, .185-i*.080, i*.0004), don=-13+random.uniform(-1.6, 1.6)); e.rotation_euler.x = math.radians(1.3 if i else 0); e.location.z += .001*bool(i)
    damga((.150, -.040, 0), 20, False, 1.3); q = muhur(.0128, tohum=9)
    ata(q, mum()); q.location = (.170, .052, 0); q.rotation_euler.z = -.5
    cb = ata(s.kutu("Mum cubuk", (.010, .092, .010), (0, 0, .005), .0016), mum()); g = d.grup("Cubuk", cb, konum=(.110, .090, 0), don=-34)
    d.gun((-.62, .46, .56), 4.0, golge="pencere", merkez=(.02, .0, .0)); d.kamera((.030, -.70, .56), (.020, -.004, .008), 66, 7.1, (.04, -.03, .01), EN, BOY)
elif SAHNE in ("not", "mektup"):
    M = SAHNE == "mektup"; masa(None, None if M else "#E9DFD0")
    if M:
        # tepeden: boş kâğıt, yazıyı sayfa yazacak
        alt = d.deri("Sumen", "#3C0A15", "#5E1D29", 760, .5, .35); ata(c.loft("Sumen", [(.330, .430, .008, 0), (.334, .434, .010, .001), (.334, .434, .010, .0032), (.332, .432, .009, .0040)], mat=alt), alt); kt = d.kagit("Mektup", "#F1E7D4", None, .26); k = c.loft("Mektup kagidi", [(.236, .330, .0012, 0), (.236, .330, .0012, .0005)], mat=kt); k.location = (-.012, .006, .0041); k.rotation_euler.z = math.radians(-1.6)
        dolma_kalem((.118, -.085, .0044), 157, olcek=1.12); P = zarf("Zarf", .165, .112, d.kagit("Zarf kagit", "#E7DAC4", None, .3)); q = muhur(.0128, tohum=4); q.location = (0, -.0095, .0043); P.append(q); g = d.grup("Zarf", *P, konum=(.128, .188, .0050), don=-24)
        d.gun((-.60, .50, .62), 3.6, golge="pencere", merkez=(.0, .06, 0), yumusak=2.4); o = d.kamera((0, 0, 1.6), (0, .0001, 0), 90, 11, None, EN, BOY); o.rotation_euler = (0, 0, 0)
    else:
        def cz(q):
            for i in range(9): q.line((90, 330+i*128, 1110, 330+i*128), fill="#DDCDB9", width=3)
        im = Image.new("RGB", (1200, 1600), "#F1E7D4"); q = ImageDraw.Draw(im); cz(q)
        for i, t in enumerate(("Merhaba,", "küçük bir kafem var.", "Menü, fotoğraflar ve", "yol tarifi olan bir", "site istiyorum.")): q.text((130, 318+i*128), t, font=f_(CAV, 124), fill="#1F2A4D", anchor="ls")
        im.save(KL+"doku/not2.png"); mt = d.kagit("Not kagidi", yol=KL+"doku/not2.png"); u = c.levha("Not", .150, .200, .002, 0, mt, col); bl = s.malzeme("Blok kenar", "#E6DAC4", 0, .9); dr = d.deri("Blok sirt", "#4A0E1B", "#7A2C38", 800)
        N, L, B = d.dn(mt); 
        for lk in list(B.inputs["Base Color"].links): pass
        t_ = next(n for n in N if n.type == "TEX_IMAGE"); uv = N.new("ShaderNodeUVMap"); uv.uv_map = "UV"; L.new(uv.outputs[0], t_.inputs[0]); u.location.z = .0122
        d.grup("Bloknot", u, ata(s.kutu("Blok", (.1496, .1996, .012), (0, 0, .006), .0006), bl), ata(s.kutu("Sirt", (.1525, .022, .0142), (0, .0900, .0070), .002), dr), konum=(.040, .0, 0), don=-9); dolma_kalem((.108, .075, .0125), 150, olcek=1.1)
        kf = s.malzeme("Porselen", "#F0E9DD", 0, .22, **{"Coat Weight": .6, "Coat Roughness": .06}); fn = ata(s.donel("Fincan", [(0, .004), (.018, .004), (.021, .003), (.024, .006), (.031, .022), (.0355, .044), (.0372, .058), (.0366, .0588), (.0350, .0575), (.0332, .044), (.0288, .024), (.020, .0095), (0, .0085)], 128), kf); kh = s.malzeme("Kahve", "#2A1208", 0, .10, **{"Coat Weight": .5}); N, L, B = d.dn(kh); g_ = N.new("ShaderNodeTexGradient"); g_.gradient_type = "SPHERICAL"; mp = N.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (29, 29, 0); L.new(d._ko(N), mp.inputs[0]); L.new(mp.outputs[0], g_.inputs[0]); L.new(z._ramp(N, L, g_.outputs[0], [(.0, "#9A6234"), (.10, "#6E3D1C"), (.22, "#2A1208")]).outputs[0], B.inputs["Base Color"])
        ks = ata(s.donel("Kahve", [(0, .0480), (.0325, .0480), (.0340, .0486)], 128), kh); tb = ata(s.donel("Fincan tabagi", [(0, .002), (.030, .002), (.033, 0), (.036, .0015), (.058, .008), (.069, .0125), (.0705, .0135), (.069, .0140), (.056, .0100), (.030, .0052), (0, .0050)], 128), kf); cu = bpy.data.curves.new("Kulp", "CURVE"); cu.dimensions = "3D"; cu.bevel_depth = .0030; cu.bevel_resolution = 8; sp = cu.splines.new("BEZIER"); sp.bezier_points.add(3)
        for q, p in zip(sp.bezier_points, ((.0345, 0, .046), (.054, 0, .047), (.056, 0, .030), (.0285, 0, .0165))): q.co = p; q.handle_left_type = q.handle_right_type = "AUTO"
        kl = bpy.data.objects.new("Kulp", cu); col.objects.link(kl); cu.materials.append(kf)
        for o in (fn, ks, kl): o.location.z = .003
        d.grup("Kahve", fn, ks, tb, kl, konum=(.225, -.035, 0), don=-35, olcek=1.05); g = EN > BOY*1.5
        d.gun((-.62, .46, .58), 4.0, golge="pencere", merkez=(.08, .02, 0), golge_dal=True); d.kamera((.08, -.72, .56), (.105, .0, .015), 50 if g else 78, 7.1, None, EN, BOY, (-.17 if g else 0, 0))
if "--blend" in sys.argv: s.kaydet(CIK.replace(".png", ".blend"))
d.cek(CIK, EN, BOY, ORN, poz)
