"""Örgü kurucu: modüler mimari parçalar. Bütün ölçüler metre. Yalnız bpy ve standart kitaplık."""
import math
import random
import bpy
from mathutils import Matrix, Vector as V

PI, TAU = math.pi, math.tau


class Orgu:
    """Tek nesne, birden çok malzeme. Yüzler istenen yöne göre kendiliğinden çevrilir, UV metre cinsindendir."""

    def __init__(self, ad):
        self.ad, self.v, self.f, self.m, self.uv, self.duz = ad, [], [], [], [], []
        self.R = random.Random(ad); self.mat, self.T = [], [Matrix.Identity(4)]

    # --- dönüşüm yığını
    def it(self, x=0, y=0, z=0, a=0):
        self.T.append(self.T[-1] @ Matrix.Translation((x, y, z)) @ Matrix.Rotation(math.radians(a), 4, "Z")); return self
    def cek(self): self.T.pop()
    def __enter__(self): return self
    def __exit__(self, *a): self.cek()

    def _mi(self, ad):
        if ad not in self.mat: self.mat.append(ad)
        return self.mat.index(ad)

    def yuz(self, p, mat, n=None, uv=None, yum=False):
        p = [V(q) for q in p]
        nr = V((0, 0, 0))
        for i in range(len(p)):
            a, b = p[i], p[(i + 1) % len(p)]
            nr += V(((a.y - b.y) * (a.z + b.z), (a.z - b.z) * (a.x + b.x), (a.x - b.x) * (a.y + b.y)))
        if nr.length < 1e-9: return
        nr.normalize()
        if n is not None and nr.dot(V(n)) < 0:
            p.reverse(); nr = -nr
            if uv: uv = uv[::-1]
        if not uv:
            if abs(nr.z) > .75: uv = [(q.x, q.y) for q in p]
            else:
                t = V((-nr.y, nr.x, 0)).normalized()
                uv = [(q.dot(t), q.z if abs(nr.z) < .2 else q.z / max(.3, math.sqrt(1 - nr.z ** 2))) for q in p]
        if len(p) == 4:                                                          # uzun ince yüz: köşe rengine gölge sığsın diye boyuna bölünür
            e = [(p[(i + 1) % 4] - p[i]).length for i in range(4)]; a = 0 if min(e[0], e[2]) > min(e[1], e[3]) else 1; uz, kisa = min(e[a], e[a + 2]), max(e[a + 1], e[(a + 3) % 4])
            if uz > 2.6 and kisa < .95:
                m = math.ceil(uz / 2.1); q, w = p[a:] + p[:a], uv[a:] + uv[:a]; L = lambda s, t, k: tuple(x + (y - x) * k for x, y in zip(s, t))
                for i in range(m):
                    s, t = i / m, (i + 1) / m; self._ekle([V(L(q[0], q[1], s)), V(L(q[0], q[1], t)), V(L(q[3], q[2], t)), V(L(q[3], q[2], s))], mat, [L(w[0], w[1], s), L(w[0], w[1], t), L(w[3], w[2], t), L(w[3], w[2], s)], yum)
                return
        self._ekle(p, mat, uv, yum)

    def _ekle(self, p, mat, uv, yum):
        k = len(self.v); T = self.T[-1]
        self.v += [T @ q for q in p]; self.f.append(tuple(range(k, k + len(p))))
        self.m.append(self._mi(mat)); self.uv += uv; self.duz.append(yum)

    # --- temel parçalar
    def kutu(self, x0, x1, y0, y1, z0, z1, mat, alt=False, ust=True):
        a, b, c, d = (x0, y0), (x1, y0), (x1, y1), (x0, y1)
        for (p, q), n in (((a, b), (0, -1, 0)), ((b, c), (1, 0, 0)), ((c, d), (0, 1, 0)), ((d, a), (-1, 0, 0))):
            self.yuz([(*p, z0), (*q, z0), (*q, z1), (*p, z1)], mat, n)
        if ust: self.yuz([(*p, z1) for p in (a, b, c, d)], mat, (0, 0, 1))
        if alt: self.yuz([(*p, z0) for p in (a, b, c, d)], mat, (0, 0, -1))

    def donel(self, prof, mat, n=48, a0=0, a1=360, yum=True):
        """Profil [(r,z)...] dışarıdan bakınca aşağıdan yukarı; yüzey yönü profilin sağıdır."""
        A0, A1 = math.radians(a0), math.radians(a1)
        for i in range(n):
            s, t = A0 + (A1 - A0) * i / n, A0 + (A1 - A0) * (i + 1) / n
            o = (s + t) / 2; boy = 0
            for (r1, z1), (r2, z2) in zip(prof, prof[1:]):
                L = math.hypot(r2 - r1, z2 - z1)
                if L < 1e-6: continue
                nr = V(((z2 - z1) / L * math.cos(o), (z2 - z1) / L * math.sin(o), -(r2 - r1) / L))
                p = [(r1 * math.cos(s), r1 * math.sin(s), z1), (r1 * math.cos(t), r1 * math.sin(t), z1), (r2 * math.cos(t), r2 * math.sin(t), z2), (r2 * math.cos(s), r2 * math.sin(s), z2)]
                R = max(r1, r2); u = [(s * R, boy), (t * R, boy), (t * R, boy + L), (s * R, boy + L)]
                if r1 < 1e-6: p.pop(0); u.pop(0)
                elif r2 < 1e-6: p.pop(3); u.pop(3)
                self.yuz(p, mat, nr, u, yum); boy += L

    def cerceve(self, L, D, prof, mat):
        """Dikdörtgen planın çevresinde dolaşan silme: prof [(dışa taşma, z)...] aşağıdan yukarı."""
        for (o1, z1), (o2, z2) in zip(prof, prof[1:]):
            def k(o, z): x, y = L / 2 + o, D / 2 + o; return [(-x, -y, z), (x, -y, z), (x, y, z), (-x, y, z)]
            A, B = k(o1, z1), k(o2, z2)
            for i, n in enumerate(((0, -1), (1, 0), (0, 1), (-1, 0))):
                j = (i + 1) % 4; e = z2 - z1; u = -(o2 - o1)
                self.yuz([A[i], A[j], B[j], B[i]], mat, (n[0] * e, n[1] * e, u))

    def disler(self, L, D, z, mat="tas_acik", b=.2, h=.24, c=.2, ara=.46):
        """Saçak altındaki diş sırası; gölgesi cepheyi derinleştirir."""
        for w, x, y, a in ((L, 0, -D / 2, 0), (D, L / 2, 0, 90), (L, 0, D / 2, 180), (D, -L / 2, 0, -90)):
            with self.it(x, y, 0, a):
                n = int(w / ara)
                for i in range(n): u = -w / 2 + (i + .5) * w / n; self.kutu(u - b / 2, u + b / 2, -c - .12, -.1, z, z + h, mat, alt=True, ust=False)

    def kose(self, L, D, z0, z1, mat="tas_acik"):
        """Köşe taşları: uzun ve kısa blok sırayla."""
        n = int((z1 - z0) / .46)
        for sx in (-1, 1):
            for sy in (-1, 1):
                for i in range(n):
                    u, w = (.95, .55) if i % 2 else (.55, .95); X, Y = sx * L / 2, sy * D / 2; z = z0 + i * (z1 - z0) / n
                    xs = sorted((X + sx * .07, X - sx * u)); ys = sorted((Y + sy * .07, Y - sy * w)); self.kutu(*xs, *ys, z + .02, z + (z1 - z0) / n - .02, mat, alt=True)

    def sutun(self, h, r, mat, n=14, govde=True):
        self.kutu(-r * 1.45, r * 1.45, -r * 1.45, r * 1.45, 0, r * .45, mat)
        self.donel([(r * 1.35, r * .45), (r * 1.35, r * .75), (r * 1.05, r * .95), (r, r * 1.2), (r * .98, h * .35), (r * .84, h - r * 1.6), (r * .95, h - r * 1.45), (r * .9, h - r * 1.3), (r * 1.35, h - r * .5)], mat, n)
        self.kutu(-r * 1.5, r * 1.5, -r * 1.5, r * 1.5, h - r * .5, h, mat, alt=True)

    def korkuluk(self, p, q, mat, h=1.05, ara=.55):
        """İki nokta arasında babalı korkuluk."""
        p, q = V((*p, 0)), V((*q, 0)); L = (q - p).length; a = math.degrees(math.atan2(q.y - p.y, q.x - p.x))
        with self.it(p.x, p.y, 0, a):
            self.kutu(0, L, -.17, .17, 0, .18, mat); self.kutu(0, L, -.2, .2, h - .18, h, mat, alt=True)
            nb = max(1, round(L / 4.2))
            for i in range(nb + 1):
                x = L * i / nb; self.kutu(x - .24, x + .24, -.24, .24, 0, h + .1, mat)
            for i in range(int(L / ara)):
                x = (i + .5) * L / int(L / ara); self.donel([(.07, .18), (.12, .42), (.055, .66), (.09, h - .18)], mat, 5)

    # --- pencere modülü
    def pencere(self, w, h, pw, ph, alt, kemer, derin, cam, tas="tas", soge="tas_acik", kayit=2, mermer="dograma"):
        """w×h duvar parçası (x ortalı, z 0..h, cephe -y). Kemerliyse ph kemerin tepesine kadardır."""
        k = 7 if kemer else 1; r = pw / 2; n = (0, -1, 0)
        ust = [(-r + pw * i / k, alt + ph) for i in range(k + 1)] if not kemer else [(-r * math.cos(PI * i / k), alt + ph - r + r * math.sin(PI * i / k)) for i in range(k + 1)]
        def d(p, y=0): return [(x, y, z) for x, z in p]
        if alt > 0: self.yuz(d([(-w / 2, 0), (w / 2, 0), (w / 2, alt), (-w / 2, alt)]), tas, n)
        self.yuz(d([(-w / 2, alt), (-r, alt), ust[0], (-w / 2, ust[0][1])]), tas, n)
        self.yuz(d([(r, alt), (w / 2, alt), (w / 2, ust[-1][1]), ust[-1]]), tas, n)
        self.yuz(d([(-w / 2, ust[0][1]), ust[0], (ust[0][0], h), (-w / 2, h)]), tas, n)
        self.yuz(d([ust[-1], (w / 2, ust[-1][1]), (w / 2, h), (ust[-1][0], h)]), tas, n)
        for a, b in zip(ust, ust[1:]): self.yuz(d([a, b, (b[0], h), (a[0], h)]), tas, n)
        ic = [(-r, alt)] + ust + [(r, alt)]
        orta = V((0, 0, alt + ph / 2)); m = len(ic)
        s, c = .2, .12                                                       # söve genişliği, çıkıntısı
        def dis(q):
            x, z = q
            if kemer and z > alt + ph - r: g = math.atan2(z - (alt + ph - r), x); return (x + s * math.cos(g), z + s * math.sin(g))
            return (x + math.copysign(s, x), z if kemer or z <= alt else z + s)
        ds = [dis(q) for q in ic]
        for i in range(m):
            a, b = ic[i], ic[(i + 1) % m]; o = V(((a[0] + b[0]) / 2, 0, (a[1] + b[1]) / 2))
            self.yuz([(a[0], -c, a[1]), (b[0], -c, b[1]), (b[0], derin, b[1]), (a[0], derin, a[1])], soge, orta - o)
            if i == m - 1: continue
            A, B = ds[i], ds[i + 1]
            self.yuz([(a[0], -c, a[1]), (b[0], -c, b[1]), (B[0], -c, B[1]), (A[0], -c, A[1])], soge, n)
            self.yuz([(A[0], -c, A[1]), (B[0], -c, B[1]), (B[0], 0, B[1]), (A[0], 0, A[1])], soge, V(((A[0] + B[0]) / 2, 0, (A[1] + B[1]) / 2)) - orta)
        if alt > .3: self.kutu(-r - .32, r + .32, -.26, 0, alt - .2, alt, soge, alt=True)
        self.yuz([(x, derin, z) for x, z in ic], cam, n)
        if cam.startswith("cam_isikli") and self.R.random() < .7:                 # perde: içerisi boş kutu gibi durmasın
            p = pw * self.R.uniform(.12, .27); zt = alt + ph - (r if kemer else 0)
            for g in (-1, 1): self.yuz([(g * r, derin - .02, alt), (g * (r - p), derin - .02, alt), (g * (r - p * .8), derin - .02, zt), (g * r, derin - .02, zt)], "perde", n)
        y, t = derin - .06, .045
        for i in range(1, kayit): x = -r + pw * i / kayit; self.yuz([(x - t, y, alt), (x + t, y, alt), (x + t, y, alt + ph - (.03 if not kemer else r * .06)), (x - t, y, alt + ph - .03)], mermer, n)
        nk = max(2, round((ph - (r if kemer else 0)) / 1.15))
        for i in range(1, nk + (1 if kemer else 0)):
            z = alt + (ph - (r if kemer else 0)) * i / nk; self.yuz([(-r, y, z - t), (r, y, z - t), (r, y, z + t), (-r, y, z + t)], mermer, n)

    def nesne(self, kol=None):
        me = bpy.data.meshes.new(self.ad); me.from_pydata(self.v, [], self.f)
        for a in self.mat: me.materials.append(bpy.data.materials[a])
        me.polygons.foreach_set("material_index", self.m)
        uv = me.uv_layers.new(name="UV"); uv.data.foreach_set("uv", [c for q in self.uv for c in q])
        import bmesh
        bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=.002); bm.to_mesh(me); bm.free()
        me.polygons.foreach_set("use_smooth", [True] * len(me.polygons)); me.set_sharp_from_angle(angle=math.radians(32))
        ob = bpy.data.objects.new(self.ad, me); (kol or bpy.context.scene.collection).objects.link(ob)
        return ob
