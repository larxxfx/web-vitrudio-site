"""Kampüsün binaları. Her fonksiyon tek bir Orgu döndürür; ön cephe -y yönüne bakar."""
import math, random
from orgu import Orgu, V, PI, TAU

SILME = [(0, 0), (.12, .1), (.12, .3), (.3, .42), (.3, .62), (.62, .8), (.62, 1.02), (.7, 1.1), (0, 1.25)]


def cam(R): return R.choices(("cam_isikli0", "cam_isikli1", "cam_isikli2", "cam_los", "cam_koyu"), (.12, .16, .16, .3, .26))[0]


def cephe(o, w, kat, R, bay=3.4, alt=1.2, kapi=False, orta=None):
    """Bir yüz: kat = [(yükseklik, pencere en, boy, denizlik, kemer)]. Ortalı x, y=0 düzlemi."""
    n = max(1, round(w / bay)); b = w / n; z = alt
    for ki, (h, pw, ph, dz, km) in enumerate(kat):
        for i in range(n):
            with o.it(-w / 2 + b * (i + .5), 0, z):
                if kapi and ki == 0 and i == n // 2: o.pencere(b, h, min(b - .7, 2), h - 1.0, 0, km, .5, "cam_isikli1", kayit=2)
                else: o.pencere(b, h, min(pw, b - .8), ph, dz, km, .38, cam(R))
        z += h
        if ki < len(kat) - 1: o.kutu(-w / 2, w / 2, -.2, 0, z - .22, z + .1, "tas_acik", alt=True)
    for i in range(n + 1):                                                     # köşe ve aralık payeleri
        x = max(-w / 2 + .3, min(w / 2 - .3, -w / 2 + b * i))
        if orta and i % orta == 0 and i not in (0, n): o.kutu(x - .32, x + .32, -.14, 0, alt, z, "tas_acik")
    return z


def bina(ad, L, D, kat, tohum=1, bay=3.4, cati="kirma", cy=3.2, alinlik=0, merdiven=0, parapet=True, orta=None, isiklik=0, arka=True, o=None):
    o = o or Orgu(ad); R = random.Random(tohum); alt = 1.2
    o.kutu(-L / 2 - .25, L / 2 + .25, -D / 2 - .25, D / 2 + .25, -.4, alt, "tas_alt")
    for w, x, y, a in ((L, 0, -D / 2, 0), (D, L / 2, 0, 90), (L, 0, D / 2, 180), (D, -L / 2, 0, -90)):
        if a == 180 and not arka: continue
        with o.it(x, y, 0, a): z = cephe(o, w, kat, R, bay, alt, kapi=(a == 0 and merdiven > 0), orta=orta)
    o.kose(L, D, alt, z); o.disler(L, D, z + .54, c=.36); o.cerceve(L, D, [(t, z + q) for t, q in SILME], "tas_acik"); z += 1.25
    zc = z
    if parapet:
        x, y = L / 2 - .25, D / 2 - .25
        with o.it(0, 0, z):
            for p, q in (((-x, -y), (x, -y)), ((x, -y), (x, y)), ((x, y), (-x, y)), ((-x, y), (-x, -y))): o.korkuluk(p, q, "tas_acik", ara=.8)
        o.kutu(-L / 2, L / 2, -D / 2, D / 2, z - .1, z, "cati")
    g = 1.5 if parapet else -.45
    X, Y = L / 2 - g, D / 2 - g; s = max(0, X - Y) if X > Y else 0; t = max(0, Y - X)
    a, b, c, d = (-X, -Y, zc), (X, -Y, zc), (X, Y, zc), (-X, Y, zc); e, f = (-s, -t, zc + cy), (s, t, zc + cy)
    if X >= Y: yz = (([a, b, f, e], (0, -1, 1)), ([b, c, f], (1, 0, 1)), ([c, d, e, f], (0, 1, 1)), ([d, a, e], (-1, 0, 1)))
    else: yz = (([a, b, e], (0, -1, 1)), ([b, c, f, e], (1, 0, 1)), ([c, d, f], (0, 1, 1)), ([d, a, e, f], (-1, 0, 1)))
    for p, n in yz: o.yuz(p, "cati", n)
    for p, q in ((a, e), (b, f if X >= Y else e), (c, f), (d, e if X >= Y else f), (e, f)): cita(o, p, q, .16, "kursun")
    for sx in (-1, 1):                                                          # bacalar
        for k in ((-.55, .55) if L > 28 else (0,)):
            if isiklik and abs(k) < .1: continue
            x = sx * (X - Y * .55) if X > Y else 0; yy = Y * .42 * (1 if (sx + (k > 0)) % 2 else -1); o.kutu(x + k * 6 - .55, x + k * 6 + .55, yy - .4, yy + .4, zc, zc + cy + .9, "tas", ust=True); o.kutu(x + k * 6 - .68, x + k * 6 + .68, yy - .53, yy + .53, zc + cy + .9, zc + cy + 1.1, "tas_acik", alt=True)
            for g in (-.28, .28):
                with o.it(x + k * 6 + g, yy, zc + cy + 1.1): o.donel([(.15, 0), (.13, .5), (.1, .5)], "cati", 8)
    if alinlik:
        w = alinlik; zz = zc - 1.25; yo = -D / 2 - 1.1
        o.kutu(-w / 2, w / 2, yo, -D / 2, zz, zz + 1.25, "tas_acik", alt=True)
        ucgen(o, w, yo, zz + 1.25, w * .19, D / 2 + yo * -1 - D / 2 + 3)
        n = max(4, round(w / 3))
        for i in range(n):
            with o.it(-w / 2 + .8 + (w - 1.6) * i / (n - 1), yo + .6, alt - .02): o.sutun(zz - alt + .08, .42, "tas_acik", 12)
        o.kutu(-w / 2 - .2, w / 2 + .2, yo - .3, -D / 2, 0, alt, "tas_alt")
    if merdiven:
        w = merdiven; y0 = -D / 2 - (1.4 if alinlik else .25)
        basamak(o, w, y0, alt, 7)
    if isiklik: fener_cati(o, isiklik[0], isiklik[1], zc + cy * .55, isiklik[2])
    return o


def cita(o, p, q, r, mat):
    """İki nokta arasında ince mahya çıtası."""
    p, q = V(p), V(q); d = q - p
    if d.length < .1: return
    y = d.normalized(); s = y.cross(V((0, 0, 1))).normalized() * r; u = V((0, 0, r))
    k = [(-1, 0), (0, 1.1), (1, 0)]
    for (a, b), (c, e) in zip(k, k[1:]): A, B = s * a + u * b, s * c + u * e; o.yuz([p + A, p + B, q + B, q + A], mat, (A + B))


def ucgen(o, w, y, z, h, der):
    """Üçgen alınlık: geri çekik zemin, eğik silmeler ve arkasında çatı."""
    a, b, c = (-w / 2 - .5, z), (w / 2 + .5, z), (0, z + h + .4)
    o.yuz([(a[0] + 1.2, y + .3, z), (b[0] - 1.2, y + .3, z), (0, y + .3, c[1] - .5)], "tas", (0, -1, 0))
    for p, sg in ((a, -1), (b, 1)):
        d = V((c[0] - p[0], c[1] - p[1])); L = d.length; n = V((-d.y, d.x)) / L * (1 if sg < 0 else -1) * -1
        t = .55
        P, Q, S, T = p, c, (c[0], c[1] - t * L / abs(d.x)), (p[0] - sg * -0 , p[1])
        S2, T2 = (0, c[1] - t * 1.12), (p[0] - sg * t * 2.6, p[1])
        o.yuz([(P[0], y - .35, P[1]), (Q[0], y - .35, Q[1]), (S2[0], y - .35, S2[1]), (T2[0], y - .35, T2[1])], "tas_acik", (0, -1, 0))
        o.yuz([(T2[0], y - .35, T2[1]), (S2[0], y - .35, S2[1]), (S2[0], y + .3, S2[1]), (T2[0], y + .3, T2[1])], "tas_acik", (0, 0, -1))
        o.yuz([(P[0], y - .35, P[1]), (Q[0], y - .35, Q[1]), (Q[0], y + der, Q[1]), (P[0], y + der, P[1])], "cati", (sg * .3, 0, 1))
    o.kutu(-w / 2 - .5, w / 2 + .5, y - .35, y + .3, z - .3, z, "tas_acik", alt=True)


def basamak(o, w, y0, h, n, d=.42):
    for i in range(n): o.kutu(-w / 2, w / 2, y0 - d * (n - i), y0, h * i / n - (.3 if i == 0 else 0), h * (i + 1) / n, "tas_acik")
    for s in (-1, 1): x = s * (w / 2 + .35); o.kutu(x - .35, x + .35, y0 - d * n - .3, y0, -.3, h * .75, "tas_alt"); o.kutu(x - .42, x + .42, y0 - d * n - .37, y0, h * .75, h * .75 + .14, "tas_acik")


def fener_cati(o, L, D, z, h):
    """Çatı ışıklığı: camlı küçük beşik çatı."""
    o.kutu(-L / 2 - .3, L / 2 + .3, -D / 2 - .3, D / 2 + .3, z - 2, z + .7, "kursun")
    for s in (-1, 1):
        o.yuz([(-L / 2, s * D / 2, z + .7), (L / 2, s * D / 2, z + .7), (L / 2, 0, z + .7 + h), (-L / 2, 0, z + .7 + h)], "cam_los", (0, s, 1))
        n = round(L / 1.6)
        for i in range(n + 1): x = -L / 2 + L * i / n; cita(o, (x, s * D / 2, z + .72), (x, 0, z + .74 + h), .07, "demir")
        o.yuz([(s * L / 2, -D / 2, z + .7), (s * L / 2, D / 2, z + .7), (s * L / 2, 0, z + .7 + h)], "cam_los", (s, 0, 0))
    cita(o, (-L / 2, 0, z + .74 + h), (L / 2, 0, z + .74 + h), .12, "kursun")


def ana_bina():
    """Kubbeli ana bina: halka sütunlu gövde, korkuluklu teras, pencereli kasnak, kaburgalı kubbe, fener."""
    o = Orgu("ana_bina"); R = random.Random(4); zt = 2.1
    N = 6
    o.donel([(19.6 - .5 * (i // 2 + i % 2 * 0), zt * ((i + 1) // 2) / N) for i in range(2 * N)] + [(17.0, zt), (10, zt)], "tas_acik", 72, yum=False)
    # iç gövde
    n, r = 26, 11.6; h = 9.6
    for i in range(n):
        a = 360 * i / n - 90; w = 2 * r * math.tan(PI / n)
        with o.it(0, 0, zt, a + 90):
            with o.it(0, -r):
                if i == 0: o.pencere(w, h, 1.9, 5.4, 0, True, .6, "cam_isikli1")
                else: o.pencere(w, h, 1.5, 5.6, 1.4, True, .45, cam(R))
    # sütun halkası (kanatların girdiği yerler boş)
    ns = 28
    for i in range(ns):
        a = -90 + 360 * (i + .5) / ns
        if abs(math.sin(math.radians(a)) + .1) < .3 and abs(math.cos(math.radians(a))) > .9: continue
        with o.it(15.2 * math.cos(math.radians(a)), 15.2 * math.sin(math.radians(a)), zt, a): o.sutun(h + .06, .62, "tas_acik", 16)
    z = zt + h
    o.donel([(11.4, z), (14.3, z)][::-1], "tas", 72)
    o.donel([(14.3, z), (16.1, z), (16.1, z + .55), (16.2, z + .6), (16.2, z + 1.2), (16.35, z + 1.3), (16.35, z + 1.55), (16.9, z + 1.85), (16.9, z + 2.05), (17.05, z + 2.2), (12, z + 2.3)], "tas_acik", 72)
    for i in range(150):
        with o.it(0, 0, z, 360 * i / 150): o.kutu(-.13, .13, -16.62, -16.2, 1.32, 1.6, "tas_acik", alt=True, ust=False)
    z += 2.3; m = 40
    with o.it(0, 0, z - .02):
        for i in range(m):
            s, t = TAU * i / m, TAU * (i + 1) / m; o.korkuluk((16 * math.cos(s), 16 * math.sin(s)), (16 * math.cos(t), 16 * math.sin(t)), "tas_acik", 1.15, .6)
    # ikinci kademe
    o.donel([(12.6, z), (12.6, z + 1.9), (12.8, z + 2), (12.8, z + 2.3), (9, z + 2.5)], "tas", 72)
    with o.it(0, 0, z + 2.3):
        for i in range(32): s, t = TAU * i / 32, TAU * (i + 1) / 32; o.korkuluk((12.3 * math.cos(s), 12.3 * math.sin(s)), (12.3 * math.cos(t), 12.3 * math.sin(t)), "tas_acik", .95, .6)
    z += 2.3; n, r, h = 18, 9.3, 7.2
    o.donel([(9.9, z), (9.9, z + .7), (9.3, z + .8)], "tas_acik", 72)
    for i in range(n):
        a = 360 * i / n; w = 2 * r * math.tan(PI / n)
        with o.it(0, 0, z, a):
            with o.it(0, -r): o.pencere(w, h, 1.75, 5, 1.1, True, .5, "cam_isikli1" if i % 5 else "cam_los")
        b = math.radians(a - 90 + 180 / n)
        with o.it(9.75 * math.cos(b), 9.75 * math.sin(b), z + .7, math.degrees(b)): o.sutun(h - .7, .36, "tas_acik", 10)
    z += h
    o.donel([(9.2, z), (10.2, z), (10.2, z + .5), (10.35, z + .6), (10.35, z + .8), (10.8, z + 1.05), (10.8, z + 1.25), (10.0, z + 1.35), (10, z + 2.1), (9.75, z + 2.25)], "tas_acik", 72)
    for i in range(96):
        with o.it(0, 0, z, 360 * i / 96): o.kutu(-.1, .1, -10.62, -10.3, .72, .98, "tas_acik", alt=True, ust=False)
    z += 2.2; rk, hk = 9.7, 9.6                                                 # kubbe
    pr = [(rk * math.cos(t), z + hk * math.sin(t)) for t in (PI / 2 * .93 * i / 22 for i in range(23))]
    o.donel(pr, "kursun", 72)
    for i in range(24):
        a = TAU * i / 24
        for (r1, z1), (r2, z2) in zip(pr, pr[1:]):
            c = V((math.cos(a), math.sin(a), 0)); s = V((-c.y, c.x, 0)); q = lambda r, z, t, k: c * (r + k) + s * t + V((0, 0, z + k * .6))
            w1, w2 = .17 * max(.35, r1 / rk), .17 * max(.35, r2 / rk)
            o.yuz([q(r1, z1, -w1, .14), q(r1, z1, w1, .14), q(r2, z2, w2, .14), q(r2, z2, -w2, .14)], "demir", c + V((0, 0, .5)))
            for g in (-1, 1): o.yuz([q(r1, z1, g * w1, .14), q(r2, z2, g * w2, .14), q(r2, z2, g * w2, -.05), q(r1, z1, g * w1, -.05)], "demir", s * g)
    zf = pr[-1][1] - .1
    o.donel([(1.75, zf), (1.75, zf + .35), (1.5, zf + .45)], "tas_acik", 24)
    for i in range(8):
        a = TAU * i / 8
        with o.it(1.25 * math.cos(a), 1.25 * math.sin(a), zf + .4): o.sutun(1.9, .14, "tas_acik", 8)
    o.donel([(.8, zf + .4), (.8, zf + 2.3)], "cam_isikli1", 16)
    o.donel([(.8, zf + 2.3), (1.55, zf + 2.3), (1.6, zf + 2.6), (1.35, zf + 2.75), (1.15, zf + 3.3), (.6, zf + 3.8), (.22, zf + 4.1), (.16, zf + 4.5)], "kursun", 24)
    o.donel([(.1, zf + 4.4), (.12, zf + 4.7), (.34, zf + 5), (.12, zf + 5.3), (.07, zf + 5.5), (.05, zf + 6.6), (0, zf + 6.9)], "altin", 12)
    # ön alınlık, sancaklar, merdiven
    zz = zt + 9.6
    o.kutu(-6.2, 6.2, -17.6, -14, zz, zz + 2.2, "tas_acik", alt=True); ucgen(o, 12.4, -17.6, zz + 2.2, 2.7, 5.4)
    for x in (-5.4, -2.6, 2.6, 5.4):
        with o.it(x, -16.7, zt): o.sutun(9.66, .62, "tas_acik", 16)
    o.kutu(-7, 7, -18.4, -14, 0, zt, "tas_alt")
    basamak(o, 11.5, -18.4, zt, 11, .5)
    for s in (-1, 1):
        a = math.radians(-90 + s * 25.7)
        with o.it(16.0 * math.cos(a), 16.0 * math.sin(a), 0, math.degrees(a) + 90):
            o.kutu(-1.15, 1.15, -.1, 0, zt + 2.6, zt + 9.2, "sancak"); o.yuz([(-.72, -.13, zt + 6.3), (.72, -.13, zt + 6.3), (.72, -.13, zt + 7.67), (-.72, -.13, zt + 7.67)], "logo", (0, -1, 0), [(0, 0), (1, 0), (1, 1), (0, 1)]); o.kutu(-1.3, 1.3, -.16, .06, zt + 9.15, zt + 9.3, "altin", alt=True)
    return o


def sera(L=27, D=12.5):
    """Demir ve cam galeri: taş kaide, dik cam duvar, beşik tonoz."""
    o = Orgu("cam_galeri"); h0, h1, rt = 1.3, 7.2, 4.6
    o.kutu(-L / 2 - .2, L / 2 + .2, -D / 2 - .2, D / 2 + .2, -.4, h0, "tas_alt")
    n = 12; k = 10
    yay = [(-D / 2 * math.cos(PI * i / k), h1 + rt * math.sin(PI * i / k)) for i in range(k + 1)]
    def cubuk(p, q, r=.09): cita(o, p, q, r, "demir")
    for i in range(n):
        x0, x1 = -L / 2 + L * i / n, -L / 2 + L * (i + 1) / n
        for s in (-1, 1): o.yuz([(x0, s * D / 2, h0), (x1, s * D / 2, h0), (x1, s * D / 2, h1), (x0, s * D / 2, h1)], "sera_cam", (0, s, 0))
        for (a, b), (c, d) in zip(yay, yay[1:]): o.yuz([(x0, a, b), (x1, a, b), (x1, c, d), (x0, c, d)], "sera_cam", (0, a + c, b + d - 2 * h1 + .5))
    for i in range(n + 1):
        x = -L / 2 + L * i / n; w = .16 if i % 3 == 0 else .09
        for s in (-1, 1): o.kutu(x - w, x + w, s * D / 2 - .12, s * D / 2 + .12, h0, h1, "demir")
        for a, b in zip(yay, yay[1:]): cubuk((x, *a), (x, *b), w)
    for s in (-1, 1):
        o.kutu(-L / 2 - .15, L / 2 + .15, s * D / 2 - .22, s * D / 2 + .22, h1 - .2, h1 + .2, "demir", alt=True)
        for z in (3.3, 5.3): o.kutu(-L / 2, L / 2, s * D / 2 - .06, s * D / 2 + .06, z - .06, z + .06, "demir", alt=True)
        x = s * L / 2                                                           # alın duvarı
        o.yuz([(x, -D / 2, h0), (x, D / 2, h0)] + [(x, y, z) for y, z in yay[::-1]], "sera_cam", (s, 0, 0))
        for i in range(9):
            y = -D / 2 + D * i / 8; t = math.sqrt(max(0, 1 - (2 * y / D) ** 2)); o.kutu(x - .1, x + .1, y - .08, y + .08, h0, h1 + rt * t, "demir")
        for z in (3.3, 5.3, h1, h1 + 2.2):
            q = D / 2 * math.sqrt(max(0, 1 - (max(0, z - h1) / rt) ** 2)); o.kutu(x - .1, x + .1, -q, q, z - .08, z + .08, "demir", alt=True)
    for a in yay[1:-1]: cubuk((-L / 2, *a), (L / 2, *a), .06)
    cubuk((-L / 2, 0, h1 + rt), (L / 2, 0, h1 + rt), .2)
    o.kutu(-L / 2, L / 2, -D / 2, D / 2, h0 - .1, h0 + .02, "doseme_acik")
    return o


def cesme():
    o = Orgu("cesme")
    o.donel([(5.4, -.1), (5.4, .25), (4.9, .3), (4.9, .85), (5.05, .95), (5.05, 1.1), (4.55, 1.12), (4.5, .4)], "tas_acik", 56)
    o.donel([(4.6, .82), (0, .83)], "su", 40)
    o.donel([(1.1, .3), (1.1, 1), (.75, 1.3), (.5, 2), (.55, 2.3), (.9, 2.5), (2.1, 2.95), (2.15, 3.1), (1.9, 3.1), (.5, 2.85), (.34, 3.2), (.3, 4), (.4, 4.2), (1.1, 4.5), (1.12, 4.62), (.3, 4.5), (.2, 4.9), (.3, 5.2), (.12, 5.6), (0, 5.75)], "tas_acik", 32)
    return o
