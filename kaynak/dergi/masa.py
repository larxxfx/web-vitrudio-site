"""Derginin altındaki masa: tam yüzlü bordo deri altlık, gerçek ölçekte (kare eni 53 cm). Tepeden. masa.py EN BOY ORNEK CIKTI"""
import bpy,sys,math
from mathutils import Vector as V
en,by,orn,cikti=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene; W=.533*10; H=W*by/en   # 1 birim = 10 cm
bpy.ops.mesh.primitive_plane_add(size=9); o=bpy.context.object
m=bpy.data.materials.new("deri"); n,l=m.node_tree.nodes,m.node_tree.links; B=next(x for x in n if x.type=="BSDF_PRINCIPLED"); o.data.materials.append(m)
tc=n.new("ShaderNodeTexCoord").outputs["Object"]
def mat(op,a,b=0,c=0):
    x=n.new("ShaderNodeMath"); x.operation=op
    for i,v in enumerate((a,b,c)): l.new(v,x.inputs[i]) if hasattr(v,"links") else setattr(x.inputs[i],"default_value",v)
    return x.outputs[0]
def gec(v,a,b,c=0,d=1,yum=False):
    r=n.new("ShaderNodeMapRange"); r.interpolation_type="SMOOTHSTEP" if yum else "LINEAR"
    for k,q in(("From Min",a),("From Max",b),("To Min",c),("To Max",d)): r.inputs[k].default_value=q
    l.new(v,r.inputs[0]); return r.outputs[0]
def gur(s,d=4,dis=0,vek=tc):
    x=n.new("ShaderNodeTexNoise"); x.inputs["Scale"].default_value=s; x.inputs["Detail"].default_value=d; x.inputs["Distortion"].default_value=dis; l.new(vek,x.inputs[0]); return x
def karis(a,b,o_):
    x=n.new("ShaderNodeMix"); x.data_type="FLOAT"; l.new(o_,x.inputs[0]) if hasattr(o_,"links") else setattr(x.inputs[0],"default_value",o_); l.new(a,x.inputs[2]); l.new(b,x.inputs[3]); return x.outputs[0]
# hücreler düzgün altıgen durmasın: koordinat gürültüyle kaydırılır, bir yöne hafif çekilir
def egri(s,g,olc=(1,1,1)):
    x=gur(s,3); a=n.new("ShaderNodeVectorMath"); a.operation="MULTIPLY_ADD"; l.new(x.outputs["Color"],a.inputs[0]); a.inputs[1].default_value=(g,g,g); l.new(tc,a.inputs[2]); p=n.new("ShaderNodeMapping"); p.inputs["Scale"].default_value=olc; p.inputs["Rotation"].default_value=(0,0,.5); l.new(a.outputs[0],p.inputs[0]); return p.outputs[0]
def hucre(s,vek,gen):
    v=n.new("ShaderNodeTexVoronoi"); v.feature="DISTANCE_TO_EDGE"; v.inputs["Scale"].default_value=s; l.new(vek,v.inputs[0]); return gec(v.outputs[0],0,gen,0,1,True)
e1=egri(26,.030,(1,.72,1)); e2=egri(60,.012,(1,.85,1))
iri,ince=hucre(54,e1,.32),hucre(120,e2,.34)                     # iri tane ~2 mm, ince tane ~.8 mm
yer=gec(gur(1.1,3).outputs[0],.38,.64,0,1,True)                 # derinin her yeri aynı değil: kimi yer sıkı, kimi yer iri taneli
tane=karis(mat("MULTIPLY",karis(ince,iri,.35),1),mat("MULTIPLY",mat("ADD",mat("MULTIPLY",iri,.72),.28),mat("ADD",mat("MULTIPLY",ince,.30),.70)),yer)
goz=gec(gur(150,1).outputs[0],.70,.76,0,1)                       # kıl kökü gözenekleri
kv=n.new("ShaderNodeTexVoronoi"); kv.feature="DISTANCE_TO_EDGE"; kv.inputs["Scale"].default_value=1.3; l.new(egri(2.2,.55,(1,.45,1)),kv.inputs[0]); kir=mat("MULTIPLY",gec(kv.outputs[0],0,.020,1,0,True),gec(gur(1.7,2).outputs[0],.45,.62,0,1,True))  # ince boyun kırışığı
yuk=mat("SUBTRACT",mat("SUBTRACT",tane,mat("MULTIPLY",goz,.5)),mat("MULTIPLY",kir,.7))
dal=gur(.55,3).outputs[0]
b0=n.new("ShaderNodeBump"); b0.inputs["Strength"].default_value=1; b0.inputs["Distance"].default_value=.10; l.new(dal,b0.inputs["Height"])
b1=n.new("ShaderNodeBump"); b1.inputs["Strength"].default_value=.46; b1.inputs["Distance"].default_value=.0060; l.new(yuk,b1.inputs["Height"]); l.new(b0.outputs[0],b1.inputs["Normal"]); l.new(b1.outputs[0],B.inputs["Normal"])
# renk: boya çukurda koyu birikir, sırtta açılır; el değen yer cilalı
bul=gur(.8,5).outputs[0]; cr=n.new("ShaderNodeValToRGB"); e=cr.color_ramp.elements; e[0].position=.12; e[0].color=(.020,.0022,.0048,1); e[1].position=.95; e[1].color=(.092,.0085,.0185,1); q=e.new(.6); q.color=(.056,.0048,.0112,1)
l.new(mat("ADD",mat("MULTIPLY",tane,.62),mat("MULTIPLY",mat("SUBTRACT",bul,.18),.55)),cr.inputs[0]); l.new(cr.outputs[0],B.inputs["Base Color"])
l.new(mat("ADD",gec(tane,0,1,.62,.42),gec(gur(1.3,5).outputs[0],.3,.7,-.05,.07)),B.inputs["Roughness"]); B.inputs["Specular IOR Level"].default_value=.42
def isik(yer,hedef,guc,x,y,renk):
    a=bpy.data.lights.new("a","AREA"); a.shape="RECTANGLE"; a.size,a.size_y=x,y; a.energy=guc; a.color=renk; k=bpy.data.objects.new("a",a); S.collection.objects.link(k); k.location=yer; k.rotation_euler=(V(hedef)-V(yer)).to_track_quat("-Z","Y").to_euler()
isik((-5.2,3.0,3.1),(-.4,0,0),400,1.8,2.8,(1,.83,.64)); isik((5,-2.5,4),(0,0,0),40,3,3,(1,.70,.58))
w=bpy.data.worlds.new("d"); S.world=w; bg=next(x for x in w.node_tree.nodes if x.type=="BACKGROUND"); bg.inputs[0].default_value=(.42,.34,.34,1); bg.inputs[1].default_value=.13
k=bpy.data.cameras.new("k"); ko=bpy.data.objects.new("k",k); S.collection.objects.link(ko); S.camera=ko; k.type="ORTHO"; k.ortho_scale=W; ko.location=(0,0,9)
r=S.render; r.engine="CYCLES"; c=S.cycles; c.device="CPU"; c.samples=orn; c.use_denoising=True; c.use_adaptive_sampling=True; c.adaptive_threshold=.02
r.resolution_x,r.resolution_y=en,by; S.view_settings.view_transform="AgX"; S.view_settings.look="AgX - Medium High Contrast"; S.view_settings.exposure=.3
import os; _k=os.environ.get("KES"); r.use_border=r.use_crop_to_border=bool(_k)
if _k: r.border_min_x,r.border_max_x,r.border_min_y,r.border_max_y=map(float,_k.split(","))
r.image_settings.file_format="PNG"; r.filepath=cikti; bpy.ops.render.render(write_still=True)
