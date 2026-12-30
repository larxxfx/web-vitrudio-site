"""Dört Buçuk filmi. python film.py <genis|dik> <klasor> <en> <ornek> <T,T,...>  (var olan kareyi atlar; SURE saniye sonra durur)"""
from somun import *; from mathutils import Matrix, noise as mn; import time
def E(T,a,b): return float(yum(a,b,T))
def ip(T,K):
    """yumuşak (pchip benzeri) ara değer; K: [(T,değer/tuple)]"""
    x=[k[0] for k in K]; v=np.array([np.atleast_1d(np.asarray(k[1],float)) for k in K]); 
    if T<=x[0]: r=v[0]
    elif T>=x[-1]: r=v[-1]
    else:
        h=np.diff(x)[:,None]; d=np.diff(v,axis=0)/h; m=np.zeros_like(v)
        for i in range(1,len(x)-1):
            a,b=d[i-1],d[i]; w1,w2=2*h[i]+h[i-1],h[i]+2*h[i-1]; ok=a*b>0; m[i]=np.where(ok,(w1+w2)/(w1/np.where(ok,a,1)+w2/np.where(ok,b,1)),0)
        i=int(np.searchsorted(x,T)-1); t=(T-x[i])/h[i,0]; r=(2*t**3-3*t*t+1)*v[i]+(t**3-2*t*t+t)*h[i]*m[i]+(3*t*t-2*t**3)*v[i+1]+(t**3-t*t)*h[i]*m[i+1]
    return float(r[0]) if len(r)==1 else tuple(float(q) for q in r)
def bos(ad): o=bpy.data.objects.new(ad,None); bpy.context.scene.collection.objects.link(o); return o
def topla(fn,ad):
    once=set(bpy.context.scene.collection.objects); fn(); k=bos(ad)
    for o in [o for o in bpy.context.scene.collection.objects if o not in once and o is not k and o.parent is None]: o.parent=k
    return k
def goster(k,v):
    for o in k.children: o.hide_render=not v
# ---------------------------------------------------------------- malzeme
def dn(m): nt=m.node_tree; return nt,nt.nodes['Principled BSDF']
def tahta(a,b_,olc=1.6,eks='x',p=.55,un=0,plank=0,merkez=(0,0,0),kab=.25,koyu=None):
    """gerçekçi ahşap: damar + gözenek + tahta farkı + isteğe bağlı serpilmiş un"""
    m=mal(a,p); nt,b=dn(m); N=nt.nodes.new; L=nt.links.new; tc=N('ShaderNodeTexCoord'); mp=N('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(.09,1,1) if eks=='x' else (1,.09,1); L(tc.outputs['Object'],mp.inputs[0])
    w=N('ShaderNodeTexNoise'); w.inputs['Scale'].default_value=olc; w.inputs['Detail'].default_value=8; w.inputs['Roughness'].default_value=.62; w.inputs['Distortion'].default_value=1.1; L(mp.outputs[0],w.inputs[0])
    mp2=N('ShaderNodeMapping'); mp2.inputs['Scale'].default_value=(.02,1,1) if eks=='x' else (1,.02,1); L(tc.outputs['Object'],mp2.inputs[0]); g=N('ShaderNodeTexNoise'); g.inputs['Scale'].default_value=26; g.inputs['Detail'].default_value=3; L(mp2.outputs[0],g.inputs[0])
    r=N('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=.33; r.color_ramp.elements[1].position=.68; r.color_ramp.elements[0].color=lin(b_); r.color_ramp.elements[1].color=lin(a); L(w.outputs[0],r.inputs[0])
    gr=N('ShaderNodeMapRange'); gr.inputs[1].default_value=.35; gr.inputs[2].default_value=.55; gr.inputs[3].default_value=.62; gr.inputs[4].default_value=1; L(g.outputs[0],gr.inputs[0]); mu=N('ShaderNodeMix'); mu.data_type='RGBA'; mu.blend_type='MULTIPLY'; mu.inputs[0].default_value=.8; L(r.outputs[0],mu.inputs[6]); L(gr.outputs[0],mu.inputs[7]); son=mu.outputs[2]
    if plank:
        t=N('ShaderNodeTexBrick'); t.offset=0; t.inputs['Scale'].default_value=1; t.inputs['Brick Width'].default_value=60 if eks=='x' else plank; t.inputs['Row Height'].default_value=plank if eks=='x' else 60; t.inputs['Mortar Size'].default_value=.012; t.inputs[1].default_value=(1,1,1,1); t.inputs[2].default_value=(.72,.70,.68,1); t.inputs[3].default_value=(.12,.1,.08,1); L(tc.outputs['Object'],t.inputs[0]); m3=N('ShaderNodeMix'); m3.data_type='RGBA'; m3.blend_type='MULTIPLY'; m3.inputs[0].default_value=1; L(son,m3.inputs[6]); L(t.outputs[0],m3.inputs[7]); son=m3.outputs[2]
    bp=N('ShaderNodeBump'); bp.inputs['Strength'].default_value=kab; bp.inputs['Distance'].default_value=.02; L(gr.outputs[0],bp.inputs['Height']); nor=bp.outputs[0]
    if un:
        geo=N('ShaderNodeNewGeometry'); vm=N('ShaderNodeVectorMath'); vm.operation='DISTANCE'; vm.inputs[1].default_value=merkez; L(geo.outputs['Position'],vm.inputs[0]); ra=N('ShaderNodeMapRange'); ra.inputs[1].default_value=.6; ra.inputs[2].default_value=4.2; ra.inputs[3].default_value=.30*un; ra.inputs[4].default_value=-.22; L(vm.outputs['Value'],ra.inputs[0])
        top=None
        for ol,ag in((1.1,.55),(7,.45),(48,.42)):
            z=N('ShaderNodeTexNoise'); z.inputs['Scale'].default_value=ol; z.inputs['Detail'].default_value=5; L(geo.outputs['Position'],z.inputs[0]); k=N('ShaderNodeMath'); k.operation='MULTIPLY'; k.inputs[1].default_value=ag; L(z.outputs[0],k.inputs[0])
            if top: ad_=N('ShaderNodeMath'); L(top,ad_.inputs[0]); L(k.outputs[0],ad_.inputs[1]); top=ad_.outputs[0]
            else: top=k.outputs[0]
        ad_=N('ShaderNodeMath'); L(top,ad_.inputs[0]); L(ra.outputs[0],ad_.inputs[1]); q=N('ShaderNodeMapRange'); q.interpolation_type='SMOOTHSTEP'; q.inputs[1].default_value=.76; q.inputs[2].default_value=1.12; L(ad_.outputs[0],q.inputs[0]); mx=N('ShaderNodeMix'); mx.data_type='RGBA'; L(q.outputs[0],mx.inputs[0]); L(son,mx.inputs[6]); mx.inputs[7].default_value=lin('#eee5d3'); son=mx.outputs[2]
        b3=N('ShaderNodeBump'); b3.inputs['Strength'].default_value=.5; b3.inputs['Distance'].default_value=.02; L(q.outputs[0],b3.inputs['Height']); L(nor,b3.inputs['Normal']); nor=b3.outputs[0]; rr=N('ShaderNodeMapRange'); rr.inputs[3].default_value=p; rr.inputs[4].default_value=.95; L(q.outputs[0],rr.inputs[0]); L(rr.outputs[0],b.inputs['Roughness'])
    L(son,b.inputs['Base Color']); L(nor,b.inputs['Normal']); return m
def tugla(h,harc,en,boy,kay=.5,kur=0,p=.9,oy=.55):
    """UV üstünde tuğla; kur: is"""
    m=mal(h,p); nt,b=dn(m); N=nt.nodes.new; L=nt.links.new; uv=N('ShaderNodeUVMap'); nz=N('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=2.2; nz.inputs['Detail'].default_value=7; L(uv.outputs[0],nz.inputs[0]); mz=N('ShaderNodeVectorMath'); mz.operation='MULTIPLY_ADD'; mz.inputs[1].default_value=(.10,.10,0); L(nz.outputs[1],mz.inputs[0]); L(uv.outputs[0],mz.inputs[2])
    t=N('ShaderNodeTexBrick'); t.offset=kay; t.inputs['Scale'].default_value=1; t.inputs['Brick Width'].default_value=en; t.inputs['Row Height'].default_value=boy; t.inputs['Mortar Size'].default_value=.045; t.inputs['Mortar Smooth'].default_value=.4; a=lin(h); t.inputs[1].default_value=a; t.inputs[2].default_value=tuple(c*oy for c in a[:3])+(1,); t.inputs[3].default_value=lin(harc); L(mz.outputs[0],t.inputs[0])
    n=N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=1.0; n.inputs['Detail'].default_value=9; n.inputs['Roughness'].default_value=.65; L(uv.outputs[0],n.inputs[0]); g=N('ShaderNodeMapRange'); g.inputs[1].default_value=.35; g.inputs[2].default_value=.7; g.inputs[3].default_value=1.15; g.inputs[4].default_value=1-.75*max(kur,.25 if oy<.8 else .12); L(n.outputs[0],g.inputs[0]); mu=N('ShaderNodeMix'); mu.data_type='RGBA'; mu.blend_type='MULTIPLY'; mu.inputs[0].default_value=1; L(t.outputs[0],mu.inputs[6]); L(g.outputs[0],mu.inputs[7]); L(mu.outputs[2],b.inputs['Base Color'])
    n2=N('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value=9; n2.inputs['Detail'].default_value=8; L(uv.outputs[0],n2.inputs[0]); b1=N('ShaderNodeBump'); b1.inputs['Strength'].default_value=.6; b1.inputs['Distance'].default_value=.05; L(n2.outputs[0],b1.inputs['Height']); b2=N('ShaderNodeBump'); b2.invert=True; b2.inputs['Strength'].default_value=.9; b2.inputs['Distance'].default_value=.07; L(t.outputs[1],b2.inputs['Height']); L(b1.outputs[0],b2.inputs['Normal']); L(b2.outputs[0],b.inputs['Normal']); return m
def kor():
    """yanan köz: külle örtülü, çatlaklarından ışıyan kömür"""
    m=mal('#17110f',.95); nt,b=dn(m); N=nt.nodes.new; L=nt.links.new; tc=N('ShaderNodeTexCoord'); oi=N('ShaderNodeObjectInfo'); n=N('ShaderNodeTexNoise'); n.noise_dimensions='4D'; n.inputs['Scale'].default_value=2.4; n.inputs['Detail'].default_value=4; n.inputs['Roughness'].default_value=.5; L(tc.outputs['Object'],n.inputs[0]); mw=N('ShaderNodeMath'); mw.operation='MULTIPLY'; mw.inputs[1].default_value=40; L(oi.outputs['Random'],mw.inputs[0]); L(mw.outputs[0],n.inputs['W'])
    r=N('ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].position=.50; e[0].color=(0,0,0,1); e[1].position=.86; e[1].color=(1,.66,.20,1); k=e.new(.60); k.color=(.5,.075,.003,1); k=e.new(.72); k.color=(1,.30,.02,1); L(n.outputs[0],r.inputs[0]); L(r.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=2.3; m['kor']=1
    gr=N('ShaderNodeValToRGB'); gr.color_ramp.elements[0].color=lin('#14100e'); gr.color_ramp.elements[1].color=lin('#4b4643'); gr.color_ramp.elements[0].position=.5; gr.color_ramp.elements[1].position=.62; n2=N('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value=3; n2.inputs['Detail'].default_value=8; L(tc.outputs['Object'],n2.inputs[0]); L(n2.outputs[0],gr.inputs[0]); L(gr.outputs[0],b.inputs['Base Color']); n3=N('ShaderNodeTexVoronoi'); n3.inputs['Scale'].default_value=7; L(tc.outputs['Object'],n3.inputs[0]); bp=N('ShaderNodeBump'); bp.inputs['Strength'].default_value=.8; bp.inputs['Distance'].default_value=.05; L(n3.outputs[0],bp.inputs['Height']); L(bp.outputs[0],b.inputs['Normal']); return m
def uvag(P,U,m,yum_=True):
    """P (J,I,3), U (J,I,2)"""
    J,I,_=P.shape; me=bpy.data.meshes.new('u'); F=[(j*I+i,j*I+i+1,(j+1)*I+i+1,(j+1)*I+i) for j in range(J-1) for i in range(I-1)]; me.from_pydata([tuple(p) for p in P.reshape(-1,3)],[],F); uv=me.uv_layers.new(); V=U.reshape(-1,2); uv.data.foreach_set('uv',V[np.array(F).ravel()].astype(np.float32).ravel()); return ob(me,m,yum=yum_)
# ---------------------------------------------------------------- eşya
AY=12.0; AG,AH=3.1,1.55 # ağız y, yarı en, dik duvar yüksekliği (üstü yarım elips)
def kemer(n=60,g=AG,h=AH,t=1.75):
    a=np.linspace(pi,0,n); return [(-g,-.02)]+[(g*np.cos(x),h+t*np.sin(x)) for x in a]+[(g,-.02)]
def firin():
    K=np.array(kemer()); s=np.concatenate([[0],np.cumsum(np.hypot(*np.diff(K,axis=0).T))])
    # ön yüz: ağız çevresinden dikdörtgene
    W0,H0=4.6,9.5; D=[]
    for x,z in K:
        k=min(W0/max(abs(x),1e-6),(H0)/max(z,1e-6)) if z>0 else W0/abs(x); D.append((x*k,min(z*k,H0)) if z>0 else (W0*np.sign(x),-.02))
    D=np.array(D); q=np.linspace(0,1,14)[:,None,None]; B=K[None]*(1-q)+D[None]*q; P=np.stack([B[...,0],np.full(B.shape[:2],AY),B[...,1]],-1); uvag(P,np.stack([P[...,0],P[...,2]],-1),tugla('#d6cbb9','#c9bda9',2.1,.68,oy=.88),False)
    # kemer taşları
    m=[mal(h,.9,0,0,.5,14,.35) for h in('#a3674a','#94583c','#b0785a')]; ark=s[-1]; n=27
    for i in range(n):
        u=(i+.5)/n*ark; j=np.searchsorted(s,u)-1; f=(u-s[j])/(s[j+1]-s[j]); p=K[j]*(1-f)+K[j+1]*f; t=K[j+1]-K[j]; ro=math.atan2(t[1],t[0]); nn=np.array([-t[1],t[0]])/np.hypot(*t); c=p+nn*.42; o=kutu(m[i%3],0,0,-.42,ark/n-.055,1.5,.84,.03); o.data.transform(Matrix.Translation((0,0,0))); o.location=(c[0],AY+.35,c[1]); o.rotation_euler=(0,-ro,0); 
        for v in o.data.vertices: v.co+=Vector((random.uniform(-.012,.012),random.uniform(-.03,.03),random.uniform(-.012,.012)))
    # iç tonoz ve arka duvar
    der=np.linspace(AY+.3,AY+13,40); G=4.9; Kc=np.array(kemer(60,G,1.4,2.7)); sc=np.concatenate([[0],np.cumsum(np.hypot(*np.diff(Kc,axis=0).T))]); P=np.stack([np.repeat(Kc[None,:,0],40,0),np.repeat(der[:,None],62,1),np.repeat(Kc[None,:,1],40,0)],-1); U=np.stack([np.repeat(der[:,None],62,1),np.repeat(sc[None],40,0)],-1); ic=tugla('#9c7358','#4a3b31',2.1,.66,.5,.9); uvag(P,U,ic,True)
    kutu(None,0,0,0,.01,.01,.01).hide_render=True
    x=np.linspace(-G,G,30); z=np.linspace(-.02,4.4,20); X,Z=np.meshgrid(x,z); uvag(np.stack([X,np.full_like(X,AY+12.6),Z],-1),np.stack([X,Z],-1),ic,False)
    x=np.linspace(-G,G,30); Kx=np.interp(x,Kc[:,0],Kc[:,1]); z=np.linspace(0,1,8)[:,None]; mz=np.interp(x,K[1:-1,0],K[1:-1,1],0,0); Z=mz[None]*(1-z)+np.maximum(Kx,mz)[None]*z; uvag(np.stack([np.repeat(x[None],8,0),np.full((8,30),AY+.9),Z],-1),np.stack([np.repeat(x[None],8,0),Z],-1),ic,False)
    # taban taşları
    q=random.Random(5); tm=[tabantas(h) for h in('#a08a74','#927d68','#aa947d','#988069')]
    for i in range(-2,3):
        for j in range(5): kutu(q.choice(tm),i*2.42,AY+.1+j*2.42+1.2,-.5+q.uniform(-.012,.012),2.385,2.385,.5,.035)
def tabantas(h):
    m=mal(h,.92,0,0,.45,7,.28); return m
def kozler():
    q=random.Random(11); mk=kor(); ko=mal('#1a1412',.95,0,0,.8,8)
    def par(x,y,z,r,sd):
        o=yumak(mk,x,y,z,r,q.uniform(.7,1.4),q.uniform(.7,1.3),q.uniform(.6,.95),.17,(q.random()*3,q.random()*3,q.random()*3),sd); return o
    for i in range(150):
        x=-4.35+abs(q.gauss(0,.62)); y=AY+2.2+q.random()*8.2; h=max(0,1-(x+4.4)/1.9); par(x,y,.12+q.random()*.75*h,q.uniform(.13,.34),i)
    for i in range(36): par(-3.0+q.random()*5.8,AY+10.6+q.random()*1.3,.12+q.random()*.35,q.uniform(.14,.32),200+i)
    for (x,y,z,ry,rz,L_) in((-4.0,AY+5.2,.95,.10,1.42,3.4),(-3.75,AY+7.8,.85,-.06,1.75,3.0),(-4.25,AY+6.6,1.25,.05,1.55,3.2)):
        bm=bmesh.new(); bmesh.ops.create_cone(bm,cap_ends=True,segments=40,radius1=.34,radius2=.29,depth=L_); bmesh.ops.subdivide_edges(bm,edges=[e for e in bm.edges if abs(e.verts[0].co.z-e.verts[1].co.z)>.1],cuts=40)
        for v in bm.verts: k=mn.fractal(Vector((v.co.x*2.5,v.co.y*2.5,v.co.z*1.4+x)),1,2,5); v.co.x*=1+.35*k; v.co.y*=1+.35*k
        bmob(bm,mk,(x,y,z),(math.pi/2,ry,rz-math.pi/2))
SC=.058 # kamış yarıçapı
def sepet():
    pr,pz=profil(*HAL['sep']); H=HAL['sep'][1]; m=mal('#c8a064',.75,0,0,.6,30,.18); nt,b=dn(m)
    # kamışa un
    N=nt.nodes.new; L=nt.links.new; eski=b.inputs['Base Color'].links[0].from_socket; tc=N('ShaderNodeTexCoord'); n=N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=5; n.inputs['Detail'].default_value=9; n.inputs['Roughness'].default_value=.75; L(tc.outputs['Object'],n.inputs[0]); r=N('ShaderNodeMapRange'); r.inputs[1].default_value=.42; r.inputs[2].default_value=.62; r.inputs[4].default_value=.85; L(n.outputs[0],r.inputs[0]); mx=N('ShaderNodeMix'); mx.data_type='RGBA'; L(r.outputs[0],mx.inputs[0]); L(eski,mx.inputs[6]); mx.inputs[7].default_value=lin('#eee3cd'); L(mx.outputs[2],b.inputs['Base Color'])
    k=pz>=HAL['sep'][2]; r_=pr[k]; h=H-pz[k]; s=np.concatenate([[0],np.cumsum(np.hypot(np.diff(r_),np.diff(h)))]); u=SC; i=0
    while u<s[-1]+.42:
        if u<=s[-1]: rr,hh=np.interp(u,s,r_),np.interp(u,s,h)
        else: rr,hh=r_[-1]+(u-s[-1])*.22,h[-1]+(u-s[-1])*.97
        ang=np.interp(u,s,np.gradient(h,s)) if u<s[-1] else 1
        o=halka(m,0,0,hh+SC*2-SC*math.sqrt(max(0,1-ang**2))-.0,rr+SC*ang,SC,(random.uniform(-.006,.006),random.uniform(-.006,.006),i*.7)); u+=SC*1.94; i+=1
TB=.12
def pr_(L,n=6):
    P=[L[0]]+L+[L[-1]]; g=lambda a,b,c,d,t:.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3); return [tuple(g(*[P[i+j][e] for j in(-1,0,1,2)],q/n) for e in(0,1)) for i in range(1,len(P)-2) for q in range(n)]+[L[-1]]
def kurek():
    m=tahta('#c79a62','#94683a',2.0,'y',.6,.75,0,(0,0,TB)); bm=bmesh.new(); P=[]; w,h,r=1.75,1.75,.7
    for cx,cy,a0 in((w-r,h-r,0),(-w+r,h-r,90),):
        for k in range(17): a=math.radians(a0+k*90/16); P.append((cx+r*math.cos(a),cy+r*math.sin(a)))
    sol=[(-w,-.9),(-1.7,-1.35),(-1.52,-1.75),(-1.2,-2.12),(-.78,-2.42),(-.45,-2.68),(-.29,-2.98),(-.225,-3.35),(-.2,-4.2),(-.2,-15)]; Q=pr_(sol[:-1])+[sol[-1]]; P+=Q+[(-x,y) for x,y in Q[::-1]]
    a=[bm.verts.new((x,y,0)) for x,y in P]; f=bm.faces.new(a); e=bmesh.ops.extrude_face_region(bm,geom=[f]); bmesh.ops.translate(bm,vec=(0,0,TB),verts=[v for v in e['geom'] if isinstance(v,bmesh.types.BMVert)]); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); o=bmob(bm,m,pah=.035); return o
def jilet():
    """sap +x yönünde uzanır, bıçak ucu orijinde"""
    ah=tahta('#7a4a2b','#4a2a17',3,'x',.4); ce=mal('#c9ccd0',.22,1); pi_=mal('#b08a4a',.3,1)
    bm=bmesh.new(); v=[bm.verts.new(p) for p in((0,0,0),(.42,0,-.02),(.42,0,.20),(.04,0,.20))]; f=bm.faces.new(v); e=bmesh.ops.extrude_face_region(bm,geom=[f]); bmesh.ops.translate(bm,vec=(0,.006,0),verts=[q for q in e['geom'] if isinstance(q,bmesh.types.BMVert)]); bmob(bm,ce)
    boru(ce,[(.3,.003,.1),(.62,.003,.12)],.035); donel(pi_,.60,.003,.12,[(0,0),(.055,0),(.062,.03),(.062,.16),(.055,.19),(0,.19)],(0,math.pi/2-.05,0),48); donel(ah,.78,.003,.13,[(0,0),(.055,0),(.075,.1),(.088,.45),(.078,.95),(.09,1.25),(.07,1.42),(.03,1.47),(0,1.47)],(0,math.pi/2-.05,0),64)
def bicak():
    """ağız -z, uç +y; sap -y. Bıçak düzlemi x=0"""
    ce=mal('#cfd2d6',.24,1,0,.05,40); ah=tahta('#4c2c1b','#2a170d',3,'y',.42); bm=bmesh.new(); N=90; alt=[]; ust=[]
    for i in range(N+1): y=-1.6+i/N*3.6; di=.028*abs(((i%6)/3)-1); uc=max(0,(y-1.6)/.4); alt.append((y,di+uc*uc*.18)); ust.append((y,.36-uc*.10))
    for sx in(-1,1):
        A=[bm.verts.new((0*sx,y,z)) for y,z in alt]; M_=[bm.verts.new((sx*.011,y,z+.09)) for y,z in alt]; U=[bm.verts.new((sx*.011,y,z)) for y,z in ust]
        for i in range(N): bm.faces.new((A[i],A[i+1],M_[i+1],M_[i])); bm.faces.new((M_[i],M_[i+1],U[i+1],U[i]))
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bmob(bm,ce,yum=False); kutu(ah,0,-2.25,.04,.17,1.32,.30,.06); [sil(ce,.0,-1.9-i*.35,.19,.035,.176,.004,(0,math.pi/2,0)) for i in range(0)]
def izgara():
    m=mal('#b9bcc0',.25,1); g,d=2.05,1.6; z=.2
    boru(m,[(-g,-d,z),(g,-d,z),(g,d,z),(-g,d,z)],.035,kapali=True)
    for i in range(1,20): x=-g+i*2*g/20; boru(m,[(x,-d,z+.03),(x,d,z+.03)],.016)
    for y in(-.8,0,.8): boru(m,[(-g,y,z),(g,y,z)],.026)
    for x in(-g+.15,g-.15): boru(m,[(x,-d,z),(x,-d,.03),(x,-d+.35,.03)],.03,'B'); boru(m,[(x,d,z),(x,d,.03),(x,d-.35,.03)],.03,'B')
def kesme(): 
    kutu(tahta('#7d4f30','#4b2a17',1.5,'x',.45,0,0,(0,0,0),.2),0,.1,0,5.6,3.7,.22,.07)
def kese():
    """tabanı açılmış, ağzı kıvrık kese kâğıdı"""
    im=bpy.data.images.load('/root/yeni/firin/kese.png'); m=mal('#b98d5c',.82); nt,b=dn(m); N=nt.nodes.new; L=nt.links.new; uv=N('ShaderNodeUVMap'); t=N('ShaderNodeTexImage'); t.image=im; t.extension='EXTEND'; L(uv.outputs[0],t.inputs[0]); L(t.outputs[0],b.inputs['Base Color'])
    tc=N('ShaderNodeTexCoord'); v=N('ShaderNodeTexVoronoi'); v.feature='DISTANCE_TO_EDGE'; v.inputs['Scale'].default_value=1.7; n=N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=1.6; n.inputs['Detail'].default_value=6; L(tc.outputs['Object'],n.inputs[0]); vm=N('ShaderNodeVectorMath'); vm.operation='MULTIPLY_ADD'; vm.inputs[1].default_value=(.6,.6,.6); L(n.outputs[1],vm.inputs[0]); L(tc.outputs['Object'],vm.inputs[2]); L(vm.outputs[0],v.inputs[0]); mr=N('ShaderNodeMapRange'); mr.inputs[2].default_value=.16; L(v.outputs[0],mr.inputs[0]); ad_=N('ShaderNodeMath'); L(mr.outputs[0],ad_.inputs[0]); L(n.outputs[0],ad_.inputs[1]); bp=N('ShaderNodeBump'); bp.inputs['Strength'].default_value=.45; bp.inputs['Distance'].default_value=.05; L(ad_.outputs[0],bp.inputs['Height']); L(bp.outputs[0],b.inputs['Normal'])
    w,d,h=.98,.58,3.15; J=90; k=26; C=[]; 
    yol=[(-w,-d),(w,-d),(w,0),(w,d),(-w,d),(-w,0),(-w,-d)]; pts=[]; us=[]
    for a,(p,q) in enumerate(zip(yol,yol[1:])):
        for i in range(k): f=i/k; pts.append((p[0]*(1-f)+q[0]*f,p[1]*(1-f)+q[1]*f,a,f))
    pts.append((-w,-d,5,1)); P=[];U=[]
    for j in range(J+1):
        z=j/J*h; r=[];u=[]
        for i,(x,y,a,f) in enumerate(pts):
            ic=(1-abs(y)/d) if a in(1,2,4,5) else 0; kap=.30*(z/h)**1.6; x2=x-np.sign(x)*ic*kap; y2=y*(1-.42*(z/h)**2.2); nn=mn.fractal(Vector((x*1.1,y*1.1+7,z*.9)),1,2,4); n3=mn.noise(Vector((x*.7,y*.7,z*.5+3))); s_=min(1,z/.35)
            x2+=.05*nn*s_*(1 if ic else .3); y2+=(.085*nn+.10*n3)*s_*(1 if a in(0,3) else .2); zz=z+(.05*math.sin(x*3+1)+.03*nn)*(z/h)**4+(.03 if (i%2) else 0)*(j==J); r.append((x2,y2,zz)); u.append(((x+w)/(2*w) if a==0 else (.985 if a in(1,2,3) else .015),z/h))
        P.append(r);U.append(u)
    o=uvag(np.array(P),np.array(U),m); s=o.modifiers.new('k','SOLIDIFY'); s.thickness=.012; return o
def kirinti():
    q=random.Random(3); m=[mal('#b9793a',.7,0,0,.5,40),mal('#e6cf9e',.8),mal('#6e3a1a',.6)]; V={0:[],1:[],2:[]}
    for i in range(170):
        x=q.gauss(.15,.75); y=q.gauss(-.75,.5); r=min(.021,abs(q.gauss(.010,.012))+.005)
        if y>.0: continue
        V[q.choice((0,0,1,1,2))].append((x,y,r))
    for k,L_ in V.items():
        bm=bmesh.new()
        for x,y,r in L_:
            g=bmesh.ops.create_icosphere(bm,subdivisions=1,radius=r); s=(q.uniform(.7,1.6),q.uniform(.7,1.6),q.uniform(.3,.8))
            for v in g['verts']: v.co=Vector((v.co.x*s[0]*q.uniform(.8,1.2)+x,v.co.y*s[1]*q.uniform(.8,1.2)+y,v.co.z*s[2]+r*.35+.222))
        bmob(bm,m[k],yum=False)
# ---------------------------------------------------------------- ekmek içi
def kenar(S,X0=0.0):
    """x=X0 kesitinin (y,z) çevresi; satır satır"""
    N=S.N; P=S.P.reshape(N,N,3); x=P[...,0]-X0; C=[]
    for j in range(N):
        k=np.nonzero((x[j,:-1]<=0)&(x[j,1:]>0))[0]
        if len(k): i=k[len(k)//2]; f=x[j,i]/(x[j,i]-x[j,i+1]); C.append(P[j,i,1:]*(1-f)+P[j,i+1,1:]*f)
    return np.array(C)
def ekmekici(S,yon,adim=.0026):
    """kesit yüzü, x=0 düzleminde; yon: yüzün baktığı x yönü"""
    f=f'{ONB}/ic.npz'; C=kenar(S); y0,y1=C[:,0].min()-.01,C[:,0].max()+.01; z1=C[:,1].max()+.01; ny,nz=int((y1-y0)/adim),int(z1/adim); y=np.linspace(y0,y1,ny); z=np.linspace(0,z1,nz); Y,Z=np.meshgrid(y,z); Y=Y.astype(np.float32); Z=Z.astype(np.float32)
    from PIL import Image,ImageDraw
    im=Image.new('L',(ny,nz)); ImageDraw.Draw(im).polygon([((a-y0)/adim,b/adim) for a,b in C],fill=1); ma=np.array(im,bool)
    if os.path.exists(f): d=np.load(f); der,ken,g1=d['a'],d['b'],d['c']
    else:
        ken=np.full(Y.shape,9.,np.float32); Q=C[::2].astype(np.float32)
        for a,b in Q: ken=np.minimum(ken,(Y-a)**2+(Z-b)**2)
        ken=np.sqrt(ken); q=np.random.default_rng(8); n=max(ny,nz); G=fgur(n,51,3,60,1.2)[:nz,:ny]; G2=fgur(n,52,3,60,1.2)[:nz,:ny]; g1=fgur(n,53,1,9,.6)[:nz,:ny]; Yw=Y+G*.011; Zw=Z+G2*.011; B=[]
        def ek(say,a,b,kmin):
            for _ in range(say):
                cy,cz=q.uniform(y0,y1),q.uniform(0,z1); i,j=int((cy-y0)/adim),int(cz/adim); i=min(i,ny-1); j=min(j,nz-1)
                if not ma[j,i]: continue
                R=a+(b-a)*q.random()**2.2; k=ken[j,i]
                if k<kmin+R*.8: continue
                R*=min(1,.45+k/.28); B.append((cy,cz,q.uniform(-.75,.55)*R,R))
        ek(95,.055,.135,.07); ek(620,.026,.06,.05); ek(5200,.010,.028,.035); ek(15000,.004,.011,.03)
        IN=[];
        der=np.zeros(Y.shape,np.float32)
        def bas(B):
            for cy,cz,cx,R in B:
                el=q.uniform(.72,1.0); th=q.normal(0,.6)+math.atan2(cz-.4,cy)*.0; a,b=R/el,R*el; c=R; k=int(a*1.35/adim)+3; i,j=int((cy-y0)/adim),int(cz/adim); s=(slice(max(0,j-k),min(nz,j+k)),slice(max(0,i-k),min(ny,i+k))); dy,dz=Yw[s]-cy,Zw[s]-cz; u=(dy*math.cos(th)+dz*math.sin(th))/a; v=(-dy*math.sin(th)+dz*math.cos(th))/b; m=1-u*u-v*v; ok=m>0; w=np.sqrt(np.clip(m,0,1))*c; g,c2=-cx-w,-cx+w # derinlik: içe +
                D=der[s]; der[s]=np.where(ok&(g<=D+.002)&(c2>D),c2,D)
        B.sort(key=lambda t:-t[2]-t[3]); [bas(B) for _ in range(3)]
        der=np.minimum(der,.17); np.savez(f,a=der,b=ken,c=g1)
    ko=np.clip(1-ken/.035,0,1); G4=fgur(max(ny,nz),54,30,220,1.2)[:nz,:ny]; kab=np.exp(-(ken/(.024*np.clip(1+.38*G4,.45,1.9)))**2); al=np.clip(der/.09,0,1)[...,None]; C1=srgb('#ead6ad')*(1+.03*g1[...,None]); C1=C1*(1-al*np.array([.06,.11,.20])); ge=np.exp(-(ken/.075)**1.5)[...,None]; C1=C1*(1-ge)+srgb('#cf9f5c')*ge; k=yum(.25,.8,kab)[...,None]; C1=C1*(1-k)+srgb('#8a5128')*k; C1=lineer(np.clip(C1,0,1))
    X=yon*(.0015-der*(1-kab)+.0013*g1*(1-kab)); P=np.stack([X,Y,Z],-1).reshape(-1,3); i,j=np.meshgrid(np.arange(ny-1),np.arange(nz-1)); a=(j*ny+i).ravel(); F=np.stack([a,a+1,a+ny+1,a+ny],-1); F=F[ma.ravel()[F].all(1)]
    if yon<0: F=F[:,::-1]
    me=bpy.data.meshes.new('ic'); me.vertices.add(len(P)); me.vertices.foreach_set('co',P.astype(np.float32).ravel()); me.loops.add(len(F)*4); me.loops.foreach_set('vertex_index',F.astype(np.int32).ravel()); me.polygons.add(len(F)); me.polygons.foreach_set('loop_start',np.arange(0,len(F)*4,4,dtype=np.int32)); me.update(calc_edges=True); at=me.color_attributes.new('renk','FLOAT_COLOR','POINT'); at.data.foreach_set('color',np.concatenate([C1.reshape(-1,3),np.ones((len(P),1))],1).astype(np.float32).ravel())
    m=mal('#ffffff',.62); nt,b=dn(m); v=nt.nodes.new('ShaderNodeVertexColor'); v.layer_name='renk'; nt.links.new(v.outputs[0],b.inputs['Base Color']); b.inputs['Subsurface Weight'].default_value=.4; b.inputs['Subsurface Radius'].default_value=(.06,.04,.02); b.inputs['Subsurface Scale'].default_value=.5; return ob(me,m)
def yarim(S,yon):
    """S'nin x*yon>0 yarısı (kabuk)"""
    P=S.P.copy(); g=P[:,0]*yon>=0; k=g[S.F].any(1); F=S.F[k]; P[:,0]=np.where(g,P[:,0],0); me=bpy.data.meshes.new('y'); me.vertices.add(len(P)); me.vertices.foreach_set('co',P.astype(np.float32).ravel()); me.loops.add(len(F)*4); me.loops.foreach_set('vertex_index',F.astype(np.int32).ravel()); me.polygons.add(len(F)); me.polygons.foreach_set('loop_start',np.arange(0,len(F)*4,4,dtype=np.int32)); me.update(calc_edges=True); uv=me.uv_layers.new(name='u'); uv.data.foreach_set('uv',np.stack([(S.x/DY+1)*.5,(S.y/DY+1)*.5],-1)[F.ravel()].astype(np.float32).ravel()); me.polygons.foreach_set('use_smooth',np.ones(len(F),bool)); me.materials.append(S.m)
    o=bpy.data.objects.new('y',me); bpy.context.scene.collection.objects.link(o); i=ekmekici(S,-yon); i.parent=o; o2=bos('yar'); o.parent=o2; return o2,o,i
def buhar():
    me=bpy.data.meshes.new('b'); me.from_pydata([(-1.5,.25,.7),(1.5,.25,.7),(1.5,.25,4.6),(-1.5,.25,4.6)],[],[(0,1,2,3)]); uv=me.uv_layers.new(); [setattr(l,'uv',u) for l,u in zip(uv.data,[(0,0),(1,0),(1,1),(0,1)])]
    m=bpy.data.materials.new('b'); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); N=nt.nodes.new; L=nt.links.new; u=N('ShaderNodeUVMap'); mp=N('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1.3,.55,1); L(u.outputs[0],mp.inputs[0]); n=N('ShaderNodeTexNoise'); n.noise_dimensions='4D'; n.inputs['Scale'].default_value=1.5; n.inputs['Detail'].default_value=5; n.inputs['Roughness'].default_value=.55; n.inputs['Distortion'].default_value=.7; L(mp.outputs[0],n.inputs[0]); r=N('ShaderNodeMapRange'); r.interpolation_type='SMOOTHSTEP'; r.inputs[1].default_value=.40; r.inputs[2].default_value=.78; L(n.outputs[0],r.inputs[0])
    sp=N('ShaderNodeSeparateXYZ'); L(u.outputs[0],sp.inputs[0]); a=N('ShaderNodeFloatCurve') ; b=N('ShaderNodeFloatCurve')
    for q,P in((a,[(0,0),(.2,.1),(.5,1),(.8,.1),(1,0)]),(b,[(0,0),(.12,.9),(.45,.5),(.8,.08),(1,0)])):
        c=q.mapping.curves[0]; c.points[0].location=P[0]; c.points[1].location=P[-1]; [c.points.new(*p) for p in P[1:-1]]; q.mapping.update()
    L(sp.outputs[0],a.inputs[1]); L(sp.outputs[1],b.inputs[1]); x=N('ShaderNodeMath'); x.operation='MULTIPLY'; L(a.outputs[0],x.inputs[0]); L(b.outputs[0],x.inputs[1]); y=N('ShaderNodeMath'); y.operation='MULTIPLY'; L(x.outputs[0],y.inputs[0]); L(r.outputs[0],y.inputs[1]); g=N('ShaderNodeMath'); g.operation='MULTIPLY'; L(y.outputs[0],g.inputs[0]); g.inputs[1].default_value=0
    t=N('ShaderNodeBsdfTransparent'); e=N('ShaderNodeEmission'); e.inputs[0].default_value=(1,.95,.88,1); e.inputs[1].default_value=.9; mx=N('ShaderNodeMixShader'); L(g.outputs[0],mx.inputs[0]); L(t.outputs[0],mx.inputs[1]); L(e.outputs[0],mx.inputs[2]); o=N('ShaderNodeOutputMaterial'); L(mx.outputs[0],o.inputs[0]); q=ob(me,m,yum=False); q.visible_shadow=False; q.visible_diffuse=False; q.visible_glossy=False; return q,g.inputs[1],n.inputs['W'],mp.inputs['Location']
# ---------------------------------------------------------------- sahne
class Film:
    def __init__(f,bicim,N=640,tn=2048):
        f.b=bicim; s=f.s=ac(); hdri('interior',1,40); nt=s.world.node_tree; f.bg=nt.nodes['Background']; mx=nt.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs[0].default_value=1; env=[n for n in nt.nodes if n.type=='TEX_ENVIRONMENT'][0]; nt.links.new(env.outputs[0],mx.inputs[6]); nt.links.new(mx.outputs[2],f.bg.inputs[0]); f.dun=mx.inputs[7]
        f.S=Somun(N,tn); f.som=bos('som'); f.S.ob.parent=f.som
        f.mek=topla(f.mekan,'mekan'); f.fir=topla(firin,'firin'); f.koz=topla(kozler,'koz'); f.sep=topla(sepet,'sepet'); f.kur=topla(kurek,'kurek'); f.jil=topla(jilet,'jilet'); f.bic=topla(bicak,'bicak'); f.izg=topla(izgara,'izgara'); f.kes=topla(kesme,'kesme'); f.kki=topla(kirinti,'kirinti'); f.kag=topla(kese,'kese'); f.yar=None; f.buh=buhar()
        c=bpy.data.cameras.new('k'); f.k=bpy.data.objects.new('k',c); s.collection.objects.link(f.k); s.camera=f.k; c.dof.use_dof=True; c.sensor_fit='HORIZONTAL'; c.clip_start=.05; c.clip_end=200
        f.lam=isik('AREA',1.6,1.2,6.2,1,'#ffd6a0',.9,.9,(0,0,0)); f.dol=isik('AREA',-7,-3,6,1,'#9fb8ff',5,5,(0,0,.3)); f.kozi=isik('AREA',-2.9,AY+6.0,2.5,1,'#ffbd80',.9,4.2,(0,AY+5.5,.4)); f.kozb=isik('AREA',.4,AY+10.4,1.6,1,'#ffb272',4.5,1.0,(0,AY+5.5,.5)); f.agz=isik('AREA',1.4,AY+.9,2.5,1,'#fff2e2',1.8,1.0,(0,AY+5.5,.5))
        l=bpy.data.lights.new('g','SUN'); l.angle=math.radians(.9); f.gun=bpy.data.objects.new('g',l); s.collection.objects.link(f.gun); f.gun.rotation_euler=(Vector((0,0,.3))-Vector((-6.0,12,4.9))).to_track_quat('-Z','Y').to_euler(); l.color=lin('#ffd9a6')[:3]
        f.on=isik('AREA',-7.5,-2.6,4.6,1,'#fff3e2',3,3,(0,0,.4))
        s.cycles.use_adaptive_sampling=True; s.cycles.adaptive_threshold=.03; s.cycles.use_denoising=True; s.cycles.denoiser='OPENIMAGEDENOISE'; s.cycles.max_bounces=6; s.cycles.diffuse_bounces=3; s.cycles.glossy_bounces=3; s.cycles.transparent_max_bounces=8; s.cycles.sample_clamp_indirect=4; s.cycles.caustics_reflective=s.cycles.caustics_refractive=False; s.cycles.seed=7; s.cycles.use_animated_seed=False; s.render.use_persistent_data=True; s.view_settings.view_transform='AgX'; s.view_settings.look='AgX - Medium High Contrast'; s.render.image_settings.file_format='PNG'
    def mekan(f):
        f.masa=tahta('#a97c50','#6d472a',1.3,'x',.6,1.0,1.9,(0,-.2,0)); kutu(f.masa,0,-.2,-.5,26,9.2,.5,.05)
        du=mal('#cfc3ad',.95,0,0,.35,3,.10); yan=mal('#6b7f78',.9,0,0,.3,4,.12)
        px0,px1,pz0,pz1=-10.6,-4.9,1.2,8.4
        for x0,x1,z0,z1 in((-30,px0,-6,14),(px1,-4.55,-6,14),(px0,px1,-6,pz0),(px0,px1,pz1,14),(4.55,30,-6,14),(-4.6,4.6,9.4,14),(-4.6,4.6,-6,-.02)): kutu(du,(x0+x1)/2,AY+.55,z0,x1-x0,1.1,z1-z0,0)
        kutu(mal('#5b4636',.9),0,AY/2,-6.3,60,40,.3,0)
        ce=tahta('#5d6f66','#4a5a52',1.5,'y',.5); 
        for x in(px0+.12,(px0+px1)/2,px1-.12): kutu(ce,x,AY+.5,pz0,.24,.3,pz1-pz0,.03)
        for z in(pz0,pz0+2.4,pz0+4.75,pz1-.24): kutu(ce,(px0+px1)/2,AY+.5,z,px1-px0,.26,.24,.03)
        # dışarısı
        me=bpy.data.meshes.new('gok'); me.from_pydata([(-34,AY+9,-4),(-5.2,AY+9,-4),(-5.2,AY+9,18),(-34,AY+9,18)],[],[(0,1,2,3)]); m=bpy.data.materials.new('gok'); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); e=nt.nodes.new('ShaderNodeEmission'); o=nt.nodes.new('ShaderNodeOutputMaterial'); nt.links.new(e.outputs[0],o.inputs[0]); g=nt.nodes.new('ShaderNodeNewGeometry'); sp=nt.nodes.new('ShaderNodeSeparateXYZ'); mr=nt.nodes.new('ShaderNodeMapRange'); mr.inputs[1].default_value=0; mr.inputs[2].default_value=11; r=nt.nodes.new('ShaderNodeValToRGB'); nt.links.new(g.outputs['Position'],sp.inputs[0]); nt.links.new(sp.outputs[2],mr.inputs[0]); nt.links.new(mr.outputs[0],r.inputs[0]); nt.links.new(r.outputs[0],e.inputs[0]); f.gokr=r.color_ramp; f.goke=e; g_=ob(me,m,yum=False); g_.visible_shadow=False; g_.visible_diffuse=False
        # karşı evlerin çatı çizgisi ve ışıkları
        ev=f.evm=bpy.data.materials.new('ev'); ev.use_nodes=True; f.eve=ev.node_tree.nodes['Principled BSDF']; f.eve.inputs['Roughness'].default_value=1
        for x,w,h in((-19.5,3.4,5.2),(-16.4,2.6,3.0),(-13.6,2.8,4.6),(-10.6,3.0,3.4),(-7.3,3.4,4.3)): o=kutu(ev,x,AY+8,-4,w,.4,h+4,0); o.visible_shadow=False
        f.camm=mal('#ffb45c',.5,em=6)
        for x,z in((-13.2,3.2),(-16.6,2.1),(-10.2,2.4)): o=kutu(f.camm,x,AY+7.75,z,.42,.05,.6,0); o.visible_shadow=False
    # ---- durum
    def an(f,T):
        S=f.S; Z0=0.0; fy=AY+5.5
        # --- somun hâli
        ma,mb=HAL['top'],HAL['sep']; kabar=E(T,.42,.64)
        if T<.95: mor=kar(kar(ma,mb,E(T,.2,.42)*.75),mb,kabar)
        else: mor=kar(mb,HAL['kab'],E(T,.90,1.0))
        ps=E(T,2.62,3.02); mor=kar(mor,HAL['pis'],ps); w=.02+.80*E(T,1.36,1.5)+1.75*E(T,2.60,2.98); acl=E(T,2.62,3.0); kx=np.clip((T-1.42)/.42,0,1) if T<1.86 else 1.0; ci=T>1.36
        gun=E(T,.44,.62)*(1-.25*ps); kub=(.03+.16*kabar)*E(T,.18,.36)*(1-E(T,.70,.82)); pur=.5+.5*E(T,.44,.62); ha=E(T,.44,.62)
        bake=ip(T,[(2.56,0),(2.75,.17),(3.0,.66),(3.2,.77),(3.42,.82),(5,.82)])
        an_=(tuple(round(q,4) for q in mor),round(w,4),float(kx),round(acl,4),round(gun,4),round(pur,3),round(kub,4))
        if an_!=getattr(f,'ank',None): S.sekil(mor,w if ci else .02,1 if ci else 0,acl,gun,kx if ci else 1.0,pur,kub); f.ank=an_
        S.dokula(round(bake,3),ha)
        # --- yerler
        H=mb[1]; Mx=lambda c,th,o=(0,0,0): Matrix.Translation(c)@Matrix.Rotation(th,4,'X')@Matrix.Translation((-o[0],-o[1],-o[2])); L_=Matrix.Translation((0,0,2*SC+H))@Matrix.Rotation(pi,4,'X'); piv=(0,0,.5)
        sabah=T>=3.52; f.kur.location=(0,-17,0); jy=False; ye=(0,0,0)
        if T<.42:
            q=E(T,.10,.42); yuk=1.55*math.sin(pi*min(1,q/.98))**.8 if 0<q<1 else 0; son=L_; a=pi*E(T,.13,.36); hz=mor[1]/2
            M0=Mx((0,0,hz+yuk),a,(0,0,hz)); M1=Mx((0,0,2*SC+H-hz+yuk),a,(0,0,hz)); k=E(T,.2,.42); M=Matrix.Translation(M0.translation.lerp(M1.translation,k))@M0.to_3x3().to_4x4(); f.som.matrix_world=M; bx=3.3*(1-E(T,.12,.30)); f.sep.matrix_world=Matrix.Translation((bx,1.9*(1-E(T,.12,.30)),0))
        elif T<.90:
            q=E(T,.62,.90); a=pi*E(T,.65,.84); y=1.75*math.sin(pi*q); z=.5+(TB+2*SC+H-.5-.5)*E(T,.7,.9)+y; B=Mx((0,0,z),a,piv); 
            if T>=.62 and q>=.9999: B=Mx((0,0,TB+2*SC+H),pi)
            f.sep.matrix_world=B; f.som.matrix_world=B@L_
        else:
            q=E(T,.90,1.0); r=E(T,.93,1.04); f.sep.matrix_world=Mx((3.3*r,2.1*r,TB*(1-r)+2*SC+H+.42*r*0+1.15*math.sin(pi*min(1,q))**.8+(.42)*r),pi); 
            gir=E(T,2.10,2.50); f.som.matrix_world=Matrix.Translation((0,fy*gir if not sabah else 0,TB*(1-E(T,2.5,2.56))))
        ks=E(T,.60,.82); f.kur.location=(0,-17*(1-ks)+fy*E(T,2.10,2.50)-19*E(T,2.50,2.66),0)
        # jilet
        if 1.12<T<1.99:
            xk=float(np.clip(kx,0,1))*1.12*2*XC-XC-.9; xk=max(-XC*.86,min(XC*.93,xk)); i=int(np.argmin((S.x-xk)**2+(S.y-hat(xk))**2)); p=S.P[i].copy(); y_=hat(xk)/10; g=E(T,1.12,1.42); c=E(T,1.86,1.99); f.jil.location=(p[0]+2.6*(1-g)+3.0*c,p[1]-1.8*(1-g)-.6*c,TB+p[2]-.045+2.4*(1-g)+1.6*c); f.jil.rotation_euler=(-.28,-.62+.25*float(kx),-.42)
        goster(f.jil,1.12<T<1.99)
        # sabah: ızgara, tahta, bıçak
        z=.2+.03+.016; hop=E(T,4.06,4.20)-E(T,4.22,4.36); zz=z*(1-E(T,4.06,4.36))+.22*E(T,4.06,4.36)+.95*hop; kay=E(T,4.10,4.27)
        f.izg.location=(9*kay,0,0); f.kes.location=(-10*(1-kay),0,0); goster(f.izg,sabah and kay<1); goster(f.kes,sabah and kay>0); goster(f.kki,T>4.5); goster(f.sep,T<2.3 or sabah); goster(f.kur,T<2.7); goster(f.fir,T<=3.52 or True); goster(f.koz,T<3.52); goster(f.mek,True)
        goster(f.kag,T>4.05); f.kag.location=(.55 if f.b=='genis' else .75,2.75+9*(1-E(T,4.05,4.35))*0+0,0); kg=E(T,4.30,4.62); f.kag.location=((1.45 if f.b=='genis' else 1.6)+7*(1-kg),2.6 if f.b=='genis' else 2.5,0); f.kag.scale=(.84,.84,.84); f.kag.rotation_euler=(0,0,-.24+.5*(1-kg))
        if sabah: f.sep.matrix_world=Matrix.Translation((5.6,4.2,0)); f.som.matrix_world=Matrix.Translation((0,0,zz))
        bi=E(T,4.36,4.44); in_=E(T,4.42,4.62); cik=E(T,4.64,4.76); f.bic.location=(0,-.35+.55*math.sin(T*70)*(1-abs(2*in_-1))**.5*(0<in_<1),1.55+2.2*(1-bi)-(1.33)*in_+3.2*cik); goster(f.bic,4.36<T<4.76); 
        bol=T>=4.42
        if bol and not f.yar: f.yar=[yarim(S,1),yarim(S,-1)]
        S.ob.hide_render=bol
        if f.yar:
            a=E(T,4.62,4.94); (s_,_,_),(l_,_,_)=f.yar; s_.location=(.40*a,-.42*a,zz); s_.rotation_euler=(0,0,math.radians(64)*a); l_.location=(-.52*a,.52*a,zz); l_.rotation_euler=(0,0,math.radians(20)*a)
            for h in f.yar:
                for o in h[1:]: o.hide_render=not bol
        q,g_,w_,lo=f.buh; k=E(T,3.6,3.85)*(1-E(T,4.05,4.25)); g_.default_value=.34*k; q.hide_render=k<=0; w_.default_value=T*1.6; lo.default_value=(0,-T*1.6,0); q.rotation_euler=(0,0,math.radians(-22 if f.b=='dik' else 4)); q.location=(0,0,.1)
        # --- ışık
        ic=E(T,2.36,2.54)*(1-E(T,3.47,3.57)); gn=E(T,3.47,3.57); erk=ip(T,[(0,0),(.4,.05),(1,.42),(2,.8),(2.4,1)])
        f.lam.data.energy=330*(1-.45*erk)*(1-ic)*(1-gn); f.dol.data.energy=(170+420*erk)*(1-ic)*(1-gn)+0*gn; f.dol.data.color=lin(['#7f9dff','#a9bcf5'][erk>.6])[:3] if False else tuple(np.array(lin('#6f90ff')[:3])*(1-erk)+np.array(lin('#c3cdf0')[:3])*erk)
        tit=1+.07*math.sin(T*61)+.05*math.sin(T*97+1); ki=E(T,1.9,2.4)*(1-gn); f.kozi.data.energy=300*ki*tit*(1-.45*E(T,3.3,3.5))+60*(1-gn)*(1-ki); f.kozb.data.energy=150*ki*tit+90*(1-ki)*(1-gn); f.agz.data.energy=ip(T,[(2.3,0),(2.55,80),(3.0,150),(3.4,250),(3.5,230),(3.57,0)])
        f.gun.data.energy=10*gn; f.on.data.energy=780*gn
        f.bg.inputs[1].default_value=(.05+.13*erk)*(1-ic)*(1-gn)+.012*ic+.62*gn; d=np.array([.55,.68,1.])*(1-gn)+np.array([1,.97,.92])*gn; f.dun.default_value=(*d,1)
        gece=[('#2c3f78','#16224c'),('#c98a86','#33457f'),('#e9c9ae','#8aa2cc'),('#fff3dd','#dfe9f2')]; k=ip(T,[(0,0),(1,1),(2,2),(3.4,2.3),(3.57,3),(5,3)]); i=min(2,int(k)); h=k-i
        for n,e in enumerate(f.gokr.elements): c=np.array(lin(gece[i][n]))*(1-h)+np.array(lin(gece[i+1][n]))*h; e.color=c
        f.goke.inputs[1].default_value=ip(T,[(0,1.5),(1,1.2),(2,1.2),(3.4,1.3),(3.57,3.2),(5,3.2)]); ev_=ip(T,[(0,0),(1,.25),(2,.7),(3.5,1)]); f.eve.inputs['Base Color'].default_value=tuple(a*(1-ev_)+b*ev_ for a,b in zip(lin('#0a0f1f'),lin('#a89c90'))); f.eve.inputs['Emission Color'].default_value=lin('#16224a'); f.eve.inputs['Emission Strength'].default_value=1.0*(1-ev_); f.camm.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=ip(T,[(0,9),(1,6),(1.8,0)])
        # --- kamera: hedef(x,y,z), yön(az), yükseklik(el), uzaklık, görüş eni, kaydırma x,y, diyafram
        if f.b=='genis':
            K=[(0,(0,0,.45, 5,11.5,10.5,6.2,-.15,.125,.5)),(.30,(.1,.1,.95, 3,17,10.8,6.9,-.13,.07,.6)),(.55,(0,0,.6, 0,38,9.6,5.6,-.12,.03,.7)),(.78,(0,0,1.2, -4,24,11,7.2,-.12,.02,.6)),(1,(0,0,.45,-5,21,10.2,6.0,-.145,.06,.6)),
               (1.6,(0,0,.55,-3,40,8.8,4.9,-.11,.02,.9)),(2,(0,0,.5,-2,35,9,5.4,-.13,.02,.8)),(2.12,(0,.3,.5,-1,27,9.2,6,-.10,.02,.7)),(2.34,(0,9,.7,0,13,9.8,6.9,-.02,0,.7)),(2.56,(0,fy,.55,4,14,5.6,6.0,-.12,.02,.8)),(3.0,(0,fy,.52,-9,20,5.2,5.0,-.155,.03,1.0)),(3.34,(0,fy,.55,-14,23,5.0,4.6,-.13,.02,1.0)),(3.50,(.05,fy-.52,.80,-10,40,3.4,1.12,0,0,2.2)),(3.56,(.05,fy-.52,.80,-8,42,3.4,1.12,0,0,2.2)),
               (3.80,(0,fy,.62,-5,25,8.5,4.8,-.12,.03,.8)),(4,(0,fy,.60,4,12,10.5,5.9,-.155,.11,.6)),(4.3,(0,fy,.75,2,18,10.8,6.6,-.13,.05,.7)),(4.6,(0,fy,.75,-2,25,10.4,6.2,-.13,.03,.8)),(5,(.1,fy,.62,3,17,10.2,6.3,-.145,.09,.7))]
        else:
            K=[(0,(0,0,.45, 4,13,12,3.3,0,.36,.7)),(.30,(.1,.1,.95, 2,25,12,3.6,0,.13,.8)),(.55,(0,0,.6, 0,40,11,3.3,0,.14,.9)),(.78,(0,0,1.2,-4,25,12,3.7,0,.10,.8)),(1,(0,0,.45,-5,22,12,3.3,0,.28,.8)),
               (1.6,(0,0,.55,-3,42,10.6,3.0,0,.14,1.1)),(2,(0,0,.5,-2,37,11,3.2,0,.16,1)),(2.12,(0,.3,.5,-1,28,10.5,3.6,0,.12,.8)),(2.34,(0,9,.7,0,13,9.8,4.4,0,.06,.7)),(2.56,(0,fy,.55,4,14,5.6,3.6,0,.14,.8)),(3.0,(0,fy,.52,-9,20,5.2,3.0,0,.18,1.0)),(3.34,(0,fy,.55,-14,23,5.0,2.85,0,.14,1.0)),(3.50,(.05,fy-.52,.80,-10,40,3.4,.62,0,0,2.2)),(3.56,(.05,fy-.52,.80,-8,42,3.4,.62,0,0,2.2)),
               (3.80,(0,fy,.62,-20,24,9.5,2.9,0,.16,.9)),(4,(0,fy,.60,-27,15,12,3.3,0,.34,.7)),(4.3,(0,fy,.75,-26,20,12,3.9,0,.2,.8)),(4.6,(0,fy,.75,-22,22,12,3.9,0,.2,.9)),(5,(.0,fy,.62,-19,17,12,4.05,0,.33,.8))]
        tx,ty,tz,az,el,uz,en,sx,sy,fs=ip(T,K)
        if sabah: ty-=fy
        if sabah and T<4.1: tz+=(z)*1.0
        elif not sabah and T>.85 and T<2.5: tz+=TB
        a,e=math.radians(az),math.radians(el); h=Vector((tx,ty,tz)); d=Vector((math.sin(a)*math.cos(e),-math.cos(a)*math.cos(e),math.sin(e))); c=f.k.data; f.k.location=h+d*uz; f.k.rotation_euler=(-d).to_track_quat('-Z','Y').to_euler(); c.lens=36*uz/en; c.shift_x=sx; c.shift_y=sy; c.dof.focus_distance=uz-(.55 if en>1 else .02); c.dof.aperture_fstop=fs*(1.1 if en>1 else 1)
        f.s.view_settings.exposure=ip(T,[(0,.25),(2,.1),(2.4,.2),(3,.25),(3.45,.2),(3.57,0),(5,0)])
    def cek(f,T,yol,en,orn):
        f.an(T); r=f.s.render; r.resolution_x=en; r.resolution_y=round(en/1.5) if f.b=='genis' else en*2; r.filepath=yol; f.s.cycles.samples=orn; bpy.ops.render.render(write_still=True)
if __name__=='__main__':
    b,kl,en,orn,Ts=sys.argv[1:6]; TT=[float(x) for x in Ts.split(',')]; os.makedirs(kl,exist_ok=True); TT=[t for t in TT if not os.path.exists(f'{kl}/{t:.3f}.png')]; bit=time.time()+float(os.environ.get('SURE','420'))
    if not TT: print('HEPSI VAR'); sys.exit()
    f=Film(b,640 if int(en)<2000 else 900); t0=time.time(); print('@@ kuruldu')
    for t in TT:
        t1=time.time(); f.cek(t,f'{kl}/{t:.3f}.png',int(en),int(orn)); print(f'@@ {b} {t:.3f} {time.time()-t1:.1f}sn')
        if time.time()>bit: print('@@ SURE'); break
