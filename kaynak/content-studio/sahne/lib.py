import bpy, math, numpy as np
from mathutils import Vector
PHI=(1+5**.5)/2
def yeni():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc=bpy.context.scene; sc.render.engine='CYCLES'; c=sc.cycles
    c.device='CPU'; c.use_adaptive_sampling=True; c.adaptive_threshold=.03; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'
    c.max_bounces=10; c.glossy_bounces=6; c.transmission_bounces=10; c.diffuse_bounces=3; c.caustics_reflective=False; c.caustics_refractive=False; c.blur_glossy=.6
    c.sample_clamp_indirect=4
    sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'
    w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.02,.006,.008,1); w.node_tree.nodes['Background'].inputs[1].default_value=.25
    return sc
class M:
    def __init__(s,ad):
        s.m=bpy.data.materials.new(ad); s.m.use_nodes=True; s.t=s.m.node_tree; s.n=s.t.nodes; s.b=s.n['Principled BSDF']
    def set(s,**k):
        for a,v in k.items(): s.b.inputs[a.replace('_',' ')].default_value=v
        return s
    def nd(s,tip,**k):
        x=s.n.new(tip)
        for a,v in k.items():
            if a in x.inputs: x.inputs[a].default_value=v
            else: setattr(x,a,v)
        return x
    def l(s,a,b): s.t.links.new(a,b)
    def ramp(s,fac,pts):
        r=s.nd('ShaderNodeValToRGB'); e=r.color_ramp.elements
        while len(e)<len(pts): e.new(.5)
        for q,(p,c) in zip(e,pts): q.position=p; q.color=(*c,1) if len(c)==3 else c
        s.l(fac,r.inputs[0]); return r
def kadife(renk=(.030,.0014,.0052),parlak=(.62,.085,.15),koyu=1.0):
    m=M('kadife'); m.set(Roughness=.85,Sheen_Weight=1.0,Sheen_Roughness=.27,Specular_IOR_Level=.08)
    tc=m.nd('ShaderNodeTexCoord')
    n1=m.nd('ShaderNodeTexNoise',Scale=1.7,Detail=5.,Roughness=.62,Distortion=.6); m.l(tc.outputs['Object'],n1.inputs['Vector'])
    r=m.ramp(n1.outputs['Fac'],[(.3,tuple(c*.62*koyu for c in renk)),(.72,tuple(c*1.15*koyu for c in renk))]); m.l(r.outputs[0],m.b.inputs['Base Color'])
    r2=m.ramp(n1.outputs['Fac'],[(.3,tuple(c*.38*koyu for c in parlak)),(.75,tuple(c*.8*koyu for c in parlak))]); m.l(r2.outputs[0],m.b.inputs['Sheen Tint'])
    n2=m.nd('ShaderNodeTexNoise',Scale=230.,Detail=2.); m.l(tc.outputs['Object'],n2.inputs['Vector'])
    n3=m.nd('ShaderNodeTexNoise',Scale=9.,Detail=6.,Roughness=.7); m.l(tc.outputs['Object'],n3.inputs['Vector'])
    b1=m.nd('ShaderNodeBump',Strength=.35,Distance=.004); m.l(n2.outputs['Fac'],b1.inputs['Height'])
    b2=m.nd('ShaderNodeBump',Strength=.3,Distance=.03); m.l(n3.outputs['Fac'],b2.inputs['Height']); m.l(b1.outputs[0],b2.inputs['Normal']); m.l(b2.outputs[0],m.b.inputs['Normal'])
    return m.m
def altin(rough=.2,renk=(.80,.55,.29)):
    m=M('altin'); m.set(Base_Color=(*renk,1),Metallic=1.,Roughness=rough)
    tc=m.nd('ShaderNodeTexCoord'); n=m.nd('ShaderNodeTexNoise',Scale=14.,Detail=6.,Roughness=.7); m.l(tc.outputs['Object'],n.inputs['Vector'])
    r=m.ramp(n.outputs['Fac'],[(.3,(rough*.7,)*3),(.75,(rough*1.7,)*3)]); m.l(r.outputs[0],m.b.inputs['Roughness'])
    return m.m
def mermer(acik=(.17,.085,.058),koyu=(.030,.012,.010),damar=(.60,.42,.28),sc=.62,rough=.13):
    m=M('mermer'); m.set(Roughness=rough,Specular_IOR_Level=.5,Coat_Weight=.35,Coat_Roughness=.05)
    tc=m.nd('ShaderNodeTexCoord'); mp=m.nd('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(sc,sc,sc); mp.inputs['Rotation'].default_value=(.4,.3,.6); m.l(tc.outputs['Object'],mp.inputs[0])
    d=m.nd('ShaderNodeTexNoise',Scale=1.6,Detail=8.,Roughness=.6); m.l(mp.outputs[0],d.inputs['Vector'])
    ad=m.nd('ShaderNodeVectorMath',operation='MULTIPLY_ADD'); m.l(d.outputs['Color'],ad.inputs[0]); ad.inputs[1].default_value=(1.5,)*3; m.l(mp.outputs[0],ad.inputs[2])
    v=m.nd('ShaderNodeTexVoronoi',feature='DISTANCE_TO_EDGE',Scale=1.15); m.l(ad.outputs[0],v.inputs['Vector'])
    vn=m.ramp(v.outputs['Distance'],[(0,(1,1,1)),(.022,(.35,)*3),(.07,(0,0,0))])
    v2=m.nd('ShaderNodeTexVoronoi',feature='DISTANCE_TO_EDGE',Scale=2.3); m.l(ad.outputs[0],v2.inputs['Vector'])
    vn2=m.ramp(v2.outputs['Distance'],[(0,(.16,)*3),(.02,(0,0,0))])
    b=m.nd('ShaderNodeTexNoise',Scale=2.2,Detail=9.,Roughness=.65,Distortion=.8); m.l(mp.outputs[0],b.inputs['Vector'])
    base=m.ramp(b.outputs['Fac'],[(.32,koyu),(.7,acik)])
    x=m.nd('ShaderNodeMix',data_type='RGBA'); m.l(vn.outputs[0],x.inputs[0]); m.l(base.outputs[0],x.inputs[6]); x.inputs[7].default_value=(*damar,1)
    y=m.nd('ShaderNodeMix',data_type='RGBA'); m.l(vn2.outputs[0],y.inputs[0]); m.l(x.outputs[2],y.inputs[6]); y.inputs[7].default_value=(*damar,1)
    m.l(y.outputs[2],m.b.inputs['Base Color']); return m.m
def cam_mat(renk=(1,.93,.88),rough=0.,ior=1.46):
    m=M('cam'); m.set(Base_Color=(*renk,1),Roughness=rough,IOR=ior,Transmission_Weight=1.)
    lp=m.nd('ShaderNodeLightPath'); tr=m.nd('ShaderNodeBsdfTransparent'); tr.inputs[0].default_value=(*[c**.5 for c in renk],1); mx=m.nd('ShaderNodeMixShader')
    m.l(lp.outputs['Is Shadow Ray'],mx.inputs[0]); m.l(m.b.outputs[0],mx.inputs[1]); m.l(tr.outputs[0],mx.inputs[2]); m.l(mx.outputs[0],m.n['Material Output'].inputs[0]); return m.m
def duz(renk,rough=.4,metal=0.,**k):
    m=M('d'); m.set(Base_Color=(*renk,1),Roughness=rough,Metallic=metal,**k); return m.m
def gorsel_mat(yol,parlak=.0,rough=.25,emis=.9):
    m=M('g'); im=m.nd('ShaderNodeTexImage'); im.image=bpy.data.images.load(yol); im.extension='EXTEND'
    m.set(Roughness=rough); m.l(im.outputs[0],m.b.inputs['Base Color']); m.l(im.outputs[0],m.b.inputs['Emission Color']); m.b.inputs['Emission Strength'].default_value=emis
    return m.m
def ekle(ad,me,mat,smooth=True):
    ob=bpy.data.objects.new(ad,me); bpy.context.scene.collection.objects.link(ob)
    if mat: me.materials.append(mat)
    if smooth and hasattr(me,'polygons'): me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    return ob
def mesh(ad,v,f,mat,smooth=True):
    me=bpy.data.meshes.new(ad); me.from_pydata([tuple(map(float,p)) for p in v],[],f); me.update(); return ekle(ad,me,mat,smooth)
def kumas(dosya,mat,loc=(0,0,0),rot=(0,0,0),scale=(1,1,1),sub=1):
    d=np.load(f'r/{dosya}.npz'); ob=mesh('k',d['v'],d['f'].tolist(),mat); ob.location=loc; ob.rotation_euler=rot; ob.scale=scale
    s=ob.modifiers.new('s','SUBSURF'); s.levels=s.render_levels=sub; return ob
def tup(pts,r,mat,kapali=False,rs=None,res=4):
    cu=bpy.data.curves.new('t','CURVE'); cu.dimensions='3D'; cu.bevel_depth=r; cu.bevel_resolution=res; cu.use_fill_caps=True
    s=cu.splines.new('POLY'); s.points.add(len(pts)-1); s.use_cyclic_u=kapali
    for i,p in enumerate(pts): s.points[i].co=(*map(float,p),1); s.points[i].radius=1 if rs is None else float(rs[i])
    s.use_smooth=True
    return ekle('t',cu,mat)
def kutu(olcu,mat,loc=(0,0,0),rot=(0,0,0),pah=.01,seg=3):
    bpy.ops.mesh.primitive_cube_add(size=1); o=bpy.context.object; o.scale=olcu; bpy.ops.object.transform_apply(scale=True)
    o.location=loc; o.rotation_euler=rot
    if pah: b=o.modifiers.new('b','BEVEL'); b.width=pah; b.segments=seg; b.limit_method='ANGLE'
    o.data.materials.append(mat); o.data.polygons.foreach_set('use_smooth',[True]*6); 
    n=o.modifiers.new('n','WEIGHTED_NORMAL'); return o
def torna(profil,mat,loc=(0,0,0),n=128,rot=(0,0,0)):
    p=np.array(profil,float); a=np.linspace(0,2*math.pi,n,endpoint=False); k=len(p)
    v=[(r*math.cos(t),r*math.sin(t),z) for t in a for r,z in p]
    f=[(i*k+j,((i+1)%n)*k+j,((i+1)%n)*k+j+1,i*k+j+1) for i in range(n) for j in range(k-1)]
    o=mesh('l',v,f,mat); o.location=loc; o.rotation_euler=rot; return o
def silindir(r,h,mat,loc=(0,0,0),pah=.03,n=160,rot=(0,0,0)):
    q=[(0,0)]+[(r-pah+pah*math.sin(t),pah-pah*math.cos(t)) for t in np.linspace(0,math.pi/2,7)]+[(r-pah+pah*math.cos(t),h-pah+pah*math.sin(t)) for t in np.linspace(0,math.pi/2,7)]+[(0,h)]
    return torna(q,mat,loc,n,rot)
def halka(R,r,mat,loc=(0,0,0),rot=(0,0,0),n=200):
    a=np.linspace(0,2*math.pi,n,endpoint=False); o=tup([(R*math.cos(t),R*math.sin(t),0) for t in a],r,mat,True,res=6); o.location=loc; o.rotation_euler=rot; return o
def isik(loc,hedef,guc,boy=(2,2),renk=(1,.86,.70),ad='i',yayil=math.pi):
    L=bpy.data.lights.new(ad,'AREA'); L.shape='RECTANGLE'; L.size,L.size_y=boy; L.energy=guc; L.color=renk; L.spread=yayil
    o=bpy.data.objects.new(ad,L); bpy.context.scene.collection.objects.link(o); o.location=loc
    o.rotation_euler=(Vector(hedef)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); return o
def kamera(loc,hedef,mm=50,f=None,odak=None,kay=(0,0)):
    c=bpy.data.cameras.new('c'); c.lens=mm; c.shift_x,c.shift_y=kay; o=bpy.data.objects.new('c',c); bpy.context.scene.collection.objects.link(o)
    o.location=loc; o.rotation_euler=(Vector(hedef)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
    if f: c.dof.use_dof=True; c.dof.aperture_fstop=f; c.dof.focus_distance=(Vector(odak or hedef)-Vector(loc)).length
    bpy.context.scene.camera=o; return o
def cek(yol,w,h,s=64,exp=0.):
    sc=bpy.context.scene; r=sc.render; r.resolution_x,r.resolution_y=w,h; r.resolution_percentage=100; sc.cycles.samples=s; sc.view_settings.exposure=exp
    r.image_settings.file_format='PNG'; r.filepath=yol; bpy.ops.render.render(write_still=True)
