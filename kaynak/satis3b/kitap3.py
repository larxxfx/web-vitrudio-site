"""Üçüncü tur (28 Aralık): gerçek ceviz masa, arkada ciltli kitap sırası, sıcak masa ışığı.
Eğitim alın: açık kitabın sayfasından yükselen Academy kampüsü. python kitap.py KLASOR EN BOY ORNEK [--t 1.0] [--film N]"""
import sys, os, math, random, argparse, time, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy
from mathutils import Vector, Matrix
import studyo as s, malz as z, cihaz as c, gercek as g
from PIL import Image, ImageDraw, ImageFont
KL = "/home/claude/is/"; ap = argparse.ArgumentParser(); ap.add_argument("cikti"); ap.add_argument("en", type=int); ap.add_argument("boy", type=int); ap.add_argument("ornek", type=int); ap.add_argument("--t", type=float, default=1); ap.add_argument("--film", type=int); ap.add_argument("--dikey", action="store_true"); A = ap.parse_args()
sc = s.temiz_sahne(); col = sc.collection; random.seed(3)
S = .0041; GW, GD = .335, .455   # bir sayfanın eni, boyu
OY = .085                        # kampüsün kitapta geriye kayması (metre)
def yuk(x):  # sayfa yüzeyi: ortada cilt oluğu, kenara doğru hafif iniş
    a = abs(x)/GW; return .026+.011*(1-math.exp(-(abs(x)/.020)**1.3))-.004*a*a
# --- kampüs
yol = "/mnt/project-files/3b-kampus/kampus-gercekci.blend"
with bpy.data.libraries.load(yol, link=False) as (src, dst): dst.objects = [o for o in src.objects if not re.match(r"(cephe|sera_ici|zemin|dokuntu|cit_|aksam|gok|Kamera|Camera)", o)]
K = []
for o in dst.objects:
    if o is None or o.type != "MESH": continue
    x, y = o.location.x, o.location.y
    if re.match(r"(agac|cali|selvi|fener)", o.name) and (abs(x) > 78 or y > 33 or y < -73): continue
    if o.name.startswith("cali") and random.random() < .4: continue
    col.objects.link(o); K.append((o, o.location.copy(), o.scale.copy()))
for im_ in bpy.data.images:
    if "logo-altin" in im_.filepath: im_.filepath = "/mnt/project-files/3b-kampus/kaynak/logo-altin.png"
import bmesh
for o, _, _ in K:  # yollar sayfada biter
    if re.match(r"(yollar|bordur|meydan)", o.name):
        bm = bmesh.new(); bm.from_mesh(o.data)
        for co, no in (((79.5, 0, 0), (1, 0, 0)), ((-79.5, 0, 0), (-1, 0, 0)), ((0, 34, 0), (0, 1, 0)), ((0, -75.5, 0), (0, -1, 0))): bmesh.ops.bisect_plane(bm, geom=bm.verts[:]+bm.edges[:]+bm.faces[:], plane_co=co, plane_no=no, clear_outer=True)
        bm.to_mesh(o.data); bm.free()
# Boş çimlere ek ağaç: yapılara ve yollara değmeyen yerlere
bpy.context.view_layer.update()
kut = []
for o, _, _ in K:
    if not re.match(r"(agac|cali|selvi|fener|yollar|bordur)", o.name):
        b = [o.matrix_world@Vector(q) for q in o.bound_box]; kut.append((min(q.x for q in b)-5, max(q.x for q in b)+5, min(q.y for q in b)-5, max(q.y for q in b)+5))
yk = [v.co.xy.copy() for o, _, _ in K if o.name.startswith("yollar") for v in o.data.vertices]
ag = [o for o, _, _ in K if o.name.startswith("agac")]; kon = [(l.x, l.y) for o, l, _ in K if o.name.startswith(("agac", "selvi"))]
for _ in range(900):
    x, y = random.uniform(-77, 77), random.uniform(-72, 32)
    if any(a < x < b and c_ < y < d for a, b, c_, d in kut) or any((v.x-x)**2+(v.y-y)**2 < 36 for v in yk) or any((a-x)**2+(b-y)**2 < 42 for a, b in kon): continue
    o0 = random.choice(ag); o = o0.copy(); o.rotation_euler.z = random.random()*6; col.objects.link(o); kon.append((x, y)); k_ = random.uniform(.8, 1.15); K.append((o, Vector((x, y, 0)), o0.scale*k_))
print("kampus nesnesi", len(K))
def dizil(t):
    """t: 0 kapalı sayfa, 1 kampüs tamam. Ortadaki yapı önce, kenardakiler ve ağaçlar sonra yükselir."""
    for o, L, sk in K:
        u = math.hypot(L.x, L.y+10)/80; bitki = bool(re.match(r"(agac|cali|selvi|fener)", o.name)); duz = bool(re.match(r"(yollar|bordur|meydan)", o.name))
        g = (.34 if bitki else 0)+u*.30; e = max(0, min(1, (t-g)/(.36 if not bitki else .26)))
        e = 1-(1-e)**3; k = e*(1+.10*math.sin(math.pi*e)) if bitki else e
        px, py = L.x*S, L.y*S+OY; o.location = (px, py, yuk(px if abs(px) > .02 else .03)+L.z*S*k+(.0004 if duz else -.0006))
        if duz: o.scale = sk*S; o.hide_render = False
        else: o.scale = (sk.x*S*(k if bitki else 1), sk.y*S*(k if bitki else 1), max(1e-5, sk.z*S*k)); o.hide_render = e <= .001
# --- sayfa çizimi: mimari plan ve yazı sütunları
def sayfa_doku():
    W, H = 2680, 1820; im = Image.new("RGB", (W, H), "#BFA97E"); d = ImageDraw.Draw(im); mur = "#6B2A33"; pal = "#74522A"
    P = lambda x, y: (W/2+x*S/(2*GW)*W, H/2-(y*S+OY)/GD*H)
    for r in (22, 36, 52, 70, 90, 112): x0, y0 = P(-r, r-20); x1, y1 = P(r, -r-20); d.ellipse((x0, y0, x1, y1), outline=pal, width=5)
    for a in range(0, 360, 15): d.line([P(8*math.cos(math.radians(a)), -20+8*math.sin(math.radians(a))), P(118*math.cos(math.radians(a)), -20+118*math.sin(math.radians(a)))], fill="#94744A", width=4)
    f1 = ImageFont.truetype(KL+"font/EBG-500.ttf", 74); f2 = ImageFont.truetype(KL+"font/EBG-500.ttf", 30)
    d.text((150, 1650), "VİTRUDİO Academy", font=f1, fill=mur); d.text((W-150, 1650), "Bilgi Kampüsü", font=f1, fill=mur, anchor="ra")
    for bx in (150, W/2+90):
        for i in range(3): d.line([(bx, 1560+i*22), (bx+1060-(i == 2)*420, 1560+i*22)], fill="#7E6238", width=5)
    d.rectangle((70, 60, W/2-70, H-60), outline=pal, width=6); d.rectangle((W/2+70, 60, W-70, H-60), outline=pal, width=6)
    im.save(KL+"doku/sayfa.png"); return KL+"doku/sayfa.png"
kg = s.malzeme("Kagit", "#D9C7A2", 0, .82, **{"Subsurface Weight": .12, "Subsurface Scale": .003}); N, L, B = c.dugum(kg)
i_ = N.new("ShaderNodeTexImage"); i_.image = bpy.data.images.load(sayfa_doku()); L.new(i_.outputs[0], B.inputs["Base Color"])
nz = N.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 900; ko = N.new("ShaderNodeTexCoord"); L.new(ko.outputs["Object"], nz.inputs["Vector"]); bu = N.new("ShaderNodeBump"); bu.inputs["Strength"].default_value = .12; bu.inputs["Distance"].default_value = .0003; L.new(nz.outputs[0], bu.inputs["Height"]); L.new(bu.outputs[0], B.inputs["Normal"])
n = 120; v = []; f = []
for i in range(n+1):
    x = -GW+2*GW*i/n
    for y in (-GD/2, GD/2): v.append((x, y, yuk(x)))
for i in range(n): f.append((2*i, 2*i+2, 2*i+3, 2*i+1))
me = bpy.data.meshes.new("Sayfa"); me.from_pydata(v, [], f); uv = me.uv_layers.new(name="UV")
for l in me.loops: q = v[l.vertex_index]; uv.data[l.index].uv = ((q[0]+GW)/(2*GW), (q[1]+GD/2)/GD)
for p in me.polygons: p.use_smooth = True
o = bpy.data.objects.new("Sayfa", me); me.materials.append(kg); col.objects.link(o)
# Sayfa blokları: kenarları yaprak yaprak
kn = s.malzeme("Yaprak kenari", "#E4D5B6", 0, .9); N, L, B = c.dugum(kn); ko = N.new("ShaderNodeTexCoord"); sp = N.new("ShaderNodeSeparateXYZ"); L.new(ko.outputs["Object"], sp.inputs[0]); w1 = N.new("ShaderNodeTexNoise"); w1.noise_dimensions = "1D"; w1.inputs["Scale"].default_value = 1; w1.inputs["Detail"].default_value = 3; L.new(z._mat(N, L, "MULTIPLY", sp.outputs[2], 2600), w1.inputs["W"]); r = z._ramp(N, L, w1.outputs[0], [(.35, "#A8946E"), (.6, "#EFE3C8")]); L.new(r.outputs[0], B.inputs["Base Color"]); bu = N.new("ShaderNodeBump"); bu.inputs["Strength"].default_value = .6; bu.inputs["Distance"].default_value = .0006; L.new(w1.outputs[0], bu.inputs["Height"]); L.new(bu.outputs[0], B.inputs["Normal"])
for sx in (-1, 1):
    v = []; f = []; m_ = 40
    for i in range(m_+1):
        x = sx*(.0005+(GW-.0005)*i/m_)
        for y in (-GD/2, GD/2):
            v += [(x, y, .006), (x, y, yuk(x)-.0003)]
    for i in range(m_):
        a, b = 4*i, 4*i+4; f += [(a, b, b+1, a+1), (a+2, a+3, b+3, b+2)]
    a = 4*m_; f.append((a, a+2, a+3, a+1)); q = s._nesne("Blok", v, f, (0, 0, 0)); s.ata(q, kn)
# Kapak: bordo deri, pirinç köşeler
dr = s.malzeme("Deri kapak", "#4A0F1C", 0, .45, .1, .35, 260, **{"Coat Weight": .25, "Coat Roughness": .3}); pr = z.pirinc("Pirinc")
s.ata(s.kutu("Kapak", (2*GW+.026, GD+.026, .006), (0, 0, .003), .0022), dr)
for sx in (-1, 1):
    for sy in (-1, 1): s.ata(s.kutu("Kose", (.040, .040, .0074), (sx*(GW+.013-.0185), sy*(GD/2+.013-.0185), .003), .0024), pr)
# Kurdele
cu = bpy.data.curves.new("Kurdele", "CURVE"); cu.dimensions = "3D"; cu.extrude = .0045; sp = cu.splines.new("BEZIER"); pts = [(.004, -GD/2+.05, .0275), (.006, -GD/2-.004, .030), (.018, -GD/2-.035, .007), (.052, -GD/2-.085, .0012)]; sp.bezier_points.add(3)
for q, p in zip(sp.bezier_points, pts): q.co = p; q.handle_left_type = q.handle_right_type = "AUTO"; q.tilt = math.pi/2
q = bpy.data.objects.new("Kurdele", cu); cu.materials.append(s.malzeme("Saten", "#35070F", 0, .55, .1, .2, 500)); col.objects.link(q)
# --- masa, fon, ışık
g.duzlem("Masa", 7, 4.4, g.ahsap_mat("koyu", (.35, .28, 0), 0, .22, (.30, .66), .7), (0, .3, 0))
dv = g.duzlem("Duvar", 9, 3, z.siva("Duvar", "#3A2622", "#2C1B18", .3, 1.0, .9), (0, 1.62, 1.4)); dv.rotation_euler.x = math.pi/2
Rk = random.Random(11); bz = [g.keten_mat(h, 1.0, .9, uv=False, tuy=.12) for h in ("#2C0A12", "#1A2019", "#231913", "#2E2018", "#38141C", "#40301F", "#1D1512", "#5E5140")]; vr = z.pirinc("Varak", "#C9A264", .34, .1); x = -2.3
while x < 2.3:   # kitap sırası: sırtlar yuvarlak, boylar farklı, arada yana yaslanan
    e, h, dr_ = Rk.uniform(.022, .058), Rk.uniform(.205, .315), Rk.uniform(.15, .19); m = Rk.choice(bz)
    if Rk.random() < .07: x += Rk.uniform(.03, .10)
    q = c.loft("Sirt", [(e, dr_, min(.007, e*.3), 0), (e, dr_, min(.007, e*.3), h)], mat=m); y = 1.12+Rk.uniform(-.012, .012); q.location = (x+e/2, y+dr_/2, 0)
    for k in ((.12, .15, .80, .83) if Rk.random() < .6 else (.86,)): b_ = s.ata(s.kutu("Bant", (e*.985, .002, .0022), (x+e/2, y-.0004, h*k), .0004), vr)
    x += e+.0012
z.alan("Raf", (-.9, .55, .95), (-.2, 1.2, .12), .30, 5, "#FFC88C", yansima=False)
w = sc.world; w.use_nodes = True; bg = next(n for n in w.node_tree.nodes if n.type == "BACKGROUND"); bg.inputs[0].default_value = s.renk("#2A1512"); bg.inputs[1].default_value = .35
su = bpy.data.lights.new("Gunes", "SUN"); su.energy = 7.0; su.angle = .02; su.color = s.renk("#FFCB95")[:3]; so = bpy.data.objects.new("Gunes", su); col.objects.link(so); so.rotation_euler = Vector((.80, .42, -.50)).to_track_quat("-Z", "Y").to_euler()
z.alan("Yumusak", (-.35, -1.35, .75), (0, 0, .07), .8, 20, "#FFEAD6", yansima=False); z.alan("Arka", (.7, .9, .55), (0, .05, .08), .35, 7, "#FFB878", .5, yansima=False); z.alan("Sol", (-1.0, .5, .5), (0, .05, .08), .3, 3.5, "#FFC68E", .5, yansima=False)
cd = bpy.data.cameras.new("Kamera"); cam = bpy.data.objects.new("Kamera", cd); col.objects.link(cam); sc.camera = cam; cd.lens = 60; cd.sensor_fit = "HORIZONTAL"; cd.clip_start = .05
if A.dikey: cam.location = (.0, -1.45, .66); s._bak(cam, (0, .0, .060)); cd.lens = 58
else: cam.location = (-.10, -1.50, .74); s._bak(cam, (0, .02, .055)); cd.shift_x = -.195; cd.lens = 44
cd.dof.use_dof = True; cd.dof.focus_distance = 1.40; cd.dof.aperture_fstop = 4.5
sc.render.resolution_x, sc.render.resolution_y = A.en, A.boy; bpy.context.view_layer.update()
s.render_ayar(A.en, A.boy, A.ornek); sc.cycles.max_bounces = 6; sc.cycles.diffuse_bounces = 2; sc.cycles.transparent_max_bounces = 6; sc.cycles.caustics_reflective = sc.cycles.caustics_refractive = False; sc.cycles.adaptive_threshold = .03; sc.view_settings.exposure = .45
os.makedirs(A.cikti, exist_ok=True)
if A.film:
    for k in range(A.film):
        y = f"{A.cikti}/{k:02d}.png"
        if os.path.exists(y): continue
        dizil(k/(A.film-1)); t = time.time(); s.render(y); print(k, round(time.time()-t, 1), flush=True)
else: dizil(A.t); t = time.time(); print(s.render(f"{A.cikti}/{'d' if A.dikey else 'k'}{int(A.t*100):03d}.png"), round(time.time()-t, 1))
