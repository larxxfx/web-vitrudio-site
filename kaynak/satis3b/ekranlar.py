"""Ekrandaki yazıyı gürültü gidermenin eritmesine bırakmaz: çekimden sonra gerçek ekran görüntüsünü aynı yere keskin oturtur.
Blender içinde: kaydet(yol) köşe dönüşümlerini ve görünürlük maskesini yazar. Dışarıda: keskin(kare) uygular."""
import json, os
_im = {}
def kaydet(yol, en, boy, suz=None):
    """suz(nesne): yalnızca bu ekranlar (en çok üç). Birden çok kez çağrılabilir."""
    import bpy, numpy as np
    from bpy_extras.object_utils import world_to_camera_view as w2
    sc = bpy.context.scene; bpy.context.view_layer.update(); L = []; renk = [(1, 0, 0, 1), (0, 1, 0, 1), (0, 0, 1, 1)]; hedef = {}
    for o in bpy.data.objects:
        if o.type != "MESH" or "ekran" not in o.name.lower() or o.hide_render or not o.data.uv_layers: continue
        im = None if o.name in _im else next((n.image for m in o.data.materials if m and m.use_nodes for n in m.node_tree.nodes if n.type == "TEX_IMAGE" and n.image), None)
        if im: _im[o.name] = im
        im = _im.get(o.name)
        if not im or (suz and not suz(o)): continue
        P = {}
        for lp, uv in zip(o.data.loops, o.data.uv_layers[0].data): P.setdefault(lp.vertex_index, uv.uv[:])
        A = []
        for i, (u, v) in P.items():
            q = w2(sc, sc.camera, o.matrix_world@o.data.vertices[i].co); x, y = q.x*en, (1-q.y)*boy; v = 1-v
            A += [[x, y, 1, 0, 0, 0, -u*x, -u*y, -u], [0, 0, 0, x, y, 1, -v*x, -v*y, -v]]
        _, _, V = np.linalg.svd(np.array(A)/[en, boy, 1, en, boy, 1, en, boy, 1]); h = V[-1]/[en, boy, 1, en, boy, 1, en, boy, 1]
        hedef[o.name] = len(L); L.append({"ad": o.name, "gorsel": bpy.path.abspath(im.filepath), "h": (h/h[8]).tolist()})
    if not L: return
    def isik(ad, c):
        m = bpy.data.materials.new(ad); m.use_nodes = True; N = m.node_tree.nodes; N.clear(); e = N.new("ShaderNodeEmission"); e.inputs[0].default_value = c; m.node_tree.links.new(e.outputs[0], N.new("ShaderNodeOutputMaterial").inputs[0]); return m
    kara = isik("kara", (0, 0, 0, 1)); mr = [isik(f"m{i}", c) for i, c in enumerate(renk)]
    for o in bpy.data.objects:
        if o.type in ("MESH", "CURVE", "FONT"):
            # cam gibi saydam örtüler maskeyi kapatmasın
            if o.data.materials and any(m and (m.name.startswith("Cam") or "cami" in m.name.lower()) for m in o.data.materials): o.hide_render = True; continue
            y = mr[hedef[o.name]] if o.name in hedef else kara
            if len(o.data.materials):
                for i in range(len(o.data.materials)): o.data.materials[i] = y
            else: o.data.materials.append(y)
        elif o.type == "LIGHT": o.hide_render = True
    b = next(n for n in sc.world.node_tree.nodes if n.type == "BACKGROUND"); b.inputs[1].default_value = 0
    sc.cycles.samples = 24; sc.cycles.use_denoising = False; sc.cycles.max_bounces = 0; sc.view_settings.view_transform = "Raw"; sc.view_settings.look = "None"; sc.view_settings.exposure = 0; sc.view_settings.gamma = 1
    sc.use_nodes = False; sc.render.resolution_x, sc.render.resolution_y = en, boy; sc.render.filepath = yol+"-maske.png"; bpy.ops.render.render(write_still=True); json.dump(L, open(yol+"-ekran.json", "w"))
def bulanik(a, r):
    import numpy as np
    r = max(1, int(r))
    for _ in range(3):
        for ek in (0, 1):
            q = np.pad(a, [(r+1, r) if i == ek else (0, 0) for i in range(3)], mode="edge").cumsum(ek); n = q.shape[ek]
            a = (q.take(range(2*r+1, n), ek)-q.take(range(0, n-2*r-1), ek))/(2*r+1)
    return a
def keskin(kare):
    import numpy as np
    from PIL import Image, ImageFilter
    yol = kare[:-4]; b = Image.open(kare).convert("RGB")
    if not os.path.exists(yol+"-ekran.json"): return b
    W, H = b.size; S = 2; lin = lambda a: (a/255.)**2.2; bl = bulanik
    o = lin(np.asarray(b, float)); M = np.asarray(Image.open(yol+"-maske.png").convert("RGB"), float)/255
    for i, e in enumerate(json.load(open(yol+"-ekran.json"))):
        im = Image.open(e["gorsel"]).convert("RGB"); w, h = im.size; k = e["h"]; m = M[..., i:i+1]
        if m.max() < .1: continue
        c = [k[0]*w/S, k[1]*w/S, k[2]*w, k[3]*h/S, k[4]*h/S, k[5]*h, k[6]/S, k[7]/S]
        t = lin(np.asarray(im.transform((W*S, H*S), Image.PERSPECTIVE, c, Image.BICUBIC).resize((W, H), Image.LANCZOS), float)); r = W/70; my = bl(m, r)+1e-4; mk = np.clip((m-.98)/.02, 0, 1); my2 = bl(mk, r)+1e-4
        oran = np.clip((bl(o*mk, r)/my2+.004)/(bl(t*mk, r)/my2+.004), .15, 4); o = o*(1-m)+t*oran*m
    return Image.fromarray(((np.clip(o, 0, 1)**(1/2.2))*255+.5).astype("uint8"))
