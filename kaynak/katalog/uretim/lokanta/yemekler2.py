from mutfak import *
from yemekler import tavalar,pulbiber,kuru_biber
F={}
def kay(f): F[f.__name__]=f; return f
def koy(o,x,y,z,a=0,rx=0,ry=0,s=1): 
    k=o.copy(); k.hide_render=False; bpy.context.scene.collection.objects.link(k); k.location=(x,y,z); k.rotation_euler=(rx,ry,a); k.scale=(s,)*3 if not hasattr(s,'__len__') else s; bpy.context.view_layer.update(); return k
def birikinti(esik,yay):
    """tabakta sos yalnız yemeğin çevresinde toplanır"""
    def f(har,Z):
        M=bulan((har.H>-50).astype(float),yay/har.c); n=np.array([[noise.noise(Vector((x*.45,y*.45,3))) for y in har.Y[0,::4]] for x in har.X[::4,0]]); n=np.kron(n,np.ones((4,4))); n=np.pad(n,((0,max(0,har.nx-n.shape[0])),(0,max(0,har.ny-n.shape[1]))),mode='edge')[:har.nx,:har.ny]
        return Z-2.2*np.clip(esik+.10*bulan(n,3)-M,0,1)
    return f
def domates(m,r=1.9,seed=0,kal=.42):
    """fırınlanmış domates dilimi: büzüşmüş kenar, çekirdek yatakları"""
    bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=5,radius=1)
    for v in bm.verts:
        a=math.atan2(v.co.y,v.co.x); q=math.hypot(v.co.x,v.co.y); n=noise.fractal(Vector((cos(a)*1.3,sin(a)*1.3,seed*5)),1,2,3); z=math.copysign(abs(v.co.z)**.45,v.co.z)*kal/2
        y=max(0,1-abs(q-.52)/.26)*(.5+.5*cos(a*5+seed)); z-=y*.16*(1 if z>0 else 0); v.co=Vector((v.co.x*r*(1+.12*n),v.co.y*r*(1+.12*n),z+.16*noise.fractal(Vector((v.co.x*1.6,v.co.y*1.6,seed)),1,2,3)))
    return kopya(bmob(bm,m))
DOM=lambda:ye('#c42a10','#a81e0a','#e2571f',p=.16,sss=.45,rad=(.5,.12,.04),kat=.9,ol=1.1,bump=.2,bol=4)
@kay
def kofte(kap):
    b=kap.tip!='kuvet'; mk=ye('#6b3417','#542510','#8f5026',p=.42,sss=.12,kat=.5,ol=1.6,bump=.55,bol=5,bd=.12); nt=mk.node_tree; pb=nt.nodes['Principled BSDF']; es=pb.inputs['Base Color'].links[0].from_socket; nt.links.new(karis(nt,aralik(nt,gurultu(nt,.7,7),.52,.66),es,'#2c1208'),pb.inputs['Base Color'])
    mp=ye('#cf8a2a','#bd7518','#dfa344',p=.6,sss=.35,rad=(.4,.2,.06),kat=.0,spec=.2,ol=1.0,bump=.15,bol=3); nt=mp.node_tree; pb=nt.nodes['Principled BSDF']; es=pb.inputs['Base Color'].links[0].from_socket; g=dn(nt,'NewGeometry'); es=karis(nt,aralik(nt,gurultu(nt,.55,7),.5,.68),es,'#9a4e10'); nt.links.new(karis(nt,aralik(nt,g.outputs['Pointiness'],.505,.54),es,'#7a3608'),pb.inputs['Base Color'])
    K=[elips(mk,2.75+.12*(i%3),1.28+.05*i%2,1.2,6,.17,1.1,i+1,.12*(i%2),2.25) for i in range(6)]; Pt=[]
    for i in range(5):
        o=elips(mp,2.9-.15*(i%2),1.45,1.5,6,.09,.7,i+11,.15,2.1); q=random.Random(i); e=q.uniform(-.25,.25)
        for v in o.data.vertices: t=.42+e*v.co.y; v.co.z=min(v.co.z,t-.0*v.co.x) if v.co.z>t-.12 else v.co.z
        o.data.update(); Pt.append(o)
    har=Harita(kap); q=random.Random(5); z0=(kap.s-.75) if not b else 1.25
    if b: D=[('k',-4.6,1.5,75),('k',-1.9,1.9,82),('p',.9,1.7,95),('k',3.6,1.5,103),('p',5.9,.4,112),('p',-3.4,-3.6,20),('k',1.6,-3.9,-6)]
    else:
        D=[]
        for r in range(4):
            for c in range(7): D.append(('p' if (c+r*2)%3==1 else 'k',-9.3+c*3.1+q.uniform(-.2,.2),-10.2+r*6.75+q.uniform(-.35,.35)+(.3 if c%2 else -.3),90+q.uniform(-11,11)))
    for i,(t,x,y,a) in enumerate(D):
        o=koy((K if t=='k' else Pt)[i%(6 if t=='k' else 5)],x,y,z0+q.uniform(-.1,.12),rd(a),rd(q.uniform(-7,7)),rd(q.uniform(-4,4)),q.uniform(.95,1.05)); har.nesne(o)
    s=yagla(sosmal('#7c2005','#943608',p=.14,sss=.25,rad=(.5,.12,.03),kat=.8,bump=.35,bol=2.6),1.6,'#cf5a10',.36,.5); sos(har,s,z0-.1,.24,.3,.1,.0)
    # közlenmiş yeşil biber, domates
    mb=ye('#56701c','#435a14','#7d8a2c',p=.24,sss=.3,kat=.8,ol=.7,bump=.2,bol=2); nt=mb.node_tree; pb=nt.nodes['Principled BSDF']; es=pb.inputs['Base Color'].links[0].from_socket; nt.links.new(karis(nt,aralik(nt,gurultu(nt,.5,7),.55,.68),es,'#231606'),pb.inputs['Base Color'])
    if b: kuru_biber(mb,6.2,.72,1.2,3.9,z0+1.15,.25,4)
    else:
        for x,y,a,sd in((-5,6.9,.35,2),(5.8,-6.6,-.5,5),(4.6,9.4,2.6,7)): kuru_biber(mb,7.4,.85,x,y,z0+.95,a,sd)
    dm=DOM(); dl=[domates(dm,1.75,i) for i in range(3)]; A=np.maximum(har.H,har.Z)
    for i,(x,y) in enumerate([(-6.4,-3.4),(1.0,.4),(7.4,2.9),(-1.6,-10.6),(-8.0,11.2)] if not b else [(-3.6,-.2),(4.4,-2.2)]): koy(dl[i%3],x,y,float(yuz(har,x,y,bulan(A,5)))+.18,i*1.3,rd(q.uniform(-9,9)),rd(q.uniform(-9,9)),q.uniform(.9,1.15))
    mm=ye('#4c7a1c','#38610f',p=.4,sss=.2,kat=.3); serp(har,[pul(mm,.13,.02,i+3) for i in range(5)],tavalar(kap,260,70),.4); return .1
def bakla(m,L,seed,r=.40):
    q=random.Random(seed); n=34; k1=q.uniform(-.5,.5); k2=q.uniform(-.25,.25); nok=[((i/(n-1)-.5)*L,k1*(2*i/(n-1)-1)**2,k2*sin(pi*i/(n-1))) for i in range(n)]
    return kopya(govde(nok,lambda t:r*min(1,(min(t,1-t)*L/.32+.35))**.6,m,24,lambda a,t:(1.2+.03*sin(t*L*4.4+seed),.40+.10*max(0,sin(t*L*4.0+seed))+.06*noise.noise(Vector((t*9,sin(a),seed))))))
@kay
def taze(kap):
    b=kap.tip!='kuvet'; m=ye('#686b1c','#4f5616','#84802c',p=.24,sss=.35,rad=(.3,.3,.06),kat=.85,ol=.9,bump=.12,bol=5); T=[bakla(m,L,i) for i,L in enumerate((6.6,5.6,7.4,6.1,5.0,7.0))]
    P,Q,S,sec=dok(kap,T,tavalar(kap,390,84),85,olcek=(.85,1.08),yatik=.12,surt=.3); har=Harita(kap); har.tane(T,P,Q,S,sec); ornekle(T,P,Q,S,sec)
    h=har.H[har.D>.8]; sv=float(np.percentile(h[h>-50],16)); bula(m,'#a5521a',sv,sv+.5,guc=.4)
    s=yagla(sosmal('#7d3608','#94490c',p=.08,sss=.2,rad=(.4,.12,.03),kat=.9,bump=.05),1.3,'#d98a1c',.42,.65); sos(har,s,sv,.18,.2,.04)
    dm=DOM(); A=har.H.copy(); serp(har,[elips(dm,.85,.6,.24,5,.22,1.6,i,.1,2.5) for i in range(5)],tavalar(kap,46,10),.35,.1,(.8,1.35),H=bulan(np.maximum(har.H,har.Z),2.5))
    ms=ye('#ecd9a0','#dcbf78',p=.2,sss=.6,kat=.8,gec=.15); so=[]
    for i in range(4): so.append(kopya(govde([(cos(a)*(.95+.1*i),sin(a)*.75,.12*sin(a*2+i)) for a in np.linspace(.2,2.2+.2*i,18)],[.14]*18,ms,10,lambda q,t:(.5,1.5))))
    serp(har,so,tavalar(kap,70,15),.35,.08,(.8,1.2),H=bulan(np.maximum(har.H,har.Z),2)); return .1
@kay
def dolma(kap):
    b=kap.tip!='kuvet'; mb=ye('#6c7a1c','#566a16','#8b8c30',p=.22,sss=.35,rad=(.4,.4,.08),kat=.85,ol=.45,bump=.18,bol=1.6,bd=.15); nt=mb.node_tree; pb=nt.nodes['Principled BSDF']; es=pb.inputs['Base Color'].links[0].from_socket; nt.links.new(karis(nt,aralik(nt,gurultu(nt,.55,8),.57,.70),es,'#6b3d10'),pb.inputs['Base Color'])
    def biber(seed):
        q=random.Random(seed); lob=q.choice((3,4,4)); f0=q.uniform(0,6); bm=bmesh.new(); N=120; R=[]
        pf=[(1.55,-.75),(1.62,-.35),(1.78,-.05),(2.05,.1),(2.4,.08),(2.75,-.12),(3.02,-.5),(3.18,-1.1),(3.2,-1.9),(3.1,-2.9),(2.9,-4),(2.5,-5),(1.6,-5.7),(.01,-5.8)]
        from lib import pr
        for r,z in pr([(a,b_) for a,b_ in pf],4):
            rw=[]
            for i in range(N):
                a=2*pi*i/N; k=abs(cos(lob*a/2+f0)); g=(1-.17*(1-k)**2.6*min(1,max(0,(r-1.2)/1.2)))*(1+.05*noise.noise(Vector((cos(a)*1.2,sin(a)*1.2,seed+z*.3)))); dz=-.42*(1-k)**2.4*math.exp(-((r-2.6)/.9)**2) if z>-1.5 else 0
                rw.append(bm.verts.new((r*g*cos(a),r*g*sin(a),z+dz+.09*noise.noise(Vector((cos(a)*2+seed,sin(a)*2,0)))*min(1,r-1.2))))
            R.append(rw)
        for a,c in zip(R,R[1:]):
            for i in range(N): bm.faces.new((a[i],a[(i+1)%N],c[(i+1)%N],c[i]))
        bmesh.ops.recalc_face_normals(bm,faces=bm.faces); return kopya(bmob(bm,mb))
    B=[biber(i) for i in range(6)]; mr=ye('#eec17c','#dd9f52','#f6d9a4',p=.24,sss=.45,rad=(.25,.14,.05),kat=.7,ol=2); T=[elips(mr,.36,.155,.15,3,.012,3,i,.02,2.5) for i in range(3)]; dm=DOM(); dl=[domates(dm,1.62,i+4,.5) for i in range(5)]; q=random.Random(3)
    if b: D=[(-3.55,.5,1),(3.6,-.3,3)]; zt=5.3; ol=1.1
    else: D=[(-7.15+c*7.15+q.uniform(-.12,.12),-10.4+r*6.95+q.uniform(-.12,.12),r*3+c) for r in range(4) for c in range(3)]; zt=kap.s+.75; ol=1.13
    har=Harita(kap); P=[]
    for x,y,i in D:
        o=koy(B[i%6],x,y,zt+q.uniform(-.2,.15),q.uniform(0,6),rd(q.uniform(-7,7)),rd(q.uniform(-7,7)),ol*q.uniform(.96,1.03)); har.nesne(o); z=o.location.z
        for _ in range(230): r=1.62*rng.random()**.5; a=rng.uniform(0,2*pi); P.append((x+r*cos(a),y+r*sin(a),z+.34*(1-(r/1.9)**2)-.12-rng.random()*.3))
        if (i+1)%4 or b: k=koy(dl[i%5],x+q.uniform(-.35,.35),y+q.uniform(-.35,.35),z+.5,q.uniform(0,6),rd(q.uniform(-10,10)),rd(q.uniform(-10,10)),q.uniform(.86,1.02))
    ornekle(T,P,donR(len(P),.35),rng.uniform(.9,1.1,len(P)))
    s=yagla(sosmal('#7f2e08','#98440c',p=.08,sss=.25,rad=(.5,.14,.04),kat=.9,bump=.05),1.2,'#c96a16',.42,.6); sos(har,s,(zt-1.9) if not b else .45,.25,.3,.05,ort=birikinti(.13,1.5) if b else None)
    mk=ye('#1c1612','#2c2119',p=.7,sss=0,kat=0); serp(har,[elips(mk,.05,.045,.04,2,.01,20,1)],tavalar(kap,200,50),.8,.03,(.5,1.2)); return .1
@kay
def cacik(kap):
    b=kap.tip!='kuvet'; har=Harita(kap,.1 if not b else .07)
    ic=ye('#b9cd72','#a6c05c','#d3dd9c',p=.16,sss=.3,rad=(.2,.25,.08),kat=.7,ol=2.2); kb=ye('#2f5a14','#23450e',p=.25,sss=.2,kat=.6); T=[]
    for i in range(5): # çeyrek dilim salatalık
        bm=bmesh.new(); R=1.05; n=14; A0=rd(82+6*i); h=.15+.02*i; ust=[bm.verts.new((0,0,h))]+[bm.verts.new((R*cos(A0*j/n),R*sin(A0*j/n),h)) for j in range(n+1)]; alt=[bm.verts.new((v.co.x,v.co.y,-h)) for v in ust]; bm.faces.new(ust); bm.faces.new(alt[::-1]); K=len(ust)
        for j in range(K): f=bm.faces.new((ust[j],alt[j],alt[(j+1)%K],ust[(j+1)%K])); f.material_index=1 if 0<j<K-1 else 0
        bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bmesh.ops.translate(bm,vec=(-.42,-.42,0),verts=bm.verts); o=bmob(bm,ic,pah=.045); o.data.materials.append(kb); dg=bpy.context.evaluated_depsgraph_get(); me=bpy.data.meshes.new_from_object(o.evaluated_get(dg)); bpy.data.objects.remove(o); T.append(kopya(ob(me,None)))
    n=tavalar(kap,430,120); P=[]
    while len(P)<n:
        x,y=rng.uniform(-har.w,har.w),rng.uniform(-har.h,har.h)
        if kap.d(x,y)>.7: P.append((x,y,kap.s-.16+rng.normal(.0,.07)))
    P=np.array(P); Q=donR(n,.16); S=rng.uniform(.72,1.05,n); sec=rng.integers(0,5,n); 
    # yatık dursun: x ekseni dönüşünü bastır
    for i in range(n): Q[i]=Quaternion((0,0,1),rng.uniform(0,6.28))@Quaternion((1,0,0),rng.normal(0,.2))@Quaternion((0,1,0),rng.normal(0,.2))
    har.tane(T,P,Q,S,sec); ornekle(T,P,Q,S,sec)
    s=yagla(ye('#f6f6f1',None,'#ffffff',p=.16,sss=.6,rad=(.5,.45,.35),kat=.5,ol=.5,bump=.08,bol=7,bd=.03),.75 if not b else 1.0,'#a9a62a',.40,.5,2.4,.18)
    def dal(har,Z): return Z+.06*np.sin(har.X*.5+np.sin(har.Y*.45)*1.6)
    sos(har,s,kap.s-.2,.12,.16,.08,ort=dal)
    mn=ye('#40611c','#2c4812',p=.55,sss=.15,kat=.15); A=np.maximum(har.Z,har.H); serp(har,[pul(mn,.15,.02,i+20) for i in range(5)],tavalar(kap,620,170),.25,0,(.6,1.4))
    ny=ye('#3f7a24','#2f6418','#5a9434',p=.32,sss=.25,kat=.35,ol=3,bump=.3,bol=8); L=[yaprak(ny,1.7,.52,.16,.12) for _ in range(1)]+[yaprak(ny,1.4,.45,.1,.1)]; z=lambda x,y:float(yuz(har,x,y,A))+.12
    for x,y,a,i in([(4.6,-7.2,.4,0),(5.6,-6.6,1.7,1),(4.2,-6.2,2.7,0),(-6.5,8.1,.9,0),(-5.7,8.9,2.3,1)] if not b else [(2.0,-1.9,.4,0),(2.9,-1.3,1.7,1),(1.7,-1.0,2.7,0)]): koy(L[i],x,y,z(x,y),a,.12,.1)
    pulbiber(har,tavalar(kap,70,16),egim=.2); return .1
@kay
def sutlac(kap):
    b=kap.tip!='kuvet'; mt=mal('#8a4527',.3,0,.6,kabart=.12,olcek=1.5,oyna=.12); q=random.Random(9)
    def kase(x,y,zt,sd,R=4.35):
        from lib import pr
        donel(mt,x,y,zt,[(R*r,z) for r,z in pr([(.70,-4.6),(.86,-4.3),(.97,-2.6),(1.0,-.5),(1.02,-.08),(1.0,.06),(.965,.04),(.945,-.2),(.93,-1.4)],5)],seg=128)
        m=ye('#edcf93',None,'#f3deb2',p=.3,sss=.45,rad=(.5,.3,.12),kat=.45,kp=.1,ol=.8); nt=m.node_tree; pb=nt.nodes['Principled BSDF']; es=pb.inputs['Base Color'].links[0].from_socket
        tc=dn(nt,'TexCoord'); mp=dn(nt,'Mapping'); mp.inputs['Location'].default_value=(sd*7.3,sd*3.1,sd); nt.links.new(tc.outputs['Object'],mp.inputs[0]); k=mp.outputs[0]
        n1=gurultu(nt,.24,3,0,k,.5); n2=gurultu(nt,1.5,6,.3,k,.6); ad=dn(nt,'Math',operation='MULTIPLY_ADD'); nt.links.new(n2,ad.inputs[0]); ad.inputs[1].default_value=.30; nt.links.new(n1,ad.inputs[2]); f=ad.outputs[0]
        r=dn(nt,'ValToRGB'); e=r.color_ramp.elements; e[0].position=.54; e[0].color=(1,1,1,1); e[1].position=.94; e[1].color=lin('#2a1006')
        for p,c in((.61,'#efcb85'),(.67,'#d99f4c'),(.74,'#b06a26'),(.82,'#6e3412')): x_=e.new(p); x_.color=lin(c)
        nt.links.new(f,r.inputs[0]); mx=dn(nt,'Mix',data_type='RGBA'); mx.inputs[0].default_value=1; ka=aralik(nt,f,.52,.62); nt.links.new(karis(nt,ka,es,r.outputs[0]),pb.inputs['Base Color'])
        bp=dn(nt,'Bump'); bp.inputs['Strength'].default_value=.7; bp.inputs['Distance'].default_value=.12; ad2=dn(nt,'Math',operation='MULTIPLY_ADD'); nt.links.new(gurultu(nt,3.2,4,.2,k),ad2.inputs[0]); ad2.inputs[1].default_value=.35; nt.links.new(f,ad2.inputs[2]); nt.links.new(ad2.outputs[0],bp.inputs['Height']); nt.links.new(bp.outputs[0],pb.inputs['Normal'])
        bm=bmesh.new(); N=96; J=36; V=[[bm.verts.new((r_*cos(2*pi*i/N),r_*sin(2*pi*i/N),-.28+.10*(j/J)**6+.09*noise.fractal(Vector((r_*cos(2*pi*i/N)*.5+sd*5,r_*sin(2*pi*i/N)*.5,sd)),1,2,4))) for i in range(N)] for j in range(1,J+1) for r_ in [R*.955*j/J]]; c=bm.verts.new((0,0,V[0][0].co.z))
        for i in range(N): bm.faces.new((c,V[0][i],V[0][(i+1)%N]))
        for a,d in zip(V,V[1:]):
            for i in range(N): bm.faces.new((a[i],d[i],d[(i+1)%N],a[(i+1)%N]))
        bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bmob(bm,m,(x,y,zt))
    if b: kase(0,0,4.75,2,5.2)
    else:
        for r in range(3):
            for c in range(2): kase(-4.75+c*9.5+q.uniform(-.12,.12),-9.1+r*9.1+q.uniform(-.12,.12),-1.5,r*2+c+1)
    return .1
@kay
def bezelye(kap):
    m=ye('#6f8a22','#587216','#8ea33a',p=.24,sss=.4,rad=(.3,.35,.08),kat=.75,ol=1.6,bump=.1,bol=6); hv=ye('#dd6a12','#c95408','#ec8426',p=.24,sss=.45,rad=(.4,.16,.04),kat=.75,ol=1.6); pt=ye('#e6bf66','#d9a84a','#f1d28a',p=.28,sss=.45,rad=(.4,.25,.08),kat=.6,ol=1.2); et=ye('#6d3a1f','#552a14','#8a5230',p=.42,sss=.12,kat=.5,ol=1.4,bump=.5,bol=5,bd=.1)
    p=[elips(m,.41,.40,.385,4,.025,3,i) for i in range(3)]; h=[elips(hv,.5,.46,.42,4,.04,1.6,i+5,0,5) for i in range(2)]; t=[elips(pt,.85,.75,.68,5,.08,1.2,i+9,0,4.2) for i in range(2)]; e=[elips(et,1.25,.95,.85,5,.2,1.1,i+15,.1,3.2) for i in range(3)]
    T=p*18+h*4+t+e[:1]; P,Q,S,sec=dok(kap,T,tavalar(kap,1900,420),70,olcek=(.88,1.12),bosluk=.55); har=Harita(kap); har.tane(T,P,Q,S,sec); ornekle(T,P,Q,S,sec)
    g=har.H[har.D>.6]; sv=float(np.percentile(g[g>-50],33)); s=yagla(sosmal('#8a3006','#a0480c',p=.1,sss=.25,rad=(.5,.14,.04),kat=.8,bump=.05),1.5,'#cf6414',.4,.5); 
    # boşta kalan sosta yüzen bezelye ve havuç
    U=[]; H0=bulan(har.H,2)
    for _ in range(9000):
        x,y=rng.uniform(-har.w,har.w),rng.uniform(-har.h,har.h)
        if kap.d(x,y)>.6 and yuz(har,x,y,H0)<sv+.1 and all((x-a)**2+(y-c)**2>.62 for a,c,_ in U) and noise.noise(Vector((x*.3,y*.3,4)))>-.28: U.append((x,y,sv+rng.normal(-.02,.08)))
    U=U[:tavalar(kap,360,70)]; T2=p*4+h; Q2=donR(len(U),1); S2=rng.uniform(.9,1.1,len(U)); c2=rng.integers(0,len(T2),len(U)); har.tane(T2,U,Q2,S2,c2); ornekle(T2,U,Q2,S2,c2)
    sos(har,s,sv,.16,.18,.03)
    dr=ye('#4c7a1c','#38610f',p=.4,sss=.2,kat=.3); serp(har,[pul(dr,.13,.02,i+3) for i in range(5)],tavalar(kap,170,45),.4); return .1
def limon():
    k=ye('#f2c21a','#f2c21a',p=.3,sss=.4,kat=.5,bump=.2,bol=12); a=ye('#f7eebc','#f7eebc',p=.4,sss=.6,kat=.2); d=ye('#f4d23a','#f0c828','#f9e06a',p=.08,sss=.6,rad=(.6,.5,.1),kat=1,ol=5,gec=.25,bump=.25,bol=6); R=2.35
    G=[halka(k,0,0,0,R,.2),sil(a,0,0,-.17,R,.33,.05)]
    for i in range(9):
        t0=2*pi*i/9+.05; t1=2*pi*(i+1)/9-.05; q=[]; r0,r1=.2,R-.27; bm=bmesh.new(); pts=[(r0*cos((t0+t1)/2),r0*sin((t0+t1)/2))]+[(r1*cos(t0+(t1-t0)*j/8),r1*sin(t0+(t1-t0)*j/8)) for j in range(9)]; u=[bm.verts.new((x,y,.2)) for x,y in pts]; l=[bm.verts.new((x,y,.1)) for x,y in pts]; bm.faces.new(u); bm.faces.new(l[::-1]); [bm.faces.new((u[j],l[j],l[(j+1)%10],u[(j+1)%10])) for j in range(10)]; bmesh.ops.recalc_face_normals(bm,faces=bm.faces); G.append(bmob(bm,d,pah=.07))
    return G
@kay
def sarma(kap):
    b=kap.tip!='kuvet'; m=ye('#4a4f1a','#383f13','#63622a',p=.46,sss=.15,rad=(.25,.3,.05),kat=.3,ol=.8,bump=.5,bol=2.6,bd=.10); nt=m.node_tree; pb=nt.nodes['Principled BSDF']; tc=dn(nt,'TexCoord'); vo=dn(nt,'TexVoronoi',feature='DISTANCE_TO_EDGE'); vo.inputs['Scale'].default_value=.55; vm=dn(nt,'VectorMath',operation='MULTIPLY_ADD'); nz=dn(nt,'TexNoise'); nz.inputs['Scale'].default_value=.9; nt.links.new(tc.outputs['Object'],nz.inputs['Vector']); nt.links.new(nz.outputs['Color'],vm.inputs[0]); vm.inputs[1].default_value=(1.6,1.6,1.6); nt.links.new(tc.outputs['Object'],vm.inputs[2]); nt.links.new(vm.outputs[0],vo.inputs['Vector']); dv=aralik(nt,vo.outputs[0],0,.05,1,0); es=pb.inputs['Base Color'].links[0].from_socket; mu=dn(nt,'Math',operation='MULTIPLY'); mu.inputs[1].default_value=.28; nt.links.new(dv,mu.inputs[0]); nt.links.new(karis(nt,mu.outputs[0],es,'#7c7838'),pb.inputs['Base Color'])
    bp=dn(nt,'Bump'); bp.inputs['Strength'].default_value=.35; bp.inputs['Distance'].default_value=.05; nt.links.new(dv,bp.inputs['Height']); nt.links.new(pb.inputs['Normal'].links[0].from_socket,bp.inputs['Normal']); nt.links.new(bp.outputs[0],pb.inputs['Normal'])
    T=[]
    for s in range(6):
        L=5.3+.3*(s%3); n=50; nok=[((i/(n-1)-.5)*L,.1*sin(i*.05+s),0) for i in range(n)]
        def kes(a,t,s=s): 
            w=((a/(2*pi)+t*.55+s*.17)%1); sar=.17*(1-w)**7 # yaprağın üst üste binen kenarı
            return .92+sar+.075*noise.noise(Vector((cos(a)*1.5,sin(a)*1.5,t*8+s*3)))+.02*noise.noise(Vector((cos(a)*4,sin(a)*4,t*25+s*3)))
        T.append(kopya(govde(nok,lambda t:.80*min(1,(min(t,1-t)*L/.34+.25))**.5,m,48,kes)))
    har=Harita(kap); q=random.Random(2); z0=kap.s-.9 if not b else .95; k=0
    if b: L_=[(-3.7+i*1.78,2.95+q.uniform(-.2,.2)-.25*i,0,86) for i in range(4)]+[(-2.5+i*1.78,-3.0+q.uniform(-.2,.2)-.2*i,0,93) for i in range(4)]
    else: L_=[(-9.9+c*1.65,-10.4+r*6.8+q.uniform(-.2,.2),0,90) for r in range(4) for c in range(13)]+[(-8.6+c*1.68+(r%2)*.4,-9.6+r*6.6,1.35,90) for r in range(3) for c in range(11) if (r*5+c)%7]
    for x,y,z,a in L_: k+=1; har.nesne(koy(T[k%6],x+q.uniform(-.05,.05),y,z0+z+q.uniform(-.06,.06),rd(a+q.uniform(-5,5)),rd(q.uniform(0,360)),0,q.uniform(.96,1.04)))
    s=yagla(sosmal('#6c5a10','#826e18',p=.05,sss=.2,rad=(.3,.25,.05),kat=1,bump=.04),1.1,'#c9b02a',.45,.7); sos(har,s,z0-.1 if not b else .22,.2,.2,.03,ort=birikinti(.16,1.0) if b else None)
    A=bulan(np.maximum(har.H,har.Z),4)
    for x,y,a,rx,ry in([(-5.6,8.2,.3,8,-6),(3.4,.6,1.2,-7,8),(6.4,-8.4,2.1,9,4),(-4.4,-6.2,.7,-6,-8)] if not b else [(5.7,1.2,.4,12,-14)]):
        once=set(bpy.context.scene.collection.objects); limon(); e=bpy.data.objects.new('l',None); bpy.context.scene.collection.objects.link(e)
        for o in [o for o in bpy.context.scene.collection.objects if o not in once and o is not e]: o.parent=e
        e.location=(x,y,float(np.maximum(har.H,har.Z)[(har.X-x)**2+(har.Y-y)**2<4.4].max())+.12); e.rotation_euler=(rd(rx),rd(ry),a); e.scale=(.92,)*3
    return .1
@kay
def bos(kap):
    kap.ob  # içi sıyrılmış küvet
    import mutfak; m=ye('#7a2406','#7a2406','#963a0c',p=.2,sss=.15,kat=.7,ol=.6,bump=.2,bol=3); nt=m.node_tree; pb=nt.nodes['Principled BSDF']; out=[n for n in nt.nodes if n.type=='OUTPUT_MATERIAL'][0]; tr=dn(nt,'BsdfTransparent'); mx=dn(nt,'MixShader'); tc=dn(nt,'TexCoord')
    g=dn(nt,'SeparateXYZ'); nt.links.new(tc.outputs['Object'],g.inputs[0]); 
    # kepçe izleri: yaylar boyunca sıyrılmış
    wv=dn(nt,'TexWave',wave_type='RINGS'); wv.inputs['Scale'].default_value=.09; wv.inputs['Distortion'].default_value=1.4; wv.inputs['Detail'].default_value=4; mp=dn(nt,'Mapping'); mp.inputs['Location'].default_value=(14,11,0); mp.inputs['Scale'].default_value=(1,.8,0); nt.links.new(tc.outputs['Object'],mp.inputs[0]); nt.links.new(mp.outputs[0],wv.inputs[0])
    n1=gurultu(nt,.34,8,.6,ruf=.62); n2=gurultu(nt,2.2,6); a=dn(nt,'Math',operation='MULTIPLY_ADD'); nt.links.new(wv.outputs[0],a.inputs[0]); a.inputs[1].default_value=.16; nt.links.new(n1,a.inputs[2]); c=dn(nt,'Math',operation='MULTIPLY_ADD'); nt.links.new(n2,c.inputs[0]); c.inputs[1].default_value=.14; nt.links.new(a.outputs[0],c.inputs[2])
    ks=[]
    for ek,yr in((0,8.6),(1,11.6)): ab=dn(nt,'Math',operation='ABSOLUTE'); nt.links.new(g.outputs[ek],ab.inputs[0]); ks.append(aralik(nt,ab.outputs[0],yr-4.5,yr+.8,0,.2))
    kk=dn(nt,'Math',operation='MAXIMUM'); nt.links.new(ks[0],kk.inputs[0]); nt.links.new(ks[1],kk.inputs[1]); c2=dn(nt,'Math',operation='ADD'); nt.links.new(kk.outputs[0],c2.inputs[0]); nt.links.new(c.outputs[0],c2.inputs[1]); c=c2
    nt.links.new(aralik(nt,c.outputs[0],.74,.80,0,.95),mx.inputs[0]); nt.links.new(tr.outputs[0],mx.inputs[1]); nt.links.new(pb.outputs[0],mx.inputs[2]); nt.links.new(mx.outputs[0],out.inputs[0])
    d=6.4; ic=[(IW-.6,IH-.6,IR,-3.2),(IW-.58,IH-.58,IR-.1,-d+1.4)]+[(IW-.58-2.4*(1-cos(pi/2*i/6)),IH-.58-2.4*(1-cos(pi/2*i/6)),IR-.1-.9*(1-cos(pi/2*i/6)),-d+1.45-1.4*sin(pi/2*i/6)) for i in range(1,7)]; loft(m,ic)
    fm=ye('#d98f4a','#c9742f','#e8b070',p=.26,sss=.4,rad=(.3,.14,.05),kat=.7,ol=1.1); f=elips(fm,.8,.44,.36,5,.035,1.6,1,.17)
    for x,y,a in((-7.6,-10.6,.4),(-6.7,-11.1,1.9),(-8.1,-9.3,2.6),(7.9,10.7,.2),(3.2,-3.1,1.1),(8.4,-10.9,2.2),(-2.2,6.4,.6)): koy(f,x,y,-d+.4,a)
    dr=mal('#c23a0a',.05,0,1,sss=.2); q=random.Random(4)
    for _ in range(26): x,y=q.uniform(-9,9),q.uniform(-12,12); r=q.uniform(.08,.34); yumak(dr,x,y,-d+.03,r,1,q.uniform(.8,1.2),.28)
    return .1
