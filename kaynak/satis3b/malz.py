"""Ortak yüzeyler: mermer, sıva, pirinç, ahşap, deri. Hepsi düğümle, dışarıdan doku yok."""
import bpy, math
import studyo as s

def _d(m): return m.node_tree.nodes, m.node_tree.links, s._bsdf(m)
def _ramp(N, L, src, duraklar):
    r = N.new("ShaderNodeValToRGB"); e = r.color_ramp.elements
    while len(e) > 1: e.remove(e[-1])
    e[0].position = duraklar[0][0]; e[0].color = s.renk(duraklar[0][1])
    for p, c in duraklar[1:]: x = e.new(p); x.color = s.renk(c)
    L.new(src, r.inputs["Fac"]); return r
def _nz(N, L, vec, sc, det=8, dis=0, rough=.55):
    n = N.new("ShaderNodeTexNoise"); n.inputs["Scale"].default_value = sc; n.inputs["Detail"].default_value = det; n.inputs["Distortion"].default_value = dis; n.inputs["Roughness"].default_value = rough
    L.new(vec, n.inputs["Vector"]); return n
def _mat(N, L, op, a, b=None, clamp=False):
    n = N.new("ShaderNodeMath"); n.operation = op; n.use_clamp = clamp
    for i, x in enumerate((a, b)):
        if x is None: continue
        if hasattr(x, "links"): L.new(x, n.inputs[i])
        else: n.inputs[i].default_value = x
    return n.outputs[0]
def _mix(N, L, f, a, b, tip="MIX"):
    n = N.new("ShaderNodeMix"); n.data_type = "RGBA"; n.blend_type = tip
    for k, x in ((0, f), (6, a), (7, b)):
        if hasattr(x, "links"): L.new(x, n.inputs[k])
        else: n.inputs[k].default_value = x
    return n.outputs[2]

def mermer(ad, zemin="#EDE5D8", bulut="#D9CDBB", damar="#8B7762", olcek=1.0, puruz=.12, sik=.5):
    m = s.malzeme(ad, zemin, 0, puruz, **{"Coat Weight": .25, "Coat Roughness": .06, "Subsurface Weight": .06, "Subsurface Scale": .004}); N, L, B = _d(m)
    ko = N.new("ShaderNodeTexCoord").outputs["Object"]
    b = _nz(N, L, ko, 5*olcek, 7, .8)
    c = _ramp(N, L, b.outputs[0], [(.35, zemin), (.7, bulut)]).outputs[0]
    for sc, gen, guc, dis in ((3.1*olcek, .016, .85, 1.7), (8.5*olcek, .007, .40*sik*2, 1.1), (24*olcek, .012, .22, 1.0)):
        n = _nz(N, L, ko, sc, 5, dis, .5)
        a = _mat(N, L, "ABSOLUTE", _mat(N, L, "SUBTRACT", n.outputs[0], .5))
        k = _mat(N, L, "SUBTRACT", 1.0, _mat(N, L, "DIVIDE", a, gen), True)
        ms = _nz(N, L, ko, sc*.6, 3); k = _mat(N, L, "MULTIPLY", _mat(N, L, "MULTIPLY", k, _mat(N, L, "SUBTRACT", ms.outputs[0], .38, True)), guc*4, True)
        c = _mix(N, L, k, c, s.renk(damar))
    L.new(c, B.inputs["Base Color"])
    g = _nz(N, L, ko, 40*olcek, 6); mr = N.new("ShaderNodeMapRange"); mr.inputs["To Min"].default_value = puruz*.7; mr.inputs["To Max"].default_value = puruz*1.7
    L.new(g.outputs[0], mr.inputs["Value"]); L.new(mr.outputs[0], B.inputs["Roughness"])
    return m

def siva(ad, renk1="#5B1322", renk2="#3E0A16", kab=.35, olcek=1.0, puruz=.78):
    """Mala izi olan kireç sıva."""
    m = s.malzeme(ad, renk1, 0, puruz, **{"Specular IOR Level": .3}); N, L, B = _d(m)
    ko = N.new("ShaderNodeTexCoord").outputs["Object"]
    a = _nz(N, L, ko, 3.2*olcek, 9, 1.6, .62); b = _nz(N, L, ko, 14*olcek, 6, .6)
    f = _mat(N, L, "ADD", _mat(N, L, "MULTIPLY", a.outputs[0], .75), _mat(N, L, "MULTIPLY", b.outputs[0], .25))
    L.new(_ramp(N, L, f, [(.33, renk2), (.52, renk1), (.72, renk2)]).outputs[0], B.inputs["Base Color"])
    c = _nz(N, L, ko, 60*olcek, 8, .4, .7)
    h = _mat(N, L, "ADD", a.outputs[0], _mat(N, L, "MULTIPLY", c.outputs[0], .35))
    bu = N.new("ShaderNodeBump"); bu.inputs["Strength"].default_value = kab; bu.inputs["Distance"].default_value = .012/olcek; L.new(h, bu.inputs["Height"]); L.new(bu.outputs[0], B.inputs["Normal"])
    return m

def pirinc(ad, renk="#C99A55", puruz=.22, eski=.35):
    m = s.malzeme(ad, renk, 1, puruz); N, L, B = _d(m)
    ko = N.new("ShaderNodeTexCoord").outputs["Object"]
    a = _nz(N, L, ko, 30, 8, 1.0, .65)
    L.new(_mix(N, L, _mat(N, L, "MULTIPLY", _mat(N, L, "SUBTRACT", a.outputs[0], .45, True), eski*4, True), s.renk(renk), s.renk("#7A5226")), B.inputs["Base Color"])
    mr = N.new("ShaderNodeMapRange"); mr.inputs["From Min"].default_value = .3; mr.inputs["From Max"].default_value = .75; mr.inputs["To Min"].default_value = puruz*.7; mr.inputs["To Max"].default_value = puruz*1.9
    L.new(a.outputs[0], mr.inputs["Value"]); L.new(mr.outputs[0], B.inputs["Roughness"]); return m

def ahsap(ad, acik="#7A4A2B", koyu="#3A1E10", olcek=1.0, puruz=.38, eksen="X", cila=.3):
    """Boyuna damarlı ceviz; eksen = liflerin yönü."""
    m = s.malzeme(ad, acik, 0, puruz, **{"Coat Weight": cila, "Coat Roughness": .18}); N, L, B = _d(m)
    ko = N.new("ShaderNodeTexCoord").outputs["Object"]; mp = N.new("ShaderNodeMapping"); L.new(ko, mp.inputs["Vector"])
    e = {"X": 0, "Y": 1, "Z": 2}[eksen]; sc = [11*olcek]*3; sc[e] = .9*olcek; mp.inputs["Scale"].default_value = sc
    a = _nz(N, L, mp.outputs[0], 1.4, 6, 1.5, .6)
    w = N.new("ShaderNodeMath"); w.operation = "SINE"; L.new(_mat(N, L, "MULTIPLY", a.outputs[0], 42), w.inputs[0])
    y = _mat(N, L, "MULTIPLY_ADD", w.outputs[0], .5); y.node.inputs[2].default_value = .5
    mp2 = N.new("ShaderNodeMapping"); L.new(ko, mp2.inputs["Vector"]); s2 = [150*olcek]*3; s2[e] = 5*olcek; mp2.inputs["Scale"].default_value = s2
    p = _nz(N, L, mp2.outputs[0], 1.6, 4, 0, .6)
    f = _mat(N, L, "ADD", _mat(N, L, "MULTIPLY", y, .45), _mat(N, L, "MULTIPLY", p.outputs[0], .65))
    L.new(_ramp(N, L, f, [(.25, koyu), (.75, acik)]).outputs[0], B.inputs["Base Color"])
    bu = N.new("ShaderNodeBump"); bu.inputs["Strength"].default_value = .25; bu.inputs["Distance"].default_value = .0006; L.new(p.outputs[0], bu.inputs["Height"]); L.new(bu.outputs[0], B.inputs["Normal"])
    return m

def alan(ad, konum, hedef, boy, guc, renk="#FFFFFF", boy_y=None, kamera=False, yansima=True):
    d = bpy.data.lights.new(ad, "AREA"); d.shape = "RECTANGLE" if boy_y else "DISK"; d.size = boy
    if boy_y: d.size_y = boy_y
    d.energy = guc; d.color = s.renk(renk)[:3]
    o = bpy.data.objects.new(ad, d); o.location = konum; bpy.context.scene.collection.objects.link(o); s._bak(o, hedef); o.visible_camera = kamera; o.visible_glossy = yansima; return o
