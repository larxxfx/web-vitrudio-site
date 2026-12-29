import sys,math,random; sys.path.insert(0,'/home/claude/web-vitrudio-site/.claude/skills/blender-studyo/scripts')
import bpy,bmesh,studyo as s
from mathutils import Vector,noise
W=int(sys.argv[1]) if len(sys.argv)>1 else 420; ORN=int(sys.argv[2]) if len(sys.argv)>2 else 32; hangi=sys.argv[3].split(',') if len(sys.argv)>3 else None
RENK={'cilek':('#E4556A','#8E1226'),'mersin':('#6B62A8','#2A2350'),'kayisi':('#F29A3E','#C45A12'),'limon':('#F0DF6A','#9DB23A'),'kaymak':('#FBF1DF','#E9D3A8')}
s.temiz_sahne(); sc=bpy.context.scene
def lin(h): return tuple(((int(h[i:i+2],16)/255+.055)/1.055)**2.4 for i in(1,3,5))+(1,)
def topak(tohum):
    bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=7,radius=1)
    o=Vector((tohum*7.3,tohum*3.1,tohum*1.7))
    for v in bm.verts:
        p=v.co.normalized(); z=p.z
        r=1.0
        r+=.05*noise.noise(p*1.6+o)
        # kaşık izi: yatay sürükleme çizgileri
        r+=.030*noise.noise(Vector((p.x*2.2,p.y*2.2,p.z*15))+o)
        r+=.022*noise.fractal(p*7+o,1.0,2.0,4)
        q=p.copy()*r
        # alt etek: ekvatorun altında dışa taşan pürüzlü kenar
        if z<-.18:
            t=min(1,(-.18-z)/.3); a=math.atan2(p.y,p.x)
            tas=.13+.10*noise.noise(Vector((math.cos(a)*2.4,math.sin(a)*2.4,3))+o)+.05*noise.noise(p*11+o)
            rr=math.hypot(q.x,q.y); hed=1.0+tas*math.sin(min(1,t)*math.pi)**.7
            if rr>1e-4: k=hed/rr*(1-.35*max(0,t-.55)); q.x*=k; q.y*=k
            q.z=-.18-(.34+.10*noise.noise(Vector((math.cos(a)*3,math.sin(a)*3,9))+o))*t
        v.co=q
    m=bpy.data.meshes.new('top'); bm.to_mesh(m); bm.free()
    for p in m.polygons: p.use_smooth=True
    ob=bpy.data.objects.new('top',m); sc.collection.objects.link(ob); return ob
def mal(ad,a,b):
    m=bpy.data.materials.new(ad); nt=m.node_tree; n=nt.nodes; l=nt.links; bs=n['Principled BSDF']
    tc=n.new('ShaderNodeTexCoord'); nz=n.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=3.2; nz.inputs['Detail'].default_value=8; nz.inputs['Distortion'].default_value=1.2
    cr=n.new('ShaderNodeValToRGB'); cr.color_ramp.elements[0].position=.60 if ad!='kaymak' else .5; cr.color_ramp.elements[0].color=lin(a); cr.color_ramp.elements[1].position=.76; cr.color_ramp.elements[1].color=lin(b)
    l.new(tc.outputs['Object'],nz.inputs['Vector']); l.new(nz.outputs['Fac'],cr.inputs['Fac']); l.new(cr.outputs['Color'],bs.inputs['Base Color'])
    n2=n.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value=34; n2.inputs['Detail'].default_value=9; bp=n.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.42; bp.inputs['Distance'].default_value=.05
    l.new(tc.outputs['Object'],n2.inputs['Vector']); l.new(n2.outputs['Fac'],bp.inputs['Height']); l.new(bp.outputs['Normal'],bs.inputs['Normal'])
    bs.inputs['Roughness'].default_value=.46; bs.inputs['Subsurface Weight'].default_value=.35; bs.inputs['Subsurface Radius'].default_value=(.35,.2,.14); bs.inputs['Subsurface Scale'].default_value=.18; bs.inputs['Coat Weight'].default_value=.18; bs.inputs['Coat Roughness'].default_value=.25
    return m
def kulah():
    bm=bmesh.new(); N,M=360,240; H=3.1; R=.93; vs=[]
    for j in range(M+1):
        t=j/M; z=-H*(1-t); r=.10+(R-.10)*t; row=[]
        for i in range(N):
            a=2*math.pi*i/N
            u=(a/(2*math.pi)*13+t*6.5)%1; v=(a/(2*math.pi)*13-t*6.5)%1
            g=lambda x: math.exp(-((min(x,1-x))/.075)**2)
            k=.030*max(g(u),g(v))*(.35+.65*t)+.008*noise.noise(Vector((math.cos(a)*3,math.sin(a)*3,z*2)))
            if t>.93: k+=.035*math.sin((t-.93)/.07*math.pi/2)
            row.append(bm.verts.new(((r+k)*math.cos(a),(r+k)*math.sin(a),z)))
        vs.append(row)
    for j in range(M):
        for i in range(N): bm.faces.new((vs[j][i],vs[j][(i+1)%N],vs[j+1][(i+1)%N],vs[j+1][i]))
    bm.faces.new(list(reversed(vs[0])))
    m=bpy.data.meshes.new('kulah'); bm.to_mesh(m); bm.free()
    for p in m.polygons: p.use_smooth=True
    ob=bpy.data.objects.new('kulah',m); sc.collection.objects.link(ob); return ob
# ışık
def isik(ad,yer,boy,guc,renk=(1,1,1)):
    d=bpy.data.lights.new(ad,'AREA'); d.shape='DISK'; d.size=boy; d.energy=guc; d.color=renk; o=bpy.data.objects.new(ad,d); o.location=yer; sc.collection.objects.link(o)
    o.rotation_euler=(Vector((0,0,0))-Vector(yer)).to_track_quat('-Z','Y').to_euler()
isik('ana',(-4.5,-5,6),3.5,900,(1,.97,.92)); isik('dolgu',(6,-4,1.5),6,220,(.95,.97,1)); isik('arka',(3,6,5),3,520)
w=sc.world or bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(1,1,1,1); w.node_tree.nodes['Background'].inputs[1].default_value=.42
c=bpy.data.cameras.new('k'); co=bpy.data.objects.new('k',c); sc.collection.objects.link(co); sc.camera=co; c.type='PERSP'; c.lens=110
sc.render.engine='CYCLES'; sc.cycles.samples=ORN; sc.cycles.use_denoising=True; sc.render.film_transparent=True; sc.render.image_settings.file_format='PNG'; sc.render.image_settings.color_mode='RGBA'; sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'; sc.view_settings.exposure=.35
def cek(ad,hedef,uz,gx,gy):
    co.location=(0,-uz,hedef+uz*.10); co.rotation_euler=(Vector((0,0,hedef))-co.location).to_track_quat('-Z','Y').to_euler()
    c.sensor_width=36; c.lens=36*uz/gx  # yatay kadraj gx birim
    sc.render.resolution_x=W; sc.render.resolution_y=int(W*gy/gx); sc.render.filepath=f'cikti/{ad}.png'; bpy.ops.render.render(write_still=True); print(ad,flush=True)
if not hangi or 'kulah' in hangi:
    k=kulah(); m=s.malzeme('kulah','#D9933F',puruz=.55); k.data.materials.append(m); b=m.node_tree.nodes['Principled BSDF']; b.inputs['Subsurface Weight'].default_value=.15; b.inputs['Subsurface Scale'].default_value=.05
    cek('kulah',-1.55,14,2.6,4.0); bpy.data.objects.remove(k)
for i,(ad,(a,b)) in enumerate(RENK.items()):
    if hangi and ad not in hangi: continue
    t=topak(i+1); t.data.materials.append(mal(ad,a,b)); cek('top-'+ad,.2,14,2.6,2.2); bpy.data.objects.remove(t)
