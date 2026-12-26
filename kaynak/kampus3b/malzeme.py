"""Kampüs malzemeleri. Desenler düğümle kurulur; web aşamasında dokuya pişirilir."""
import os
import bpy


def renk(h):
    h = h.lstrip("#"); o = []
    for i in (0, 2, 4):
        c = int(h[i:i + 2], 16) / 255; o.append(c / 12.92 if c <= .04045 else ((c + .055) / 1.055) ** 2.4)
    return (*o, 1)


def _temel(ad, c, puruz=.8, metal=0):
    m = bpy.data.materials.new(ad)
    b = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
    b.inputs["Base Color"].default_value = renk(c); b.inputs["Roughness"].default_value = puruz; b.inputs["Metallic"].default_value = metal
    return m, m.node_tree, b


def _yeni(nt, tip, **k):
    n = nt.nodes.new(tip)
    for a, v in k.items():
        if a in n.inputs: n.inputs[a].default_value = v
        else: setattr(n, a, v)
    return n


def tasli(ad, c1, c2, derz, bw, bh, puruz=.85, kab=.5, kir=.35, derz_en=.012, akinti=.35, dip=0, pah=.018):
    """Kesme taş, gerçek ölçekte: blok başına ton, hava kiri, girintide ortam kiri, yağmur akıntısı, dipte nem, yuvarlanmış kenar."""
    m, nt, b = _temel(ad, c1, puruz); L = nt.links.new
    uv = _yeni(nt, "ShaderNodeUVMap"); g = _yeni(nt, "ShaderNodeNewGeometry")
    br = _yeni(nt, "ShaderNodeTexBrick", Color1=renk(c1), Color2=renk(c2), Mortar=renk(derz), Scale=1.0, **{"Mortar Size": derz_en, "Mortar Smooth": .3, "Brick Width": bw, "Row Height": bh}); L(uv.outputs[0], br.inputs["Vector"])
    def gurultu(o, det=6, vek=None, rough=.6):
        n = _yeni(nt, "ShaderNodeTexNoise", Scale=o, Detail=det, Roughness=rough); L(vek or g.outputs["Position"], n.inputs["Vector"]); return n.outputs[0]
    def aralik(s, a, b_, c, d): r = _yeni(nt, "ShaderNodeMapRange", **{"From Min": a, "From Max": b_, "To Min": c, "To Max": d}); L(s, r.inputs["Value"]); return r.outputs[0]
    def carp(c, f):
        x = _yeni(nt, "ShaderNodeMix", data_type="RGBA", blend_type="MULTIPLY"); x.inputs[0].default_value = 1; L(c, x.inputs[6]); L(f, x.inputs[7]); return x.outputs[2]
    c = carp(br.outputs["Color"], aralik(gurultu(.28), .35, .68, 1 - kir, 1.08))              # büyük lekeler
    c = carp(c, aralik(gurultu(7, 8, rough=.75), .3, .7, .82, 1.12))                         # taşın dokusu
    if akinti:
        mp = _yeni(nt, "ShaderNodeMapping"); mp.inputs["Scale"].default_value = (2.2, 2.2, .09); L(g.outputs["Position"], mp.inputs["Vector"]); c = carp(c, aralik(gurultu(1, 5, mp.outputs[0]), .46, .72, 1, 1 - akinti))
    ao = _yeni(nt, "ShaderNodeAmbientOcclusion", samples=3, Distance=.7); c = carp(c, aralik(ao.outputs["AO"], .15, .85, .42, 1))
    if dip:
        sp = _yeni(nt, "ShaderNodeSeparateXYZ"); L(g.outputs["Position"], sp.inputs[0]); t = _yeni(nt, "ShaderNodeMath", operation="MULTIPLY_ADD"); L(gurultu(.9), t.inputs[0]); t.inputs[1].default_value = -2.2; L(sp.outputs[2], t.inputs[2]); c = carp(c, aralik(t.outputs[0], -1.2, dip, .5, 1))
    L(c, b.inputs["Base Color"]); L(aralik(gurultu(3), .3, .7, puruz - .12, min(1, puruz + .1)), b.inputs["Roughness"])
    ek = _yeni(nt, "ShaderNodeMath", operation="MULTIPLY_ADD"); L(br.outputs["Fac"], ek.inputs[0]); ek.inputs[1].default_value = -1.3; L(gurultu(9, 8, rough=.7), ek.inputs[2])
    bu = _yeni(nt, "ShaderNodeBump", Strength=kab, Distance=.03); L(ek.outputs[0], bu.inputs["Height"])
    if pah: be = _yeni(nt, "ShaderNodeBevel", samples=3, Radius=pah); L(be.outputs[0], bu.inputs["Normal"])
    L(bu.outputs[0], b.inputs["Normal"]); b.inputs["Specular IOR Level"].default_value = .3
    return m


def pencere(ad, c, guc):
    m, nt, b = _temel(ad, "#140A0A", .12)
    b.inputs["Emission Color"].default_value = renk(c); b.inputs["Emission Strength"].default_value = guc
    if guc:                                                                    # içerisi tek renk ışıklı kutu gibi durmasın
        g = _yeni(nt, "ShaderNodeNewGeometry"); n = _yeni(nt, "ShaderNodeTexNoise", Scale=.55, Detail=3); nt.links.new(g.outputs["Position"], n.inputs["Vector"])
        r = _yeni(nt, "ShaderNodeMapRange", **{"From Min": .35, "From Max": .68, "To Min": guc * .12, "To Max": guc * 1.7}); nt.links.new(n.outputs[0], r.inputs["Value"]); nt.links.new(r.outputs[0], b.inputs["Emission Strength"])
    return m


def yaprak(ad, c1, c2, gecir=.25):
    m, nt, b = _temel(ad, c1, .75); L = nt.links.new
    a = _yeni(nt, "ShaderNodeVertexColor", layer_name="Ton"); o = _yeni(nt, "ShaderNodeObjectInfo")
    x = _yeni(nt, "ShaderNodeMix", data_type="RGBA"); x.inputs[6].default_value = renk(c1); x.inputs[7].default_value = renk(c2)
    s = _yeni(nt, "ShaderNodeMath", operation="MULTIPLY_ADD"); s.inputs[1].default_value = .35; L(o.outputs["Random"], s.inputs[0]); L(a.outputs[0], s.inputs[2])
    L(s.outputs[0], x.inputs[0]); L(x.outputs[2], b.inputs["Base Color"]); b.inputs["Specular IOR Level"].default_value = .15
    t = _yeni(nt, "ShaderNodeBsdfTranslucent"); L(x.outputs[2], t.inputs["Color"]); mx = _yeni(nt, "ShaderNodeMixShader", Fac=gecir)
    out = next(n for n in nt.nodes if n.type == "OUTPUT_MATERIAL"); L(b.outputs[0], mx.inputs[1]); L(t.outputs[0], mx.inputs[2]); L(mx.outputs[0], out.inputs[0])
    return m


def zemin(ad, r0, r1):
    """Çim: ton lekeleri, çıplak toprak, kuru ot; kenara doğru sayfa zeminine erir."""
    m, nt, b = _temel(ad, "#2B2F1A", .95); L = nt.links.new; g = _yeni(nt, "ShaderNodeNewGeometry")
    def n(o, d=8, r=.65): x = _yeni(nt, "ShaderNodeTexNoise", Scale=o, Detail=d, Roughness=r); L(g.outputs["Position"], x.inputs["Vector"]); return x.outputs[0]
    ra = _yeni(nt, "ShaderNodeValToRGB"); e = ra.color_ramp.elements; e[0].position, e[1].position = .3, .72; e[0].color, e[1].color = renk("#1D2413"), renk("#4B4A2B"); y = e.new(.52); y.color = renk("#30371D"); L(n(.13), ra.inputs[0])
    x = _yeni(nt, "ShaderNodeMix", data_type="RGBA", blend_type="MULTIPLY"); x.inputs[0].default_value = 1; r = _yeni(nt, "ShaderNodeMapRange", **{"From Min": .3, "From Max": .7, "To Min": .45, "To Max": 1.4}); L(n(4, 10, .8), r.inputs["Value"]); L(ra.outputs[0], x.inputs[6]); L(r.outputs[0], x.inputs[7]); L(x.outputs[2], b.inputs["Base Color"])
    bu = _yeni(nt, "ShaderNodeBump", Strength=.9, Distance=.12); L(n(6, 10, .8), bu.inputs["Height"]); L(bu.outputs[0], b.inputs["Normal"]); b.inputs["Specular IOR Level"].default_value = .1
    le = _yeni(nt, "ShaderNodeVectorMath", operation="LENGTH"); L(g.outputs["Position"], le.inputs[0]); r = _yeni(nt, "ShaderNodeMapRange", **{"From Min": r0, "From Max": r1, "To Min": 1, "To Max": 0}); L(le.outputs[1], r.inputs["Value"]); L(r.outputs[0], b.inputs["Alpha"])
    return m


def kur():
    tasli("tas", "#B79E80", "#9C8263", "#5A4937", .95, .42, .88, .7, .4)
    tasli("tas_alt", "#8C7559", "#79634A", "#3C2F24", 1.25, .5, .92, 1.0, .5, .03, .3, dip=.9)
    tasli("tas_acik", "#BDA68A", "#AC9476", "#7A6751", 1.9, 1.6, .85, .4, .42, .006, .42)
    tasli("cati", "#4E474B", "#352F34", "#17131A", .36, .24, .6, .9, .45, .01, .3, pah=0)
    tasli("kursun", "#514B51", "#453F46", "#2A262B", 40, 1.3, .5, .35, .4, .008, .45, pah=0)
    tasli("doseme", "#8C7660", "#6F5C4A", "#33281F", .75, .75, .85, .6, .5, .014, 0, pah=0)
    tasli("doseme_acik", "#A8927A", "#937D65", "#4D3E31", 1.1, .55, .82, .5, .45, .012, 0, pah=0)
    _temel("dograma", "#1D130F", .5); _temel("demir", "#211C1C", .45, .5); _temel("altin", "#A67F3F", .32, 1); _temel("sancak", "#33060F", .92)
    for i, (c, w) in enumerate((("#FF8B33", 1.7), ("#FF9540", 1.0), ("#FF7F2A", .5))): pencere(f"cam_isikli{i}", c, w * .55)
    pencere("cam_koyu", "#000000", 0); pencere("cam_los", "#E8A468", .05); pencere("fener_isik", "#FFC27A", 6); m, nt, b = _temel("perde", "#7A5B3C", .9); b.inputs["Emission Color"].default_value = renk("#D9893F"); b.inputs["Emission Strength"].default_value = .22
    m, nt, b = _temel("sera_cam", "#DDE0DC", .06); b.inputs["Alpha"].default_value = .14
    m, nt, b = _temel("su", "#0E1414", .05); n = _yeni(nt, "ShaderNodeTexNoise", Scale=3.5, Detail=3); g = _yeni(nt, "ShaderNodeNewGeometry"); nt.links.new(g.outputs["Position"], n.inputs["Vector"]); bu = _yeni(nt, "ShaderNodeBump", Strength=.25, Distance=.05); nt.links.new(n.outputs[0], bu.inputs["Height"]); nt.links.new(bu.outputs[0], b.inputs["Normal"])
    _temel("govde", "#2A1E19", .95)
    yaprak("yaprak_bordo", "#260A15", "#682A3E", .35); yaprak("yaprak_koyu", "#121A0F", "#3C4528", .15); yaprak("yaprak_selvi", "#0C130C", "#2C3820", .1); yaprak("yaprak_sonbahar", "#3A1810", "#8A4A26", .35)
    zemin("cim", 105, 165)
    m, nt, b = _temel("logo", "#B8924F", .4, .6); im = bpy.data.images.load(os.path.join(os.path.dirname(os.path.abspath(__file__)), "logo-altin.png")); t = _yeni(nt, "ShaderNodeTexImage"); t.image = im
    nt.links.new(t.outputs[0], b.inputs["Base Color"]); nt.links.new(t.outputs[1], b.inputs["Alpha"])
