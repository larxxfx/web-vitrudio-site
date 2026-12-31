"""Kâğıt Gemi: kesme kâğıt sahne, saat 8.00'den 18.00'e. python film.py <genis|dik> <klasör> <px> <örnek> <saat,saat...>"""
import sys,os; sys.path.insert(0,'/root/oda'); from lib import *; import numpy as np
from math import pi,sin,cos,exp
B_,KL,PX,ORN,TT=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),[float(x) for x in sys.argv[5].split(',')]
DK=B_=='dik'; s=ac(); r0=random.Random(7)
def kag(h,em=0,iz=.35):
    m=mal(h,.93,kabart=iz,olcek=34,oyna=.045,sss=0,em=em); b=m.node_tree.nodes['Principled BSDF']; b.inputs['Specular IOR Level'].default_value=.22
    # ince lif
    nt=m.node_tree; tc=nt.nodes.new('ShaderNodeTexCoord'); mp=nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1,5,1); n=nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=26; n.inputs['Detail'].default_value=8
    nt.links.new(tc.outputs['Object'],mp.inputs[0]); nt.links.new(mp.outputs[0],n.inputs['Vector']); bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.3; bp.inputs['Distance'].default_value=.02; nt.links.new(n.outputs[0],bp.inputs['Height'])
    for l in list(nt.links):
        if l.to_socket==b.inputs['Normal']: nt.links.new(l.from_socket,bp.inputs['Normal'])
    nt.links.new(bp.outputs[0],b.inputs['Normal']); return m
def yum(P,k=8):
    P=[np.array(p,float) for p in P]; n=len(P); Q=[]
    for i in range(n):
        a,b,c,d=P[i-1],P[i],P[(i+1)%n],P[(i+2)%n]
        for j in range(k): t=j/k; Q.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    return Q
def dai(x,z,r,rz=None,n=56,p=0,sd=0):
    q=random.Random(sd); f=[q.uniform(0,6) for _ in range(3)]; rz=rz or r
    return [(x+r*(1+p*sin(3*a+f[0])+p*.6*sin(5*a+f[1]))*cos(a),z+rz*(1+p*sin(3*a+f[0])+p*.6*sin(5*a+f[1]))*sin(a)) for a in (2*pi*i/n for i in range(n))]
KOK=None
def kes(m,konturlar,y=0,kal=.045,rot=0,loc=(0,0)):
    """konturlar: [dış, delik, ...] (x,z)"""
    c=bpy.data.curves.new('k','CURVE'); c.dimensions='2D'; c.fill_mode='BOTH'; c.extrude=kal/2; c.bevel_depth=.007; c.bevel_resolution=1
    for K in konturlar:
        sp=c.splines.new('POLY'); sp.points.add(len(K)-1); sp.use_cyclic_u=True
        for p,q in zip(sp.points,K): p.co=(q[0],q[1],0,1)
    o=bpy.data.objects.new('k',c); s.collection.objects.link(o); c.materials.append(m); o.rotation_euler=(pi/2,rot,0); o.location=(loc[0],y,loc[1])
    if KOK: o.parent=KOK
    return o
def bosluk(x,y,z,o=1):
    e=bpy.data.objects.new('e',None); s.collection.objects.link(e); e.location=(x,y,z); e.scale=(o,)*3; return e
BEY,KIR,SAR,LAC,MAV,ACM,YES,AYE,TUR,PEM,KAH,KRM=[kag(h) for h in('#fbf6ec','#e8432f','#ffc233','#22376b','#2f86b5','#8fcbd6','#2f8f5b','#8cc152','#f58a2a','#f6a5b0','#a5673a','#f4e3bf')]
SK=[kag('#bfe3ea'),kag('#cfeaee'),kag('#def1f2')]
# gök: üst üste üç yaprak
kes(SK[0],[[(-22,-14),(22,-14),(22,16),(-22,16)]],6)
for i,(y,z) in enumerate(((5.2,1.7),(4.5,-.1))):
    kes(SK[i+1],[[(-20,-14)]+[(x,z+(.6-.1*i)*sin(x*.42+i*2.1)+.22*sin(x*1.13+i)) for x in np.linspace(-20,20,160)]+[(20,-14)]],y)
# tepeler
def tepe(m,y,z,a,f,q,ek=.18): return kes(m,[[(-20,-14)]+[(x,z+a*sin(x*f+q)+ek*sin(x*f*2.7+q*2)) for x in np.linspace(-20,20,200)]+[(20,-14)]],y)
tepe(kag('#a8d3a0'),3.7,-.75,.55,.34,.6); tepe(kag('#6fb878'),2.9,-1.35,.5,.42,2.3); 
# okul
OX,OO=(-1.75,.80) if DK else (-1.75,.98)
KOK=bosluk(OX,2.2,-1.55,OO); PEN=kag('#ffcf5c',0,.1); PB=PEN.node_tree.nodes['Principled BSDF'].inputs; PB['Emission Color'].default_value=lin('#ffb347')
dik4=lambda x,z,w,h:[(x-w/2,z),(x+w/2,z),(x+w/2,z+h),(x-w/2,z+h)]; kemer=lambda x,z,w,h:[(x-w/2,z),(x+w/2,z)]+[(x+w/2*cos(a),z+h-w/2+w/2*sin(a)) for a in np.linspace(0,pi,14)]
kes(PEN,[dik4(0,-.5,2.5,2.2)],.32); kes(KRM,[[(-1.35,-.6),(1.35,-.6),(1.35,1.45),(-1.35,1.45)],kemer(0,0,.52,.95),dik4(-.82,.32,.42,.5),dik4(.82,.32,.42,.5),dik4(-.82,1.0,.42,.28),dik4(.82,1.0,.42,.28),dai(0,1.2,.17,n=24)],0,.06)
for x in(-.82,.82): kes(BEY,[dik4(x,.31,.03,.52)],.05,.02); kes(BEY,[dik4(x,.56,.44,.03)],.05,.02); kes(YES,[dik4(x,.2,.56,.1)],-.12)
kes(KIR,[[(-1.62,1.36)]+[(-1.62+3.24*(i+.5*(1-cos(k*pi/6)))/9+0,1.36-.13*sin(k*pi/6)) for i in range(9) for k in range(1,7)]+[(.95,2.15),(-.95,2.15)]],-.2); kes(kag('#c93524'),[[(-1.2,1.75)]+[(-1.2+2.4*(i+.5*(1-cos(k*pi/6)))/7,1.75-.1*sin(k*pi/6)) for i in range(7) for k in range(1,7)]+[(.95,2.16),(-.95,2.16)]],-.3)
kes(KIR,[[(-.5,2.05),(.5,2.05),(0,2.75)]],-.12); kes(BEY,[dik4(0,2.6,.04,.95)],-.08,.03); FL=kes(SAR,[[(0,0),(.62,-.17),(0,-.36)]],-.08,.02,loc=(.02,3.5))
kes(MAV,[dik4(-.12,0,.24,.86)],-.14,.03,.0)
KOK=None
# ağaçlar
def agac(x,y,z,o,m1,m2,sd):
    global KOK; KOK=bosluk(x,y,z,o); kes(KAH,[[(-.1,-.6),(.1,-.6),(.07,1.2),(-.07,1.2)]],.1); kes(m1,[dai(0,1.55,.8,.95,p=.05,sd=sd)],0); kes(m2,[dai(-.12,1.5,.52,.64,p=.07,sd=sd+1)],-.14); kes(m1,[dai(-.2,1.46,.24,.3,p=.08,sd=sd+2)],-.26); KOK=None
if DK: agac(-.55,2.5,-1.3,.72,YES,AYE,1); agac(2.6,2.6,-1.35,.95,AYE,YES,5)
else: agac(-3.75,2.45,-1.35,.82,YES,AYE,1); agac(-7.1,2.5,-1.5,.62,AYE,YES,5); agac(-6.35,2.4,-1.55,.48,YES,AYE,3); agac(6.7,2.6,-1.45,1.2,YES,AYE,9); agac(5.5,2.75,-1.3,.8,AYE,YES,12)
tepe(kag('#3f9a63'),1.7,-1.95,.3,.5,1.1,.12)
# bulutlar, ipleriyle
BU=[]
for i,(x,z,o) in enumerate(((-2.4,1.1,.62),(1.9,1.75,.7)) if DK else ((-1.1,3.0,.8),(6.5,2.1,.95),(2.4,2.5,.62))):
    KOK=bosluk(x,3.0-.3*i,z,o); kes(BEY,[yum([(-1.3,-.3),(-1.45,.1),(-.95,.3),(-.75,.72),(-.1,.8),(.3,.5),(.85,.6),(1.2,.2),(1.35,-.2),(.9,-.38),(0,-.33)],9)],0); kes(kag('#e6eef0'),[yum([(-.8,-.2),(-.7,.12),(-.2,.3),(.4,.14),(.7,-.14),(0,-.24)],9)],-.12); kes(BEY,[dik4(-.1,.6,.016,14)],.05,.01); BU.append(KOK); KOK=None
# güneş
GU=bosluk(0,2.6,0,1.0 if not DK else .82); KOK=GU
GI=kes(TUR,[[(R*cos(a),R*sin(a)) for i in range(18) for a,R in((2*pi*i/18,1.02),(2*pi*(i+.5)/18,.74))]],.08); GD=kag('#ffd24a',0,.2); kes(GD,[dai(0,0,.68)],-.04); kes(BEY,[dik4(0,.6,.016,16)],.14,.01); KOK=None
# dalgalar
DA=[]
def dalga(m,y,z,L,a,q,kopuk=True,duz=False):
    global KOK; KOK=bosluk(q,y,0)
    X=np.linspace(-22,22,1100); f=(lambda x:z+a*sin(x*2*pi/L)) if duz else (lambda x:z+a*(1-abs(sin(pi*x/L)))**1.25)
    if kopuk: kes(BEY,[[(-22,-14)]+[(x,f(x)+.1) for x in X]+[(22,-14)]],.07,.03)
    kes(m,[[(-22,-14)]+[(x,f(x)) for x in X]+[(22,-14)]],0); DA.append((KOK,q,L)); KOK=None
dalga(ACM,1.0,-1.98,1.55,.34,.2); dalga(kag('#5aaac4'),-.25,-2.2,1.8,.38,.9); dalga(MAV,-1.35,-2.42,2.1,.4,.4); dalga(kag('#21689a'),-1.95,-2.62 if not DK else -2.7,2.5,.36,1.5); dalga(LAC,-2.6,-2.86 if not DK else -3.05,5.2,.14,.3,True,True)
# gemi: tek yaprak katlama
GE=bosluk(0,-.8,-2.35,1.12 if not DK else .76); KOK=GE
bm=bmesh.new(); V=lambda *p:bm.verts.new(p); e1,e2,b1,b2=V(-1.6,0,1.0),V(1.6,0,1.0),V(-.86,0,0),V(.86,0,0)
for y in(-1,1):
    S_=V(0,y*.46,.70); b=[V(-.8,y*.05,0),V(.8,y*.05,0)]
    for f in((e1,b[0],S_),(b[0],b[1],S_),(b[1],e2,S_)): bm.faces.new(f if y<0 else f[::-1])
for y in(-1,1):
    A=V(0,y*.015,1.95); l,r_,o_=V(-.93,y*.02,.62),V(.93,y*.02,.62),V(0,y*.24,.42)
    bm.faces.new((l,o_,A)); bm.faces.new((o_,r_,A))
o=bmob(bm,kag('#fffaf0',0,.25),yum=False); q=o.modifiers.new('s','SOLIDIFY'); q.thickness=.028; q=o.modifiers.new('b','BEVEL'); q.width=.006; o.parent=GE
kes(KAH,[dik4(0,1.8,.035,.75)],0,.03); GF=kes(KIR,[[(0,0),(.52,-.15),(0,-.32)]],0,.02,loc=(.01,2.52)); KOK=None
# --- saat saat gelen parçalar
PX_=(.75 if DK else 3.1); PO=(.94 if DK else 1.16); PAR=[]
def parca(a,b,fn):
    global KOK; KOK=bosluk(PX_,.35,0,PO); fn(); PAR.append((KOK,a,b)); KOK=None
def cizme():
    for x,m,rt in((-.75,SAR,-.06),(.62,SAR,.07)):
        kes(m,[yum([(x-.42,.35),(x-.46,1.5),(x-.44,2.3),(x+.34,2.3),(x+.34,1.4),(x+.5,1.02),(x+1.05,.85),(x+1.14,.42),(x+.5,.33)],7)],-.02 if x<0 else -.2,rot=rt); kes(TUR,[dik4(x-.05,2.12,.86,.24)],-.1 if x<0 else -.28,rot=rt); kes(BEY,[[(x-.46,.28),(x+1.16,.28),(x+1.14,.48),(x-.46,.48)]],-.1 if x<0 else -.28,rot=rt)
    kes(KIR,[yum([(-.0,2.9),(.3,3.2),(.62,2.95),(.55,2.55),(0,2.15),(-.55,2.55),(-.62,2.95),(-.3,3.2)],6)],.2)
def yumurta():
    kes(LAC,[dai(0,1.35,1.75,1.55)],.12); kes(ACM,[dai(0,1.35,1.5,1.32)],0); kes(BEY,[dai(-.18,1.42,1.02,.9,p=.09,sd=3)],-.12); kes(SAR,[dai(-.3,1.5,.42,.4)],-.24); kes(BEY,[dai(-.42,1.62,.09,.07)],-.3,.02)
    kes(KAH,[yum([(.55,.3),(.5,1.1),(.42,1.5),(.8,1.72),(1.3,1.6),(1.5,1.3),(1.35,.95),(1.4,.3)],7)],-.22,rot=.12); kes(KRM,[yum([(.68,.42),(.63,1.1),(.58,1.42),(.85,1.58),(1.22,1.48),(1.36,1.25),(1.23,.95),(1.27,.42)],7)],-.3,rot=.12)
    for x,z in((-1.05,.7),(-.8,.45)): kes(YES,[dai(x,z,.2,.13)],-.26,rot=.4)
def boya():
    for x,m,rt,uz in((-.62,KIR,-.2,3.3),(-.1,SAR,.02,3.55),(.45,PEM,.2,3.25)):
        kes(KAH,[[(x-.07,1),(x+.07,1),(x+.05,uz-.5),(x-.05,uz-.5)]],.12,rot=rt); kes(kag('#c9ccd1'),[dik4(x,uz-.62,.17,.24)],.06,rot=rt); kes(m,[yum([(x-.12,uz-.42),(x-.19,uz-.08),(x,uz+.38),(x+.19,uz-.08),(x+.12,uz-.42)],7)],.02,rot=rt)
    kes(BEY,[[(-.95,.2),(.95,.2),(1.06,1.95),(-1.06,1.95)]],-.12); kes(MAV,[[(-.97,.45),(.97,.45),(1.03,1.4)]+[(1.03-2.06*i/12,1.4+.1*sin(i*1.7)) for i in range(1,12)]+[(-1.03,1.4)]],-.22); kes(BEY,[dai(0,.95,.33,p=.12,sd=6)],-.3); kes(KIR,[dai(-1.55,.7,.3,p=.12,sd=9)],-.1); kes(TUR,[dai(1.6,.62,.36,p=.1,sd=10)],-.1)
def elma():
    kes(KAH,[[(-.3,-.4),(.3,-.4),(.2,1.0),(.62,1.75),(.48,1.85),(0,1.35),(-.42,1.8),(-.56,1.7),(-.18,1.0)]],.1); kes(YES,[dai(0,2.25,1.55,1.2,p=.06,sd=2)],0); kes(AYE,[dai(-.25,2.2,1.05,.8,p=.08,sd=4)],-.14)
    for i,(x,z) in enumerate(((-.85,2.6),(.1,2.85),(.85,2.35),(-.35,1.85),(.6,1.6))): kes(KIR,[yum([(x,z+.17),(x+.2,z+.22),(x+.26,z),(x+.12,z-.23),(x-.12,z-.23),(x-.26,z),(x-.2,z+.22)],5)],-.28); kes(YES,[dai(x+.09,z+.3,.12,.05)],-.32,.02,rot=0)
def corba():
    for x,q in((-.55,0),(0,1.4),(.55,2.6)): kes(BEY,[[(x+.13*sin(z*3+q)-.07,z) for z in np.linspace(2.0,3.35,18)]+[(x+.13*sin(z*3+q)+.07,z) for z in np.linspace(3.35,2.0,18)]],.1)
    kes(KIR,[[(-1.35,1.75),(1.35,1.75),(1.2,.35),(1.0,.2),(-1.0,.2),(-1.2,.35)]],-.1); kes(kag('#c93524'),[dik4(0,1.62,2.95,.3)],-.22); kes(TUR,[dai(0,1.88,1.22,.17)],0)
    for x in(-1.55,1.55): kes(kag('#c93524'),[dai(x,1.4,.3,.24),dai(x,1.4,.16,.12)],-.04)
    for x,z,m in((-.6,.95,SAR),(0,.8,BEY),(.6,.95,SAR)): kes(m,[[(x+R*cos(a),z+R*sin(a)) for i in range(5) for a,R in((pi/2+2*pi*i/5,.25),(pi/2+2*pi*(i+.5)/5,.11))]],-.2)
def ay():
    kes(LAC,[dai(0,1.7,1.7)],.12); kes(kag('#2f4a8a'),[dai(0,1.7,1.45)],0)
    kes(SAR,[[(1.05*cos(a),1.75+1.05*sin(a)) for a in np.linspace(.55,2*pi-.55,50)]+[(.42+.84*cos(a),1.75+.84*sin(a)) for a in np.linspace(2*pi-.72,.72,44)]],-.14)
    for x,z,o in((.55,2.2,.2),(.85,1.5,.14),(.35,1.55,.11)): kes(BEY,[[(x+R*o*cos(a),z+R*o*sin(a)) for i in range(5) for a,R in((pi/2+2*pi*i/5,1),(pi/2+2*pi*(i+.5)/5,.45))]],-.2)
    kes(kag('#b9c3ea'),[yum([(-1.7,.1),(-1.8,.55),(-1.2,.7),(-.9,1.0),(-.2,.95),(.1,.72),(.7,.88),(1.2,.6),(1.75,.5),(1.7,.05),(0,-.05)],8)],-.32)
def kitap():
    kes(KIR,[[(-1.75,.35),(1.75,.35),(1.75,2.25),(-1.75,2.25)]],.14)
    for k in(-1,1):
        for j in range(3): kes(BEY if j!=1 else KRM,[[(k*.03,.42+.03*j)]+[(k*(.03+1.6*u),.42+.03*j+.24*sin(u*pi)*(1-.3*u)) for u in np.linspace(.05,1,14)]+[(k*(.03+1.6*u),2.2-.03*j+.24*sin(u*pi)*(1-.3*u)) for u in np.linspace(1,.05,14)]+[(k*.03,2.2-.03*j)]],.04-.05*j,.02)
    for j in range(4): kes(LAC,[[(-1.35,1.95-.3*j),(-.3 if j<3 else -.8,2.03-.3*j),(-.3 if j<3 else -.8,1.96-.3*j),(-1.35,1.88-.3*j)]],-.12,.015)
    kes(TUR,[yum([(.35,1.0),(.45,1.6),(.75,1.85),(1.1,1.7),(1.35,1.75),(1.3,1.35),(1.15,1.0),(.8,.85)],6)],-.12); kes(BEY,[dai(1.05,1.5,.07)],-.18,.02)
    kes(TUR,[[(.62,2.4),(.78,2.42),(.78,3.0),(.7,2.88),(.62,3.0)]],.1)
def canta():
    kes(LAC,[[(-.4,2.3)]+[(.42*cos(a),2.35+.62*sin(a)) for a in np.linspace(pi,0,16)]+[(.4,2.3),(.24,2.3)]+[(.26*cos(a),2.35+.44*sin(a)) for a in np.linspace(0,pi,16)]+[(-.24,2.3)]],.12)
    kes(MAV,[yum([(-1.15,.25),(-1.22,1.3),(-1.0,2.25),(-.4,2.6),(.4,2.6),(1.0,2.25),(1.22,1.3),(1.15,.25),(0,.15)],8)],0); kes(ACM,[yum([(-1.05,1.75),(-.95,2.25),(-.35,2.52),(.35,2.52),(.95,2.25),(1.05,1.75),(.5,1.5),(-.5,1.5)],8)],-.12); kes(SAR,[yum([(-.82,.3),(-.88,1.0),(-.7,1.28),(.7,1.28),(.88,1.0),(.82,.3),(0,.24)],8)],-.14); kes(BEY,[dik4(0,1.05,1.3,.06)],-.2,.02); kes(KIR,[dik4(0,1.32,.24,.42)],-.2); kes(TUR,[dai(0,.7,.2,p=.1)],-.22)
for a,b,f in((7,8.67,cizme),(8.67,9.6,yumurta),(9.6,11.1,boya),(11.1,12.3,elma),(12.3,13.2,corba),(13.2,14.8,ay),(14.8,16.2,kitap),(16.2,19,canta)): parca(a,b,f)
# ışık
SU=bpy.data.lights.new('su','SUN'); so=bpy.data.objects.new('su',SU); s.collection.objects.link(so); SU.angle=.09
isik('AREA',-9,-16,9,900,'#e8f2ff',9,9,(0,0,0)); isik('AREA',9,-16,-2,350,'#fff0dc',8,8,(0,0,0)); ON=bpy.data.lights['l.001']
c=bpy.data.cameras.new('k'); k=bpy.data.objects.new('k',c); s.collection.objects.link(k); s.camera=k
GEN,BOY=(6.6,13.2) if DK else (16,10); c.sensor_fit='HORIZONTAL' if not DK else 'VERTICAL'; U=34; k.location=(0,-U-.8,.35 if not DK else .2); k.rotation_euler=(pi/2,0,0); c.lens=36*U/(GEN if not DK else BOY); c.sensor_width=36; c.sensor_height=36
s.render.resolution_x=PX; s.render.resolution_y=round(PX*BOY/GEN); s.cycles.samples=ORN; s.cycles.use_denoising=True; s.cycles.denoiser='OPENIMAGEDENOISE'; s.cycles.max_bounces=5; s.render.use_persistent_data=False; s.view_settings.view_transform='Standard'; s.view_settings.look='None'
GOK=[(7.8,'#f8c7a0'),(8.8,'#cfe6e2'),(11,'#a6dbe8'),(12.9,'#9ed3e6'),(13.6,'#7fa3d6'),(14.5,'#86b0dc'),(15.3,'#b5dfe4'),(16.6,'#fbd08a'),(17.3,'#f9b08c'),(18.1,'#b79ad0')]
ISK=[(7.8,'#ffd2a6',2.1),(9.5,'#fff1dc',2.55),(12.5,'#ffffff',2.65),(13.5,'#dfe8ff',2.0),(14.5,'#e6ecff',2.1),(15.5,'#fff3df',2.55),(16.8,'#ffc98a',2.4),(17.5,'#ffb98a',2.25),(18.1,'#e6c6f0',1.5)]
def ara(T,t):
    for a,b in zip(T,T[1:]):
        if t<=b[0]: u=max(0,(t-a[0])/(b[0]-a[0])); A,B=lin(a[1]),lin(b[1]); return tuple(A[i]+(B[i]-A[i])*u for i in range(4)),(a[2]+(b[2]-a[2])*u if len(a)>2 else 0)
def renk(m,c): 
    nt=m.node_tree
    for n in nt.nodes:
        if n.type=='MIX': n.inputs[6].default_value=tuple(x*.955 for x in c[:3])+(1,); n.inputs[7].default_value=tuple(min(1,x*1.045) for x in c[:3])+(1,)
    nt.nodes['Principled BSDF'].inputs['Base Color'].default_value=c
yy=lambda u:0 if u<=0 else 1 if u>=1 else 1-(1-u)**3*(1-2.0*u*1.6)
import time
for t in TT:
    z0=time.time(); u=(t-8)/10; g,_=ara(GOK,t)
    for i,m in enumerate(SK): renk(m,tuple(x+(1-x)*.2*i for x in g[:3])+(1,))
    a=pi*(1-(t-7.2)/11.6); cx,rx,rz,z1=(0,2.45,2.1,.75) if DK else (3.7,3.9,3.9,-.2); GU.location=(cx+rx*cos(a),2.6,z1+rz*sin(a)); GI.rotation_euler=(pi/2,u*2.4,0)
    ren,guc=ara(ISK,t); SU.color=ren[:3]; SU.energy=guc*float(os.environ.get('GK','1')); p=Vector((-9*cos(pi*u)*1.0,-15,5.5+7*sin(pi*min(1,max(0,u))))); so.rotation_euler=p.to_track_quat('Z','Y').to_euler()
    kar=min(1,guc/2.4); s.world.node_tree.nodes['Background'].inputs[1].default_value=.42*kar; ON.energy=350*kar
    for l in bpy.data.lights:
        if l.type=='AREA' and l!=ON: l.energy=900*kar
    PB['Emission Strength'].default_value=max(0,min(1,(t-16.6)/1.1))*1.6
    for i,(e,q,L) in enumerate(DA): e.location.x=q+.42*sin(t*5+i*1.3); e.location.z=.05*sin(t*7+i*2)
    gx=(-2.05,2.1) if DK else (-6.0,6.4); GE.location.x=gx[0]+(gx[1]-gx[0])*u; GE.location.z=-2.42+.09*sin(t*7.5); GE.rotation_euler=(0,.07*sin(t*6.1),-.32)
    for i,b in enumerate(BU): b.location.x+=0; b.rotation_euler=(0,.03*sin(t*3+i),0)
    for e,b0,b1 in PAR:
        v=yy((t-b0+.12)/.3)*(1-yy((t-b1+.14)/.22)); e.location.z=-2.05-5.2*(1-v); e.rotation_euler=(0,.05*(1-v),0); v_=v>.01
        for o in e.children: o.hide_render=not v_
    s.render.filepath=f'{KL}/{t:.3f}.png'; bpy.ops.render.render(write_still=True); print('@@',B_,f'{t:.2f}',round(time.time()-z0,1),flush=True)
