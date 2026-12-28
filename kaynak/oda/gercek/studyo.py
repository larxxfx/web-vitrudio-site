"""blender-studyo: ekransız Blender (bpy) için küçük yardımcı kitaplık.

    import sys; sys.path.insert(0, "<beceri>/scripts")
    import studyo as s

Yalnızca bpy ve standart kitaplık kullanır; ağa bağlanmaz, dışarı veri göndermez.
Lisans: MIT.
"""
import json
import math
import os

import bpy
from mathutils import Vector

__all__ = ["temiz_sahne", "renk", "malzeme", "cam", "ata", "yumusat", "donel", "kutu", "silindir", "fon", "sinirlar",
           "studyo_isik", "arka_isik", "kamera", "render_ayar", "render", "dort_aci", "denetle", "glb", "donen_tabla", "kaydet"]


def temiz_sahne():
    """Boş sahne: küp, kamera ve ışık kalmaz. Yeni işte ilk çağrı."""
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    sc.unit_settings.system = "METRIC"
    if sc.world is None:
        sc.world = bpy.data.worlds.new("Dunya")
    return sc


def renk(hexkod, alfa=1.0):
    """'#7A1F2B' -> Blender'ın beklediği doğrusal RGBA."""
    h = hexkod.lstrip("#")
    if len(h) != 6:
        raise ValueError(f"Renk #RRGGBB olmalı: {hexkod}")
    out = []
    for i in (0, 2, 4):
        c = int(h[i:i + 2], 16) / 255
        out.append(c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4)
    return (*out, alfa)


def _bsdf(mat):
    for n in mat.node_tree.nodes:
        if n.type == "BSDF_PRINCIPLED":
            return n
    raise RuntimeError(f"{mat.name}: Principled BSDF yok")


def malzeme(ad, hexkod="#B0B0B0", metal=0.0, puruz=0.5, puruz_oynama=0.0, kabartma=0.0, olcek=12.0, **girdiler):
    """PBR malzeme. puruz_oynama ve kabartma 0'dan büyükse yüzeye doğal düzensizlik ekler.

    Ek girdiler Principled BSDF giriş adlarıyla sözlükte: **{"Coat Weight": 0.4}.
    Kabartma ve pürüz oynaması düğümle çalışır, GLB'ye geçmez; web için düz değer kullan.
    """
    mat = bpy.data.materials.new(ad)
    if mat.node_tree is None:
        mat.use_nodes = True
    b = _bsdf(mat)
    b.inputs["Base Color"].default_value = renk(hexkod)
    b.inputs["Metallic"].default_value = metal
    b.inputs["Roughness"].default_value = puruz
    for ad_, deger in girdiler.items():
        b.inputs[ad_].default_value = deger
    if puruz_oynama or kabartma:
        nt = mat.node_tree
        koor = nt.nodes.new("ShaderNodeTexCoord")
        gur = nt.nodes.new("ShaderNodeTexNoise")
        gur.inputs["Scale"].default_value = olcek
        gur.inputs["Detail"].default_value = 8
        nt.links.new(koor.outputs["Object"], gur.inputs["Vector"])
        fac = gur.outputs[0]
        if puruz_oynama:
            mr = nt.nodes.new("ShaderNodeMapRange")
            mr.inputs["To Min"].default_value = max(0.0, puruz - puruz_oynama)
            mr.inputs["To Max"].default_value = min(1.0, puruz + puruz_oynama)
            nt.links.new(fac, mr.inputs["Value"])
            nt.links.new(mr.outputs["Result"], b.inputs["Roughness"])
        if kabartma:
            bu = nt.nodes.new("ShaderNodeBump")
            bu.inputs["Strength"].default_value = kabartma
            bu.inputs["Distance"].default_value = 0.01
            nt.links.new(fac, bu.inputs["Height"])
            nt.links.new(bu.outputs["Normal"], b.inputs["Normal"])
    return mat


def cam(ad, hexkod="#FFFFFF", puruz=0.02, ior=1.45):
    """Işığı geçiren cam ya da sıvı."""
    return malzeme(ad, hexkod, 0.0, puruz, **{"Transmission Weight": 1.0, "IOR": ior})


def ata(obj, mat):
    obj.data.materials.clear()
    obj.data.materials.append(mat)
    return obj


def yumusat(obj, pah=0.0, aci=35):
    """Pürüzsüz gölgeleme; pah > 0 ise kenarlara küçük yuvarlama (keskin kenar ucuz görünür)."""
    if pah:
        m = obj.modifiers.new("Pah", "BEVEL")
        m.width, m.segments, m.limit_method = pah, 4, "ANGLE"
        m.angle_limit = math.radians(aci)
    for p in obj.data.polygons:
        p.use_smooth = True
    obj.data.set_sharp_from_angle(angle=math.radians(aci))
    return obj


def _nesne(ad, verts, yuzler, konum):
    me = bpy.data.meshes.new(ad)
    me.from_pydata(verts, [], yuzler)
    me.validate()
    ob = bpy.data.objects.new(ad, me)
    ob.location = konum
    bpy.context.scene.collection.objects.link(ob)
    import bmesh
    bm = bmesh.new()
    bm.from_mesh(me)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-6)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(me)
    bm.free()
    return ob


def donel(ad, profil, dilim=96, konum=(0, 0, 0)):
    """Profili [(yarıçap, yükseklik), ...] Z ekseni çevresinde döndürür: şişe, bardak, vazo, kapak."""
    verts, yuzler, n = [], [], len(profil)
    for i in range(dilim):
        a = 2 * math.pi * i / dilim
        verts += [(r * math.cos(a), r * math.sin(a), z) for r, z in profil]
    for i in range(dilim):
        j = (i + 1) % dilim
        for k in range(n - 1):
            (r1, _), (r2, _) = profil[k], profil[k + 1]
            q = [i * n + k, j * n + k, j * n + k + 1, i * n + k + 1]
            if r1 < 1e-6:
                q = [q[0], q[2], q[3]]
            elif r2 < 1e-6:
                q = [q[0], q[1], q[2]]
            yuzler.append(q)
    return yumusat(_nesne(ad, verts, yuzler, konum), aci=50)


def kutu(ad, boyut, konum=(0, 0, 0), pah=0.0):
    x, y, z = (b / 2 for b in boyut)
    v = [(-x, -y, -z), (x, -y, -z), (x, y, -z), (-x, y, -z), (-x, -y, z), (x, -y, z), (x, y, z), (-x, y, z)]
    f = [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]
    return yumusat(_nesne(ad, v, f, konum), pah)


def fon(nesneler, genislik=14):
    """Konunun altına ve arkasına köşesiz stüdyo fonu; ufuk çizgisi ve siyah boşluk kalmaz."""
    lo, hi = sinirlar(nesneler)
    r, x, y = max((hi - lo).length / 2, 1e-3), (lo.x + hi.x) / 2, (lo.y + hi.y) / 2
    g, k, arka = genislik * r / 2, 2 * r, 4 * r
    yol = [(-g, 0), (arka - k, 0)]
    yol += [(arka - k + k * math.sin(a), k - k * math.cos(a)) for a in (math.pi / 2 * i / 16 for i in range(1, 17))]
    yol.append((arka, g))
    v = [(sx * g, py, pz) for py, pz in yol for sx in (-1, 1)]
    f = [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(len(yol) - 1)]
    return yumusat(_nesne("Fon", v, f, (x, y, lo.z)))


def silindir(ad, yaricap, yukseklik, konum=(0, 0, 0), pah=0.0, dilim=96):
    """Tabanı konum'da duran silindir."""
    ob = donel(ad, [(0, 0), (yaricap, 0), (yaricap, yukseklik), (0, yukseklik)], dilim, konum)
    return yumusat(ob, pah) if pah else ob


def sinirlar(nesneler):
    """Değiştiriciler uygulanmış hâliyle dünya sınırları: (en küçük, en büyük)."""
    bpy.context.view_layer.update()
    dg = bpy.context.evaluated_depsgraph_get()
    p = [o.evaluated_get(dg).matrix_world @ Vector(c) for o in nesneler for c in o.evaluated_get(dg).bound_box]
    return Vector([min(q[i] for q in p) for i in range(3)]), Vector([max(q[i] for q in p) for i in range(3)])


def _bak(ob, hedef):
    ob.rotation_euler = (Vector(hedef) - ob.location).to_track_quat("-Z", "Y").to_euler()


def studyo_isik(nesneler, guc=1.0, zemin="#1A0D10", dunya=0.15, ana="#FFE3C4", dolgu="#BFD0FF"):
    """Üç softbox. Yer ve güç konunun boyutuna göre hesaplanır, ölçek değişince pozlama bozulmaz."""
    lo, hi = sinirlar(nesneler)
    orta, r = (lo + hi) / 2, max((hi - lo).length / 2, 1e-3)
    w = bpy.context.scene.world
    if w.node_tree is None:
        w.use_nodes = True
    bg = next(n for n in w.node_tree.nodes if n.type == "BACKGROUND")
    bg.inputs["Color"].default_value = renk(zemin)
    bg.inputs["Strength"].default_value = dunya
    for ad, yon, boy, kat, c in (("Ana", (-1.6, -1.5, 1.9), 1.6, 42, ana), ("Dolgu", (2.2, -1.2, .7), 2.2, 10, dolgu),
                                 ("Arka", (1.1, 2.0, 1.8), 1.1, 48, "#FFFFFF")):
        d = bpy.data.lights.new(ad, "AREA")
        d.shape, d.size, d.energy = "DISK", boy * r, kat * guc * r * r * 4
        d.color = renk(c)[:3]
        o = bpy.data.objects.new(ad, d)
        o.location = orta + Vector(yon) * r * 1.7
        bpy.context.scene.collection.objects.link(o)
        _bak(o, orta)


def arka_isik(nesneler, guc=1.0, renk_hex="#FFD9A0"):
    """Cam ve sıvının içini aydınlatan, kameranın görmediği arka panel."""
    lo, hi = sinirlar(nesneler)
    orta, r = (lo + hi) / 2, max((hi - lo).length / 2, 1e-3)
    d = bpy.data.lights.new("Cam arkasi", "AREA")
    d.shape, d.size, d.size_y, d.energy, d.color = "RECTANGLE", r * 1.1, r * 1.8, 14 * guc * r * r * 4, renk(renk_hex)[:3]
    o = bpy.data.objects.new("Cam arkasi", d)
    o.location = orta + Vector((-.15, 1.5, .1)) * r
    bpy.context.scene.collection.objects.link(o)
    _bak(o, orta)
    o.visible_camera = False
    return o


def kamera(nesneler, yon=(0.35, -1, 0.28), mercek=70, pay=1.15, netlik=None):
    """Konuyu kadraja sığdıran kamera. netlik verilirse (ör. 4.0) arka plan bulanıklaşır."""
    sc = bpy.context.scene
    lo, hi = sinirlar(nesneler)
    orta = (lo + hi) / 2
    d = bpy.data.cameras.new("Kamera")
    d.lens = mercek
    o = bpy.data.objects.new("Kamera", d)
    sc.collection.objects.link(o)
    sc.camera = o
    v = Vector(yon).normalized()
    o.location = orta + v
    _bak(o, orta)
    bpy.context.view_layer.update()
    en, boy = sc.render.resolution_x, sc.render.resolution_y
    yari = d.sensor_width / (2 * mercek)
    tx, ty = (yari, yari * boy / en) if en >= boy else (yari * en / boy, yari)
    m = o.matrix_world.to_3x3().transposed()
    uzak = 0
    for i in range(8):
        k = Vector((hi if i & 1 else lo)[0:1] + (hi if i & 2 else lo)[1:2] + (hi if i & 4 else lo)[2:3]) - orta
        q = m @ k
        uzak = max(uzak, abs(q.x) * pay / tx + q.z, abs(q.y) * pay / ty + q.z)
    o.location = orta + v * uzak
    d.clip_start, d.clip_end = uzak / 1000, uzak * 100
    if netlik:
        d.dof.use_dof = True
        d.dof.focus_distance = uzak
        d.dof.aperture_fstop = netlik
    return o


def render_ayar(en=1080, boy=1350, ornek=96, gorunum="AgX - Medium High Contrast", seffaf=False):
    """Cycles, işlemci, gürültü temizleyici açık. Ekransız makinede EEVEE çalışmaz."""
    sc = bpy.context.scene
    r = sc.render
    r.engine = "CYCLES"
    sc.cycles.device = "CPU"
    sc.cycles.samples = ornek
    sc.cycles.use_adaptive_sampling = True
    sc.cycles.use_denoising = True
    sc.cycles.max_bounces, sc.cycles.transmission_bounces = 12, 12
    r.resolution_x, r.resolution_y, r.resolution_percentage = en, boy, 100
    r.film_transparent = seffaf
    r.image_settings.file_format = "PNG"
    sc.view_settings.view_transform = "AgX"
    try:
        sc.view_settings.look = gorunum
    except TypeError:
        sc.view_settings.look = "None"


def _olc(yol):
    img = bpy.data.images.load(yol, check_existing=False)
    px = img.pixels[:]
    w, h = img.size
    adim = max(1, w * h // 20000)
    lum = [0.2126 * px[i] + 0.7152 * px[i + 1] + 0.0722 * px[i + 2] for i in range(0, w * h * 4, 4 * adim)]
    bpy.data.images.remove(img)
    ort = sum(lum) / len(lum)
    sap = (sum((x - ort) ** 2 for x in lum) / len(lum)) ** 0.5
    patlak = sum(x > 0.985 for x in lum) / len(lum)
    uyari = [m for k, m in ((ort < 0.03, "neredeyse siyah: ışığı kontrol et"), (ort > 0.9, "aşırı parlak"),
                            (sap < 0.02, "düz görüntü: kamera boşa bakıyor olabilir"),
                            (patlak > 0.1, "beyazlar patlamış: guc değerini düşür")) if k]
    return {"parlaklik": round(ort, 3), "kontrast": round(sap, 3), "patlak": round(patlak, 3), "uyari": uyari}


def render(yol):
    """Tek kare render alır, dosyayı ölçer. Uyarı boş olsa da görüntüyü açıp bak."""
    yol = os.path.abspath(yol)
    os.makedirs(os.path.dirname(yol), exist_ok=True)
    bpy.context.scene.render.filepath = yol
    bpy.ops.render.render(write_still=True)
    return {"dosya": yol, **_olc(yol)}


def dort_aci(nesneler, klasor, boy=420, ornek=16):
    """Ön, yan, arka ve üstten küçük kontrol renderları; delik, ters yüz ve oran hatası için."""
    sc, r = bpy.context.scene, bpy.context.scene.render
    eski = (sc.camera, r.resolution_x, r.resolution_y, sc.cycles.samples)
    r.resolution_x = r.resolution_y = boy
    sc.cycles.samples, out = ornek, []
    for ad, yon in (("on", (0, -1, .15)), ("yan", (1, 0, .15)), ("arka", (0, 1, .15)), ("ust", (0, -.05, 1))):
        k = kamera(nesneler, yon)
        out.append(render(os.path.join(klasor, f"kontrol-{ad}.png")))
        bpy.data.objects.remove(k, do_unlink=True)
    sc.camera, r.resolution_x, r.resolution_y, sc.cycles.samples = eski
    return out


def denetle(nesneler):
    """Üçgen sayısı, açık kenar, sıfır alanlı yüz, malzemesi olmayan ve uygulanmamış ölçek."""
    import bmesh
    dg, rapor = bpy.context.evaluated_depsgraph_get(), []
    for o in nesneler:
        if o.type != "MESH":
            continue
        ev = o.evaluated_get(dg)
        me = ev.to_mesh()
        me.calc_loop_triangles()
        bm = bmesh.new()
        bm.from_mesh(me)
        rapor.append({"ad": o.name, "ucgen": len(me.loop_triangles),
                      "acik_kenar": sum(not e.is_manifold for e in bm.edges),
                      "bos_yuz": sum(f.calc_area() < 1e-12 for f in bm.faces),
                      "malzeme": bool(o.data.materials and o.data.materials[0]),
                      "olcek_tamam": all(abs(s - 1) < 1e-5 for s in o.scale)})
        bm.free()
        ev.to_mesh_clear()
    return rapor


def glb(nesneler, yol):
    """Seçili nesneleri web için GLB yapar, sonra boş sahneye geri okuyup sayar (sahne kaybolmaz).

    Draco sıkıştırması bpy paketinde yok."""
    yol = os.path.abspath(yol)
    os.makedirs(os.path.dirname(yol), exist_ok=True)
    for o in bpy.context.scene.objects:
        o.select_set(o in nesneler)
    bpy.context.view_layer.objects.active = nesneler[0]
    bpy.ops.export_scene.gltf(filepath=yol, export_format="GLB", use_selection=True, export_apply=True)
    once = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=yol)
    yeni = [o for o in bpy.data.objects if o not in once]
    say = sum(o.type == "MESH" for o in yeni)
    for o in yeni:
        bpy.data.objects.remove(o, do_unlink=True)
    return {"dosya": yol, "kb": round(os.path.getsize(yol) / 1024, 1), "geri_okunan_mesh": say, "beklenen": len(nesneler)}


def donen_tabla(nesneler, kare=72, fps=24):
    """Nesneleri tek bir boş nesneye bağlayıp tam tur döndürür; kesintisiz döngü."""
    sc = bpy.context.scene
    lo, hi = sinirlar(nesneler)
    p = bpy.data.objects.new("Tabla", None)
    p.location = ((lo.x + hi.x) / 2, (lo.y + hi.y) / 2, lo.z)
    sc.collection.objects.link(p)
    bpy.context.view_layer.update()
    for o in nesneler:
        o.parent = p
        o.matrix_parent_inverse = p.matrix_world.inverted()
    sc.frame_start, sc.frame_end, sc.render.fps = 1, kare, fps
    bpy.context.preferences.edit.keyframe_new_interpolation_type = "LINEAR"
    p.rotation_euler.z = 0
    p.keyframe_insert("rotation_euler", index=2, frame=1)
    p.rotation_euler.z = 2 * math.pi
    p.keyframe_insert("rotation_euler", index=2, frame=kare + 1)
    return p


def kaydet(yol):
    yol = os.path.abspath(yol)
    os.makedirs(os.path.dirname(yol), exist_ok=True)
    bpy.ops.wm.save_as_mainfile(filepath=yol, copy=True)
    return yol


if __name__ == "__main__":
    print(json.dumps({"blender": bpy.app.version_string, "islevler": __all__}, ensure_ascii=False))
