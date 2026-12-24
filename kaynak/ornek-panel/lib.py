import bpy, math, random
from mathutils import Vector, Matrix, noise
import numpy as np
def reset(w,h,spp=48,world=(0.01,0.004,0.006),ws=1.0,exposure=0,look='AgX - Medium High Contrast',blur=False):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s=bpy.context.scene
    s.render.engine='CYCLES'; s.cycles.device='CPU'; s.cycles.samples=spp
    s.cycles.use_adaptive_sampling=True; s.cycles.adaptive_threshold=.02
    s.cycles.use_denoising=True; s.cycles.denoiser='OPENIMAGEDENOISE'
    s.cycles.max_bounces=6; s.cycles.diffuse_bounces=3; s.cycles.glossy_bounces=4; s.cycles.transmission_bounces=6
    s.cycles.caustics_reflective=False; s.cycles.caustics_refractive=False
    s.cycles.sample_clamp_indirect=4
    s.render.use_persistent_data=True
    s.render.resolution_x=w; s.render.resolution_y=h
    s.view_settings.view_transform='AgX'
    try: s.view_settings.look=look
    except Exception as e: print(e)
    s.view_settings.exposure=exposure
    s.render.use_motion_blur=blur; s.render.motion_blur_shutter=.45
    s.render.image_settings.file_format='PNG'
    wd=bpy.data.worlds.new('w'); s.world=wd; wd.use_nodes=True
    bg=wd.node_tree.nodes.get('Background') or wd.node_tree.nodes.new('ShaderNodeBackground')
    out=wd.node_tree.nodes.get('World Output') or wd.node_tree.nodes.new('ShaderNodeOutputWorld')
    wd.node_tree.links.new(bg.outputs[0],out.inputs[0])
    bg.inputs[0].default_value=(*world,1); bg.inputs[1].default_value=ws
    return s
def cam(loc,look,lens=70,fstop=None,focus=None):
    c=bpy.data.cameras.new('c'); o=bpy.data.objects.new('c',c); bpy.context.scene.collection.objects.link(o)
    o.location=loc; d=Vector(look)-Vector(loc); o.rotation_euler=d.to_track_quat('-Z','Y').to_euler(); c.lens=lens
    if fstop: c.dof.use_dof=True; c.dof.aperture_fstop=fstop; c.dof.focus_distance=(Vector(focus or look)-Vector(loc)).length
    bpy.context.scene.camera=o; return o
def area(loc,look,size,power,color=(1,1,1),sy=None):
    l=bpy.data.lights.new('a','AREA'); l.energy=power; l.color=color; l.size=size
    if sy: l.shape='RECTANGLE'; l.size_y=sy
    o=bpy.data.objects.new('a',l); bpy.context.scene.collection.objects.link(o); o.location=loc
    o.rotation_euler=(Vector(look)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); return o
def point(loc,power,color,r=.05):
    l=bpy.data.lights.new('p','POINT'); l.energy=power; l.color=color; l.shadow_soft_size=r
    o=bpy.data.objects.new('p',l); bpy.context.scene.collection.objects.link(o); o.location=loc; return o
def mat(name,color,rough=.5,metal=0,**k):
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree
    p=nt.nodes.get('Principled BSDF'); p.inputs['Base Color'].default_value=(*color,1); p.inputs['Roughness'].default_value=rough; p.inputs['Metallic'].default_value=metal
    for a,b in k.items():
        n=a.replace('_',' ')
        if n in p.inputs: p.inputs[n].default_value=b
        else: print('no input',n)
    return m
def bump(m,scale=200,strength=.15,dist=.01,detail=4,kind='noise',coord='Object',stretch=None):
    nt=m.node_tree; p=nt.nodes['Principled BSDF']
    tc=nt.nodes.new('ShaderNodeTexCoord'); mp=nt.nodes.new('ShaderNodeMapping'); nt.links.new(tc.outputs[coord],mp.inputs[0])
    if stretch: mp.inputs['Scale'].default_value=stretch
    if kind=='noise': t=nt.nodes.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value=scale; t.inputs['Detail'].default_value=detail
    elif kind=='wave': t=nt.nodes.new('ShaderNodeTexWave'); t.inputs['Scale'].default_value=scale; t.inputs['Distortion'].default_value=.3
    else: t=nt.nodes.new('ShaderNodeTexVoronoi'); t.inputs['Scale'].default_value=scale
    nt.links.new(mp.outputs[0],t.inputs['Vector'])
    b=nt.nodes.new('ShaderNodeBump'); b.inputs['Strength'].default_value=strength; b.inputs['Distance'].default_value=dist
    o=t.outputs.get('Fac') or t.outputs.get('Factor') or t.outputs[0]
    nt.links.new(o,b.inputs['Height'])
    prev=p.inputs['Normal'].links
    if prev: nt.links.new(prev[0].from_socket,b.inputs['Normal'])
    nt.links.new(b.outputs[0],p.inputs['Normal']); return t
def emis(name,color,s):
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear()
    e=nt.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value=(*color,1); e.inputs[1].default_value=s
    o=nt.nodes.new('ShaderNodeOutputMaterial'); nt.links.new(e.outputs[0],o.inputs[0]); return m
def mesh(name,v,f,m=None,smooth=True,col=None):
    me=bpy.data.meshes.new(name); me.from_pydata([tuple(x) for x in v],[],f); me.update()
    if smooth: me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    o=bpy.data.objects.new(name,me); (col or bpy.context.scene.collection).objects.link(o)
    if m: me.materials.append(m)
    return o
def box(name,sx,sy,sz,m,loc=(0,0,0),bev=.01,seg=3):
    x,y,z=sx/2,sy/2,sz/2
    v=[(-x,-y,-z),(x,-y,-z),(x,y,-z),(-x,y,-z),(-x,-y,z),(x,-y,z),(x,y,z),(-x,y,z)]
    f=[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]
    o=mesh(name,v,f,m,smooth=True); o.location=loc
    if bev:
        b=o.modifiers.new('b','BEVEL'); b.width=bev; b.segments=seg; b.limit_method='ANGLE'; b.harden_normals=True
    return o
def lathe(name,prof,m,n=96,loc=(0,0,0),fn=None):
    v=[];f=[];k=len(prof)
    for i in range(n):
        a=2*math.pi*i/n
        for j,(r,z) in enumerate(prof):
            if fn: r,z=fn(a,r,z,j)
            v.append((r*math.cos(a),r*math.sin(a),z))
    for i in range(n):
        for j in range(k-1):
            a=i*k+j;b=((i+1)%n)*k+j
            f.append((a,b,b+1,a+1))
    o=mesh(name,v,f,m); o.location=loc; return o
def tube(name,pts,rad,m,n=10,cap=True):
    pts=[Vector(p) for p in pts]; v=[];f=[]
    N=len(pts); up=Vector((.1,.2,1)).normalized()
    for i,p in enumerate(pts):
        t=(pts[min(i+1,N-1)]-pts[max(i-1,0)]).normalized()
        s=t.cross(up)
        if s.length<1e-3: s=t.cross(Vector((1,0,0)))
        s.normalize(); u=s.cross(t); r=rad(i/(N-1)) if callable(rad) else rad
        for j in range(n):
            a=2*math.pi*j/n; v.append(p+(s*math.cos(a)+u*math.sin(a))*r)
    for i in range(N-1):
        for j in range(n): f.append((i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j))
    if cap: f.append(tuple(range(n))[::-1]); f.append(tuple((N-1)*n+j for j in range(n)))
    return mesh(name,v,f,m)
def smooth_path(P,n):
    P=[Vector(p) for p in P]; out=[]
    Q=[P[0]*2-P[1]]+P+[P[-1]*2-P[-2]]
    seg=len(P)-1
    for k in range(n):
        t=k/(n-1)*seg; i=min(int(t),seg-1); u=t-i; a,b,c,d=Q[i:i+4]
        out.append(.5*((2*b)+(c-a)*u+(2*a-5*b+4*c-d)*u*u+(-a+3*b-3*c+d)*u**3))
    return out
def strip(name,path,wdir,width,m,thick=.008,obj=None,nw=6,cup=0):
    """path: noktalar; wdir: nokta başına genişlik yönü"""
    v=[];f=[];N=len(path)
    for i,p in enumerate(path):
        t=(path[min(i+1,N-1)]-path[max(i-1,0)]).normalized(); w=Vector(wdir[i]) if isinstance(wdir,list) else Vector(wdir)
        w=(w-t*w.dot(t)).normalized(); nn=t.cross(w); wd=width(i/(N-1)) if callable(width) else width
        for j in range(nw+1):
            q=j/nw*2-1; v.append(p+w*q*wd/2+nn*cup*(q*q-.5)*wd)
    for i in range(N-1):
        for j in range(nw): a=i*(nw+1)+j; f.append((a,a+1,a+nw+2,a+nw+1))
    o=mesh(name,v,f,m)
    if thick:
        s=o.modifiers.new('s','SOLIDIFY'); s.thickness=thick; s.offset=0
    return o
def render(path):
    bpy.context.scene.render.filepath=path; bpy.ops.render.render(write_still=True)
def ease(x): x=max(0,min(1,x)); return x*x*(3-2*x)
def eo(x): x=max(0,min(1,x)); return 1-(1-x)**3
def ei(x): x=max(0,min(1,x)); return x**3
