import bpy,math,bmesh,random,sys
from mathutils import Vector,Euler
random.seed(4)
import os
DIK=bool(os.environ.get('DIK'))
W,H=(2.2,3.95) if DIK else (4.9,3.35)
D=2.6;CD=8.6;CZ=2.0
SITE='/home/claude/web-vitrudio-site/img/katalog/'
def lin(h): return tuple(((int(h[i:i+2],16)/255+.055)/1.055)**2.4 if int(h[i:i+2],16)>10 else int(h[i:i+2],16)/255/12.92 for i in(1,3,5))+(1,)
def ac():
    bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene; s.render.engine='CYCLES'
    w=bpy.data.worlds.new('w'); s.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(1,1,1,1); w.node_tree.nodes['Background'].inputs[1].default_value=.12
    return s
def hdri(ad='studio',guc=.6,don=0,gorunur=False):
    """Blender'la gelen CC0 ışık küresi: city courtyard forest interior night studio sunrise sunset. Metal ve cam yansımaları için."""
    w=bpy.context.scene.world; nt=w.node_tree; b=nt.nodes['Background']; f=os.path.join(bpy.utils.resource_path('LOCAL'),'datafiles/studiolights/world',ad+'.exr')
    t=nt.nodes.new('ShaderNodeTexEnvironment'); t.image=bpy.data.images.load(f); tc=nt.nodes.new('ShaderNodeTexCoord'); m=nt.nodes.new('ShaderNodeMapping'); m.inputs['Rotation'].default_value=(0,0,math.radians(don)); nt.links.new(tc.outputs['Generated'],m.inputs[0]); nt.links.new(m.outputs[0],t.inputs[0]); nt.links.new(t.outputs[0],b.inputs[0]); b.inputs[1].default_value=guc; w.cycles_visibility.camera=gorunur
def mal(h,p=.6,met=0,kat=0,kabart=0,olcek=60,oyna=0,em=0,sss=0,gec=0,ior=1.45,sheen=0):
    m=bpy.data.materials.new('m'); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']; I=b.inputs
    I['Base Color'].default_value=lin(h); I['Roughness'].default_value=p; I['Metallic'].default_value=met; I['Coat Weight'].default_value=kat; I['Coat Roughness'].default_value=.08
    I['Transmission Weight'].default_value=gec; I['IOR'].default_value=ior; I['Sheen Weight'].default_value=sheen
    if sss: I['Subsurface Weight'].default_value=sss; I['Subsurface Radius'].default_value=(.1,.06,.04)
    if em: I['Emission Color'].default_value=lin(h); I['Emission Strength'].default_value=em
    if kabart or oyna:
        tc=nt.nodes.new('ShaderNodeTexCoord'); n=nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=olcek; n.inputs['Detail'].default_value=6; nt.links.new(tc.outputs['Object'],n.inputs['Vector'])
        if kabart: bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=kabart; bp.inputs['Distance'].default_value=.01; nt.links.new(n.outputs[0],bp.inputs['Height']); nt.links.new(bp.outputs[0],I['Normal'])
        if oyna:
            n2=nt.nodes.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value=2.2; n2.inputs['Detail'].default_value=5; nt.links.new(tc.outputs['Object'],n2.inputs['Vector'])
            mx=nt.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; a=lin(h); mx.inputs[6].default_value=tuple(c*(1-oyna) for c in a[:3])+(1,); mx.inputs[7].default_value=tuple(min(1,c*(1+oyna)) for c in a[:3])+(1,); nt.links.new(n2.outputs[0],mx.inputs[0]); nt.links.new(mx.outputs[2],I['Base Color'])
    return m
def dugum(h1,h2,kind,olcek,p=.4,kat=0,bumpla=0,rot=0,kalinlik=.02,oran=(1,1)):
    """dama | karo | ahsap | cizgi; Object uzayında"""
    m=mal(h1,p,0,kat); nt=m.node_tree; b=nt.nodes['Principled BSDF']; tc=nt.nodes.new('ShaderNodeTexCoord'); mp=nt.nodes.new('ShaderNodeMapping'); mp.inputs['Rotation'].default_value=rot if isinstance(rot,tuple) else (0,0,rot); nt.links.new(tc.outputs['Object'],mp.inputs[0])
    if kind=='dama':
        t=nt.nodes.new('ShaderNodeTexChecker'); t.inputs['Scale'].default_value=olcek; t.inputs[1].default_value=lin(h1); t.inputs[2].default_value=lin(h2); mp.inputs['Location'].default_value=(.0011,.0013,.5/olcek); nt.links.new(mp.outputs[0],t.inputs[0]); nt.links.new(t.outputs[0],b.inputs['Base Color'])
    if kind=='karo':
        t=nt.nodes.new('ShaderNodeTexBrick'); t.offset=0; t.squash=1; t.inputs['Scale'].default_value=1; t.inputs['Brick Width'].default_value=olcek*oran[0]; t.inputs['Row Height'].default_value=olcek*oran[1]; t.inputs['Mortar Size'].default_value=olcek*kalinlik; t.inputs['Mortar Smooth'].default_value=.3; t.inputs['Bias'].default_value=0
        a=lin(h1); t.inputs[1].default_value=a; t.inputs[2].default_value=tuple(c*.86 for c in a[:3])+(1,); t.inputs[3].default_value=lin(h2); nt.links.new(mp.outputs[0],t.inputs[0]); nt.links.new(t.outputs[0],b.inputs['Base Color'])
        bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.5; bp.inputs['Distance'].default_value=.006; bp.invert=True; nt.links.new(t.outputs[1],bp.inputs['Height']); nt.links.new(bp.outputs[0],b.inputs['Normal'])
    if kind=='ahsap':
        mp.inputs['Scale'].default_value=(1,14,14) if not rot else (14,1,14); mp.inputs['Rotation'].default_value=(0,0,0)
        t=nt.nodes.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value=olcek; t.inputs['Detail'].default_value=9; t.inputs['Distortion'].default_value=.6; nt.links.new(mp.outputs[0],t.inputs[0])
        r=nt.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=.32; r.color_ramp.elements[1].position=.7; r.color_ramp.elements[0].color=lin(h2); r.color_ramp.elements[1].color=lin(h1); nt.links.new(t.outputs[0],r.inputs[0]); nt.links.new(r.outputs[0],b.inputs['Base Color'])
    return m
def ob(me,m,loc=(0,0,0),rot=(0,0,0),pah=0,yum=True,sub=0):
    o=bpy.data.objects.new('o',me); bpy.context.scene.collection.objects.link(o); o.location=loc; o.rotation_euler=rot
    if m: me.materials.append(m)
    if pah: b=o.modifiers.new('b','BEVEL'); b.width=pah; b.segments=4; b.limit_method='ANGLE'
    if sub: s=o.modifiers.new('s','SUBSURF'); s.levels=s.render_levels=sub
    if yum:
        for f in me.polygons: f.use_smooth=True
        if pah: o.modifiers.new('w','WEIGHTED_NORMAL')
    return o
def bmob(bm,*a,**k): me=bpy.data.meshes.new('n'); bm.to_mesh(me); bm.free(); return ob(me,*a,**k)
def kutu(m,x,y,z,w,d,h,pah=.01,rot=0,rx=0,ry=0):
    """z: taban"""
    bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1); bmesh.ops.scale(bm,vec=(w,d,h),verts=bm.verts); return bmob(bm,m,(x,y,z+h/2),(rx,ry,rot),pah)
def donel(m,x,y,z,prof,rot=(0,0,0),seg=96,ol=1):
    bm=bmesh.new(); R=[]
    for r,zz in prof: R.append([bm.verts.new((ol*r*math.cos(2*math.pi*i/seg),ol*r*math.sin(2*math.pi*i/seg),ol*zz)) for i in range(seg)] if r>1e-6 else [bm.verts.new((0,0,ol*zz))])
    for a,b in zip(R,R[1:]):
        for i in range(seg):
            j=(i+1)%seg
            if len(a)==1: bm.faces.new((a[0],b[i],b[j]))
            elif len(b)==1: bm.faces.new((a[i],b[0],a[j]))
            else: bm.faces.new((a[i],b[i],b[j],a[j]))
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces); o=bmob(bm,m,(x,y,z),rot)
    e=o.modifiers.new('e','EDGE_SPLIT'); e.split_angle=math.radians(38); return o
def sil(m,x,y,z,r,h,pah=.006,rot=(0,0,0),seg=96): return donel(m,x,y,z,[(0,0),(r-pah,0),(r,pah),(r,h-pah),(r-pah,h),(0,h)],rot,seg)
def yumak(m,x,y,z,r,sx=1,sy=1,sz=1,pur=0,rot=(0,0,0),seed=0):
    bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=5,radius=r)
    if pur:
        from mathutils import noise
        for v in bm.verts: n=v.co.normalized(); v.co+=n*r*pur*(noise.fractal(n*3.1+Vector((seed*7,seed,0)),1,2,5))
    o=bmob(bm,m,(x,y,z),rot); o.scale=(sx,sy,sz); return o
def boru(m,nok,r,tip='POLY',kapali=False,duz=0):
    cu=bpy.data.curves.new('c','CURVE'); cu.dimensions='3D'; cu.bevel_depth=r; cu.bevel_resolution=10; cu.use_fill_caps=True; cu.resolution_u=24
    if tip=='POLY': s=cu.splines.new('POLY'); s.points.add(len(nok)-1); [setattr(p,'co',(*n,1)) for p,n in zip(s.points,nok)]
    else:
        s=cu.splines.new('BEZIER'); s.bezier_points.add(len(nok)-1)
        for p,n in zip(s.bezier_points,nok): p.co=n; p.handle_left_type=p.handle_right_type='AUTO'
    s.use_cyclic_u=kapali; o=bpy.data.objects.new('c',cu); bpy.context.scene.collection.objects.link(o); cu.materials.append(m); 
    if tip=='POLY': s.use_smooth=True
    return o
def halka(m,x,y,z,R,r,rot=(0,0,0),parca=None):
    me=bpy.data.meshes.new('t'); bm=bmesh.new(); N,n=96,24; V=[[bm.verts.new(((R+r*math.cos(b))*math.cos(a),(R+r*math.cos(b))*math.sin(a),r*math.sin(b))) for b in [2*math.pi*j/n for j in range(n)]] for a in [2*math.pi*i/N for i in range(N)]]
    for i in range(N):
        for j in range(n):
            f=bm.faces.new((V[i][j],V[(i+1)%N][j],V[(i+1)%N][(j+1)%n],V[i][(j+1)%n]))
            if parca and (i%24) in range(9,15): f.material_index=1
    o=bmob(bm,m,(x,y,z),rot)
    if parca: o.data.materials.append(parca)
    return o
def isik(tip,x,y,z,guc,renk='#ffffff',boy=1,boy2=None,hedef=None,aci=60,yumusak=.5):
    l=bpy.data.lights.new('l',tip); l.energy=guc; l.color=lin(renk)[:3]
    if tip=='AREA': l.shape='RECTANGLE'; l.size=boy; l.size_y=boy2 or boy
    if tip=='SPOT': l.spot_size=math.radians(aci); l.spot_blend=yumusak; l.shadow_soft_size=boy
    if tip=='POINT': l.shadow_soft_size=boy
    o=bpy.data.objects.new('l',l); bpy.context.scene.collection.objects.link(o); o.location=(x,y,z); o.visible_camera=False
    if hedef: o.rotation_euler=(Vector(hedef)-Vector((x,y,z))).to_track_quat('-Z','Y').to_euler()
    return o
def oda(duvar,zemin,yan=None,tavan=None,genis=W,pervaz=None):
    """Önü açık oda. Ön kesit görüntünün kenarına oturur."""
    k=.3; g=genis
    kutu(zemin,0,D/2,-k,g+2*k,D,k,0); kutu(tavan or duvar,0,D/2,H,g+2*k,D,k,0)
    kutu(duvar,0,D+k/2,-k,g+2*k,k,H+2*k,0); 
    for s in(-1,1): kutu(yan or duvar,s*(g/2+k/2),D/2,-k,k,D,H+2*k,0)
    if pervaz: kutu(pervaz,0,D-.012,0,g,.024,.11,.006); [kutu(pervaz,s*(g/2-.012),D/2,0,.024,D,.11,.006) for s in(-1,1)]
SW=None
def site(slug,genis=3.8,z=.66,zd=.8,gd=1.7,cer=None,kal=.05,x=0,em=1.7,resim=None):
    """Duvardaki site: ışık veren düzlem. Görüntüde delik olur, altından video görünür."""
    global SW
    if DIK: genis,z,h=gd,zd,gd/.6; resim=resim or (slug and '/tmp/dik/'+slug+'-poster.png')
    else: h=genis*.625
    y=D-kal-.004
    if cer: kutu(cer,x,D-kal/2+.012,z-.03,genis+.06,kal-.02,h+.06,.006)
    me=bpy.data.meshes.new('s'); me.from_pydata([(x-genis/2,y,z),(x+genis/2,y,z),(x+genis/2,y,z+h),(x-genis/2,y,z+h)],[],[(0,1,2,3)]); me.uv_layers.new(); 
    for l,u in zip(me.uv_layers[0].data,[(0,0),(1,0),(1,1),(0,1)]): l.uv=u
    m=bpy.data.materials.new('site'); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); e=nt.nodes.new('ShaderNodeEmission'); o=nt.nodes.new('ShaderNodeOutputMaterial'); e.inputs[1].default_value=em; nt.links.new(e.outputs[0],o.inputs[0])
    if slug: t=nt.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(resim or SITE+(slug or '')+'.webp'); nt.links.new(t.outputs[0],e.inputs[0])
    else: e.inputs[0].default_value=lin('#f3ead9')
    SW=ob(me,m,yum=False); SW['site']=1; return (x,genis,z,h,y)
def cek(yol,px=900,orn=48,genis=W,poz=0.0,kontrast='None'):
    s=bpy.context.scene; c=bpy.data.cameras.new('k'); o=bpy.data.objects.new('k',c); s.collection.objects.link(o); s.camera=o
    o.location=(0,-CD,CZ); o.rotation_euler=(math.pi/2,0,0); c.sensor_fit='HORIZONTAL'; c.sensor_width=36; c.lens=36*CD/genis; c.shift_y=(H/2-CZ)/genis; c.clip_start=.1
    r=s.render; r.resolution_x=px; r.resolution_y=round(px*H/genis); r.image_settings.file_format='PNG'; r.image_settings.color_depth='8'; r.filepath=yol+'.png'
    s.cycles.samples=orn; s.cycles.use_adaptive_sampling=True; s.cycles.adaptive_threshold=.015; s.cycles.use_denoising=True; s.cycles.denoiser='OPENIMAGEDENOISE'; s.cycles.max_bounces=8; s.cycles.sample_clamp_indirect=6; s.cycles.caustics_reflective=False
    r.use_persistent_data=True; s.view_settings.view_transform='AgX'; s.view_settings.look='AgX - Medium High Contrast' if kontrast=='None' else kontrast; s.view_settings.exposure=poz
    bpy.ops.render.render(write_still=True)
    # maske
    ak=bpy.data.materials.new('ak'); ak.use_nodes=True; ak.node_tree.nodes.clear(); e=ak.node_tree.nodes.new('ShaderNodeEmission'); q=ak.node_tree.nodes.new('ShaderNodeOutputMaterial'); ak.node_tree.links.new(e.outputs[0],q.inputs[0]); e.inputs[0].default_value=(0,0,0,1); e.inputs[1].default_value=0
    be=ak.copy(); be.node_tree.nodes['Emission'].inputs[0].default_value=(1,1,1,1); be.node_tree.nodes['Emission'].inputs[1].default_value=1
    if SW:
        SW.data.materials[0]=be
        for x in list(s.collection.objects):
            if x.type in('MESH','CURVE') and x is not SW:
                for i in range(max(1,len(x.data.materials))):
                    if len(x.data.materials): x.data.materials[i]=ak
                    else: x.data.materials.append(ak)
            if x.type=='LIGHT': x.hide_render=True
        s.world.node_tree.nodes['Background'].inputs[1].default_value=0; s.view_settings.view_transform='Raw'; s.view_settings.look='None'; s.view_settings.exposure=0
        s.cycles.samples=24; s.cycles.use_denoising=False; s.cycles.max_bounces=0; r.filepath=yol+'-m.png'; bpy.ops.render.render(write_still=True)
    import json
    if SW:
        v=[SW.matrix_world@q.co for q in SW.data.vertices]; P=[]
        for p in v: t=CD/(CD+p.y); P.append(((p.x*t)/genis+.5,1-((CZ+(p.z-CZ)*t)/H)))
        json.dump({'x':P[0][0],'y':P[2][1],'w':P[1][0]-P[0][0],'h':P[0][1]-P[2][1],'oran':genis/H},open(yol+'.json','w'))

K=lambda w,d: d if DIK else w
def grup(fn,yatay,dikey,rot=0,rotd=None):
    """fn: orijinde kurulan eşya. yatay/dikey: (x,y,ölçek) ya da None"""
    y=dikey if DIK else yatay
    if not y: return
    once=set(bpy.context.scene.collection.objects); fn(); yeni=[o for o in bpy.context.scene.collection.objects if o not in once and o.parent is None]
    k=bpy.data.objects.new('g',None); bpy.context.scene.collection.objects.link(k); k.location=(y[0],y[1],y[3] if len(y)>3 else 0); k.scale=(y[2],)*3; k.rotation_euler=(0,0,math.radians(rotd if DIK and rotd is not None else rot))
    for o in yeni:
        o.parent=k
        if o.type=='LIGHT' and o.data.type!='SUN': o.data.energy*=y[2]**2
    return k
def pr(L,n=12):
    P=[L[0]]+L+[L[-1]]; R=[]
    for i in range(1,len(P)-2):
        for q in range(n):
            t=q/n; f=lambda a,b,c,d:.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3); R.append(tuple(f(*[P[i+j][e] for j in(-1,0,1,2)]) for e in(0,1)))
    return [(max(0,a),b) for a,b in R]+[L[-1]]
