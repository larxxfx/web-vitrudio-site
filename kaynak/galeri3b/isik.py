"""Salonun ışığını Blender Cycles ile hesaplar ve ışık haritalarını yazar.
Ölçüler galeri3b.js ile aynıdır (metre). Z yukarı. Çıktı: *.npy (doğrusal ışınım, RGB)."""
import bpy, numpy as np, sys, math, os
from mathutils import Vector
KLASOR, SAMPLE, HANGI = sys.argv[-3], int(sys.argv[-2]), sys.argv[-1].split(",")
R, H, N = 8.0, 5.0, 12
AC = 2 * math.pi / N
TAVAN_IC = 5.35      # tavan halkasının iç yarıçapı
ESER = {"yatay": (2.55, 1.70), "genis": (2.88, 1.62), "dikey": (1.80, 2.25)}
MERKEZ_Z = 2.12
DUZEN = ["yatay", "yatay", "yatay", "genis", "yatay", "yatay", "dikey", "yatay", "yatay", None, "yatay", "yatay"]

bpy.ops.wm.read_factory_settings(use_empty=True)
s = bpy.context.scene
s.render.engine = "CYCLES"; s.cycles.device = "CPU"; s.cycles.samples = SAMPLE; s.cycles.max_bounces = 5
s.cycles.use_denoising = False; s.cycles.sample_clamp_indirect = 6
s.render.bake.use_pass_direct = True; s.render.bake.use_pass_indirect = True; s.render.bake.use_pass_color = False
s.render.bake.margin = 4
w = bpy.data.worlds.new("w"); s.world = w; w.color = (0, 0, 0)

def mal(ad, renk, isi=None, guc=0):
    m = bpy.data.materials.new(ad); m.use_nodes = True; n = m.node_tree.nodes; n.clear()
    o = n.new("ShaderNodeOutputMaterial")
    if isi: e = n.new("ShaderNodeEmission"); e.inputs[0].default_value = (*isi, 1); e.inputs[1].default_value = guc; m.node_tree.links.new(e.outputs[0], o.inputs[0])
    else: d = n.new("ShaderNodeBsdfDiffuse"); d.inputs[0].default_value = (*renk, 1); m.node_tree.links.new(d.outputs[0], o.inputs[0])
    return m
SICAK = (1.0, .74, .47); AMBER = (1.0, .62, .32)
KADIFE = mal("kadife", (.20, .018, .036)); ALTIN = mal("altin", (.62, .44, .25)); MERMER = mal("mermer", (.42, .33, .27))
TAVAN = mal("tavan", (.45, .34, .25)); KUBBE = mal("kubbe", (.36, .25, .19)); FOTO = mal("foto", (.14, .11, .10))
LED = mal("led", None, AMBER, 9); LEDK = mal("ledk", None, SICAK, 16)

def orgu(ad, V, F, uv, m):
    me = bpy.data.meshes.new(ad); me.from_pydata(V, [], F); me.update()
    if uv is not None:
        l = me.uv_layers.new(name="uv")
        for p in me.polygons:
            for li in p.loop_indices: l.data[li].uv = uv[me.loops[li].vertex_index]
    ob = bpy.data.objects.new(ad, me); s.collection.objects.link(ob); me.materials.append(m)
    for p in me.polygons: p.use_smooth = True
    return ob
def izgara(ad, f, nu, nv, m, ters=False):
    V, U = [], []
    for j in range(nv + 1):
        for i in range(nu + 1): u, v = i / nu, j / nv; V.append(f(u, v)); U.append((u, v))
    F = [(a, a + 1, a + nu + 2, a + nu + 1) for j in range(nv) for i in range(nu) for a in [j * (nu + 1) + i]]
    if ters: F = [q[::-1] for q in F]
    return orgu(ad, V, F, U, m)
def kutu(ad, w_, h_, d_, M, m):
    V = [(x * w_ / 2, y * d_ / 2, z * h_ / 2) for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)]
    F = [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]
    return orgu(ad, [tuple(M @ Vector(v)) for v in V], F, None, m)
from mathutils import Matrix
def panel_m(k):   # panel uzayı: x duvar boyunca, y duvardan salona doğru, z yukarı
    a = k * AC
    d = Vector((math.cos(a), math.sin(a), 0)); t = Vector((-math.sin(a), math.cos(a), 0))
    M = Matrix.Identity(4); M.col[0] = (*t, 0); M.col[1] = (*(-d), 0); M.col[2] = (0, 0, 1, 0); M.col[3] = (*(d * R), 1); return M
def isikla(ad, tur, yer, hedef, guc, renk, **k):
    L = bpy.data.lights.new(ad, tur); L.energy = guc; L.color = renk
    for a, b in k.items(): setattr(L, a, b)
    o = bpy.data.objects.new(ad, L); s.collection.objects.link(o); o.location = yer
    if hedef is not None: o.rotation_mode = "QUATERNION"; o.rotation_quaternion = (Vector(hedef) - Vector(yer)).to_track_quat("-Z", "Y")
    return o

duvar = []
for k in range(N):
    a0 = (k - .5) * AC
    duvar.append(izgara(f"duvar{k}", lambda u, v: (R * math.cos(a0 + u * AC), R * math.sin(a0 + u * AC), v * H), 16, 1, KADIFE, True))
    M = panel_m(k); tur = DUZEN[k]
    if tur:
        W, Y = ESER[tur]; ust = MERKEZ_Z + Y / 2
        kutu("cerceve", W + .2, Y + .2, .09, M @ Matrix.Translation((0, .055, MERKEZ_Z)), ALTIN)
        kutu("foto", W, Y, .01, M @ Matrix.Translation((0, .104, MERKEZ_Z)), FOTO)
        lz = ust + .34; ly = .40
        kutu("lamba", 1.16, .035, .05, M @ Matrix.Translation((0, ly, lz + .03)), ALTIN)
        L = isikla("cubuk", "AREA", M @ Vector((0, ly, lz)), None, 15, SICAK, shape="RECTANGLE", size=1.1, size_y=.04)
        yon = (M.to_3x3() @ Vector((0, -.62, -1))).normalized(); x = (M.to_3x3() @ Vector((1, 0, 0))).normalized(); z = -yon; y = z.cross(x)
        L.matrix_world = Matrix.Translation(M @ Vector((0, ly, lz))) @ Matrix((x, y, z)).transposed().to_4x4()
        isikla("spot", "SPOT", M @ Vector((0, 2.75, H - .28)), M @ Vector((0, 0, 2.25)), 620, SICAK, spot_size=math.radians(44), spot_blend=.8, shadow_soft_size=.05)
    if tur: isikla("yalayan", "SPOT", M @ Vector((0, .62, H - .05)), M @ Vector((0, .1, 0)), 300, AMBER, spot_size=math.radians(62), spot_blend=.75, shadow_soft_size=.04)
    else:
        isikla("spot", "SPOT", M @ Vector((0, 2.75, H - .28)), M @ Vector((0, 0, 1.6)), 150, SICAK, spot_size=math.radians(50), spot_blend=.9, shadow_soft_size=.05)
def halka(ad, r0, r1, z0, z1, m, ters=False, n=192):
    return izgara(ad, lambda u, v: ((r0 + (r1 - r0) * v) * math.cos(u * 2 * math.pi), (r0 + (r1 - r0) * v) * math.sin(u * 2 * math.pi), z0 + (z1 - z0) * v), n, 1, m, ters)
halka("supurge", R - .05, R - .05, .03, .22, ALTIN, True); halka("supurge_ust", R - .05, R, .22, .22, ALTIN, True)
halka("zemin_led", R - .035, R - .06, .012, .03, LED, True)
halka("tavan_kenar", TAVAN_IC, TAVAN_IC, H, H + .5, ALTIN, True)
halka("gizli_led", TAVAN_IC + .10, TAVAN_IC + .22, H + .30, H + .30, LEDK, False)     # kubbeyi alttan yıkayan gizli ışık

halka("avize_alt", 1.86, 1.90, 3.86, 3.86, mal("avize", None, SICAK, 13), True); halka("avize_dis", 1.93, 1.93, 3.86, 3.98, ALTIN)
def disk(ad, r, z, m, asagi=False, n=96, ic=0):   # üstten görünüş uv
    V, U = [], []; adim = 24
    for j in range(adim + 1):
        q = ic + (r - ic) * j / adim
        for i in range(n): a = i / n * 2 * math.pi; V.append((q * math.cos(a), q * math.sin(a), z)); U.append((.5 + V[-1][0] / (2 * r), .5 + V[-1][1] / (2 * r)))
    F = [(j * n + i, (j + 1) * n + i, (j + 1) * n + (i + 1) % n, j * n + (i + 1) % n) for j in range(adim) for i in range(n)]
    if asagi: F = [q[::-1] for q in F]
    return orgu(ad, V, F, U, m)
zemin = disk("zemin", R, 0, MERMER, ic=.001)
tavan = disk("tavan", R, H, TAVAN, True, ic=TAVAN_IC)
kubbe_r = TAVAN_IC + .35
V, U, F = [], [], []; n, ad = 96, 24
for j in range(ad + 1):
    q = j / ad; r = kubbe_r * max(q, .001); z = H + .5 + 1.5 * math.sqrt(max(0, 1 - q * q))
    for i in range(n): a = i / n * 2 * math.pi; V.append((r * math.cos(a), r * math.sin(a), z)); U.append((.5 + .5 * q * math.cos(a), .5 + .5 * q * math.sin(a)))
F = [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(ad) for i in range(n)]
kubbe = orgu("kubbe", V, F, U, KUBBE)
halka("kaide_yan", 1.55, 1.55, .07, .42, MERMER); halka("kaide_led", 1.46, 1.46, .0, .07, LED)
kaide = disk("kaide_ust", 1.55, .42, MERMER, ic=.001)
o = np.load(os.path.join(KLASOR, "ortu.npz")); ortu = orgu("ortu", [tuple(p) for p in o["p"]], [tuple(int(i) for i in q) for q in o["f"]], None, KADIFE)
h = np.load(os.path.join(KLASOR, "heykel.npz")); heykel = orgu("heykel", [tuple(p) for p in h["p"]], [tuple(int(i) for i in q) for q in h["f"]], None, ALTIN)
for k in range(3):
    a = k * 2 * math.pi / 3 + .5
    isikla("orta", "SPOT", (3.4 * math.cos(a), 3.4 * math.sin(a), H + .35), (0, 0, .9), 700, SICAK, spot_size=math.radians(38), spot_blend=.7, shadow_soft_size=.06)

def pisir(ob, ad, w_, h_):
    im = bpy.data.images.new(ad, w_, h_, float_buffer=True, alpha=False); im.colorspace_settings.name = "Non-Color"
    for m in ob.data.materials:
        t = m.node_tree.nodes.new("ShaderNodeTexImage"); t.image = im; m.node_tree.nodes.active = t; t.select = True
    for x in bpy.data.objects: x.select_set(False)
    ob.select_set(True); bpy.context.view_layer.objects.active = ob
    bpy.ops.object.bake(type="DIFFUSE", target="IMAGE_TEXTURES")
    a = np.empty(w_ * h_ * 4, np.float32); im.pixels.foreach_get(a); a = a.reshape(h_, w_, 4)[..., :3]
    np.save(os.path.join(KLASOR, ad + ".npy"), a); print(ad, a.mean((0, 1)), a.max(), flush=True)
    for m in ob.data.materials: m.node_tree.nodes.remove(m.node_tree.nodes.active)
def kose(ob, ad):
    c = ob.data.color_attributes.new("isik", "FLOAT_COLOR", "POINT"); ob.data.color_attributes.active_color = c
    for x in bpy.data.objects: x.select_set(False)
    ob.select_set(True); bpy.context.view_layer.objects.active = ob
    bpy.ops.object.bake(type="DIFFUSE", target="VERTEX_COLORS")
    a = np.empty(len(ob.data.vertices) * 4, np.float32); c.data.foreach_get("color", a); a = a.reshape(-1, 4)[:, :3]; np.save(os.path.join(KLASOR, ad + ".npy"), a); print(ad, a.mean(0), flush=True)
if "duvar" in HANGI:
    for k, ad in ((0, "d_yatay"), (3, "d_genis"), (6, "d_dikey"), (9, "d_bos")): pisir(duvar[k], ad, 420, 500)
if "zemin" in HANGI: pisir(zemin, "zemin", 1024, 1024)
if "tavan" in HANGI: pisir(tavan, "tavan", 768, 768); pisir(kubbe, "kubbe", 256, 256)
if "kaide" in HANGI: pisir(kaide, "kaide", 256, 256)
if "ortu" in HANGI: kose(ortu, "ortu_isik")
if "bak" in HANGI:
    cam = bpy.data.cameras.new("c"); co = bpy.data.objects.new("c", cam); s.collection.objects.link(co); cam.lens = 20
    co.location = tuple(map(float, os.environ.get("KAM", "-6.2,-1.2,1.65").split(","))); co.rotation_mode = "QUATERNION"; co.rotation_quaternion = (Vector((3, .6, 1.75)) - co.location).to_track_quat("-Z", "Y")
    s.camera = co; s.render.resolution_x, s.render.resolution_y = 960, 540; s.view_settings.view_transform = "AgX"; s.render.filepath = os.path.join(KLASOR, "bak.png"); s.cycles.use_denoising = True; bpy.ops.render.render(write_still=True)
