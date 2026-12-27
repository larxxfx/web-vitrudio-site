"""Sürpriz sayfasının üç hediyesinde ortak: sahne, malzeme, kurdele, kâğıt, mühür."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *
FONT = os.environ.get('YAZI', '/tmp/font/')
BGC = (.0150, .0036, .0062)
YER = os.path.dirname(os.path.abspath(__file__)) + '/'

def baglan(nt, a, b): nt.links.new(a, b)
def dugum(nt, tip, **k):
    n = nt.nodes.new(tip)
    for a, b in k.items(): setattr(n, a, b)
    return n
def cikis(n, *ad):
    for a in ad:
        if a in n.outputs: return n.outputs[a]
    return n.outputs[0]
def gurultu(nt, vek, olcek, detay=4, puruz=.5, bozul=0):
    t = dugum(nt, 'ShaderNodeTexNoise'); t.inputs['Scale'].default_value = olcek; t.inputs['Detail'].default_value = detay
    t.inputs['Roughness'].default_value = puruz; t.inputs['Distortion'].default_value = bozul
    if vek: baglan(nt, vek, t.inputs['Vector'])
    return cikis(t, 'Fac', 'Factor')
def rampa(nt, gir, *dur):
    r = dugum(nt, 'ShaderNodeValToRGB'); e = r.color_ramp.elements
    while len(e) < len(dur): e.new(.5)
    for x, (p, c) in zip(e, dur): x.position = p; x.color = (*c, 1) if len(c) == 3 else c
    baglan(nt, gir, r.inputs[0]); return r.outputs[0]

def kadife(ad, renk, parlak=(.95, .30, .42), guc=1.0):
    """Havlı kadife: ince tüy kabartması, elle sıvazlanmış gibi yön değiştiren hav, kenarda parlayan tüy."""
    m = mat(ad, renk, .92, Specular_IOR_Level=.08, Sheen_Weight=guc, Sheen_Roughness=.28)
    nt = m.node_tree; p = nt.nodes['Principled BSDF']; tc = dugum(nt, 'ShaderNodeTexCoord').outputs['Object']
    # sıvazlama izleri
    mp = dugum(nt, 'ShaderNodeMapping'); mp.inputs['Scale'].default_value = (1.0, 1.35, .62); baglan(nt, tc, mp.inputs[0])
    iz = gurultu(nt, mp.outputs[0], 1.25, 4, .55, .55)
    koyu = tuple(x * .58 for x in renk); acik = tuple(min(1, x * 1.60) for x in renk)
    baglan(nt, rampa(nt, iz, (.34, koyu), (.50, renk), (.68, acik)), p.inputs['Base Color'])
    baglan(nt, rampa(nt, iz, (.34, tuple(x * .55 for x in parlak)), (.66, parlak)), p.inputs['Sheen Tint'])
    # hav
    h1 = gurultu(nt, tc, 210, 3, .75); h2 = gurultu(nt, tc, 62, 4, .65)
    a = dugum(nt, 'ShaderNodeMath', operation='MULTIPLY_ADD'); baglan(nt, h1, a.inputs[0]); a.inputs[1].default_value = .7; baglan(nt, h2, a.inputs[2])
    b = dugum(nt, 'ShaderNodeBump'); b.inputs['Strength'].default_value = .85; b.inputs['Distance'].default_value = .008; baglan(nt, a.outputs[0], b.inputs['Height'])
    b2 = dugum(nt, 'ShaderNodeBump'); b2.inputs['Strength'].default_value = .22; b2.inputs['Distance'].default_value = .05; baglan(nt, iz, b2.inputs['Height']); baglan(nt, b2.outputs[0], b.inputs['Normal'])
    baglan(nt, b.outputs[0], p.inputs['Normal']); return m

def saten_malzeme(ad, renk, puruz=.30):
    """Dokuma saten: eninde ince fitil, boyuna akan ışık."""
    m = mat(ad, renk, puruz, .12, Specular_IOR_Level=.62, Anisotropic=.78, Sheen_Weight=.40, Sheen_Roughness=.35)
    nt = m.node_tree; p = nt.nodes['Principled BSDF']; uv = dugum(nt, 'ShaderNodeTexCoord').outputs['UV']
    tg = dugum(nt, 'ShaderNodeTangent', direction_type='UV_MAP'); baglan(nt, tg.outputs[0], p.inputs['Tangent'])
    w = dugum(nt, 'ShaderNodeTexWave', bands_direction='X'); w.inputs['Scale'].default_value = 34; w.inputs['Distortion'].default_value = .25; baglan(nt, uv, w.inputs['Vector'])
    s = dugum(nt, 'ShaderNodeSeparateXYZ'); baglan(nt, uv, s.inputs[0])
    # kenar dikişi: v 0 ve 1 yakınında koyu ince hat
    k = dugum(nt, 'ShaderNodeMath', operation='PINGPONG'); k.inputs[1].default_value = .5; baglan(nt, s.outputs[1], k.inputs[0])
    c0 = rampa(nt, k.outputs[0], (.0, tuple(x * .62 for x in renk)), (.030, tuple(x * .72 for x in renk)), (.055, renk)); baglan(nt, c0, p.inputs['Base Color'])
    b = dugum(nt, 'ShaderNodeBump'); b.inputs['Strength'].default_value = .16; b.inputs['Distance'].default_value = .002; baglan(nt, cikis(w, 'Fac', 'Factor'), b.inputs['Height'])
    b2 = dugum(nt, 'ShaderNodeBump'); b2.inputs['Strength'].default_value = .5; b2.inputs['Distance'].default_value = .004
    r = rampa(nt, k.outputs[0], (.0, (1, 1, 1)), (.045, (1, 1, 1)), (.06, (0, 0, 0))); baglan(nt, r, b2.inputs['Height']); baglan(nt, b.outputs[0], b2.inputs['Normal'])
    baglan(nt, b2.outputs[0], p.inputs['Normal']); return m

def kagit_malzeme(ad, renk, lif=.35, puruz=.86):
    """Pamuklu kâğıt: gözle görünen lif, hafif renk oynaması."""
    m = mat(ad, renk, puruz, Specular_IOR_Level=.22); nt = m.node_tree; p = nt.nodes['Principled BSDF']; tc = dugum(nt, 'ShaderNodeTexCoord').outputs['Object']
    g = gurultu(nt, tc, 9, 7, .62); baglan(nt, rampa(nt, g, (.30, tuple(x * .955 for x in renk)), (.70, tuple(min(1, x * 1.02) for x in renk))), p.inputs['Base Color'])
    bump(m, 46, lif * .75, .010, detail=9); bump(m, 260, lif, .0035, detail=4); return m

def sahne(w, h, spp, isik=1.0, on=0):
    s = reset(w, h, spp, world=BGC, ws=1.0, look='AgX - Medium High Contrast', exposure=.15)
    zem = mat('zemin', (.048, .0080, .0150), .85, Specular_IOR_Level=.04); bump(zem, 260, .22, .004); bump(zem, 3, .06, .05)
    nt = zem.node_tree; p = nt.nodes['Principled BSDF']; out = [n for n in nt.nodes if n.type == 'OUTPUT_MATERIAL'][0]
    g = dugum(nt, 'ShaderNodeNewGeometry'); ln = dugum(nt, 'ShaderNodeVectorMath', operation='LENGTH'); baglan(nt, g.outputs['Position'], ln.inputs[0])
    mr = dugum(nt, 'ShaderNodeMapRange', interpolation_type='SMOOTHERSTEP'); mr.inputs['From Min'].default_value = .8; mr.inputs['From Max'].default_value = 4.0; baglan(nt, ln.outputs['Value'], mr.inputs['Value'])
    e = dugum(nt, 'ShaderNodeEmission'); e.inputs[0].default_value = (*BGC, 1); mx = dugum(nt, 'ShaderNodeMixShader')
    baglan(nt, mr.outputs[0], mx.inputs[0]); baglan(nt, p.outputs[0], mx.inputs[1]); baglan(nt, e.outputs[0], mx.inputs[2]); baglan(nt, mx.outputs[0], out.inputs[0])
    mesh('zemin', [(-30, -30, 0), (30, -30, 0), (30, 30, 0), (-30, 30, 0)], [(0, 1, 2, 3)], zem)
    G = {'s': s}
    G['isik'] = [
        area((-4.0, -4.4, 5.6), (0, 0, .8), 2.2, 430 * isik, (1, .88, .74)),          # ana ışık
        area((4.8, 1.8, 3.4), (0, 0, .9), .9, 300 * isik, (1, .74, .58), sy=3.2),      # yandan şerit
        area((-2.6, 5.0, 3.6), (0, 0, .8), 2.6, 230 * isik, (1, .55, .52)),            # arkadan kontur
        area((2.4, -5.8, 2.0), (0, 0, .8), 3.4, 46 * isik, (1, .84, .78))]             # dolgu
    kok = bpy.data.objects.new('kok', None); s.collection.objects.link(kok); G['kok'] = kok
    c = cam((0, -9.4, 3.7), (0, 0, .95), 62); G['cam'] = c
    if on: G['isik'].append(area((-1.2, -7.5, 3.2), (0, 0, 1.1), 2.4, on, (1, .90, .78)))
    return s, G

def bak(G, yer, hedef, mercek=None):
    o = G['cam']; o.location = yer; o.rotation_euler = (Vector(hedef) - Vector(yer)).to_track_quat('-Z', 'Y').to_euler()
    if mercek: o.data.lens = mercek

def halka(w, d, r, n=9, sik=.12):
    """köşesi yuvarlak dikdörtgenin çevresi"""
    P = []; r = max(r, .002)
    for cx, cy, a0 in ((w / 2 - r, d / 2 - r, 0), (-w / 2 + r, d / 2 - r, 90), (-w / 2 + r, -d / 2 + r, 180), (w / 2 - r, -d / 2 + r, 270)):
        for i in range(n): a = math.radians(a0 + 90 * i / (n - 1)); P.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return P
def kabuk(ad, w, d, r, kat, malz, ust=True):
    """kat: [(içeri, z, malzeme no)] ; aynı nokta sayısıyla halkalar, iki ucu kapalı"""
    v = []; f = []; M = []; n = None
    for ic, z, _ in kat:
        P = halka(w - 2 * ic, d - 2 * ic, r - ic if r - ic > .008 else .008); n = len(P); v += [(x, y, z) for x, y in P]
    for k in range(len(kat) - 1):
        for i in range(n): f.append((k * n + i, k * n + (i + 1) % n, (k + 1) * n + (i + 1) % n, (k + 1) * n + i)); M.append(kat[k][2])
    f.append(tuple(range(n))[::-1]); M.append(kat[0][2]); f.append(tuple((len(kat) - 1) * n + i for i in range(n))); M.append(kat[-1][2])
    o = mesh(ad, v, f, None)
    for m in malz: o.data.materials.append(m)
    o.data.polygons.foreach_set('material_index', M)
    # uçlardaki büyük düz yüzler yumuşatmayı bozmasın
    o.data.polygons[-1].use_smooth = False; o.data.polygons[-2].use_smooth = False
    return o

def kurdele(ad, yol, en_yon, en, m, pile=0, kivrim=0, ince=.007, nw=26, tohum=0, kesik=False):
    """yol boyunca kumaş şerit. pile(t): düğüm yakınındaki büzgünün derinliği; kivrim(t): kenarların bombesi."""
    v = []; f = []; N = len(yol); L = [0]
    for i in range(1, N): L.append(L[-1] + (yol[i] - yol[i - 1]).length)
    for i, p in enumerate(yol):
        t = i / (N - 1); d = (yol[min(i + 1, N - 1)] - yol[max(i - 1, 0)]).normalized(); w = Vector(en_yon[i]) if isinstance(en_yon, list) else Vector(en_yon)
        w = (w - d * w.dot(d)).normalized(); nn = d.cross(w); e = en(t) if callable(en) else en; pl = pile(t) if callable(pile) else pile; kv = kivrim(t) if callable(kivrim) else kivrim
        for j in range(nw + 1):
            q = j / nw * 2 - 1; ofs = nn * (kv * (q * q - .5) * e + pl * (math.sin(q * 7.6 + tohum + .8 * t) + .45 * math.sin(q * 14.5 + 2 * tohum)))
            s = Vector((0, 0, 0))
            if kesik:   # kırlangıç kuyruğu
                u = max(0, (t - .93) / .07); s = -d * (1 - abs(q)) * e * .42 * u
            v.append(p + w * q * e / 2 + ofs + s)
    for i in range(N - 1):
        for j in range(nw): a = i * (nw + 1) + j; f.append((a, a + 1, a + nw + 2, a + nw + 1))
    o = mesh(ad, v, f, m); uv = o.data.uv_layers.new(name='uv')
    for l in o.data.loops: i, j = divmod(l.vertex_index, nw + 1); uv.data[l.index].uv = (L[i] * 1.0, j / nw)
    s = o.modifiers.new('s', 'SOLIDIFY'); s.thickness = ince; s.offset = 0; return o

def fiyonk(m, par, z, en=.30, buyuk=1.0, aci=0, kuyruk=None):
    """İki kat fiyonk + düğüm. Yerel düzlem: x sağ, y içeri."""
    ca, sa = math.cos(aci), math.sin(aci); O = []
    def L(x, y, zz): return Vector((x * ca - y * sa, x * sa + y * ca, zz))
    def ekle(o): o.parent = par; O.append(o); return o
    def ilmek(yon, uz, yuk, don, gen, th, zc):
        cd, sd = math.cos(don), math.sin(don)
        def K(a, b, zz): return L(yon * a * cd - b * sd, yon * a * sd + b * cd, zz)
        P = [K(.02, .03, zc + .05), K(.18 * uz, .02, zc + .17 * yuk), K(.46 * uz, -.02, zc + .36 * yuk), K(.78 * uz, -.03, zc + .38 * yuk), K(.95 * uz, -.02, zc + .20 * yuk), K(.86 * uz, 0, zc + .035), K(.55 * uz, .02, zc - .005), K(.24 * uz, .02, zc + .015), K(.02, .0, zc + .03)]
        n = 150; pp = smooth_path(P, n); W = []
        for i in range(n):
            t = i / (n - 1); W.append(K(.10 * math.sin(2 * math.pi * t) + .10 * math.sin(t * 9 + th), 1, .22 * math.cos(math.pi * t) + .05 * math.sin(t * 13 + th)) - K(0, 0, 0))
        uc = lambda t: min(1, min(t, 1 - t) / .30)
        ekle(kurdele('ilmek', pp, W, lambda t: en * (.36 + .74 * ease(uc(t))) * gen, m, lambda t: .020 * (1 - ease(uc(t) * .92)) + .0035, lambda t: .10 * math.sin(math.pi * t), tohum=th))
    b = buyuk
    ilmek(1, .92 * b, .95 * b, .10, 1.0, .3, z + .03); ilmek(-1, .92 * b, 1.0 * b, .06, 1.0, 1.7, z + .03)
    ilmek(1, .66 * b, 1.55 * b, -.42, .86, 2.6, z + .07); ilmek(-1, .66 * b, 1.50 * b, -.48, .86, 4.1, z + .07)
    for P, W, th in (kuyruk(L) if kuyruk else []):
        n = 170; pp = smooth_path(P, n); ww = [W(i / (n - 1)) for i in range(n)]
        ekle(kurdele('kuyruk', pp, ww, lambda t: en * (.40 + .60 * ease(t / .28)), m, lambda t: .018 * (1 - ease(t / .34)) + .003, .05, tohum=th, kesik=True))
    n = 60; pp = [L(0, -.105 * math.cos(2 * math.pi * i / n), z + .085 + .092 * math.sin(2 * math.pi * i / n)) for i in range(n + 1)]
    ekle(kurdele('dugum', pp, L(1, 0, .06) - L(0, 0, 0), en * .60, m, .011, -.16, ince=.012, tohum=.9))
    return O

def yazi(t, font, boy, m, yer, par, kalin=.0016, hiza='CENTER', satir=1.15):
    c = bpy.data.curves.new('yazi', 'FONT'); c.body = t; c.font = bpy.data.fonts.load(FONT + font); c.size = boy; c.align_x = hiza; c.align_y = 'CENTER'; c.space_line = satir; c.extrude = kalin; c.resolution_u = 6
    o = bpy.data.objects.new('yazi', c); bpy.context.scene.collection.objects.link(o); c.materials.append(m); o.location = yer; o.parent = par; return o

def cokgen_panel(pts, rs, z, m, ad, par, puf=.012, kalin=.012, katman=8, sik=.06):
    """köşeleri yuvarlatılmış, hafif bombeli kâğıt panel (XY düzleminde)"""
    ring = []; N = len(pts)
    for i in range(N):
        a, b, c = Vector(pts[i - 1]), Vector(pts[i]), Vector(pts[(i + 1) % N]); r = rs[i]; u = (a - b).normalized(); w = (c - b).normalized(); A = b + u * r; C = b + w * r
        for k in range(9): t = k / 8; ring.append(A * (1 - t) ** 2 + b * 2 * t * (1 - t) + C * t * t)
    R = []
    for i in range(len(ring)):
        a, b = ring[i], ring[(i + 1) % len(ring)]; d = max(1, int((b - a).length / sik))
        for k in range(d): R.append(a.lerp(b, k / d))
    cx = sum(q[0] for q in pts) / N; cy = sum(q[1] for q in pts) / N; M = len(R); v = []; f = []
    for l in range(katman + 1):
        t = max(l / katman, .03)
        for q in R: v.append((cx + (q.x - cx) * t, cy + (q.y - cy) * t, z + puf * (1 - t ** 2.2)))
    for l in range(katman):
        for i in range(M): f.append((l * M + i, (l + 1) * M + i, (l + 1) * M + (i + 1) % M, l * M + (i + 1) % M))
    f.append(tuple(range(M))); o = mesh(ad, v, f, m); o.parent = par
    if kalin:
        s = o.modifiers.new('s', 'SOLIDIFY'); s.thickness = kalin; s.offset = 0; b = o.modifiers.new('b', 'BEVEL'); b.width = .003; b.segments = 2; b.limit_method = 'ANGLE'
    return o, v

def muhur_harita(metin, font, boy, n=700, halka_r=.86):
    """mühürdeki kabartma: yazı + ince halka, yükseklik haritası"""
    from PIL import Image, ImageDraw, ImageFont, ImageFilter
    im = Image.new('L', (n, n), 0); d = ImageDraw.Draw(im); f = ImageFont.truetype(FONT + font, int(boy * n)); b = d.textbbox((0, 0), metin, font=f)
    d.text(((n - b[2] - b[0]) / 2, (n - b[3] - b[1]) / 2), metin, font=f, fill=255, stroke_width=int(n * .006), stroke_fill=255)
    r = halka_r * n / 2; d.ellipse((n / 2 - r, n / 2 - r, n / 2 + r, n / 2 + r), outline=255, width=int(n * .014))
    return np.asarray(im.filter(ImageFilter.GaussianBlur(n * .0048))) / 255.0
def muhur(m, par, r=.30, harita=None, tohum=3):
    """dökülmüş mum: düzensiz taşan kenar, basılmış orta, kabarık yazı"""
    v = []; f = []; NA = 260; NR = 110; random.seed(tohum); ph = [random.uniform(0, 6.28) for _ in range(6)]; ic = .76
    for i in range(NR + 1):
        t = i / NR
        for j in range(NA):
            a = 2 * math.pi * j / NA; R0 = r * (1 + .060 * math.sin(2 * a + ph[0]) + .040 * math.sin(3 * a + ph[1]) + .022 * math.sin(7 * a + ph[2])); k = r / .30
            if t < ic: rr = t / ic * r * ic; z = .030 * k
            else:
                u = (t - ic) / (1 - ic); rr = r * ic + (R0 - r * ic) * (1 - (1 - u) ** 1.6); tepe = (.058 + .010 * math.sin(3 * a + ph[3]) + .006 * math.sin(5 * a + ph[4])) * k
                z = .030 * k + (tepe - .030 * k) * ease(u / .30) if u < .30 else tepe * math.sqrt(max(0, 1 - ((u - .30) / .70) ** 2.2))
            x, y = rr * math.cos(a), rr * math.sin(a)
            if harita is not None and t < ic:
                n = harita.shape[0]; z += .024 * k * float(harita[int(min(n - 1, max(0, (1 - (y / (r * ic) + 1) / 2) * (n - 1)))), int(min(n - 1, max(0, (x / (r * ic) + 1) / 2 * (n - 1))))])
            v.append((x, y, z))
    for i in range(NR):
        for j in range(NA): f.append((i * NA + j, (i + 1) * NA + j, (i + 1) * NA + (j + 1) % NA, i * NA + (j + 1) % NA))
    o = mesh('muhur', v, f, m); o.parent = par; return o
def mum_malzeme(ad='mum', renk=(.150, .005, .016)):
    m = mat(ad, renk, .30, Specular_IOR_Level=.55, Coat_Weight=.30, Coat_Roughness=.16, Subsurface_Weight=.10, Subsurface_Scale=.03); bump(m, 9, .10, .02); bump(m, 70, .05, .004); return m
def pirinc(ad='pirinc', renk=(.70, .47, .20), puruz=.27):
    m = mat(ad, renk, puruz, 1.0); bump(m, 40, .05, .006); bump(m, 420, .05, .0015, stretch=(1, .06, 1))
    nt = m.node_tree; p = nt.nodes['Principled BSDF']; g = gurultu(nt, dugum(nt, 'ShaderNodeTexCoord').outputs['Object'], 6, 6, .65)
    r = dugum(nt, 'ShaderNodeMapRange'); r.inputs['To Min'].default_value = puruz - .09; r.inputs['To Max'].default_value = puruz + .20; baglan(nt, g, r.inputs['Value']); baglan(nt, r.outputs[0], p.inputs['Roughness']); return m
