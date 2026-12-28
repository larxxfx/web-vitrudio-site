"""Üçüncü tur (28 Aralık): vitrinin içi dolu bir dükkân, dışı güneş alan taş ya da tuğla duvar.
Vitrin: her proje için tek dükkân cephesi, tam karşıdan. Vitrinde tek şey durur: geniş karede ekran, dikeyde telefon.
python vitrin.py KLASOR EN BOY ORNEK --dukkan 0,1,.. [--dikey] [--maskesiz]
Sahne tek dükkândır; her marka için boya, iç duvar ve ekran değişir. Dünya ışığı: Blender'la gelen CC0 "city.exr" (yalnızca ışık ve yansıma)."""
import sys, os, math, argparse, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy
import studyo as s, cihaz as c, malz as z, dogal as d_, gercek as g
from mathutils import Vector
import random
KL = "/home/claude/is/"
ap = argparse.ArgumentParser(); ap.add_argument("cikti"); ap.add_argument("en", type=int); ap.add_argument("boy", type=int); ap.add_argument("ornek", type=int)
ap.add_argument("--dukkan", default="0"); ap.add_argument("--dikey", action="store_true"); ap.add_argument("--maskesiz", action="store_true")
A = ap.parse_args()
# boya: doğrama (koyu), ic: aynı tonun açığı, guc: ekran parlaklığı
D = [dict(id="luevra", ad="CASE DE LUEVRA", boya="#3F0A19", ic="#B9A594", duvar="tas", dr=("#CDBFA9", "#C4B59D", "#D3C7B4", "#BBAC95"), font="font/EBG-500.ttf", guc=1.5),
     dict(id="karolivia", ad="KAROLIVIA", boya="#20291D", ic="#C9BFA8", duvar="siva", dr=("#D8C9AE", "#C9B896"), font="font/EBG-500.ttf", guc=1.35),
     dict(id="kats", ad="KATS", boya="#131C2C", ic="#A9A8A6", duvar="tugla", dr=("#7A5145", "#6C463C", "#86604F", "#5F3E36", "#8F6C5B"), font="font/Inter-600.ttf", guc=1.5),
     dict(id="roveta", ad="ROVETA", boya="#251C17", ic="#A8927C", duvar="tugla", dr=("#6F5848", "#7D6450", "#5F4B3E", "#8A705B"), font="font/EBG-500.ttf", guc=1.4),
     dict(id="cizhocam", ad="ÇİZ HOCAM", boya="#2B213D", ic="#C6C0C4", duvar="siva", dr=("#CFC6C0", "#BFB4AE"), font="font/Inter-600.ttf", guc=1.65)]
DIK = A.dikey
# Ölçüler (metre). PW: cephenin dış yarı eni, PL: ayak eni, H*: denizlik, vitrin üstü, tabela üstü
if DIK: PW, PL, HD, HU, HT, VW, ALT = .80, .085, .20, 1.66, 1.905, 1.735, -.082
else:   PW, PL, HD, HU, HT, VW, ALT = 1.405, .105, .235, 1.655, 1.915, 3.10, -.090
IC = PW-PL            # vitrin boşluğunun yarı eni
DER = .74             # vitrin derinliği

def zemin(ZT):
    m = g.ahsap_mat("mese", (.2, .1, 0), 0, .25, (.35, .7), .6); g.duzlem("Ic taban", 2*IC+.1, DER, m, (0, .03+DER/2, ZT))
def arka(d, ZT, ZU, IM):
    """Vitrinin arka duvarı: LUEVRA'da pilili keten perde, ötekilerde ahşap çıta ya da sıva."""
    Y = .03+DER; W = IC+.05
    if d["id"] == "luevra":
        m = g.keten_mat("#D8C7B0", 1.0, .9); n = 900
        f = lambda u, v: ((u-.5)*2*W, Y-.055-.030*math.sin(u*2*W*52+1.3*math.sin(u*31)+.4*v)*(.75+.25*v)-.008*math.sin(u*2*W*21), ZT+.004+v*(ZU+.2-ZT))
        o = d_.ag("Perde", n, 24, f, m); s.yumusat(o, 0) if False else None
    elif d["id"] in ("karolivia", "roveta", "kats"):
        ad, by = {"karolivia": ("mese", None), "roveta": ("ceviz", "#C9A98C"), "kats": ("koyu", None)}[d["id"]]; m = g.ahsap_mat(ad, (.3, .3, 0), 90, .10, (.4, .8), .6, by)
        g.duzlem("Arka", 2*W, 2.4, s.malzeme("Arka koyu", "#17110D", 0, .9)).rotation_euler.x = math.pi/2; bpy.data.objects["Arka"].location = (0, Y, ZT+1)
        n = int(2*W/.045)
        for i in range(n):
            o = s.ata(s.kutu("Cita", (.030, ZU+.25-ZT, .022), (0, 0, 0), .002), m); o.rotation_euler.x = math.pi/2; o.location = (-W+(i+.5)*.045, Y-.012, (ZT+ZU+.25)/2)
    else: s.ata(s.kutu("Ic arka", (2*W, .03, 2.2), (0, Y, (ZT+ZU)/2), .001), z.siva("Ic siva", "#D3CCC9", "#C6BDBB", .25, 1, .85))
def kaide(x, y, ZT, r, h, m):
    return s.ata(s.donel("Kaide", [(0, 0), (r-.004, 0), (r, .004), (r, h-.005), (r-.005, h), (0, h)], 128, (x, y, ZT)) if False else s.kutu("Kaide", (2*r, 2*r, h), (x, y, ZT+h/2), .004), m)
def urunler(E, id_, ZT, dik=False):
    """Vitrindeki gerçek ürünler: ekranın iki yanında, dizme gibi değil dükkâncı koymuş gibi."""
    X = .455 if dik else IC-.235; tr = d_.tas("Kaide tasi", "#D9CDB9", "#C9BBA4", "#B09F88", .5); y = .20; Ro = random.Random(3)
    def yasla(o, x, y_, z_, don, egim=68, taban=.10):
        """Kitabı ya da panoyu dik, hafif arkaya yaslı durdurur"""
        q = bpy.data.objects.new("Yasla", None); bpy.context.scene.collection.objects.link(q); o.parent = q; o.location = (0, taban, 0); o.rotation_euler = (0, 0, 0); q.rotation_euler = (math.radians(egim), 0, math.radians(don)); q.location = (x, y_, z_); return q
    if id_ == "luevra":
        for sx, h, ren in ((-1, .36, (("#D9D0C0", "#F0E9DB"), ("#4A0A17", "#7A1E2D"))), (1, .25, (("#20304F", "#3A4E78"), ("#D9D0C0", "#F0E9DB")))):
            kaide(sx*X, y+.08, ZT, .085, h, tr); kaide(sx*(X-.05), y-.06, ZT, .070, h*.42, tr)
            E["kilif"]("K%d" % sx, *ren[0], (sx*X, y+.07, ZT+h+.0165), 18*sx, 84, 1.12); E["kilif"]("L%d" % sx, *ren[1], (sx*(X-.05), y-.07, ZT+h*.42+.0165), -12*sx, 84, 1.12)
    elif id_ == "karolivia":
        for x, y_ in ((-X-.075, y+.12), (-X+.015, y+.14), (-X+.10, y+.11), (-X-.03, y+.03), (X-.09, y+.12), (X+.0, y+.14), (X+.085, y+.12), (X+.045, y+.03)): E["sise"]((x, y_, ZT), Ro.uniform(-14, 14), .88)
        E["pecete"](.16, .13, (X-.075, y-.05, ZT), 12, 6, "#F4EEE2"); E["tabak"]((X-.075, y-.05, ZT+.0088), .046); zm = d_.zeytin_mat()
        for i in range(14): a = i*2.4; r = .0085*math.sqrt(i) if i < 11 else .010*(i-11); bpy.ops.mesh.primitive_uv_sphere_add(radius=.0085, segments=24, ring_count=16, location=(X-.075+r*math.cos(a), y-.05+r*math.sin(a), ZT+.0243+(0 if i < 11 else .0125))); o = s.yumusat(bpy.context.object, 0) if False else bpy.context.object; bpy.ops.object.shade_smooth(); o.scale = (1, 1.24, 1); s.ata(o, zm)
        d_.dal([(-X-.12, y-.10, ZT+.01), (-X-.02, y-.09, ZT+.03), (-X+.08, y-.11, ZT+.03), (-X+.17, y-.10, ZT+.015)], 14, 6, .003, 4, 1.1)
    elif id_ == "kats":
        z_ = ZT
        for i, (hx, yz) in enumerate((("#1C2A45", "KATS"), ("#8A6A3A", "TYT"), ("#D8D0C2", "AYT"), ("#1C2A45", "PLAN"))): E["ciltli"]((-X-.02, y+.02, z_), (-9, 6, -3, 11)[i], .15, .205, .027, yz, hx); z_ += .0275
        yasla(E["ciltli"]((0, 0, 0), 0, .15, .205, .020, "PLAN", "#1C2A45"), X-.02, y+.02, ZT+.002, -14); yasla(E["ciltli"]((0, 0, 0), 0, .15, .205, .020, "TYT", "#8A6A3A"), X+.06, y+.10, ZT+.002, -6)
        E["kursun"]((X-.10, y-.10, ZT), 62, "#B08A3C")
    elif id_ == "roveta":
        yasla(E["ciltli"]((0, 0, 0), 0, .17, .235, .024, "RANDEVU", "#4A1A1C"), -X, y+.04, ZT+.002, 12)
        pn = s.ata(s.kutu("Pano", (.30, .24, .014), (0, 0, 0), .003), g.keten_mat("#CDBDA4", 1.0, .9, uv=False)); q = yasla(pn, X-.01, y+.04, ZT+.004, -12, 66, .12); q.location.y += .01
        for o, k in ((E["makas"]((0, 0, 0), 0, 13, 1.0), (-.055, .150, .0075)), (E["tarak"]((0, 0, 0), 0), (-.02, .045, .0078))): o.parent = q; o.location = k; o.rotation_euler = (0, 0, math.radians(24 if k[1] > .1 else 0))
    else:
        z_ = ZT
        for i, hx in enumerate(("#2B213D", "#C79A22", "#E9E2D6")): E["ciltli"]((-X-.02, y+.04, z_), (-7, 9, 2)[i], .16, .215, .020, ("ÖDEV", "SORU", "ÇÖZÜM")[i], hx); z_ += .0205
        kalemlik(E, -X+.13, y+.06, ZT)
        pn = s.ata(s.kutu("Pano", (.19, .26, .008), (0, 0, 0), .002), g.ahsap_mat("mese", (.1, .1, 0), 90, .1)); q = yasla(pn, X-.01, y+.04, ZT+.004, -12, 70, .13)
        k_ = g.kagit_mat("Odev", "#F6F2E8", "odev.png", .2, .08); o = E["kagit_yaprak"]("Odev", .148, .210, k_, (0, .13, .0045), 0, lambda x, y: .0002+.006*max(0, (y-.06)/.045)**2, 3, 0); o.parent = q; E["kursun"]((X-.13, y-.09, ZT), 55, "#C79A22")
def cam_bardak(ad, r, h, x, y, ZT, hx="#FFFFFF"):
    m = s.malzeme(ad+" cam", hx, 0, .0, **{"Transmission Weight": 1.0, "IOR": 1.48}); return s.ata(s.donel(ad, [(0, .006), (r-.004, .006), (r-.003, .010), (r-.003, h), (r-.001, h+.001), (r, h), (r, .004), (r-.003, 0), (0, 0)], 128), m), (x, y, ZT)
def kavanoz(E, x, y, ZT):
    """Berberin tarak kavanozu"""
    o, k = cam_bardak("Kavanoz", .052, .20, x, y, ZT); o.location = k; k_ = s.donel("Su", [(0, .007), (.0475, .007), (.0475, .13), (0, .13)], 96); s.ata(k_, s.malzeme("Su", "#7FB6C9", 0, 0, **{"Transmission Weight": 1.0, "IOR": 1.33})); k_.location = k
    for i, (a, e) in enumerate(((10, 7), (-60, -9), (80, 4))):
        t = E["tarak"]((0, 0, 0), 0); t.rotation_euler = (math.radians(90+e), math.radians(80), math.radians(a)); t.location = (x+.01*(i-1), y, ZT+.115)
def kalemlik(E, x, y, ZT):
    s.ata(s.donel("Kalemlik", [(0, .004), (.040, .004), (.041, .115), (.044, .117), (.045, .114), (.044, .004), (.042, 0), (0, 0)], 128, ), s.malzeme("Seramik", "#E8E1D6", 0, .35, **{"Coat Weight": .6, "Coat Roughness": .1})).location = (x, y, ZT)
    for i, hx in enumerate(("#C79A22", "#2B213D", "#7A1E2D", "#3F6B5C", "#C79A22", "#D8D0C2")):
        q = E["kursun"]((0, 0, 0), 0, hx); a = i*1.05; q.rotation_euler = (math.radians(-90+9*math.cos(a)), math.radians(9*math.sin(a)), a); q.location = (x+.018*math.cos(a), y+.018*math.sin(a), ZT+.17+.008*(i % 3))
def esya():
    """Hizmetler sahnelerinin eşyaları (şişe, kılıf, ciltli defter, makas, tarak, kurşun kalem)"""
    p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "hizmet3.py"); k = open(p).read(); k = k[:k.index('if SAHNE == "mektup":\n    # tepeden')]
    e = sys.argv; sys.argv = ["x", "p-vitrin", "x", "10", "10", "1"]; n = {"__file__": p, "__name__": "esya"}; exec(compile(k, p, "exec"), n); sys.argv = e; n.update({a: b for a, b in n["E2"].items() if a in ("kilif", "sise", "tabak")}); return n
def tugla(ad, renkler, en=.21, boy=.065, derz=.010, tas=False):
    """Tek tek örülmüş tuğla ya da kesme taş: her biri biraz farklı renkte, hafif kaçık, kenarı kırık."""
    R = random.Random(5); M = []
    for i, hx in enumerate(renkler):
        m = s.malzeme("%s %d" % (ad, i), hx, 0, .88, **{"Specular IOR Level": .25}); N, L, B = c.dugum(m); ko = N.new("ShaderNodeNewGeometry").outputs["Position"]; a = z._nz(N, L, ko, 9, 7, .6, .6); b = z._nz(N, L, ko, 160, 6, .2, .7); q = z._nz(N, L, ko, 700, 3)
        r0 = s.renk(hx); L.new(z._mix(N, L, z._mat(N, L, "ADD", z._mat(N, L, "MULTIPLY", a.outputs[0], .6), z._mat(N, L, "MULTIPLY", b.outputs[0], .4)), tuple(v*.62 for v in r0[:3])+(1,), tuple(min(1, v*1.36) for v in r0[:3])+(1,)), B.inputs["Base Color"])
        u = N.new("ShaderNodeBump"); u.inputs["Strength"].default_value = .7; u.inputs["Distance"].default_value = .004; L.new(z._mat(N, L, "ADD", b.outputs[0], z._mat(N, L, "MULTIPLY", q.outputs[0], .35)), u.inputs["Height"]); L.new(u.outputs[0], B.inputs["Normal"]); M.append(m)
    hm = s.malzeme("Derz harci", "#8C8378" if not tas else "#9A9083", 0, .95, .2, .5, 300); A_, B_, h1 = PW-.004, 4, HT+.03; s.ata(s._nesne("Harc", [(-B_, -.011, -.1), (-A_, -.011, -.1), (-A_, -.011, h1), (-B_, -.011, h1), (-B_, -.011, 5), (-A_, -.011, 5), (A_, -.011, 5), (A_, -.011, h1), (A_, -.011, -.1), (B_, -.011, -.1), (B_, -.011, h1), (B_, -.011, 5)], [(0, 1, 2, 3), (3, 2, 5, 4), (2, 7, 6, 5), (7, 10, 11, 6), (8, 9, 10, 7)], (0, 0, 0)), hm); n = int(5/(boy+derz))
    for j in range(n):
        h = j*(boy+derz)+boy/2-.02
        for i in range(-int(3.4/en), int(3.4/en)):
            x = (i+(.5 if j % 2 else 0))*(en+derz)+R.uniform(-.0015, .0015)
            if abs(x) > 2.3 or h > 3: continue
            w = en
            if h-boy/2 < HT+.02:   # cephenin arkasına giren tuğla kesilir
                ic = abs(x)-en/2; dis = abs(x)+en/2
                if dis < PW+.02: continue
                if ic < PW-.02: w = dis-(PW-.02); x = math.copysign(dis-w/2, x)
            o = s.kutu("Tugla", (w, .06, boy), (x, .012+R.uniform(-.0025, .0025), h), .0035 if not tas else .005); o.rotation_euler = (R.uniform(-.004, .004), R.uniform(-.006, .006), R.uniform(-.01, .01)); s.ata(o, R.choice(M))
def kur(d):
    E = esya(); c.FONT.clear(); sc = bpy.context.scene; col = sc.collection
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
    fr = N.new("ShaderNodeFresnel"); fr.inputs[0].default_value = 1.62; L.new(fr.outputs[0], mx.inputs[0]); L.new(tr.outputs[0], mx.inputs[1]); L.new(gl.outputs[0], mx.inputs[2]); L.new(mx.outputs[0], o_.inputs[0])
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
    if d["duvar"] == "tugla": tugla("Tugla", d["dr"])
    elif d["duvar"] == "tas": tugla("Kesme tas", d["dr"], .46, .235, .006, True)
    else:
        dv = z.siva("Kirec siva", *d["dr"], .42, .9, .88)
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
    zemin(ZT); arka(d, ZT, ZU, IM); K("Ic tavan", (2*IC+.1, DER, .03), (0, .06+DER/2, ZU+.19), IM, 0)
    for sx in (-1, 1): K("Ic yan", (.03, DER, 2.0), (sx*(IC-.005), .06+DER/2, yt+.02), IM, 0)
    K("Alin", (2*IC+.1, .02, .24), (0, .07, ZU+.09), IM, 0)
    z.alan("Vitrin isigi", (-.06*IC, .24, ZU+.165), (-.06*IC, .46, ZT), 2*IC*.92, 23 if DIK else 40, "#FFF0E0", .20)
    for sx in (-1, 1): z.alan("Spot %d" % sx, (sx*(IC-.30), .085, ZU+.05), (sx*(IC-.22), .24, ZT+.1), .10, 5.5 if not DIK else 3, "#FFE9D0", .10)
    z.alan("Dolgu", (.5, -3.2, .9), (0, .2, .5), 2.2, 46, "#FFF3E4", yansima=False)
    # ---------- tek ürün
    cm = c.malzemeler(); cm.kenar = c.metal_mat("Koyu kenar", "#8B837B", .24); cm.govde = c.metal_mat("Koyu govde", "#26221F", .4)
    if DIK:
        H = ZU-ZT-.115; k = H/.1470; T, _, _ = c.telefon(cm, f"{KL}doku/{d['id']}-tel.png", d["guc"], "TEL"); T.scale = (k,)*3; T.location = (0, .26, ZT+.045); T.rotation_euler.x = math.radians(-1.5)
        s.ata(c.loft("Taban", [(H*.36, .20, .012, 0), (H*.36, .20, .012, .034), (H*.355, .195, .010, .037)]), cel).location = (0, .30, ZT)
        s.ata(c.loft("Yuva", [(H*.30, .10, .01, .03), (H*.30, .10, .01, .058)]), cel).location = (0, .315, ZT)
    else:
        h = (ZU-ZT-.125)*.90; w = h*1.5; P = [c.loft("Panel govde", [(w-.02, h-.02, .012, -.050), (w+.018, h+.018, .014, -.040), (w+.024, h+.024, .016, -.004), (w+.021, h+.021, .015, 0)], mat=cm.govde), c.loft("Panel cam", [(w+.019, h+.019, .013, .0), (w+.019, h+.019, .013, .0012)], mat=cm.cerceve), c.levha("Ekran", w, h, .006, .0014, c.ekran_mat("E", f"{KL}doku/{d['id']}-pc.png", d["guc"]), col)]
        kok = bpy.data.objects.new("Kok", None); col.objects.link(kok)
        for o in P: o.parent = kok
        kok.rotation_euler.x = math.radians(90-1.0); kok.location = (0, .30, ZT+.062+h/2)
        for sx in (-1, 1): K("Ayak dik", (.05, .022, .07), (sx*w*.30, .325, ZT+.035), cel, .002); K("Ayak yat", (.06, .26, .010), (sx*w*.30, .32, ZT+.005), cel, .002)
    if not DIK: urunler(E, d["id"], ZT)
    else: urunler(E, d["id"], ZT, True)
    # ---------- ışık: bulutlu akşamüstü. Tek yumuşak kaynak sol üstte, dünya yalnızca dolgu ve yansıma
    w_ = sc.world; w_.use_nodes = True; N, L = w_.node_tree.nodes, w_.node_tree.links; bg = next(n for n in N if n.type == "BACKGROUND"); env = N.new("ShaderNodeTexEnvironment")
    env.image = bpy.data.images.load(os.path.join(bpy.utils.resource_path("LOCAL"), "datafiles/studiolights/world/city.exr")); mp = N.new("ShaderNodeMapping"); mp.inputs["Rotation"].default_value[2] = math.radians(200); L.new(N.new("ShaderNodeTexCoord").outputs["Generated"], mp.inputs[0]); L.new(mp.outputs[0], env.inputs[0])
    hs = N.new("ShaderNodeHueSaturation"); hs.inputs["Saturation"].default_value = .7; L.new(env.outputs[0], hs.inputs["Color"]); kis = N.new("ShaderNodeVectorMath"); kis.operation = "MINIMUM"; kis.inputs[1].default_value = (1.4,)*3; L.new(hs.outputs[0], kis.inputs[0]); L.new(kis.outputs[0], bg.inputs[0]); bg.inputs[1].default_value = .42  # güneş kırpılır: bulutlu gün
    yon, gol = {"luevra": (-1, "dal"), "karolivia": (1, "dal2"), "kats": (-1, "sacak"), "roveta": (1, None), "cizhocam": (-1, "dal3")}[d["id"]]
    yn = Vector((.62*yon, -.62, .60)).normalized(); su = bpy.data.lights.new("Gunes", "SUN"); su.energy = 4.6; su.angle = math.radians(1.1); su.color = (1, .885, .74); so = bpy.data.objects.new("Gunes", su); so.rotation_euler = yn.to_track_quat("Z", "Y").to_euler(); col.objects.link(so)
    iz = lambda x, h, u: Vector((x, -.02, h))+yn*u; me = d_.yaprak_ag()
    yollar = {"dal": (((-1.9, 2.5), (-1.4, 2.25), (-1.05, 1.95), (-.85, 1.6)), ((-2.1, 1.9), (-1.7, 1.6), (-1.5, 1.2), (-1.42, .8))),
              "dal2": (((1.95, 2.3), (1.5, 2.2), (1.0, 2.12), (.45, 1.9)), ((2.0, 1.5), (1.75, 1.35), (1.6, 1.05), (1.52, .6)), ((1.9, .9), (1.65, .7), (1.5, .4), (1.45, .1))),
              "dal3": (((-1.0, 2.6), (-.5, 2.35), (.1, 2.2), (.6, 1.95)), ((.9, 2.7), (1.2, 2.4), (1.45, 2.0), (1.55, 1.5)))}.get(gol, ())
    for i, pts in enumerate(yollar):
        for q in d_.dal([iz(a*(.6 if DIK else 1), b_, 1.9+.3*i) for a, b_ in pts], 26, 0, .006, 30+i, 2.6, me): q.visible_camera = q.visible_glossy = q.visible_diffuse = False
    if gol == "sacak":   # karşı binanın çatısının eğik gölgesi
        A_, B_ = iz(-3.2, 2.9, 3), iz(1.6, 1.98, 3); o = s._nesne("Sacak", [tuple(A_), tuple(B_), tuple(B_+Vector((0, 0, 3))), tuple(A_+Vector((0, 0, 3)))], [(0, 1, 2, 3)], (0, 0, 0)); o.visible_camera = o.visible_glossy = o.visible_diffuse = False
    lp = N.new("ShaderNodeLightPath"); ma = N.new("ShaderNodeMath"); ma.operation = "MULTIPLY_ADD"; ma.inputs[1].default_value = .22; ma.inputs[2].default_value = .42; L.new(lp.outputs["Is Glossy Ray"], ma.inputs[0]); L.new(ma.outputs[0], bg.inputs[1])
    # ---------- kamera
    cd = bpy.data.cameras.new("Kamera"); cam = bpy.data.objects.new("Kamera", cd); col.objects.link(cam); sc.camera = cam; cam.rotation_euler = (math.pi/2, 0, 0); cd.clip_start = .05
    VH = VW*A.boy/A.en; UZ = 5.6; CZ = 1.02; cd.sensor_fit = "HORIZONTAL"; cd.sensor_width = 36; cd.lens = 36*UZ/VW; cam.location = (0, -UZ, CZ); cd.shift_y = (ALT+VH/2-CZ)/VW
    print("kare ust", round(ALT+VH, 3), "korniş", HT+.066, "mercek", round(cd.lens))
    s.render_ayar(A.en, A.boy, A.ornek, "AgX - Medium High Contrast"); q = sc.cycles; q.max_bounces = 7; q.diffuse_bounces = 3; q.glossy_bounces = 3; q.transmission_bounces = 4; q.transparent_max_bounces = 8; q.caustics_reflective = q.caustics_refractive = False; q.adaptive_threshold = float(os.environ.get("ESIK", ".03")); q.sample_clamp_indirect = 4
    sc.render.threads_mode = "FIXED"; sc.render.threads = 4; sc.view_settings.exposure = float(os.environ.get("POZ", ".12"))

os.makedirs(A.cikti, exist_ok=True); PARCA = os.environ.get("PARCA")  # deneme: "x0,x1,y0,y1" yalnızca bu parçayı çeker
for i in map(int, A.dukkan.split(",")):
    yol = f"{A.cikti}/{D[i]['id']}{'-d' if DIK else ''}"; kur(D[i]); t = time.time()
    if PARCA: q = bpy.context.scene.render; q.use_border = q.use_crop_to_border = True; q.border_min_x, q.border_max_x, q.border_min_y, q.border_max_y = map(float, PARCA.split(","))
    print(s.render(yol+".png"), round(time.time()-t, 1), flush=True)
    if not A.maskesiz:
        import ekranlar; ekranlar._im.clear(); ekranlar.kaydet(yol, A.en, A.boy)
print("BITTI", flush=True)
