"""Kadife kutu. Kullanım: python kutu.py test 640 32 kare [kare...] | is BOY ORNEK KLASOR ilk son"""
from ortak3b import *
W, H, KH, T = 2.05, 1.42, .50, .055
DON, AC = 72, 44           # çevirme kareleri, açılma kareleri
def kur(boy, spp):
    s, G = sahne(boy, boy, spp); kok = G['kok']
    kad = kadife('kadife', (.115, .0045, .017)); ic = saten_malzeme('astar', (.62, .44, .27), .42); st = saten_malzeme('kurdele', (.74, .55, .33), .30)
    ast = mat('astarduz', (.50, .33, .20), .45, .1, Sheen_Weight=.3); bump(ast, 30, .12, .01); bump(ast, 300, .08, .002)
    r = .075
    g = kabuk('govde', W, W, r, [(.035, 0, 0), (.010, .010, 0), (0, .035, 0), (0, .4, 0), (0, .8, 0), (0, H - .022, 0), (.006, H - .006, 0), (.018, H, 0), (T - .014, H, 0), (T - .004, H - .005, 0), (T, H - .02, 1), (T, .5, 1), (T, .10, 1), (T + .02, .08, 1)], [kad, ast]); g.parent = kok
    kp = bpy.data.objects.new('kapak', None); s.collection.objects.link(kp); kp.parent = kok; G['kapak'] = kp; LW = W + .085
    k = kabuk('kapakm', LW, LW, r + .02, [(T + .02, KH - T, 1), (T, KH - T - .02, 1), (T, .02, 1), (T - .004, .005, 0), (T - .014, 0, 0), (.018, 0, 0), (.005, .006, 0), (0, .022, 0), (0, .25, 0), (0, KH - .045, 0), (.006, KH - .020, 0), (.022, KH - .005, 0), (.05, KH, 0)], [kad, ast]); k.parent = kp
    # kurdele bantları: gövde ve kapak ayrı, kapak onlarla kalkar
    en = .34; e = W / 2 + .006; q = LW / 2 + .006
    for ax in (0, 1):
        X = (lambda a, z: Vector((a, 0, z))) if ax == 0 else (lambda a, z: Vector((0, a, z)))
        yon = (0, 1, 0) if ax == 0 else (1, 0, 0)
        for sg in (-1, 1):
            pp = smooth_path([X(sg * (e - .03), .002), X(sg * e, .03), X(sg * e, .4), X(sg * e, .8), X(sg * e, H - .02), X(sg * (e - .02), H + .006), X(sg * (e - .06), H + .002)], 60)
            o = kurdele('bant', pp, yon, en, st, .0015, .012, tohum=sg + ax); o.parent = kok
        h = .004 + ax * .010
        pp = smooth_path([X(-q + .04, .012), X(-q, .02), X(-q, .15), X(-q, KH - .10), X(-q, KH - .045), X(-q + .02, KH - .008), X(-q + .055, KH + h), X(-.5, KH + h + .004), X(0, KH + h + .012), X(.5, KH + h + .004), X(q - .055, KH + h), X(q - .02, KH - .008), X(q, KH - .045), X(q, KH - .10), X(q, .15), X(q, .02), X(q - .04, .012)], 150)
        o = kurdele('kbant', pp, yon, en, st, .0015, .010, tohum=2 + ax); o.parent = kp
    def kuyruk(L):
        y = LW / 2; z = KH + .03
        # köşeye doğru uzanıp kenardan sarkan iki uç (yerel düzlem kutu köşegenine göre dönük)
        P1 = [L(0, -.02, z + .06), L(.22, -.30, z + .10), L(.42, -.62, z + .035), L(.60, -.88, z + .045), L(.72, -1.10, z - .03), L(.78, -1.19, z - .20), L(.76, -1.16, z - .42), L(.80, -1.22, z - .66)]
        P2 = [L(0, -.02, z + .06), L(-.24, -.26, z + .11), L(-.46, -.56, z + .03), L(-.58, -.84, z + .05), L(-.64, -1.06, z - .02), L(-.70, -1.17, z - .18), L(-.67, -1.13, z - .38), L(-.74, -1.18, z - .54)]
        w1 = lambda t: L(.86, .50, .16 * math.sin(t * 9)) - L(0, 0, 0); w2 = lambda t: L(.86, -.50, .16 * math.sin(t * 8 + 1)) - L(0, 0, 0)
        return [(P1, w1, .6), (P2, w2, 2.2)]
    fiyonk(st, kp, KH + .02, en=.37, buyuk=1.02, aci=math.radians(31), kuyruk=kuyruk)
    # içi: buruşuk ipek kâğıt, üstünde küçük kart
    ipek = mat('ipek', (.86, .76, .62), .55, Subsurface_Weight=.25, Subsurface_Scale=.05, Specular_IOR_Level=.3, Sheen_Weight=.2); bump(ipek, 90, .10, .003)
    ip = bpy.data.objects.new('ic', None); s.collection.objects.link(ip); ip.parent = kok; G['ic'] = ip
    for kat in range(3):
        v = []; f = []; n = 120; S = W / 2 - T - .012
        for i in range(n + 1):
            for j in range(n + 1):
                x, y = (i / n * 2 - 1), (j / n * 2 - 1); r_ = max(abs(x), abs(y)); P = Vector((x * 1.7 + kat * 7, y * 1.7, kat * 3.1))
                kir = 1 - abs(noise.noise(P * 1.5)) * 2; kir2 = 1 - abs(noise.noise(P * 3.6)) * 2
                z = H - .52 + .16 * kir + .06 * kir2 + .30 * max(0, r_ - .52) ** 1.1 * (1.2 + .8 * noise.noise(P * 1.1)) - kat * .035
                v.append((x * S * (1 - .06 * abs(noise.noise(P * 2.1))), y * S * (1 - .06 * abs(noise.noise(P * 2.3))), min(z, H + .10)))
        for i in range(n):
            for j in range(n): a = i * (n + 1) + j; f.append((a, a + n + 1, a + n + 2, a + 1))
        o = mesh('ipek', v, f, ipek); o.parent = ip; o.rotation_euler = (0, 0, kat * math.pi / 2)
    kart = bpy.data.objects.new('kart', None); s.collection.objects.link(kart); kart.parent = kok; G['kart'] = kart
    kg = kagit_malzeme('kart', (.84, .77, .65)); alt = pirinc('varak', (.72, .48, .20), .24)
    c = kabuk('kartg', 1.22, .84, .03, [(.003, 0, 0), (0, .004, 0), (0, .016, 0), (.003, .020, 0)], [kg]); c.parent = kart
    for a in (.055,):
        for (x, y, wx, wy) in ((0, .42 - a, 1.22 - 2 * a, .006), (0, -.42 + a, 1.22 - 2 * a, .006), (.61 - a, 0, .006, .84 - 2 * a), (-.61 + a, 0, .006, .84 - 2 * a)): b = box('cizgi', wx, wy, .003, alt, (x, y, .0205), 0); b.parent = kart
    yazi('İyi ki doğdun', 'imperial-script-400.ttf', .27, alt, (0, .03, .0205), kart)
    pl = point((0, 0, H - .1), 0, (1, .66, .34), .25); pl.parent = kok; G['iciri'] = pl
    G['A0'] = math.radians(-31)
    return s, G
def poz(G, f):
    """0..DON-1 çevirme, DON..DON+AC-1 açılma"""
    kp, kart = G['kapak'], G['kart']; kz = H - KH + .055
    if f < DON:
        G['kok'].rotation_euler = (0, 0, G['A0'] + 2 * math.pi * f / DON); u = 0
    else:
        G['kok'].rotation_euler = (0, 0, G['A0']); u = (f - DON + 1) / AC
    # kapak: önce hafif direnir, yükselir, sağ yana devrilip kutuya yaslanır
    a = ease(u / .34); b = ease((u - .26) / .50); ca, sa = math.cos(-G['A0']), math.sin(-G['A0'])
    def Y(x, y, z): return Vector((x * ca - y * sa, x * sa + y * ca, z))   # ekrana göre konum -> kutu yerel
    bas = Vector((0, 0, kz)); ust = Vector((0, 0, kz + .95)); 
    son = Vector((W / 2 + .60, 0, .985))
    p = bas.lerp(ust, a); arc = Vector((0, 0, .42 * math.sin(math.pi * b))); p = p.lerp(son, b) + (arc if u > 0 else Vector((0, 0, 0)))
    otur = .035 * math.sin(max(0, min(1, (u - .76) / .14)) * math.pi)
    kp.location = p + Vector((otur, 0, 0)); kp.rotation_euler = (0, math.radians(68) * b + .5 * otur, 0)
    k = ease((u - .34) / .52); kart.location = Vector((0, 0, H - .62)).lerp(Y(0, -.05, H + .36), k); kart.rotation_euler = (math.radians(6 + 38 * k), 0, -G['A0'])
    kart.location.z += .02
    G['iciri'].data.energy = 34 * ease((u - .06) / .4)
    c = ease((u - .02) / .86); y0, y1 = Vector((0, -9.4, 3.7)), Vector((.62, -8.6, 5.35)); h0, h1 = Vector((0, 0, .98)), Vector((.56, 0, .98))
    bak(G, y0.lerp(y1, c), h0.lerp(h1, c), 82 - 13 * c)
if __name__ == '__main__':
    import time
    if sys.argv[1] == 'test':
        s, G = kur(int(sys.argv[2]), int(sys.argv[3]))
        for f in map(int, sys.argv[4:]): t = time.time(); poz(G, f); render(f'/tmp/iz/kutu{f:03d}.png'); print('SURE', f, round(time.time() - t, 1))
    else:
        s, G = kur(int(sys.argv[2]), int(sys.argv[3])); s.cycles.adaptive_threshold = .035; O = sys.argv[4]; os.makedirs(O, exist_ok=True)
        for f in range(int(sys.argv[5]), int(sys.argv[6])):
            if not os.path.exists(f'{O}/k{f:03d}.png'): poz(G, f); render(f'{O}/k{f:03d}.png')
