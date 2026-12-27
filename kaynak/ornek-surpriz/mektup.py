"""Mühürlü mektup: pirinç ayakta dik duran zarf. Çevirince arkasında adı yazar; açılınca kapak kalkar, mektup yükselir."""
from ortak3b import *
W, H, KB = 2.60, 1.78, 1.12   # zarf eni, boyu, kapak boyu
DON, AC = 72, 44
def kur(boy, spp):
    s, G = sahne(boy, boy, spp, 1.0, 230); kok = G['kok']
    zk = kagit_malzeme('zarf', (.70, .575, .415), .46); mk = kagit_malzeme('mektup', (.91, .82, .67), .36); mu = mum_malzeme(renk=(.066, .0033, .0105)); pr = pirinc()
    ast = mat('astar', (.085, .0045, .014), .55, Specular_IOR_Level=.35); desen(ast)
    murek = mat('murek', (.060, .004, .012), .42)
    # ayak
    a = kabuk('ayak', 1.42, .56, .28, [(.02, 0, 0), (0, .02, 0), (0, .085, 0), (.006, .100, 0), (.022, .108, 0)], [pr]); a.parent = kok
    for y in (-.075, .085): c = kabuk('cene', 1.16, .06, .03, [(.004, .10, 0), (0, .11, 0), (0, .235, 0), (.006, .248, 0), (.016, .252, 0)], [pr]); c.location = (0, y, 0); c.parent = kok
    z = bpy.data.objects.new('zarf', None); s.collection.objects.link(z); z.parent = kok; z.location = (0, .012, .118 + H / 2); z.rotation_euler = (math.radians(90 - 2), 0, 0); G['z'] = z
    hw, hh = W / 2, H / 2
    ar, _ = cokgen_panel([(-hw, -hh), (hw, -hh), (hw, hh), (-hw, hh)], [.035] * 4, -.040, zk, 'arka', z, puf=-.010, kalin=.012)
    li, _ = cokgen_panel([(-hw + .05, -hh + .05), (hw - .05, -hh + .05), (hw - .05, hh - .02), (-hw + .05, hh - .02)], [.03] * 4, -.031, ast, 'astarp', z, puf=0, kalin=0); uvxy(li)
    # iki yan kanat, üstüne alt kanat; kenarlar kıvrık
    cokgen_panel([(-hw, -hh), (.06, -.03), (-hw, hh)][::1], [.03, .16, .03], .012, zk, 'sol', z, puf=.008)
    cokgen_panel([(hw, hh), (-.06, -.03), (hw, -hh)], [.03, .16, .03], .012, zk, 'sag', z, puf=.008)
    cokgen_panel([(-hw, -hh), (hw, -hh), (0, .17)], [.03, .03, .20], .030, zk, 'alt', z, puf=.014)
    # kapak: üst kenardan menteşeli
    men = bpy.data.objects.new('mentese', None); s.collection.objects.link(men); men.parent = z; men.location = (0, hh - .006, 0); G['kap'] = []; G['men'] = men
    for ins, mm, of, kal in ((0, zk, 0, .012), (.075, ast, -.0085, 0)):
        o, v = cokgen_panel([(-hw + ins * 1.2, -ins * .30), (0, -KB + ins * 1.35), (hw - ins * 1.2, -ins * .30)], [.03, .20, .03], 0, mm, 'kapak', men, puf=0, kalin=kal, katman=16, sik=.05)
        if not kal: uvxy(o)
        G['kap'].append((o, [Vector(q) for q in v], of))
    m = muhur(mu, men, .27, muhur_harita('V', 'instrument-serif-400.ttf', .78)); G['muhur'] = m
    # arka yüz: ad ve pul
    arka = bpy.data.objects.new('adres', None); s.collection.objects.link(arka); arka.parent = z; arka.location = (0, 0, -.057); arka.rotation_euler = (0, math.pi, 0)
    yazi('Ece', 'imperial-script-400.ttf', .92, murek, (-.05, -.06, .002), arka, .0004)
    yazi('yeni yaşın için', 'caveat-500.ttf', .17, murek, (.02, -.52, .002), arka, .0004)
    pul(arka, (hw - .33, hh - .38, .002), kagit_malzeme('pulk', (.84, .78, .67), .2), mat('pulb', (.115, .007, .020), .5), pirinc('pulv', (.70, .46, .19), .3))
    # mektup kâğıdı
    kg = bpy.data.objects.new('kagit', None); s.collection.objects.link(kg); kg.parent = z; G['kg'] = kg; kw, kh = W - .22, H - .14; G['kh'] = kh
    v = []; f = []; nx, ny = 24, 60
    for j in range(ny + 1):
        for i in range(nx + 1):
            y = (j / ny - .5) * kh; kat = .010 * math.exp(-((y - .0) / .02) ** 2); v.append(((i / nx - .5) * kw, y, kat + .006 * math.sin(i / nx * math.pi)))
    for j in range(ny):
        for i in range(nx): a = j * (nx + 1) + i; f.append((a, a + 1, a + nx + 2, a + nx + 1))
    o = mesh('kagitm', v, f, mk); o.parent = kg; sd = o.modifiers.new('s', 'SOLIDIFY'); sd.thickness = .007; sd.offset = -1; G['km'] = o; G['kv'] = [Vector(q) for q in v]
    yazi('Sevgili Ece,', 'imperial-script-400.ttf', .32, murek, (-.95, .635, .0085), kg, .0004, 'LEFT')
    yazi('Bu satırları yazarken ilk tanıştığımız\ngünü düşündüm. İyi ki varsın.\nYeni yaşın, bugüne kadarki en güzel\nsayfan olsun.', 'caveat-500.ttf', .150, murek, (-.95, .165, .0085), kg, .0004, 'LEFT', 1.18)
    G['A0'] = math.radians(-14); return s, G
def desen(m, altin=(.62, .40, .16)):
    """astara altın yapraklı dal baskısı (pat.png: kendi çizimimiz)"""
    nt = m.node_tree; p = nt.nodes['Principled BSDF']; tc = dugum(nt, 'ShaderNodeTexCoord'); mp = dugum(nt, 'ShaderNodeMapping'); mp.inputs['Scale'].default_value = (1 / .62, 1 / .80, 1)
    im = dugum(nt, 'ShaderNodeTexImage'); im.image = bpy.data.images.load(YER + 'pat.png'); im.image.colorspace_settings.name = 'Non-Color'; baglan(nt, tc.outputs['UV'], mp.inputs[0]); baglan(nt, mp.outputs[0], im.inputs[0])
    c = p.inputs['Base Color'].default_value[:3]; baglan(nt, rampa(nt, im.outputs[0], (.0, tuple(c)), (1, altin)), p.inputs['Base Color'])
    baglan(nt, rampa(nt, im.outputs[0], (0, (0, 0, 0)), (1, (.85,) * 3)), p.inputs['Metallic']); baglan(nt, rampa(nt, im.outputs[0], (0, (.58,) * 3), (1, (.32,) * 3)), p.inputs['Roughness'])
def uvxy(o):
    uv = o.data.uv_layers.new(name='uv')
    for l in o.data.loops: v = o.data.vertices[l.vertex_index].co; uv.data[l.index].uv = (v.x, v.y)
def pul(par, yer, k, b, al):
    """tırtıklı pul: kâğıt, bordo zemin, altın yıldızlı V"""
    w, h, r = .40, .50, .017; P = []
    def kenar(x0, y0, x1, y1, n):
        for i in range(n):
            for q in range(6):
                t = (i + q / 6) / n; d = -r * abs(math.sin(math.pi * q / 6)); nx, ny = (y1 - y0), -(x1 - x0); L = math.hypot(nx, ny); P.append((x0 + (x1 - x0) * t + nx / L * d, y0 + (y1 - y0) * t + ny / L * d, 0))
    kenar(-w / 2, -h / 2, w / 2, -h / 2, 10); kenar(w / 2, -h / 2, w / 2, h / 2, 12); kenar(w / 2, h / 2, -w / 2, h / 2, 10); kenar(-w / 2, h / 2, -w / 2, -h / 2, 12)
    o = mesh('pul', P, [tuple(range(len(P)))], k); o.parent = par; o.location = yer; sd = o.modifiers.new('s', 'SOLIDIFY'); sd.thickness = .004; sd.offset = 1
    q = box('pulz', w - .085, h - .085, .001, b, (yer[0], yer[1], yer[2] + .0052), 0); q.parent = par
    yazi('V', 'instrument-serif-400.ttf', .34, al, (yer[0], yer[1] - .015, yer[2] + .006), par, .0008)
def kapak_ac(G, a):
    """0 kapalı, 1 tam açık; kâğıt açılırken esner"""
    th = a * math.pi * 1.035; G['men'].location.z = -.036 * a; b = .50 * math.sin(a * math.pi)
    def yer(y):
        yy = zz = 0; n = 14
        for k in range(n): q = (k + .5) / n * y / KB; g = th - b * q * 1.35; yy -= math.cos(g) * y / n; zz += math.sin(g) * y / n
        g = th - b * y / KB * 1.35; return yy, zz, g
    for o, v, of in G['kap']:
        on = {}
        for i, p in enumerate(v):
            y = round(-p.y, 4)
            if y not in on: on[y] = yer(y)
            yy, zz, g = on[y]; n = Vector((0, math.sin(g), math.cos(g))); o.data.vertices[i].co = Vector((p.x, yy, zz + .050 * (1 - a) * min(1, .35 + y))) + n * of
        o.data.update()
    yy, zz, g = yer(KB - .16); n = Vector((0, math.sin(g), math.cos(g))); m = G['muhur']; m.location = Vector((0, yy, zz + .052 * (1 - a))) + n * .006; m.rotation_euler = (-g, 0, math.radians(7))
def poz(G, f):
    if f < DON: G['kok'].rotation_euler = (0, 0, G['A0'] + 2 * math.pi * f / DON); u = 0
    else: u = (f - DON + 1) / AC; G['kok'].rotation_euler = (0, 0, G['A0'] * (1 - .55 * ease(u / .7)))
    kapak_ac(G, ease(u / .44) if u else 0)
    k = eo((u - .36) / .60) if u > .36 else 0; kh = G['kh']; yuk = .93 * k
    G['kg'].location = (0, -.05 + yuk, -.006)
    # yükselen kısım öne doğru hafifçe kıvrılır
    for i, q in enumerate(G['kv']): t = max(0, (q.y + kh / 2 - (kh - yuk)) / kh) if yuk else 0; G['km'].data.vertices[i].co = q
    c = ease(u / .8); bak(G, Vector((0, -9.6, 2.75)).lerp(Vector((0, -10.4, 3.0)), c), Vector((0, 0, 1.0)).lerp(Vector((0, 0, 1.52)), c), 84 - 12 * c)
if __name__ == '__main__':
    import time
    if sys.argv[1] == 'test':
        s, G = kur(int(sys.argv[2]), int(sys.argv[3]))
        for f in map(int, sys.argv[4:]): t = time.time(); poz(G, f); render(f'/tmp/iz/mektup{f:03d}.png'); print('SURE', f, round(time.time() - t, 1))
    else:
        s, G = kur(int(sys.argv[2]), int(sys.argv[3])); s.cycles.adaptive_threshold = .035; O = sys.argv[4]; os.makedirs(O, exist_ok=True)
        for f in range(int(sys.argv[5]), int(sys.argv[6])):
            if not os.path.exists(f'{O}/k{f:03d}.png'): poz(G, f); render(f'{O}/k{f:03d}.png')
