"""Gök ve kepenk: bulutlar, güneş, ayın sekiz evresi, dükkân kepengi. python gok.py <bulut1|bulut2|gunes|ay0..7|kepenk> <örnek>"""
import sys; sys.path.insert(0,'/root/oda')
from lib import *
from math import *
from mathutils import noise
tur,orn=sys.argv[1],int(sys.argv[2]); s=ac(); c=bpy.data.cameras.new('k'); o=bpy.data.objects.new('k',c); s.collection.objects.link(o); s.camera=o; c.type='ORTHO'; c.sensor_fit='HORIZONTAL'
N=s.world.node_tree.nodes['Background'].inputs
if tur.startswith('bulut'):
    q=random.Random(3 if tur=='bulut1' else 11); GW,HH,px=4,1.9,520; bm=bmesh.new()
    T=[(-1.15,.0,.34),(-.62,.18,.5),(0,.34,.62),(.62,.16,.5),(1.12,0,.36),(.3,-.02,.5),(-.32,-.04,.5)] if tur=='bulut1' else [(-1.0,0,.3),(-.42,.2,.48),(.22,.08,.42),(.72,.0,.32),(1.2,-.04,.22),(-.1,-.04,.42)]
    for x,z,r in T:
        b=bmesh.new(); bmesh.ops.create_icosphere(b,subdivisions=4,radius=r); [setattr(v,'co',Vector((v.co.x+x,v.co.y*.8+q.uniform(-.1,.1),max(-.16,v.co.z+z)))) for v in b.verts]; me=bpy.data.meshes.new('q'); b.to_mesh(me); b.free(); bm.from_mesh(me)
    m=bmob(bm,mal('#ffffff',.95,sss=.4,kabart=.0)); r=m.modifiers.new('r','REMESH'); r.mode='VOXEL'; r.voxel_size=.03; r.use_smooth_shade=True; k=m.modifiers.new('k','SMOOTH'); k.iterations=14; k.factor=.6
    N[0].default_value=(.72,.84,1,1); N[1].default_value=.9; g=isik('SUN',0,0,5,3.2,'#fff2dc'); g.data.angle=.2; g.rotation_euler=(radians(42),radians(-34),0); o.location=(0,-10,.32)
elif tur=='gunes':
    GW,HH,px=2.2,2.2,240; m=mal('#ffc22e',.6,em=.55,sss=.3); yumak(m,0,0,0,1); N[0].default_value=(1,.9,.7,1); N[1].default_value=.8; g=isik('SUN',0,0,5,2.2,'#fff0c0'); g.rotation_euler=(radians(48),radians(-30),0); o.location=(0,-10,0)
elif tur.startswith('ay'):
    e=int(tur[2]); GW,HH,px=2.2,2.2,240; bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=7,radius=1); q=random.Random(5); K=[(Vector((q.gauss(0,1),q.gauss(0,1),q.gauss(0,1))).normalized(),q.uniform(.07,.3)) for _ in range(46)]
    for v in bm.verts:
        n=v.co.normalized(); h=noise.fractal(n*3,1,2,5)*.012
        for k,r in K:
            d=(n-k).length/r
            if d<1.25: h+=r*(.07*(d*d-1) if d<1 else .016*(1.25-d)/.25)
        v.co=n*(1+h)
    bmob(bm,mal('#f3ecd9',.9,oyna=.16)); N[0].default_value=(.35,.45,.8,1); N[1].default_value=.09; f=2*pi*e/8  # 0 yeni ay, 4 dolunay
    g=isik('SUN',0,0,5,4.2,'#fff6e0'); g.data.angle=.02; d=Vector((-sin(f),-cos(f) and cos(f),-.12)); g.rotation_euler=Vector((-sin(f),-cos(f)*1.0,-.1)).to_track_quat('-Z','Y').to_euler() if False else Vector((-sin(f),(-cos(f)),-.1)).to_track_quat('-Z','Y').to_euler(); o.location=(0,-10,0)
else:
    GW,HH,px=4.9,3.35,640; GA=mal('#c9c9c6',.42,.35,kabart=.12,olcek=18,oyna=.1); n=23; h=3.12/n
    for i in range(n):
        bm=bmesh.new(); P=[(-.0,0),(-.045,.18),(-.06,.5),(-.045,.82),(0,.97),(.012,1)]; G=[[bm.verts.new((x,y,(z)*h)) for x in(-2.45,2.45)] for y,z in P]
        [bm.faces.new((a[0],a[1],b[1],b[0])) for a,b in zip(G,G[1:])]; bmob(bm,GA,(0,0,.23+i*h))
    kutu(mal('#b4b4b1',.4,.4),0,-.05,.0,4.9,.12,.23,.02); kutu(mal('#3c3a38',.5),0,-.13,.08,.62,.05,.07,.02); sil(mal('#c9a24a',.25,1),1.3,-.12,.115,.05,.03,.004,(radians(90),0,0))
    for x in(-2.41,2.41): kutu(mal('#5b5854',.5,.3),x,-.1,0,.1,.2,3.4,.01)
    N[0].default_value=(1,1,1,1); N[1].default_value=.5; isik('AREA',0,-2.2,4.6,190,'#fff6e8',4,.8,hedef=(0,0,1.6)); o.location=(0,-10,HH/2)
c.ortho_scale=GW; o.rotation_euler=(pi/2,0,0); r=s.render; r.resolution_x=px; r.resolution_y=round(px*HH/GW); r.film_transparent=True; r.image_settings.color_mode='RGBA'; r.filepath=f'/root/oda/s/{tur}.png'; s.cycles.samples=orn; s.cycles.use_denoising=True; s.view_settings.view_transform='AgX' if tur!='gunes' else 'Standard'; s.view_settings.look='AgX - Medium High Contrast' if tur!='gunes' else 'None'; s.view_settings.exposure=.5 if tur.startswith('bulut') else .3 if tur[:2]=='ay' else 0
bpy.ops.render.render(write_still=True)
