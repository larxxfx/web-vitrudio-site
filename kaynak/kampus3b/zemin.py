"""Zemini tepeden, bütün gölgelerle tek dokuya işler. zemin.py BLEND CIKTI [PIKSEL] [ORNEK]"""
import sys, bpy
bl, ck, px, orn = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]); E = 120
bpy.ops.wm.open_mainfile(filepath=bl); S = bpy.context.scene
GOR = ("zemin", "meydan", "meydan_halkalar", "yollar", "bordur", "dokuntu")
for o in S.objects:
    if o.type == "MESH" and o.name not in GOR: o.visible_camera = False
c = bpy.data.cameras.new("ust"); c.type = "ORTHO"; c.ortho_scale = 2 * E; c.clip_end = 500; k = bpy.data.objects.new("ust", c); k.location = (0, 0, 250); S.collection.objects.link(k); S.camera = k
r = S.render; r.engine = "CYCLES"; S.cycles.device = "CPU"; S.cycles.samples = orn; S.cycles.use_denoising = True; r.film_transparent = True; r.resolution_x = r.resolution_y = px; r.resolution_percentage = 100; r.image_settings.file_format = "PNG"; r.image_settings.color_mode = "RGBA"; r.filepath = ck; bpy.ops.render.render(write_still=True)
