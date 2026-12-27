"""Tezgâh üstü sahneler. python tezgah.py SAHNE CIKTI EN BOY ORNEK
SAHNE: acik (web sitesi), paket (e-ticaret), defter (özel yazılım), onay (yapay zekâ), not (çağrı), p-<proje> (proje sayfası)"""
import sys, os, math, random, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy
from mathutils import Vector, Matrix
import studyo as s, malz as z, cihaz as c
from PIL import Image, ImageDraw, ImageFont, ImageFilter
KL = "/home/claude/is/"; SAHNE, CIK, EN, BOY, ORN = sys.argv[1], sys.argv[2], *map(int, sys.argv[3:6])
sc = s.temiz_sahne(); col = sc.collection; random.seed(4); m = c.malzemeler(); pr = z.pirinc("Pirinc"); mer = z.mermer("Mermer", olcek=1.1)
PR = SAHNE[2:] if SAHNE.startswith("p-") else None
INT = KL+"font/Inter-600.ttf"; CAV = KL+"font/Caveat-500.ttf"; EBG = KL+"font/EBG-500.ttf"
def grup(ad, *ob, konum=(0, 0, 0), don=0):
    g = bpy.data.objects.new(ad, None); col.objects.link(g)
    for o in ob: o.parent = g
    g.location = konum; g.rotation_euler.z = math.radians(don); return g
def levha_doku(ad, w, h, yol, puruz=.85, kal=.0006, r=.002):
    mt = s.malzeme(ad, "#FFFFFF", 0, puruz, **{"Subsurface Weight": .05, "Subsurface Scale": .002}); N, L, B = c.dugum(mt); t = N.new("ShaderNodeTexImage"); t.image = bpy.data.images.load(yol, check_existing=False); L.new(t.outputs[0], B.inputs["Base Color"])
    n = N.new("ShaderNodeTexNoise"); n.inputs["Scale"].default_value = 1100; ko = N.new("ShaderNodeTexCoord"); L.new(ko.outputs["Object"], n.inputs["Vector"]); b = N.new("ShaderNodeBump"); b.inputs["Strength"].default_value = .15; b.inputs["Distance"].default_value = .0002; L.new(n.outputs[0], b.inputs["Height"]); L.new(b.outputs[0], B.inputs["Normal"])
    a = c.loft(ad+" alt", [(w, h, r, 0), (w, h, r, kal)], mat=mt); u = c.levha(ad, w, h, r, kal+.00005, mt, col); return [a, u]
def zil(konum, k=1.0):
    P = [s.ata(s.donel("Zil taban", [(0, 0), (.030, 0), (.0315, .0012), (.0315, .004), (.030, .0055), (.012, .007), (0, .007)], 96), z.ahsap("Zil ahsap", "#4A2416", "#1E0C07", 3)),
     s.ata(s.donel("Zil can", [(.0275, .0095), (.0282, .0090), (.0285, .0100), (.0272, .0150), (.0240, .0215), (.0185, .0265), (.0110, .0296), (.0040, .0306), (0, .0307), (0, .0299), (.0040, .0298), (.0108, .0288), (.0180, .0258), (.0234, .0210), (.0265, .0147), (.0275, .0095)], 128), z.pirinc("Zil pirinc", "#D6A968", .14, .2)),
     s.ata(s.donel("Zil dugme", [(0, .0300), (.0052, .0300), (.0056, .0312), (.0040, .0330), (.0022, .0338), (.0020, .0372), (.0042, .0378), (.0062, .0392), (.0064, .0410), (.0050, .0428), (.0022, .0438), (0, .0440)], 64), pr)]
    g = grup("Zil", *P, konum=konum); g.scale = (k,)*3; return g
def kalem(konum, don, yat=True):
    gv = s.malzeme("Kalem govde", "#3A0913", 0, .12, **{"Coat Weight": 1.0}); L_ = .138
    P = [s.ata(s.donel("Kalem", [(.0030, .020), (.0048, .028), (.0056, .05), (.0056, .098), (0, .098)], 48), gv), s.ata(s.donel("Kapak", [(.0060, .070), (.0060, .128), (.0050, .136), (0, .1385)], 48), gv),
         s.ata(s.donel("Halka", [(.0061, .069), (.0064, .0695), (.0064, .0735), (.0061, .074)], 48), pr), s.ata(s.donel("Uc", [(0, 0), (.0006, .001), (.0022, .012), (.0030, .021), (0, .021)], 32), pr), s.ata(s.kutu("Klips", (.0022, .0012, .040), (0, -.0072, .112), .0004), pr)]
    g = grup("Kalem", *P); g.rotation_euler = (math.radians(90-1.2), 0, math.radians(don)); g.location = konum; return g
def laptop(ad, konum, don, guc=1.35, aci=111):
    k, _, cl, _ = c.dizustu(m, KL+"font/Inter-500.ttf", aci, f"{KL}doku/{ad}-pc.png", guc); k.location = konum; k.rotation_euler.z = math.radians(don); return k
def telefon(ad, konum, don, yat=False, guc=1.35, egim=-12, gorsel=None):
    k, _, cl = c.telefon(m, gorsel or f"{KL}doku/{ad}-tel.png", guc, "TEL")
    if yat: k.rotation_euler = (math.radians(-90), 0, 0); g = bpy.data.objects.new("Yat", None); col.objects.link(g); k.parent = g; k.location = (0, -.0735, .0080); g.location = konum; g.rotation_euler.z = math.radians(don); return g
    y = c.loft("Yuva", [(.052, .030, .005, 0), (.054, .032, .006, .0006), (.054, .032, .006, .0072), (.0528, .0308, .0054, .0080)], mat=pr); y.location = konum; y.rotation_euler.z = math.radians(don); k.location = Vector(konum)+Vector((0, 0, .0048)); k.rotation_euler = (math.radians(egim), 0, math.radians(don)); return k
def kutu_koli(w, d, h, konum, don, hx="#A87B4C", bant="#5E1524"):
    kr = s.malzeme("Kraft", hx, 0, .85, 0, .012, 1400); N, L, B = c.dugum(kr); ko = N.new("ShaderNodeTexCoord"); n = N.new("ShaderNodeTexNoise"); n.inputs["Scale"].default_value = 420; L.new(ko.outputs["Object"], n.inputs["Vector"]); r = z._ramp(N, L, n.outputs[0], [(.35, "#9C7245"), (.65, hx)]); L.new(r.outputs[0], B.inputs["Base Color"])
    bn = s.malzeme("Bant", bant, 0, .28, **{"Coat Weight": .4}); P = [s.ata(s.kutu("Koli", (w, d, h), (0, 0, h/2), .0022), kr), s.ata(s.kutu("Bant ust", (w+.0008, .024, .0005), (0, 0, h+.0002), 0), bn)]
    P += [s.ata(s.kutu("Bant yan", (.0005, .024, .035), (sx*(w/2+.0003), 0, h-.0170), 0), bn) for sx in (-1, 1)]; P.append(s.ata(s.kutu("Kanat", (w*.995, .0008, .0006), (0, 0, h+.0001), 0), s.malzeme("Cizgi", "#3A2614", 0, 1)))
    return grup("Koli", *P, konum=konum, don=don)

def yazi_gorsel(yol, W, H, zemin, isler, cizgi=None):
    im = Image.new("RGB", (W, H), zemin); d = ImageDraw.Draw(im)
    if cizgi: cizgi(d)
    for x, y, t, f, b, r, a in isler: d.text((x, y), t, font=ImageFont.truetype(f, b), fill=r, anchor=a)
    im.save(yol); return yol

TZ = ("#57351F", "#35200F"); FON = KL+"doku/arka.exr"; fguc = 1.0; hedef = (0, 0, .06); kam = (0, -.95, .42); mercek = 60; fstop = 9; sx_ = 0; tez = None
if SAHNE == "acik":
    # Dükkân kapısındaki tabela: AÇIK. Yanında aynı dükkânın sitesi
    laptop("karolivia", (.055, .06, 0), -12)
    parlak = s.malzeme("Fildisi harf", "#F3E3C6", 0, .4, **{"Emission Color": s.renk("#FFDFAE"), "Emission Strength": .9})
    tb = s.malzeme("Tabela boya", "#6A1628", 0, .3, .08, .05, 40, **{"Coat Weight": .6}); g = c.loft("Tabela", [(.150, .078, .010, -.004), (.154, .082, .012, -.003), (.154, .082, .012, .003), (.150, .078, .010, .004)], mat=tb)
    yz = c.yaz("Acik", "AÇIK", .050, EBG, parlak, col, (0, -.001, .0042), kalin=.0008); cz = c.loft("Cizgi", [(.142, .070, .008, .0041), (.142, .070, .008, .0046), (.139, .067, .007, .0046), (.139, .067, .007, .0041)], False, False, pr)
    d1 = [s.ata(s.silindir("Direk", .0028, .150, (sx*.066, 0, 0), .0006, 32), pr) for sx in (-1, 1)]+[s.ata(s.kutu("Ust cubuk", (.138, .005, .005), (0, 0, .150), .0012), pr), s.ata(s.kutu("Ayak", (.150, .050, .006), (0, 0, .003), .002), pr)]
    zn = [s.ata(s.silindir("Zincir", .0009, .022, (sx*.058, 0, .128), 0, 12), pr) for sx in (-1, 1)]
    t = grup("Levha", g, yz, cz); t.rotation_euler.x = math.radians(90); t.location = (0, -.001, .088); t2 = grup("Tabela ayak", t, *d1, *zn, konum=(-.135, -.115, 0), don=14); hedef = (-.040, -.02, .086); kam = (-.07, -.98, .27)
elif SAHNE == "paket":
    TZ = ("#8A6A48", "#5A4028"); FON = KL+"doku/fon-luevra.png"; fguc = 1.5
    kutu_koli(.21, .16, .105, (-.10, .09, 0), 11); kutu_koli(.155, .125, .075, (-.085, .085, .106), -9); kutu_koli(.13, .10, .06, (-.155, -.085, 0), -17)
    telefon("luevra", (.085, -.030, 0), -16, guc=1.4)
    et = yazi_gorsel(KL+"doku/etiket.png", 700, 440, "#F3EBDD", [(50, 60, "KARGO", INT, 62, "#3A0913", "la"), (50, 360, "Teşekkür ederiz", CAV, 84, "#3A0913", "ls")], lambda d: ([d.rectangle((24, 24, 676, 416), outline="#3A0913", width=6)], [d.line((50, 165+i*46, 420-(i % 2)*90, 165+i*46), fill="#B8A98F", width=10) for i in range(3)], [d.rectangle((470+i*13, 150, 470+i*13+random.choice((4, 7, 9)), 290), fill="#1A1210") for i in range(14)]))
    E = levha_doku("Kargo etiketi", .072, .045, et); g = grup("Etiket", *E, konum=(-.072, .062, .1817), don=-9)
    hedef = (-.045, 0, .078); kam = (-.02, -.90, .30)
elif SAHNE == "defter":
    TZ = ("#4A2A1A", "#241208"); FON = KL+"doku/fon-roveta.png"; fguc = 1.5
    sat = [("09.00", "saç"), ("10.00", "sakal"), ("11.00", ""), ("12.00", "saç, sakal"), ("13.00", ""), ("14.00", "saç"), ("15.00", "çocuk"), ("16.00", "")]
    def cz(d):
        for i in range(9): d.line((60, 240+i*130, 1140, 240+i*130), fill="#C9B796", width=4)
        d.line((300, 170, 300, 1290), fill="#B98A8A", width=5)
    P1 = yazi_gorsel(KL+"doku/defter1.png", 1200, 1500, "#EEE3CC", [(80, 90, "Randevu", EBG, 92, "#5B1322", "la")]+[(90, 335+i*130, a, INT, 50, "#6B5F58", "ls") for i, (a, b) in enumerate(sat)]+[(340, 340+i*130, b, CAV, 104, "#1F2C52", "ls") for i, (a, b) in enumerate(sat)], cz)
    P2 = yazi_gorsel(KL+"doku/defter2.png", 1200, 1500, "#EEE3CC", [(90, 335+i*130, a, INT, 50, "#6B5F58", "ls") for i, (a, b) in enumerate(sat)], cz)
    dr = s.malzeme("Defter deri", "#3B2015", 0, .5, .1, .3, 300); kp = s.ata(s.kutu("Defter kapak", (.316, .200, .004), (0, 0, .002), .0016), dr); bl = [s.ata(s.kutu("Blok", (.150, .190, .010), (sx*.0765, 0, .009), .0012), s.malzeme("Yaprak", "#DCCDB0", 0, .9)) for sx in (-1, 1)]
    A1 = levha_doku("Sayfa1", .150, .1875, P1); A2 = levha_doku("Sayfa2", .150, .1875, P2)
    for o in A1: o.location.x = -.0765; o.location.z = .0142
    for o in A2: o.location.x = .0765; o.location.z = .0142
    grup("Defter", kp, *bl, *A1, *A2, konum=(-.065, .0, 0), don=9); kalem((.060, .045, .0215), 128)
    telefon("roveta", (.165, -.035, 0), -17, guc=1.4); hedef = (-.012, .0, .046); kam = (-.02, -.88, .50)
elif SAHNE == "onay":
    TZ = ("#B9A284", "#8A7252")
    def cz(d):
        d.rectangle((40, 40, 1160, 1560), outline="#C9B796", width=5)
        for i, t in enumerate(("Mesajı oku", "Cevabı hazırla", "Tarihi kontrol et")):
            y = 380+i*170; d.rounded_rectangle((110, y, 190, y+80), 14, outline="#5B1322", width=8); d.line((125, y+42, 146, y+64, 180, y+14), fill="#5B1322", width=12, joint="curve")
        d.line((110, 1010, 1090, 1010), fill="#C9B796", width=5)
        im2 = Image.new("RGBA", (760, 300), (0, 0, 0, 0)); e = ImageDraw.Draw(im2); e.rounded_rectangle((12, 12, 748, 288), 34, outline=(122, 20, 40, 235), width=16); e.text((380, 150), "ONAYLANDI", font=ImageFont.truetype(INT, 116), fill=(122, 20, 40, 235), anchor="mm"); im2 = im2.rotate(9, expand=True, resample=Image.BICUBIC)
        px = im2.load(); random.seed(2)
        for _ in range(5200):
            x, y = random.randrange(im2.width), random.randrange(im2.height); r_, g_, b_, a_ = px[x, y]
            if a_: 
                for dx in range(2):
                    for dy in range(2):
                        if x+dx < im2.width and y+dy < im2.height: px[x+dx, y+dy] = (r_, g_, b_, 40)
        d._image.paste(im2, (240, 1090), im2)
    P = yazi_gorsel(KL+"doku/onay.png", 1200, 1600, "#F1E8D6", [(110, 150, "Yapıldı, son söz sizde", EBG, 96, "#3A0913", "la")]+[(230, 444+i*170, t, INT, 58, "#3B302C", "ls") for i, t in enumerate(("Mesajı oku", "Cevabı hazırla", "Tarihi kontrol et"))], cz)
    K_ = levha_doku("Kagit", .180, .240, P); alt = s.ata(s.kutu("Altlik", (.215, .285, .006), (0, 0, .003), .002), z.ahsap("Altlik", "#6B4026", "#40230F", 5, .4, "Y")); kl = [s.ata(s.kutu("Klips", (.074, .020, .008), (0, .128, .011), .003), pr), s.ata(s.kutu("Klips2", (.050, .012, .016), (0, .137, .014), .004), pr)]
    for o in K_: o.location = (0, -.006, .0062)
    grup("Klipsli altlik", alt, *K_, *kl, konum=(-.055, .02, 0), don=10)
    sp_ = z.ahsap("Kase sap", "#7A3324", "#3A120C", 4, .25, "Z", .8); P_ = [s.ata(s.kutu("Kase taban", (.064, .030, .012), (0, 0, .007), .003), sp_), s.ata(s.kutu("Lastik", (.062, .028, .003), (0, 0, .0010), .0005), m.lastik), s.ata(s.donel("Sap", [(.007, .012), (.0085, .018), (.0075, .032), (.012, .050), (.0165, .064), (.0150, .078), (.008, .086), (0, .088)], 64), sp_), s.ata(s.donel("Bilezik", [(.0092, .012), (.0100, .013), (.0100, .017), (.0090, .018)], 64), pr)]
    k_ = grup("Kase", *P_, konum=(.105, -.075, 0), don=-24); telefon("cizhocam", (.160, .075, 0), -15, guc=1.0); hedef = (.018, .0, .050); kam = (.0, -.72, .44)
elif SAHNE == "not":
    # Sipariş fişi: müşterinin birkaç cümlesi
    def cz(d):
        for i in range(8): d.line((90, 330+i*128, 1110, 330+i*128), fill="#D9C3AE", width=4)
        d.line((190, 40, 190, 1360), fill="#C98A8A", width=5)
    P = yazi_gorsel(KL+"doku/not.png", 1200, 1400, "#F4ECDB", [(230, 318+i*128, t, CAV, 122, "#1F2A4D", "ls") for i, t in enumerate(("Merhaba,", "küçük bir kafem var.", "Menü, fotoğraflar ve", "yol tarifi olan bir", "site istiyorum."))], cz)
    alt = [s.ata(s.kutu("Blok", (.1496, .1746, .012), (0, 0, .006), .0008), s.malzeme("Yaprak", "#E3D6BC", 0, .9)), s.ata(s.kutu("Sirt", (.1515, .020, .0145), (0, .0785, .0070), .002), s.malzeme("Sirt", "#4A0E1B", 0, .45, .08, .2, 300))]; K_ = levha_doku("Not", .150, .175, P)
    for o in K_: o.location.z = .0122
    grup("Bloknot", *alt, *K_, konum=(.02, .0, 0), don=-8); kalem((.118, .060, .0065), 152); zil((.235, .070, 0), 1.25); hedef = (.080, .0, .02); kam = (.05, -.74, .55); mercek = 51 if EN > BOY*1.5 else 92; sx_ = -.17 if EN > BOY*1.5 else -.10
    kf = s.ata(s.donel("Fincan", [(0, .004), (.018, .004), (.024, .008), (.034, .030), (.0375, .052), (.0362, .052), (.0325, .030), (.022, .010), (0, .009)], 80), s.malzeme("Porselen", "#EFE7DA", 0, .15, **{"Coat Weight": .8})); kh = s.ata(s.donel("Kahve", [(0, .046), (.0355, .046)], 64), s.malzeme("Kahve", "#1A0B05", 0, .08)); tb = s.ata(s.donel("Tabak", [(0, 0), (.036, 0), (.040, .002), (.062, .008), (.062, .0095), (.040, .0045), (0, .0035)], 96), s.malzeme("Porselen2", "#EFE7DA", 0, .15, **{"Coat Weight": .8}))
    bpy.ops.mesh.primitive_torus_add(major_radius=.013, minor_radius=.003, major_segments=48, location=(.043, 0, .030), rotation=(math.pi/2, 0, 0)); kl = bpy.context.object; s.ata(kl, kf.data.materials[0]); grup("Kahve fincani", kf, kh, tb, kl, konum=(.215, -.075, 0), don=-30)
elif PR:
    BG = {"luevra": (("#241016", "#120609"), "#EFE4D8"), "karolivia": (("#8A6A48", "#4E3824"), None), "kats": (("#2A3444", "#141B26"), None), "roveta": (("#4A2A1A", "#1E0E07"), None), "cizhocam": (("#B99A72", "#7A5C3C"), None), "ofice": (("#C9B79C", "#8F7A5E"), None)}
    TZ = BG[PR][0]; bl = f"{KL}cikti/dikeyson/{PR}.png"
    if os.path.exists(bl): im = Image.open(bl).convert("RGB"); im = im.crop((0, int(im.height*.05), im.width, int(im.height*.80))).filter(ImageFilter.GaussianBlur(im.width*.013)); im.save(f"{KL}doku/fon-{PR}.png"); FON = f"{KL}doku/fon-{PR}.png"
    fguc = 1.5; laptop(PR, (-.015, .03, 0), -13, guc=1.0 if PR in ("cizhocam", "ofice") else 1.45); telefon(PR, (.150, -.115, 0), -22, guc=1.0 if PR in ("cizhocam", "ofice") else 1.45)
    hedef = (.022, 0, .097); kam = (.03, -.98, .28); mercek = 64
s.ata(s.kutu("Tezgah", (5, 1.7, .05), (0, .10, -.025), .005), tez or z.ahsap("Tezgah ceviz", *TZ, 1.15, .34, "X", .35))
cd = bpy.data.cameras.new("Kamera"); cam = bpy.data.objects.new("Kamera", cd); col.objects.link(cam); sc.camera = cam; cd.lens = mercek; cam.location = kam; s._bak(cam, hedef); cd.clip_start = .05; cd.shift_x = sx_
cd.dof.use_dof = True; cd.dof.focus_distance = (Vector(hedef)-Vector(kam)).length-.03; cd.dof.aperture_fstop = fstop
sc.render.resolution_x, sc.render.resolution_y = EN, BOY; bpy.context.view_layer.update()
v = [cam.matrix_world@(Vector(p)*(3.0/-p.z)) for p in cd.view_frame(scene=sc)]
if FON.endswith("arka.exr") and kam[2] < .45: pass
me = bpy.data.meshes.new("Fon"); me.from_pydata(v, [], [(0, 1, 2, 3)]); uv = me.uv_layers.new(name="UV")
for l, q in zip(uv.data, ((1, 1), (1, 0), (0, 0), (0, 1))): l.uv = q
mt = bpy.data.materials.new("Fon"); mt.use_nodes = True; N = mt.node_tree.nodes; L = mt.node_tree.links; N.clear(); e = N.new("ShaderNodeEmission"); o_ = N.new("ShaderNodeOutputMaterial"); i = N.new("ShaderNodeTexImage"); i.image = bpy.data.images.load(FON); L.new(i.outputs[0], e.inputs[0]); L.new(e.outputs[0], o_.inputs[0]); e.inputs[1].default_value = fguc; me.materials.append(mt); b = bpy.data.objects.new("Fon", me); col.objects.link(b); b.visible_shadow = False
w = sc.world; w.use_nodes = True; bg = next(n for n in w.node_tree.nodes if n.type == "BACKGROUND"); bg.inputs[0].default_value = s.renk("#3A2422"); bg.inputs[1].default_value = .30
z.alan("Ana", (-.70, -.70, .95), (0, -.02, .05), .5, 14, "#FFEEDC", .5, yansima=False); z.alan("Kenar sol", (-.62, .55, .42), (-.05, .03, .10), .16, 5, "#FFC68A", .6, yansima=False); z.alan("Kenar sag", (.60, .60, .46), (.05, .03, .10), .16, 9, "#FFD9B0", .6, yansima=False); z.alan("Ust serit", (-.15, -.35, 1.1), (0, 0, 0), .9, 4, "#FFE9D6", .10)
if "PC" in bpy.data.collections: ty = z.alan("Tabla yansimasi", (.05, .75, .42), (0, 0, .03), .75, 2.1, "#FFE4CC", .34); ty.visible_diffuse = False; ty.light_linking.receiver_collection = bpy.data.collections["PC"]
s.render_ayar(EN, BOY, ORN); sc.cycles.max_bounces = 7; sc.cycles.diffuse_bounces = 3; sc.cycles.caustics_reflective = sc.cycles.caustics_refractive = False; sc.cycles.adaptive_threshold = .02; sc.view_settings.exposure = .3
t = time.time(); MASKE = "--maske" in sys.argv; print(SAHNE, MASKE or s.render(CIK), round(time.time()-t, 1))
import ekranlar; ekranlar.kaydet(CIK[:-4], EN, BOY)
