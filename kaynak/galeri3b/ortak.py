"""Işık hesaplarının ortak parçaları: malzemeler, basit geometri, lamba ve pişirme."""
import bpy, numpy as np, os, math
from mathutils import Vector, Matrix
KLASOR = [None]
def baslat(sample, klasor):
    KLASOR[0] = klasor
    bpy.ops.wm.read_factory_settings(use_empty=True); s = bpy.context.scene
    s.render.engine = "CYCLES"; s.cycles.device = "CPU"; s.cycles.samples = sample; s.cycles.max_bounces = 5; s.cycles.use_denoising = False; s.cycles.sample_clamp_indirect = 6
    s.render.bake.use_pass_direct = True; s.render.bake.use_pass_indirect = True; s.render.bake.use_pass_color = False; s.render.bake.margin = 4
    w = bpy.data.worlds.new("w"); s.world = w; w.color = (0, 0, 0); return s
def mal(ad, renk, isi=None, guc=0):
    m = bpy.data.materials.new(ad); m.use_nodes = True; n = m.node_tree.nodes; n.clear()
    o = n.new("ShaderNodeOutputMaterial")
    if isi: e = n.new("ShaderNodeEmission"); e.inputs[0].default_value = (*isi, 1); e.inputs[1].default_value = guc; m.node_tree.links.new(e.outputs[0], o.inputs[0])
    else: d = n.new("ShaderNodeBsdfDiffuse"); d.inputs[0].default_value = (*renk, 1); m.node_tree.links.new(d.outputs[0], o.inputs[0])
    return m
def orgu(ad, V, F, uv, m):
    me = bpy.data.meshes.new(ad); me.from_pydata(V, [], F); me.update()
    if uv is not None:
        l = me.uv_layers.new(name="uv")
        for p in me.polygons:
            for li in p.loop_indices: l.data[li].uv = uv[me.loops[li].vertex_index]
    ob = bpy.data.objects.new(ad, me); bpy.context.scene.collection.objects.link(ob); me.materials.append(m)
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
def isikla(ad, tur, yer, hedef, guc, renk, **k):
    L = bpy.data.lights.new(ad, tur); L.energy = guc; L.color = renk
    for a, b in k.items(): setattr(L, a, b)
    o = bpy.data.objects.new(ad, L); bpy.context.scene.collection.objects.link(o); o.location = yer
    if hedef is not None: o.rotation_mode = "QUATERNION"; o.rotation_quaternion = (Vector(hedef) - Vector(yer)).to_track_quat("-Z", "Y")
    return o

def pisir(ob, ad, w_, h_):
    im = bpy.data.images.new(ad, w_, h_, float_buffer=True, alpha=False); im.colorspace_settings.name = "Non-Color"
    for m in ob.data.materials:
        t = m.node_tree.nodes.new("ShaderNodeTexImage"); t.image = im; m.node_tree.nodes.active = t; t.select = True
    for x in bpy.data.objects: x.select_set(False)
    ob.select_set(True); bpy.context.view_layer.objects.active = ob
    bpy.ops.object.bake(type="DIFFUSE", target="IMAGE_TEXTURES")
    a = np.empty(w_ * h_ * 4, np.float32); im.pixels.foreach_get(a); a = a.reshape(h_, w_, 4)[..., :3]
    np.save(os.path.join(KLASOR[0], ad + ".npy"), a); print(ad, a.mean((0, 1)), a.max(), flush=True)
    for m in ob.data.materials: m.node_tree.nodes.remove(m.node_tree.nodes.active)
