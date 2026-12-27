"""Açılış sahnesi. python acilis.py CIKTI.png EN BOY ORNEK [--kare N] [--ekran ad] [--blend yol]"""
import sys, os, math, json, argparse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy, bmesh
from mathutils import Vector
import studyo as s, cihaz as c, malz as z
KL = "/home/claude/is/"
ap = argparse.ArgumentParser(); ap.add_argument("cikti"); ap.add_argument("en", type=int); ap.add_argument("boy", type=int); ap.add_argument("ornek", type=int)
ap.add_argument("--aci", type=float, default=0); ap.add_argument("--ekran"); ap.add_argument("--blend"); ap.add_argument("--yakin", action="store_true"); ap.add_argument("--kareler"); ap.add_argument("--kirp"); ap.add_argument("--bos", action="store_true")
A = ap.parse_args()
sc = s.temiz_sahne(); col = sc.collection
m = c.malzemeler()

# --- Döner tabla: ince mermer disk, pirinç çember
import kam
mer = z.mermer("Mermer", olcek=1.1); pr = z.pirinc("Pirinc")
tabla = bpy.data.objects.new("Tabla", None); col.objects.link(tabla)
R = .238; UZ = .020
t2 = s.donel("Mermer disk", [(0, .004), (R-.005, .004), (R-.0012, .0052), (R, .008), (R, .0165), (R-.0012, .0189), (R-.004, UZ), (0, UZ)], 180); s.ata(t2, mer)
hal = s.donel("Pirinc cember", [(R-.012, 0), (R-.006, 0), (R-.005, .001), (R-.005, .0045), (R-.012, .0045)], 160); s.ata(hal, pr)
PC, pk, _, mn = c.dizustu(m, KL+"font/Inter-500.ttf", 112, A.ekran and f"{KL}doku/{A.ekran}-pc.png", 1.5)
PC.location = (-.028, .030, UZ); PC.rotation_euler.z = math.radians(-15)
TL, tk, _ = c.telefon(m, A.ekran and f"{KL}doku/{A.ekran}-tel.png", 1.5)
yuva = c.loft("Yuva", [(.052, .030, .005, 0), (.054, .032, .006, .0006), (.054, .032, .006, .0072), (.0528, .0308, .0054, .0080)], mat=pr)
for o, dz in ((yuva, 0), (TL, .0048)): o.location = (.158, -.112, UZ+dz); o.rotation_euler.z = math.radians(-24)
TL.rotation_euler.x = math.radians(-12)
zil = bpy.data.objects.new("Zil", None); col.objects.link(zil); zp = []
zp.append(s.ata(s.donel("Zil taban", [(0, 0), (.030, 0), (.0315, .0012), (.0315, .004), (.030, .0055), (.012, .007), (0, .007)], 96), z.ahsap("Zil ahsap", "#4A2416", "#1E0C07", 3)))
zp.append(s.ata(s.donel("Zil can", [(.0275, .0095), (.0282, .0090), (.0285, .0100), (.0272, .0150), (.0240, .0215), (.0185, .0265), (.0110, .0296), (.0040, .0306), (0, .0307), (0, .0299), (.0040, .0298), (.0108, .0288), (.0180, .0258), (.0234, .0210), (.0265, .0147), (.0275, .0095)], 128), z.pirinc("Zil pirinc", "#D6A968", .14, .2)))
zp.append(s.ata(s.donel("Zil dugme", [(0, .0300), (.0052, .0300), (.0056, .0312), (.0040, .0330), (.0022, .0338), (.0020, .0372), (.0042, .0378), (.0062, .0392), (.0064, .0410), (.0050, .0428), (.0022, .0438), (0, .0440)], 64), pr))
for o in zp: o.parent = zil
zil.location = (-.150, -.140, UZ); zil.scale = (.82,)*3
for o in (t2, hal, PC, TL, yuva, zil): o.parent = tabla

# --- Tezgâh ve fon
tz = s.kutu("Tezgah", (5, 1.7, .05), (0, .10, -.025), .005); s.ata(tz, z.ahsap("Tezgah ceviz", "#5A3420", "#24110A", .8, .30, "X", .45))
cam = kam.kur(sc, 16); bpy.context.view_layer.update()
def fon(uz):
    """Bulanık dükkânı kameranın görüş dikdörtgenine tam oturtur."""
    f = [Vector(p) for p in cam.data.view_frame(scene=sc)]; oran = 1.0; v = []
    for p in f: p = p*(uz/-p.z); v.append(cam.matrix_world@p)
    me = bpy.data.meshes.new("Fon"); me.from_pydata(v, [], [(0, 1, 2, 3)]); uv = me.uv_layers.new(name="UV")
    for l, q in zip(uv.data, ((1, 1), (1, 0), (0, 0), (0, 1))): l.uv = q
    mt = bpy.data.materials.new("Fon"); mt.use_nodes = True; N = mt.node_tree.nodes; L = mt.node_tree.links; N.clear()
    e = N.new("ShaderNodeEmission"); o = N.new("ShaderNodeOutputMaterial"); i = N.new("ShaderNodeTexImage"); i.image = bpy.data.images.load(KL+"doku/arka.exr"); i.extension = "EXTEND"
    L.new(i.outputs[0], e.inputs[0]); L.new(e.outputs[0], o.inputs[0]); e.inputs[1].default_value = 1.25; me.materials.append(mt)
    b = bpy.data.objects.new("Fon", me); col.objects.link(b); b.visible_shadow = False
sc.render.resolution_x, sc.render.resolution_y = A.en, A.boy
fon(3.2)

# --- Işık: önden yumuşak, soldan sıcak, arkadan iki kenar ışığı; ekran da masayı aydınlatır
w = sc.world; w.use_nodes = True; bg = next(n for n in w.node_tree.nodes if n.type == "BACKGROUND"); bg.inputs[0].default_value = s.renk("#3A2422"); bg.inputs[1].default_value = .30
z.alan("Ana", (-.75, -.75, .95), (0, -.02, .05), .6, 9, "#FFE2C4", .6, yansima=False)
ks = z.alan("Kenar sol", (-.62, .55, .42), (-.05, .03, .14), .16, 7.5, "#FFC68A", .6); ks.light_linking.receiver_collection = bpy.data.collections["PC"]
z.alan("Ust serit", (-.15, -.35, 1.1), (0, 0, 0), .9, 4, "#FFE9D6", .10)
z.alan("Kenar sag", (.60, .60, .46), (.05, .03, .13), .16, 9, "#FFD9B0", .6)
z.alan("Sag serit", (.95, -.50, .40), (.05, 0, .08), .22, 3.2, "#FFD5B2", .8)
ty = z.alan("Tabla yansimasi", (.05, .75, .42), (0, 0, .03), .75, 2.1, "#FFE4CC", .34); ty.visible_diffuse = False; ty.light_linking.receiver_collection = bpy.data.collections["PC"]
if A.bos:
    for o in (PC, TL, yuva, zil): o.hide_render = True
# Ekran kapalıyken (sayfada görüntü bindirilecek) ışığı yine masaya düşsün: kameraya siyah, çevreye ışıklı
if not A.ekran:
    for ad in ("PC ekran", "TEL ekran"):
        N, L, B = c.dugum(bpy.data.materials[ad]); lp = N.new("ShaderNodeLightPath"); k = N.new("ShaderNodeMath"); k.operation = "MULTIPLY_ADD"; k.inputs[1].default_value = -1.0; k.inputs[2].default_value = 1.0
        L.new(lp.outputs["Is Camera Ray"], k.inputs[0]); L.new(k.outputs[0], B.inputs["Emission Strength"]); B.inputs["Emission Color"].default_value = s.renk("#FFE2C8")
s.render_ayar(A.en, A.boy, A.ornek, "AgX - Medium High Contrast"); sc.view_settings.exposure = .25
sc.cycles.max_bounces = 7; sc.cycles.diffuse_bounces = 3; sc.cycles.glossy_bounces = 5; sc.cycles.caustics_reflective = sc.cycles.caustics_refractive = False; sc.cycles.adaptive_threshold = .02
sc.render.use_persistent_data = True

def koseler():
    bpy.context.view_layer.update(); from bpy_extras.object_utils import world_to_camera_view as w2
    return {a: [[round(q.x, 6), round(1-q.y, 6)] for q in (w2(sc, cam, k.matrix_world.translation) for k in ks)] for a, ks in (("pc", pk), ("tel", tk))}
if A.kirp:
    x0, y0, x1, y1 = map(float, A.kirp.split(",")); r = sc.render; r.use_border = r.use_crop_to_border = True; r.border_min_x, r.border_max_x, r.border_min_y, r.border_max_y = x0, x1, 1-y1, 1-y0
if A.blend: s.kaydet(A.blend)
import time
if A.kareler:  # "bas,son,adet": tabla döner, her kare ayrı dosya
    b, e, n = A.kareler.split(","); b, e, n = float(b), float(e), int(n); os.makedirs(A.cikti, exist_ok=True); K = []
    for i in range(n):
        a = b+(e-b)*i/(n-1); tabla.rotation_euler.z = math.radians(a); K.append({"aci": a, **koseler()}); json.dump(K, open(A.cikti+"/koseler.json", "w"))
        y = f"{A.cikti}/{i:03d}.png"
        if os.path.exists(y): continue
        t = time.time(); s.render(y); print(i, round(a, 2), round(time.time()-t, 1), flush=True)
else:
    tabla.rotation_euler.z = math.radians(A.aci); t = time.time(); print(s.render(A.cikti), round(time.time()-t, 1), json.dumps(koseler()))
