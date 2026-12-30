"""Kat Kat: pasta üreteci. 1 birim = 10 cm. Krema yüzeyi spatula darbeleriyle, kesit gözenek gözenek, meyveler tek tek kurulur."""
import sys; sys.path.insert(0,'/root/oda')
from lib import *
import lib, numpy as np
from math import sin,cos,pi,radians as rd,sqrt,atan2
TAU=2*pi
# ------------------------------------------------------------ alanlar (numpy)
def yumusat(a,s,dal=True):
    """hızlı bulanık, x yönünde sarmal"""
    n=max(1,int(s*3)); k=np.exp(-.5*(np.arange(-n,n+1)/s)**2); k/=k.sum()
    b=np.pad(a,((0,0),(n,n)),mode='wrap' if dal else 'edge'); b=np.apply_along_axis(lambda v:np.convolve(v,k,'valid'),1,b)
    b=np.pad(b,((n,n),(0,0)),mode='edge'); return np.apply_along_axis(lambda v:np.convolve(v,k,'valid'),0,b)
def gurultu(q,ny,nx,fy,fx,okt=4,dal=True):
    """sarmal değer gürültüsü, 0 ortalı"""
    out=np.zeros((ny,nx)); g=1; t=0
    for o in range(okt):
        a,b=max(2,int(fy*2**o)),max(2,int(fx*2**o)); G=q.standard_normal((a+3,b+3)); 
        if dal: G[:,b:]=G[:,:3]
        y=np.linspace(0,a,ny,endpoint=False); x=np.linspace(0,b,nx,endpoint=False); yi,xi=y.astype(int),x.astype(int); v,u=y-yi,x-xi; v=v*v*(3-2*v); u=u*u*(3-2*u)
        A=G[yi][:,xi]*(1-u)+G[yi][:,xi+1]*u; B=G[yi+1][:,xi]*(1-u)+G[yi+1][:,xi+1]*u; out+=g*(A*(1-v)[:,None]+B*v[:,None]); t+=g; g*=.5
    return out/t
def spatula(q,en,boy,yog=90,egim=5,sar=True):
    """Palet bıçağı darbeleri. en, boy: birim (10 cm). Dönen: yükseklik (mm)"""
    ny,nx=int(boy*yog),int(en*yog); H=gurultu(q,ny,nx,boy*3,en*2,3)*.5; X,Y=np.meshgrid(np.arange(nx)/yog,np.arange(ny)/yog)
    n=int(en*boy*30)
    for i in range(n):
        cx,cy=q.random()*en,q.uniform(-.05,boy+.05); L=q.uniform(.45,1.5); B=q.uniform(.17,.34); a=rd(q.normal(0,egim)); eg=q.normal(0,.05)
        x0=X-cx; 
        if sar: x0=(x0+en/2)%en-en/2
        y0=Y-cy; u=x0*cos(a)+y0*sin(a); v=-x0*sin(a)+y0*cos(a)-eg*u*u
        m=(np.abs(u)<L/2)&(np.abs(v)<B/2)
        if not m.any(): continue
        us,vs=u[m]/(L/2),v[m]/(B/2)
        uc_=1-.16*vs*vs-.05*np.sin(vs*5+i); k=np.clip((1-np.abs(vs))*B/2/.014,0,1)*np.clip((uc_-us)*L/2/.028,0,1)*np.clip((1+us)*L/2/.35,0,1)
        G=q.standard_normal(26); vi=(vs+1)*12.4; j=vi.astype(int); f=vi-j; f=f*f*(3-2*f); iz=(G[j]*(1-f)+G[j+1]*f)
        yon_=1 if q.random()<.5 else -1
        p=q.normal(0,.38)+.32*yon_*vs+.32*np.abs(vs)**5*(1 if q.random()<.6 else .2)+.055*iz+.75*np.clip((us-uc_+.12)/.12,0,1)**2*np.clip(1-np.abs(vs)**2,0,1)
        H[m]=H[m]*(1-k)+p*k
    return H
def orn(H,u,v,sar=True):
    """çift doğrusal örnekleme; u: sütun oranı (sarmal), v: satır oranı"""
    ny,nx=H.shape; x=(u%1)*nx if sar else np.clip(u,0,1)*(nx-1.001); y=np.clip(v,0,1)*(ny-1.001); xi=np.floor(x).astype(int); yi=np.floor(y).astype(int); a,b=x-xi,y-yi; x1=(xi+1)%nx if sar else np.minimum(xi+1,nx-1); xi%=nx
    return (H[yi,xi]*(1-a)+H[yi,x1]*a)*(1-b)+(H[yi+1,xi]*(1-a)+H[yi+1,x1]*a)*b
def izgara_mesh(P,m,kapali=False,renk=None,sil_=None,yum=True):
    """P: (J,I,3) dizi -> nesne"""
    J,I,_=P.shape; j,i=np.meshgrid(np.arange(J-1),np.arange(I if kapali else I-1),indexing='ij'); i2=(i+1)%I
    F=np.stack([j*I+i,j*I+i2,(j+1)*I+i2,(j+1)*I+i],-1).reshape(-1,4)
    if sil_ is not None: F=F[~sil_[F].all(1)] if sil_.ndim==1 else F
    me=bpy.data.meshes.new('g'); V=P.reshape(-1,3); me.vertices.add(len(V)); me.vertices.foreach_set('co',V.astype(np.float32).ravel()); me.loops.add(len(F)*4); me.loops.foreach_set('vertex_index',F.astype(np.int32).ravel()); me.polygons.add(len(F)); me.polygons.foreach_set('loop_start',np.arange(0,len(F)*4,4,dtype=np.int32)); me.update(calc_edges=True); me.validate()
    if renk is not None:
        for ad,C in renk.items():
            if C.ndim==1: C=np.stack([C,C,C],-1)
            at=me.color_attributes.new(ad,'FLOAT_COLOR','POINT'); at.data.foreach_set('color',np.concatenate([C,np.ones((len(C),1))],1).astype(np.float32).ravel())
    o=ob(me,m,yum=yum); return o
def sakla(o,ad): o['ad']=ad; return o
# ------------------------------------------------------------ malzeme
def krema(h,p=.42,sss=.55,parla=.12):
    m=mal(h,p); b=m.node_tree.nodes['Principled BSDF'].inputs; b['Subsurface Weight'].default_value=sss; b['Subsurface Radius'].default_value=(.06,.045,.03); b['Subsurface Scale'].default_value=.24; b['Coat Weight'].default_value=parla; b['Coat Roughness'].default_value=.3
    nt=m.node_tree; tc=nt.nodes.new('ShaderNodeTexCoord'); n=nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=55; n.inputs['Detail'].default_value=5; bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.09; bp.inputs['Distance'].default_value=.01; nt.links.new(tc.outputs['Object'],n.inputs[0]); nt.links.new(n.outputs[0],bp.inputs['Height']); nt.links.new(bp.outputs[0],b['Normal'])
    # çok hafif ton oynaması
    n2=nt.nodes.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value=3; n2.inputs['Detail'].default_value=4; nt.links.new(tc.outputs['Object'],n2.inputs[0]); mx=nt.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; a=lin(h); mx.inputs[6].default_value=tuple(c*.95 for c in a[:3])+(1,); mx.inputs[7].default_value=tuple(min(1,c*1.05) for c in a[:3])+(1,); nt.links.new(n2.outputs[0],mx.inputs[0]); nt.links.new(mx.outputs[2],b['Base Color'])
    return m
def kesitmal():
    m=mal('#ffffff',.7); nt=m.node_tree; b=nt.nodes['Principled BSDF'].inputs; a=nt.nodes.new('ShaderNodeVertexColor'); a.layer_name='renk'; nt.links.new(a.outputs[0],b['Base Color']); r=nt.nodes.new('ShaderNodeVertexColor'); r.layer_name='pur'; nt.links.new(r.outputs[0],b['Roughness']); b['Subsurface Weight'].default_value=.35; b['Subsurface Radius'].default_value=(.05,.03,.015); b['Subsurface Scale'].default_value=.35; return m
RENK={ # kaplama, pandispanya, krema dolgu, meyve dolgu, duvar, masa
 'vanilya':dict(k='#f8ebd2',s='#f1c873',d='#fff6e6',f='#b3142d'),
 'fistik':dict(k='#a9bf62',s='#bcc065',d='#f6f0dc',f='#7a0f22'),
 'mersin':dict(k='#7a6a94',s='#f6dd88',d='#fbf4ea',f='#3a1c52'),
 'cikolata':dict(k='#522619',s='#57301a',d='#f3e4cc',f='#2c120b')}
# ------------------------------------------------------------ kat
class Kat:
    """Tek pasta katı. bas/son: kesilmiş dilimin açıları (derece) ya da None"""
    def __init__(s,R,h,z0,seed,tur,ince=1.0):
        s.R,s.h,s.z0,s.seed,s.tur,s.ince=R,h,z0,seed,tur,ince; q=s.q=np.random.default_rng(seed); s.cev=TAU*R
        s.H=spatula(q,s.cev,h); s.T=spatula(q,2*R,2*R,yog=70,egim=40,sar=False); s.dud=gurultu(q,2,1024,1,14,3)[0]; s.egr=gurultu(q,2,1024,1,3,2)[0]
        # kenar profili: yan yüz, yuvarlak kenar, üst
        e=.045; a=np.linspace(0,h-e,int(210*h*ince)); k=np.linspace(0,pi/2,int(14*max(1,ince)))[1:]; u=np.linspace(R-e,.0,int(150*R*ince))[1:]
        s.pr=np.concatenate([a*0+R,R-e+e*np.cos(k),u]); s.pz=np.concatenate([a,h-e+e*np.sin(k),u*0+h]); s.nr=np.concatenate([a*0+1,np.cos(k),u*0]); s.nz=np.concatenate([a*0,np.sin(k),u*0+1])
    def yuzey(s,fi,ek=0.0):
        """fi: açı dizisi (rad). (J,I,3) dönen; ek: dışa kayma"""
        F,_=np.meshgrid(fi,s.pr); PR,PZ,NR,NZ=(np.repeat(x[:,None],len(fi),1) for x in(s.pr,s.pz,s.nr,s.nz)); u=F/TAU
        yan=orn(s.H,u,PZ/s.h); ust=orn(s.T,(PR*np.cos(F)/s.R+1)/2,(PR*np.sin(F)/s.R+1)/2,False)
        d=(yan*NR*1.35+ust*NZ)*.0135+ek
        dud=np.interp(u%1,np.linspace(0,1,1024),s.dud); egr=np.interp(u%1,np.linspace(0,1,1024),s.egr)
        ken=np.exp(-((s.R-PR)/.10)**2)*np.clip((PZ-(s.h-.12))/.12,0,1); z=PZ+NZ*d+ken*(.012+.017*dud); r=PR+NR*d+.008*egr*(PR/s.R)-ken*.004
        alt=np.clip(1-PZ/.05,0,1)*NR; r=r+alt*.008*(1+dud) # dipte hafif taşma
        r=np.maximum(r,0); return np.stack([r*np.cos(F),r*np.sin(F),z+s.z0],-1)
    def govde(s,m,a=None,b=None):
        N=int(s.cev*150*s.ince)
        if a is None: fi=np.arange(N)/N*TAU; return izgara_mesh(s.yuzey(fi),m,True)
        a,b=rd(a),rd(b); fi=np.linspace(a,b,max(40,int(N*(b-a)/TAU))); return izgara_mesh(s.yuzey(fi),m)
    def kesit(s,aci,yon,seed,m):
        """aci (derece) düzlemindeki kesit yüzü; yon: +1/-1 yüzün baktığı teğet yön"""
        q=np.random.default_rng(seed); t=RENK[s.tur]; A=rd(aci); sinir=s.yuzey(np.array([A]))[:,0]; br=np.hypot(sinir[:,0],sinir[:,1]); bz=sinir[:,2]-s.z0
        yog=int(360*s.ince); nr,nz=int(s.R*1.03*yog),int((s.h+.05)*yog); r=np.linspace(0,s.R*1.03,nr); z=np.linspace(0,s.h+.05,nz); RR,ZZ=np.meshgrid(r,z)
        C=np.zeros((nz,nr,3)); D=np.zeros((nz,nr)); P=np.full((nz,nr),.6)
        dal=gurultu(q,nz,nr,3,5,3,False)*.012; dal2=gurultu(q,nz,nr,30,30,2,False)*.006
        ic=.62*.1; ust=.075; kal=.068; n=4 if s.h>.8 else 3; H=s.h-ust; ks=(H-(n-1)*kal)/n; ZZd=ZZ+dal+dal2*.6; RRd=RR+dal*1.2+dal2
        pan=np.zeros((nz,nr),bool); kr=np.ones((nz,nr),bool); f=np.zeros((nz,nr),bool)
        for i in range(n):
            a=i*(ks+kal); b=(ZZd>a+(.02 if i==0 else 0))&(ZZd<a+ks)&(RRd<s.R-ic-.012*np.sin(i*2.3)); pan|=b
        sc,dc,fc,kc=(np.array(lin(t[x])[:3]) for x in 'sdfk')
        # krema bölgesi: dışta kaplama, içte dolgu
        dis=(RR>s.R-ic-.02)|(ZZ>H-.005); C[:]=dc; C[dis]=kc; P[:]=.42; D+=gurultu(q,nz,nr,14,6,4,False)*.35
        # dolgudaki meyve / ganaj
        for i in range(1,n):
            zc=i*(ks+kal)-kal/2; k_=1-((ZZ-zc+dal*.8)/(kal*.46))**2; m1=gurultu(q,nz,nr,16*s.h,13*s.R,3,False); m2=gurultu(q,nz,nr,60,60,2,False); g=(np.clip(k_,-3,1)*.75+.75*m1+.08*m2-.42)*np.clip((s.R-ic-.05-RR)/.05,-1,1); g=np.where(k_>-.6,g,-1); mk=(g>0)&~pan; ha=(g>-.22)&(g<=0)&~pan
            C[ha]=C[ha]*(1-.45*(1+g[ha]/.22)[:,None])+fc*1.3*(.45*(1+g[ha]/.22)[:,None]); f|=mk; ic_=np.clip(g[mk]/.5,0,1)
            C[mk]=fc*(.75+.75*ic_+.25*m2[mk])[:,None]; P[mk]=.16; D[mk]+=np.sqrt(ic_)*1.3+.3*m2[mk]
        # pandispanya
        g=gurultu(q,nz,nr,24,24,4,False); g2=gurultu(q,nz,nr,7,7,3,False); por=np.zeros((nz,nr))
        def delik(sayi,r0,r1,der):
            for _ in range(sayi):
                cx,cz=q.integers(0,nr),q.integers(0,nz)
                if not pan[cz,cx]: continue
                a=q.uniform(r0,r1)*yog/360; e=q.uniform(.65,1.5); k=int(a*max(e,1/e)*1.5)+2; y0,y1,x0,x1=max(0,cz-k),min(nz,cz+k),max(0,cx-k),min(nr,cx+k); yy,xx=np.mgrid[y0:y1,x0:x1]; th=q.random()*pi; dx,dy=xx-cx,yy-cz; U=(dx*cos(th)+dy*sin(th))/(a*e); V=(-dx*sin(th)+dy*cos(th))/(a/e); d=np.clip(1-(U*U+V*V),0,1); por[y0:y1,x0:x1]=np.maximum(por[y0:y1,x0:x1],np.sqrt(d)*der*a/3)
        al=s.R*s.h; delik(int(26000*al),.8,1.9,.55); delik(int(5200*al),1.6,3.6,.8); delik(int(520*al),3.2,6.5,.8)
        ton=np.clip(1+.07*g+.07*g2,.6,1.3); kab=np.exp(-np.minimum(np.abs(((ZZd)%(ks+kal))-0),np.abs(((ZZd)%(ks+kal))-ks))/.012)*.16
        cs=sc[None,None]*ton[...,None]*(1-np.clip(por,0,1.6)[...,None]*np.array([.20,.29,.42]))*(1-kab[...,None]*np.array([.5,.75,1]))
        C[pan]=cs[pan]; P[pan]=.85; D[pan]=(g[pan]*.55-por[pan]*1.5+gurultu(q,nz,nr,70,70,2,False)[pan]*.35)
        D=np.clip(D,-4,2)*.0045
        # sınır dışını kırp: her r için üst z, her z için dış r
        top=np.interp(r,br[::-1][:len(br)//2][np.argsort(br[::-1][:len(br)//2])],bz[::-1][:len(br)//2][np.argsort(br[::-1][:len(br)//2])]); yan=len(s.pr)-0; 
        k=np.argsort(bz[:int(210*s.h*s.ince)]); dr=np.interp(z,bz[:int(210*s.h*s.ince)][k],br[:int(210*s.h*s.ince)][k])
        R2=np.minimum(RR,dr[:,None]-.001); Z2=np.minimum(ZZ,top[None,:]-.001); dis_=((RR>dr[:,None]+2/yog)|(ZZ>top[None,:]+2/yog)).ravel()
        ucda=np.clip((dr[:,None]-RR)/.02,0,1)*np.clip((top[None,:]-ZZ)/.02,0,1); D=D*ucda*np.clip(RR/.02,0,1)
        T=np.array([-sin(A),cos(A)])*yon; X=R2*cos(A)+T[0]*D; Y=R2*sin(A)+T[1]*D
        return izgara_mesh(np.stack([X,Y,Z2+s.z0],-1),m,renk={'renk':C.reshape(-1,3),'pur':P.ravel()},sil_=dis_)
    def akitma(s,m,a=None,b=None,kisa=False):
        """Kalın, parlak çikolata: üstte havuz, kenardan akan damlalar"""
        q=np.random.default_rng(s.seed+77); n=int(s.cev*3.3); dm=[]; x=0
        while x<s.cev-.17: w=q.uniform(.036,.058); L=q.choice([q.uniform(.07,.2),q.uniform(.22,.52)],p=[.45,.55])*min(1,s.h/.9); L=min(L*.6,.24) if kisa else L; dm.append((x+w,w,L)); x+=q.uniform(.17,.36)
        e=.045; I=int(s.cev*190*s.ince); 
        fi=np.arange(I)/I*TAU if a is None else np.linspace(rd(a),rd(b),max(30,int(I*(rd(b)-rd(a))/TAU)))
        S=np.concatenate([-np.linspace(.62,0,int(150*s.ince)),np.linspace(0,.07,int(16*s.ince)+4)[1:],.07+np.linspace(0,s.R-.07,int(70*s.ince))[1:]]) # s<0: yanda aşağı, 0 kenar başı
        X=(fi*s.R)[None,:]; SS=S[:,None]; d=(SS+.028+.012*np.sin(X*7.1)+.008*np.sin(X*17+1))*np.ones_like(X) # havuzun kenara mesafesi
        def sm(a_,b_,k): h_=np.clip(.5+.5*(a_-b_)/k,0,1); return b_*(1-h_)+a_*h_+k*h_*(1-h_)
        for c,w,L in dm:
            dx=(X-c+s.cev/2)%s.cev-s.cev/2; yb=np.clip(-SS,0,L); g=w*(.72+.12*np.sin(yb*9+c*5)); dd=g-np.hypot(dx,-SS-yb); uc=w*1.12-np.hypot(dx,-SS-L+.0)*1.0; d=sm(d,dd,.035); d=sm(d,uc,.02)
        rr=.05; t=np.clip(d/rr,0,1); kal=.036*np.sqrt(np.clip(1-(1-t)**2,0,1)); kal=np.where(d<0,-.03,kal)
        # yüzey konumu
        ph=np.where(S<0,0,np.minimum(S/.07,1)*pi/2); r0=np.where(S<=0,s.R,np.where(S<.07,s.R-e+e*np.cos(ph),s.R-e-(S-.07))); z0=np.where(S<=0,s.h-e+S,np.where(S<.07,s.h-e+e*np.sin(ph),s.h)); nr=np.where(S<=0,1,np.cos(ph)); nz=np.where(S<=0,0,np.sin(ph))
        r0=np.maximum(r0,0); F=np.repeat(fi[None,:],len(S),0); r=r0[:,None]+nr[:,None]*(kal+.005); z=z0[:,None]+nz[:,None]*(kal*.6+.012)+.0025*np.sin(X*3+SS*8)*nz[:,None]
        P=np.stack([np.maximum(r,0)*np.cos(F),np.maximum(r,0)*np.sin(F),z+s.z0],-1); s.akit=.03
        return izgara_mesh(P,m,a is None,sil_=(d<-.012).ravel())
# ------------------------------------------------------------ meyveler
_M={}
def bir(ad,f):
    if ad not in _M or ad not in [x['k'] for x in bpy.data.meshes if 'k' in x]:
        me=f(); me['k']=ad; _M[ad]=me
    return _M[ad]
def kopya(me,loc,rot,ol=1): o=bpy.data.objects.new('y',me); bpy.context.scene.collection.objects.link(o); o.location=loc; o.rotation_euler=rot; o.scale=(ol,)*3; return o
def ahududu_me(renk='#c1132f',koyu='#8c0a20',p=.3,seed=1):
    """r=1 ölçekli; ucu +z"""
    q=random.Random(seed); bm=bmesh.new(); hb=bmesh.new(); n=78
    for i in range(n):
        t=(i+.5)/n; th=i*2.39996; zc=-.55+1.55*t; pr_=.80*sqrt(max(0,1-max(0,(zc+.15)/1.18)**2.3)) if zc>-.15 else .80-.10*((-.15-zc)/.4)**2; nrm=Vector((cos(th)*pr_,sin(th)*pr_,(zc+.1)*.55 if zc>-.2 else -.1)).normalized(); c=Vector((cos(th)*pr_,sin(th)*pr_,zc)); rr=.215*q.uniform(.88,1.1)*(1-.28*max(0,t-.72)/.28)
        b=bmesh.new(); bmesh.ops.create_icosphere(b,subdivisions=3,radius=rr); Q=nrm.to_track_quat('Z','Y').to_matrix()
        for v in b.verts:
            u=v.co/rr; k=1+.10*max(0,u.z)**6; v.co=Q@Vector((v.co.x,v.co.y,v.co.z*1.12*k))+c
        me=bpy.data.meshes.new('q'); b.to_mesh(me); b.free(); bm.from_mesh(me); bpy.data.meshes.remove(me)
        if q.random()<.28: # kurumuş tüycük
            yy=Vector((q.uniform(-1,1),q.uniform(-1,1),q.uniform(-.2,.6))).normalized(); p0=c+nrm*rr*1.12; L=q.uniform(.07,.16); pts=[p0+nrm*L*k*.75+yy*L*k*k*.8 for k in(0,.33,.66,1)]
            s1=nrm.cross(yy).normalized()*.008; s2=nrm.cross(s1).normalized()*.008; ha=[[hb.verts.new(x+s1*cos(a)+s2*sin(a)*1) for a in(0,2.1,4.2)] for x in pts]
            for A_,B_ in zip(ha,ha[1:]): [hb.faces.new((A_[k],A_[(k+1)%3],B_[(k+1)%3],B_[k])) for k in range(3)]
    b=bmesh.new(); bmesh.ops.create_icosphere(b,subdivisions=3,radius=.72); [setattr(v,'co',Vector((v.co.x,v.co.y,v.co.z*1.0+.1))) for v in b.verts]; me=bpy.data.meshes.new('q'); b.to_mesh(me); b.free(); bm.from_mesh(me)
    ng=len(bm.faces); h_=bpy.data.meshes.new('h'); hb.to_mesh(h_); hb.free(); bm.from_mesh(h_); me=bpy.data.meshes.new('ah'); bm.to_mesh(me); bm.free()
    m=mal(renk,p); I=m.node_tree.nodes['Principled BSDF'].inputs; I['Subsurface Weight'].default_value=.7; I['Subsurface Radius'].default_value=(.05,.008,.006); I['Subsurface Scale'].default_value=.6; I['Coat Weight'].default_value=.35; I['Coat Roughness'].default_value=.12
    nt=m.node_tree; tc=nt.nodes.new('ShaderNodeTexCoord'); n2=nt.nodes.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value=1.6; oi=nt.nodes.new('ShaderNodeObjectInfo'); ad_=nt.nodes.new('ShaderNodeVectorMath'); nt.links.new(tc.outputs['Object'],ad_.inputs[0]); nt.links.new(oi.outputs['Random'],ad_.inputs[1]); nt.links.new(ad_.outputs[0],n2.inputs[0]); mx=nt.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.inputs[6].default_value=lin(koyu); mx.inputs[7].default_value=lin(renk); nt.links.new(n2.outputs[0],mx.inputs[0]); nt.links.new(mx.outputs[2],I['Base Color'])
    n3=nt.nodes.new('ShaderNodeTexNoise'); n3.inputs['Scale'].default_value=14; bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.12; bp.inputs['Distance'].default_value=.02; nt.links.new(tc.outputs['Object'],n3.inputs[0]); nt.links.new(n3.outputs[0],bp.inputs['Height']); nt.links.new(bp.outputs[0],I['Normal'])
    me.materials.append(m); me.materials.append(mal('#b98a55',.6)); mi=np.zeros(len(me.polygons),np.int32); mi[ng:]=1; me.polygons.foreach_set('material_index',mi); me.polygons.foreach_set('use_smooth',np.ones(len(me.polygons),bool)); me.update(); return me
def mersin_me(seed=1):
    J,I=90,120; P=np.zeros((J,I,3)); th=np.arange(I)/I*TAU; q=np.random.default_rng(seed); g=gurultu(q,J,I,3,4,2)*.012
    for j in range(J):
        t=j/(J-1); a=-pi/2+pi*t; r=np.cos(a)*np.ones(I); z=np.sin(a)*.84*np.ones(I); d=pi/2-a # tepeden açı
        yil=.5+.5*np.cos(th*5); w=np.exp(-((d-.40)/.085)**2); z=z+w*(.07+.13*yil**2); r=r+w*(.05+.05*yil); ick=np.clip(1-d/.36,0,1); z=z-.17*np.sqrt(ick)*(1-.25*ick)
        P[j]=np.stack([r*(1+g[j])*np.cos(th),r*(1+g[j])*np.sin(th),z],-1)
    D=np.pi/2-(-pi/2+pi*np.linspace(0,1,J))[:,None]*np.ones(I); tac=np.clip(1-(D-.30)/.22,0,1).ravel()
    m=mal('#26345f',.5); nt=m.node_tree; b=nt.nodes['Principled BSDF']; tc=nt.nodes.new('ShaderNodeTexCoord'); oi=nt.nodes.new('ShaderNodeObjectInfo'); va=nt.nodes.new('ShaderNodeVectorMath'); nt.links.new(tc.outputs['Object'],va.inputs[0]); nt.links.new(oi.outputs['Random'],va.inputs[1])
    n=nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=1.9; n.inputs['Detail'].default_value=7; n.inputs['Roughness'].default_value=.62; nt.links.new(va.outputs[0],n.inputs[0]); r=nt.nodes.new('ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].position=.36; e[0].color=lin('#141a33'); e[1].position=.66; e[1].color=lin('#6579ab'); x=e.new(.5); x.color=lin('#32457c'); nt.links.new(n.outputs[0],r.inputs[0])
    vc=nt.nodes.new('ShaderNodeVertexColor'); vc.layer_name='tac'; mx=nt.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; nt.links.new(vc.outputs[0],mx.inputs[0]); nt.links.new(r.outputs[0],mx.inputs[6]); mx.inputs[7].default_value=lin('#232a44'); nt.links.new(mx.outputs[2],b.inputs['Base Color']); r2=nt.nodes.new('ShaderNodeMapRange'); r2.inputs[3].default_value=.22; r2.inputs[4].default_value=.62; nt.links.new(n.outputs[0],r2.inputs[0]); nt.links.new(r2.outputs[0],b.inputs['Roughness'])
    o=izgara_mesh(P,m,True,renk={'tac':tac}); me=o.data; bpy.data.objects.remove(o); return me
def frenk_me():
    """kırmızı frenk üzümü: yarı saydam, damarlı"""
    bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=64,v_segments=40,radius=1); 
    for v in bm.verts: a=atan2(v.co.y,v.co.x); v.co*=1+.006*cos(a*10)*sqrt(max(0,1-v.co.z**2))
    me=bpy.data.meshes.new('f'); bm.to_mesh(me); bm.free(); m=mal('#d3101c',.06,kat=1); I=m.node_tree.nodes['Principled BSDF'].inputs; I['Subsurface Weight'].default_value=1; I['Subsurface Radius'].default_value=(.12,.01,.008); I['Subsurface Scale'].default_value=.9
    me.materials.append(m); 
    c=bmesh.new(); c.from_mesh(me); k=len(c.faces); 
    for i in range(9):
        a=i*.7; h_=.18+.08*random.random(); r=.055; v=[c.verts.new((r*cos(a),r*sin(a),.97)),c.verts.new((r*cos(a+.8),r*sin(a+.8),.97)),c.verts.new((r*1.9*cos(a+.4),r*1.9*sin(a+.4),.97+h_))]; c.faces.new(v)
    c.faces.ensure_lookup_table(); [setattr(f,'material_index',1) for f in list(c.faces)[k:]]; [setattr(f,'smooth',True) for f in c.faces]; c.to_mesh(me); c.free(); me.materials.append(mal('#2a1a10',.8)); return me
def nane_me(seed=0):
    q=np.random.default_rng(seed); J,I=70,41; t=np.linspace(0,1,J); u=np.linspace(-1,1,I); T,U=np.meshgrid(t,u,indexing='ij'); w=.40*np.sin(pi*np.clip(T*.93+.05,0,1))**.75*(1-.25*T); dis=1+.07*np.abs(np.sin(T*pi*9)); X=U*w*dis; Y=T; dam=np.sin((T*8.5-np.abs(U)*2.2)*TAU*.5); Z=.10*np.sin(T*2.6)+.12*np.abs(U)**1.4*w*2-.03*np.exp(-(U/.05)**2)+.016*np.abs(dam)**.6*(1-np.abs(U)**3)-.10*T**3
    m=mal('#3f7d2f',.42,oyna=.0); b=m.node_tree.nodes['Principled BSDF'].inputs; b['Subsurface Weight'].default_value=.4; b['Subsurface Radius'].default_value=(.02,.04,.01); b['Subsurface Scale'].default_value=.4; b['Coat Weight'].default_value=.15
    nt=m.node_tree; vc=nt.nodes.new('ShaderNodeVertexColor'); vc.layer_name='renk'; nt.links.new(vc.outputs[0],b['Base Color']); a,c=np.array(lin('#2f6a24')[:3]),np.array(lin('#86b557')[:3]); k=np.clip(.8*np.exp(-(U/.05)**2)+.35*(np.abs(dam)<.25)*1.0+.12*q.standard_normal(T.shape),0,1)[...,None]
    o=izgara_mesh(np.stack([X,Y,Z],-1),m,renk={'renk':(a*(1-k)+c*k).reshape(-1,3)}); me=o.data; bpy.data.objects.remove(o); return me
def meyveler():
    return dict(a=bir('ah',lambda:ahududu_me()),a2=bir('ah2',lambda:ahududu_me(seed=5)),b=bir('bo',lambda:ahududu_me('#241020','#0d060d',.14,3)),m=bir('me',lambda:mersin_me()),f=bir('fr',frenk_me),n=bir('na',nane_me))
OLC=dict(a=.105,a2=.10,b=.112,m=.078,f=.047)
def yigin(kume,yuk,seed,ic=None):
    """kume: [(x,y,yarıçap,adet)], yuk: taban z. Meyveler birbirinin üstüne yuvarlanır. [(tür,Vector,rot,ölçek)]"""
    q=random.Random(seed); L=[]; tur=['a','m','a2','b','m','f','a','m','b','a2','f']; i=0
    for cx,cy,rr,n in kume:
        for k in range(n):
            t=tur[i%len(tur)]; i+=1; o=OLC[t]*q.uniform(.92,1.08); en=None
            for _ in range(60):
                a=q.random()*TAU; d=sqrt(q.random())*rr; x,y=cx+d*cos(a),cy+d*sin(a)
                if ic and not ic(x,y,o): continue
                z=yuk+o*.80
                for _,p,_,oo in L:
                    dd=(p.x-x)**2+(p.y-y)**2; s=(o+oo)*.90
                    if dd<s*s: z=max(z,p.z+sqrt(s*s-dd))
                puan=z+.25*d
                if en is None or puan<en[0]: en=(puan,x,y,z)
            if not en: continue
            _,x,y,z=en
            if t in('a','a2','b'): e=q.uniform(30,82) if q.random()<.8 else q.uniform(0,30); az=atan2(y-cy,x-cx)+q.uniform(-.9,.9); v=Vector((sin(rd(e))*cos(az),sin(rd(e))*sin(az),cos(rd(e))))
            else: e=q.uniform(5,75); az=-pi/2+q.uniform(-1.4,1.4); v=Vector((sin(rd(e))*cos(az),sin(rd(e))*sin(az),cos(rd(e))))
            L.append((t,Vector((x,y,z)),(v.to_track_quat('Z','Y')@Euler((0,0,q.random()*6)).to_quaternion()).to_euler(),o))
    return L
def kir(n,yer,renk,seed,b=(.004,.016)):
    """kırıntı: yer(q)->(x,y,z)"""
    q=random.Random(seed); m=mal(renk,.9,oyna=.25)
    for i in range(n):
        r=b[0]+(b[1]-b[0])*q.random()**2.6; bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=2,radius=r)
        for v in bm.verts: v.co*=q.uniform(.7,1.25)
        x,y,z=yer(q); bmob(bm,m,(x,y,z+r*.6),(q.random()*3,q.random()*3,0))
def ayak(m,x,y,R,h,kalin=.05):
    """seramik ayaklı tabak; üst yüzü z=h"""
    P=[(.0,0),(R*.46,0),(R*.485,.012),(R*.48,.03),(R*.38,.06),(R*.20,.13 if h>.5 else .10),(R*.12,h*.36),(R*.105,h*.6),(R*.16,h*.82),(R*.34,h-.085),(R*.85,h-.06),(R*1.0,h-.03),(R*1.025,h+.012),(R*1.02,h+.03),(R*.995,h+.032),(R*.965,h+.008)]
    pr_=pr(P[1:],10); donel(m,x,y,0,[(0,0)]+pr_+[(R*.90,h),(0,h)],seg=200)
def tabak(m,x,y,z,R):
    donel(m,x,y,z,[(0,.0),(R*.55,0),(R*.58,.012)]+pr([(R*.60,.02),(R*.72,.03),(R*.9,.055),(R*1.0,.085),(R*1.01,.095),(R*.985,.098),(R*.88,.072),(R*.68,.042)],8)+[(0,.036)],seg=160)
