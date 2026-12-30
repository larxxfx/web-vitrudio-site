"""Kâğıt Gemi sınıf resimleri. python rozet.py <klasör> <px> <örnek> [ad...]"""
import sys,os; sys.path.insert(0,'/root/oda'); from lib import *; import numpy as np
from math import pi,sin,cos,exp
KL,PX,ORN=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); AD=sys.argv[4:] or ['kabuk','marti','yunus','fener']; B_=''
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

def zemin(h,h2,z):
    kes(kag(h),[[(-9,-9),(9,-9),(9,9),(-9,9)]],1.2); f=lambda x:z+.2*(1-abs(sin(pi*x/1.3)))**1.25
    X=np.linspace(-9,9,500); kes(BEY,[[(-9,-9)]+[(x,f(x)+.07) for x in X]+[(9,-9)]],.42,.03); kes(kag(h2),[[(-9,-9)]+[(x,f(x)) for x in X]+[(9,-9)]],.35)
def kabuk():
    zemin('#f6a5b0','#e8788a',-1.75)
    n=9; P=[]; 
    for i in range(n):
        a0=pi*(1.12-1.24*i/n); a1=pi*(1.12-1.24*(i+1)/n)
        for k in range(8): u=k/8; a=a0+(a1-a0)*u; r=1.75+.16*sin(u*pi); P.append((r*cos(a),-.9+r*sin(a)*1.22))
    D=[(-.38,-1.62),(-.62,-1.95),(.62,-1.95),(.38,-1.62)]
    kes(TUR,[P+[D[3],D[2],D[1],D[0]]],0)
    for j,(o,m) in enumerate(((.82,kag('#ffb06a')),(.6,BEY),(.36,TUR))): kes(m,[[(x*o,-1.45+(z+1.45)*o) for x,z in P]+[(D[3][0]*o,-1.58),(D[0][0]*o,-1.58)]],-.13*(j+1))
    for i in range(1,n): a=pi*(1.12-1.24*i/n); x,z=1.6*cos(a),-.9+1.6*sin(a)*1.22; L_=Vector((x,z+1.5)); t=L_.normalized().orthogonal()*.028; kes(KIR,[[(t.x,-1.5+t.y),(x+t.x,z+t.y),(x-t.x,z-t.y),(-t.x,-1.5-t.y)]],-.5,.015)
    kes(TUR,[dai(0,-1.5,.2)],-.62)
def marti():
    zemin('#8fcbd6','#3f8fb0',-1.7)
    kes(kag('#c9d2da'),[yum([(-.1,.15),(.5,1.0),(1.35,1.75),(2.35,2.0),(1.9,1.45),(1.5,.75),(.9,.05)],8)],.2); kes(LAC,[yum([(1.75,1.86),(2.4,2.03),(1.98,1.5)],6)],.12)
    kes(BEY,[yum([(-1.75,.28),(-1.45,.62),(-1.05,.62),(-.6,.35),(.4,.25),(1.35,-.1),(2.0,-.42),(1.2,-.62),(.1,-.72),(-.8,-.45),(-1.35,.02)],8)],0)
    kes(kag('#dbe2e8'),[yum([(-.5,.2),(-.42,.95),(-.8,1.6),(-1.3,2.05),(-.45,1.85),(.3,1.2),(.75,.35),(.6,-.15),(.05,-.2)],8)],-.18); kes(LAC,[yum([(-.78,1.62),(-1.34,2.08),(-.62,1.95)],6)],-.28)
    kes(TUR,[yum([(-1.62,.42),(-2.12,.28),(-2.2,.12),(-1.7,.16)],6)],-.1); kes(LAC,[dai(-1.38,.42,.07)],-.1,.02)
    for x in(.1,.42): kes(TUR,[[(x,-.55),(x+.07,-.55),(x+.3,-1.0),(x+.12,-1.0)]],.1)
def yunus():
    zemin('#ffcf5c','#2f86b5',-1.55)
    kes(MAV,[yum([(-2.15,-.75),(-1.7,.35),(-.75,1.25),(.45,1.4),(1.35,.85),(1.75,.15),(2.3,-.05),(2.22,-.3),(1.6,-.32),(1.05,-.1),(.35,.3),(-.55,.2),(-1.2,-.4),(-1.7,-1.25)],9)],0)
    kes(kag('#256f9a'),[yum([(-.35,1.2),(-.2,1.95),(-.75,2.25),(.0,2.15),(.55,1.35)],8)],.12); kes(kag('#256f9a'),[yum([(-1.75,-.95),(-2.75,-.95),(-2.35,-1.35),(-1.9,-1.2),(-1.75,-1.95),(-1.45,-1.3)],7)],.1)
    kes(BEY,[yum([(1.95,-.22),(1.5,-.27),(1.05,-.05),(.35,.36),(-.5,.28),(-1.1,-.25),(-.45,.55),(.4,.62),(1.1,.3),(1.6,-.02)],8)],-.12); kes(kag('#256f9a'),[yum([(.25,.55),(.05,-.1),(-.4,-.45),(-.2,.25)],8)],-.24); kes(LAC,[dai(1.12,.5,.085)],-.2,.02)
    for x,z,q in((-1.75,1.6,.12),(1.95,1.35,.16),(2.35,.85,.09)): kes(BEY,[dai(x,z,q)],.2)
def fener():
    zemin('#22376b','#2f86b5',-1.8)
    for sg in(-1,1): kes(kag('#ffd980'),[[(sg*.2,1.32),(sg*5,2.5),(sg*5,.35)]],.62,.02)
    kes(kag('#2f8f5b'),[yum([(-2.0,-2.2),(-1.6,-1.35),(-.6,-1.1),(.7,-1.12),(1.6,-1.4),(2.0,-2.2)],8)],.2)
    g=lambda z:.72-.1*(z+1.2)
    kes(BEY,[[(-g(-1.2),-1.2),(g(-1.2),-1.2),(g(.9),.9),(-g(.9),.9)]],0)
    for z in(-.85,-.05,.6): kes(KIR,[[(-g(z)-.01,z),(g(z)+.01,z),(g(z+.36)+.01,z+.36),(-g(z+.36)-.01,z+.36)]] if z<.5 else [[(-g(z)-.01,z),(g(z)+.01,z),(g(.9)+.01,.9),(-g(.9)-.01,.9)]],-.12)
    kes(LAC,[[(-.78,.9),(.78,.9),(.7,1.04),(-.7,1.04)]],-.2); kes(SAR,[[(-.38,1.0),(.38,1.0),(.38,1.62),(-.38,1.62)]],-.05); kes(LAC,[[(x-.025,1.0),(x+.025,1.0),(x+.025,1.62),(x-.025,1.62)] for x in(-.36,)][0:1],-.14); kes(LAC,[[(.335,1.0),(.385,1.0),(.385,1.62),(.335,1.62)]],-.14); kes(KIR,[yum([(-.55,1.6),(-.32,1.95),(0,2.12),(.32,1.95),(.55,1.6),(0,1.56)],7)],-.18)
    kes(MAV,[[(-.2,-1.2),(.2,-1.2)]+[(.2*cos(a),-.75+.2*sin(a)) for a in np.linspace(0,pi,14)]],-.24)
    for x,z in((-1.9,-.2),(1.8,-.4),(-2.1,1.9)): kes(BEY,[[(x+R*cos(a),z+R*sin(a)) for i in range(5) for a,R in((pi/2+2*pi*i/5,.14),(pi/2+2*pi*(i+.5)/5,.06))]],.9)
def gunes():
    s.render.film_transparent=True; k.data.lens*=2.05; k.location.z=0
    kes(TUR,[[(R*cos(a),R*sin(a)) for i in range(16) for a,R in((2*pi*i/16,1.3),(2*pi*(i+.5)/16,.98))]],.08); kes(kag('#ffd24a',0,.2),[dai(0,0,.9)],-.06)
SU=bpy.data.lights.new('su','SUN'); so=bpy.data.objects.new('su',SU); s.collection.objects.link(so); SU.angle=.09; SU.energy=2.45; SU.color=lin('#fff4e4')[:3]; so.rotation_euler=Vector((-6,-14,10)).to_track_quat('Z','Y').to_euler()
isik('AREA',-9,-16,9,900,'#e8f2ff',9,9,(0,0,0)); isik('AREA',9,-16,-2,300,'#fff0dc',8,8,(0,0,0)); s.world.node_tree.nodes['Background'].inputs[1].default_value=.42
c=bpy.data.cameras.new('k'); k=bpy.data.objects.new('k',c); s.collection.objects.link(k); s.camera=k; k.location=(0,-30,.1); k.rotation_euler=(pi/2,0,0); c.lens=36*30/5.6
s.render.resolution_x=PX; s.render.resolution_y=PX; s.cycles.samples=ORN; s.cycles.use_denoising=True; s.cycles.denoiser='OPENIMAGEDENOISE'; s.cycles.max_bounces=5; s.view_settings.view_transform='Standard'
SABIT=set(o.name for o in s.collection.objects)
for a in AD:
    globals()[a](); s.render.filepath=f'{KL}/{a}.png'; bpy.ops.render.render(write_still=True); print('@@',a,flush=True)
    for o in list(s.collection.objects):
        if o.name not in SABIT: bpy.data.objects.remove(o)
