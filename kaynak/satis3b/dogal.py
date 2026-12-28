"""Gün ışığı stüdyosu: pencere güneşi, dal gölgesi, taş/kâğıt/deri/cam yüzeyler. Tezgâh sahnelerinin yerine (27 Aralık)."""
import bpy, math, random, bmesh
from mathutils import Vector, noise
import studyo as s, malz as z, cihaz as c
KL = "/home/claude/is/"
def dn(m): return c.dugum(m)
def _bump(N, L, h, guc, mes, onceki=None):
    b = N.new("ShaderNodeBump"); b.inputs["Strength"].default_value = guc; b.inputs["Distance"].default_value = mes; L.new(h, b.inputs["Height"])
    if onceki is not None: L.new(onceki, b.inputs["Normal"])
    return b.outputs[0]
def _ko(N, ad="Object"): return N.new("ShaderNodeTexCoord").outputs[ad]
def tas(ad="Kirectasi", a="#E6DCCB", b="#D8CBB6", k="#C3B39B", puruz=.42):
    """Honlanmış kireçtaşı: bulutlu zemin, ince fosil lekeleri, minik gözenek."""
    m = s.malzeme(ad, a, 0, puruz, **{"Specular IOR Level": .35}); N, L, B = dn(m); ko = _ko(N)
    n1 = z._nz(N, L, ko, 5.5, 10, .5, .62); n2 = z._nz(N, L, ko, 38, 8, .3, .7); n3 = z._nz(N, L, ko, 260, 4)
    r = z._ramp(N, L, n1.outputs[0], [(.30, "#E0D5C3"), (.50, a), (.70, "#ECE3D4")]).outputs[0]
    r2 = z._ramp(N, L, n2.outputs[0], [(.36, "#DDD5C8"), (.55, "#FFFFFF")]).outputs[0]; r = z._mix(N, L, .55, r, r2, "MULTIPLY")
    r3 = z._ramp(N, L, n3.outputs[0], [(.33, "#B9AA93"), (.42, "#FFFFFF")]).outputs[0]; r = z._mix(N, L, .30, r, r3, "MULTIPLY"); L.new(r, B.inputs["Base Color"])
    v = N.new("ShaderNodeTexVoronoi"); v.inputs["Scale"].default_value = 190; L.new(ko, v.inputs["Vector"]); g = z._ramp(N, L, v.outputs[0], [(.05, "#000000"), (.16, "#FFFFFF")]).outputs[0]
    h = _bump(N, L, g, .10, .0006, _bump(N, L, n2.outputs[0], .10, .0012)); L.new(h, B.inputs["Normal"])
    p = N.new("ShaderNodeMapRange"); p.inputs["To Min"].default_value = puruz-.10; p.inputs["To Max"].default_value = puruz+.18; L.new(n2.outputs[0], p.inputs["Value"]); L.new(p.outputs[0], B.inputs["Roughness"]); return m
def kagit(ad, hx="#F3ECDF", yol=None, lif=.22, sss=.08):
    m = s.malzeme(ad, hx, 0, .86, **{"Subsurface Weight": sss, "Subsurface Scale": .0015, "Specular IOR Level": .22}); N, L, B = dn(m); ko = _ko(N)
    n = z._nz(N, L, ko, 900, 6, .4, .7); n2 = z._nz(N, L, ko, 24, 4)
    if yol: t = N.new("ShaderNodeTexImage"); t.image = bpy.data.images.load(yol, check_existing=False); t.interpolation = "Cubic"; r = t.outputs[0]
    else: r = s.renk(hx)
    L.new(z._mix(N, L, .10, r, z._ramp(N, L, n2.outputs[0], [(.35, "#D9CDB8"), (.62, "#FFFFFF")]).outputs[0], "MULTIPLY"), B.inputs["Base Color"])
    L.new(_bump(N, L, n.outputs[0], lif, .00025, _bump(N, L, n2.outputs[0], .10, .0015)), B.inputs["Normal"]); return m
def deri(ad, hx="#4A0F1C", acik="#7A2A33", olcek=620, puruz=.46, kab=.35):
    """Bitkisel sepi deri: gözenek, kırışık, kenarda açılma."""
    m = s.malzeme(ad, hx, 0, puruz, **{"Specular IOR Level": .45}); N, L, B = dn(m); ko = _ko(N)
    v = N.new("ShaderNodeTexVoronoi"); v.feature = "DISTANCE_TO_EDGE"; v.inputs["Scale"].default_value = olcek; v.inputs["Randomness"].default_value = 1; wn = z._nz(N, L, ko, olcek*.35, 3); w = N.new("ShaderNodeVectorMath"); w.operation = "ADD"; L.new(ko, w.inputs[0])
    sc_ = N.new("ShaderNodeVectorMath"); sc_.operation = "SCALE"; sc_.inputs[3].default_value = .0016; L.new(wn.outputs[1], sc_.inputs[0]); L.new(sc_.outputs[0], w.inputs[1]); L.new(w.outputs[0], v.inputs["Vector"])
    g = z._ramp(N, L, v.outputs[0], [(.0, "#000000"), (.12, "#FFFFFF")]).outputs[0]; n = z._nz(N, L, ko, 16, 8, .8, .6)
    pt = N.new("ShaderNodeNewGeometry").outputs["Pointiness"]; kn = z._ramp(N, L, pt, [(.505, "#000000"), (.56, "#FFFFFF")]).outputs[0]
    r = z._ramp(N, L, n.outputs[0], [(.32, hx), (.70, acik)]).outputs[0]; r = z._mix(N, L, .45, s.renk(hx), r); r = z._mix(N, L, z._mat(N, L, "MULTIPLY", kn, .45), r, s.renk(acik)); L.new(r, B.inputs["Base Color"])
    L.new(_bump(N, L, g, kab, .0004, _bump(N, L, n.outputs[0], .12, .003)), B.inputs["Normal"])
    p = N.new("ShaderNodeMapRange"); p.inputs["To Min"].default_value = puruz-.12; p.inputs["To Max"].default_value = puruz+.16; L.new(n.outputs[0], p.inputs["Value"]); L.new(p.outputs[0], B.inputs["Roughness"]); return m
def celik(ad="Celik", hx="#C9C7C3", puruz=.20):
    m = s.malzeme(ad, hx, 1, puruz); N, L, B = dn(m); ko = _ko(N); mp = N.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (12, 900, 900); L.new(ko, mp.inputs[0]); n = z._nz(N, L, mp.outputs[0], 1, 4)
    p = N.new("ShaderNodeMapRange"); p.inputs["To Min"].default_value = puruz*.7; p.inputs["To Max"].default_value = puruz*1.6; L.new(n.outputs[0], p.inputs["Value"]); L.new(p.outputs[0], B.inputs["Roughness"]); L.new(_bump(N, L, n.outputs[0], .05, .0002), B.inputs["Normal"]); return m
def ag(ad, nx, ny, f, mat, kapali=False):
    """f(u,v)->(x,y,z), u,v 0..1. Yumuşak yüzey."""
    v = [f(i/(nx-1), j/(ny-1)) for j in range(ny) for i in range(nx)]; y = [(j*nx+i, j*nx+i+1, (j+1)*nx+i+1, (j+1)*nx+i) for j in range(ny-1) for i in range(nx-1)]
    me = bpy.data.meshes.new(ad); me.from_pydata(v, [], y); me.update(); uv = me.uv_layers.new(name="UV")
    for l in me.loops: k = l.vertex_index; uv.data[l.index].uv = ((k % nx)/(nx-1), (k//nx)/(ny-1))
    for p in me.polygons: p.use_smooth = True
    o = bpy.data.objects.new(ad, me); bpy.context.scene.collection.objects.link(o); me.materials.append(mat); return o
def grup(ad, *ob, konum=(0, 0, 0), don=0, olcek=1):
    g = bpy.data.objects.new(ad, None); bpy.context.scene.collection.objects.link(g)
    for o in ob: o.parent = g
    g.location = konum; g.rotation_euler.z = math.radians(don); g.scale = (olcek,)*3; return g
def yaprak_mat(ad="Zeytin yapragi"):
    m = s.malzeme(ad, "#4A5A2C", 0, .42, **{"Subsurface Weight": .15, "Subsurface Scale": .003, "Coat Weight": .15}); N, L, B = dn(m); g = N.new("ShaderNodeNewGeometry"); ko = _ko(N, "UV"); sx = N.new("ShaderNodeSeparateXYZ"); L.new(ko, sx.inputs[0])
    r = z._ramp(N, L, g.outputs["Random Per Island"], [(0, "#3D4C22"), (.5, "#55652F"), (1, "#74803F")]).outputs[0]
    d = z._mat(N, L, "ABSOLUTE", z._mat(N, L, "SUBTRACT", sx.outputs[0], .5)); da = z._ramp(N, L, d, [(.0, "#FFFFFF"), (.05, "#000000")]).outputs[0]; r = z._mix(N, L, z._mat(N, L, "MULTIPLY", da, .55), r, s.renk("#A9B274"))
    r = z._mix(N, L, g.outputs["Backfacing"], r, s.renk("#A8AE8C")); L.new(r, B.inputs["Base Color"]); return m
def yaprak_ag():
    L_, W, n, k = .056, .0062, 14, 7; v = []; f = []
    for i in range(n):
        t = i/(n-1); w = W*math.sin(math.pi*t**.80)**.75+.0002
        for j in range(k): u = j/(k-1)*2-1; v.append((u*w, t*L_, -.0016*abs(u)**1.4*0+.0022*u*u*math.sin(math.pi*t)-.010*t*t))
    for i in range(n-1):
        for j in range(k-1): f.append((i*k+j, i*k+j+1, (i+1)*k+j+1, (i+1)*k+j))
    me = bpy.data.meshes.new("Yaprak"); me.from_pydata(v, [], f); uv = me.uv_layers.new(name="UV")
    for l in me.loops: q = l.vertex_index; uv.data[l.index].uv = ((q % k)/(k-1), (q//k)/(n-1))
    for p in me.polygons: p.use_smooth = True
    return me
def zeytin_mat():
    m = s.malzeme("Zeytin", "#7E8A32", 0, .24, **{"Subsurface Weight": .25, "Subsurface Scale": .004, "Coat Weight": .35, "Coat Roughness": .12}); N, L, B = dn(m); ko = _ko(N); oi = N.new("ShaderNodeObjectInfo")
    r = z._ramp(N, L, oi.outputs["Random"], [(0, "#66752A"), (.6, "#8B9438"), (1, "#5B3B3A")]).outputs[0]; v = N.new("ShaderNodeTexVoronoi"); v.inputs["Scale"].default_value = 610; L.new(ko, v.inputs["Vector"])
    r = z._mix(N, L, z._ramp(N, L, v.outputs[0], [(.05, "#8A8A8A"), (.17, "#000000")]).outputs[0], r, s.renk("#C6C886")); L.new(r, B.inputs["Base Color"]); return m
def dal(yol, n=22, meyve=5, kal=.0022, tohum=1, olcek=1.0, me=None, ym=None):
    """Zeytin dalı: verilen noktalardan geçen gövde, karşılıklı yaprak, birkaç tane."""
    R = random.Random(tohum); col = bpy.context.scene.collection; P = [Vector(p) for p in yol]; me = me or yaprak_ag(); ym = ym or yaprak_mat(); me.materials.clear(); me.materials.append(ym); O = []
    def nokta(t): k = t*(len(P)-1); i = min(int(k), len(P)-2); return P[i].lerp(P[i+1], k-i), (P[i+1]-P[i]).normalized()
    cu = bpy.data.curves.new("Dal", "CURVE"); cu.dimensions = "3D"; cu.bevel_depth = kal; cu.bevel_resolution = 4; sp = cu.splines.new("NURBS"); sp.points.add(len(P)-1); sp.use_endpoint_u = True; sp.order_u = 3
    for i, (q, p) in enumerate(zip(sp.points, P)): q.co = (*p, 1); q.radius = 1.15-.75*i/(len(P)-1)
    o = bpy.data.objects.new("Dal", cu); cu.materials.append(s.malzeme("Dal kabuk", "#6E5B42", 0, .85, .08, .4, 300)); col.objects.link(o); O.append(o)
    for i in range(n):
        p, y = nokta(.10+.88*i/(n-1))
        for yan in (-1, 1):
            q = bpy.data.objects.new("Yaprak", me); q.location = p; a = math.atan2(y.y, y.x)-math.pi/2+yan*(R.uniform(.55, 1.05)); q.rotation_euler = (R.uniform(.02, .55), R.uniform(-.7, .7), a); q.scale = (olcek*R.uniform(.75, 1.12)*(1-.25*i/n),)*3; col.objects.link(q); O.append(q)
    zm = zeytin_mat()
    for i in range(meyve):
        p, y = nokta(R.uniform(.15, .7)); a = R.uniform(0, 6.28); bpy.ops.mesh.primitive_uv_sphere_add(radius=.0078, segments=40, ring_count=24, location=p+Vector((.013*math.cos(a), .013*math.sin(a), -.002))); q = bpy.context.object; q.location.z = max(q.location.z, .0078); q.scale = (1, 1.28, 1); q.rotation_euler.z = a
        for f in q.data.polygons: f.use_smooth = True
        s.ata(q, zm); O.append(q)
    return O
def gun(yon=(-.62, .55, .56), guc=4.8, renk_="#FFEBD6", yumusak=1.3, ortam=.52, hdr="lobby", don=0, golge="pencere", merkez=(0, 0, 0), golge_dal=False):
    """Pencereden güneş + HDR dolgu. golge: pencere (kasa çizgileri), dal (yaprak gölgesi), None"""
    sc = bpy.context.scene; d = bpy.data.lights.new("Gunes", "SUN"); d.energy = guc; d.angle = math.radians(yumusak); d.color = s.renk(renk_)[:3]; o = bpy.data.objects.new("Gunes", d); sc.collection.objects.link(o); y = Vector(yon).normalized(); o.rotation_euler = y.to_track_quat("Z", "Y").to_euler()
    w = sc.world; w.use_nodes = True; N, L = w.node_tree.nodes, w.node_tree.links; bg = next(n for n in N if n.type == "BACKGROUND"); e = N.new("ShaderNodeTexEnvironment"); e.image = bpy.data.images.load(f"{KL}hdri/{hdr}.exr"); mp = N.new("ShaderNodeMapping"); mp.inputs["Rotation"].default_value[2] = math.radians(don); L.new(N.new("ShaderNodeTexCoord").outputs["Generated"], mp.inputs[0]); L.new(mp.outputs[0], e.inputs[0]); L.new(e.outputs[0], bg.inputs[0]); bg.inputs[1].default_value = ortam
    if golge:
        k = bpy.data.objects.new("Golgelik", None); sc.collection.objects.link(k); k.location = Vector(merkez)+y*1.6; k.rotation_euler = o.rotation_euler; kr = s.malzeme("Golge", "#17120F", 0, 1)
        if "pencere" in golge:
            for b, p in (((.026, 3, .02), (-.225, 0, 0)), ((.026, 3, .02), (.20, 0, 0)), ((3, .026, .02), (0, .175, 0)), ((3, .026, .02), (0, -.165, 0)), ((3, 2, .02), (0, 1.42, 0)), ((3, 2, .02), (0, -1.40, 0)), ((2, 3, .02), (1.52, 0, 0)), ((2, 3, .02), (-1.50, 0, 0))): q = s.ata(s.kutu("Kasa", b, p), kr); q.parent = k; q.visible_camera = False; q.visible_glossy = False
    if golge_dal:
        c0 = Vector(merkez)+y*.55; e1 = y.cross(Vector((0, 0, 1))).normalized(); e2 = e1.cross(y).normalized()
        for k_, (a, b) in enumerate((((-.42, .20), (-.02, .10)), ((-.36, .32), (.10, .26)))):
            P = [c0+e1*(a[0]+(b[0]-a[0])*t/5)+e2*(a[1]+(b[1]-a[1])*t/5-.05*math.sin(t/5*3)) for t in range(6)]
            for q in dal(P, 14, 0, .003, 20+k_, 2.0): q.visible_camera = q.visible_glossy = False; q.visible_diffuse = False
    return y
def kamera(kam, hedef, mercek=75, fstop=5.6, odak=None, en=1600, boy=1200, kay=(0, 0), don=0):
    sc = bpy.context.scene; cd = bpy.data.cameras.new("Kamera"); o = bpy.data.objects.new("Kamera", cd); sc.collection.objects.link(o); sc.camera = o; o.location = kam; s._bak(o, hedef); cd.lens = mercek; cd.clip_start = .02; cd.shift_x, cd.shift_y = kay
    if don: o.rotation_euler.rotate_axis("Z", math.radians(don))
    cd.dof.use_dof = True; cd.dof.aperture_fstop = fstop; cd.dof.focus_distance = (Vector(odak or hedef)-Vector(kam)).length; cd.dof.aperture_blades = 9; sc.render.resolution_x, sc.render.resolution_y = en, boy; bpy.context.view_layer.update(); return o
def cek(yol, en, boy, ornek, poz=.0, gorunum="AgX - Medium High Contrast", tehdit=4):
    import time, ekranlar
    sc = bpy.context.scene; s.render_ayar(en, boy, ornek, gorunum); sc.cycles.max_bounces = 9; sc.cycles.transmission_bounces = 9; sc.cycles.transparent_max_bounces = 10; sc.cycles.caustics_reflective = sc.cycles.caustics_refractive = False; sc.cycles.adaptive_threshold = .015; sc.cycles.sample_clamp_indirect = 6
    sc.view_settings.exposure = poz; sc.render.threads_mode = "FIXED"; sc.render.threads = tehdit; t = time.time(); print(s.render(yol), round(time.time()-t, 1), flush=True); ekranlar.kaydet(yol[:-4], en, boy)
