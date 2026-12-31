"""Dört Buçuk: tek somunun hamurdan ekmeğe hâlleri. 1 birim = 10 cm. Ağ sabittir; şekil ve doku numpy ile durumdan hesaplanır."""
import sys; sys.path.insert(0,'/root/oda')
from lib import *
import numpy as np, os
from math import pi
TAU=2*pi; ONB='/root/yeni/firin/c'
L=26.0            # yüzeyin tepeden dibe açılmış yarıçapı (cm)
DY=20.0           # doku yarı eni (cm)
def yum(a,b,x): x=np.clip((x-a)/(b-a),0,1); return x*x*(3-2*x)
def fgur(n,seed,lo,hi,beta=1.0,yon=None):
    """n x n sarmal gürültü; dalga boyu [lo,hi] piksel arası; ortalama 0, sapma 1"""
    q=np.random.default_rng(seed); F=np.fft.rfft2(q.standard_normal((n,n)).astype(np.float32)); fy=np.fft.fftfreq(n)[:,None]; fx=np.fft.rfftfreq(n)[None]
    if yon: fy=fy*yon[0]; fx=fx*yon[1]
    f=np.sqrt(fx*fx+fy*fy); f[0,0]=1; w=f**-beta*np.exp(-(f*lo)**2*.5)*(1-np.exp(-(f*hi)**2*.5)); w[0,0]=0
    a=np.fft.irfft2(F*w,(n,n)).astype(np.float32); return a/a.std()
def bul(a,s):
    n=a.shape[0]; fy=np.fft.fftfreq(n)[:,None]; fx=np.fft.rfftfreq(a.shape[1])[None]; return np.fft.irfft2(np.fft.rfft2(a)*np.exp(-2*(pi*s)**2*(fx*fx+fy*fy)),a.shape).astype(np.float32)
def orn2(A,x,y):
    """cm konumunda doku örneği"""
    n=A.shape[0]; u=np.clip((x/DY+1)*.5*n-.5,0,n-1.001); v=np.clip((y/DY+1)*.5*n-.5,0,n-1.001); i=u.astype(np.int32); j=v.astype(np.int32); a=(u-i).astype(np.float32); b=(v-j).astype(np.float32); return (A[j,i]*(1-a)+A[j,i+1]*a)*(1-b)+(A[j+1,i]*(1-a)+A[j+1,i+1]*a)*b
def voron(n,hucre,seed,wx,wy):
    """F1, F2-F1 (piksel) ve hücre rastgelesi; wx,wy bükme"""
    q=np.random.default_rng(seed); m=int(np.ceil(n/hucre))+4; P=q.random((m,m,2)).astype(np.float32); R=q.random((m,m)).astype(np.float32)
    Y,X=np.mgrid[0:n,0:n].astype(np.float32); X=X+wx+hucre*1.5; Y=Y+wy+hucre*1.5; ci=np.clip((X/hucre).astype(int),1,m-2); cj=np.clip((Y/hucre).astype(int),1,m-2); f1=np.full((n,n),1e9,np.float32); f2=f1.copy(); r=np.zeros((n,n),np.float32)
    for dj in(-1,0,1):
        for di in(-1,0,1):
            i,j=ci+di,cj+dj; p=P[j,i]; d=np.hypot((i+p[...,0])*hucre-X,(j+p[...,1])*hucre-Y); k=d<f1; f2=np.where(k,f1,np.minimum(f2,d)); r=np.where(k,R[j,i],r); f1=np.where(k,d,f1)
    return f1,f2-f1,r
# ---- çizik hattı (cm, açılmış yüzey)
XC=8.8; HW=2.3
def hat(x): return .2-.026*(x+1.5)**2
def egim_(x): return -.052*(x+1.5)
def daral(x): return np.sqrt(np.clip(1-((x+.2)/XC)**2,0,1))**.9
def bant(x,y):
    """d: hattan dik uzaklık (cm, + = kulak yanı), hw: yerel yarı en, dar"""
    e=egim_(x); d=(y-hat(x))/np.sqrt(1+e*e); t=daral(x); return d,HW*t,t
def kapat(x,y,w):
    """dinlenme alanındaki (x,y) noktasının, bant yarı eni w*dar iken alanı; (yeni y)"""
    d,hw,t=bant(x,y); wt=np.minimum(w,HW)*t if np.isscalar(w) else w*t; a=np.abs(d); s=np.sign(d); dis=np.maximum(a-hw,0); k=np.exp(-(dis/6.5)**1.5)
    dn=np.where(a<=hw,d*wt/np.maximum(hw,1e-4),s*(a+(wt-hw)*k)); return dn
_D={}
def doku(n):
    """durağan alanlar (önbellekli)"""
    if n in _D: return _D[n]
    f=f'{ONB}/doku{n}.npz'
    if os.path.exists(f): _D[n]=dict(np.load(f)); return _D[n]
    pc=n/(2*DY) # piksel/cm
    g=((np.arange(n)+.5)/n*2-1)*DY; X,Y=np.meshgrid(g,g); X=X.astype(np.float32); Y=Y.astype(np.float32)
    d,hw,t=bant(X,Y); ic=np.clip((hw-np.abs(d))*pc/1.5+.5,0,1)*(t>0); v=np.clip(d/np.maximum(hw,1e-3),-1,1)
    dn=kapat(X,Y,.02); e=egim_(X); yk=hat(X)+dn*np.sqrt(1+e*e) # kapalı hâldeki yer
    n1=fgur(n,1,2,30*pc/10,1.0); n2=fgur(n,2,.25*pc,3*pc,1.2); n3=fgur(n,3,1.5*pc,12*pc,1.4); n0=fgur(n,4,.8,.25*pc,.4)
    al=yum(.52,.66,v)*ic; nk=[]
    for z in(n0,n1,n2): zz=orn2(np.roll(z,n//2,0),X*1.25,(d*3.6)); zz=zz/zz.std(); nk.append(z*(1-al)+zz*al)
    n0,n1,n2=nk
    n3c=orn2(n3,X,yk); n2c=orn2(n2,X,yk); n1c=orn2(n1,X,yk)
    r=np.hypot(X*1.02,yk)+.10*n3c+.03*n2c; fi=np.arctan2(yk,X); ar=1.02 # kamış aralığı cm
    s=r/ar+fi/TAU*1.0; fr=s-np.floor(s); tepe=np.exp(-((fr-.5)/.235)**2*1.0) # sarmal kamış
    # kamışın sarımları: hat boyunca hafif kesikler
    lif=np.sin(fi*r*7.5+n2c*1.2)*.5+.5
    un=tepe*1.22-.36+.21*n2c+.24*n1c+.17*n0+.20*np.roll(n3,n//6,0)-.16*lif
    un=yum(.02,.98,un)*(1-.75*yum(11.0,16.5,r+.8*n3)); un=np.maximum(un,.30*yum(.5,1.9,n1*.7+n0*.6+.3*n3)) # arada serpinti
    un=un*(1-ic)
    # topun üstüne serpilen un
    un0=yum(.15,2.2,n1c*.8+n0*.7+n3c*.45+.55-.05*np.hypot(X,Y))*.85
    # kabuk: ince çatlak ağı, kabarcık, benek
    wx,wy=(n2*.10+n1*.02)*pc,(np.roll(n2,n//3,0)*.10+np.roll(n1,n//3,1)*.02)*pc
    _,e1,_=voron(n,1.15*pc,11,wx,wy); _,e2,rr=voron(n,.42*pc,12,wx*.6,wy*.6)
    kal=np.clip(.6+.5*np.roll(n3,n//4,0),.0,1.6)
    c1=np.exp(-(e1/(.020*pc*(.5+kal)+.35))**2)*yum(.15,.8,kal); c2=np.exp(-(e2/(.012*pc+.3))**2)*yum(.75,1.3,kal+.25*n2)*.5
    cat=np.maximum(c1,c2)*(1-ic)
    kb=np.zeros((n,n),np.float32); q=np.random.default_rng(21); yer=yum(-.4,1.4,np.roll(n3,n//5,1)+.2*n2)
    for say,a,b in((5200,.05,.10),(1500,.09,.19),(190,.18,.33)):
        for _ in range(say):
            cx,cy=q.integers(8,n-8,2); 
            if q.random()>yer[cy,cx]*.9+.1: continue
            R=q.uniform(a,b)*pc; k=int(R*1.5)+2; y0,y1,x0,x1=max(0,cy-k),min(n,cy+k),max(0,cx-k),min(n,cx+k); yy,xx=np.mgrid[y0:y1,x0:x1]; th=q.random()*pi; el=q.uniform(.75,1.3); dx,dy=xx-cx,yy-cy; U=(dx*np.cos(th)+dy*np.sin(th))/(R*el); V=(-dx*np.sin(th)+dy*np.cos(th))/(R/el); h=np.clip(1-(U*U+V*V),0,1); kb[y0:y1,x0:x1]=np.maximum(kb[y0:y1,x0:x1],np.sqrt(h)*(R/pc)*(.35+.4*q.random()))
    # bant içi: enine yırtılma lifleri + gözenek
    a1=fgur(n,31,.06*pc,1.8*pc,1.2,(.6,1)); a2=fgur(n,32,.03*pc,.5*pc,.8,(.8,1)); _,g1,_=voron(n,.36*pc,33,a1*.10*pc,a2*.10*pc); goz=np.exp(-(g1/(.05*pc))**2)
    yir=(a1*.55+a2*.35)*(1-.75*yum(.45,.72,v))
    _D[n]={k:np.asarray(v_,np.float32) for k,v_ in dict(n3c=n3c,ic=ic,v=v,t=t,n0=n0,n1=n1,n2=n2,n3=n3,un=un,un0=un0,cat=cat,kb=kb,yir=yir,goz=goz,r=r,tepe=tepe,x=X,d=d,hw=hw).items()}
    os.makedirs(ONB,exist_ok=True); np.savez(f,**_D[n]); return _D[n]
def srgb(h): return np.array([int(h[i:i+2],16)/255 for i in(1,3,5)],np.float32)
RAMPA=[(0,'#e2d0ab'),(.18,'#e5d0a2'),(.38,'#ddb272'),(.55,'#c98d48'),(.70,'#a9672f'),(.84,'#7c4320'),(1.0,'#4c2716'),(1.25,'#29150e')]
def ramp(b):
    x=[a for a,_ in RAMPA]; C=np.stack([srgb(h) for _,h in RAMPA]); return np.stack([np.interp(b,x,C[:,k]) for k in range(3)],-1).astype(np.float32)
def lineer(c): return np.where(c>.04045,((c+.055)/1.055)**2.4,c/12.92)
# ---- profil
def profil(R,H,zb,Ra,n1,n2=2.3,m=420):
    a=np.linspace(pi/2,0,260); r1=R*np.cos(a)**(2/n1); z1=zb+(H-zb)*np.sin(a)**(2/n1); b=np.linspace(0,-pi/2,160)[1:]; r2=Ra+(R-Ra)*np.cos(b)**(2/n2); z2=zb*(1-np.abs(np.sin(b))**(2/n2)); r=np.concatenate([r1,r2,np.linspace(Ra,0,60)[1:]]); z=np.concatenate([z1,z2,np.zeros(59)])
    s=np.concatenate([[0],np.cumsum(np.hypot(np.diff(r),np.diff(z)))]); u=np.linspace(0,1,m); return np.interp(u*s[-1],s,r),np.interp(u*s[-1],s,z)
HAL={ # R,H,zb,Ra,n1  (10 cm birimi)
 'top':(1.02,.80,.33,.70,1.92),'kab':(1.17,.74,.30,.92,2.15),'pis':(1.19,1.10,.45,.84,1.95),'sep':(1.12,.80,.40,.72,2.05)}
class Somun:
    def __init__(s,N=640,tn=2048,ad='somun'):
        s.N,s.tn=N,tn; g=np.linspace(-1,1,N); A,B=np.meshgrid(g,g); 
        # eş alanlı kare-disk (Shirley)
        k=np.abs(A)>np.abs(B); r=np.where(k,A,B); f=np.where(k,pi/4*B/np.where(A==0,1,A),pi/2-pi/4*A/np.where(B==0,1,B)); q=np.abs(r); q=.70*q+.30*q**3; sg=np.sign(r); s.x=(L*q*sg*np.cos(f)).ravel(); s.y=(L*q*sg*np.sin(f)).ravel()
        s.D=doku(tn); s.S={k:orn2(bul(s.D[k],tn/(2*DY)*.05) if k in('un','un0','tepe','yir') else s.D[k],s.x,s.y) for k in('n1','n2','n3','n3c','r','yir','tepe','kb','un')}
        i=np.arange(N-1); I,J=np.meshgrid(i,i); q0=(J*N+I).ravel(); F=np.stack([q0,q0+1,q0+N+1,q0+N],-1)
        me=bpy.data.meshes.new(ad); me.vertices.add(N*N); me.loops.add(len(F)*4); me.loops.foreach_set('vertex_index',F.astype(np.int32).ravel()); me.polygons.add(len(F)); me.polygons.foreach_set('loop_start',np.arange(0,len(F)*4,4,dtype=np.int32)); me.update(calc_edges=True)
        uv=me.uv_layers.new(name='u'); U=np.stack([(s.x/DY+1)*.5,(s.y/DY+1)*.5],-1)[F.ravel()]; uv.data.foreach_set('uv',U.astype(np.float32).ravel()); me.polygons.foreach_set('use_smooth',np.ones(len(F),bool)); s.me=me; s.F=F
        s.ob=ob(me,None); s.renk=bpy.data.images.new(ad+'r',tn,tn,float_buffer=True); s.yuk=bpy.data.images.new(ad+'h',tn,tn,float_buffer=True); 
        for im in(s.renk,s.yuk): im.colorspace_settings.name='Non-Color'
        s.malzeme(); me.materials.append(s.m); s.sondoku=None
    def yeni(s,t):
        e=t.image; i=bpy.data.images.new('d',s.tn,s.tn,float_buffer=True); i.colorspace_settings.name='Non-Color'; t.image=i; bpy.data.images.remove(e); return i
    def malzeme(s):
        m=s.m=mal('#ffffff',.6); nt=m.node_tree; b=s.b=nt.nodes['Principled BSDF']; uv=nt.nodes.new('ShaderNodeUVMap'); uv.uv_map='u'
        t=nt.nodes.new('ShaderNodeTexImage'); t.image=s.renk; t.extension='EXTEND'; h=nt.nodes.new('ShaderNodeTexImage'); h.image=s.yuk; h.extension='EXTEND'; h.interpolation='Cubic'; s.t1,s.t2=t,h
        for a in(t,h): nt.links.new(uv.outputs[0],a.inputs[0])
        sp=nt.nodes.new('ShaderNodeSeparateColor'); nt.links.new(h.outputs[0],sp.inputs[0]); bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=1; bp.inputs['Distance'].default_value=.1; nt.links.new(sp.outputs[0],bp.inputs['Height'])
        # çok ince pürüz
        tc=nt.nodes.new('ShaderNodeTexCoord'); ng=nt.nodes.new('ShaderNodeTexNoise'); ng.inputs['Scale'].default_value=62; ng.inputs['Detail'].default_value=5; nt.links.new(tc.outputs['Object'],ng.inputs[0]); b2=s.ince=nt.nodes.new('ShaderNodeBump'); b2.inputs['Strength'].default_value=.22; b2.inputs['Distance'].default_value=.006; nt.links.new(ng.outputs[0],b2.inputs['Height']); nt.links.new(bp.outputs[0],b2.inputs['Normal'])
        nt.links.new(t.outputs[0],b.inputs['Base Color']); nt.links.new(sp.outputs[1],b.inputs['Roughness']); nt.links.new(b2.outputs[0],b.inputs['Normal']); b.inputs['Subsurface Radius'].default_value=(.10,.055,.025); b.inputs['Subsurface Scale'].default_value=.6; b.inputs['Specular IOR Level'].default_value=.4
    def sekil(s,mor,w,kes=1.0,ac=0,gun=1.0,kesx=1.0,pur=1.0,kub=0.0):
        """mor: profil (R,H,zb,Ra,n1); w: çizik yarı eni cm; kes: çizik derinliği 0..1; ac: kulak/yarılma 0..1; gun: halka kabartısı; kesx: 0..1 çiziğin ilerlemesi"""
        x,y=s.x,s.y; d,hw,t=bant(x,y); ilk=yum(0,1,((kesx*1.12)*2*XC-(x+XC))/1.4) if kesx<1 else 1.0
        wy=.02+(w-.02)*ilk*(1+.10*ac*np.sin(x*.9+1)); dn=kapat(x,y,wy); e=egim_(x); ek=np.sqrt(1+e*e)
        icte=(np.abs(d)<hw)&(t>0); v=np.where(icte,d/np.maximum(hw,1e-4),0); wt=wy*t; der=kes*ilk*t**.8
        # açılmış kesitin (yana u, dik h) eğrisi
        kx=np.array([-1,-.93,-.6,-.1,.35,.66,.80,.92,1.0]); e_=ac*(.62+.16*np.sin(x*.62+.8)+.13*np.sin(x*1.7))*t**.6; ov=ac*.62*t
        UA=np.array([-1,-.95,-.6,-.1,.40,.80,.92,.94,.90]); HA=np.array([0,-.22,-.16,-.05,-.18,-.52,-.62,-.1,0]) # açık
        UC=np.array([-1,-.8,-.45,-.12,.1,.4,.7,.9,1.0]); HC=np.array([0,-.45,-.95,-1.25,-1.3,-1.0,-.6,-.15,.10]) # taze çizik
        ua=np.interp(v,kx,UA); ha=np.interp(v,kx,HA); uc=np.interp(v,kx,UC); hc=np.interp(v,kx,HC)*.75; a_=min(1,ac*1.6); u=(uc*(1-a_)+ua*a_)*wt; h=(hc*(1-a_)*der+ha*a_*t)
        uc_=np.clip((v-.80)/.2,0,1); u=np.where(icte,u-ov*yum(0,1,uc_),dn); h=np.where(icte,h+e_*yum(0,1,uc_)+ac*.09*s.S['yir']*(1-uc_)*np.clip(1-np.abs(v),0,.4)/.4,0)
        dk=np.maximum(d-hw,0); kul=(d>=hw)&(t>0); g=np.exp(-(dk/1.25)**1.3); u=np.where(kul,dn-ov*g,u); h=np.where(kul,e_*g,h)
        on=(d<=-hw)&(t>0); dk2=np.maximum(-d-hw,0); h=np.where(on,h+ac*.16*np.exp(-(dk2/1.0)**2)*t-0,h)
        h=h+np.where(t>0,0,0); yy=hat(x)+u*ek*1.0; xx=x-0*u
        rho=np.hypot(xx,yy); fi=np.arctan2(yy,xx); pr,pz=profil(*mor); q=np.clip(rho/L,0,1)*(len(pr)-1); r=np.interp(q,np.arange(len(pr)),pr); z=np.interp(q,np.arange(len(pr)),pz)
        ts=np.gradient(np.stack([pr,pz],-1),axis=0); nn=np.stack([-ts[:,1],ts[:,0]],-1); nn/=np.linalg.norm(nn,axis=1)[:,None]+1e-9; nn=nn if nn[5,1]>0 else -nn; nr=np.interp(q,np.arange(len(pr)),nn[:,0]); nz=np.interp(q,np.arange(len(pr)),nn[:,1])
        ust=np.clip(1-(rho-19)/4,0,1); yam=s.S['n3c']*(.055+.085*ac)*ust*(.35+.65*pur)
        h=h+yam+ust*(gun*(.085-.05*yum(9,13.5,s.S['r']))*(s.S['tepe']-.5)*np.where(icte,0,1)*(1-.35*ac)+s.S['kb']*0)
        h=h*.1; r2=r+nr*h; z=z+nz*h; sx=1.03+.03*ac; sy=1-.02*ac; X=r2*np.cos(fi)*sx; Y=r2*np.sin(fi)*sy
        z=np.maximum(z,0)
        if kub: q2=np.clip((rho-17.5)/8.5,0,1); z=z-kub*yum(0,1,q2)+q2**1.2*(1-q2)*.16*np.cos(fi*6+2.2*np.sin(fi*2+1)+q2*2.4)+.05*np.exp(-((q2-1)/.05)**2)
        P=np.stack([X,Y,z],-1); s.P=P; s.me.vertices.foreach_set('co',P.astype(np.float32).ravel()); s.me.update(); return P
    def dokula(s,bake,halka=1.0,nem=0.0,acl=None):
        """bake 0..1; halka: 1 sepet unu, 0 serpme un"""
        k=(round(bake,4),round(halka,3),acl); 
        if k==s.sondoku: return
        s.sondoku=k; D=s.D; ic=D['ic']; v=D['v']; t=D['t']; acl=yum(.2,.9,bake) if acl is None else acl
        un=D['un']*halka+D['un0']*(1-halka)*(1-ic)
        # yerel pişme
        kn=yum(-.0,1,np.clip((v-.72)/.28,0,1))*ic # kulağın ucu
        ks=np.exp(-(np.maximum(D['d']-D['hw'],0)/.55)**1.2)*(D['d']>=D['hw'])*(t>0)*t; kl=np.exp(-(np.maximum(-D['d']-D['hw'],0)/.35)**1.2)*(D['d']<=-D['hw'])*(t>0)*t
        kab=yum(.25,.7,bake); lok=1+.06*D['n3']+.045*D['n2']+.05*D['n1']-.16*yum(13.5,18.5,D['r'])
        b=bake*lok*(1-ic*(.36-.10*D['yir']*.8-.0))+kab*(ks*.30+kn*.42+kl*.12)
        b=b+kab*(np.clip(D['kb']*1.0,0,.12)*-.55+.30*D['cat']*(bake>.0))
        b=b+kab*ic*(.11*D['goz']+.05*D['n0'])-kab*.10*yum(.4,.7,v)*ic
        C=ramp(np.clip(b,0,1.25)); 
        # hamur: ince mat ton, içi daha ıslak
        unr=srgb('#f3ecdd')*(1-kab)+srgb('#eadcc2')*kab; u=np.clip(un*(.96-.12*kab),0,1)[...,None]; u=u*(1-.55*kab*D['cat'][...,None]); C=C*(1-u)+unr*u
        C=C*(1-(1-kab)*ic*.0)[...,None]*(1-np.array([.10,.17,.30])*(((1-kab)*ic)[...,None])); C=C*(1+.02*D['n0'][...,None]); C=lineer(np.clip(C,0,1)).astype(np.float32)
        h=.055*un+kab*(D['kb']*.75-.05*D['cat'])+(1-kab)*D['kb']*.45+ic*(kab*(.034*D['yir']-.045*D['goz'])+(1-kab)*.012*D['yir'])+.004*D['n0']*(1-.7*ic)+.006*D['n1']*(1+kab)
        p=np.clip(.62-.20*kab*np.clip(b,0,1)+.30*un-.10*(1-kab)*ic+.05*D['n1'],.25,1)
        n=s.tn; a=np.ones((n,n,4),np.float32); a[...,:3]=C; s.renk=s.yeni(s.t1); s.renk.pixels.foreach_set(a.ravel()); a[...,0]=h; a[...,1]=p; a[...,2]=0; s.yuk=s.yeni(s.t2); s.yuk.pixels.foreach_set(a.ravel()); s.renk.update(); s.yuk.update()
        s.b.inputs['Subsurface Weight'].default_value=.45*(1-kab)+.08*kab
def kar(a,b,t): return tuple(x*(1-t)+y*t for x,y in zip(a,b))
