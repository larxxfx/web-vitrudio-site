"""Ağaçları sabit güneşle her yönden küçük resimlere çeker (yöne göre değişen ağaç kartları). agac.py BLEND KLASOR"""
import sys, os, math, json, bpy
from mathutils import Vector as V
bl, ck = sys.argv[1:3]; bpy.ops.wm.open_mainfile(filepath=bl); S = bpy.context.scene; YUK = math.radians(22)
TUR = [("agac_bordo_0", 16, 208, 208), ("agac_bordo_2", 16, 208, 208), ("agac_bordo_4", 16, 208, 208), ("agac_sonbahar", 16, 208, 208), ("selvi_0", 16, 104, 208), ("cali_koyu", 8, 104, 104), ("cali_bordo", 8, 104, 104)]
ag = {t[0]: bpy.data.meshes[t[0]] for t in TUR}
for o in list(S.objects):
    if not (o.type == "LIGHT" and o.data.type == "SUN"): bpy.data.objects.remove(o)
c = bpy.data.cameras.new("k"); c.type = "ORTHO"; c.clip_end = 300; k = bpy.data.objects.new("k", c); S.collection.objects.link(k); S.camera = k
r = S.render; r.engine = "CYCLES"; S.cycles.device = "CPU"; S.cycles.samples = 40; S.cycles.use_denoising = False; r.film_transparent = True; r.resolution_percentage = 100; r.image_settings.file_format = "PNG"; r.image_settings.color_mode = "RGBA"; r.use_persistent_data = True; bil = {}
for ad, n, w, h in TUR:
    o = bpy.data.objects.new(ad, ag[ad]); S.collection.objects.link(o); vs = [v.co for v in ag[ad].vertices]; R = sorted(math.hypot(v.x, v.y) for v in vs)[int(len(vs) * .998)]; H = sorted(v.z for v in vs)[int(len(vs) * .9995)]
    en = 2 * R * 1.04; boy = (H * math.cos(YUK) + 2 * R * math.sin(YUK)) * 1.03; side = max(boy, en * h / w); c.ortho_scale = side; r.resolution_x, r.resolution_y = w, h; bil[ad] = {"n": n, "w": side * w / h, "h": side, "orta": H / 2, "yuk": H, "r": R}
    for i in range(n):
        a = math.tau * i / n; d = V((math.cos(a) * math.cos(YUK), math.sin(a) * math.cos(YUK), math.sin(YUK))); k.location = V((0, 0, H / 2)) + d * 100; k.rotation_euler = d.to_track_quat("Z", "Y").to_euler()
        r.filepath = os.path.join(ck, f"{ad}-{i:02d}.png"); bpy.ops.render.render(write_still=True)
    bpy.data.objects.remove(o)
json.dump(bil, open(os.path.join(ck, "agac.json"), "w")); print("BITTI", bil)
