"""Anı kutusu: ceviz sandık, pirinç köşeler ve kilit. Kapak geriye açılır, içinden fotoğraflar yükselir."""
from ortak3b import *
W, D, H, KH, T = 2.34, 1.62, .86, .34, .075
DON, AC = 72, 44
FOTO = os.path.join(YER, '..', '..', 'ornek', 'img')
def ceviz(ad, yan=False):
    m = mat(ad, (.09, .035, .016), .38, Specular_IOR_Level=.45, Coat_Weight=.35, Coat_Roughness=.22); nt = m.node_tree; p = nt.nodes['Principled BSDF']
    tc = dugum(nt, 'ShaderNodeTexCoord').outputs['Object']; mp = dugum(nt, 'ShaderNodeMapping'); mp.inputs['Scale'].default_value = (3.4, .62, 3.4) if yan else (.62, 3.4, 3.4); baglan(nt, tc, mp.inputs[0])
    # yıllık halkalar: bükülmüş dalga; üstünde ince gözenek
    b = gurultu(nt, mp.outputs[0], 1.15, 9, .58, .9)
    k = dugum(nt, 'ShaderNodeMath', operation='MULTIPLY'); k.inputs[1].default_value = 17; baglan(nt, b, k.inputs[0]); sn = dugum(nt, 'ShaderNodeMath', operation='SINE'); baglan(nt, k.outputs[0], sn.inputs[0])
    mp2 = dugum(nt, 'ShaderNodeMapping'); mp2.inputs['Scale'].default_value = (74, 3.2, 74) if yan else (3.2, 74, 74); baglan(nt, tc, mp2.inputs[0]); g = gurultu(nt, mp2.outputs[0], 1.6, 10, .78)
    t = dugum(nt, 'ShaderNodeMath', operation='MULTIPLY_ADD'); baglan(nt, sn.outputs[0], t.inputs[0]); t.inputs[1].default_value = .20; t2 = dugum(nt, 'ShaderNodeMath', operation='MULTIPLY_ADD'); baglan(nt, g, t2.inputs[0]); t2.inputs[1].default_value = 1.25; t2.inputs[2].default_value = -.13; baglan(nt, t2.outputs[0], t.inputs[2])
    baglan(nt, rampa(nt, t.outputs[0], (.22, (.020, .0072, .0035)), (.44, (.066, .024, .0105)), (.62, (.135, .054, .0235)), (.82, (.215, .098, .046))), p.inputs['Base Color'])
    bb = dugum(nt, 'ShaderNodeBump'); bb.inputs['Strength'].default_value = .34; bb.inputs['Distance'].default_value = .004; baglan(nt, g, bb.inputs['Height']); baglan(nt, bb.outputs[0], p.inputs['Normal'])
    baglan(nt, rampa(nt, g, (.3, (.50,) * 3), (.7, (.33,) * 3)), p.inputs['Roughness']); return m
def damar(o, no, yan):
    """yan yüzlerde damar derinlik boyunca aksın"""
    o.data.materials.append(yan); k = len(o.data.materials) - 1
    for q in o.data.polygons:
        if q.material_index == no and abs(q.normal.x) > .72: q.material_index = k
def resim(ad, yol):
    m = mat(ad, (1, 1, 1), .26, Specular_IOR_Level=.45, Coat_Weight=.3, Coat_Roughness=.08); nt = m.node_tree; p = nt.nodes['Principled BSDF']
    im = dugum(nt, 'ShaderNodeTexImage'); im.image = bpy.data.images.load(yol); uv = dugum(nt, 'ShaderNodeTexCoord'); baglan(nt, uv.outputs['UV'], im.inputs[0]); baglan(nt, im.outputs[0], p.inputs['Base Color']); return m
def polaroid(i, k, par, w=.80):
    h = w * 1.20; o = bpy.data.objects.new('pol', None); bpy.context.scene.collection.objects.link(o); o.parent = par
    # hafif kavisli kâğıt
    def yaprak(ad, x0, x1, y0, y1, z, m, uv=False):
        n = 14; v = []; f = []
        for a in range(n + 1):
            for b in range(n + 1): x = x0 + (x1 - x0) * a / n; y = y0 + (y1 - y0) * b / n; v.append((x, y, z + .10 * (x * x) + .05 * y * y))
        for a in range(n):
            for b in range(n): q = a * (n + 1) + b; f.append((q, q + n + 1, q + n + 2, q + 1))
        q = mesh(ad, v, f, m); q.parent = o
        if uv:
            u = q.data.uv_layers.new(name='uv')
            for l in q.data.loops: a, b = divmod(l.vertex_index, n + 1); u.data[l.index].uv = (a / n, b / n)
        return q
    c = yaprak('polk', -w / 2, w / 2, 0, h, 0, k); s = c.modifiers.new('s', 'SOLIDIFY'); s.thickness = .010; s.offset = -1
    e = w * .065; yaprak('polr', -w / 2 + e, w / 2 - e, h - e - (w - 2 * e), h - e, .0022, resim(f'r{i}', os.path.abspath(f'{FOTO}/ani-{i}.webp')), True); return o
def kur(boy, spp):
    s, G = sahne(boy, boy, spp, 1.18, 90); kok = G['kok']; cv = ceviz('ceviz'); cy = ceviz('cevizyan', True); pr = pirinc('pirinc', (.62, .42, .185), .30); kd = kadife('ickadife', (.085, .004, .014), guc=.8); koyu = mat('koyu', (.012, .006, .004), .6)
    r = .035
    g = kabuk('govde', W, D, r, [(.05, 0, 0), (.008, .012, 0), (0, .03, 0), (0, .3, 0), (0, H - .02, 0), (.006, H - .006, 0), (.018, H, 0), (T - .012, H, 0), (T - .003, H - .006, 0), (T, H - .02, 1), (T, .12, 1), (T + .02, .10, 1)], [cv, kd]); g.parent = kok; damar(g, 0, cy)
    sk = kabuk('supurgelik', W + .07, D + .07, r + .02, [(.05, 0, 0), (.004, .004, 0), (0, .012, 0), (0, .075, 0), (.012, .098, 0), (.034, .108, 0), (.04, .11, 0)], [cv]); sk.parent = kok; damar(sk, 0, cy)
    men = bpy.data.objects.new('mentese', None); s.collection.objects.link(men); men.parent = kok; men.location = (0, D / 2, H + .004); G['men'] = men
    kp = bpy.data.objects.new('kapak', None); s.collection.objects.link(kp); kp.parent = men; kp.location = (0, -D / 2, 0)
    k = kabuk('kapakm', W, D, r, [(T + .03, KH - T, 1), (T, KH - T - .02, 1), (T, .02, 1), (T - .003, .006, 0), (T - .012, 0, 0), (.018, 0, 0), (.006, .006, 0), (0, .02, 0), (0, KH - .10, 0), (.006, KH - .065, 0), (.024, KH - .032, 0), (.055, KH - .010, 0), (.10, KH, 0)], [cv, kd]); k.parent = kp; damar(k, 0, cy)
    kn = kabuk('kapakkenar', W + .05, D + .05, r + .015, [(.03, .002, 0), (.004, .002, 0), (0, .010, 0), (0, .060, 0), (.012, .075, 0), (.028, .080, 0)], [cv]); kn.parent = kp; damar(kn, 0, cy)
    bm = __import__('bmesh').new(); bm.from_mesh(kn.data); bm.faces.ensure_lookup_table(); __import__('bmesh').ops.delete(bm, geom=[bm.faces[-1], bm.faces[-2]], context='FACES'); bm.to_mesh(kn.data)
    # pirinç köşeler
    def kose(par, sx, sy, z, ust):
        L = .27; t = .010; w2, d2 = (W + (.05 if False else 0)) / 2, D / 2
        for ax in (0, 1):
            pts = [(0, 0), (L, 0), (L * .72, L * .16), (L * .34, L * .34), (L * .16, L * .72), (0, L)]
            v = []; f = []; n = len(pts)
            for q in (0, 1):
                for a, b in pts:
                    zz = z - b if ust else z + b
                    if ax == 0: v.append((sx * (w2 - a), sy * (d2 + q * t), zz))
                    else: v.append((sx * (w2 + q * t), sy * (d2 - a), zz))
            f = [tuple(range(n)), tuple(range(n, 2 * n))[::-1]] + [(i, n + i, n + (i + 1) % n, (i + 1) % n) for i in range(n)]
            o = mesh('kose', v, f, pr, smooth=False); o.parent = par; bv = o.modifiers.new('b', 'BEVEL'); bv.width = .004; bv.segments = 2; bv.limit_method = 'ANGLE'
            for a, b in ((.05, .05), (.17, .035), (.035, .17)):
                zz = z - b if ust else z + b; loc = (sx * (w2 - a), sy * (d2 + t), zz) if ax == 0 else (sx * (w2 + t), sy * (d2 - a), zz)
                q = lathe('percin', [(.0005, .010), (.008, .008), (.014, .003), (.015, 0)], pr, 20, loc); q.rotation_euler = (math.radians(-90 * sy), 0, 0) if ax == 0 else (0, math.radians(90 * sx), 0); q.parent = par
    for sx in (-1, 1):
        for sy in (-1, 1): kose(kok, sx, sy, .112, False); kose(kp, sx, sy, KH - .055, True)
    # kilit ve isim levhası
    lv = bpy.data.objects.new('levha', None); s.collection.objects.link(lv); lv.parent = kok; lv.location = (0, -D / 2 - .001, .40); lv.rotation_euler = (math.radians(90), 0, 0)
    a = kabuk('levham', .98, .24, .05, [(.004, 0, 0), (0, .003, 0), (0, .010, 0), (.004, .014, 0)], [pr]); a.parent = lv
    b = kabuk('levhac', .92, .18, .035, [(0, .0135, 0), (0, .0142, 0)], [mat('levhaic', (.030, .012, .006), .5)]); b.parent = lv
    yazi('Anılarımız', 'eb-garamond-500.ttf', .150, mat('levhay', (.80, .58, .28), .42, .35), (0, -.004, .0150), lv, .002)
    for x in (-.455, .455): q = lathe('percin', [(.0005, .008), (.007, .006), (.011, 0)], pr, 18, (x, 0, .014)); q.parent = lv
    kl = bpy.data.objects.new('kilit', None); s.collection.objects.link(kl); kl.parent = kok; kl.location = (0, -D / 2 - .001, H - .12); kl.rotation_euler = (math.radians(90), 0, 0)
    a = kabuk('kilitm', .26, .20, .05, [(.004, 0, 0), (0, .004, 0), (0, .020, 0), (.008, .028, 0)], [pr]); a.parent = kl
    q = lathe('delik', [(0, .0290), (.017, .0290)], koyu, 24, (0, .012, 0)); q.parent = kl; q = box('delik2', .013, .060, .001, koyu, (0, -.018, .0288), 0); q.parent = kl
    dil = bpy.data.objects.new('dil', None); s.collection.objects.link(dil); dil.parent = kp; dil.location = (0, -D / 2 - .027, .10); dil.rotation_euler = (math.radians(90), 0, 0)
    a = kabuk('dilm', .15, .30, .06, [(.004, 0, 0), (0, .004, 0), (0, .014, 0), (.006, .020, 0)], [pr]); a.location = (0, -.045, 0); a.parent = dil
    for x in (-.62, .62): q = lathe('mil', [(0, -.16), (.028, -.16), (.030, -.15), (.030, .15), (.028, .16), (0, .16)], pr, 28, (x, D / 2 + .020, H + .006)); q.rotation_euler = (0, math.radians(90), 0); q.parent = kok
    # içi: kurdeleyle bağlı mektuplar, zeytin dalı, fotoğraflar
    ic = bpy.data.objects.new('ici', None); s.collection.objects.link(ic); ic.parent = kok; zr = kagit_malzeme('eski', (.72, .57, .38), .4); st = saten_malzeme('ip', (.30, .018, .040), .34); random.seed(5)
    for i in range(6): q = box('mek', .92, .62, .040, zr, (-.50 + random.uniform(-.02, .02), -.30 + random.uniform(-.015, .015), .42 + i * .044), .006); q.rotation_euler = (0, 0, random.uniform(-.05, .05)); q.parent = ic
    for ax in (0, 1):
        zt = .42 + 6 * .044 - .015; e = (.475, .325)[ax]; X = (lambda a, z: Vector((-.50 + a, -.30, z))) if ax == 0 else (lambda a, z: Vector((-.50, -.30 + a, z)))
        q = kurdele('bag', smooth_path([X(-e, .40), X(-e, zt - .03), X(-e + .02, zt + .004), X(0, zt + .010 + ax * .006), X(e - .02, zt + .004), X(e, zt - .03), X(e, .40)], 60), (0, 1, 0) if ax == 0 else (1, 0, 0), .075, st, 0, 0, .004, 10); q.parent = ic
    fz = [o for o in fiyonk(st, ic, 0, en=.085, buyuk=.24, aci=.3)]
    for o in fz: o.location = (-.50, -.30, .42 + 6 * .044 - .005)
    kg = kagit_malzeme('pol', (.88, .83, .74), .12, .55); G['pol'] = [(polaroid(i, kg, kok), i) for i in (3, 1, 4, 2)]
    pl = point((0, -.1, H - .05), 0, (1, .66, .36), .22); pl.parent = kok; G['iciri'] = pl; G['A0'] = math.radians(-27); return s, G
# fotoğrafların kutudaki ve açık haldeki yeri: x, y, z, öne yatma, yana dönme
KAPALI = [(-.10, .50, .16, 84, 0), (.20, .43, .15, 84, 0), (.44, .36, .14, 84, 0), (.52, .28, .14, 84, 0)]
ACIK = [(-.62, .50, .62, 82, 13), (-.18, .40, .84, 80, 4), (.30, .30, .80, 78, -6), (.70, .20, .50, 76, -15)]
def poz(G, f):
    if f < DON: G['kok'].rotation_euler = (0, 0, G['A0'] + 2 * math.pi * f / DON); u = 0
    else: u = (f - DON + 1) / AC; G['kok'].rotation_euler = (0, 0, G['A0'] * (1 - .25 * ease(u)))
    a = ease(u / .50); a += .035 * math.sin(max(0, min(1, (u - .46) / .20)) * math.pi) * (1 if u else 0); G['men'].rotation_euler = (-math.radians(104) * a, 0, 0)
    for n, (o, i) in enumerate(G['pol']):
        k = eo((u - .36 - .055 * n) / .42) if u > .36 else 0; A, B = KAPALI[n], ACIK[n]; q = [x + (y - x) * k for x, y in zip(A, B)]
        o.location = q[:3]; o.rotation_euler = (math.radians(q[3]), math.radians(-q[4] * 1.0), 0)
    G['iciri'].data.energy = 22 * ease((u - .05) / .4); c = ease(u / .85)
    bak(G, Vector((0, -9.4, 3.9)).lerp(Vector((0, -9.8, 4.5)), c), Vector((0, 0, .52)).lerp(Vector((0, 0, .98)), c), 84 - 11 * c)
if __name__ == '__main__':
    import time
    if sys.argv[1] == 'test':
        s, G = kur(int(sys.argv[2]), int(sys.argv[3]))
        for f in map(int, sys.argv[4:]): t = time.time(); poz(G, f); render(f'/tmp/iz/ani{f:03d}.png'); print('SURE', f, round(time.time() - t, 1))
    else:
        s, G = kur(int(sys.argv[2]), int(sys.argv[3])); s.cycles.adaptive_threshold = .035; O = sys.argv[4]; os.makedirs(O, exist_ok=True)
        for f in range(int(sys.argv[5]), int(sys.argv[6])):
            if not os.path.exists(f'{O}/k{f:03d}.png'): poz(G, f); render(f'{O}/k{f:03d}.png')
