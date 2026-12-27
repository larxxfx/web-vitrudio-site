"""VİTRUDİO cihaz takımı: kendi çizimimiz dizüstü ve telefon. Ölçüler metre. Marka ya da gerçek ürün kopyası değildir."""
import bpy, bmesh, math, os
from mathutils import Vector, Matrix
import studyo as s

FONT = {}
def font(yol):
    if yol not in FONT: FONT[yol] = bpy.data.fonts.load(yol)
    return FONT[yol]

def yuvarlak(w, h, r, n=14, us=2.35):
    """Köşesi süper elips olan dikdörtgen çevresi (saat yönünün tersi); her çağrıda aynı nokta sayısı."""
    r = max(min(r, w/2-1e-6, h/2-1e-6), 1e-6); p = []
    for q, (sx, sy) in enumerate(((1, 1), (-1, 1), (-1, -1), (1, -1))):
        for i in range(n+1):
            a = math.pi/2*(q+i/n); c, d = math.cos(a), math.sin(a)
            x = abs(c)**(2/us)*r; y = abs(d)**(2/us)*r
            p.append((sx*(w/2-r+x), sy*(h/2-r+y)))
    return p

def loft(ad, halkalar, alt=True, ust=True, mat=None, col=None, aci=30):
    """halkalar: [(w,h,r,z[,dx,dy])]. Halkaları birleştirir; alt/ust kapakları kapatır."""
    v, f, k = [], [], None
    for hl in halkalar:
        w, h, r, z = hl[:4]; dx, dy = (hl[4:] or (0, 0))
        c = yuvarlak(w, h, r); k = len(c)
        v += [(x+dx, y+dy, z) for x, y in c]
    for j in range(len(halkalar)-1):
        for i in range(k):
            a, b = j*k+i, j*k+(i+1) % k
            f.append((a, b, b+k, a+k))
    if alt: f.append(tuple(reversed(range(k))))
    if ust: f.append(tuple(range((len(halkalar)-1)*k, len(halkalar)*k)))
    me = bpy.data.meshes.new(ad); me.from_pydata(v, [], f); me.validate()
    ob = bpy.data.objects.new(ad, me); (col or bpy.context.scene.collection).objects.link(ob)
    bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-7)
    if alt and ust: bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(me); bm.free()
    for p in me.polygons: p.use_smooth = True
    me.set_sharp_from_angle(angle=math.radians(aci))
    if mat: me.materials.append(mat)
    return ob

def dugum(mat):
    return mat.node_tree.nodes, mat.node_tree.links, s._bsdf(mat)

def metal_mat(ad, hexk, puruz, tane=.0, olcek=2600, **kw):
    """Kumlanmış alüminyum: ince tane, büyük ölçekli çok hafif pürüz değişimi (parmak izi, silinme)."""
    m = s.malzeme(ad, hexk, 1.0, puruz, **kw); N, L, B = dugum(m)
    ko = N.new("ShaderNodeTexCoord")
    if tane:
        n = N.new("ShaderNodeTexNoise"); n.inputs["Scale"].default_value = olcek; n.inputs["Detail"].default_value = 2
        bu = N.new("ShaderNodeBump"); bu.inputs["Strength"].default_value = tane; bu.inputs["Distance"].default_value = .0002
        L.new(ko.outputs["Object"], n.inputs["Vector"]); L.new(n.outputs[0], bu.inputs["Height"]); L.new(bu.outputs["Normal"], B.inputs["Normal"])
    g = N.new("ShaderNodeTexNoise"); g.inputs["Scale"].default_value = 26; g.inputs["Detail"].default_value = 6; g.inputs["Distortion"].default_value = 1.2
    mr = N.new("ShaderNodeMapRange"); mr.inputs["From Min"].default_value = .35; mr.inputs["From Max"].default_value = .7
    mr.inputs["To Min"].default_value = puruz*.86; mr.inputs["To Max"].default_value = puruz*1.16
    L.new(ko.outputs["Object"], g.inputs["Vector"]); L.new(g.outputs[0], mr.inputs["Value"]); L.new(mr.outputs["Result"], B.inputs["Roughness"])
    return m

def ekran_mat(ad, gorsel=None, guc=1.0):
    """Cam altında ekran. gorsel yoksa siyah (ekran sonradan sayfada bindirilir), varsa ışık verir."""
    m = s.malzeme(ad, "#020202", 0, .5, **{"Specular IOR Level": 0.0, "Coat Weight": 1.0, "Coat Roughness": .035, "Coat IOR": 1.5}); N, L, B = dugum(m)
    if gorsel:
        t = N.new("ShaderNodeTexImage"); t.image = bpy.data.images.load(gorsel, check_existing=True); t.interpolation = "Cubic"; t.extension = "EXTEND"
        L.new(t.outputs["Color"], B.inputs["Emission Color"]); B.inputs["Emission Strength"].default_value = guc
    return m

def levha(ad, w, h, r, z, mat, col):
    """Üst yüzü UV'li ince levha: ekranın görünen alanı."""
    c = yuvarlak(w, h, r); me = bpy.data.meshes.new(ad); me.from_pydata([(x, y, z) for x, y in c], [], [tuple(range(len(c)))])
    uv = me.uv_layers.new(name="UV")
    for l in me.loops: x, y = c[l.vertex_index]; uv.data[l.index].uv = (x/w+.5, y/h+.5)
    me.materials.append(mat); o = bpy.data.objects.new(ad, me); col.objects.link(o); return o

def yaz(ad, metin, boy, yol, mat, col, konum=(0, 0, 0), hiza="CENTER", kalin=0, dikey="CENTER"):
    cu = bpy.data.curves.new(ad, "FONT"); cu.body = metin; cu.font = font(yol); cu.size = boy; cu.align_x = hiza; cu.align_y = dikey
    cu.extrude = kalin; cu.resolution_u = 4
    o = bpy.data.objects.new(ad, cu); o.location = konum; cu.materials.append(mat); col.objects.link(o); return o

def kes(ob, kesiciler):
    for k in kesiciler:
        m = ob.modifiers.new("Kes", "BOOLEAN"); m.object = k; m.operation = "DIFFERENCE"; m.solver = "EXACT"
        k.hide_render = True; k.hide_viewport = False; k.display_type = "WIRE"

class M: pass
def malzemeler():
    m = M()
    m.govde = metal_mat("Govde bordo", "#64192B", .36, .35)
    m.kenar = metal_mat("Parlak kenar", "#E3C299", .16)
    m.tus = s.malzeme("Tus", "#070607", 0, .62, .05, .05, 900, **{"Specular IOR Level": .22})
    m.kuyu = s.malzeme("Tus yuvasi", "#090508", .3, .5)
    m.harf = s.malzeme("Harf", "#D9D2CB", 0, .6, **{"Emission Color": s.renk("#FFE9D2"), "Emission Strength": 2.2})
    m.cerceve = s.malzeme("Ekran cercevesi", "#030303", 0, .3, **{"Coat Weight": 1.0, "Coat Roughness": .035})
    m.lastik = s.malzeme("Lastik", "#070606", 0, .75)
    m.dokunma = metal_mat("Dokunma yuzeyi", "#5B1B2A", .27, .12)
    m.mercek = s.malzeme("Mercek", "#04060C", 0, .05, **{"Coat Weight": 1.0})
    return m

# F klavye değil, Türkçe Q: müşterinin masasındaki klavye.
SIRALAR = [
 (["esc"]+[f"F{i}" for i in range(1, 13)]+["del"], [1]*14, .55),
 (['"', "1", "2", "3", "4", "5", "6", "7", "8", "9", "0", "*", "-", "⌫"], [1]*13+[1.5], 1),
 (["⇥", "Q", "W", "E", "R", "T", "Y", "U", "I", "O", "P", "Ğ", "Ü", ","], [1.5]+[1]*13, 1),
 (["⇪", "A", "S", "D", "F", "G", "H", "J", "K", "L", "Ş", "İ", "↵"], [1.75]+[1]*11+[1.75], 1),
 (["⇧", "<", "Z", "X", "C", "V", "B", "N", "M", "Ö", "Ç", ".", "⇧"], [1.25]+[1]*11+[2.25], 1),
 (["fn", "ctrl", "alt", "", "alt", "ctrl", "◂", "▾", "▸"], [1, 1.25, 1.5, 6.25, 1.25, 1.25, 1, 1, 1], 1),
]

def dizustu(m, yazi, aci=108, pc=None, guc=1.0, ad="PC"):
    """Döner: (kök boşluk, ekran köşeleri yerel değil dünya için boş nesneler). Kök: tabanın ortası, z=0 masaya değer. Ön kenar -Y."""
    col = bpy.data.collections.new(ad); bpy.context.scene.collection.children.link(col)
    W, D, H, R = .306, .218, .0098, .0125
    kok = bpy.data.objects.new(ad, None); col.objects.link(kok)
    P = []
    z0 = .0014
    # Gövde: alttan içe kavisli, üst kenarda elmas kesim
    KW, KD, KY = .270, .1035, .0335   # tuş yuvası
    alt = [(W-.030, D-.030, R*.5, z0), (W-.014, D-.014, R*.75, z0+.0006), (W-.005, D-.005, R*.9, z0+.0022), (W-.0012, D-.0012, R*.98, z0+.0044),
           (W, D, R, z0+.0062), (W, D, R, z0+H-.0009)]
    g = loft(ad+" taban", alt+[(W-.0002, D-.0002, R, z0+H-.0008)], ust=False, mat=m.govde, col=col); P.append(g)
    k = loft(ad+" elmas kesim", [(W-.0002, D-.0002, R, z0+H-.0008), (W-.0017, D-.0017, R-.0008, z0+H)], False, False, m.kenar, col, 60); P.append(k)
    u = loft(ad+" ust tabla", [(W-.0017, D-.0017, R-.0008, z0+H), (KW, KD, .004, z0+H, 0, KY), (KW-.0004, KD-.0004, .0038, z0+H-.0003, 0, KY), (KW-.0004, KD-.0004, .0038, z0+H-.0017, 0, KY)], False, False, m.govde, col); P.append(u)
    # yön: üst yüz yukarı bakmalı
    for o in (k, u):
        bm = bmesh.new(); bm.from_mesh(o.data)
        for fc in bm.faces:
            if fc.normal.z < -1e-3: fc.normal_flip()
        bm.to_mesh(o.data); bm.free()
    P.append(loft(ad+" yuva dibi", [(KW, KD, .004, z0+H-.0019, 0, KY), (KW, KD, .004, z0+H-.0016, 0, KY)], mat=m.kuyu, col=col))
    # Dokunma yüzeyi: ince oyuk + kendisi
    TW, TD, TY = .122, .0745, -.0635
    P.append(loft(ad+" oyuk", [(TW+.0011, TD+.0011, .0046, z0+H+.00002, 0, TY), (TW+.0011, TD+.0011, .0046, z0+H+.00005, 0, TY)], mat=m.lastik, col=col))
    P.append(loft(ad+" dokunma", [(TW, TD, .004, z0+H, 0, TY), (TW, TD, .004, z0+H+.00012, 0, TY), (TW-.0004, TD-.0004, .0038, z0+H+.0002, 0, TY)], mat=m.dokunma, col=col))
    # Tuşlar
    bir, ara = (KW-.0052)/14.5, .0026; toplam = sum(x[2] for x in SIRALAR); bh = (KD-.0052)/toplam
    y = KY+KD/2-.0026; agi = {}
    for metinler, enler, bo in SIRALAR:
        x = -KW/2+.0026; ol = (KW-.0052)/sum(enler)
        for t, e in zip(metinler, enler):
            w, h = e*ol-ara, bo*bh-ara
            an = (round(w, 5), round(h, 5))
            if an not in agi:
                r = min(.0021, h*.3); zt = z0+H-.0016
                agi[an] = loft("tus", [(w, h, r, 0), (w, h, r, .0011), (w-.0003, h-.0003, r, .00142), (w-.0011, h-.0011, r*.8, .00155), (w-.006 if w > .008 else w*.4, h-.006 if h > .008 else h*.4, r*.5, .00146)], mat=m.tus, col=col).data
                bpy.data.objects.remove(bpy.data.objects["tus"], do_unlink=True); agi[an].name = f"tus{an}"
            o = bpy.data.objects.new(ad+" tus", agi[an]); o.location = (x+e*ol/2, y-bo*bh/2, z0+H-.0016); col.objects.link(o); P.append(o)
            if t:
                uzun = len(t) > 1; by = .0024 if uzun or bo < 1 else .0050
                P.append(yaz(ad+" harf", t, by, yazi, m.harf, col, (x+e*ol/2, y-bo*bh/2, z0+H-.0016+.00153)))
            x += e*ol
        y -= bo*bh
    # Açma çentiği: ön kenarda parlak küçük girinti
    P.append(loft(ad+" centik", [(.052, .0042, .0019, z0+H-.0002, 0, -D/2+.0019), (.052, .0042, .0019, z0+H+.00006, 0, -D/2+.0019)], mat=m.kenar, col=col))
    # Hoparlör delikleri: klavyenin iki yanında üç sıra
    nok = loft("delik", [(.0009, .0009, .00045, 0), (.0009, .0009, .00045, .00004)], mat=m.lastik, col=col); dm = nok.data; bpy.data.objects.remove(nok, do_unlink=True)
    for sx in (-1, 1):
        for i in range(3):
            for j in range(46):
                o = bpy.data.objects.new(ad+" delik", dm); o.location = (sx*(KW/2+.0055+i*.0024), KY-KD/2+.0025+(j+.5*(i % 2))*.00216, z0+H+.00001); col.objects.link(o); P.append(o)
    # Yan girişler ve ayaklar
    for sx, yy, bw in ((-1, .070, .0088), (-1, .050, .0088), (1, .070, .0088), (1, .052, .0036)):
        o = loft(ad+" giris", [(bw, .0030 if bw > .005 else .0036, .0015, 0), (bw, .0030 if bw > .005 else .0036, .0015, .0003)], mat=m.lastik, col=col)
        o.rotation_euler = (math.pi/2, 0, sx*math.pi/2); o.location = (sx*(W/2-.0001), yy, z0+H*.72-.0016); P.append(o)
    for sx in (-1, 1):
        for sy in (-1, 1): P.append(loft(ad+" ayak", [(.026, .006, .003, 0, sx*.105, sy*.078), (.028, .008, .004, z0+.0004, sx*.105, sy*.078)], mat=m.lastik, col=col))
    # Kapak
    mn = bpy.data.objects.new(ad+" mentese", None); mn.location = (0, D/2-.0052, z0+H-.0012); col.objects.link(mn); mn.parent = kok
    LH, LT = D-.004, .0046; K = []
    # kapak yerel: menteşeden +Y yukarı, ekran yüzü +Z... aci kadar döner
    oy = LH/2+.0040
    K.append(loft(ad+" kapak", [(W-.012, LH-.012, R*.7, -LT, 0, oy), (W-.004, LH-.004, R*.92, -LT+.0004, 0, oy), (W-.0008, LH-.0008, R*.99, -LT+.0014, 0, oy), (W, LH, R, -LT+.0024, 0, oy), (W, LH, R, -.0009, 0, oy)], ust=False, mat=m.govde, col=col))
    K.append(loft(ad+" kapak kesim", [(W, LH, R, -.0009, 0, oy), (W-.0014, LH-.0014, R-.0007, -.0002, 0, oy)], False, False, m.kenar, col, 60))
    K.append(loft(ad+" conta", [(W-.0014, LH-.0014, R-.0007, -.0002, 0, oy), (W-.0030, LH-.0030, R-.0014, .0002, 0, oy), (W-.0034, LH-.0034, R-.0016, -.0001, 0, oy)], False, False, m.lastik, col, 60))
    K.append(loft(ad+" cam", [(W-.0036, LH-.0036, R-.0017, -.0004, 0, oy), (W-.0036, LH-.0036, R-.0017, -.0001, 0, oy), (W-.0040, LH-.0040, R-.0019, .00002, 0, oy)], mat=m.cerceve, col=col))
    EW = .2895; EH = EW*2/3; ey = oy+.0035
    e = levha(ad+" ekran", EW, EH, .0042, .00004, ekran_mat(ad+" ekran", pc, guc), col); e.location.y = ey; K.append(e)
    K.append(loft(ad+" kamera", [(.0030, .0030, .0015, .00003, 0, ey+EH/2+.0032), (.0030, .0030, .0015, .00006, 0, ey+EH/2+.0032)], mat=m.mercek, col=col))
    # Menteşe silindiri
    b = s.silindir(ad+" mil", .0040, W-.060, pah=.0004, dilim=48); s.ata(b, m.kuyu); b.rotation_euler = (0, math.pi/2, 0); b.location = (-(W-.060)/2, 0, .0006); 
    for c in b.users_collection: c.objects.unlink(b)
    col.objects.link(b); K.append(b)
    for o in K: o.parent = mn
    for o in P: o.parent = kok
    mn.rotation_euler.x = math.radians(180-aci)
    # ekran yüzü menteşeye göre +Z idi; kapak açılınca kullanıcıya baksın diye Z çevrilir
    for o in K:
        if o is not b: o.matrix_parent_inverse = Matrix.Identity(4)
    kose = []
    for sx, sy in ((-1, 1), (1, 1), (1, -1), (-1, -1)):
        q = bpy.data.objects.new(f"{ad} kose", None); q.location = (sx*EW/2, ey+sy*EH/2, .00004); q.parent = mn; col.objects.link(q); kose.append(q)
    return kok, kose, col, mn

def telefon(m, tel=None, guc=1.0, ad="TEL"):
    """Kök: alt kenarın ortası; ekran -Y'ye bakar, +Z yukarı."""
    col = bpy.data.collections.new(ad); bpy.context.scene.collection.children.link(col)
    kok = bpy.data.objects.new(ad, None); col.objects.link(kok)
    W, H, T, R = .0722, .1470, .0078, .0132; O = []
    O.append(loft(ad+" sirt", [(W-.007, H-.007, R*.75, -T), (W-.003, H-.003, R*.9, -T+.0004), (W-.0014, H-.0014, R*.96, -T+.0011)], ust=False, mat=m.govde, col=col))
    O.append(loft(ad+" cerceve", [(W-.0014, H-.0014, R*.96, -T+.0011), (W-.0003, H-.0003, R*.99, -T+.0019), (W, H, R, -T+.0029), (W, H, R, -.0026), (W-.0003, H-.0003, R*.99, -.0014), (W-.0016, H-.0016, R*.95, -.0006), (W-.0022, H-.0022, R*.93, -.0007)], False, False, m.kenar, col, 50))
    O.append(loft(ad+" cam", [(W-.0022, H-.0022, R*.93, -.0009), (W-.0024, H-.0024, R*.92, -.0004), (W-.0032, H-.0032, R*.89, -.0001), (W-.0046, H-.0046, R*.84, 0)], mat=m.cerceve, col=col))
    EW = W-.0062; EH = EW*1310/640
    e = levha(ad+" ekran", EW, EH, R*.80, .00003, ekran_mat(ad+" ekran", tel, guc), col); O.append(e)
    dl = loft(ad+" delik", [(.0165, .0046, .0023, .00004, 0, EH/2-.0052), (.0165, .0046, .0023, .00007, 0, EH/2-.0052)], mat=m.cerceve, col=col); O.append(dl)
    for sx, yy, bh in ((1, .022, .017), (-1, .030, .010), (-1, .014, .010)):
        o = loft(ad+" tus", [(bh, .0026, .0013, 0), (bh, .0026, .0013, .0006), (bh-.0005, .0021, .001, .0008)], mat=m.kenar, col=col)
        o.rotation_euler = (math.pi/2, 0, 0); o.rotation_euler = Matrix(((0, 0, sx), (1, 0, 0), (0, sx, 0))).to_euler(); o.location = (sx*(W/2-.0001), yy, -T/2); O.append(o)
    # anten çizgileri
    for sx in (-1, 1):
        for yy in (-.052, .056):
            o = s.kutu(ad+" anten", (.00012, .0009, T-.0034), (sx*(W/2+.00001), yy, -T/2)); s.ata(o, m.lastik)
            for c in o.users_collection: c.objects.unlink(o)
            col.objects.link(o); O.append(o)
    ic = bpy.data.objects.new(ad+" ic", None); ic.rotation_euler.x = math.pi/2; ic.location = (0, 0, H/2); ic.parent = kok; col.objects.link(ic)
    for o in O: o.parent = ic
    kose = []
    for sx, sy in ((-1, 1), (1, 1), (1, -1), (-1, -1)):
        q = bpy.data.objects.new(f"{ad} kose", None); q.location = (sx*EW/2, sy*EH/2, .00003); q.parent = ic; col.objects.link(q); kose.append(q)
    return kok, kose, col
