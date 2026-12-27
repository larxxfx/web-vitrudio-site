"""Pasaj: her proje kendi dükkânının vitrininde. Kamera sokakta yürür.
python pasaj.py KLASOR EN BOY ORNEK --dukkan 0..4 | --yol a,b,kare [--dikey] """
import sys, os, math, random, argparse, json, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy, bmesh
from mathutils import Vector
import studyo as s, cihaz as c, malz as z
KL = "/home/claude/is/"
ap = argparse.ArgumentParser(); ap.add_argument("cikti"); ap.add_argument("en", type=int); ap.add_argument("boy", type=int); ap.add_argument("ornek", type=int); ap.add_argument("--maske", action="store_true")
ap.add_argument("--dukkan"); ap.add_argument("--yol"); ap.add_argument("--dikey", action="store_true"); ap.add_argument("--blend"); ap.add_argument("--genel", action="store_true")
A = ap.parse_args(); random.seed(11)
sc = s.temiz_sahne(); col = sc.collection
G = 2.9     # dükkân aralığı
D = [dict(id="luevra", ad="CASE DE LUEVRA", boya="#34101A", ic="#3B0B1A", isik="#FFC48C", font="font/EBG-500.ttf"),
     dict(id="karolivia", ad="KAROLIVIA", boya="#26351F", ic="#3C472B", isik="#FFD59A", font="font/EBG-500.ttf"),
     dict(id="kats", ad="KATS", boya="#101E33", ic="#27466B", isik="#FFD9A8", font="font/Inter-600.ttf"),
     dict(id="roveta", ad="ROVETA", boya="#1C1512", ic="#33231A", isik="#FFC592", font="font/EBG-500.ttf"),
     dict(id="cizhocam", ad="ÇİZ HOCAM", boya="#3B2F6B", ic="#8E82C6", isik="#FFE6C9", font="font/Inter-600.ttf")]
pr = z.pirinc("Pirinc", puruz=.24); tas = z.mermer("Kirec tasi", "#B5A189", "#A08D74", "#8D7B64", .4, .6, .05)
siyah = s.malzeme("Siyah demir", "#0B0A0A", .6, .45); mer = z.mermer("Mermer", olcek=1.0)
cam_m = s.malzeme("Vitrin cami", "#FFFFFF", 0, .0, **{"Transmission Weight": 1.0, "IOR": 1.0, "Specular IOR Level": .5}) 
# Vitrin camı: tek yüz, kırılma yok; yalnızca yansıma + geçirgenlik
N, L, B = c.dugum(cam_m); N.clear(); o_ = N.new("ShaderNodeOutputMaterial"); mx = N.new("ShaderNodeMixShader"); tr = N.new("ShaderNodeBsdfTransparent"); gl = N.new("ShaderNodeBsdfGlossy"); gl.inputs["Roughness"].default_value = .0
fr = N.new("ShaderNodeFresnel"); fr.inputs[0].default_value = 1.35; L.new(fr.outputs[0], mx.inputs[0]); L.new(tr.outputs[0], mx.inputs[1]); L.new(gl.outputs[0], mx.inputs[2]); L.new(mx.outputs[0], o_.inputs[0])

TB = z.pirinc("Tabela pirinci", "#E2B873", .30, .15); c.dugum(TB)[2].inputs["Emission Color"].default_value = s.renk("#F0B96A"); c.dugum(TB)[2].inputs["Emission Strength"].default_value = .28
def K(ad, boyut, konum, mat, pah=.004): return s.ata(s.kutu(ad, boyut, konum, pah), mat)
def boya(ad, hx): return s.malzeme(ad, hx, 0, .32, .08, .03, 30, **{"Coat Weight": .35, "Coat Roughness": .15})
def deri(ad, hx): return s.malzeme(ad, hx, 0, .5, .08, .25, 420)

# ---------- ürünler
def sise(x, y, h=.30, ren="#7C8B2A", ZB=0, etiket=True):
    k = h/.30; r = .036*k
    g = s.donel("Zeytinyagi sise", [(0, .004*k), (r-.003, .002*k), (r, .008*k), (r, .185*k), (r*.92, .198*k), (.014*k, .228*k), (.0125*k, .262*k), (.015*k, .264*k), (.015*k, .270*k), (.0105*k, .270*k), (.0100*k, .232*k), (r*.80, .200*k), (r*.86, .184*k), (r*.86, .012*k), (0, .012*k)], 56, (x, y, ZB)); s.ata(g, SCAM)
    i = s.donel("Yag", [(0, .013*k), (r*.855, .013*k), (r*.855, .183*k), (0, .183*k)], 40, (x, y, ZB)); s.ata(i, SYAG)
    m = s.donel("Mantar", [(0, .262*k), (.0098*k, .262*k), (.0098*k, .276*k), (.0135*k, .277*k), (.0135*k, .292*k), (0, .292*k)], 32, (x, y, ZB)); s.ata(m, SKAP)
    if etiket:
        n = 24; v = []; f = []
        for j in range(n+1):
            a = -math.pi/2+(j/n-.5)*2.0
            for zz in (.045, .150): v.append(((r+.0006)*math.cos(a), (r+.0006)*math.sin(a), zz*k))
        for j in range(n): f.append((2*j, 2*j+2, 2*j+3, 2*j+1))
        e = s._nesne("Etiket", v, f, (x, y, ZB)); s.ata(s.yumusat(e), SETK)
SCAM = s.cam("Sise cami", "#DCE3B0", .01); SYAG = s.cam("Zeytinyagi", "#C9A21E", .0, 1.47); SKAP = s.malzeme("Kapak", "#14110D", 0, .4); SETK = s.malzeme("Etiket", "#EFE6D0", 0, .8)
def kitap(x, y, zz, w, d, h, hx, donus=0):
    g = bpy.data.objects.new("Kitap", None); col.objects.link(g); m = s.malzeme("Bez cilt", hx, 0, .75, .05, .15, 600); sy = s.malzeme("Sayfa", "#E9DFC8", 0, .9)
    for o in (K("cilt ust", (w, d, .0035), (0, 0, h-.00175), m, .001), K("cilt alt", (w, d, .0035), (0, 0, .00175), m, .001), K("sirt", (w, .004, h), (0, -d/2+.002, h/2), m, .0015), K("sayfa", (w-.008, d-.008, h-.007), (0, .001, h/2), sy, .001), K("yaldiz", (w*.5, .0006, h*.18), (0, -d/2-.0001, h*.5), pr, 0)): o.parent = g
    g.location = (x, y, zz); g.rotation_euler.z = math.radians(donus); return zz+h
def ayak(x, y, r, h, mat): return s.ata(s.donel("Kaide", [(0, 0), (r, 0), (r, h-.004), (r-.004, h), (0, h)], 80, (x, y, ZV)), mat)
def dal(x, y, zz, n=26, boy_=.5, egim=.3, ren="#59683A"):
    """Zeytin dalı: ince gövde, karşılıklı mızrak yapraklar."""
    ym = s.malzeme("Zeytin yapragi", ren, 0, .5, .1, **{"Subsurface Weight": .1, "Subsurface Scale": .01}); gm = s.malzeme("Dal", "#4A3A28", 0, .8)
    cu = bpy.data.curves.new("Dal", "CURVE"); cu.dimensions = "3D"; cu.bevel_depth = .0028; sp = cu.splines.new("POLY"); P = []
    for i in range(16): t = i/15; P.append(Vector((egim*boy_*t**1.6, .04*math.sin(t*4), boy_*t*(1-.18*t))))
    sp.points.add(15)
    for q, p in zip(sp.points, P): q.co = (*p, 1)
    o = bpy.data.objects.new("Dal", cu); o.location = (x, y, zz); cu.materials.append(gm); col.objects.link(o)
    v = [(0, 0, 0), (.007, .018, .002), (.008, .034, .001), (0, .062, -.004), (-.008, .034, .001), (-.007, .018, .002), (0, .018, -.001), (0, .034, -.002)]
    me = bpy.data.meshes.new("Yaprak"); me.from_pydata(v, [], [(0, 1, 6), (1, 2, 7, 6), (2, 3, 7), (0, 6, 5), (6, 7, 4, 5), (7, 3, 4)]); me.materials.append(ym)
    for i in range(n):
        t = .18+.8*i/n; p = P[int(t*15)]
        for yan in (-1, 1):
            q = bpy.data.objects.new("Yaprak", me); q.location = Vector((x, y, zz))+p; q.rotation_euler = (random.uniform(.2, 1.1), random.uniform(-.5, .5), yan*1.25+random.uniform(-.5, .5)); q.scale = (1.25,)*3; col.objects.link(q)
def lamba(x, y, zz, r, hx, w): 
    d = bpy.data.lights.new("Nokta", "POINT"); d.energy = w; d.color = s.renk(hx)[:3]; d.shadow_soft_size = r; o = bpy.data.objects.new("Nokta", d); o.location = (x, y, zz); col.objects.link(o)

ZV = .62      # vitrin tabanı
cm = c.malzemeler()
def vitrin_ekrani(x, id_):
    """Sitenin kendisi: ayaklı büyük ekran ve yanında dev telefon maketi."""
    w = 1.27; h = w*2/3; guc = {"cizhocam": 1.65, "kats": 3.2}.get(id_, 2.1)
    P = [c.loft("Ekran govde", [(w+.036, h+.036, .020, -.020), (w+.040, h+.040, .022, -.012), (w+.040, h+.040, .022, -.002), (w+.036, h+.036, .020, 0)], mat=cm.govde),
         c.loft("Ekran cam", [(w+.030, h+.030, .018, .0), (w+.030, h+.030, .018, .0012)], mat=cm.cerceve), c.levha("Ekran", w, h, .012, .0014, c.ekran_mat("E"+id_, f"{KL}doku/{id_}-pc.png", guc), col)]
    ek = bpy.data.objects.new("Ekran kok", None); col.objects.link(ek)
    for o in P: o.parent = ek
    ek.rotation_euler = (math.radians(90-3), 0, 0); ek.location = (x-.15, .46, ZV+.11+h/2+.02)
    for dx in (-.32, .32): K("Ayak", (.018, .018, .20), (x-.15+dx, .49, ZV+.06), pr, .003)
    K("Ayak taban", (.86, .20, .012), (x-.15, .50, ZV+.006), pr, .003)
    TL, tk, tc = c.telefon(cm, f"{KL}doku/{id_}-tel.png", guc, "TEL"+id_); TL.scale = (4.5,)*3; TL.location = (x+.735, .27, ZV+.055); TL.rotation_euler = (math.radians(-4), 0, math.radians(-13))
    s.ata(c.loft("Tel kaide", [(.34, .17, .02, 0), (.345, .175, .022, .004), (.345, .175, .022, .050), (.338, .168, .02, .056)]), mer).location = (x+.735, .29, ZV)
    bpy.data.objects["Tel kaide" if "Tel kaide" in bpy.data.objects else "Tel kaide"].name = "Tel kaide "+id_

def dukkan(i, d):
    x = i*G; b = boya("Boya "+d["id"], d["boya"]); W = 2.34; H0, H1 = .50, 1.96
    # Alt pano: kasetli
    K("Alt pano", (W+.12, .10, H0), (x, -.02, H0/2), b, .004)
    for k in (-1, 0, 1):
        K("Kaset", (W/3-.10, .02, H0-.17), (x+k*W/3, -.075, H0/2+.02), b, .008)
    K("Denizlik", (W+.20, .20, .045), (x, -.055, H0+.022), b, .010)
    # Doğrama
    for sx in (-1, 1): K("Dikme", (.075, .10, H1-H0), (x+sx*W/2, -.01, (H0+H1)/2), b, .008)
    K("Ust kayit", (W+.075, .10, .07), (x, -.01, H1), b, .008); pass
    K("Cam", (W, .001, H1-H0), (x, .005, (H0+H1)/2), cam_m, 0)
    # Tabela
    K("Tabela", (W+.24, .09, .34), (x, -.06, H1+.25), b, .006); 
    for dz in (-.17, .17): K("Tabela silme", (W+.32, .16, .05), (x, -.075, H1+.25+dz), b, .014)
    t = c.yaz("Tabela yazi", d["ad"], .20 if len(d["ad"]) > 10 else .235, KL+d["font"], TB, col, (x, -.112, H1+.25), kalin=.010); t.rotation_euler.x = math.pi/2; t.data.space_character = 1.12; t.data.bevel_depth = .0016
    # Kuğu boynu lambalar
    for sx in (-.72, 0, .72):
        cu = bpy.data.curves.new("Kol", "CURVE"); cu.dimensions = "3D"; cu.bevel_depth = .009; cu.bevel_resolution = 5; sp = cu.splines.new("POLY"); pts = [(0, 0, 0)]+[(0, -.17-.17*math.sin(a)*1, .16*(1-math.cos(a))*.0+.17*math.cos(a)*1.0) for a in (0, .4, .8, 1.2, 1.57)]
        sp.points.add(len(pts)-1)
        for q, p in zip(sp.points, pts): q.co = (*p, 1)
        cu.splines[0].use_smooth = True
        o = bpy.data.objects.new("Kol", cu); o.location = (x+sx, -.06, H1+.56); cu.materials.append(pr); col.objects.link(o)
        a = s.donel("Baslik", [(.02, .07), (.03, .066), (.075, .0), (.073, 0), (.027, .060)], 40, (x+sx, -.40, H1+.50)); s.ata(a, pr); a.rotation_euler.x = math.radians(-24)
        sp_ = bpy.data.lights.new("Tabela isigi", "SPOT"); sp_.energy = 60; sp_.spot_size = 1.7; sp_.spot_blend = .8; sp_.color = s.renk("#FFCF9A")[:3]; sp_.shadow_soft_size = .03; q = bpy.data.objects.new("Tabela isigi", sp_); q.location = (x+sx, -.39, H1+.52); col.objects.link(q); s._bak(q, (x+sx, -.05, H1+.18))
    # Vitrin içi: taban, arka pano, tavan, yan duvarlar
    ic = s.malzeme("Ic "+d["id"], d["ic"], 0, .7, .08, .08, 60)
    K("Vitrin taban", (W, .98, .12), (x, .50, ZV-.06), z.ahsap("Taban "+d["id"], "#6A4429", "#321A0E", .8) if d["id"] != "luevra" else mer, .003)
    K("Arka pano", (W, .04, 1.5), (x, .99, 1.22), ic, .002); K("Ic tavan", (W, 1.0, .03), (x, .5, H1+.02), ic, 0)
    for sx in (-1, 1): K("Ic yan", (.03, 1.0, 1.7), (x+sx*(W/2-.0), .52, 1.35), ic, 0)
    q = z.alan("Vitrin isigi", (x, .20, H1-.03), (x, .50, ZV+.2), 1.9, 46, d["isik"], .16); q2 = z.alan("Pano isigi", (x, .82, H1-.05), (x, 1.0, 1.1), 1.8, 15, d["isik"], .05)
    # Spot rayı
    K("Ray", (1.9, .025, .02), (x, .20, H1-.035), siyah, .002)
    for sx in (-.7, -.23, .23, .7):
        g = s.silindir("Spot", .026, .085, (x+sx, .22, H1-.13), .003, 32); s.ata(g, siyah); g.rotation_euler.x = math.radians(18)
    for sx, hx, hy in ((-.7, -.95, .30), (.23, .42, .16), (.7, 1.0, .5)):
        l = bpy.data.lights.new("Spot isik", "SPOT"); l.energy = 34; l.spot_size = .75; l.spot_blend = .7; l.color = s.renk(d["isik"])[:3]; l.shadow_soft_size = .02; q = bpy.data.objects.new("Spot isik", l); q.location = (x+sx, .16, H1-.17); col.objects.link(q); s._bak(q, (x+hx, hy, ZV+.12))
    for sx in (-1.12, 1.12): z.alan("Yan serit", (x+sx, .10, 1.25), (x, .5, 1.1), .06, 5, d["isik"], .9)
    vitrin_ekrani(x, d["id"]); globals()["ic_"+d["id"]](x)

def ic_luevra(x):
    # Küçük deri kılıflar mermer silindirlerde
    for (dx, y, r, h), hx in zip(((-.93, .34, .10, .30), (-.78, .16, .085, .14), (.42, .13, .075, .08), (.98, .62, .10, .52)), ("#5B1020", "#D9CDB9", "#1F2E55", "#3A2418")):
        ayak(x+dx, y, r, h, mer); m = deri("Deri"+hx, hx)
        o = c.loft("Kilif", [(.150, .050, .022, 0), (.156, .056, .025, .006), (.156, .056, .025, .062), (.150, .050, .022, .068)], mat=m); o.location = (x+dx, y, ZV+h+.002); o.rotation_euler = (0, 0, random.uniform(-.5, .5))
        k = c.loft("Kapak serit", [(.040, .058, .006, .012), (.040, .060, .006, .060), (.038, .058, .006, .0705)], mat=m); k.location = o.location; k.rotation_euler = o.rotation_euler
        t = s.kutu("Toka", (.012, .062, .012), (0, 0, 0), .002); s.ata(t, pr); t.location = o.location+Vector((0, 0, .030)); t.rotation_euler = o.rotation_euler
def ic_karolivia(x):
    for dx, y, h in ((-1.04, .24, .40), (-.80, .15, .32), (-.68, .19, .24), (.42, .13, .20), (1.02, .55, .46)): sise(x+dx, y, h, ZB=ZV+(.0))
    v = s.donel("Toprak kup", [(0, 0), (.05, 0), (.085, .05), (.095, .12), (.07, .19), (.045, .22), (.055, .245), (.048, .245), (.038, .22), (.06, .185), (0, .02)], 72, (x-.95, .46, ZV)); s.ata(v, s.malzeme("Toprak", "#B4754A", 0, .85, .08, .3, 40))
    for e in (-.5, .1, .55): dal(x-.95, .46, ZV+.22, 26, .72, e)
    ze = s.malzeme("Zeytin", "#3D4420", 0, .25, .05, **{"Coat Weight": .5}); 
    ks = K("Kase", (.24, .16, .05), (x+.40, .20, ZV+.026), z.ahsap("Kasa", "#A67A4B", "#6E4826", 1.2), .004)
    for i in range(46):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=.013, segments=16, ring_count=10, location=(x+.40+random.uniform(-.10, .10), .20+random.uniform(-.06, .06), ZV+.058+random.uniform(0, .014))); o = bpy.context.object; o.scale = (1, 1, 1.25); o.rotation_euler = (random.random()*3, random.random()*3, 0); s.ata(o, ze)
        for p in o.data.polygons: p.use_smooth = True
def ic_kats(x):
    y0 = ZV
    for w, d_, h, hx, r in ((.27, .20, .040, "#7A1E2C", 4), (.25, .18, .032, "#23406B", -7), (.26, .19, .046, "#C9A55C", 2), (.22, .17, .028, "#2F4A3C", 12)): y0 = kitap(x-.93, .30, y0, w, d_, h, hx, r)
    y0 = ZV
    for w, d_, h, hx, r in ((.24, .18, .036, "#C9A55C", -6), (.23, .17, .040, "#1C2B49", 8)): y0 = kitap(x+.34, .17, y0, w, d_, h, hx, r)
    # Masa lambası
    s.ata(s.donel("Lamba taban", [(0, 0), (.075, 0), (.078, .006), (.07, .016), (.012, .022), (.009, .03), (.009, .50), (0, .50)], 64, (x+1.0, .62, ZV)), pr)
    a = s.donel("Lamba baslik", [(.03, .11), (.05, .10), (.13, 0), (.127, 0), (.046, .094)], 64, (x+.96, .56, ZV+.46)); s.ata(a, boya("Lamba boya", "#0F2A4A")); a.rotation_euler = (math.radians(14), math.radians(-10), 0); lamba(x+.96, .55, ZV+.46, .03, "#FFC98A", 6)
    # Yer küre
    kr = bpy.ops.mesh.primitive_uv_sphere_add(radius=.105, segments=64, ring_count=32, location=(x-.96, .56, ZV+.36)); o = bpy.context.object; m = s.malzeme("Kure", "#2E5A7A", 0, .35, **{"Coat Weight": .6}); N, L, B = c.dugum(m); n = N.new("ShaderNodeTexNoise"); n.inputs["Scale"].default_value = 11; n.inputs["Detail"].default_value = 9; r = z._ramp(N, L, n.outputs[0], [(.50, "#244B68"), (.53, "#B79A62"), (.7, "#7C7A46")]); ko = N.new("ShaderNodeTexCoord"); L.new(ko.outputs["Object"], n.inputs["Vector"]); L.new(r.outputs[0], B.inputs["Base Color"]); s.ata(o, m)
    for p in o.data.polygons: p.use_smooth = True
    bpy.ops.mesh.primitive_torus_add(major_radius=.122, minor_radius=.005, major_segments=80, location=(x-.96, .56, ZV+.36), rotation=(math.pi/2, .4, 0)); s.ata(bpy.context.object, pr); s.ata(s.donel("Kure ayak", [(0, 0), (.07, 0), (.072, .012), (.02, .03), (.01, .06), (.01, .18), (0, .18)], 48, (x-.96, .56, ZV+.06)), pr)
def ic_roveta(x):
    # Ampullü yuvarlak ayna
    bpy.ops.mesh.primitive_torus_add(major_radius=.20, minor_radius=.018, major_segments=96, location=(x-.93, .72, ZV+.86), rotation=(math.pi/2, 0, 0)); s.ata(bpy.context.object, pr)
    ay = s.silindir("Ayna", .195, .004, (x-.93, .722, ZV+.86), 0, 64); ay.rotation_euler.x = math.pi/2; s.ata(ay, s.malzeme("Ayna", "#E8E4DE", 1, .03)); K("Ayna ayak", (.02, .02, .5), (x-.93, .73, ZV+.42), pr)
    # Tezgâh üstü: fırça, köpük tası, usturalar, losyon şişeleri
    ah = z.ahsap("Berber ahsap", "#5B3521", "#25120A", 1.5)
    K("Kucuk raf", (.44, .22, .16), (x-.90, .26, ZV+.08), ah, .004)
    zb = ZV+.16
    s.ata(s.donel("Tas", [(0, 0), (.035, 0), (.04, .006), (.062, .04), (.066, .062), (.062, .062), (.056, .04), (0, .012)], 64, (x-1.02, .24, zb)), pr)
    fk = s.malzeme("Kil", "#E8DDC8", 0, .9, .05, .6, 300)
    s.ata(s.donel("Firca sap", [(0, 0), (.018, 0), (.020, .01), (.013, .03), (.017, .05), (.017, .055), (0, .055)], 48, (x-.88, .21, zb)), s.malzeme("Fildisi sap", "#1A1512", 0, .15, **{"Coat Weight": 1.0})); s.ata(s.donel("Firca kil", [(.015, .055), (.024, .10), (.022, .118), (.012, .126), (0, .128)], 48, (x-.88, .21, zb)), fk)
    for dx, y, h, r, hx in ((-.76, .27, .19, .030, "#B5651D"), (.33, .16, .20, .034, "#7E2A1A"), (.44, .20, .15, .030, "#D8C9A8"), (1.0, .60, .30, .046, "#94521C")):
        bz = zb if dx == -.76 else ZV; q = s.donel("Losyon", [(0, 0), (r, 0), (r*1.05, .006), (r*1.05, h*.62), (r*.45, h*.76), (r*.42, h*.9), (0, h*.9)], 56, (x+dx, y, bz)); s.ata(q, s.cam("Losyon"+hx, hx, .02)); s.ata(s.donel("Losyon kapak", [(0, h*.88), (r*.5, h*.88), (r*.5, h), (0, h)], 40, (x+dx, y, bz)), pr)
    # Berber direği: camdan silindirde sarmal
    bx, by, bz = x+1.30, -.22, 1.55
    m = s.malzeme("Sarmal", "#FFFFFF", 0, .3, **{"Emission Strength": .9, "Coat Weight": 1.0}); N, L, B = c.dugum(m); ko = N.new("ShaderNodeTexCoord"); sx = N.new("ShaderNodeSeparateXYZ"); L.new(ko.outputs["Object"], sx.inputs[0]); an = N.new("ShaderNodeMath"); an.operation = "ARCTAN2"; L.new(sx.outputs[1], an.inputs[0]); L.new(sx.outputs[0], an.inputs[1])
    f = z._mat(N, L, "FRACT", z._mat(N, L, "ADD", z._mat(N, L, "DIVIDE", an.outputs[0], 2*math.pi), z._mat(N, L, "MULTIPLY", sx.outputs[2], 3.6))); r = z._ramp(N, L, f, [(0, "#7A1424"), (.24, "#EFE6D8"), (.49, "#22345C"), (.74, "#EFE6D8")]); r.color_ramp.interpolation = "CONSTANT"; L.new(r.outputs[0], B.inputs["Base Color"]); L.new(r.outputs[0], B.inputs["Emission Color"])
    s.ata(s.silindir("Direk", .060, .46, (bx, by, bz-.23), 0, 64), m)
    for dz, y_ in ((.23, 1), (-.23, -1)):
        o = s.donel("Direk baslik", [(0, 0), (.078, 0), (.080, .010), (.074, .035), (.050, .060), (.022, .075), (.020, .09), (0, .098)], 64, (bx, by, bz+dz)); o.scale.z = y_; s.ata(o, pr)
    K("Direk kol", (.02, .20, .03), (bx, -.12, bz+.26), pr); K("Direk kol", (.02, .20, .03), (bx, -.12, bz-.26), pr)
def ic_cizhocam(x):
    # Kareli pano, dev kalem, gönye, defterler
    m = s.malzeme("Kareli", "#F4F1FA", 0, .8); N, L, B = c.dugum(m); ko = N.new("ShaderNodeTexCoord"); sp = N.new("ShaderNodeSeparateXYZ"); L.new(ko.outputs["Object"], sp.inputs[0]); cizgi = None
    for i in (0, 2):
        f = z._mat(N, L, "FRACT", z._mat(N, L, "MULTIPLY", sp.outputs[i], 16)); k = z._mat(N, L, "LESS_THAN", f, .045); cizgi = k if cizgi is None else z._mat(N, L, "MAXIMUM", cizgi, k)
    L.new(z._mix(N, L, cizgi, s.renk("#CFC8E8"), s.renk("#8F82C8")), B.inputs["Base Color"]); K("Kareli pano", (2.2, .01, 1.42), (x, .955, 1.38), m, 0)
    sr = s.malzeme("Kalem boya", "#E5A62B", 0, .3, **{"Coat Weight": .6}); od = s.malzeme("Kalem odun", "#D9B384", 0, .7); gr = s.malzeme("Grafit", "#1C1B22", .2, .4)
    kl = bpy.data.objects.new("Kalem", None); col.objects.link(kl)
    a = s.donel("Kalem govde", [(.042, .16), (.042, .98), (0, .98)], 6); s.yumusat(a, .003, 20); s.ata(a, sr); b_ = s.donel("Kalem uc", [(.012, .045), (.0415, .16)], 48); s.ata(b_, od); g = s.donel("Kalem grafit", [(0, 0), (.004, .006), (.0121, .046)], 32); s.ata(g, gr); h = s.donel("Bilezik", [(.043, .94), (.045, .945), (.045, 1.02), (.043, 1.025), (0, 1.025)], 48); s.ata(h, pr); si = s.donel("Silgi", [(.041, 1.02), (.041, 1.07), (.032, 1.085), (0, 1.088)], 48); s.ata(si, s.malzeme("Silgi", "#C66A78", 0, .85))
    for o in (a, b_, g, h, si): o.parent = kl
    kl.location = (x-1.04, .30, ZV+.01); kl.rotation_euler = (math.radians(-12), math.radians(9), 0)
    # Gönye
    me = bpy.data.meshes.new("Gonye"); t = .006; dg = [(0, 0), (.36, 0), (0, .36)]; ig = [(.055, .055), (.225, .055), (.055, .225)]; v = [(px, 0, pz) for px, pz in dg+ig]; me.from_pydata(v, [], [(0, 1, 4, 3), (1, 2, 5, 4), (2, 0, 3, 5)]); o = bpy.data.objects.new("Gonye", me); col.objects.link(o); so = o.modifiers.new("K", "SOLIDIFY"); so.thickness = t; o.location = (x+.86, .80, ZV+.0); o.rotation_euler = (math.radians(-10), 0, 0); s.ata(o, s.cam("Gonye", "#B9A7F0", .05, 1.3))
    y0 = ZV
    for w, d_, h, hx, r in ((.26, .19, .020, "#6A4FC4", -5), (.25, .18, .018, "#E5A62B", 7), (.25, .18, .020, "#F0EDF7", -3)): y0 = kitap(x+.34, .17, y0, w, d_, h, hx, r)
    s.ata(s.donel("Kalemlik", [(0, 0), (.045, 0), (.047, .004), (.047, .11), (.043, .11), (.043, .008), (0, .008)], 64, (x+.36, .17, y0)), boya("Kalemlik", "#4A35A0"))
    for i, hx in enumerate(("#E5A62B", "#7A1424", "#22345C", "#3C6B4A")):
        o = s.silindir("Kursun", .0045, .17, (x+.36+.02*math.cos(i*1.6), .17+.02*math.sin(i*1.6), y0+.01), .0005, 6); s.ata(o, s.malzeme("Kr"+hx, hx, 0, .4)); o.rotation_euler = (.12*math.sin(i*1.6), .14*math.cos(i*1.6), 0)

# ---------- sokak
for i, d in enumerate(D): dukkan(i, d)
if not A.dikey: dukkan(-1, D[4]); dukkan(5, D[0])
def ayrac(x): # taş ayak
    K("Ayak kaide", (.42, .20, .42), (x, -.05, .21), tas, .012); K("Ayak", (.36, .16, 2.30), (x, -.03, 1.50), tas, .008); K("Ayak baslik", (.44, .24, .10), (x, -.05, 2.70), tas, .014); K("Ayak baslik2", (.40, .20, .06), (x, -.05, 2.62), tas, .012)
for i in range(-2, 7): ayrac((i+.5)*G-(0))
K("Ust duvar", (G*8, .3, 2.2), (2*G, .12, 3.86), z.siva("Cephe", "#8C7A66", "#75634F", .3, .7), 0); K("Kornis", (G*8, .34, .12), (2*G, -.04, 2.80), tas, .02)
K("Ara duvar", (G*9, .10, .60), (2*G, .06, 2.60), boya("Ara", "#1B1210"), 0); K("Arka karanlik", (G*8, .02, 3), (2*G, 1.10, 1.5), siyah, 0)
# Parke taşı kaldırım: tek tek, hafif ıslak
pm = s.malzeme("Bazalt", "#2B2A2C", 0, .30, .16, .25, 9, **{"Coat Weight": .7, "Coat Roughness": .10}); taslar = []
for k in range(5):
    o = c.loft(f"Parke{k}", [(.098, .098, .012, -.05), (.098, .098, .012, -.006), (.093, .093, .013, -.001), (.080, .080, .016, .0006)], mat=pm); taslar.append(o.data); bpy.data.objects.remove(o, do_unlink=True)
for iy in range(38 if A.genel else 0):
    for ix in range(int(-1.6*G/.102), int(5.6*G/.102)):
        o = bpy.data.objects.new("Parke", random.choice(taslar)); o.location = (ix*.102+(.051 if iy % 2 else 0), -.20-iy*.102, random.uniform(-.0035, .0025)); o.rotation_euler = (random.uniform(-.012, .012), random.uniform(-.012, .012), random.choice((0, math.pi/2))); col.objects.link(o)
K("Derz", (G*8, 5, .02), (2*G, -2.4, -.018), s.malzeme("Derz", "#121112", 0, .5, **{"Coat Weight": .5}), 0)
K("Bordur", (G*8, .16, .10), (2*G, -.12, -.03), tas, .012)
# Karşı kaldırımın ışıkları (camda ve ıslak taşta yansır)
yk = s.malzeme("Karsi pencere", "#000", 0, 1, **{"Emission Color": s.renk("#FFB868"), "Emission Strength": 3.0}) if False else None
for i in range(0):
    z.alan("Karsi isik", (-2.5+i*1.15, -7.5, random.uniform(1.2, 3.4)), (-2.5+i*1.15, 0, 1), .10, 3, "#FFC27E", .12)
w = sc.world; w.use_nodes = True; bg = next(n for n in w.node_tree.nodes if n.type == "BACKGROUND"); bg.inputs[0].default_value = s.renk("#56627A"); bg.inputs[1].default_value = .80
z.alan("Gok", (2*G, -4.5, 6.5), (2*G, 0, 1), 9, 400, "#A9B4CC", 5, yansima=False)

cd = bpy.data.cameras.new("Kamera"); cam = bpy.data.objects.new("Kamera", cd); col.objects.link(cam); sc.camera = cam; cam.rotation_euler = (math.radians(90), 0, 0); cd.clip_start = .05
if A.dikey: cd.sensor_fit = "VERTICAL"; cd.sensor_height = 24; cd.lens = 27; CY, CZ, cd.shift_y = -2.95, 1.42, .012
elif A.genel: cd.lens = 30; CY, CZ = -11, 1.6
else: cd.sensor_fit = "HORIZONTAL"; cd.lens = 34; CY, CZ, cd.shift_y = -3.55, 1.36, .012
s.render_ayar(A.en, A.boy, A.ornek, "AgX - Medium High Contrast"); sc.cycles.max_bounces = 7; sc.cycles.diffuse_bounces = 3; sc.cycles.glossy_bounces = 4; sc.cycles.transmission_bounces = 7; sc.cycles.transparent_max_bounces = 8
sc.cycles.caustics_reflective = sc.cycles.caustics_refractive = False; sc.cycles.adaptive_threshold = .03; sc.cycles.sample_clamp_indirect = 4; sc.render.use_persistent_data = True; sc.view_settings.exposure = .35
if A.blend: s.kaydet(A.blend)
os.makedirs(A.cikti, exist_ok=True)
def git(x): cam.location = (x, CY, CZ)
if A.dukkan:
    for i in map(int, A.dukkan.split(",")):
        git(i*G); t = time.time(); print(A.maske or s.render(f"{A.cikti}/{D[i]['id']}.png"), round(time.time()-t, 1), flush=True)
    import ekranlar
    for i in map(int, A.dukkan.split(",")): git(i*G); ekranlar.kaydet(f"{A.cikti}/{D[i]['id']}", A.en, A.boy, lambda o: abs(o.matrix_world.translation.x-i*G) < G/2)
if A.genel: git(2*G); print(s.render(A.cikti+"/genel.png"))
if A.yol:
    a, b, n = A.yol.split(","); a, b, n = float(a), float(b), int(n); sc.render.use_motion_blur = True; sc.render.motion_blur_shutter = .5; e = lambda t: t*t*(3-2*t); bpy.context.preferences.edit.keyframe_new_interpolation_type = "LINEAR"
    for k in range(-1, n+2): git((a+(b-a)*e(min(1, max(0, k/(n+1)))))*G); cam.keyframe_insert("location", frame=k+10)
    for k in range(1, n+1):
        y = f"{A.cikti}/{int(a)}{int(b)}-{k:02d}.png"
        if os.path.exists(y): continue
        sc.frame_set(k+10); t = time.time(); s.render(y); print(y, round(time.time()-t, 1), flush=True)
