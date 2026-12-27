"""salon.py'nin web katmanları (MOD). arka: öndekiler kameraya gizli, gölge ve ışıkları yerinde. pay: dört ışık grubunun payı, tek RGBA. yakinN: N. kemerin önünden görünüş. orgu: sayfadaki sahnenin sade ağı."""
import bpy, math, os, json, struct
from mathutils import Matrix, Vector as V
def yap(mod, ck, g):
    S = bpy.context.scene; ONDE, Ts, ciz = g["ONDE"], g["Ts"], g["ciz"]; kam = S.camera
    if mod == "arka":
        for o in ONDE: o.visible_camera = False
        ciz(ck)
    elif mod.startswith("pay"):
        import numpy as np
        if mod == "payarka":
            for o in ONDE: o.visible_camera = False
        gr = {"tepe": lambda n: n in ("tepe", "on"), "masa": lambda n: n == "l" or n.startswith("l."), "alt": lambda n: n[0] == "r" and n[1:].lstrip("-").isdigit(), "ust": lambda n: n[0] == "u" and n[1:].lstrip("-").isdigit()}; L = [o for o in S.objects if o.type == "LIGHT"]; gu = {o.name: o.data.energy for o in L}
        em = [m for m in bpy.data.materials if m.name.startswith("isik") and m.use_nodes and "Principled BSDF" in m.node_tree.nodes]; ge = {m.name: m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value for m in em}; bg = S.world.node_tree.nodes["Background"].inputs[1]; b0 = bg.default_value
        S.render.image_settings.file_format = "OPEN_EXR"; S.render.image_settings.color_depth = "32"; S.view_settings.view_transform = "Raw"; S.view_settings.look = "None"; S.view_settings.exposure = 0; A = []
        for ad, f in gr.items():
            for o in L: o.data.energy = gu[o.name] if f(o.name) else 0
            for m in em: m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = ge[m.name] if (ge[m.name] < 5 and ad == "masa") or (ge[m.name] >= 5 and ad == "alt") else 0
            bg.default_value = b0 if ad == "tepe" else 0; y = ck.replace(".png", f"-{ad}.exr"); ciz(y); im = bpy.data.images.load(y, check_existing=False); im.colorspace_settings.name = "Non-Color"; w, h = im.size; p = np.empty(w * h * 4, "f4"); im.pixels.foreach_get(p); p = p.reshape(h, w, 4)[::-1]; A.append(p[..., 0] * .2126 + p[..., 1] * .7152 + p[..., 2] * .0722)
        A = np.stack(A, 2); np.save(ck.replace(".png", ".npy"), A)
    elif mod.startswith("yakin"):
        k = int(mod[5:]) - 2; T = Ts[k]
        for o in ONDE:
            if not o.name.startswith(("sutun", "korkuluk")): o.visible_camera = False
        y = T @ V((0, -3.45, 1.72)); h = T @ V((0, 0, 1.78)); kam.location = y; kam.rotation_euler = (h - y).to_track_quat("-Z", "Y").to_euler(); kam.data.lens = 24; ciz(ck); json.dump(kamera(kam), open(ck.replace(".png", ".json"), "w"))
    elif mod == "orgu":
        J = {"kamera": kamera(kam), "kat": {}, "T": {k + 2: [list(r) for r in Ts[k]] for k in range(-2, 3)}, "cilt": [[k + 2, round(x, 4), round(y, 4), round(z, 4), round(w, 4), round(h, 4)] for k, kat, x, y, z, w, h in g["CILT"] if kat == 0 and abs(k) < 3]}; B = b""
        for ad, L in (("arka", [o for o in S.objects if o.type == "MESH" and o not in ONDE and o.name != "Cylinder"]), ("on", ONDE)):
            P, I, n = [], [], 0; dg = bpy.context.evaluated_depsgraph_get()
            for o in L:
                if o.name.startswith(("sutun", "korkuluk")) or True:
                    me = o.data; me.calc_loop_triangles(); M = o.matrix_world; yk = ad == "on" and o.data.materials and any(m and m.name.startswith("hrt") for m in o.data.materials)
                    if yk: J["kure"] = [list(M @ V(v.co)) for v in me.vertices][:0] or merkez(o); continue
                    for v in me.vertices: q = M @ v.co; P += [q.x, q.y, q.z]
                    for t in me.loop_triangles: I += [n + a for a in t.vertices]
                    n += len(me.vertices)
            J["kat"][ad] = [n, len(I)]; mn = [min(P[i::3]) for i in range(3)]; ol = max(max(P[i::3]) - mn[i] for i in range(3)); J["kat"][ad] += [mn, ol]; B += struct.pack(f"<{len(P)}H", *[round((p - mn[i % 3]) / ol * 65535) for i, p in enumerate(P)]) + (b"" if len(P) % 2 == 0 else b"\0\0") + struct.pack(f"<{len(I)}I", *I)
        json.dump(J, open(ck.replace(".png", ".json"), "w")); open(ck.replace(".png", ".bin"), "wb").write(B); print("ORGU", {a: b[:2] for a, b in J["kat"].items()}, len(B) // 1024, "KB", len(J["cilt"]), "cilt")
def merkez(o):
    P = [o.matrix_world @ v.co for v in o.data.vertices]; c = sum(P, V((0, 0, 0))) / len(P); return [list(c), max((p - c).length for p in P)]
def kamera(k):
    S = bpy.context.scene; bpy.context.view_layer.update(); r = S.render; P = k.calc_matrix_camera(bpy.context.evaluated_depsgraph_get(), x=r.resolution_x, y=r.resolution_y); M = P @ k.matrix_world.inverted(); return {"vp": [list(q) for q in M], "yer": list(k.location), "yon": list(k.matrix_world.to_3x3() @ V((0, 0, -1))), "vfov": 2 * math.degrees(math.atan(1 / P[1][1]))}
