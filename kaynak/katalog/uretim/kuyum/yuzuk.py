"""585: üç yüzük, 36 karede tam tur. Nötr metal ve saydam zemin; ayar rengini site çarparak verir. python yuzuk.py <alyans|cekic|sovalye> <klasör> <px> <örnek> <kare,kare...>"""
import sys; sys.path.insert(0,'/root/oda'); from lib import *; import numpy as np
from math import pi,sin,cos,atan2
rd=math.radians
AD,KL,PX,ORN,KR=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),[int(x) for x in sys.argv[5].split(',')]
s=ac(); hdri(os.environ.get('HD','courtyard'),float(os.environ.get('HG','.75')),120); s.render.film_transparent=True
def metal(p,k=0,ol=60):
    m=mal('#f4f3f1',p,1,kabart=k,olcek=ol); return m
PAR=metal(.09); 
N,M=720,64
def bant(en,kal,dis,ic=9.0,fn=None):
    """mm. en: genişlik, kal: et kalınlığı, dis: dış kubbe, fn(a,v)->yarıçap farkı"""
    bm=bmesh.new(); R=[]
    P=[]
    for j in range(M):  # kesit: dış yüz, yuvarlak kenar, iç yüz (hafif bombeli)
        t=2*pi*j/M; c,s_=cos(t),sin(t); e=.32; x=np.sign(c)*abs(c)**e; y=np.sign(s_)*abs(s_)**e
        P.append((x,y))
    for i in range(N):
        a=2*pi*i/N; L=[]
        for x,y in P:
            v=y*(en(a) if callable(en) else en)/2; k_=kal(a) if callable(kal) else kal
            r=ic+k_*(x+1)/2; w=max(0,x); r+=dis*w*(1-(y*y))-(.18*(1-y*y)*max(0,-x))
            if fn and x>.0: r+=w**2*fn(a,v)
            L.append(bm.verts.new((r*sin(a),v,r*cos(a))))
        R.append(L)
    for i in range(N):
        A,B=R[i],R[(i+1)%N]
        for j in range(M): bm.faces.new((A[j],A[(j+1)%M],B[(j+1)%M],B[j]))
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces); return bmob(bm,PAR)
def yazi(m,metin,r,boy,ic=True,z=0,bas=0,kal=.05):
    """bant içine ya da dışına kazıma: harfler tek tek dizilir"""
    c=bpy.data.curves.new('y','FONT'); c.body=metin; c.size=boy; c.extrude=kal; c.align_x='CENTER'; c.align_y='CENTER'; o=bpy.data.objects.new('y',c); s.collection.objects.link(o); bpy.context.view_layer.update()
    me=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(o)
    bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.triangulate(bm,faces=bm.faces)
    for v in bm.verts:
        x,y,q=v.co; a=bas+(-x if ic else x)/r; rr=r+q; v.co=(rr*sin(a),(y+z),rr*cos(a))
    return bmob(bm,m,yum=False)
KOY=mal('#3a3835',.6,.6)
if AD=='alyans':
    b=bant(4.2,1.5,.42); yazi(KOY,'12.06.2027',8.86,1.7,True,0,pi,.03); yazi(KOY,'585',8.86,1.2,True,0,pi*.62,.03)
elif AD=='cekic':
    q=random.Random(5); D=[(q.uniform(0,2*pi),q.uniform(-2.9,2.9),q.uniform(.9,1.45),q.uniform(.05,.13)) for _ in range(150)]
    A_=np.array([d[0] for d in D]); V_=np.array([d[1] for d in D]); Q_=np.array([d[2] for d in D]); H_=np.array([d[3] for d in D])
    def f(a,v):
        d=((a-A_+pi)%(2*pi)-pi)*10.4; g=np.clip(1-(d*d+(v-V_)**2)/Q_**2,0,1); return -float((H_*g*2.1).max())
    b=bant(5.6,1.75,.16,fn=f); yazi(KOY,'585',8.86,1.3,True,0,pi,.03)
else:
    y=lambda a:max(0,1-abs((a+pi)%(2*pi)-pi)/1.15)
    ye=lambda a:y(a)**2*(3-2*y(a))
    b=bant(lambda a:3.6+8.9*ye(a),lambda a:1.4+1.78*ye(a),.2)
    # mühür yüzü: oval tabla, içine oyulmuş harf
    bm=bmesh.new(); R=[]
    for r,z in((0,.0),(.80,.0),(.83,.03),(.845,.12),(.87,.16),(.93,.16),(.985,.10),(1,-.08),(.97,-.9),(.86,-2.2)): R.append([bm.verts.new((5.4*r*cos(t),6.5*r*sin(t),12.62+z)) for t in (2*pi*i/160 for i in range(160))] if r else [bm.verts.new((0,0,12.62+z))])
    for A,B in zip(R,R[1:]):
        for i in range(160): bm.faces.new((A[0],B[i],B[(i+1)%160]) if len(A)==1 else (A[i],B[i],B[(i+1)%160],A[(i+1)%160]))
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces); o=bmob(bm,PAR); e=o.modifiers.new('e','EDGE_SPLIT'); e.split_angle=rd(35)
    c=bpy.data.curves.new('h','FONT'); c.body='A'; c.size=8.2; c.extrude=.04; c.align_x='CENTER'; c.align_y='CENTER'
    F=[f for f in('/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf','/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf') if os.path.exists(f)]
    if F: c.font=bpy.data.fonts.load(F[0])
    o=bpy.data.objects.new('h',c); s.collection.objects.link(o); c.materials.append(KOY); o.location=(0,.0,12.64)
KOK=bpy.data.objects.new('kok',None); s.collection.objects.link(KOK)
for o in list(s.collection.objects):
    if o.type in('MESH','FONT') and o.parent is None: o.parent=KOK
KOK.scale=(.1,)*3; KOK.location=(0,0,1.07)
# ışık: büyük yumuşak pencere, ince şeritler, koyu bayraklar
isik('AREA',-2.6,-1.2,4.2,95,'#ffffff',3.2,1.1,(0,0,1)); isik('AREA',3.2,-1.8,2.2,46,'#ffffff',.35,3.4,(0,0,1)); isik('AREA',-3.6,-1.6,1.2,30,'#ffffff',.3,3,(0,0,1)); isik('AREA',0,3.4,2.6,44,'#ffffff',4,1.2,(0,0,1)); isik('AREA',0,-4.6,.6,8,'#ffffff',3,.5,(0,0,1)); isik('AREA',.5,-2.6,6.2,60,'#ffffff',3.4,2.6,(0,0,1.4))
bay=mal('#050505',1)
for x,y,rz in((-1.6,-4.6,.3),(1.9,-4.4,-.4)): o=kutu(bay,x,y,-.4,.75,.02,3.4,0,rz); o.visible_camera=False
gol=kutu(mal('#d9d7e0',.55),0,0,-.02,60,60,.02,0); gol.is_shadow_catcher=False; gol.visible_camera=False
k=bpy.data.cameras.new('k'); ko=bpy.data.objects.new('k',k); s.collection.objects.link(ko); s.camera=ko; ko.location=(0,-9.6,3.0); ko.rotation_euler=(Vector((0,0,1.08))-ko.location).to_track_quat('-Z','Y').to_euler(); k.lens=112; k.dof.use_dof=False
s.render.resolution_x=s.render.resolution_y=PX; s.cycles.samples=ORN; s.cycles.use_denoising=True; s.cycles.denoiser='OPENIMAGEDENOISE'; s.cycles.max_bounces=8; s.view_settings.view_transform='AgX'; s.view_settings.look='AgX - Medium High Contrast'; s.view_settings.exposure=.55; s.cycles.sample_clamp_indirect=6
import time
for i in KR:
    z=time.time(); KOK.rotation_euler=(rd({'alyans':18,'cekic':14,'sovalye':50}[AD]),0,2*pi*i/36); s.render.filepath=f'{KL}/{AD}-{i:02d}.png'; bpy.ops.render.render(write_still=True); print('@@',AD,i,round(time.time()-z,1),flush=True)
