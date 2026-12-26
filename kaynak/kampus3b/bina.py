"""Binaların ışığını pişirir. Geniş yüzler ortak ışık dokusuna, ince parçalar köşe rengine. bina.py BLEND KLASOR PIKSEL ORNEK
Çıktı: isik.png, bina.npz (paketle.py GLB'ye çevirir)"""
import sys, os, math, json, time
import numpy as np, bpy, bmesh
from mathutils import Vector as V
from mathutils.bvhtree import BVHTree
bl, ck, PX, ORN = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]); t0 = time.time()
bpy.ops.wm.open_mainfile(filepath=bl); S = bpy.context.scene; sah = json.load(open(os.path.join(os.path.dirname(bl), "sahne.json")))
KANAL = {"tas": 1, "tas_alt": 1, "cati": 2, "tas_acik": 3, "kursun": 3, "doseme_acik": 3, "sancak": 3}
S.view_settings.view_transform = "AgX"; S.view_settings.look = "AgX - Medium High Contrast"; S.view_settings.exposure = 1.1; KOSE = "yalniz-kose" in sys.argv
BINA = [o for o in bpy.data.collections["Binalar"].objects]; ESYA = [o for o in bpy.data.collections["Peyzaj"].objects if o.name.startswith(("cesme", "banklar", "fener"))]
adlar = [o.name for o in BINA] + ["esya"]; kova = {k: dict(v=[], f=[], uv=[], mat=[], bid=[], n=0) for k in ("lm", "vc", "cam", "logo")}
for o in BINA + ESYA:
    me = o.data; M = o.matrix_world; b = adlar.index(o.name) if o in BINA else len(adlar) - 1; ml = [m.name for m in me.materials]; vs = [M @ v.co for v in me.vertices]; uv = me.uv_layers[0].data; es = {k: {} for k in kova}
    for p in me.polygons:
        m = ml[p.material_index]; q = [vs[i] for i in p.vertices]; uz = max((q[i] - q[i - 1]).length for i in range(len(q))); gen = p.area / max(uz, 1e-6)
        k = "cam" if m == "sera_cam" else "logo" if m == "logo" else "lm" if (m in ("tas", "tas_alt", "cati") and gen >= .35) or (m in ("tas_acik", "kursun", "doseme_acik", "su", "sancak") and gen >= 1.2) else "vc"
        K = kova[k]; e = es[k]; f = []
        for i in p.vertices:
            if i not in e: e[i] = K["n"]; K["n"] += 1; K["v"].append(tuple(vs[i]))
            f.append(e[i])
        K["f"].append(f); K["uv"] += [tuple(uv[l].uv) for l in p.loop_indices]; K["mat"].append(m); K["bid"].append(b)
for o in BINA + ESYA: bpy.data.objects.remove(o)
def kur(ad, K):
    me = bpy.data.meshes.new(ad); me.from_pydata(K["v"], [], K["f"]); ms = sorted(set(K["mat"]))
    for m in ms: me.materials.append(bpy.data.materials[m])
    me.polygons.foreach_set("material_index", [ms.index(m) for m in K["mat"]]); u = me.uv_layers.new(name="UV"); u.data.foreach_set("uv", [c for q in K["uv"] for c in q])
    me.polygons.foreach_set("use_smooth", [True] * len(me.polygons)); me.set_sharp_from_angle(angle=math.radians(32)); ob = bpy.data.objects.new(ad, me); S.collection.objects.link(ob); return ob
O = {k: kur(k, K) for k, K in kova.items()}; print("ayrildi", {k: len(K["f"]) for k, K in kova.items()}, round(time.time() - t0))
for m in bpy.data.materials:                                                     # taş deseni web'de ayrı dokudan gelir; pişerken blok rengi ortalamada kalır
    for n in m.node_tree.nodes:
        if n.type == "TEX_BRICK":
            a, b = n.inputs["Color1"].default_value, n.inputs["Color2"].default_value; c = tuple((x + y) / 2 for x, y in zip(a, b)); n.inputs["Color1"].default_value = n.inputs["Color2"].default_value = n.inputs["Mortar"].default_value = c
        if n.type == "BUMP" and m.name in KANAL: n.inputs["Strength"].default_value = 0
        if n.type == "AMBIENT_OCCLUSION": n.samples = 6
S.render.engine = "CYCLES"; S.cycles.device = "CPU"; S.cycles.use_adaptive_sampling = True; S.cycles.use_denoising = False
# --- ışık dokusu düzeni
def sec(o): bpy.ops.object.select_all(action="DESELECT"); o.select_set(True); bpy.context.view_layer.objects.active = o
if KOSE: u = np.load(os.path.join(ck, "bina.npz"))["lm_uv1"]
else:
    lm = O["lm"]; lm.data.uv_layers.new(name="LM"); lm.data.uv_layers["LM"].active = True; sec(lm); bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.select_all(action="SELECT")
    bpy.ops.uv.smart_project(angle_limit=math.radians(50), island_margin=0, area_weight=0, correct_aspect=False, scale_to_bounds=False); bpy.ops.uv.select_all(action="SELECT"); bpy.ops.uv.average_islands_scale(); bpy.ops.uv.pack_islands(rotate=True, rotate_method="CARDINAL", margin_method="FRACTION", margin=1.6 / PX, shape_method="AABB"); bpy.ops.object.mode_set(mode="OBJECT"); print("uv", round(time.time() - t0))
    u = np.empty(len(lm.data.loops) * 2, "f4"); lm.data.uv_layers["LM"].data.foreach_get("uv", u); u = u.reshape(-1, 2)
    sh = 0; ar = 0
    for p in lm.data.polygons: q = u[list(p.loop_indices)]; x, y = q[:, 0], q[:, 1]; sh += abs(np.dot(x, np.roll(y, 1)) - np.dot(y, np.roll(x, 1))) / 2; ar += p.area
    print("doluluk", round(sh, 3), "alan", round(ar), "piksel/m", round(math.sqrt(sh / ar) * PX, 1), "uv sinir", u.min(), u.max())
    im = bpy.data.images.new("isik", PX, PX, float_buffer=True)
    for m in lm.data.materials: n = m.node_tree.nodes.new("ShaderNodeTexImage"); n.image = im; m.node_tree.nodes.active = n
    S.render.engine = "CYCLES"; S.cycles.device = "CPU"; S.cycles.samples = ORN; S.cycles.use_adaptive_sampling = True; S.cycles.use_denoising = False
    bpy.ops.object.bake(type="COMBINED", target="IMAGE_TEXTURES", margin=3, margin_type="EXTEND", use_clear=True); print("doku pisti", round(time.time() - t0))
    S.render.image_settings.file_format = "PNG"; S.render.image_settings.color_mode = "RGB"; im.save_render(os.path.join(ck, "isik.png"), scene=S)
# --- köşe rengi
vc = O["vc"]; me = vc.data; n = len(me.loops); li = np.empty(n, "i4"); me.loops.foreach_get("vertex_index", li); co = np.empty(len(me.vertices) * 3, "f4"); me.vertices.foreach_get("co", co); co = co.reshape(-1, 3); ls = np.array([p.loop_total for p in me.polygons]); yu = np.repeat(np.arange(len(ls)), ls); fn = np.empty(len(ls) * 3, "f4"); me.polygons.foreach_get("normal", fn); fn = fn.reshape(-1, 3)
p = co[li]; mrk = np.zeros((len(ls), 3)); np.add.at(mrk, yu, p); mrk /= ls[:, None]; uzk = np.linalg.norm(mrk[yu] - p, axis=1)[:, None]; q = p + (mrk[yu] - p) * np.clip(.36 / np.maximum(uzk, 1e-6), .16, .3) + fn[yu] * .004
m2 = bpy.data.meshes.new("vc2"); m2.from_pydata(q.tolist(), [], np.split(np.arange(n), np.cumsum(ls)[:-1])); [m2.materials.append(m) for m in me.materials]; mi = np.empty(len(ls), "i4"); me.polygons.foreach_get("material_index", mi); m2.polygons.foreach_set("material_index", mi); uu = np.empty(n * 2, "f4"); me.uv_layers["UV"].data.foreach_get("uv", uu); m2.uv_layers.new(name="UV").data.foreach_set("uv", uu)
v2 = bpy.data.objects.new("vc2", m2); S.collection.objects.link(v2); vc.hide_render = False; ca = m2.color_attributes.new("Renk", "FLOAT_COLOR", "CORNER"); m2.color_attributes.active_color = ca; sec(v2); S.cycles.samples = ORN * 3; bpy.ops.object.bake(type="COMBINED", target="VERTEX_COLORS"); print("kose pisti", round(time.time() - t0))
def gorunum(c):                                                                  # doğrusal renk -> sahnenin ekran görünümü
    n = len(c); w = 1024; h = math.ceil(n / w); a = np.ones((h * w, 4), "f4"); a[:n, :3] = c[:, :3]; i = bpy.data.images.new("g", w, h, float_buffer=True); i.pixels.foreach_set(a.ravel()); y = os.path.join(ck, "_g.png"); i.save_render(y, scene=S)
    j = bpy.data.images.load(y, check_existing=False); j.colorspace_settings.name = "Non-Color"; b = np.empty(h * w * 4, "f4"); j.pixels.foreach_get(b); return b.reshape(-1, 4)[:n, :3]
c = np.empty(n * 4, "f4"); ca.data.foreach_get("color", c); c = c.reshape(-1, 4).astype("f8")
nk = np.round(fn[yu] * 2.2).astype(int); T0 = np.zeros_like(c); K_ = {}                          # aynı köşede yönü yakın yüzler (sütun, kubbe) ortalanır, keskin kenarlar ayrı kalır
sira = np.argsort(li, kind="stable"); bas = np.r_[0, np.where(np.diff(li[sira]))[0] + 1, n]
for a_, b_ in zip(bas, bas[1:]):
    g = sira[a_:b_]; N_ = fn[yu[g]]; w = (N_ @ N_.T > .86).astype(float); T0[g] = w @ c[g] / w.sum(1)[:, None]
c = gorunum(T0.astype("f4"))
# --- ağaç ve çit gölgesi: güneşe giden ışın binaya çarpıyor mu
bm = bmesh.new(); [bm.from_mesh(O[k].data) for k in ("lm", "vc")]; T = BVHTree.FromBMesh(bm); G = V(sah["gunes"])
def gun(x, y, z, r): return sum(T.ray_cast(V((x + a * r, y + b * r, z + c_ * r)), G, 200)[0] is None for a, b, c_ in ((0, 0, 0), (.6, 0, 0), (-.6, 0, 0), (0, .6, 0), (0, -.6, 0), (0, 0, .7), (0, 0, -.7))) / 7
ag = []
for ad, x, y, o in sah["dikim"]: z = 6 * o if ad.startswith(("agac", "selvi")) else .5; ag.append([x, y, o, gun(x, y, z, 3 * o if ad.startswith("agac") else .7)])
cit = [[[*p, gun(p[0], p[1], 1.0, .1)] for p in q] for q in sah["cit"]]
def dizi(K, o): return dict(v=np.array(K["v"], "f4"), ls=np.array([len(f) for f in K["f"]]), li=np.array([i for f in K["f"] for i in f]), uv=np.array(K["uv"], "f4"), kn=np.array([KANAL.get(m, 0) for m in K["mat"]]), bid=np.array(K["bid"]))
out = {}
for k in O:
    for a, b in dizi(kova[k], O[k]).items(): out[f"{k}_{a}"] = b
out["lm_uv1"] = u; out["vc_renk"] = c; np.savez_compressed(os.path.join(ck, "bina.npz"), **out)
json.dump({"adlar": adlar, "agac": [[a[0], *b] for a, b in zip(sah["dikim"], ag)], "cit": cit, "bina": sah["bina"]}, open(os.path.join(ck, "bina.json"), "w")); print("BITTI", round(time.time() - t0))
