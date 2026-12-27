"""Vitrin: her proje için tek dükkân cephesi, tam karşıdan. Vitrinde tek şey durur: geniş karede ekran, dikeyde telefon.
python vitrin.py KLASOR EN BOY ORNEK --dukkan 0,1,.. [--dikey] [--maskesiz]
Sahne tek dükkândır; her marka için boya, iç duvar ve ekran değişir. Dünya ışığı: Blender'la gelen CC0 "city.exr" (yalnızca ışık ve yansıma)."""
import sys, os, math, argparse, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy
import studyo as s, cihaz as c, malz as z
KL = "/home/claude/is/"
ap = argparse.ArgumentParser(); ap.add_argument("cikti"); ap.add_argument("en", type=int); ap.add_argument("boy", type=int); ap.add_argument("ornek", type=int)
ap.add_argument("--dukkan", default="0"); ap.add_argument("--dikey", action="store_true"); ap.add_argument("--maskesiz", action="store_true")
A = ap.parse_args()
# boya: doğrama (koyu), ic: aynı tonun açığı, guc: ekran parlaklığı
D = [dict(id="luevra", ad="CASE DE LUEVRA", boya="#3C0D18", ic="#8F776C", font="font/EBG-500.ttf", guc=1.5),
     dict(id="karolivia", ad="KAROLIVIA", boya="#20291D", ic="#8B8F80", font="font/EBG-500.ttf", guc=1.35),
     dict(id="kats", ad="KATS", boya="#131C2C", ic="#848D98", font="font/Inter-600.ttf", guc=1.5),
     dict(id="roveta", ad="ROVETA", boya="#251C17", ic="#93877D", font="font/EBG-500.ttf", guc=1.4),
     dict(id="cizhocam", ad="ÇİZ HOCAM", boya="#2B213D", ic="#908C9C", font="font/Inter-600.ttf", guc=1.65)]
DIK = A.dikey
# Ölçüler (metre). PW: cephenin dış yarı eni, PL: ayak eni, H*: denizlik, vitrin üstü, tabela üstü
if DIK: PW, PL, HD, HU, HT, VW, ALT = .80, .085, .20, 1.66, 1.905, 1.735, -.082
else:   PW, PL, HD, HU, HT, VW, ALT = 1.405, .105, .235, 1.655, 1.915, 3.10, -.090
IC = PW-PL            # vitrin boşluğunun yarı eni
DER = .74             # vitrin derinliği

def kur(d):
    s.temiz_sahne(); c.FONT.clear(); sc = bpy.context.scene; col = sc.collection
    # ---------- malzeme
    def boya(ad, hx, eski=1.0):
        """Fırçayla sürülmüş saten boya: dikey fırça izi, köşelerde açılma, altta toz."""
        m = s.malzeme(ad, hx, 0, .36, **{"Coat Weight": .35, "Coat Roughness": .16, "Specular IOR Level": .42}); N, L, B = c.dugum(m)
        ko = N.new("ShaderNodeNewGeometry").outputs["Position"]; mp = N.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (1, 1, .06); L.new(ko, mp.inputs["Vector"])
        fi = z._nz(N, L, mp.outputs[0], 130, 5, 0, .65); bu = z._nz(N, L, ko, 3.1, 6, .5); le = z._nz(N, L, ko, 26, 8, .8, .7)
        r0 = s.renk(hx); acik = tuple(v*1.34+.005 for v in r0[:3])+(1,); koyu = tuple(v*.70 for v in r0[:3])+(1,)
        t = z._mix(N, L, z._mat(N, L, "ADD", z._mat(N, L, "MULTIPLY", bu.outputs[0], .6), z._mat(N, L, "MULTIPLY", fi.outputs[0], .4)), koyu, acik)
        cp = z._nz(N, L, ko, 62, 5, .3, .6); cb = z._nz(N, L, ko, 4.2, 3)  # seyrek ufak dökülmeler
        t = z._mix(N, L, z._mat(N, L, "MULTIPLY", z._mat(N, L, "MULTIPLY", z._mat(N, L, "SUBTRACT", cp.outputs[0], .70, True), 14, True), z._mat(N, L, "MULTIPLY", z._mat(N, L, "SUBTRACT", cb.outputs[0], .50, True), 5*eski, True), True), t, tuple(min(1, v*1.7+.03) for v in r0[:3])+(1,))
        bv = N.new("ShaderNodeBevel"); bv.samples = 2; bv.inputs[0].default_value = .0045; g = N.new("ShaderNodeNewGeometry"); dt = N.new("ShaderNodeVectorMath"); dt.operation = "DOT_PRODUCT"; L.new(bv.outputs[0], dt.inputs[0]); L.new(g.outputs["Normal"], dt.inputs[1])
        ke = z._mat(N, L, "MULTIPLY", z._mat(N, L, "SUBTRACT", .985, dt.outputs["Value"], True), 9, True); ke = z._mat(N, L, "MULTIPLY", ke, z._mat(N, L, "MULTIPLY", z._mat(N, L, "SUBTRACT", le.outputs[0], .46, True), 7*eski, True), True)
        t = z._mix(N, L, ke, t, tuple(min(1, v*2.2+.045) for v in r0[:3])+(1,))
        xyz = N.new("ShaderNodeSeparateXYZ"); L.new(ko, xyz.inputs[0]); toz = z._mat(N, L, "MULTIPLY", z._mat(N, L, "SUBTRACT", 1, z._mat(N, L, "DIVIDE", xyz.outputs[2], .22), True), z._mat(N, L, "MULTIPLY", bu.outputs[0], .30), True)
        t = z._mix(N, L, toz, t, s.renk("#5E554B")); L.new(t, B.inputs["Base Color"])
        mr = N.new("ShaderNodeMapRange"); mr.inputs["From Min"].default_value = .3; mr.inputs["From Max"].default_value = .7; mr.inputs["To Min"].default_value = .28; mr.inputs["To Max"].default_value = .50; L.new(le.outputs[0], mr.inputs[0]); L.new(mr.outputs[0], B.inputs["Roughness"])
        b = N.new("ShaderNodeBump"); b.inputs["Strength"].default_value = .55; b.inputs["Distance"].default_value = .0016; L.new(z._mat(N, L, "ADD", fi.outputs[0], z._mat(N, L, "MULTIPLY", le.outputs[0], .8)), b.inputs["Height"]); L.new(b.outputs[0], B.inputs["Normal"]); return m
    B1 = boya("Boya", d["boya"]); IM = s.malzeme("Ic duvar", d["ic"], 0, .82, .06, .05, 40)
    pr = s.malzeme("Altin varak", "#D9B87E", .45, .34, .10, .10, 90)
    cel = c.metal_mat("Celik", "#6E6A66", .34)
    cam_m = s.malzeme("Vitrin cami"); N, L, _ = c.dugum(cam_m); N.clear(); o_ = N.new("ShaderNodeOutputMaterial"); mx = N.new("ShaderNodeMixShader"); tr = N.new("ShaderNodeBsdfTransparent"); gl = N.new("ShaderNodeBsdfGlossy"); gl.inputs["Roughness"].default_value = .0
    fr = N.new("ShaderNodeFresnel"); fr.inputs[0].default_value = 1.42; L.new(fr.outputs[0], mx.inputs[0]); L.new(tr.outputs[0], mx.inputs[1]); L.new(gl.outputs[0], mx.inputs[2]); L.new(mx.outputs[0], o_.inputs[0])
    # ---------- kalıp araçları
    def silme(ad, yari, prof, mat, y0=0.0, x=0.0):
        """Önü ve iki yanı dönen profil: prof = [(çıkıntı, z)]. Köşeler gönye."""
        v = []; f = []
        for ck, h in prof: v += [(x-yari-ck, y0+.05, h), (x-yari-ck, y0-ck, h), (x+yari+ck, y0-ck, h), (x+yari+ck, y0+.05, h)]
        n = len(prof)
        for i in range(n-1):
            for k in range(3): a = i*4+k; f.append((a, a+1, a+5, a+4))
        f += [(3, 2, 1, 0), tuple((n-1)*4+k for k in range(4))]
        return s.ata(s.yumusat(s._nesne(ad, v, f, (0, 0, 0)), .0016, 25), mat)
    def halka(ad, x0, x1, z0, z1, prof, mat, kapak=True):
        """İçe doğru kademelenen çerçeve: prof = [(içeri, y)]."""
        v = []; f = []
        for i, y in prof: v += [(x0+i, y, z0+i), (x1-i, y, z0+i), (x1-i, y, z1-i), (x0+i, y, z1-i)]
        n = len(prof)
        for j in range(n-1):
            for k in range(4): a = j*4+k; b = j*4+(k+1) % 4; f.append((a, b, b+4, a+4))
        if kapak: f.append(tuple((n-1)*4+k for k in range(4)))
        o = s._nesne(ad, v, f, (0, 0, 0)); return s.ata(s.yumusat(o, .0012, 20), mat)
    def K(ad, boyut, konum, mat, pah=.003): return s.ata(s.kutu(ad, boyut, konum, pah), mat)
    # ---------- cephe
    K("Alt govde", (2*IC, .10, HD), (0, .03, HD/2), B1); 
    say = 1 if DIK else 3; e = 2*IC/say
    for i in range(say): halka("Kaset", -IC+i*e+.035, -IC+(i+1)*e-.035, .062, HD-.045, [(i_*(.55 if DIK else 1), y_) for i_, y_ in ((0, -.0195), (0, -.032), (.010, -.034), (.018, -.026), (.022, -.0215), (.040, -.0225), (.058, -.031))], B1)
    silme("Etek", IC+.001, [(.034, -.01), (.034, .038), (.030, .044), (.021, .048)], B1)
    silme("Denizlik", IC, [(.024, HD-.018), (.030, HD-.014), (.034, HD-.004), (.058, HD), (.060, HD+.006), (.060, HD+.018), (.055, HD+.024), (.0, HD+.034)], B1)
    # ayaklar
    for sx in (-1, 1):
        x = sx*(PW-PL/2); w = PL/2
        K("Ayak", (PL, .14, HU), (x, .02, HU/2), B1); halka("Ayak pano", x-w+.022, x+w-.022, HD+.075, HU-.075, [(0, -.0495), (0, -.054), (.005, -.056), (.009, -.051), (.012, -.0498)], B1)
        silme("Ayak kaide", w, [(.018, -.01), (.018, HD-.006), (.014, HD+.004), (.006, HD+.012), (.002, HD+.024)], B1, -.05, x)
        silme("Ayak baslik", w, [(.001, HU-.052), (.006, HU-.046), (.007, HU-.036), (.012, HU-.026), (.016, HU-.008), (.016, HU+.004)], B1, -.05, x)
    # vitrin doğraması ve cam
    G0, G1 = HD+.020, HU
    halka("Dograma", -IC, IC, G0, G1, [(0, .06), (0, -.018), (.030, -.018), (.037, -.013), (.041, -.004), (.043, .004), (.043, .060)], B1, False)
    cx = IC-.040; K("Cam", (2*cx, .001, G1-G0-.08), (0, .012, (G0+G1)/2), cam_m, 0)
    # tabela
    K("Tabela", (2*PW, .12, HT-HU), (0, .012, (HU+HT)/2), B1)
    halka("Tabela cita", -PW+.045, PW-.045, HU+.032, HT-.026, [(0, -.0475), (0, -.0545), (.005, -.0565), (.009, -.0515), (.011, -.0482)], B1, False)
    silme("Alt korniş", PW, [(.0, HU-.008), (.012, HU-.004), (.014, HU+.006), (.006, HU+.012), (.0, HU+.016)], B1, -.048)
    silme("Korniş", PW, [(.0, HT-.012), (.008, HT-.006), (.010, HT+.004), (.018, HT+.016), (.032, HT+.028), (.050, HT+.034), (.054, HT+.038), (.054, HT+.054), (.048, HT+.058), (.0, HT+.066)], B1, -.048)
    t = c.yaz("Tabela yazi", d["ad"], .1, KL+d["font"], pr, col, (0, -.0560, (HU+HT)/2+.004), kalin=.0045); t.rotation_euler.x = math.pi/2; t.data.space_character = 1.14; t.data.bevel_depth = .0007; t.data.bevel_resolution = 2; bpy.context.view_layer.update()
    en_ = t.dimensions.x; t.data.body = "H"; bpy.context.view_layer.update(); bh = t.dimensions.y; t.data.body = d["ad"]  # boy, büyük harf gövdesine göre: Ç ve İ yazıyı küçültmesin
    kat = min(2*(PW-.045)*(.80 if DIK else .62)/en_, (.098 if DIK else .110)/bh); t.data.size *= kat; t.data.align_y = "BOTTOM_BASELINE"; t.location.z = (HU+HT)/2+.004-bh*kat/2
    # ---------- duvar ve kaldırım
    dv = z.siva("Kirec siva", "#544A43", "#463E38", .42, .9, .88)
    # tek parça, dükkânın çevresini saran duvar (ek yeri görünmesin)
    a, b_, h1, h2 = PW-.004, PW+4, HT+.03, HT+4
    s.ata(s._nesne("Duvar", [(-b_, -.012, -.1), (-a, -.012, -.1), (-a, -.012, h1), (-b_, -.012, h1), (-b_, -.012, h2), (-a, -.012, h2), (a, -.012, h2), (a, -.012, h1), (a, -.012, -.1), (b_, -.012, -.1), (b_, -.012, h1), (b_, -.012, h2)],
          [(0, 1, 2, 3), (3, 2, 5, 4), (2, 7, 6, 5), (7, 10, 11, 6), (8, 9, 10, 7)], (0, 0, 0)), dv)
    ym = s.malzeme("Kaldirim", "#4A4642", 0, .36, .22, .22, 7, **{"Coat Weight": .55, "Coat Roughness": .12})
    N, L, B = c.dugum(ym); ko = N.new("ShaderNodeNewGeometry").outputs["Position"]; n1 = z._nz(N, L, ko, 260, 3, 0, .7); n2 = z._nz(N, L, ko, 5, 7, .6)
    L.new(z._mix(N, L, z._mat(N, L, "ADD", z._mat(N, L, "MULTIPLY", n1.outputs[0], .55), z._mat(N, L, "MULTIPLY", n2.outputs[0], .45)), s.renk("#1F1D1B"), s.renk("#7A736B")), B.inputs["Base Color"])
    for i in range(-6, 6):
        for j in range(4): K("Tas", (.596, .396, .06), ((i+.5)*.60+(.3 if j % 2 else 0), -.05-.2-j*.40, -.030-.0015*((i*7+j*3) % 3)), ym, .004)
    K("Derz", (12, 6, .02), (0, -2.0, -.052), s.malzeme("Derz", "#1C1A18", 0, .8), 0)
    # ---------- vitrin içi: sade kutu, tek ton
    ZT = HD+.045; ZU = HU-.030; yt = (ZT+ZU)/2
    K("Ic taban", (2*IC+.1, DER, .04), (0, .03+DER/2, ZT-.02), IM, .001); K("Ic arka", (2*IC+.1, .03, 2.2), (0, .03+DER, yt), IM, .001); K("Ic tavan", (2*IC+.1, DER, .03), (0, .06+DER/2, ZU+.19), IM, 0)
    for sx in (-1, 1): K("Ic yan", (.03, DER, 2.0), (sx*(IC-.005), .06+DER/2, yt+.02), IM, 0)
    K("Alin", (2*IC+.1, .02, .24), (0, .07, ZU+.09), IM, 0)
    z.alan("Vitrin isigi", (-.06*IC, .24, ZU+.165), (-.06*IC, .46, ZT), 2*IC*.92, 23 if DIK else 40, "#FFF0E0", .20)
    # ---------- tek ürün
    cm = c.malzemeler(); cm.kenar = c.metal_mat("Koyu kenar", "#8B837B", .24); cm.govde = c.metal_mat("Koyu govde", "#26221F", .4)
    if DIK:
        H = ZU-ZT-.115; k = H/.1470; T, _, _ = c.telefon(cm, f"{KL}doku/{d['id']}-tel.png", d["guc"], "TEL"); T.scale = (k,)*3; T.location = (0, .26, ZT+.045); T.rotation_euler.x = math.radians(-1.5)
        s.ata(c.loft("Taban", [(H*.36, .20, .012, 0), (H*.36, .20, .012, .034), (H*.355, .195, .010, .037)]), cel).location = (0, .30, ZT)
        s.ata(c.loft("Yuva", [(H*.30, .10, .01, .03), (H*.30, .10, .01, .058)]), cel).location = (0, .315, ZT)
    else:
        h = ZU-ZT-.125; w = h*1.5; P = [c.loft("Panel govde", [(w-.02, h-.02, .012, -.050), (w+.018, h+.018, .014, -.040), (w+.024, h+.024, .016, -.004), (w+.021, h+.021, .015, 0)], mat=cm.govde), c.loft("Panel cam", [(w+.019, h+.019, .013, .0), (w+.019, h+.019, .013, .0012)], mat=cm.cerceve), c.levha("Ekran", w, h, .006, .0014, c.ekran_mat("E", f"{KL}doku/{d['id']}-pc.png", d["guc"]), col)]
        kok = bpy.data.objects.new("Kok", None); col.objects.link(kok)
        for o in P: o.parent = kok
        kok.rotation_euler.x = math.radians(90-1.0); kok.location = (0, .30, ZT+.062+h/2)
        for sx in (-1, 1): K("Ayak dik", (.05, .022, .07), (sx*w*.30, .325, ZT+.035), cel, .002); K("Ayak yat", (.06, .26, .010), (sx*w*.30, .32, ZT+.005), cel, .002)
    # ---------- ışık: bulutlu akşamüstü. Tek yumuşak kaynak sol üstte, dünya yalnızca dolgu ve yansıma
    w_ = sc.world; w_.use_nodes = True; N, L = w_.node_tree.nodes, w_.node_tree.links; bg = next(n for n in N if n.type == "BACKGROUND"); env = N.new("ShaderNodeTexEnvironment")
    env.image = bpy.data.images.load(os.path.join(bpy.utils.resource_path("LOCAL"), "datafiles/studiolights/world/city.exr")); mp = N.new("ShaderNodeMapping"); mp.inputs["Rotation"].default_value[2] = math.radians(200); L.new(N.new("ShaderNodeTexCoord").outputs["Generated"], mp.inputs[0]); L.new(mp.outputs[0], env.inputs[0])
    hs = N.new("ShaderNodeHueSaturation"); hs.inputs["Saturation"].default_value = .45; L.new(env.outputs[0], hs.inputs["Color"]); kis = N.new("ShaderNodeVectorMath"); kis.operation = "MINIMUM"; kis.inputs[1].default_value = (1.4,)*3; L.new(hs.outputs[0], kis.inputs[0]); L.new(kis.outputs[0], bg.inputs[0]); bg.inputs[1].default_value = .42  # güneş kırpılır: bulutlu gün
    z.alan("Gok", (-3.5, -2.7, 4.3), (.2, 0, .9), 1.5, 520, "#F3F3F6", yansima=False)
    # ---------- kamera
    cd = bpy.data.cameras.new("Kamera"); cam = bpy.data.objects.new("Kamera", cd); col.objects.link(cam); sc.camera = cam; cam.rotation_euler = (math.pi/2, 0, 0); cd.clip_start = .05
    VH = VW*A.boy/A.en; UZ = 5.6; CZ = 1.02; cd.sensor_fit = "HORIZONTAL"; cd.sensor_width = 36; cd.lens = 36*UZ/VW; cam.location = (0, -UZ, CZ); cd.shift_y = (ALT+VH/2-CZ)/VW
    print("kare ust", round(ALT+VH, 3), "korniş", HT+.066, "mercek", round(cd.lens))
    s.render_ayar(A.en, A.boy, A.ornek, "AgX - Medium High Contrast"); q = sc.cycles; q.max_bounces = 7; q.diffuse_bounces = 3; q.glossy_bounces = 3; q.transmission_bounces = 4; q.transparent_max_bounces = 8; q.caustics_reflective = q.caustics_refractive = False; q.adaptive_threshold = float(os.environ.get("ESIK", ".03")); q.sample_clamp_indirect = 4
    sc.render.threads_mode = "FIXED"; sc.render.threads = 4; sc.view_settings.exposure = .34

os.makedirs(A.cikti, exist_ok=True); PARCA = os.environ.get("PARCA")  # deneme: "x0,x1,y0,y1" yalnızca bu parçayı çeker
for i in map(int, A.dukkan.split(",")):
    yol = f"{A.cikti}/{D[i]['id']}{'-d' if DIK else ''}"; kur(D[i]); t = time.time()
    if PARCA: q = bpy.context.scene.render; q.use_border = q.use_crop_to_border = True; q.border_min_x, q.border_max_x, q.border_min_y, q.border_max_y = map(float, PARCA.split(","))
    print(s.render(yol+".png"), round(time.time()-t, 1), flush=True)
    if not A.maskesiz:
        import ekranlar; ekranlar._im.clear(); ekranlar.kaydet(yol, A.en, A.boy)
print("BITTI", flush=True)
