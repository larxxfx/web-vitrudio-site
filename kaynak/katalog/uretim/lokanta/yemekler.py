import sys; sys.path.insert(0,'/root/yeni/lokanta')
from mutfak import *
KIR=lambda **k:ye('#b5230f','#7e1408',p=.35,sss=.1,kat=.4,**k)
def tavalar(kap,buyuk,kucuk): return buyuk if kap.tip=='kuvet' else kucuk
def pulbiber(har,n,**k):
    m=ye('#b3200c','#6e1206',p=.4,sss=.1,kat=.5); serp(har,[pul(m,.11,.02,i) for i in range(5)],n,**k)
def kuru_biber(m,L=6.5,r=.55,x=0,y=0,z=0,aci=0,seed=1,renk=None):
    """bütün, kuru ya da közlenmiş sivri biber"""
    q=random.Random(seed); N=46; nok=[]; yar=[]
    for i in range(N):
        t=i/(N-1); nok.append(((t-.5)*L,sin(t*2.6+seed)*.5+.12*sin(t*9+seed),r*.55+.1*sin(t*5+seed))); yar.append(max(.03,r*(min(1,t*9)**.5)*(1-t**2.6)**.75))
    o=govde(nok,yar,m,40,lambda a,t:(1+.16*noise.noise(Vector((cos(a)*1.6,sin(a)*1.6,t*7+seed)))+.05*noise.noise(Vector((cos(a)*4,sin(a)*4,t*22+seed)))))
    sap=boru(ye('#5d7a2c','#6d5a2a',p=.6,sss=.05,kat=0),[(-.5*L-.0,nok[0][1],nok[0][2]),(-.5*L-.5,nok[0][1]+.1,nok[0][2]+.2),(-.5*L-1.1,nok[0][1]+.35,nok[0][2]+.25)],.11,'BEZ')
    for a in(o,sap): a.location=(x,y,z); a.rotation_euler=(0,0,aci)
    return o
# ================================================================ KURU FASULYE / NOHUT
def kuru(kap,nohut=False):
    b=kap.tip!='kuvet'
    if nohut:
        m=ye('#e0a94e','#cd8e35','#eec07a',p=.3,sss=.35,rad=(.3,.15,.06),kat=.5,ol=2); T=[]
        for i in range(4):
            o=elips(m,.52,.49,.47,5,.05,2.2,i)
            for v in o.data.vertices:
                n=v.co.normalized(); v.co*=1-.10*math.exp(-(n.y/.16)**2)*max(0,n.x+.25); d=(n-Vector((.96,0,.28))).length; v.co+=Vector((.22,0,.05))*math.exp(-(d/.28)**2)
            T.append(o)
        n=tavalar(kap,1230,270)
    else:
        m=ye('#e3ae6c','#cf8742','#efc78e',p=.24,sss=.4,rad=(.3,.14,.05),kat=.7,ol=1.1); T=[elips(m,.76+.05*i,.45+.02*i,.39,5,.018,1.5,i,.13+.025*i,2.4) for i in range(4)]
        n=tavalar(kap,1240,270)
    et=[]
    P,Q,S,sec=dok(kap,T,n,75,olcek=(.86,1.12),yatik=.45,surt=.35,ust=kap.z+1 if not b else None)
    har=Harita(kap); har.tane(T,P,Q,S,sec); ornekle(T,P,Q,S,sec)
    h=har.H[har.D>.6]; sv=float(np.percentile(h[h>-50],20)); bula(m,'#b4420f',sv,sv+.55); bula(m,'#c9621f',sv+.3,sv+1.9,.7,.6)
    s=yagla(sosmal('#862305','#9e3a0a',p=.12,sss=.25,rad=(.6,.12,.03),kat=.8,bump=.05),1.5,'#d9560c',.42,.6); sos(har,s,sv,.17,.2,.03)
    pulbiber(har,tavalar(kap,130,30))
    if not b:
        k=ye('#8c150c','#8c150c','#4d0a08',p=.22,sss=.12,kat=.8,ol=.5,bump=.25,bol=2.2,bd=.12); z=float(np.percentile(har.H[har.D>1],85))
        for i,(x,y,a) in enumerate([(-4.2,6.6,.5),(4.6,-5.6,-2.5),(3.2,8.6,2.7)]): kuru_biber(k,6.4-.4*i,.62,x,y,z-.12,a,i+2)
    else: k=ye('#8c150c','#8c150c','#4d0a08',p=.22,sss=.12,kat=.8,ol=.5,bump=.25,bol=2.2,bd=.12); kuru_biber(k,5.2,.52,1.2,1.4,float(np.percentile(har.H[har.D>1],90))-.1,.6,3)
    return .0
# ================================================================ PİLAV
def tane_yigin(kap,T,n,tepe,sira=.55,egim=.45,olc=(.88,1.12),kabarik=.5):
    """Üst yüzeyi örten taneler: yüzey altındakilere kadar katmanlı"""
    P=[];g=0; X=rng.uniform(-kap.w/2,kap.w/2,n*2); Y=rng.uniform(-kap.h/2,kap.h/2,n*2); D=kap.d(X,Y); q=D>.02; X,Y,D=X[q][:n],Y[q][:n],D[q][:n]
    Z=np.array([tepe(x,y,d) for x,y,d in zip(X,Y,D)])-rng.random(len(X))**1.2*sira+rng.normal(0,.03,len(X)); return np.stack([X,Y,Z],1),donR(len(X),egim),rng.uniform(*olc,len(X)),rng.integers(0,len(T),len(X))
def pilav(kap,bulgur=False):
    b=kap.tip!='kuvet'; sd=3 if bulgur else 1
    def tepe(x,y,d):
        n=.55*noise.noise(Vector((x*.16,y*.16,sd)))+.3*noise.noise(Vector((x*.45,y*.45,sd+4)))+.16*noise.noise(Vector((x*1.1,y*1.1,sd+9)))
        if b: r=math.hypot(x,y)/8.1; return .5+2.6*max(0,1-r**2.2)+n*.8 if r<1.04 else -9
        cukur=1.5*math.exp(-(((x-6.2)/3.6)**2+((y+9)/3.4)**2)**1.6) # kepçenin aldığı yer
        return kap.s+.35+n*2.1-cukur-.12*math.exp(-d/.4)
    if bulgur:
        m=ye('#b8743a','#8d4d20','#cf9550',p=.34,sss=.25,rad=(.2,.09,.03),kat=.4,ol=2.5); T=[elips(m,.23+.03*i,.17,.14,3,.05,4,i,.02,2.5) for i in range(5)]; n=tavalar(kap,34000,12500)
    else:
        m=ye('#ffe4a6','#f7d180','#fff0c6',p=.2,sss=.45,rad=(.25,.18,.09),kat=.7,ol=2); T=[elips(m,(.47+.02*i),.165,.15,3,.012,3,i,.045*(i-1),2.25) for i in range(4)]; n=tavalar(kap,20500,7000)
    if b: 
        ot=kap.d; kap.d=lambda x,y:8.2-np.hypot(x,y)
    P,Q,S,sec=tane_yigin(kap,T,n,tepe,.62,.26 if bulgur else .27); ornekle(T,P,Q,S,sec)
    har=Harita(kap,.13); har.Z=np.array([[tepe(x,y,d) for y,d in zip(har.Y[0],dd)] for x,dd in zip(har.X[:,0],har.D)]); har.H=har.Z.copy()
    q=har.D>0; zem=ye('#e9d9b4' if not bulgur else '#8e4413',p=.5,sss=.2); sakli=har.Z.copy(); har.Z=har.Z-.55
    # altta taneleri taşıyan gövde
    c=har.c; idx=np.full(q.shape,-1); idx[q]=np.arange(q.sum()); V=np.stack([har.X[q],har.Y[q],har.Z[q]],1); a,b1,c1,d1=idx[:-1,:-1],idx[1:,:-1],idx[1:,1:],idx[:-1,1:]; f=(a>=0)&(b1>=0)&(c1>=0)&(d1>=0); me=bpy.data.meshes.new('z'); me.from_pydata(V.tolist(),[],np.stack([a[f],b1[f],c1[f],d1[f]],1).tolist()); ob(me,zem); har.Z=sakli
    if not bulgur:
        # tereyağında kavrulmuş arpa şehriye
        ms=ye('#b8691f','#7f3c0d','#cf8430',p=.3,sss=.3,kat=.6,ol=3); se=[elips(ms,.42,.13,.12,3,.02,3,i,.04*i,2.2) for i in range(3)]; serp(har,se,tavalar(kap,900,240),.4,-.02,(.8,1.15))
        mn=ye('#e3b265','#d59b48',p=.3,sss=.35,kat=.5); no=[elips(mn,.5,.47,.45,4,.04,2.2,i) for i in range(3)]; serp(har,no,tavalar(kap,34,9),.6,.1,(.85,1.1))
        mk=ye('#1c1612','#2c2119',p=.7,sss=0,kat=0); serp(har,[elips(mk,.045,.04,.04,2,.01,20,1)],tavalar(kap,260,60),.8,.05,(.5,1.2))
    else:
        mb=ye('#5d8a1f','#3f6a17','#86a63a',p=.25,sss=.3,kat=.7,ol=1.5); bi=[]
        for i in range(4): o=govde([(cos(a)*.62,sin(a)*.62,0) for a in np.linspace(.2+i*.3,1.9+i*.5,14)],[.13]*14,mb,10,lambda q,t:(.55,1.35)); bi.append(kopya(o))
        serp(har,bi,tavalar(kap,150,36),.5,.03,(.8,1.2)); md=ye('#c72a10','#a51d0a','#df4a1c',p=.22,sss=.4,kat=.8,ol=1.4); serp(har,[elips(md,.5,.36,.2,4,.12,2,i,.05,2.6) for i in range(4)],tavalar(kap,120,30),.4,.02,(.7,1.25)); mn=ye('#e3b265','#d59b48',p=.3,sss=.35,kat=.5); serp(har,[elips(mn,.5,.47,.45,4,.04,2.2,i) for i in range(3)],tavalar(kap,60,14),.6,.08,(.85,1.1))
    return .0
# ================================================================ ÇORBA
def corba(kap,cesit='mercimek'):
    b=kap.tip!='kuvet'; C={'mercimek':('#d98a1e','#e79c2c','#bf6f10'),'yayla':('#fbf2dc','#fffaec','#f0e2bc'),'cacik':('#fbfbf7','#ffffff','#e8ecdc')}[cesit]
    har=Harita(kap,.065 if not b else .045)
    cx,cy=(1.2,1.6) if not b else (0,.3); R=7.4 if not b else 4.2
    def kase(har,Z):
        X,Y=har.X-cx,har.Y-cy; r=np.hypot(X,Y); return Z+.05*np.sin(r*1.7)*np.exp(-r/7)
    m=ye(C[0],None,C[1],p=.2,sss=.5,rad=(.5,.25,.08),kat=.45,kp=.08,ol=.22,bump=.1,bol=9,bd=.03,es=(.3,.7)); nt=m.node_tree; pb=nt.nodes['Principled BSDF']
    # kızdırılmış tereyağı: sarmal dökülen gerçek bir yol, ağa öznitelik olarak yazılır
    A=np.zeros_like(har.X); q=np.random.default_rng(12 if cesit=='mercimek' else 5); T_=np.linspace(0,1,420); tur=2.35 if not b else 2.0; aa=T_*tur*2*pi+.6; rr_=R*(.10+.80*T_)
    gx=np.array([noise.noise(Vector((t*9,1.3,0))) for t in T_]); gy=np.array([noise.noise(Vector((t*9,7.1,0))) for t in T_]); w_=np.array([.5+.9*noise.noise(Vector((t*17,3.3,2))) for t in T_])*(.36 if not b else .24); w_=np.clip(w_,.04,9)*(1-T_**5)
    PX=cx+rr_*np.cos(aa)*1.0+gx*R*.16; PY=cy+rr_*np.sin(aa)*1.12+gy*R*.16
    Nx=.10*np.array([[noise.fractal(Vector((x*1.1,yy*1.1,3)),1,2,3) for yy in har.Y[0,::3]] for x in har.X[::3,0]]); Nx=np.kron(Nx,np.ones((3,3))); Nx=np.pad(Nx,((0,max(0,har.nx-Nx.shape[0])),(0,max(0,har.ny-Nx.shape[1]))),mode='edge')[:har.nx,:har.ny]; Nx=bulan(Nx,2)
    for x,yy,w in zip(PX,PY,w_): A=np.maximum(A,w-np.hypot(har.X-x,har.Y-yy))
    for _ in range(130 if not b else 60):
        k_=q.integers(0,420); d_=abs(q.normal(0,.95 if not b else .6)); an=q.uniform(0,6.3); w=(.05+.30*q.random()**2.4)*(1 if not b else .7); A=np.maximum(A,w-np.hypot(har.X-PX[k_]-d_*cos(an),har.Y-PY[k_]-d_*sin(an)))
    har.A=np.clip((A+Nx*.8*(A>0))/.075,0,1); at=dn(nt,'Attribute'); at.attribute_name='yag'; yagm=at.outputs['Fac']
    eski=pb.inputs['Base Color'].links[0].from_socket; ren=karis(nt,yagm,eski,{'mercimek':'#a62c06','yayla':'#c4621a','cacik':'#98951c'}[cesit]); 
    nt.links.new(ren,pb.inputs['Base Color']); nt.links.new(aralik(nt,yagm,0,1,.24,.03),pb.inputs['Roughness']); nt.links.new(aralik(nt,yagm,0,1,.5,.12),pb.inputs['Subsurface Weight'])
    bp=dn(nt,'Bump'); bp.inputs['Strength'].default_value=.5; bp.inputs['Distance'].default_value=.05; nt.links.new(yagm,bp.inputs['Height']); od=pb.inputs['Normal'].links[0].from_socket; nt.links.new(od,bp.inputs['Normal']); nt.links.new(bp.outputs[0],pb.inputs['Normal'])
    yagla(m,1.1 if not b else 1.7,{'mercimek':'#c8500c','yayla':'#dc9a3a','cacik':'#b3ac34'}[cesit],.24,.3,kume=.16)
    if cesit=='cacik': # küçük küp doğranmış salatalık, yarısı yoğurdun içinde
        ic=ye('#c3d784','#a9c65e','#dbe6b0',p=.2,sss=.4,rad=(.2,.25,.08),kat=.6,ol=2.2); kb=ye('#3c6d1b','#2a5210',p=.28,sss=.2,kat=.5); T=[elips(ic,.40+.05*(i%3),.36+.03*(i%2),.30,3,.05,2.2,i,0,4.5) for i in range(5)]
        for o in T[1::2]:
            o.data.materials.append(kb)
            for p in o.data.polygons: p.material_index=1 if p.center.x>.30 else 0
        N=tavalar(kap,500,130); P=[]
        while len(P)<N:
            x,y=rng.uniform(-har.w,har.w),rng.uniform(-har.h,har.h)
            if kap.d(x,y)>.6 and noise.noise(Vector((x*.23,y*.23,8)))+rng.normal(0,.25)>-.12 and all((x-a)**2+(y-b_)**2>.55 for a,b_,_ in P): P.append((x,y,kap.s-.30+rng.normal(0,.10)))
        Q=donR(N,.22); S=rng.uniform(.8,1.15,N); sc=rng.integers(0,5,N); har.tane(T,P,Q,S,sc); ornekle(T,P,Q,S,sc)
        sos(har,m,kap.s-.2,.15,.16,.10,.012,.14,ort=kase)
    else: sos(har,m,kap.s-.2,0,.3,.12,0,.2,ort=kase)
    har.H[:]=har.Z
    yk=lambda x,y:float(yuz(har,x,y,Ag))>rng.random()*.9+.02
    Ag=bulan(har.A,.35/har.c); pulbiber(har,tavalar(kap,520,150) if cesit!='cacik' else tavalar(kap,60,16),yuk=0,egim=.15,kosul=yk)
    har.H[:]=har.Z
    if cesit=='cacik':
        mn=ye('#48621f','#2c4414',p=.6,sss=.1,kat=.1); serp(har,[pul(mn,.13,.02,i+20) for i in range(5)],tavalar(kap,700,190),.25,0,(.6,1.4),yk); serp(har,[pul(mn,.13,.02,i+20) for i in range(5)],tavalar(kap,240,60),.25,0,(.5,1.2))
        ny=ye('#3f7a24','#2f6418','#5a9434',p=.36,sss=.25,kat=.3,ol=3,bump=.3,bol=8)
        for x,y,a,s_ in [(0,0,.4,1),(.95,.45,1.8,.85),(-.5,.85,2.9,.75)]:
            k=yaprak(ny,1.9,.58,.16,.12).copy(); k.hide_render=False; bpy.context.scene.collection.objects.link(k); k.location=(cx+x,cy+y,float(yuz(har,cx+x,cy+y))+.12); k.rotation_euler=(.1,.08,a); k.scale=(s_ if not b else s_*.7,)*3
    elif cesit=='yayla':
        mn=ye('#4c5f22','#2f4115',p=.6,sss=.1,kat=.1); serp(har,[pul(mn,.13,.02,i+20) for i in range(5)],tavalar(kap,520,150),.25,0,(.7,1.4),yk); mp_=ye('#f7efdc','#efe2c2',p=.25,sss=.5,kat=.5); serp(har,[elips(mp_,.38,.15,.14,3,.01,3,1,.02,2.2)],tavalar(kap,120,34),.2,-.07,(.9,1.1))
    else: mn=ye('#5a6a26','#3b4a18',p=.6,sss=.1,kat=.1); serp(har,[pul(mn,.1,.02,i+20) for i in range(4)],tavalar(kap,90,26),.25,0,(.7,1.3),yk)
    # yüzeyde küçük hava kabarcıkları
    km=mal('#fff2d0',.02,0,0,gec=1,ior=1.12); serp(har,[elips(km,.09,.09,.05,3)],tavalar(kap,60,16),0,0,(.4,1.2),lambda x,y:kap.d(x,y)<1.6)
    return .0
if __name__=='__main__':
    ad=sys.argv[1]; kp=sys.argv[2]; yol=sys.argv[3]; px=int(sys.argv[4]); orn=int(sys.argv[5])
    import importlib,time; t0=time.time(); ac()
    try: import yemekler2 as Y2
    except ImportError: Y2=None
    CUK={'mercimek','yayla','cacik','kuru','nohut'}
    kap=kuvet() if kp=='k' else tabak(ad in CUK) 
    F={'kuru':lambda:kuru(kap),'nohut':lambda:kuru(kap,True),'pilav':lambda:pilav(kap),'bulgur':lambda:pilav(kap,True),'mercimek':lambda:corba(kap),'yayla':lambda:corba(kap,'yayla'),'cacik':lambda:corba(kap,'cacik')}
    if Y2: F.update({k:(lambda v=v:v(kap)) for k,v in Y2.F.items() if k not in F})
    p=F[ad]() or 0; print('kurulum',round(time.time()-t0),flush=True); cekim(kap,yol,px,orn,p); print(ad,kp,round(time.time()-t0),'sn')
