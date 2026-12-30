"""Gerçek saç eğrileri. Birim: 1 = 10 cm. Kök z=0'da, saç -z'ye akar, kamera -y'den bakar."""
import numpy as np, bpy
def yumusak(rng,n,m,dugum):
    """n adet, m noktalı, yumuşak rastgele eğri (yaklaşık -1..1)"""
    k=rng.standard_normal((n,dugum+3)); t=np.linspace(0,dugum-1e-6,m); i=t.astype(int); f=t-i
    a,b,c,d=k[:,i],k[:,i+1],k[:,i+2],k[:,i+3]
    return ((1-f)**3*a+(3*f**3-6*f**2+4)*b+(-3*f**3+3*f**2+3*f+1)*c+f**3*d)/6*1.5
def tutam(boy=7.4,bukle=120,alt=9,tel=30,kok=.62,derin=.17,acil=1.28,dalga=.30,lam=2.5,nokta=84,seed=3,kacak=.012,uc=.0,faz=0.,daral=.34):
    r=np.random.default_rng(seed); s=np.linspace(0,1,nokta); L=s*boy
    # ana bukleler: kökte sık, aşağıda açılır, uçta hafif toplanır
    u=np.sort(r.uniform(-1,1,bukle)); u=u*.55+np.sign(u)*abs(u)**1.15*.45; v=r.uniform(-1,1,bukle)
    ac=1+(acil-1)*np.clip(L/1.6,0,1)**.8*(1-0*s); ac=ac*(1-daral*np.clip((L-4.6)/3.4,0,1)**1.6)
    ac=ac*(1+.05*np.sin(L*1.9+1))
    g=np.clip(L/1.7,0,1)**1.4                                       # dalga kökten uzaklaştıkça başlar
    lm=lam*(1+.10*r.standard_normal(bukle))[:,None]; ph=(faz+u*.55+v*.35+.42*r.standard_normal(bukle))[:,None]
    th=2*np.pi*L[None]/lm+ph; am=(dalga*(1+.28*r.standard_normal(bukle)))[:,None]*g*(1+.18*s)
    cx=(u*kok)[:,None]*ac+am*np.sin(th)+.10*g*yumusak(r,bukle,nokta,5)
    cy=(v*derin)[:,None]*(1+1.0*g)+am*.38*np.cos(th)+.09*g*yumusak(r,bukle,nokta,5)
    cz=np.repeat((-L)[None],bukle,0)+.03*np.sin(th*1.0)*g
    # alt bukleler ve teller: demet çapı ortada açılır, uca doğru toplanır; demet kendi ekseninde döner
    P=[];R=[]
    dem=(.055+.055*np.clip(L/1.5,0,1))*(1-.45*s**2.2)
    for i in range(bukle):
        don=r.uniform(-1,1)*L*.55+r.uniform(0,6.3); gen=r.uniform(.75,1.45)
        n=alt; a=r.uniform(0,6.283,n); q=np.sqrt(r.uniform(0.02,1,n))
        ax=(q*np.cos(a))[:,None]; ay=(q*np.sin(a))[:,None]
        ox=(ax*np.cos(don)-ay*np.sin(don))*dem*gen*1.25; oy=(ax*np.sin(don)+ay*np.cos(don))*dem*gen*.8
        ox=ox+.035*g*yumusak(r,n,nokta,6); oy=oy+.03*g*yumusak(r,n,nokta,6)
        k=tel; b=r.uniform(0,6.283,(n,k)); w=np.abs(r.standard_normal((n,k)))*.55
        ince=.034*(1-.55*s**1.6)+.004
        tx=(w*np.cos(b))[:,:,None]*ince; ty=(w*np.sin(b))[:,:,None]*ince
        fr=.0065*(.25+g)
        X=cx[i]+ox[:,None]+tx+fr*yumusak(r,n*k,nokta,11).reshape(n,k,-1); Y=cy[i]+oy[:,None]+ty+fr*yumusak(r,n*k,nokta,11).reshape(n,k,-1)
        Z=np.broadcast_to(cz[i]+.012*yumusak(r,n*k,nokta,4).reshape(n,k,-1),X.shape)
        P.append(np.stack([X,Y,Z],-1).reshape(n*k,nokta,3))
    P=np.concatenate(P); N=len(P)
    # kaçak teller
    m=r.random(N)<kacak; c=m.sum(); sap=np.clip(L/2.2,0,1)[None]**1.2
    P[m,:,0]+=sap*(.17*yumusak(r,c,nokta,5)+.10*r.standard_normal((c,1))); P[m,:,1]+=sap*.12*yumusak(r,c,nokta,5)-.05*sap
    # uçlar: her tel biraz farklı boyda
    P[:,:,2]*=(1-np.abs(r.standard_normal(N))*.035-uc*r.random(N)**2)[:,None]
    P[:,:,2]=P[:,:,2]
    # kökte klipsin içinde düz ve sıkışık
    sk=np.clip(L/1.3,0,1); sk=sk*sk*(3-2*sk); P[:,:,1]=P[:,:,1]*(.5+.5*sk)
    return P,r
def kes(P,boy,r,duz=.05):
    """tutamı boy uzunluğunda makasla keser (uçlar düz, hafif düzensiz)"""
    N,M,_=P.shape; h=-(boy+np.random.default_rng(9).normal(0,duz,N)-np.abs(np.random.default_rng(10).normal(0,duz*2.2,N))); Q=np.empty_like(P)
    t=np.linspace(0,1,M)
    for i in range(N):
        z=P[i,:,2]; e=np.interp(-h[i],-z,np.arange(M)); q=t*e; 
        for j in range(3): Q[i,:,j]=np.interp(q,np.arange(M),P[i,:,j])
    return Q
def nesne(P,mat,yari=.0017,uc=.25,koku=None):
    N,M,_=P.shape; c=bpy.data.hair_curves.new('sac'); c.add_curves([M]*N); c.position_data.foreach_set('vector',P.astype(np.float32).ravel())
    s=np.linspace(0,1,M); rr=yari*(1-(1-uc)*np.clip((s-.72)/.28,0,1)**1.5); k=np.random.default_rng(1).uniform(.75,1.25,N)
    a=c.attributes.new('radius','FLOAT','POINT'); a.data.foreach_set('value',(k[:,None]*rr[None]).astype(np.float32).ravel())
    o=bpy.data.objects.new('sac',c); bpy.context.scene.collection.objects.link(o); c.materials.append(mat); return o
def lin(h): return tuple(((int(h[i:i+2],16)/255+.055)/1.055)**2.4 for i in(1,3,5))+(1,)
def boya(renk,puruz=.24,radyal=.38,cila=.0,oyna=.10,kok=None,kokson=.0,rasg=.15):
    m=bpy.data.materials.new('sac'); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); h=nt.nodes.new('ShaderNodeBsdfHairPrincipled'); o=nt.nodes.new('ShaderNodeOutputMaterial'); nt.links.new(h.outputs[0],o.inputs[0])
    h.model='CHIANG'; h.parametrization='COLOR'; I=h.inputs; I['Color'].default_value=lin(renk); I['Roughness'].default_value=puruz; I['Radial Roughness'].default_value=radyal; I['Coat'].default_value=cila; I['Random Roughness'].default_value=rasg
    f=nt.nodes.new('ShaderNodeHairInfo')
    # tel tel ton farkı, istenirse kökte koyuluk
    hs=nt.nodes.new('ShaderNodeHueSaturation'); hs.inputs['Color'].default_value=lin(renk); mr=nt.nodes.new('ShaderNodeMapRange'); mr.inputs[3].default_value=1-oyna*2.2; mr.inputs[4].default_value=1+oyna*2.2; nt.links.new(f.outputs['Random'],mr.inputs[0]); nt.links.new(mr.outputs[0],hs.inputs['Value'])
    son=hs.outputs[0]
    if kok:
        mx=nt.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.inputs[6].default_value=lin(kok); r2=nt.nodes.new('ShaderNodeMapRange'); r2.inputs[2].default_value=kokson; nt.links.new(f.outputs['Intercept'],r2.inputs[0]); nt.links.new(r2.outputs[0],mx.inputs[0]); nt.links.new(son,mx.inputs[7]); son=mx.outputs[2]
    nt.links.new(son,I['Color']); return m
