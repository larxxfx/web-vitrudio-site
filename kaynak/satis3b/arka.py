"""Açılışın arka planı: akşam ışığında bir dükkân. Ayrı ve çok bulanık çekilir, ana sahneye fon olur."""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy
from mathutils import Vector
import studyo as s, malz as z, kam
en, boy, ornek, yol = int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), sys.argv[1]
sc = s.temiz_sahne(); random.seed(5)
dv = z.siva("Duvar", "#3E1A26", "#2A0F19", .25, .6); ah = z.ahsap("Raf", "#6B3E22", "#2E160B", .5); pr = z.pirinc("Pirinc")
YD = 3.3
s.ata(s.kutu("Duvar", (12, .1, 5), (0, YD, 1)), dv)
s.ata(s.kutu("Zemin", (12, 8, .1), (0, 1, -.95)), z.ahsap("Parke", "#4A2A18", "#201008", .4))
# Raflar ve üstündekiler
renkler = ["#E7DAC4", "#B98A4C", "#6E7F3C", "#8E2436", "#D8C7A8", "#3F5A4A", "#C9A06A"]
mats = [s.malzeme(f"Urun{i}", r, 0, .35, **{"Coat Weight": .5}) for i, r in enumerate(renkler)]
cm = [s.cam(f"Cam{i}", r, .03) for i, r in enumerate(("#E8D9A0", "#A9B86A", "#D9A35A"))]
def urun(x, y, zz, k):
    t = random.random()
    if t < .4: o = s.donel("sise", [(0, 0), (.036, 0), (.038, .01), (.038, .17), (.014, .215), (.013, .275), (0, .275)], 40, (x, y, zz)); s.ata(o, random.choice(cm+mats))
    elif t < .75: o = s.donel("kavanoz", [(0, 0), (.05, 0), (.055, .01), (.055, .12), (.045, .135), (.045, .155), (0, .155)], 40, (x, y, zz)); s.ata(o, random.choice(mats+cm))
    else: o = s.kutu("kutu", (.11, .11, random.uniform(.12, .22)), (x, y, zz+.08), .003); s.ata(o, random.choice(mats))
for x0, x1, zs in ((-.15, 1.25, (.02, .46, .90)), (-2.3, -.95, (.02, .46, .90))):
    for zz in zs:
        s.ata(s.kutu("Raf", (x1-x0, .26, .035), ((x0+x1)/2, YD-.18, zz-.018), .003), ah)
        x = x0+.09
        while x < x1-.08: urun(x, YD-.18+random.uniform(-.04, .04), zz, .1); x += random.uniform(.10, .19)
        # raf altı ışık şeridi
        z.alan("Raf isigi", ((x0+x1)/2, YD-.30, zz+.40), ((x0+x1)/2, YD-.1, zz), x1-x0, 7, "#FFC98A", .03)
# Sarkıt lambalar
amp = s.malzeme("Ampul", "#FFFFFF", 0, .4, **{"Emission Color": s.renk("#FFB765"), "Emission Strength": 26})
for x, y, zz in ((-.62, 2.2, .92), (.30, 1.7, .80), (.98, 2.5, .98), (-1.5, 2.6, 1.0), (.66, 3.0, .55)):
    s.ata(s.donel("Abajur", [(.012, .16), (.03, .15), (.10, .05), (.13, 0), (.127, 0), (.097, .048), (.028, .145)], 48, (x, y, zz)), pr)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=.036, location=(x, y, zz+.015)); s.ata(bpy.context.object, amp)
    d = bpy.data.lights.new("L", "POINT"); d.energy = 11; d.color = s.renk("#FFB56B")[:3]; d.shadow_soft_size = .05; o = bpy.data.objects.new("L", d); o.location = (x, y, zz-.05); sc.collection.objects.link(o)
# İp ampuller: yumuşak yuvarlak parıltılar
kuc = s.malzeme("Kucuk ampul", "#FFFFFF", 0, .4, **{"Emission Color": s.renk("#FFC580"), "Emission Strength": 45})
for i in range(26):
    t = i/25; x = -2.6+4.6*t; bpy.ops.mesh.primitive_uv_sphere_add(radius=.011, segments=12, ring_count=8, location=(x, 2.9-.5*math.sin(t*3), 1.16-.16*math.sin(math.pi*((t*3) % 1)))); s.ata(bpy.context.object, kuc)
# Sağda akşam mavisi pencere
gk = s.malzeme("Aksam", "#000000", 0, 1, **{"Emission Color": s.renk("#5C7FA8"), "Emission Strength": 1.1})
s.ata(s.kutu("Pencere", (.70, .02, 1.5), (1.78, YD-.06, .62)), gk)
for dx in (-.36, 0, .36): s.ata(s.kutu("Kasa", (.045, .07, 1.56), (1.78+dx, YD-.09, .62), .004), ah)
for dz in (-.76, -.1, .4, .76): s.ata(s.kutu("Kasa", (.76, .07, .045), (1.78, YD-.09, .62+dz), .004), ah)
w = sc.world; bg = next(n for n in w.node_tree.nodes if n.type == "BACKGROUND") if w.node_tree else None
if bg: bg.inputs[0].default_value = s.renk("#2A1216"); bg.inputs[1].default_value = .25
kay = -.70
for o in list(sc.collection.objects):
    if not o.name.startswith(("Duvar", "Zemin")): o.location.z += kay
cam = kam.kur(sc, 2.8)
s.render_ayar(en, boy, ornek); sc.cycles.max_bounces = 6
sc.render.image_settings.file_format = "OPEN_EXR"; sc.render.image_settings.color_depth = "16"
sc.render.filepath = yol; bpy.ops.render.render(write_still=True)
sc.render.image_settings.file_format = "PNG"; bpy.data.images["Render Result"].save_render(yol.replace(".exr", ".png"))
