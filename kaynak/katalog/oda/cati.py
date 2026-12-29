import sys; sys.path.insert(0,'/root/oda')
from lib import *
from math import *
from mathutils import noise
tur,px,orn=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); s=ac(); GW=float(sys.argv[4]) if len(sys.argv)>4 else 12
BE=mal('#cfc6b6',.9,kabart=.35,olcek=30,oyna=.06); KO=mal('#3c3833',.6); TU=mal('#a4553a',.85,oyna=.2,kabart=.3); BY=mal('#f4f0e6',.6); YE=mal('#56704a',.8,oyna=.35)
def bitki(x,y,z,r,n,sd,m=YE):
    rr=random.Random(sd); bm=bmesh.new()
    for i in range(n):
        a=rr.random()*2*pi; e=rr.uniform(-.2,1.45); q=r*rr.uniform(.35,1); c=Vector((q*cos(a)*cos(e),q*sin(a)*cos(e),q*sin(e)*1.15)); d=Vector((rr.gauss(0,1),rr.gauss(0,1),rr.gauss(.3,1))).normalized(); t=d.orthogonal().normalized(); L=r*.17; w=r*.055
        v=[bm.verts.new(c-d*L),bm.verts.new(c+t*w),bm.verts.new(c+d*L),bm.verts.new(c-t*w)]; bm.faces.new(v)
    bmob(bm,m,(x,y,z),yum=False)
def agac(x,y,z,h,r,sd):
    boru(mal('#6b4a33',.9),[(x,y,z),(x+.03,y,z+h*.5),(x-.02,y,z+h)],.035*h,'BEZ'); [bitki(x+a,y+b,z+h+c,r*k,1500,sd+i) for i,(a,b,c,k) in enumerate(((0,0,.05,.8),(-r*.55,.1,-.05,.62),(r*.55,0,.0,.6),(0,-.1,r*.5,.62)))]
def saksi(x,y,z,r): donel(TU,x,y,z,[(0,0),(r*.7,0),(r*.95,r*1.35),(r*1.08,r*1.36),(r*1.08,r*1.62),(r*.95,r*1.62),(r*.9,r*1.4),(0,r*1.4)])
if tur=='cati':
    HH=1.9; kutu(BE,0,.4,0,GW-.02,.8,.17,.012); kutu(BE,0,.4,.17,GW+.0,.95,.06,.012)
    z=.23; L=GW/2
    # merdiven kulesi
    kx=-L*.55; kutu(BE,kx,.6,z,1.35,.8,.78,.015); kutu(BE,kx,.55,z+.78,1.5,1.0,.07,.01); kutu(mal('#7a1626',.45),kx+.3,.19,z,.42,.03,.66,.004); yumak(mal('#e8c77a',.2,1),kx+.16,.16,z+.33,.02); yumak(mal('#ffe7b8',.4,em=3),kx-.22,.15,z+.6,.05)
    # bacalar
    for x in(L*.16,L*.24): kutu(TU,x,.6,z,.24,.3,.62,.006); kutu(BE,x,.6,z+.62,.3,.36,.045,.004); sil(TU,x,.6,z+.66,.065,.16)
    # anten ve çanak
    boru(KO,[(L*.47,.5,z),(L*.47,.5,z+1.25)],.012); [boru(KO,[(L*.47-w,.5,z+h),(L*.47+w,.5,z+h)],.006) for w,h in((.34,1.2),(.28,1.09),(.22,.98),(.17,.87))]
    o=donel(BY,L*.33,.45,z+.36,pr([(0,0),(.1,.012),(.19,.05),(.25,.1)]),(radians(62),0,radians(32))); boru(KO,[(L*.33,.5,z),(L*.33,.5,z+.36)],.014)
    # bahçe
    saksi(L*.68,.45,z,.17); agac(L*.68,.45,z+.24,.55,.34,3); saksi(L*.8,.35,z,.12); bitki(L*.8,.35,z+.24,.2,700,9); saksi(L*.9,.5,z,.15); bitki(L*.9,.5,z+.3,.27,900,12)
    # çamaşır ipi
    a,b=-L*.28,L*.03; [boru(KO,[(x,.5,z),(x,.5,z+.86)],.014) for x in(a,b)]; ip=lambda t:z+.82-.07*sin(pi*t); boru(KO,[(a+(b-a)*t/12,.5,ip(t/12)) for t in range(13)],.004)
    olc=min(1,GW/11)
    for i,(t,w,h,c) in enumerate(((.12,.26,.4,'#f4f0e6'),(.3,.3,.34,'#dc9d1b'),(.47,.2,.44,'#1f43d6'),(.63,.3,.4,'#f4f0e6'),(.82,.24,.32,'#ef7f93'))):
        bm=bmesh.new(); X=a+(b-a)*t; w*=olc; G=[[bm.verts.new((X+w*(u/12-.5),.5+.03*sin(u*.9+i)*(v/10),ip(t)-h*v/10+.012*sin(u*.7+i)*(v/10))) for u in range(13)] for v in range(11)]
        for p,q in zip(G,G[1:]): [bm.faces.new((p[k],p[k+1],q[k+1],q[k])) for k in range(12)]
        bmob(bm,mal(c,.9))
    # martı
    def marti(x,y,zz,yon=1):
        bm=bmesh.new()
        def to(r,c,s=(1,1,1)):
            q=bmesh.new(); bmesh.ops.create_icosphere(q,subdivisions=3,radius=r)
            for v in q.verts: v.co=Vector((v.co.x*s[0],v.co.y*s[1],v.co.z*s[2]))+Vector(c)
            me=bpy.data.meshes.new('q'); q.to_mesh(me); q.free(); bm.from_mesh(me)
        to(.09,(0,0,.17),(1.7,.85,.85)); to(.05,(.13,0,.26),(1,.9,1.3)); to(.047,(.15,0,.33)); o=bmob(bm,BY,(x,y,zz)); r=o.modifiers.new('r','REMESH'); r.mode='VOXEL'; r.voxel_size=.007; r.use_smooth_shade=True; q=o.modifiers.new('s','SMOOTH'); q.iterations=8; o.scale=(yon,1,1)
        g=yumak(mal('#8d98a3',.7),x-.05*yon,y-.055,zz+.19,.075,2.0,.45,.72,rot=(0,radians(8*yon),0)); yumak(KO,x-.21*yon,y-.02,zz+.175,.03,2,.6,.5); donel(mal('#e8a21d',.4),x+.19*yon,y,zz+.325,[(.013,0),(.009,.045),(0,.06)],(0,radians(95*yon),0)); yumak(KO,x+.165*yon,y-.04,zz+.342,.007)
        for d in(-.02,.02): boru(mal('#e8a21d',.5),[(x+d,y,zz),(x+d,y,zz+.1)],.005)
    marti(kx-.3,.5,z+.85,1); marti(L*.16,.6,z+.82,-1)
else:
    HH=1.5; L=GW/2; kutu(mal('#a79f92',.9,kabart=.3,olcek=40,oyna=.08),0,.3,-.3,GW,1.4,.42,.015); 
    for i in range(int(GW/.6)): kutu(mal('#b7afa1',.9,kabart=.2,olcek=40,oyna=.05),-L+.3+i*.6,-.33,-.3,.59,.16,.44,.01)
g=isik('SUN',0,0,5,3.0,'#fff0d8'); g.data.angle=.05; g.rotation_euler=(radians(48),radians(-32),0); bpy.context.scene.world.node_tree.nodes['Background'].inputs[0].default_value=(.8,.88,1,1); bpy.context.scene.world.node_tree.nodes['Background'].inputs[1].default_value=.75
c=bpy.data.cameras.new('k'); o=bpy.data.objects.new('k',c); bpy.context.scene.collection.objects.link(o); s.camera=o; c.type='ORTHO'; c.sensor_fit='HORIZONTAL'; c.ortho_scale=GW; o.location=(0,-20,HH/2); o.rotation_euler=(pi/2,0,0)
r=s.render; r.resolution_x=px; r.resolution_y=round(px*HH/GW); r.film_transparent=True; r.image_settings.color_mode='RGBA'; r.filepath=f'/root/oda/s/{tur}-{int(GW)}.png'; s.cycles.samples=orn; s.cycles.use_denoising=True; s.view_settings.view_transform='AgX'; s.view_settings.look='AgX - Medium High Contrast'; s.view_settings.exposure=.25
bpy.ops.render.render(write_still=True)
