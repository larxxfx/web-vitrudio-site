"""Öğlene Kalmaz: yemek çizim motoru. Birim: santimetre."""
import sys; sys.path.insert(0,'/root/oda')
from lib import *
import numpy as np
from math import sin,cos,pi,radians as rd
from mathutils import noise,Matrix,Quaternion
rng=np.random.default_rng(7)
EG=rd(13)              # kameranın eğimi
KW,KH=27.0,33.0        # küvet karosu
IW,IH,IR=22.4,28.4,3.2 # küvetin iç ölçüsü
# ---------------------------------------------------------------- malzeme
def dn(nt,t,**k):
    n=nt.nodes.new('ShaderNode'+t)
    for a,v in k.items(): setattr(n,a,v)
    return n
def karis(nt,f,a,b):
    m=dn(nt,'Mix',data_type='RGBA'); nt.links.new(f,m.inputs[0])
    for i,c in((6,a),(7,b)):
        if isinstance(c,str): m.inputs[i].default_value=lin(c)
        else: nt.links.new(c,m.inputs[i])
    return m.outputs[2]
def aralik(nt,f,a,b,c=0,d=1):
    m=dn(nt,'MapRange'); m.clamp=True; nt.links.new(f,m.inputs[0])
    for i,v in enumerate((a,b,c,d)): m.inputs[i+1].default_value=v
    return m.outputs[0]
def gurultu(nt,ol,det=5,dis=0,koord=None,ruf=.5):
    tc=dn(nt,'TexCoord'); n=dn(nt,'TexNoise'); n.inputs['Scale'].default_value=ol; n.inputs['Detail'].default_value=det; n.inputs['Distortion'].default_value=dis; n.inputs['Roughness'].default_value=ruf
    nt.links.new(koord or tc.outputs['Object'],n.inputs['Vector']); return n.outputs[0]
def ye(h1,h2=None,h3=None,p=.35,sss=.3,rad=(.35,.2,.1),kat=.4,kp=.12,ol=1.2,bump=0,bol=6,bd=.05,gec=0,spec=.5,ior=1.4,es=(.38,.62)):
    """Yiyecek: tane başına renk oynaması (h1..h2), yüzeyde leke (h3), yüzey altı ışık, ıslak kat."""
    m=mal(h1,p,0,kat,ior=ior,gec=gec); nt=m.node_tree; b=nt.nodes['Principled BSDF']; I=b.inputs; I['Coat Roughness'].default_value=kp; I['Specular IOR Level'].default_value=spec
    I['Subsurface Weight'].default_value=sss; I['Subsurface Radius'].default_value=rad; I['Subsurface Scale'].default_value=.6
    c=None
    if h2: oi=dn(nt,'ObjectInfo'); c=karis(nt,oi.outputs['Random'],h1,h2)
    if h3: c=karis(nt,aralik(nt,gurultu(nt,ol,6),*es),c or h1,h3)
    if c: nt.links.new(c,I['Base Color'])
    if bump: bp=dn(nt,'Bump'); bp.inputs['Strength'].default_value=bump; bp.inputs['Distance'].default_value=bd; nt.links.new(gurultu(nt,bol,7),bp.inputs['Height']); nt.links.new(bp.outputs[0],I['Normal'])
    m['b']=1; return m
def celik(p=.27,firca='x',h='#c9cccd',kir=0):
    """Fırçalanmış paslanmaz"""
    m=mal(h,p,1); nt=m.node_tree; b=nt.nodes['Principled BSDF']; tc=dn(nt,'TexCoord'); mp=dn(nt,'Mapping'); mp.inputs['Scale'].default_value=(.35,34,34) if firca=='x' else (34,.35,34); nt.links.new(tc.outputs['Object'],mp.inputs[0])
    n=gurultu(nt,1,3,koord=mp.outputs[0]); bp=dn(nt,'Bump'); bp.inputs['Strength'].default_value=.12; bp.inputs['Distance'].default_value=.02; nt.links.new(n,bp.inputs['Height']); nt.links.new(bp.outputs[0],b.inputs['Normal'])
    mp2=dn(nt,'Mapping'); mp2.inputs['Scale'].default_value=(.12,9,9) if firca=='x' else (9,.12,9); nt.links.new(tc.outputs['Object'],mp2.inputs[0]); r=gurultu(nt,1,6,koord=mp2.outputs[0]); nt.links.new(aralik(nt,r,.3,.7,p*.7,p*1.4),b.inputs['Roughness']); nt.links.new(karis(nt,aralik(nt,r,.3,.7),h,'#b2b6b8'),b.inputs['Base Color']); return m
# ---------------------------------------------------------------- kaplar
def rr(w,h,r,n=14):
    P=[]
    for cx,cy,a in((w/2-r,h/2-r,0),(-w/2+r,h/2-r,90),(-w/2+r,-h/2+r,180),(w/2-r,-h/2+r,270)):
        for i in range(n+1): t=rd(a+90*i/n); P.append((cx+r*cos(t),cy+r*sin(t)))
    return P
def loft(m,katlar,alt=True,loc=(0,0,0),n=14,pah=0):
    """katlar: (en,boy,yarıçap,z)"""
    bm=bmesh.new(); R=[[bm.verts.new((x,y,z)) for x,y in rr(w,h,max(r,.02),n)] for w,h,r,z in katlar]; N=len(R[0])
    for a,b in zip(R,R[1:]):
        for i in range(N): bm.faces.new((a[i],a[(i+1)%N],b[(i+1)%N],b[i]))
    if alt: bm.faces.new(R[-1])
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces); o=bmob(bm,m,loc); return o
class Kap: pass
def kuvet(derin=6.4,seviye=-1.7):
    """Tezgâha gömülü çelik küvet; komşularıyla birlikte, karolar yan yana dizilince dikiş belli olmaz."""
    C=celik(.26,'x'); Cy=celik(.3,'y'); k=Kap(); prof=[]
    for i in range(7): t=pi/2*i/6; prof.append((26.5-.36*(1-sin(t)),32.5-.36*(1-sin(t)),1.3,-.5+.42*sin(t)) if 0 else (26.5-.5*(1-cos(t)),32.5-.5*(1-cos(t)),1.3,-.42+.42*sin(t)))
    prof=[(26.5,32.5,1.3,-.9),(26.5,32.5,1.3,-.42)]+[(26.5-.5*(1-cos(pi/2*i/6)),32.5-.5*(1-cos(pi/2*i/6)),1.25,-.42+.42*sin(pi/2*i/6)) for i in range(1,7)]
    e=.55; ust=[(IW+1.15-2*e*sin(pi/2*i/7)*1,IH+1.15-2*e*sin(pi/2*i/7),IR+.5-.25*sin(pi/2*i/7),-e*(1-cos(pi/2*i/7))) for i in range(8)]
    # çelikte hafif çökük bant
    ic=[(IW-.15,IH-.15,IR,-1.2),(IW-.5,IH-.5,IR-.1,-derin+1.4)]+[(IW-.5-2.4*(1-cos(pi/2*i/6)),IH-.5-2.4*(1-cos(pi/2*i/6)),IR-.1-.9*(1-cos(pi/2*i/6)),-derin+1.4-1.4*sin(pi/2*i/6)) for i in range(1,7)]
    for ix in(-1,0,1):
        for iy in(-1,0,1):
            o=loft(C,prof+[(25.0,31.0,1.2,.02)]+ust+ic,True,(ix*KW,iy*KH,0)); 
            if not ix and not iy: k.ob=o
    kutu(mal('#26292b',.5,.6),0,0,-9,90,110,.4,0)
    k.d=lambda x,y:_rrd(x,y,IW-.5,IH-.5,IR); k.z=seviye-2.7; k.dip=-derin; k.s=seviye; k.w,k.h=IW,IH; k.tip='kuvet'; return k
def _rrd(x,y,w,h,r):
    qx=np.abs(x)-(w/2-r); qy=np.abs(y)-(h/2-r); return -(np.hypot(np.maximum(qx,0),np.maximum(qy,0))+np.minimum(np.maximum(qx,qy),0)-r)
def tabak(cukur=False):
    """Beyaz lokanta tabağı"""
    P=mal('#f3f1ea',.16,0,.5,sss=.1); k=Kap(); s=1
    L=[(0,.0),(5.2,.0),(6.6,.12),(7.6,.55),(8.35,1.35),(8.8,1.75),(9.6,1.95),(11.0,2.25),(11.35,2.4),(11.5,2.36),(11.4,2.2),(9.7,1.6),(8.6,1.2),(7.6,.3),(6.4,-.35),(6.0,-.6),(5.6,-.6),(5.4,-.3),(0,-.3)]
    if cukur: L=[(0,.0),(4.0,.0),(5.6,.25),(6.9,1.1),(7.8,2.4),(8.2,3.6),(8.5,3.85),(8.75,3.7),(8.4,2.6),(7.5,1.0),(6.0,-.1),(4.4,-.5),(4.2,-.9),(3.8,-.9),(3.7,-.4),(0,-.4)]
    k.ob=donel(P,0,0,0,pr2(L),seg=128); R=7.9 if cukur else 8.7
    k.d=lambda x,y:R-np.hypot(x,y); k.z=0; k.s=2.7 if cukur else 1.15; k.w=k.h=2*R; k.tip='cukur' if cukur else 'tabak'; k.R=R
    if 1: # kenarda ince kırmızı çizgi
        r0=8.12 if cukur else 10.75; z0=3.72 if cukur else 2.235
    return k
def pr2(L):
    from lib import pr; return pr(L,5)
# ---------------------------------------------------------------- örnekleme
def ornekle(obs,P,Q,S=None,sec=None):
    """obs: kaynak nesneler; P konum, Q dördey (w,x,y,z), S ölçek"""
    P=np.asarray(P,float); Q=np.asarray(Q,float); N=len(P)
    S=np.ones((N,3)) if S is None else np.asarray(S,float); S=np.repeat(S[:,None],3,1) if S.ndim==1 else S
    sec=rng.integers(0,len(obs),N) if sec is None else np.asarray(sec); out=[]
    for i,o in enumerate(obs):
        q=sec==i
        if not q.any(): continue
        me=bpy.data.meshes.new('p'); me.from_pydata(P[q].tolist(),[],[])
        a=me.attributes.new('don','QUATERNION','POINT'); a.data.foreach_set('value',Q[q].astype('f').ravel()); a=me.attributes.new('olc','FLOAT_VECTOR','POINT'); a.data.foreach_set('vector',S[q].astype('f').ravel())
        g=bpy.data.node_groups.new('g','GeometryNodeTree'); g.interface.new_socket('G',in_out='INPUT',socket_type='NodeSocketGeometry'); g.interface.new_socket('G',in_out='OUTPUT',socket_type='NodeSocketGeometry')
        n=g.nodes; gi=n.new('NodeGroupInput'); go=n.new('NodeGroupOutput'); ip=n.new('GeometryNodeInstanceOnPoints'); oi=n.new('GeometryNodeObjectInfo'); oi.inputs[0].default_value=o; oi.inputs['As Instance'].default_value=True
        d=n.new('GeometryNodeInputNamedAttribute'); d.data_type='QUATERNION'; d.inputs[0].default_value='don'; s=n.new('GeometryNodeInputNamedAttribute'); s.data_type='FLOAT_VECTOR'; s.inputs[0].default_value='olc'
        l=g.links.new; l(gi.outputs[0],ip.inputs['Points']); l(oi.outputs['Geometry'],ip.inputs['Instance']); l(d.outputs[0],ip.inputs['Rotation']); l(s.outputs[0],ip.inputs['Scale']); l(ip.outputs[0],go.inputs[0])
        x=bpy.data.objects.new('i',me); bpy.context.scene.collection.objects.link(x); m=x.modifiers.new('g','NODES'); m.node_group=g; out.append(x)
    return out
def sakla(*obs):
    for o in obs: o.location=(0,0,-400); o.hide_render=False
    return list(obs)
def kopya(o):
    """dönüşümü sıfır kaynak nesne (kameradan uzakta)"""
    o.hide_render=True; return o
def donR(N,egim=1.0):
    """rastgele yön; egim: yataydan sapma (radyan, normal dağılım)"""
    Q=np.zeros((N,4)); a=rng.uniform(0,2*pi,N); b=rng.normal(0,egim,N); c=rng.uniform(0,2*pi,N)
    for i in range(N): q=Quaternion((0,0,1),a[i])@Quaternion((0,1,0),b[i])@Quaternion((1,0,0),c[i]); Q[i]=q
    return Q
def puru(o,g,ol=.6,seed=0,sek=1):
    for v in o.data.vertices: n=v.normal.copy(); v.co+=n*g*noise.fractal(v.co*ol+Vector((seed*9.1,seed*3.3,0)),1,2,4)
    return o
def elips(m,a,b,c,sub=4,puruz=0,ol=1,seed=0,buk=0,kose=2.0):
    bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=sub,radius=1)
    for v in bm.verts:
        p=v.co
        if kose!=2: s=(abs(p.x)**kose+abs(p.y)**kose+abs(p.z)**kose)**(-1/kose); p=p*s
        q=Vector((p.x*a,p.y*b,p.z*c)); q.y+=buk*((p.x)**2-.3)
        if puruz: q+=v.co.normalized()*puruz*noise.fractal(q*ol+Vector((seed*7.7,seed*3.1,seed)),1,2,4)
        v.co=q
    return kopya(bmob(bm,m))
# ---------------------------------------------------------------- fizik
def dok(kap,parts,sayi,sure=90,ust=None,once=[],olcek=(.92,1.08),yatik=.5,surt=.5,bosluk=1.0,yer=None):
    """Nesneleri kaba bırakır (Bullet). Döner: P,Q,S,sec"""
    s=bpy.context.scene
    if not s.rigidbody_world: bpy.ops.rigidbody.world_add(); s.rigidbody_world.collection=bpy.data.collections.new('rb'); 
    s.gravity=(0,0,-120); w=s.rigidbody_world; w.enabled=True; w.point_cache.frame_start=1; w.point_cache.frame_end=sure+5; w.substeps_per_frame=8; w.solver_iterations=14
    C=w.collection; s.frame_set(1)
    # kabın çarpışma duvarı: iç yüzeyden taşmasın
    z0=kap.z; bm=bmesh.new(); 
    if kap.tip=='kuvet':
        R=[[bm.verts.new((x,y,z)) for x,y in rr(w_,h_,r)] for w_,h_,r,z in((IW-.6,IH-.6,IR,60),(IW-.6,IH-.6,IR,z0+1.4),(IW-2,IH-2,IR,z0+.3),(IW-4,IH-4,2,z0))]
    else:
        pf=[(kap.R-.1,60),(kap.R-.1,kap.s+.4),(kap.R-1.0,.75),(kap.R-2.4,.15)] if kap.tip=='tabak' else [(kap.R-.1,60),(kap.R-.2,2.6),(6.7,1.2),(5.4,.3)]
        R=[[bm.verts.new((r*cos(2*pi*i/60),r*sin(2*pi*i/60),z)) for i in range(60)] for r,z in pf]
    for a,b in zip(R,R[1:]):
        for i in range(len(a)): bm.faces.new((a[i],a[(i+1)%len(a)],b[(i+1)%len(a)],b[i]))
    bm.faces.new(R[-1]); g=bmob(bm,None); g.hide_render=True; silc=[g]
    def ekle(o,tip,sekil): 
        C.objects.link(o); o.rigid_body.type=tip; o.rigid_body.collision_shape=sekil; o.rigid_body.friction=surt; o.rigid_body.restitution=0; o.rigid_body.use_margin=True; o.rigid_body.collision_margin=.02
    bpy.context.view_layer.update(); ekle(g,'PASSIVE','MESH')
    for o in once: 
        if o.name not in C.objects: ekle(o,'PASSIVE','CONVEX_HULL'); silc.append(o)
    # serbest bırakma ızgarası
    hafif=[]; boy=[]
    for p in parts:
        me=p.data; co=np.array([v.co for v in me.vertices]); r=np.abs(co).max(0); boy.append(r)
        # hafif dışbükey gövde
        bm=bmesh.new(); K=co[rng.choice(len(co),min(len(co),220),False)] if len(co)>220 else co
        [bm.verts.new(c) for c in K]; r_=bmesh.ops.convex_hull(bm,input=bm.verts); bmesh.ops.delete(bm,geom=[v for v in bm.verts if not v.link_faces],context='VERTS'); h=bpy.data.meshes.new('h'); bm.to_mesh(h); bm.free(); hafif.append(h)
    ad=np.max([b.max() for b in boy])*2*bosluk; L=[]; sec=rng.integers(0,len(parts),sayi); S=rng.uniform(*olcek,sayi); Q=donR(sayi,yatik); i=0; z=(ust if ust is not None else kap.s)+ad*.6
    while i<sayi:
        xs=np.arange(-kap.w/2+ad*.5,kap.w/2-ad*.45,ad); ys=np.arange(-kap.h/2+ad*.5,kap.h/2-ad*.45,ad); H=[(x,y) for x in xs for y in ys if kap.d(x,y)>ad*.45 and (yer is None or yer(x,y))]; rng.shuffle(H)
        if not H: raise SystemExit('yer yok')
        for x,y in H:
            if i>=sayi: break
            o=bpy.data.objects.new('t',hafif[sec[i]]); s.collection.objects.link(o); o.rotation_mode='QUATERNION'; o.location=(x+rng.uniform(-.1,.1)*ad,y+rng.uniform(-.1,.1)*ad,z); o.rotation_quaternion=Q[i]; o.scale=(S[i],)*3; o.hide_render=True; L.append(o); i+=1
        z+=ad*.75
    for o in L: C.objects.link(o)
    bpy.context.view_layer.update()
    for o in L: r=o.rigid_body; r.type='ACTIVE'; r.collision_shape='CONVEX_HULL'; r.friction=surt; r.restitution=0; r.linear_damping=.1; r.angular_damping=.3; r.use_margin=True; r.collision_margin=.02
    for f in range(1,sure+1): s.frame_set(f)
    dg=bpy.context.evaluated_depsgraph_get(); P=[];Qo=[]
    for o in L: M=o.evaluated_get(dg).matrix_world; P.append(M.to_translation()); Qo.append(M.to_quaternion())
    for o in L+silc:
        if o in once: C.objects.unlink(o)
        else: bpy.data.objects.remove(o)
    w.enabled=False; s.frame_set(1); P=np.array(P); ok=P[:,2]>kap.z-1; print('dok',sayi,'z',P[:,2].min().round(2),P[:,2].max().round(2),np.percentile(P[:,2],80).round(2),ok.sum(),flush=True)
    return P[ok],np.array(Qo)[ok],S[ok],sec[ok]
# ---------------------------------------------------------------- yükseklik haritası ve sos
class Harita:
    def __init__(s,kap,c=.11):
        s.c=c; s.w=kap.w/2+.6; s.h=kap.h/2+.6; s.nx=int(2*s.w/c); s.ny=int(2*s.h/c); s.H=np.full((s.nx,s.ny),-99.); x=(np.arange(s.nx)+.5)*c-s.w; y=(np.arange(s.ny)+.5)*c-s.h; s.X,s.Y=np.meshgrid(x,y,indexing='ij'); s.D=kap.d(s.X,s.Y); s.kap=kap
    def ekle(s,V):
        i=((V[:,0]+s.w)/s.c).astype(int); j=((V[:,1]+s.h)/s.c).astype(int); q=(i>=0)&(j>=0)&(i<s.nx)&(j<s.ny); np.maximum.at(s.H,(i[q],j[q]),V[q,2])
    def tane(s,parts,P,Q,S,sec):
        for k,p in enumerate(parts):
            co=np.array([v.co for v in p.data.vertices]); co=co[::max(1,len(co)//700)]
            for i in np.where(sec==k)[0]: R=np.array(Quaternion(Q[i]).to_matrix()); s.ekle((co*S[i])@R.T+P[i])
    def nesne(s,o):
        M=np.array(o.matrix_basis); V=np.empty(len(o.data.vertices)*3); o.data.vertices.foreach_get('co',V); V=V.reshape(-1,3); s.ekle(V@M[:3,:3].T+M[:3,3])
def bulan(A,sig):
    r=int(3*sig)+1; k=np.exp(-.5*(np.arange(-r,r+1)/sig)**2); k/=k.sum()
    for ax in(0,1): A=np.apply_along_axis(lambda v:np.convolve(np.pad(v,r,mode='edge'),k,'valid'),ax,A)
    return A
def sos(har,m,sev,menisk=.16,sig=.22,dalga=.03,film=0,kenar=.1,ic=0,ort=None):
    """Tanelerin arasında yükselen sıvı"""
    c=har.c; M=(har.H>sev).astype(float); Z=sev+menisk*np.clip(bulan(M,sig/c)*1.6,0,1)
    n=np.array([[noise.fractal(Vector((x*.35,y*.35,sev)),1,2,3) for y in har.Y[0,::4]] for x in har.X[::4,0]]); n=np.kron(n,np.ones((4,4)))[:har.nx,:har.ny]; n=np.pad(n,((0,har.nx-n.shape[0]),(0,har.ny-n.shape[1])),mode='edge'); Z+=dalga*bulan(n,3.5)
    if film: Hm=np.where(har.H>-50,har.H,sev-1); Z=np.maximum(Z,bulan(Hm,.12/c)+film)
    Z+=kenar*np.exp(-np.clip(har.D,0,9)/.18)
    if ort is not None: Z=ort(har,Z)
    q=har.D>-.25-ic; idx=np.full(q.shape,-1); idx[q]=np.arange(q.sum()); V=np.stack([har.X[q],har.Y[q],Z[q]],1); a,b,c_,d=idx[:-1,:-1],idx[1:,:-1],idx[1:,1:],idx[:-1,1:]; f=(a>=0)&(b>=0)&(c_>=0)&(d>=0); F=np.stack([a[f],b[f],c_[f],d[f]],1)
    me=bpy.data.meshes.new('sos'); me.from_pydata(V.tolist(),[],F.tolist()); har.Z=Z
    if hasattr(har,'A'): at=me.attributes.new('yag','FLOAT','POINT'); at.data.foreach_set('value',har.A[q].astype('f'))
    return ob(me,m)
def yuz(har,x,y,A=None):
    A=har.Z if A is None else A; i=np.clip(((np.asarray(x)+har.w)/har.c).astype(int),0,har.nx-1); j=np.clip(((np.asarray(y)+har.h)/har.c).astype(int),0,har.ny-1); return A[i,j]
def sosmal(h1,h2,h3=None,p=.12,sss=.35,rad=(.6,.18,.06),kat=.6,ol=.35,bump=.05,bol=5):
    m=ye(h1,None,h2,p=p,sss=sss,rad=rad,kat=kat,kp=.05,ol=ol,bump=bump,bol=bol,es=(.35,.65)); return m
def yag(har,n,renk='#e06a10',r=(.08,.42),kal=.05,uyg=None,kosul=None):
    """Yüzen yağ gözleri: ince mercek, renkli cam"""
    m=mal(renk,.03,0,0,gec=1,ior=1.3); bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=4,radius=1); o=kopya(bmob(bm,m)); P=[];S=[]; g=0
    while len(P)<n and g<n*60:
        g+=1; x=rng.uniform(-har.w,har.w); y=rng.uniform(-har.h,har.h); q=r[0]+(r[1]-r[0])*rng.random()**2.6
        if har.kap.d(x,y)<q+.1: continue
        if yuz(har,x,y,har.H)>yuz(har,x,y)-.04: continue
        if kosul is not None and not kosul(x,y): continue
        if any((x-a)**2+(y-b)**2<(q+s_[0])**2 for (a,b,_),s_ in zip(P,S)): continue
        P.append((x,y,float(yuz(har,x,y)))); S.append((q,q*rng.uniform(.8,1.1),kal*(.5+q)))
    Q=np.zeros((len(P),4)); Q[:,0]=1
    if P: ornekle([o],P,Q,np.array(S))
def yagla(m,ol=1.6,renk='#ee7413',rmax=.36,yogun=.55,ol2=None,kume=.25):
    """Gölgelendiricide yağ gözleri: pürüzsüz, kenarı kabarık daireler (iki boy)"""
    nt=m.node_tree; b=nt.nodes['Principled BSDF']; tc=dn(nt,'TexCoord'); T=[]
    for k,o in enumerate((ol,ol2 or ol*2.7)):
        v=dn(nt,'TexVoronoi'); v.voronoi_dimensions='2D'; v.inputs['Scale'].default_value=o; mp=dn(nt,'Mapping'); mp.inputs['Location'].default_value=(k*3.3,k*1.7,0); nt.links.new(tc.outputs['Object'],mp.inputs[0]); nt.links.new(mp.outputs[0],v.inputs['Vector'])
        sp=dn(nt,'SeparateColor'); nt.links.new(v.outputs['Color'],sp.inputs[0]); kn=dn(nt,'Math',operation='MULTIPLY_ADD'); nt.links.new(sp.outputs[0],kn.inputs[0]); kn.inputs[1].default_value=rmax/.55; kn.inputs[2].default_value=-rmax*(1/.55-1)+(yogun-.55)*.4
        ex=dn(nt,'Math',operation='SUBTRACT'); nt.links.new(kn.outputs[0],ex.inputs[0]); nt.links.new(v.outputs['Distance'],ex.inputs[1]); T.append(aralik(nt,ex.outputs[0],0,.035))
    mx=dn(nt,'Math',operation='MAXIMUM'); nt.links.new(T[0],mx.inputs[0]); nt.links.new(T[1],mx.inputs[1]); km=aralik(nt,gurultu(nt,kume,3),.40,.56); ml=dn(nt,'Math',operation='MULTIPLY'); nt.links.new(mx.outputs[0],ml.inputs[0]); nt.links.new(km,ml.inputs[1]); q=ml.outputs[0]
    I=b.inputs; es=I['Base Color'].links[0].from_socket if I['Base Color'].links else None
    if es is None: rg=dn(nt,'RGB'); rg.outputs[0].default_value=I['Base Color'].default_value; es=rg.outputs[0]
    nt.links.new(karis(nt,q,es,renk),I['Base Color']); p0=I['Roughness'].default_value
    nt.links.new(aralik(nt,q,0,1,p0,.02),I['Roughness']) if not I['Roughness'].links else None
    bp=dn(nt,'Bump'); bp.inputs['Strength'].default_value=.55; bp.inputs['Distance'].default_value=.045; nt.links.new(q,bp.inputs['Height'])
    if I['Normal'].links: nt.links.new(I['Normal'].links[0].from_socket,bp.inputs['Normal'])
    nt.links.new(bp.outputs[0],I['Normal']); return m
def bula(m,renk,z0,z1,ol=.9,guc=.75):
    """Sosun taneye bulaşması: aşağıya indikçe ve lekeli"""
    nt=m.node_tree; b=nt.nodes['Principled BSDF']; g=dn(nt,'NewGeometry'); s=dn(nt,'SeparateXYZ'); nt.links.new(g.outputs['Position'],s.inputs[0]); n=gurultu(nt,ol,5,koord=g.outputs['Position']); a=dn(nt,'Math',operation='MULTIPLY_ADD'); nt.links.new(n,a.inputs[0]); a.inputs[1].default_value=(z1-z0)*1.6; nt.links.new(s.outputs[2],a.inputs[2]); f=aralik(nt,a.outputs[0],z0+(z1-z0)*.8,z1+(z1-z0)*.8,guc,.0)
    es=b.inputs['Base Color'].links[0].from_socket; nt.links.new(karis(nt,f,es,renk),b.inputs['Base Color']); return m
def serp(har,obs,n,egim=.35,yuk=.02,olc=(.7,1.2),kosul=None,H=None,batik=0):
    """Üste serpilen kuru nane, pul biber, maydanoz"""
    A=np.maximum(har.Z,har.H) if H is None else H; P=[]; g=0
    while len(P)<n and g<n*80:
        g+=1; x=rng.uniform(-har.w,har.w); y=rng.uniform(-har.h,har.h)
        if har.kap.d(x,y)<.35 or (kosul is not None and not kosul(x,y)): continue
        P.append((x,y,float(yuz(har,x,y,A))+yuk-batik))
    return ornekle(obs,P,donR(len(P),egim),rng.uniform(*olc,len(P)))
def pul(m,r=.12,kal=.018,seed=0,n=7):
    """kırık pul: pul biber, ince maydanoz"""
    bm=bmesh.new(); q=np.random.default_rng(seed); A=np.sort(q.uniform(0,2*pi,n)); T=[bm.verts.new((r*q.uniform(.6,1.2)*cos(a),r*q.uniform(.45,.9)*sin(a),kal+q.uniform(-.02,.03))) for a in A]; B=[bm.verts.new((v.co.x,v.co.y,v.co.z-kal)) for v in T]
    bm.faces.new(T); bm.faces.new(B[::-1]); [bm.faces.new((T[i],B[i],B[(i+1)%n],T[(i+1)%n])) for i in range(n)]; bmesh.ops.recalc_face_normals(bm,faces=bm.faces); o=bmob(bm,m,yum=False); return kopya(o)
def yaprak(m,L=.6,w=.22,kiv=.12,dis=0,n=10):
    """nane, maydanoz yaprağı"""
    bm=bmesh.new(); R=[]
    for i in range(n+1):
        t=i/n; e=w*sin(pi*t**.8)**.8*(1+dis*(.5 if i%2 else -.5)); x=(t-.5)*L; z=kiv*L*(1-(2*t-1)**2); R.append([bm.verts.new((x,e*s,z+abs(s)*kiv*.5*e*2)) for s in(-1,-.5,0,.5,1)])
    for a,b in zip(R,R[1:]):
        for i in range(4): bm.faces.new((a[i],b[i],b[i+1],a[i+1]))
    bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-4); o=bmob(bm,m); k=o.modifiers.new('k','SOLIDIFY'); k.thickness=.02; return kopya(o)
def govde(nok,yar,m,seg=28,kesit=None,kapat=True):
    """nokta dizisi boyunca süpürülen kesit (biber, fasulye, sarma). kesit(açı,t)->çarpan"""
    bm=bmesh.new(); P=[Vector(p) for p in nok]; R=[]; up=Vector((0,0,1)); n=len(P)
    for i,p in enumerate(P):
        T=(P[min(n-1,i+1)]-P[max(0,i-1)]).normalized(); a=T.cross(up); a=a.normalized() if a.length>1e-4 else Vector((1,0,0)); b=a.cross(T); t=i/(n-1); r=yar[i] if hasattr(yar,'__len__') else yar(t); rw=[]
        for j in range(seg):
            q=2*pi*j/seg; k=kesit(q,t) if kesit else (1,1); k=k if isinstance(k,tuple) else (k,k); rw.append(bm.verts.new(p+a*cos(q)*r*k[0]+b*sin(q)*r*k[1]))
        R.append(rw)
    for a,b in zip(R,R[1:]):
        for j in range(seg): bm.faces.new((a[j],a[(j+1)%seg],b[(j+1)%seg],b[j]))
    if kapat: bm.faces.new(R[0][::-1]); bm.faces.new(R[-1])
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces); return bmob(bm,m)
# ---------------------------------------------------------------- ışık ve çekim
def isiklar(kap):
    hdri('interior',.42,150)
    isik('AREA',-32,44,72,30000,'#fffdf8',38,30,(0,0,-2))      # pencere: sol arkadan, sıvının ayna yönünün hemen dışında
    isik('AREA',56,4,30,8000,'#ffbf7d',12,34,(0,0,-2))          # sağdan sıcak kenar
    isik('AREA',0,-50,60,2200,'#eaf1ff',40,20,(0,0,0))          # önden hafif dolgu
def cekim(kap,yol,px=640,orn=96,poz=0.0):
    s=bpy.context.scene; isiklar(kap); c=bpy.data.cameras.new('k'); o=bpy.data.objects.new('k',c); s.collection.objects.link(o); s.camera=o; c.type='ORTHO'; c.sensor_fit='HORIZONTAL'; c.clip_end=600
    r=s.render
    if kap.tip=='kuvet': c.ortho_scale=KW; oran=KH*cos(EG)/KW; zc=0
    else: c.ortho_scale=24.6 if kap.tip=='tabak' else 18.8; oran=1; zc=1.2; r.film_transparent=True
    d=100; o.location=(0,-d*sin(EG),zc+d*cos(EG)); o.rotation_euler=(EG,0,0)
    if kap.tip=='kuvet': c.dof.use_dof=True; c.dof.focus_distance=d-kap.s; c.dof.aperture_fstop=.5
    r.resolution_x=px; r.resolution_y=round(px*oran); r.image_settings.file_format='PNG'; r.filepath=yol; r.image_settings.color_mode='RGBA' if kap.tip!='kuvet' else 'RGB'
    q=s.cycles; q.samples=orn; q.use_adaptive_sampling=True; q.adaptive_threshold=.02; q.use_denoising=True; q.denoiser='OPENIMAGEDENOISE'; q.max_bounces=10; q.sample_clamp_indirect=8; q.caustics_reflective=False; q.caustics_refractive=False
    s.view_settings.view_transform='AgX'; s.view_settings.look='AgX - Medium High Contrast'; s.view_settings.exposure=poz; bpy.ops.render.render(write_still=True)
