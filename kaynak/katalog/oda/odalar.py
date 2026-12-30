import sys; sys.path.insert(0,'/root/oda')
from lib import *
import lib
from math import sin,cos,pi,radians as rd
from mathutils import noise
A=W/2
def anahtar(guc=260,renk='#fff1dc',sol=True,dolgu=150,drenk='#ffffff',aci=52):
    s=-1 if sol else 1
    isik('SPOT',s*K(2.6,1.7),-3.2,K(4.6,5.2),guc*4,renk,.22,hedef=(-s*K(.7,.3),D*.75,K(.7,1.1)),aci=aci,yumusak=.35)
    isik('AREA',0,-1.6,K(3.9,4.4),dolgu*K(1,.8),drenk,K(3.6,2),1.2,hedef=(0,1.6,1.0))
def izgara_golge(cubuk,aralik,x,y,z,en=2.4,aci=0):
    """Işığın önünde duran, görüntüye girmeyen şerit gölgelik"""
    m=mal('#000000')
    for i in range(cubuk): o=kutu(m,x+(i-(cubuk-1)/2)*aralik,y,z,aralik*.42,.01,en,0); o.visible_camera=False; o.visible_glossy=False; o.visible_diffuse=False
# ---------------------------------------------------------------- Üç Top
def dondurma():
    lib.CZ=1.75
    P=mal('#f49cab',.75,kabart=.12,olcek=90,oyna=.05); Z=dugum('#fff0e2','#ef7f93','dama',2.05,.2,.45)
    oda(P,Z,tavan=mal('#ffe9df',.8),pervaz=mal('#fff0e2',.4)); site('dondurma',cer=mal('#fff4ea',.4))
    def top(c,x,y,z,r,sd,koy=None):
        """Kaşıkla alınmış top: düz üst, altta yırtık etek"""
        m=mal(c,.5,sss=.35,kabart=.28,olcek=55,oyna=.09); bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=6,radius=r)
        for v in bm.verts:
            n=v.co.normalized(); q=Vector((n.x*1.2,n.y*1.2,n.z*4+sd)); t=max(0,1-abs(n.z+.42)/.34); a=math.atan2(n.y,n.x)
            v.co*=1+.022*noise.noise(q*1.5)+.014*noise.noise(Vector((n.x*3,n.y*3,n.z*17+sd)))
            e=t**1.3*r*(.17+.10*noise.noise(Vector((cos(a)*3.2,sin(a)*3.2,sd*3)))+.06*noise.noise(Vector((cos(a)*9,sin(a)*9,n.z*7+sd)))); v.co.x+=n.x*e; v.co.y+=n.y*e; v.co.z-=t*r*.05
            if n.z<-.62: v.co.z=max(v.co.z,-r*.68)
        bmob(bm,m,(x,y,z))
    def kulah():
        bm=bmesh.new(); N=192; J=90; hh=1.12; V=[]
        for j in range(J+1):
            t=j/J; r=.045+.315*t; row=[]
            for i in range(N):
                a=2*pi*i/N; u=(i/N*14+t*6)%1; v=(i/N*14-t*6)%1; g=max(max(0,1-abs(u-.5)/.13),max(0,1-abs(v-.5)/.13)); g=min(1,g*1.6); row.append(bm.verts.new(((r+.014*g)*cos(a),(r+.014*g)*sin(a),t*hh)))
            V.append(row)
        for j in range(J):
            for i in range(N): bm.faces.new((V[j][i],V[j][(i+1)%N],V[j+1][(i+1)%N],V[j+1][i]))
        bmob(bm,mal('#d18d45',.6,oyna=.16,kabart=.16,olcek=120),(0,0,.17)); donel(mal('#c9853f',.6),0,0,1.26,pr([(.35,0),(.40,.02),(.415,.08),(.385,.115),(.35,.09),(.34,.03)]))
        donel(mal('#fff6ea',.3,kat=.5),0,0,0,pr([(0,0),(.33,0),(.34,.03),(.2,.06),(.1,.12),(.09,.17),(.13,.3),(.175,.46),(.185,.47),(.165,.45),(.12,.3)]))
        top('#fbeccb',0,0,1.6,.4,1); top('#ee6f86',.02,0,2.1,.345,2.3); top('#b8d78e',-.01,0,2.53,.285,4.1)
        yumak(mal('#c3122b',.1,kat=1),.01,-.02,2.86,.085); boru(mal('#4d6b2a',.5),[(.01,-.02,2.93),(.05,-.02,3.05),(.13,-.04,3.11)],.009,'BEZ')
    grup(kulah,(-1.86,1.0,.93),(-.77,.55,.5))
    def toplar():
        top('#ee6f86',.0,.0,.3,.42,4); top('#fbeccb',.52,.45,.22,.31,5); top('#b8d78e',-.55,-.3,.165,.24,6); top('#7a4330',.5,-.36,.15,.215,7)
    grup(toplar,(1.55,1.0,1),(.68,.6,.62))
    for i in range(K(52,34)):
        a,b=random.uniform(-A*.7,A*.92),random.uniform(.15,1.9); c=random.choice(['#e5445f','#fbeccb','#6fae5b','#3f7fd0','#f2b33a']); q=random.random()*3; boru(mal(c,.3,kat=.5),[(a,b,.018),(a+.062*cos(q),b+.062*sin(q),.018)],.015)
    # çizgili tente
    n=K(16,8); w=W/n
    for i in range(n):
        bm=bmesh.new(); m=mal('#fff4ea' if i%2 else '#e2526c',.75); v=[]; x0=-A+i*w
        for t in range(9): 
            f=t/8; v.append([bm.verts.new((x0+w*u,.04+.5*(1-f),H-.02-.26*f*f)) for u in(0,1)])
        for p,q in zip(v,v[1:]): bm.faces.new((p[0],p[1],q[1],q[0]))
        d=[bm.verts.new((x0+w*(.5-.5*cos(pi*k/12)),.04,H-.28-.115*sin(pi*k/12))) for k in range(13)]; bm.faces.new([v[-1][0]]+d+[v[-1][1]]) if 0 else bm.faces.new(d)
        bmob(bm,m,yum=False)
    anahtar(240,'#fff0de'); return .3
# ---------------------------------------------------------------- Kırkbeşlik
def plak():
    lib.CZ=1.6
    P=mal('#dc9d1b',.8,kabart=.12,olcek=90,oyna=.06); oda(P,dugum('#7a4320','#3e1d0d','ahsap',2.4,.3,.35),pervaz=mal('#6b3315',.4),tavan=mal('#e8b13a',.8)); site('plak',3.5,cer=mal('#3e1d0d',.4),z=.88,zd=.86)
    CE=dugum('#8c4a20','#4d220d','ahsap',3,.35,.3); L=K(3.6,1.9); n=K(4,2)
    kutu(CE,0,2.14,.26,L,.62,.52,.012)
    for i in range(n): kutu(CE,-L/2+L/n*(i+.5),1.82,.29,L/n-.03,.02,.46,.006); sil(mal('#d9a441',.25,1),-L/2+L/n*(i+.5)+.3*K(1,.9),1.81,.52,.016,.03,.004,(pi/2,0,0))
    for a in(-L/2+.15,L/2-.15):
        for b in(1.95,2.35): donel(CE,a,b,0,[(0,0),(.018,0),(.034,.27),(0,.27)])
    # duvarda çıtalar
    if not DIK:
        for s in(-1,1):
            for i in range(5): kutu(CE,s*(A-.06-.085*i),D-.03,.12,.04,.05,H-.12,.004)
    V=mal('#0c0b0b',.28,kat=.3); nt=V.node_tree; tc=nt.nodes.new('ShaderNodeTexCoord'); w=nt.nodes.new('ShaderNodeTexWave'); w.wave_type='RINGS'; w.rings_direction='Z'; w.inputs['Scale'].default_value=16; bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.5; bp.inputs['Distance'].default_value=.01; nt.links.new(tc.outputs['Object'],w.inputs[0]); nt.links.new(w.outputs[0],bp.inputs['Height']); nt.links.new(bp.outputs[0],nt.nodes['Principled BSDF'].inputs['Normal'])
    def pl(R,et,egim):
        def f():
            ax=(rd(egim),0,0); e=R*sin(rd(egim))+.01; sil(V,0,0,e,R,.02,.006,ax); sil(mal(et,.5),0,0,e,R*.36,.024,.002,ax); sil(mal('#dc9d1b',.6),0,0,e,R*.035,.026,.001,ax)
        return f
    grup(pl(.62,'#d24c08',76),(-1.62,.95,1),(-.62,.62,.62),16); grup(pl(.44,'#1f6f63',74),(1.98,1.2,1),None,-20)
    KA=dugum('#c98a4a','#9a5d28','ahsap',4,.6); R=['#d24c08','#f3e3bf','#1f6f63','#b6241f','#29446f','#f2c230','#191513','#e98a9a']
    def kasa():
        for (a,b,w_,d_) in((0,-.21,.66,.02),(0,.21,.66,.02),(-.32,0,.02,.42),(.32,0,.02,.42)): kutu(KA,a,b,.0,w_,d_,.34,.004)
        for i in range(20): kutu(mal(R[i%8],.6),-.28+i*.029,0,.03,.012,.37,.42+.01*(i%3),.001,ry=rd(-6+i*.5))
    grup(kasa,(1.3,.72,1),(.62,.62,.85),-6)
    # tavandan sarkan küreler
    for x,y,z,r in K([(-2.08,1.5,2.35,.15),(2.12,1.7,2.55,.13)],[(-.86,.7,3.45,.1),(.88,.9,3.2,.09)]):
        yumak(mal('#ffe0a8',.4,em=4.5),x,y,z,r); boru(mal('#2a1408',.5),[(x,y,z+r),(x,y,H)],.006); sil(mal('#d9a441',.25,1),x,y,z+r-.02,.03,.05,.004); isik('POINT',x,y-.05,z,20,'#ffcf87',r)
    anahtar(230,'#ffe9c9'); return .3
# ---------------------------------------------------------------- Sekizinci Metre
def dalis():
    lib.CZ=1.85
    q=dict(kalinlik=.028); K1=dugum('#4bb4c4','#d9f1ef','karo',.2,.12,.6,**q); K2=dugum('#4bb4c4','#d9f1ef','karo',.2,.12,.6,rot=(pi/2,0,0),**q); K3=dugum('#4bb4c4','#d9f1ef','karo',.2,.12,.6,rot=(0,pi/2,0),**q)
    oda(K2,K1,yan=K3,tavan=mal('#eaf6f3',.6)); site('dalis',3.6,cer=mal('#f4fbf8',.3),z=.84,zd=.92,gd=1.66)
    # tavan ışıklığı
    kutu(mal('#ffffff',.5,em=2.2),0,1.35,H-.012,W*.62,.5,.02,0)
    bm=bmesh.new(); bmesh.ops.create_grid(bm,x_segments=260,y_segments=140,size=.5); bmesh.ops.scale(bm,vec=(W-.004,D-.004,1),verts=bm.verts)
    for v in bm.verts: v.co.z=.013*noise.noise(Vector((v.co.x*2.4,v.co.y*3.4,0)))+.007*noise.noise(Vector((v.co.x*7,v.co.y*8,3)))
    su=bmob(bm,mal('#9fe6ea',.02,gec=1,ior=1.33),(0,D/2,.38)); su.visible_shadow=False
    def simit(): halka(mal('#ef5a1c',.4,kat=.4),0,0,0,.36,.115,(rd(6),rd(-5),.5),mal('#fbf6ec',.4,kat=.4))
    grup(simit,(-1.62,.95,1,.46),(-.62,.7,.72,.44))
    KR=mal('#e9ecec',.12,1)
    def merdiven():
        for s in(-.2,.2): boru(KR,[(0,s,0),(0,s,1.25),(.07,s,1.5),(.25,s,1.56),(.6,s,1.5)],.022,'BEZ')
        for z in(.5,.78,1.06): boru(KR,[(0,-.2,z),(0,.2,z)],.02)
    grup(merdiven,(1.95,1.4,1),None)
    def tup():
        r=(rd(-6),rd(-9),0); donel(mal('#f2b91d',.3,kat=.8),0,0,0,[(0,0),(.12,0),(.135,.03),(.135,.72),(.11,.82),(.05,.87),(.04,.9),(0,.9)],r); sil(mal('#1a1d1f',.4),0,0,0,.142,.1,.01,r); sil(KR,-.14,.09,.87,.035,.1); boru(mal('#15181a',.5),[(-.15,.05,.93),(-.35,-.15,1.0),(-.49,-.25,.7),(-.45,-.3,.45),(-.61,-.35,.4)],.016,'BEZ')
    grup(tup,(1.35,.75,1),(.72,.6,.82))
    for a,b,r,c in K([(-.55,.6,.1,0),(-.28,.75,.1,1),(0,.86,.1,0),(.28,.9,.1,1)],[(-.1,.5,.07,0),(.08,.6,.07,1),(.27,.64,.07,0)]): yumak(mal(['#fbf6ec','#ef5a1c'][c],.35,kat=.5),a,b,.4,r)
    anahtar(260,'#fffbe9'); isik('AREA',0,1.2,H-.15,45,'#dff9ff',W*.6,1.0,hedef=(0,1.3,0)); return .25
# ---------------------------------------------------------------- Yamaç
def maket():
    lib.CZ=2.05
    M=mal('#1f43d6',.75,kabart=.1,olcek=90,oyna=.05); oda(M,mal('#1b3cc4',.35,kat=.25,oyna=.05),pervaz=mal('#f2f1ec',.5)); s=site('maket',cer=mal('#f2f1ec',.4))
    B=mal('#f2f1ec',.7); KN=dugum('#d9b98a','#c39a63','ahsap',3,.6)
    for y in(.35,.95,1.55,2.15): kutu(B,0,y,H-.2,W,.07,.2,.004)
    for i in(-1,1): boru(mal('#f2f1ec',.4),[(i*s[1]*.4,D-.03,s[2]+s[3]),(i*s[1]*.4,D-.03,H)],.006)
    with bpy.data.libraries.load('/root/oda/ev.blend') as (a,b): b.objects=a.objects
    e=.047
    def ev():
        kok=bpy.data.objects.new('kok',None); bpy.context.scene.collection.objects.link(kok); kok.scale=(e,)*3; kok.rotation_euler=(0,0,rd(24)); kok.location=(-.2,-.33,.62+1.9*e)
        for o in b.objects:
            if o and o.type in('MESH','CURVE'): bpy.context.scene.collection.objects.link(o); o.parent=kok
        kutu(B,.08,-.03,0,1.2,1.05,.6,.01); kutu(KN,.08,-.03,.6,1.27,1.12,.022,.004)
    grup(ev,(-1.72,1.02,1),(-.55,.68,.62))
    KG=mal('#f7f5ee',.8)
    def rulo():
        sil(mal('#e4502b',.45,kat=.3),0,0,0,.2,.52,.01)
        for i,(a,c,h) in enumerate(((-.08,-.03,1.02),(.06,.05,1.16),(.02,-.08,.92),(-.06,.08,1.1))): donel(KG if i!=2 else mal('#7fa0ff',.8),a,c,.02,[(.045,0),(.05,0),(.05,h),(.045,h),(.045,0)],(rd(-4+3*i),rd(-6+5*i),0))
    grup(rulo,(2.0,1.35,1),(.8,.75,.7))
    def yukselti():
        for k in range(5):
            bm=bmesh.new(); n=90; R=.62-.105*k; al=[];us=[]
            for i in range(n):
                a=2*pi*i/n; r=R*(1+.22*noise.noise(Vector((cos(a)*1.3,sin(a)*1.3,k*.35)))); p=(.03*k+r*cos(a),r*.62*sin(a)); al.append(bm.verts.new((*p,k*.05))); us.append(bm.verts.new((*p,k*.05+.05)))
            bm.faces.new(us); bm.faces.new(al[::-1]); [bm.faces.new((al[i],al[(i+1)%n],us[(i+1)%n],us[i])) for i in range(n)]; bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bmob(bm,B if k%2==0 else KN,pah=.003,yum=False)
        donel(mal('#e4502b',.4),.12,0,.25,[(0,0),(.012,.0),(.012,.26),(.05,.3),(.05,.36),(0,.39)])
    grup(yukselti,(1.02,.8,1),(.42,.4,.5))
    anahtar(270,'#fff6e8'); return .35
# ---------------------------------------------------------------- Gece Patisi
def kedi(m,g,uyku=False):
    bm=bmesh.new()
    def to(r,c,s=(1,1,1),e=(0,0,0)):
        b=bmesh.new(); bmesh.ops.create_icosphere(b,subdivisions=4,radius=r); R=Euler(e).to_matrix()
        for v in b.verts: v.co=R@Vector((v.co.x*s[0],v.co.y*s[1],v.co.z*s[2]))+Vector(c)
        me=bpy.data.meshes.new('q'); b.to_mesh(me); b.free(); bm.from_mesh(me)
    def bas(x,y,z,o=1):
        to(.118*o,(x,y,z),(1.08,.98,.9)); to(.052*o,(x,y-.1*o,z-.03*o),(1.1,.8,.72)); to(.075*o,(x,y-.05*o,z-.02*o),(1.35,1,.8))
        for s in(-1,1):
            for i in range(11): t=i/10; to((.058*(1-t)+.006)*o,(x+s*(.074+.026*t)*o,y+.012*o,z+(.055+.125*t)*o),(1,.45,1))
    if not uyku:
        to(.185,(0,.1,.17),(1,1.05,.95)); to(.15,(0,.05,.33),(.92,.95,1.35)); to(.115,(0,-.0,.5),(.95,.95,1.4)); to(.075,(0,-.03,.64),(1,1,1.2)); bas(0,-.06,.78)
        for s in(-1,1):
            to(.105,(s*.12,.02,.11),(.75,1.45,1.05)); to(.05,(s*.13,-.13,.035),(.9,1.5,.7))
            for i in range(12): t=i/11; to(.046-.008*t,(s*(.075-.02*t),-.075-.075*t,.42-.38*t))
            to(.043,(s*.055,-.185,.03),(1,1.35,.75))
        for i in range(34): t=i/33; a=-1.2+t*3.3; to(.036-.012*t,(.29*cos(a)+.0,.08+.24*sin(a)*-1*(1 if t>.35 else .9),.035))
    else:
        for i in range(30): t=i/29; a=.5+t*4.3; to(.15-.03*abs(t-.45)*2,(.22*cos(a),.17*sin(a),.15),(1,1,.85))
        bas(.16,-.17,.19,.95)
        for i in range(24): t=i/23; a=4.4+t*1.9; to(.04-.014*t,(.33*cos(a),.29*sin(a),.06))
    o=bmob(bm,m); r=o.modifiers.new('r','REMESH'); r.mode='VOXEL'; r.voxel_size=.0085; r.use_smooth_shade=True; s=o.modifiers.new('s','SMOOTH'); s.factor=.6; s.iterations=12
    if g and not uyku:
        for s in(-1,1): yumak(g,s*.048,-.163,.795,.0215,1.1,.5,.95); 
def pati():
    lib.CZ=1.5
    M=mal('#2a3b63',.7,kabart=.12,olcek=90,oyna=.12); oda(M,mal('#101726',.14,kat=.5),pervaz=mal('#c9dcff',.4),tavan=mal('#151d30',.8)); site('pati',cer=mal('#a9c4ff',.5,em=.35),em=2.4)
    G=mal('#ffcf52',.2,em=5); S=mal('#07080b',.45,kat=.3,sheen=.3)
    def ay(): yumak(mal('#dfeaff',.9,em=1.25,oyna=.45),0,0,.5,.5,pur=.012); isik('POINT',0,-.62,.7,42,'#a9c4ff',.4)
    grup(ay,(1.86,1.6,1),(.62,1.3,.72))
    grup(lambda:kedi(S,G),(1.42,.72,1.15),(.62,.5,.82),-12)
    def yatak():
        MA=mal('#a9c4ff',.95,sheen=.6,kabart=.5,olcek=34); halka(MA,0,0,.13,.42,.13); sil(mal('#dfe9ff',.95,kabart=.5,olcek=30),0,0,.0,.43,.1,.04); k=len(bpy.data.objects); kedi(mal('#c98a52',.85,oyna=.3,sheen=.5,kabart=.4,olcek=50),None,True); bpy.context.scene.collection.objects[-1].location=(0,0,.07)
    grup(yatak,(-1.6,.95,1),(-.6,.62,.75),10)
    for x,y in K([(-.7,.55),(-.22,.72)],[]): donel(mal('#cfe0ff',.3,kat=.5),x,y,0,[(0,.02),(.13,.02),(.15,.1),(.165,.1),(.185,0),(0,0)])
    yumak(mal('#e4502b',.6),K(.36,.08),K(.55,.42),.08,.08)
    # açık kapıdan düşen sıcak ışık
    isik('SPOT',K(2.35,1.05),-2.2,1.2,K(170,60),'#ffb36b',.05,hedef=(K(-1.7,-.6),1.4,.1),aci=26,yumusak=.15)
    isik('SPOT',-2.6,-3,4.4,900,'#b9ceff',.3,hedef=(-.6,1.8,1.1),aci=54); isik('AREA',0,-1.6,3.9,130,'#8fabee',3.6,1.2,hedef=(0,1.8,1.4)); return .6
# ---------------------------------------------------------------- Son Işık
def dagevi():
    lib.CZ=1.7
    M=mal('#1b2f5c',.9,oyna=.12); oda(M,mal('#dfe8f7',.9),tavan=mal('#0c1630',.95)); AH=dugum('#8a5a30','#54301a','ahsap',2.5,.55)
    s=site('dagevi',K(3.6,0),z=.9,zd=1.0,gd=1.62,cer=None,kal=.1)
    # pencere kasası: site pencereden görünen manzara
    x,g,z,h,y=s; p=.09
    for a,b,c,d in((x,z-p,g+2*p,p),(x,z+h,g+2*p,p),(x-g/2-p/2,z,p,h),(x+g/2+p/2,z,p,h)): kutu(AH,a,D-.09,b,c,.18,d,.008)
    kutu(AH,x,D-.16,z-p-.05,g+.4,.34,.06,.01)
    KAR=mal('#f1f6ff',.8,sss=.3,kabart=.18,olcek=170)
    bm=bmesh.new(); bmesh.ops.create_grid(bm,x_segments=160,y_segments=20,size=.5); 
    for v in bm.verts: X=v.co.x*(g+.36); Y=v.co.y*.2; q=max(0,1-(2*abs(v.co.y))**3)*max(0,1-(2*abs(v.co.x))**14); v.co=Vector((X,Y,q*(.055+.03*noise.noise(Vector((X*2.2,Y*3,1))))))
    bmob(bm,KAR,(x,D-.24,z-p+.01))
    def yer(x,y): return .16+.15*noise.noise(Vector((x*.8,y*.9,2)))+.03*noise.noise(Vector((x*3,y*3,5)))+K(.2,.32)*max(0,abs(x)-K(1.2,.45))**1.3
    bm=bmesh.new(); bmesh.ops.create_grid(bm,x_segments=300,y_segments=170,size=.5); bmesh.ops.scale(bm,vec=(W+.02,D+.02,1),verts=bm.verts)
    for v in bm.verts: v.co.z=yer(v.co.x,v.co.y+D/2)
    on=[e for e in bm.edges if all(v.co.y<-D/2-.005 for v in e.verts)]; r=bmesh.ops.extrude_edge_only(bm,edges=on); [setattr(v.co,'z',-.05) for v in r['geom'] if isinstance(v,bmesh.types.BMVert)]
    bmob(bm,KAR,(0,D/2,0))
    IG=mal('#1f4a38',.75,kabart=.5,olcek=60,oyna=.3); GO=mal('#4a2e1b',.9,kabart=.5,olcek=30)
    def cam(h,sd):
        def f():
            rr=random.Random(sd); donel(GO,0,0,-.1,[(0,0),(.05*h,0),(.012*h,h),(0,h)],seg=16); yb=bmesh.new(); kb=bmesh.new(); L=26
            for l in range(L):
                t=l/(L-1); zz=(.13+.85*t)*h; uz=(.33*(1-t)**.85+.03)*h; n=int(13-7*t)
                for i in range(n):
                    a=2*pi*(i+rr.random()*.7)/n+l*2.4; e=rd(26-34*t+rr.uniform(-6,6)); u=uz*rr.uniform(.82,1.1)
                    for bb,gen,kal_,yuk,o in((yb,.2,.11,0,1),(kb,.17,.075,.028*h*(1-t*.5),.93)):
                        R=6; O=6; hal=[]
                        for q in range(R+1):
                            w=q/R; sar=-u*(sin(e)*w+.25*w*w); rad=(sin(pi*min(1,.18+w*.82))**.8)*u*gen*(1+.35*sin(q*2.2+i)); d=u*o*w; c=(cos(a)*d*cos(e*.6),sin(a)*d*cos(e*.6),zz+sar+yuk*(1-w*.5)); hal.append([bb.verts.new((c[0]-sin(a)*rad*cos(2*pi*k/O),c[1]+cos(a)*rad*cos(2*pi*k/O),c[2]+rad*(kal_/gen)*sin(2*pi*k/O))) for k in range(O)])
                        for p_,q_ in zip(hal,hal[1:]):
                            for k in range(O): bb.faces.new((p_[k],p_[(k+1)%O],q_[(k+1)%O],q_[k]))
            bmob(yb,IG); bmob(kb,KAR)
        return f
    for x,y,h,sd in K([(-2.12,1.15,1.9,1),(-1.62,.62,.95,2),(2.18,1.5,1.55,3)],[(-.86,.75,1.25,1),(.95,1.1,.95,3)]): grup(cam(h,sd),(x,y,1,yer(x,y)),(x,y,1,yer(x,y)))
    FE=mal('#1b1512',.4,1)
    def fener():
        kutu(FE,0,0,0,.27,.27,.035,.006); kutu(FE,0,0,.4,.29,.29,.03,.006); donel(FE,0,0,.43,[(.19,0),(.05,.13),(0,.13)],(0,0,pi/4),4)
        for a in(-1,1):
            for b in(-1,1): kutu(FE,a*.12,b*.12,.03,.018,.018,.38,.002)
        donel(mal('#ffd27a',.5,em=9),0,0,.05,[(0,0),(.04,0),(.055,.08),(.03,.17),(0,.24)]); halka(FE,0,0,.63,.07,.009,(pi/2,0,0)); isik('POINT',0,-.02,.2,50,'#ff9d45',.06)
    fx,fy=K((1.45,.72),(.55,.55)); grup(fener,(fx,fy,1,yer(fx,fy)-.02),(fx,fy,.85,yer(fx,fy)-.02))
    TA=dugum('#b5713a','#7a431d','ahsap',4,.5)
    def kizak():
        for b in(-.13,.13): boru(mal('#c33a22',.35,kat=.5),[(.42,b,0),(-.35,b,0),(-.52,b,.07),(-.56,b,.2),(-.46,b,.25)],.016,'BEZ')
        for b in(-.1,-.034,.034,.1): kutu(TA,-.02,b,.13,.84,.055,.02,.005)
        for a in(-.28,.25): kutu(TA,a,0,0,.03,.3,.13,.004)
    kx,ky=K((.1,.6),(-.05,.45)); grup(kizak,(kx,ky,1,yer(kx,ky)+.02),(kx,ky,.62,yer(kx,ky)+.03),8)
    # içeriden vuran sıcak ışık, sağda
    isik('AREA',A-.1,.5,1.7,26,'#ffab5c',.7,1.0,hedef=(0,1.2,.3))
    isik('SPOT',2.6,-3,4.6,900,'#b4ccff',.35,hedef=(-.7,1.8,.6),aci=56); isik('AREA',0,-1.6,3.9,110,'#86a4e6',3.6,1.2,hedef=(0,1.8,1)); return .45
# ---------------------------------------------------------------- Karşı Köşe Optik
def optik():
    lib.CZ=2.3
    M=mal('#ebe8df',.85,kabart=.12,olcek=90,oyna=.03); oda(M,dugum('#e9e4d8','#151515','dama',2.05,.22,.35),pervaz=mal('#151515',.4)); s=site('optik',cer=mal('#151515',.4),em=1.25,z=.7)
    x,g,z,h,y=s; KY=mal('#151515',.4)
    # ışıklı levha: iki siyah direk
    for i in(-1,1): kutu(KY,i*(g/2+.055),D-.06,0,.05,.05,z+h+.04,.004)
    sil(mal('#fffaf0',.5,em=2.4),0,1.0,H-.05,K(.62,.45),.05,.01); halka(KY,0,1.0,H-.05,K(.64,.47),.022)
    KB=mal('#7c2e12',.12,kat=1,oyna=.5)
    def gozluk():
        kok=bpy.data.objects.new('g',None); bpy.context.scene.collection.objects.link(kok); L=[]
        for s in(-1,1): L.append(halka(KB,s*.5,0,0,.4,.055)); c=sil(mal('#ffffff',.0,gec=1,ior=1.12),s*.5,0,-.01,.37,.02,.004); c.visible_shadow=False; L.append(c)
        L.append(boru(KB,[(-.14,.12,0),(-.07,.2,.02),(.07,.2,.02),(.14,.12,0)],.045,'BEZ'))
        for s in(-1,1): L.append(boru(KB,[(s*.88,.14,0),(s*.97,.16,-.05),(s*.96,.12,-.6),(s*.94,-.12,-.95)],.036,'BEZ'))
        for o in L: o.parent=kok
        kok.rotation_euler=(rd(78),0,0); kok.location=(0,0,.46)
    grup(gozluk,(-1.32,.5,.92),(-.4,.42,.6),14)
    def E(b,m,tip='E'):
        def f():
            d=b*.36; P=[(-.4,0,.2,1)]; P+={'E':[(.1,0,.8,.2),(.1,.4,.8,.2),(.1,.8,.8,.2)],'L':[(.1,0,.8,.2)],'F':[(.1,.42,.7,.2),(.1,.8,.8,.2)],'H':[(.4,0,.2,1),(0,.4,.8,.2)]}[tip]
            for a,zz,w,h in P: kutu(m,(a if w<.3 else (.05 if w>.75 else 0))*b,0,zz*b,w*b,d,h*b,.004)
        return f
    grup(E(.78,KY,'E'),(2.02,1.45,1),None,-14); grup(E(.5,mal('#e2342c',.35,kat=.3),'F'),(1.42,.85,1),(.72,.75,.9),10); grup(E(.36,mal('#0f8f5f',.35,kat=.3),'H'),(2.05,.72,1),(.42,.42,.62),-24); grup(E(.26,KY,'L'),(.92,.55,1),(.92,.42,.8),20)
    anahtar(210,'#fff4e2',dolgu=120); return .1
# ---------------------------------------------------------------- Çark Atölye
def seramik():
    lib.CZ=1.9
    M=mal('#f0b796',.8,kabart=.14,olcek=80,oyna=.05); oda(M,mal('#dfd7cc',.55,kabart=.2,olcek=50,oyna=.1),pervaz=mal('#1d1033',.5)); s=site('seramik',3.5,cer=mal('#1d1033',.45),z=.8)
    KB,SE,SU,MU,TE=mal('#1f33c9',.08,kat=1,oyna=.25),mal('#8fb69c',.12,kat=1,oyna=.2),mal('#f4efe4',.15,kat=1),mal('#5b1f52',.1,kat=1,oyna=.2),mal('#b9653c',.85,kabart=.25,olcek=90,oyna=.1); CA=mal('#a9613f',.3,kabart=.3,olcek=20,oyna=.12)
    def kap(m,x,y,z,L,ol):
        d=pr(L); ic=[(max(.0,r-.03),zz) for r,zz in d[::-1] if zz>.05]; donel(m,x,y,z,[(0,0)]+d+ic+[(0,.05)],ol=ol)
    VA=[(.2,0),(.34,.12),(.44,.36),(.4,.62),(.2,.84),(.13,.95),(.17,1.08),(.27,1.16)]; SR=[(.24,0),(.33,.1),(.38,.34),(.3,.6),(.2,.74),(.21,.86),(.25,.92)]; KA=[(.16,0),(.2,.04),(.42,.2),(.55,.4),(.58,.46)]; SI=[(.2,0),(.26,.06),(.27,.4),(.24,.62),(.1,.74),(.08,.98),(.11,1.02)]
    # yan duvarlarda raflar
    RA=dugum('#c98a4a','#8f5a2c','ahsap',3,.55,rot=1); rnd=random.Random(3)
    for sd in(-1,1):
        for z in K((1.5,2.2,2.85),(2.0,2.65,3.25)):
            kutu(RA,sd*(A-.13),1.35,z,.26,2.2,.035,.005)
            for y in(.45,.95,1.45,1.95): kap(rnd.choice([KB,SE,SU,MU,TE,TE,SU]),sd*(A-.14),y+rnd.uniform(-.06,.06),z+.035,rnd.choice([VA,SR,SI,KA]),rnd.uniform(.26,.36)*K(1,.85) if 1 else 0)
    def cark():
        kutu(mal('#e9e4da',.5),0,0,0,.98,.82,.34,.05); kutu(mal('#1d1033',.5),0,0,.34,.9,.74,.05,.03); sil(mal('#c9c9c6',.25,1),0,0,.36,.06,.14); sil(mal('#d6d5d0',.3,1),0,0,.47,.34,.03); kap(CA,0,0,.5,VA,.72)
    grup(cark,(-1.6,.95,1),(-.62,.62,.62))
    def kaplar(): kap(KB,0,0,0,VA,.98); kap(SE,.46,-.5,0,SR,.7); kap(SU,-.42,-.55,0,SI,.62); kap(MU,-.95,-.68,0,KA,.4)
    grup(kaplar,(1.62,1.38,1),(.68,.95,.58))
    for x,y,r,q in K([(-.72,.62,.17,2),(-.4,.5,.1,5)],[(-.05,.4,.09,2)]): yumak(CA,x,y,r*.7,r,1.1,1,.78,.12,seed=q)
    anahtar(270,'#fff0dc'); return .3
# ---------------------------------------------------------------- Mat Garaj
def kaplama():
    lib.CZ=1.65
    M=mal('#e3a78c',.7,kabart=.1,olcek=90,oyna=.04); oda(M,mal('#c9beb0',.12,kat=.7,oyna=.06),pervaz=mal('#a63a21',.4),tavan=mal('#8d3220',.8))
    # arkada sarmal kepenk
    KP=mal('#dca188',.42,.0,kat=.2)
    for i in range(int((H-.12)/.085)): donel(KP,-A+.02,D-.012,.14+i*.085,[(.0,0),(.045,0),(.045,W-.04),(0,W-.04)],(0,pi/2,0),16)
    site('kaplama',3.7,cer=mal('#a63a21',.4),kal=.09)
    # altıgen tavan ışıkları
    IS=mal('#ffffff',.5,em=7); r=.42
    for i in range(-4,5):
        for j in range(0,5):
            cx=i*r*1.5; cy=.35+j*r*3**.5+(i%2)*r*3**.5/2
            if abs(cx)>A-.1 or cy>D: continue
            P=[(min(A,max(-A,cx+r*cos(pi/3*k))),min(D,max(.02,cy+r*sin(pi/3*k))),H-.03) for k in range(7)]
            for a,b in zip(P,P[1:]):
                if (Vector(a)-Vector(b)).length>.05: o=boru(IS,[a,b],.011); o.visible_diffuse=False
    isik('AREA',0,1.1,H-.08,70,'#fff6ea',W*.8,1.6,hedef=(0,1.1,0))
    R=['#a83820','#184a36','#c9ad79','#8fb9cc','#3b3c40','#eda80e','#6b6a2a','#d99b95']
    def rulolar():
        for i,(a,b,h) in enumerate(((-.4,.2,1.12),(-.1,.36,1.34),(.23,.25,1.06),(-.25,-.17,.84),(.1,-.15,.96),(.39,-.25,.74))):
            m=mal(R[i],.3 if i%2 else .6,kat=.5 if i%2 else 0); donel(m,a,b,0,[(.07,.0),(.145,0),(.145,h),(.07,h),(.07,0)]); donel(mal('#d9c7a6',.8),a,b,.0,[(.055,0),(.07,0),(.07,h+.03),(.055,h+.03),(.055,0)])
    grup(rulolar,(1.86,1.3,1),(.68,.78,.72))
    def acik():
        donel(mal(R[5],.28,kat=.6),0,0,.13,[(.05,-.42),(.125,-.42),(.125,.42),(.05,.42),(.05,-.42)],(pi/2,0,0)); bm=bmesh.new(); n=40; Q=[]
        for i in range(n+1): t=i/n; x=-.02-t*.86; z=.006+(.12*max(0,(t-.8)/.2)**2); Q.append((bm.verts.new((x,-.42,z)),bm.verts.new((x,.42,z))))
        for a,b in zip(Q,Q[1:]): bm.faces.new((a[0],b[0],b[1],a[1]))
        bmob(bm,mal(R[5],.28,kat=.6))
    grup(acik,(.75,.55,.9),None,8)
    def lastikler():
        def lastik(x,y,z,rot):
            LA=mal('#17181a',.7,kabart=.4,olcek=30); KR=mal('#e8e6e1',.16,1); r=[(.22,-.1),(.3,-.115),(.36,-.105),(.385,-.08)]+[(.392 if k%2 else .375,-.08+.16*k/8) for k in range(9)]+[(.385,.08),(.36,.105),(.3,.115),(.22,.1)]
            donel(LA,x,y,z,r,rot); donel(mal('#f4efe4',.6),x,y,z,[(.3,-.117),(.345,-.112),(.345,.112),(.3,.117)],rot); donel(KR,x,y,z,[(0,.085),(.05,.09),(.07,.06),(.12,.05),(.18,.06),(.2,.09),(.235,.105),(.235,-.1),(0,-.1)],rot)
        for k in range(3): lastik(.03*(k%2),0,.116+.232*k,(0,0,k))
        lastik(.62,-.42,.39,(rd(82),0,rd(20)))
    grup(lastikler,(-1.85,1.25,1),(-.72,.78,.6))
    def yelpaze():
        for i,c in enumerate(R): o=kutu(mal(c,.4,kat=.3),0,0,0,.13,.62,.006,.002); a=rd(38-11*i); o.rotation_euler=(0,0,a); o.location=(-.3*sin(a),.3*cos(a),.01+.007*i)
    grup(yelpaze,(-.45,.3,1),(.05,.2,.6))
    anahtar(230,'#fff0dc',dolgu=90); return .2
# ---------------------------------------------------------------- Boş dükkân
def bos():
    lib.CZ=1.9
    M=mal('#cfc6b8',.9,kabart=.5,olcek=14,oyna=.12); oda(M,mal('#a89c8b',.85,kabart=.3,olcek=20,oyna=.15)); K1=dugum('#c79a62','#93683a','ahsap',3,.6)
    def merdiven():
        for s in(-1,1):
            for x in(-.24,.24): boru(K1,[(x*1.15,s*.42,0),(x,s*.03,1.75)],.024)
        for i in range(5): t=(i+.7)/5.6; kutu(K1,0,-(.42-.39*t),1.75*t,.5,.09,.025,.004)
        kutu(K1,0,0,1.74,.56,.2,.03,.005)
    grup(merdiven,(-1.55,1.35,1),(-.45,1.3,.95),-28)
    def kova(c):
        def f(): donel(mal('#c9cac8',.3,1),0,0,0,[(0,0),(.15,0),(.17,.33),(.175,.34),(.165,.34),(.15,.27),(0,.27)]); sil(mal(c,.12,kat=1),0,0,.262,.155,.012,.002); boru(mal('#8d8f8e',.3,1),[(-.172,0,.3),(-.12,-.14,.17),(0,-.19,.12),(.12,-.14,.17),(.172,0,.3)],.005,'BEZ')
        return f
    grup(kova('#7a1626'),(-.55,.75,1),(.1,.6,.8)); grup(kova('#1f43d6'),(-.12,.95,1),(.5,.8,.8)); grup(kova('#dc9d1b'),(1.7,.8,1),(.75,.5,.8))
    def tezgah(): kutu(K1,0,0,.72,1.3,.5,.035,.005); [boru(K1,[(a,b*1.4,0),(a*.92,b*.5,.72)],.026) for a in(-.5,.5) for b in(-.2,.2)]; donel(mal('#f7f3ea',.85),.1,0,.8,[(.045,-.5),(.05,-.5),(.05,.5),(.045,.5)],(0,pi/2,.1)); kutu(mal('#f7f3ea',.85),-.2,-.02,.757,.6,.4,.003,0,.1)
    grup(tezgah,(1.35,1.6,1),(.45,1.75,.8),6)
    x,y,z=K((0,1.2,2.35),(0,1.2,2.95)); boru(mal('#1b1512',.5),[(x,y,H),(x,y,z+.12)],.006); sil(mal('#d9a441',.3,1),x,y,z+.08,.025,.07,.004); yumak(mal('#ffdf9e',.3,em=9),x,y,z,.075,1,1,1.15); isik('POINT',x,y,z,70,'#ffca85',.08)
    anahtar(150,'#fff0dc',dolgu=80); return .2

# ---------------------------------------------------------------- Tek Dal
def tekdal():
    lib.CZ=1.7
    M=mal('#0c6b3b',.8,kabart=.12,olcek=90,oyna=.08); oda(M,dugum('#f4efe2','#dcd5c4','karo',.42,.25,.3,kalinlik=.012),pervaz=mal('#f4efe2',.5),tavan=mal('#0a5530',.8)); site('tekdal',cer=mal('#f4efe2',.4),z=.7)
    CI=mal('#aeb4b4',.34,1,kabart=.12,olcek=24,oyna=.2); SP=mal('#5d8b3f',.6); YP=mal('#3f7a3b',.6,oyna=.3)
    def kova(o=1): donel(CI,0,0,0,[(0,0),(.17*o,0),(.23*o,.46*o),(.245*o,.465*o),(.245*o,.48*o),(.222*o,.475*o),(.165*o,.03),(0,.03)]); halka(CI,0,0,.33*o,.212*o,.006)
    def sap(r,n,h,sd,cicek,yay=.24):
        q=random.Random(sd)
        for i in range(n):
            a=i*2.4; u=sqrt_(i/n); x,y=cos(a)*u*r,sin(a)*u*r; X,Y=x+cos(a)*u*yay,y+sin(a)*u*yay; Z=h*(1.04-.2*u)+q.uniform(-.05,.05); boru(SP,[(x*.5,y*.5,.15),((x+X)/2*.92,(y+Y)/2*.92,Z*.6),(X,Y,Z)],.0085,'BEZ'); cicek((X,Y,Z),(cos(a)*u*.65,sin(a)*u*.65,1),q)
            if i%2==0:
                bm=bmesh.new(); L=.3; v=[]; 
                for k in range(9): t=k/8; w=.035*sin(pi*min(1,t*.92+.06)); c=Vector((x*.8+cos(a+.8)*t*.16,y*.8+sin(a+.8)*t*.16,h*.42+L*t-.1*t*t)); s_=Vector((-sin(a+.8),cos(a+.8),0))*w; v.append((bm.verts.new(c-s_),bm.verts.new(c+s_)))
                for p,z in zip(v,v[1:]): bm.faces.new((p[0],p[1],z[1],z[0]))
                bmob(bm,YP)
    from math import sqrt as sqrt_
    def yon(d): return Vector(d).normalized().to_track_quat('Z','Y').to_euler()
    def lale(c):
        m=mal(c,.45,sss=.3,oyna=.1)
        def f(p,d,q): 
            e=yon(d); 
            for k in range(6):
                bm=bmesh.new(); G=[]; a0=k*pi/3; r0=.052 if k%2 else .046
                for i in range(9):
                    t=i/8; rr=r0*(sin(pi*(.12+.7*t))**.7); w=.62*sin(pi*min(1,.18+.8*t))**.8; G.append([bm.verts.new((rr*cos(a0+w*u),rr*sin(a0+w*u),.15*t)) for u in(-1,-.5,0,.5,1)])
                for a,b in zip(G,G[1:]): [bm.faces.new((a[i],a[i+1],b[i+1],b[i])) for i in range(4)]
                bmob(bm,m,p,e)
        return f
    def papatya(yp,go,R=.085,n=17):
        m=mal(yp,.55,sss=.2); g=mal(go,.8,kabart=.6,olcek=160)
        def f(p,d,q):
            e=yon(d); bm=bmesh.new()
            for k in range(n):
                a=2*pi*k/n; c,s_=cos(a),sin(a); v=[(R*.2,-.006,0),(R*.6,-R*.13,.006),(R*.95,-R*.09,.0),(R*1.03,0,-.003),(R*.95,R*.09,0),(R*.6,R*.13,.006),(R*.2,.006,0)]; bm.faces.new([bm.verts.new((x*c-y*s_,x*s_+y*c,z+.004*(k%2))) for x,y,z in v])
            bmob(bm,m,p,e); o=yumak(g,*p,R*.27,1,1,.55); o.rotation_euler=e
        return f
    def sakayik(c):
        m=mal(c,.5,sss=.35,oyna=.14)
        def f(p,d,q):
            e=yon(d); bm=bmesh.new()
            for L,(n,R,eg) in enumerate(((5,.02,.1),(7,.045,.35),(9,.07,.7),(11,.092,1.05),(11,.105,1.45))):
                for k in range(n):
                    a0=2*pi*(k+.5*(L%2))/n+q.random()*.3; G=[]
                    for i in range(5):
                        t=i/4; rr=R*(.35+.65*sin(t*pi*.5))*(1+.0*t); z=.10*(t**1.1)*cos(eg*.75)+.0; rr+=.05*t*sin(eg); G.append([bm.verts.new(((rr-.006*abs(u))*cos(a0+u*.42*(.4+t*.75)),(rr-.006*abs(u))*sin(a0+u*.42*(.4+t*.75)),z+.006*sin(u*9+k)*t)) for u in(-1,-.5,0,.5,1)])
                    for a,b in zip(G,G[1:]): [bm.faces.new((a[i],a[i+1],b[i+1],b[i])) for i in range(4)]
            bmob(bm,m,p,e)
        return f
    def k1(): kova(1); sap(.15,15,.86,1,sakayik('#e8769a'))
    def k2(): kova(.9); sap(.13,19,.82,2,lale('#f2b91d'),.2)
    def k3(): kova(.8); sap(.12,17,.7,3,papatya('#fdfbf2','#f2b91d'),.22)
    def k4(): kova(1.1); sap(.17,17,1.05,4,lale('#c8233c'),.26)
    def k5(): kova(.75); sap(.11,13,.62,5,papatya('#f2c21d','#6b2a14',.09,13),.2)
    grup(k4,(-1.95,1.35,1),(-.72,1.0,.74)); grup(k3,(-1.42,.72,1),(-.36,.5,.66)); grup(k1,(1.72,1.05,1.05),(.62,.72,.76)); grup(k2,(2.14,1.62,1),None); grup(k5,(1.02,.62,1),(.16,.62,.5)); grup(k2,(-2.12,.62,.9),None)
    # yerde kraft kâğıt rulosu ve ip
    def rulo(): donel(mal('#c79a62',.85,kabart=.2),0,0,.09,[(.02,-.38),(.09,-.38),(.09,.38),(.02,.38)],(pi/2,0,pi/2)); halka(mal('#efe6d2',.9),.62,-.05,.03,.05,.03)
    grup(rulo,(-.25,.55,1),None,-8)
    anahtar(250,'#fff4df'); return .35
# ---------------------------------------------------------------- Tak Tak Usta
def usta():
    lib.CZ=1.95
    M=mal('#e8ac05',.78,kabart=.1,olcek=90,oyna=.05); oda(M,dugum('#c98a4a','#9a5d28','ahsap',2.2,.45,.2),pervaz=mal('#1c1a19',.5),tavan=mal('#f6efdf',.8)); site('usta',cer=mal('#1c1a19',.4))
    CE=mal('#c9cdcf',.22,1,kabart=.05,olcek=30); AH=dugum('#d9a566','#a8713a','ahsap',3,.5); SI=mal('#1c1a19',.45); KI=mal('#d8321f',.32,kat=.5); MV=mal('#2f63d6',.35,kat=.4)
    # yan duvarlarda delikli pano ve takımlar
    for sd in(-1,1):
        kutu(mal('#2f63d6',.6),sd*(A-.02),1.45,1.35,.03,1.9,1.55,.004); x=sd*(A-.06); rr=(0,sd*pi/2,0)
        for i in range(9):
            for j in range(7): sil(SI,sd*(A-.036),.62+i*.205,1.47+j*.215,.012,.004,.001,(0,pi/2,0))
        for i,(y,L) in enumerate(((.75,.5),(.95,.42),(1.12,.34),(1.27,.27))): boru(CE,[(x,y,2.68),(x,y,2.68-L)],.016); halka(CE,x,y,2.72,.035,.014,(0,pi/2,0)); halka(CE,x,y,2.64-L,.035,.014,(0,pi/2,0))
        kutu(AH,x,1.62,1.75,.05,.055,.6,.012); kutu(CE,x,1.62,2.3,.09,.3,.1,.012)
        for i,c in enumerate(('#d8321f','#1c1a19','#3f7d4c')): sil(mal(c,.4,kat=.4),x,1.95+i*.13,1.95,.026,.2); boru(CE,[(x,1.95+i*.13,1.95),(x,1.95+i*.13,1.7)],.008)
        o=halka(mal('#f4efe2',.5),x,1.0,1.75,.1,.028,(0,pi/2,0))
    # dev çekiç
    def cekic():
        L=1.75; sap_=donel(AH,0,0,0,pr([(0,0),(.07,.01),(.075,.2),(.055,.6),(.05,1.2),(.058,L),(0,L)])); b=[]
        b.append(donel(CE,0,0,L-.03,[(0,-.0),(.12,0),(.13,.02),(.13,.12),(.1,.15),(.085,.3),(0,.3)],(0,pi/2,0))); b[-1].location=(.40,0,L-.03); b[-1].rotation_euler=(0,-pi/2,0)
        kutu(CE,0,0,L-.14,.24,.19,.22,.03)
        for s_ in(-1,1): boru(CE,[(-.1,s_*.045,L-.03),(-.3,s_*.055,L+.0),(-.46,s_*.075,L-.1),(-.52,s_*.085,L-.22)],.036,'BEZ')
    k=grup(cekic,(-2.12,1.1,.84),(-.78,.85,.62)); 
    if k: k.rotation_euler=(rd(-12),rd(8),rd(30))
    def kutu_(): # alet çantası
        kutu(KI,0,0,0,.92,.42,.34,.02); kutu(KI,0,0,.35,.94,.44,.05,.012); [kutu(CE,q*.28,-.225,.27,.09,.02,.11,.006) for q in(-1,1)]; boru(SI,[(-.22,0,.4),(-.2,0,.54),(.2,0,.54),(.22,0,.4)],.024,'BEZ'); kutu(mal('#f4efe2',.5),0,-.214,.1,.34,.006,.13,.002)
    grup(kutu_,(1.45,.8,1),(.5,.62,.8),-9)
    def vida():
        n=[]; donel(CE,0,0,.0,[(0,0),(.05,.16),(.06,.18),(.06,1.0),(.17,1.12),(.17,1.16),(0,1.16)]); boru(CE,[((.066-.02*max(0,1-i/20))*cos(i*.5),(.066-.02*max(0,1-i/20))*sin(i*.5),.12+i*.0056) for i in range(140)],.014)
    k=grup(vida,(2.12,1.45,.95,.0),(.92,1.25,.7,.0)); 
    if k: k.rotation_euler=(rd(-14),rd(12),0)
    def somun():
        bm=bmesh.new(); d=[]; 
        for z in(0,.12): d.append(([bm.verts.new((.19*cos(pi/3*i+.3),.19*sin(pi/3*i+.3),z)) for i in range(6)],[bm.verts.new((.095*cos(2*pi*i/24),.095*sin(2*pi*i/24),z)) for i in range(24)]))
        for i in range(6): bm.faces.new((d[0][0][i],d[0][0][(i+1)%6],d[1][0][(i+1)%6],d[1][0][i]))
        for i in range(24): bm.faces.new((d[1][1][i],d[1][1][(i+1)%24],d[0][1][(i+1)%24],d[0][1][i]))
        for q in d: 
            for i in range(6): fs=[q[1][(i*4+j)%24] for j in range(5)]; bm.faces.new([q[0][i]]+fs+[q[0][(i+1)%6]]) if False else None
        me=bmob(bm,CE,(0,0,0)); halka(CE,0,0,.06,.142,.055).scale=(1,1,1.1)
    grup(somun,(.55,.55,1),(.0,.45,.7))
    def metre(): kutu(mal('#f2b705',.35,kat=.4),0,0,0,.3,.17,.27,.05); sil(SI,0,-.087,.135,.08,.006,.002,(pi/2,0,0)); o=kutu(mal('#f7e27a',.5),.6,0,.02,.95,.11,.005,.001); kutu(CE,1.08,0,.005,.012,.12,.05,.002)
    grup(metre,(-.95,.6,1),(-.38,.4,.6),-6)
    # tavanda çıplak ampul
    for x in K((-1.2,1.2),(0,)): boru(SI,[(x,.9,H),(x,.9,H-.2)],.007); sil(SI,x,.9,H-.26,.03,.08); yumak(mal('#ffe9b8',.3,em=6),x,.9,H-.33,.065,1,1,1.2); isik('POINT',x,.9,H-.36,16,'#ffdf9c',.06)
    anahtar(240,'#fff2da'); return .3
# ---------------------------------------------------------------- Köşe Boks
def boks():
    lib.CZ=1.6
    M=mal('#b8201a',.8,kabart=.16,olcek=60,oyna=.08); TU=dugum('#b8281d','#7d150f','karo',.3,.8,rot=(pi/2,0,0),kalinlik=.05,oran=(1,.42)); TY=dugum('#b8281d','#7d150f','karo',.3,.8,rot=(0,pi/2,0),kalinlik=.05,oran=(.42,1))
    oda(TU,dugum('#1b1716','#2a2422','karo',.9,.55,.1,kalinlik=.006),yan=M,tavan=mal('#1b1413',.8)); site('boks',cer=mal('#120d0c',.4),z=.72)
    DE=mal('#17120f',.38,kabart=.28,olcek=70,oyna=.25,kat=.25); BE=mal('#f3efe6',.6,kabart=.15); ZI=mal('#c9cbcc',.2,1); KZ=mal('#d3241b',.3,kat=.6,kabart=.06,olcek=40)
    def torba():
        z0=.62; donel(DE,0,0,z0,pr([(0,0),(.17,.0),(.235,.02),(.25,.07),(.245,.5),(.247,.95),(.242,1.3),(.22,1.36),(.16,1.375),(0,1.375)]))
        for z,h in((.2,.07),(.55,.3),(1.14,.07)): donel(BE,0,0,z0+z,[(.249,0),(.254,.004),(.254,h),(.249,h+.004)])
        for k in range(4):
            a=pi/4+k*pi/2; p,q=Vector((.2*cos(a),.2*sin(a),z0+1.4)),Vector((0,0,z0+1.85))
            for i in range(12): c=p.lerp(q,(i+.5)/12); halka(ZI,*c,.024,.006,(pi/2 if i%2 else 0,.35,a))
        for i in range(24): halka(ZI,0,0,z0+1.88+i*.042,.025,.0065,(pi/2,0,pi/2*(i%2)))
    grup(torba,(-2.08,1.0,.95),(-.86,.8,.84))
    def eldiven(ayna=1):
        bm=bmesh.new()
        def to(r,c,s_=(1,1,1),e=(0,0,0)):
            b=bmesh.new(); bmesh.ops.create_icosphere(b,subdivisions=4,radius=r); R=Euler(e).to_matrix()
            for v in b.verts: v.co=R@Vector((v.co.x*s_[0],v.co.y*s_[1],v.co.z*s_[2]))+Vector(c)
            me=bpy.data.meshes.new('q'); b.to_mesh(me); b.free(); bm.from_mesh(me)
        to(.17,(0,0,.44),(1,.86,1.1)); to(.16,(0,-.05,.55),(.98,.95,.85)); to(.13,(0,.02,.3),(1,.9,1)); to(.075,(ayna*.155,-.06,.4),(.9,1,1.75),(0,ayna*.25,0)); to(.12,(0,.02,.2),(1,.9,1))
        o=bmob(bm,KZ); r=o.modifiers.new('r','REMESH'); r.mode='VOXEL'; r.voxel_size=.012; r.use_smooth_shade=True; q=o.modifiers.new('s','SMOOTH'); q.factor=.6; q.iterations=10
        donel(BE,0,.02,.0,pr([(.115,0),(.125,.02),(.122,.12),(.118,.17),(.1,.18)]))
    # sehpa, eldivenler
    def sehpa(): sil(mal('#120d0c',.35,kat=.4),0,0,.5,.24,.06,.02); [boru(ZI,[(.2*cos(a),.2*sin(a),0),(.13*cos(a),.13*sin(a),.5)],.014) for a in(.5,2.07,3.64,5.21)]; halka(ZI,0,0,.2,.172,.01)
    grup(sehpa,(1.98,.8,.92),(.66,.5,.72))
    k=grup(lambda:eldiven(1),(1.85,.78,.86,.52),(.57,.49,.62,.4)); k.rotation_euler=(rd(0),rd(-9),rd(-12)); k=grup(lambda:eldiven(-1),(2.12,.82,.86,.52),(.76,.52,.62,.4)); k.rotation_euler=(0,rd(9),rd(14))
    # köşe direği ve ipler, sağ duvar boyunca
    if not DIK:
        for y in(.35,2.35): sil(mal('#f3efe6',.4,kat=.4),A-.2,y,0,.055,1.5); yumak(ZI,A-.2,y,1.53,.06)
        for z,c in((.5,'#f3efe6'),(.88,'#f3efe6'),(1.26,'#2247c8')): boru(mal(c,.6),[(A-.2,-.1,z),(A-.2,1.35,z-.02),(A-.2,2.35,z)],.022,'BEZ')
    # kova, ip
    def kova(): donel(ZI,0,0,0,[(0,0),(.13,0),(.17,.28),(.18,.285),(.18,.3),(.165,.295),(.125,.02),(0,.02)]); o=kutu(mal('#f3efe6',.95,kabart=.5,olcek=40),.1,-.12,.18,.2,.03,.26,.012); o.rotation_euler=(rd(-14),0,rd(25))
    grup(kova,(-.85,.62,1),(-.12,.5,.75)); 
    boru(mal('#f2b705',.5),[(.05,.5,.015),(.4,.75,.015),(.75,.5,.03),(.45,.35,.045),(.2,.6,.03),(.55,.7,.015),(.95,.62,.015)] if not DIK else [(.05,.3,.012),(.25,.42,.012),(.42,.28,.02),(.24,.22,.03),(.12,.36,.02)],.012,'BEZ')
    # tel kafesli tavan lambaları
    for x in K((-.9,.9),(0,)): boru(BE,[(x,1.0,H),(x,1.0,H-.25)],.007); donel(mal('#120d0c',.4,kat=.4),x,1.0,H-.47,[(.2,0),(.19,.03),(.06,.18),(.04,.24),(0,.24)]); yumak(mal('#fff0cf',.3,em=7),x,1.0,H-.43,.06); isik('SPOT',x,1.0,H-.44,60,'#ffe9c4',.06,hedef=(x,1.0,0),aci=110,yumusak=.6)
    anahtar(300,'#fff0de'); return .5
# ---------------------------------------------------------------- Virgül
def virgul():
    lib.CZ=2.05
    M=mal('#b9cfa9',.82,kabart=.1,olcek=90,oyna=.04); oda(M,mal('#23382b',.35,kat=.35,oyna=.08),pervaz=mal('#17251c',.5),tavan=mal('#e9f0e1',.8)); site('virgul',cer=mal('#17251c',.4))
    KI=mal('#e0301e',.22,kat=.8); KG=mal('#fbfaf4',.85); YE=mal('#1f4a34',.4,kat=.3); ZI=mal('#c9cbcc',.25,1)
    # dev virgül heykeli
    def dev():
        cu=bpy.data.curves.new('v','CURVE'); cu.dimensions='2D'; cu.fill_mode='BOTH'; cu.extrude=.13; cu.bevel_depth=.035; cu.bevel_resolution=6; sp=cu.splines.new('BEZIER')
        P=[(27,0,12,0,43,0),(54,29,54,12,54,55),(11,84,36,76,8.5,79.6),(4,71,6.4,75.3,18,64),(28,47,27,55,12,48),(0,24,0,38,0,10)]; sp.bezier_points.add(5); f=lambda x,y:((x-27)*.0125,(84-y)*.0125,0)
        for b,(x,y,a1,b1,a2,b2) in zip(sp.bezier_points,P): b.co=f(x,y); b.handle_left=f(a1,b1); b.handle_right=f(a2,b2)
        sp.use_cyclic_u=True; o=bpy.data.objects.new('v',cu); bpy.context.scene.collection.objects.link(o); cu.materials.append(KI); o.rotation_euler=(pi/2,0,0); o.location=(0,0,.03)
    grup(dev,(-2.02,.95,1.0),(-.68,.7,.82),16)
    # kâğıt yığınları
    def yigin(n,sd,b=0):
        q=random.Random(sd)
        for i in range(n): kutu(KG if i%7 else mal(q.choice(['#e0301e','#1f4a34','#f2c230']),.8),q.uniform(-.015,.015),q.uniform(-.015,.015),i*.0165,.44,.31,.0145,.001,q.uniform(-.09,.09))
    grup(lambda:yigin(52,1),(1.32,.95,1),(.42,.62,.8),8); grup(lambda:yigin(30,2),(.72,.62,.92),(.02,.44,.62),-14); 
    # dosya dolabı
    def dolap():
        kutu(YE,0,0,0,.72,.62,1.3,.012)
        for i in range(3):
            a=.36 if i==1 else 0; kutu(mal('#28593f',.4,kat=.3),0,-.32-a,.06+i*.41,.66,.03,.37,.008); kutu(ZI,0,-.345-a,.2+i*.41,.2,.025,.025,.005); kutu(KG,0,-.338-a,.3+i*.41,.16,.004,.07,.001)
            if a:
                for sx in(-1,1): kutu(YE,sx*.31,-.32-a/2,.08+i*.41,.015,a,.24,.002)
                for j in range(9): kutu(mal(['#f2c230','#fbfaf4','#e0301e','#fbfaf4'][j%4],.8),0,-.35-a+.06+j*.036,.1+i*.41,.56,.006,.29+.02*(j%2),.001,0,rd(-7))
    grup(dolap,(2.0,1.55,1),(.82,1.35,.86),-10)
    # masa lambası, yığının üstünde değil yerde büyük
    def lamba():
        sil(mal('#f2c230',.35,kat=.4),0,0,0,.17,.035,.01); boru(ZI,[(0,0,.03),(-.12,0,.55),(.22,0,1.0)],.014); yumak(ZI,-.12,0,.55,.028); o=donel(mal('#f2c230',.35,kat=.4),.3,0,.86,[(.19,0),(.185,.02),(.07,.2),(.04,.26),(0,.26)],(0,rd(-28),0)); yumak(mal('#fff1cc',.3,em=7),.27,0,.9,.06); isik('SPOT',.27,0,.88,34,'#ffe2a8',.05,hedef=(.45,0,0),aci=100,yumusak=.5)
    grup(lamba,(-.98,1.2,.78),None,-10)
    def kalem():
        L=1.2; o=[]; donel(mal('#f2c230',.4,kat=.4),0,0,0,[(0,.16),(.055,.16),(.055,L),(0,L)],seg=6); donel(dugum('#e2b57c','#c9965a','ahsap',6,.6),0,0,0,[(.012,.04),(.055,.18)],seg=24); donel(mal('#17251c',.5),0,0,0,[(0,0),(.013,.045)],seg=24); sil(ZI,0,0,L,.056,.08); sil(mal('#e88a8a',.7),0,0,L+.08,.052,.09,.02)
    k=grup(kalem,(-.95,.5,.8,.05),(-.36,.36,.5,.04)); k.rotation_euler=(rd(90),0,rd(78))
    anahtar(250,'#fff6e6'); return .3
if __name__=='__main__':
    ad=sys.argv[1]; Yol=f'/root/yeni/{ad}/oda.py'; os.path.exists(Yol) and exec(compile(open(Yol).read(),Yol,'exec'),globals()); px=int(sys.argv[2]); orn=int(sys.argv[3]); yol=sys.argv[4] if len(sys.argv)>4 else '/root/oda/c/'+ad+('-d' if DIK else '')
    ac(); p=globals()[ad](); cek(yol,px,orn,poz=p or 0)
