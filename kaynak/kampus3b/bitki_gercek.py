"""Ana görüntü için bitkiler: dallı gövde, ince yaprak kümeleri. Web sürümü bitki.py'dedir."""
import math
import numpy as np
import bpy
from mathutils import Vector as V


def _yaprak_ag(ad, P, N, boy, ton, mat, govde=None):
    """P, N: (n,3) konum ve yön. Her yaprak 4 köşeli kart; gövde (v,f) ayrı malzeme."""
    r = np.random.default_rng(3); n = len(P)
    N = N / np.linalg.norm(N, axis=1, keepdims=True); q = r.normal(size=(n, 3)); a = np.cross(N, q); a /= np.linalg.norm(a, axis=1, keepdims=True); b = np.cross(N, a)
    s = (boy * r.uniform(.65, 1.35, n))[:, None]
    v = np.stack([P - a * s * .5, P - b * s * .3 + N * s * .06, P + a * s * .55, P + b * s * .3 + N * s * .06], 1).reshape(-1, 3)
    t = np.repeat(np.clip(ton, 0, 1), 4); nf = n; f = np.arange(n * 4).reshape(-1, 4)
    if govde: k = len(v); v = np.vstack([v, govde[0]]); f = np.vstack([f, np.array(govde[1]) + k]); t = np.concatenate([t, np.zeros(len(govde[0]))])
    me = bpy.data.meshes.new(ad); me.vertices.add(len(v)); me.vertices.foreach_set("co", v.astype("f4").ravel())
    me.loops.add(len(f) * 4); me.loops.foreach_set("vertex_index", f.astype("i4").ravel()); me.polygons.add(len(f)); me.polygons.foreach_set("loop_start", np.arange(0, len(f) * 4, 4, "i4"))
    me.materials.append(bpy.data.materials[mat]); me.materials.append(bpy.data.materials["govde"])
    mi = np.zeros(len(f), "i4"); mi[nf:] = 1; me.polygons.foreach_set("material_index", mi); me.update(calc_edges=True)
    ca = me.color_attributes.new("Ton", "FLOAT_COLOR", "POINT"); ca.data.foreach_set("color", np.repeat(t, 4).astype("f4"))
    return me


def _boru(v, f, p, q, a, b, n=6):
    y = (q - p).normalized(); s = y.cross(V((.9, .1, .3))).normalized(); u = y.cross(s); k = len(v)
    for c, r in ((p, a), (q, b)):
        for i in range(n): g = math.tau * i / n; v.append(tuple(c + (s * math.cos(g) + u * math.sin(g)) * r))
    f += [(k + i, k + (i + 1) % n, k + n + (i + 1) % n, k + n + i) for i in range(n)]


def agac(ad, mat, h=11, r=5, tohum=1, yapraklar=42000, boy=.2, seyrek=1.0):
    R = np.random.default_rng(tohum); v, f, uc = [], [], []; gz = h * R.uniform(.2, .28); gr = .032 * h
    egim = V((R.normal(0, .25), R.normal(0, .25), 0)); ort = V((egim.x, egim.y, gz + (h - gz) * .48)); yz = (h - gz) * .54
    loblar = [(R.uniform(0, math.tau), R.uniform(-.5, .8), R.uniform(.12, .3)) for _ in range(6)]
    def zarf(d):                                                                # düzensiz taç sınırı
        k = 1.0
        for a, z, g in loblar: c = V((math.cos(a), math.sin(a), z)).normalized().dot(d); k += g * max(0, c) ** 5 - .06
        return k
    _boru(v, f, V((0, 0, -.3)), V((egim.x * .3, egim.y * .3, gz)), gr * 1.25, gr * .85, 9)
    tepe = V((egim.x, egim.y, h * .8)); _boru(v, f, V((egim.x * .3, egim.y * .3, gz)), tepe, gr * .8, gr * .18)
    for i in range(13):
        t = i / 12; a = i * 2.4 + R.normal(0, .3); el = -.25 + 1.45 * t; d = V((math.cos(a) * math.cos(el), math.sin(a) * math.cos(el), math.sin(el)))
        k = zarf(d) * R.uniform(.8, 1.02); bas = V((egim.x * .3, egim.y * .3, gz)).lerp(tepe, max(0, t * .75 - .02)); son = ort + V((d.x * r, d.y * r, d.z * yz)) * k * .8; orta = bas.lerp(son, .5) + V((0, 0, -.35 + .5 * t))
        _boru(v, f, bas, orta, gr * .42, gr * .26); _boru(v, f, orta, son, gr * .26, gr * .07)
        for j in range(9):
            s = R.uniform(.35, 1); b = (orta.lerp(son, (s - .5) * 2) if s > .5 else bas.lerp(orta, s * 2)); e = (d + V(R.normal(0, .55, 3))).normalized(); L = R.uniform(.9, 2.1) * r / 5
            u = b + e * L; q = u - ort; m = math.sqrt((q.x / r) ** 2 + (q.y / r) ** 2 + (q.z / yz) ** 2); lim = zarf(q.normalized())
            if m > lim: u = ort + q * (lim / m)
            _boru(v, f, b, u, gr * .1, gr * .035, 4)
            for g in range(3): uc.append(u + V(R.normal(0, .42 * r / 5, 3)))
    U = np.array([tuple(p) for p in uc]); U = U[R.random(len(U)) < seyrek]; ka = R.dirichlet(np.ones(len(U)) * 3); say = np.maximum(12, (ka * yapraklar).astype(int)); id_ = np.repeat(np.arange(len(U)), say)
    P = U[id_] + R.normal(size=(len(id_), 3)) * np.array([.46, .46, .3]) * (r / 5) * (.7 + .6 * R.random(len(U)))[id_][:, None]
    N = R.normal(size=P.shape) * .75 + (P - U[id_]) * .7 + np.array([0, 0, .75])
    ton = .26 + .2 * R.normal(size=len(U))[id_] * .6 + .14 * R.normal(size=len(id_)) + .16 * (P[:, 2] - gz) / (h - gz)
    return _yaprak_ag(ad, P, N, boy, ton, mat, (np.array(v), f))


def selvi(ad, h=13, r=1.05, tohum=1, n=30000):
    R = np.random.default_rng(tohum); t = R.random(n) ** 1.2; a = R.uniform(0, math.tau, n)
    pr = np.interp(t, [0, .06, .2, .42, .7, .9, 1], [.55, .8, 1, .95, .62, .26, .03]); lob = 1 + .16 * np.sin(a * 6 + t * 7 + tohum) * np.sin(t * 23 + a * 2) + .09 * np.sin(a * 11 - t * 31)
    q = r * pr * lob * (1 - .3 * R.random(n) ** 2.2); P = np.stack([q * np.cos(a), q * np.sin(a), .15 + t * h], 1); N = np.stack([np.cos(a), np.sin(a), np.full(n, .5)], 1) + R.normal(size=P.shape) * .5
    d = q / (r * pr * lob); return _yaprak_ag(ad, P, N, .15, .05 + .5 * np.clip((d - .72) / .28, 0, 1) + .12 * R.normal(size=n), "yaprak_selvi")


def cali(ad, mat, r=.8, tohum=1, n=5200):
    R = np.random.default_rng(tohum); d = R.normal(size=(n, 3)); d[:, 2] = abs(d[:, 2]); d /= np.linalg.norm(d, axis=1, keepdims=True)
    g = 1 + .22 * np.sin(d[:, 0] * 5 + tohum) * np.cos(d[:, 1] * 6) + .1 * R.normal(size=n); P = d * r * g[:, None] * np.array([1, 1, .8]); return _yaprak_ag(ad, P, d + R.normal(size=P.shape) * .6, .1, .2 + .35 * d[:, 2] + .1 * R.normal(size=n), mat)


def cit(ad, yol, en=.8, h=.95, yog=420, tohum=1):
    R = np.random.default_rng(tohum); PP, NN = [], []
    for p, q in zip(yol, yol[1:]):
        p, q = np.array([*p, 0.]), np.array([*q, 0.]); L = np.linalg.norm(q - p)
        if L < .01: continue
        d = (q - p) / L; s = np.array([-d[1], d[0], 0]); n = int(L * yog); c = R.choice([-1, 0, 0, 1], n); u = R.uniform(-.5, .5, n); z = R.uniform(.02, 1, n)
        ust = c == 0; P = p + d * R.uniform(0, L, n)[:, None] + s * (np.where(ust, u, c * .5) * en)[:, None]; P[:, 2] = np.where(ust, h, z * h); P += R.normal(size=P.shape) * .035
        PP.append(P); NN.append(np.where(ust[:, None], [0, 0, 1.], s * c[:, None]) + R.normal(size=P.shape) * .5)
    P = np.vstack(PP); return _yaprak_ag(ad, P, np.vstack(NN), .11, .12 + .3 * (P[:, 2] / h) + .1 * R.normal(size=len(P)), "yaprak_koyu")


def dokuntu(ad, agaclar, n_agac=1000, tohum=5):
    """Ağaç altına dökülmüş yapraklar."""
    R = np.random.default_rng(tohum); L = []
    for x, y, r in agaclar: q = r * 1.25 * np.sqrt(R.random(n_agac)) ** 1.1; a = R.uniform(0, math.tau, n_agac); L.append(np.stack([x + q * np.cos(a), y + q * np.sin(a), R.uniform(.05, .11, n_agac)], 1))
    P = np.vstack(L); return _yaprak_ag(ad, P, np.array([0, 0, 1.]) + R.normal(size=P.shape) * .25, .27, .3 + .25 * R.normal(size=len(P)), "yaprak_bordo")
