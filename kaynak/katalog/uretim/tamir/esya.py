"""Tamirci tezgâhı eşyaları, gerçek ölçü (metre). Hepsi orijinde, zemine oturur, yüzü -y'ye bakar."""
import sys; sys.path.insert(0,'/root/oda')
from lib import *
from math import sin,cos,pi,radians as rd
from mathutils import noise
import random as _r
def yuvar(w,h,r,n=8):
    P=[]
    for cx,cz,a0 in((w/2-r,h/2-r,0),(-w/2+r,h/2-r,pi/2),(-w/2+r,-h/2+r,pi),(w/2-r,-h/2+r,1.5*pi)):
        P+=[(cx+r*cos(a0+pi/2*i/n),cz+r*sin(a0+pi/2*i/n)) for i in range(n+1)]
    return P
def tulum(m,H,kapa=(1,1),aci=40,pah=0):
    """y boyunca yuvarlak dikdörtgen halkalar: (y,en,boy,yarıçap,z merkezi)"""
    bm=bmesh.new(); V=[]
    for y,w,h,r,zc in H: V.append([bm.verts.new((x,y,z+zc)) for x,z in yuvar(w,h,min(r,w/2-1e-4,h/2-1e-4))])
    n=len(V[0])
    for a,b in zip(V,V[1:]):
        for i in range(n): bm.faces.new((a[i],a[(i+1)%n],b[(i+1)%n],b[i]))
    if kapa[0]: bm.faces.new(V[0])
    if kapa[1]: bm.faces.new(V[-1][::-1])
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces); o=bmob(bm,m)
    if pah: b=o.modifiers.new('b','BEVEL'); b.width=pah; b.segments=3; b.limit_method='ANGLE'; b.angle_limit=rd(35); o.modifiers.new('w','WEIGHTED_NORMAL')
    else: e=o.modifiers.new('e','EDGE_SPLIT'); e.split_angle=rd(aci)
    return o
def levha(m,w,l,h,r,x=0,y=0,z=0,rot=0,pah=.0004):
    """yatık yuvarlak köşeli levha (telefon gövdesi gibi): en x, boy y"""
    bm=bmesh.new(); P=yuvar(w,l,r); a=[bm.verts.new((p,q,0)) for p,q in P]; b=[bm.verts.new((p,q,h)) for p,q in P]; n=len(P)
    bm.faces.new(a[::-1]); bm.faces.new(b)
    for i in range(n): bm.faces.new((a[i],a[(i+1)%n],b[(i+1)%n],b[i]))
    return bmob(bm,m,(x,y,z),(0,0,rot),pah)
def resim(yol,em=1.0,p=.08,kat=1.0,taban=None):
    m=bpy.data.materials.new('r'); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']; t=nt.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(yol); t.interpolation='Closest' if em else 'Linear'
    b.inputs['Roughness'].default_value=p; b.inputs['Coat Weight'].default_value=kat; b.inputs['Coat Roughness'].default_value=.04
    if em: b.inputs['Base Color'].default_value=(.004,.004,.008,1); nt.links.new(t.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=em
    else: nt.links.new(t.outputs[0],b.inputs['Base Color'])
    return m
def cekirdek(me,L):
    """aynı ağın bağlı kopyaları: hafif"""
    for loc,rot,ol in L:
        o=bpy.data.objects.new('k',me); bpy.context.scene.collection.objects.link(o); o.location=loc; o.rotation_euler=rot; o.scale=(ol,)*3
BEJ=lambda: mal('#d9c79c',.48,kabart=.10,olcek=900,oyna=.05)
KOYBEJ=lambda: mal('#b9a578',.5,kabart=.1,olcek=900)
def monitor(ekran='/root/yeni/tamir/cikti/monitor.png',em=2.2):
    B=BEJ(); K=mal('#17151c',.6); B2=KOYBEJ()
    zc=.262; w,h=.405,.345
    # ön çerçeve: içe çekilen ağız
    tulum(B,[(.045,w,h,.016,zc),(.002,w,h,.016,zc),(-.004,w-.010,h-.010,.014,zc),(-.004,w-.062,h-.074,.022,zc+.012),(.020,w-.082,h-.094,.026,zc+.012)],(0,0),30)
    # arka gövde
    tulum(B,[(.047,w-.008,h-.008,.02,zc),(.10,w-.012,h-.012,.03,zc),(.20,w-.06,h-.055,.04,zc-.004),(.30,w-.135,h-.12,.045,zc-.012),(.375,w-.165,h-.15,.04,zc-.016)],(0,1),32)
    kutu(K,0,.046,zc-h/2+.004,w-.012,.003,h-.008,0)
    for i in range(16): kutu(K,0,.075+i*.0085,zc+h/2-.012-.0002*i*i*.9,w*.55-i*.004,.0032,.0075,.0005,0,rd(-3-i*.9))
    # bombeli cam
    bm=bmesh.new(); N,M=40,30; sw,sh=w-.074,h-.086; uv=bm.loops.layers.uv.new('u'); G=[]
    for j in range(M+1):
        G.append([])
        for i in range(N+1):
            u,v=i/N*2-1,j/M*2-1; G[-1].append(bm.verts.new((u*sw/2,.012-.016*(1-(u*u*.55+v*v*.45)),zc+.012+v*sh/2)))
    for j in range(M):
        for i in range(N):
            f=bm.faces.new((G[j][i],G[j][i+1],G[j+1][i+1],G[j+1][i]))
            for l,(a,b) in zip(f.loops,((i,j),(i+1,j),(i+1,j+1),(i,j+1))): l[uv].uv=(a/N,b/M)
    bmob(bm,resim(ekran,em))
    # düğmeler, ışık, plaka
    for i in range(4): kutu(B2,.045+i*.022,-.006,zc-h/2+.013,.014,.006,.008,.0015)
    kutu(mal('#ff8426',.3,em=5),.142,-.005,zc-h/2+.0155,.007,.003,.003,.0005); sil(B2,.168,-.003,zc-h/2+.017,.0085,.006,.0015,(pi/2,0,0)); kutu(mal('#1f2fd2',.35,kat=.4),-.145,-.005,zc-h/2+.012,.05,.002,.011,.0008)
    # boyun ve ayak
    donel(B2,0,.17,.0,pr([(0,0),(.128,0),(.132,.006),(.126,.018),(.085,.026),(.062,.034),(.058,.05),(.07,.075),(.10,.10),(0,.10)],6))
def klavye():
    B=BEJ(); A=mal('#e9dfc4',.5,kabart=.08,olcek=1200); G=mal('#b3a582',.5,kabart=.08,olcek=1200); T=mal('#ff8426',.45); K=mal('#2a2620',.7)
    e=rd(5); ob_=[]
    o=kutu(B,0,0,.004,.455,.165,.022,.006,0,e); kutu(K,-.045,.0,.0225,.335,.108,.006,.002,0,e); kutu(K,.165,.0,.0225,.082,.108,.006,.002,0,e)
    q=_r.Random(3); rows=[(.045,[1]*13+[2],G),(.024,[1.5]+[1]*12+[1.5],A),(.003,[1.8]+[1]*11+[2.2],A),(-.018,[2.3]+[1]*10+[2.7],A),(-.039,[1.5,1,1.5,7,1.5,1,1.5],G)]
    me={}
    def tus(m,x,y,w):
        z=.0262+y*math.tan(e); bm=bmesh.new(); W2,D2=w/2-.0009,.0092; a=[bm.verts.new((sx*W2,sy*D2,0)) for sx,sy in((-1,-1),(1,-1),(1,1),(-1,1))]; b=[bm.verts.new((sx*(W2-.0026),sy*(D2-.0026)+.0008,.0088)) for sx,sy in((-1,-1),(1,-1),(1,1),(-1,1))]; bm.faces.new(b)
        for i in range(4): bm.faces.new((a[i],a[(i+1)%4],b[(i+1)%4],b[i]))
        bmob(bm,m,(x,y,z),(e,0,q.uniform(-.006,.006)),.0011)
    for y,L,m in rows:
        tp=sum(L); x=-.045-.332/2
        for k,l in enumerate(L): w=.332*l/tp; mm=T if (y==.045 and k==0) else (G if (l>1 and l<6) else (A if m is A or l>6 or 2<k<11 and y>.04 else m)); tus(mm,x+w/2,y,w); x+=w
    for i in range(4):
        for j in range(5): tus(G if i==3 or j==0 else A,.165-.0315+i*.021,.045-j*.021,.0205)
    # kıvrımlı kablo
    P=[(-.1,.08,.014),(-.12,.14,.006),(-.02,.2,.006),(.12,.21,.006),(.2,.28,.006)]; boru(mal('#cdbb90',.5),P,.0032,'BEZ')
def buyutec(ayna=1,em=9):
    S=mal('#f3efe2',.35,kat=.4); T=mal('#ff8426',.38,kat=.4); C_=mal('#c9cdcf',.22,1); K=mal('#1c1a22',.5); a=ayna
    sil(T,0,0,0,.085,.022,.006); sil(C_,0,0,.02,.012,.05,.002)
    P0=Vector((0,0,.07)); P1=Vector((.13*a,.02,.40)); P2=Vector((-.17*a,-.06,.58)); H_=Vector((-.245*a,-.10,.50))
    for A_,B_,m in((P0,P1,T),(P1,P2,T)):
        d=(B_-A_).normalized(); n=d.cross(Vector((0,1,0))).normalized()*.011
        for s in(-1,1): boru(m,[A_+n*s,B_+n*s],.0048)
        # yay
        L=(B_-A_).length*.42; bas=A_+d*.03; o=[]; yan=Vector((0,-.016,0)); u=d; v1=u.cross(Vector((0,1,0))).normalized(); v2=u.cross(v1)
        for i in range(26*10+1): t=i/260; o.append(bas+yan+u*(L*t)+(v1*cos(i*2*pi/10)+v2*sin(i*2*pi/10))*.0062)
        boru(C_,o,.0011); boru(C_,[bas+yan+u*L,B_+yan-u*.02],.0012)
    for p in(P0,P1,P2): donel(K,p.x,p.y+.014,p.z,[(0,0),(.017,0),(.019,.003),(.019,.025),(.017,.028),(0,.028)],(pi/2,0,0)); donel(C_,p.x,p.y-.013,p.z,[(0,0),(.006,0),(.006,.006),(0,.006)],(pi/2,0,0))
    boru(T,[P2,H_+Vector((.05*a,.03,.02))],.006)
    ax=(rd(18),rd(14*a),0); o=donel(S,*H_,[(.066,-.014),(.078,-.018),(.092,-.012),(.094,.012),(.086,.026),(.072,.028),(.066,.022),(.066,-.014)],ax)
    g=halka(mal('#eaf6ff',.3,em=em),*H_,.079,.0045,ax); g.location=H_+Euler(ax).to_matrix()@Vector((0,0,-.017))
    donel(mal('#ffffff',.0,gec=1,ior=1.5),*H_,[(0,-.006),(.03,-.005),(.066,.0),(.03,.006),(0,.0075)],ax)
    isik('SPOT',H_.x,H_.y,H_.z-.03,5,'#eef6ff',.06,hedef=(H_.x,H_.y-.05,0),aci=110,yumusak=.6)
def havya():
    G=mal('#2433a8',.45,kabart=.08,olcek=700); K=mal('#17161d',.55); C_=mal('#c9cdcf',.2,1); T=mal('#ff8426',.5); PI=mal('#c9a24a',.3,1)
    tulum(G,[(-.075,.112,.098,.008,.055),(-.078,.106,.092,.007,.055)],(0,1)); tulum(G,[(.08,.112,.098,.008,.055),(-.075,.112,.098,.008,.055)],(1,0)); kutu(mal('#e8e4d6',.5),0,-.0785,.012,.1,.003,.086,.003)
    kutu(K,-.012,-.081,.062,.062,.004,.027,.002)
    R3={'3':'abgcd','5':'afgcd','0':'abcdef'}; sg={'a':(0,.0085,1),'g':(0,0,1),'d':(0,-.0085,1),'b':(.0045,.0042,0),'c':(.0045,-.0042,0),'f':(-.0045,.0042,0),'e':(-.0045,-.0042,0)}; E_=mal('#ff5a1a',.4,em=9)
    for i,c in enumerate('350'):
        for s in R3[c]: x,z,yt=sg[s]; kutu(E_,-.030+i*.018+x,-.0835,.0755+z-(.0009 if yt else .0034),.0075 if yt else .0018,.001,.0018 if yt else .0068,.0003)
    donel(K,-.018,-.08,.034,[(0,0),(.015,0),(.0145,.014),(.012,.017),(0,.017)],(pi/2,0,0)); kutu(mal('#fbfaf1',.4),-.018,-.0975,.036,.002,.001,.010,.0002); kutu(mal('#d8321f',.4,em=.4),.034,-.081,.026,.014,.007,.02,.002)
    for i in range(5): kutu(K,-.0562,-.04+i*.02,.07,.002,.004,.02,.0005)
    # sehpa: huni yay, pirinç tel, sünger
    x0=.135; levha(K,.085,.13,.014,.012,x0,0,0,0,.003); sil(K,x0,-.03,.012,.03,.022,.003); q=_r.Random(5)
    for i in range(26):
        t=q.uniform(0,6.28); boru(PI,[(x0+cos(t+j*1.1)*q.uniform(.004,.024),-.03+sin(t+j*1.1)*q.uniform(.004,.024),.034+q.uniform(-.002,.009)) for j in range(7)],.0006,'BEZ')
    d=Vector((.0,-.55,.62)).normalized(); b0=Vector((x0,.035,.045)); v1=d.cross(Vector((1,0,0))).normalized(); v2=d.cross(v1); boru(C_,[(x0,.035,.012),(x0,.035,.05)],.005)
    boru(C_,[b0+d*(.115*i/260)+(v1*cos(i*2*pi/20)+v2*sin(i*2*pi/20))*(.011+.007*i/260) for i in range(261)],.0013)
    u=d.to_track_quat('Z','Y').to_euler(); donel(C_,*(b0+d*.01),[(0,0),(.001,.002),(.003,.02),(.0035,.05),(.0055,.052),(.0055,.105),(0,.105)],u); donel(T,*(b0+d*.115),[(.006,0),(.013,.004),(.0135,.022),(.011,.028),(.0112,.05),(.0125,.075),(.010,.105),(.006,.112),(0,.112)],u)
    s=b0+d*.227; boru(K,[s,s+d*.04+Vector((0,-.012,-.004)),(x0+.05,-.15,.06),(x0-.03,-.17,.005),(x0-.1,-.13,.005),(.02,-.09,.018)],.0035,'BEZ')
def kucukvida():
    m=mal('#c4c8cb',.24,1); k=mal('#24232a',.5)
    bm=bmesh.new(); n=16
    def silindir(r1,z1,r2,z2):
        a=[bm.verts.new((r1*cos(2*pi*i/n),r1*sin(2*pi*i/n),z1)) for i in range(n)]; b=[bm.verts.new((r2*cos(2*pi*i/n),r2*sin(2*pi*i/n),z2)) for i in range(n)]
        for i in range(n): bm.faces.new((a[i],a[(i+1)%n],b[(i+1)%n],b[i]))
        bm.faces.new(b); bm.faces.new(a[::-1])
    silindir(.0011,0,.0011,.006); silindir(.0024,.006,.002,.0076)
    me=bpy.data.meshes.new('v'); bm.to_mesh(me); bm.free(); me.materials.append(m)
    for f in me.polygons: f.use_smooth=len(f.vertices)==4
    return me
def vidakutusu():
    P=mal('#f3efe2',.4,kat=.2); w,d=.25,.17; kutu(P,0,0,0,w,d,.004,.001); 
    for y in(-d/2,-d/6,d/6,d/2): kutu(P,0,y,0,w,.0028,.026,.0009)
    for i in range(6): kutu(P,-w/2+i*w/5,0,0,.0028,d,.026,.0009)
    me=kucukvida(); q=_r.Random(8); L=[]
    renk=[mal('#c4c8cb',.24,1),mal('#26252c',.4,.6),mal('#c9a24a',.3,1)]; MM=[]
    for r in renk: k=me.copy(); k.materials.clear(); k.materials.append(r); MM.append(k)
    for i in range(5):
        for j in range(3):
            n=q.choice((0,14,22,34)) if (i,j)!=(2,1) else 30; mm=MM[(i*2+j)%3]
            cekirdek(mm,[((-w/2+(i+.5)*w/5+q.uniform(-.017,.017),-d/2+(j+.5)*d/3+q.uniform(-.02,.02),.0055+q.random()*.005),(q.uniform(1.2,1.9),q.uniform(-.5,.5),q.uniform(0,6.28)),q.uniform(.9,1.6)) for _ in range(n)])
def kirik(m,w,l,z,x,y,rot,sd=7):
    """cam çatlağı: ince beyaz çizgiler"""
    q=_r.Random(sd); cx,cy=w*.22,l*.2; K=[]; c,s=cos(rot),sin(rot); f=lambda a,b:(x+a*c-b*s,y+a*s+b*c,z)
    for a0,L in((.25,.3),(.95,.25),(1.6,.5),(2.1,.6),(2.65,.8),(3.3,.9),(3.9,.8),(4.6,.95),(5.3,.6),(5.9,.3)):
        P=[(cx,cy)]; r=0; a=a0
        while r<L*l*.75:
            r+=q.uniform(.005,.010); a+=q.uniform(-.16,.16); p=(cx+cos(a)*r,cy+sin(a)*r)
            if abs(p[0])>w/2-.004 or abs(p[1])>l/2-.004: break
            P.append(p)
        K.append(P)
    for P in K:
        if len(P)>1: boru(m,[f(*p) for p in P],.00016)
    for n in(1,2,3,5):
        for A_,B_ in zip(K,K[1:]+K[:1]):
            if len(A_)>n and len(B_)>n and q.random()<.8: boru(m,[f(*A_[n]),f(*B_[n])],.00012)
def telefon():
    """mat üstünde açılmış telefon, takımlarla"""
    M=mal('#2f5fd0',.75,kabart=.15,olcek=700); CI=mal('#9db3ee',.8); levha(M,.42,.28,.004,.012,0,0,0,0,.0012)
    for i in range(1,8): kutu(CI,-.21+i*.0525,0,.0039,.0006,.255,.0003,0)
    for i in range(1,5): kutu(CI,0,-.14+i*.056,.0039,.395,.0006,.0003,0)
    z=.0042; MET=mal('#aab2bd',.28,1,kabart=.03,olcek=400); K=mal('#15141b',.4); C_=mal('#c9cdcf',.2,1); PCB=mal('#1d7a5c',.45,kat=.3,oyna=.1); ALT=mal('#d6b04c',.25,1)
    # açık gövde
    x,y,r=-.045,.012,rd(14); c,s=cos(r),sin(r); f=lambda a,b:(x+a*c-b*s,y+a*s+b*c)
    levha(MET,.076,.158,.0072,.011,x,y,z,r,.0012); levha(mal('#2a2a33',.5,.3),.070,.152,.0002,.009,x,y,z+.0071,r,0)
    def ko(m,a,b,w,d,h,p=.0004,zz=.0072): X,Y=f(a,b); return kutu(m,X,Y,z+zz,w,d,h,p,r)
    ko(mal('#1b1a20',.45,kabart=.05,olcek=900),-.014,-.014,.034,.082,.0022,.0012); ko(mal('#f3efe2',.6),-.014,.002,.026,.026,.0001,0,.0095); ko(mal('#ff8426',.5),-.014,-.034,.026,.007,.0001,0,.0095); ko(mal('#1f2fd2',.5),-.014,.004,.012,.012,.0001,0,.0097)
    ko(PCB,.019,.006,.026,.118,.0009); q=_r.Random(2)
    for a,b,w,d in((.019,.050,.018,.020),(.017,.024,.015,.022),(.021,-.004,.018,.018),(.019,-.030,.016,.018)): ko(MET,a,b,w,d,.0014,.0004,.0081)
    for a,b,w,d in((.012,.036,.008,.006),(.026,.036,.006,.006),(.012,.010,.006,.004),(.026,-.017,.007,.006),(.012,-.043,.006,.005)): ko(K,a,b,w,d,.0011,.0002,.0081)
    for i in range(46): ko(ALT if i%3 else mal('#e7e3d5',.5),q.choice((.0085,.0295))+q.uniform(-.002,.002),q.uniform(-.05,.062),.0011,.0007,.0006,0,.0081)
    ko(K,-.016,.050,.032,.036,.0016,.004)
    for a,b in((-.024,.059),(-.008,.059),(-.016,.043)): X,Y=f(a,b); donel(C_,X,Y,z+.0088,[(0,0),(.0068,0),(.0068,.0016),(.0056,.0018),(.0054,.0008),(0,.0008)]); donel(mal('#0a1030',.03,kat=1),X,Y,z+.0092,[(0,.0012),(.002,.001),(.0052,0)])
    ko(PCB,0,-.066,.058,.016,.0009); ko(MET,0,-.071,.0095,.009,.0034,.001,.0078); ko(K,.019,-.067,.017,.010,.002,.001,.008); ko(K,-.020,-.067,.014,.010,.002,.001,.008)
    boru(mal('#c98a2a',.4),[(*f(-.002,.024),z+.0098),(*f(.006,.030),z+.0125),(*f(.012,.030),z+.0100)],.0011,'BEZ')
    # kırık ekran, yanında
    x2,y2,r2=.085,.02,rd(-17); levha(mal('#07070c',.045,kat=1),.075,.157,.0016,.0105,x2,y2,z,r2,.0005); kirik(mal('#f4f7ff',.3,em=.35),.075,.157,z+.00165,x2,y2,r2)
    # tornavida, cımbız, vidalar
    TU=mal('#ff8426',.42,kat=.3); 
    def tor(X,Y,a,m):
        R=(0,pi/2,a); o=lambda P,mm:donel(mm,X,Y,z+.0062,P,R,48); o([(0,0),(.0005,0),(.0009,.006),(.0016,.012),(.0016,.05),(0,.05)],C_); o([(.002,.048),(.0045,.052),(.0052,.056),(.0052,.112),(.0045,.115),(0,.115)],m); o([(0,.1155),(.0058,.1155),(.0062,.118),(.0062,.124),(.0055,.126),(0,.126)],K)
        for i in range(12): b=i*pi/6; dx=Vector((cos(a),sin(a),0)); nn=Vector((-sin(a),cos(a),0)); p=Vector((X,Y,z+.0062))+nn*cos(b)*.0053+Vector((0,0,1))*sin(b)*.0053; boru(K,[p+dx*.066,p+dx*.10],.0005)
    tor(-.185,-.108,rd(6),TU); tor(-.19,-.075,rd(-3),mal('#1f2fd2',.4,kat=.3))
    for s_ in(-1,1): 
        o=boru(C_,[(.02,-.115+s_*.0002,z+.002),(.05,-.113+s_*.003,z+.002),(.09,-.110+s_*.0055,z+.002),(.135,-.107+s_*.001,z+.002)],.0017,'BEZ')
    me=kucukvida(); q=_r.Random(4); cekirdek(me,[((-.165+(i%4)*.012+q.uniform(-.003,.003),.055+(i//4)*.013+q.uniform(-.003,.003),z+.0018),(pi/2,0,q.uniform(0,6.28)),1.0) for i in range(12)])
    sil(mal('#fbfaf1',.4,kat=.4),-.155,.105,z,.02,.006,.001); cekirdek(me,[((-.155+q.uniform(-.012,.012),.105+q.uniform(-.012,.012),z+.0075),(pi/2,0,q.uniform(0,6.28)),1.0) for i in range(9)])
def pano(w=1.0,h=.62):
    """delikli pano, asılı kablo ve ekranlarla; arka yüzü y=0'da"""
    P=mal('#f6f1e2',.55,kabart=.06,olcek=400); K=mal('#2b2a30',.8); C_=mal('#c9cdcf',.22,1); kutu(P,0,-.009,0,w,.018,h,.003)
    d=donel(K,0,0,0,[(0,0),(.0032,0)],seg=14); me=d.data; bpy.context.scene.collection.objects.unlink(d); n,m=int(w/.04),int(h/.04)
    cekirdek(me,[(((i-(n-1)/2)*.04,-.0184,h/2+(j-(m-1)/2)*.04),(pi/2,0,0),1) for i in range(n) for j in range(m)])
    q=_r.Random(11)
    def kanca(x,z): boru(C_,[(x,-.018,z),(x,-.05,z-.002),(x,-.058,z+.008)],.0022,'BEZ')
    def kangal(x,z,renk,R=.045,L=.13):
        kanca(x,z); m=mal(renk,.5)
        for i in range(5):
            r=R*q.uniform(.86,1.08); g=q.uniform(-.006,.006); l=L*q.uniform(.92,1.08); boru(m,[(x+g,-.034-i*.0035,z+.003),(x-r*.7+g,-.036-i*.003,z-l*.35),(x-r*.62+g,-.034-i*.003,z-l*.85),(x+g,-.036-i*.003,z-l*1.05),(x+r*.62+g,-.034-i*.003,z-l*.85),(x+r*.7+g,-.036-i*.003,z-l*.35)],.0026,'BEZ',True)
        halka(mal('#1b1240',.5),x,-.041,z-L*.42,R*.62,.004,(0,0,0)).scale=(1,.32,1); boru(m,[(x+R*.5,-.04,z-L*.9),(x+R*.7,-.042,z-L*1.15),(x+R*.6,-.044,z-L*1.32)],.0026,'BEZ'); kutu(mal('#f3efe2',.5),x+R*.6,-.044,z-L*1.32-.02,.01,.006,.022,.001); kutu(C_,x+R*.6,-.044,z-L*1.32-.028,.007,.0028,.009,.0004)
    def ekr(x,z,a=0,seffaf=False):
        kanca(x,z); g=levha(mal('#08080d',.05,kat=1),.072,.15,.0022,.01); g.rotation_euler=(pi/2,rd(a),0); g.location=(x,-.034,z-.088); b=levha(mal('#ff8426',.5),.02,.03,.0006,.004); b.rotation_euler=(pi/2,rd(a),0); b.location=(x,-.033,z-.008)
    return kanca,kangal,ekr
def kasa_kablo():
    """eski şarj aletleri sandığı"""
    m=mal('#1f2fd2',.42,kat=.2,kabart=.05,olcek=300); m2=mal('#1a27ab',.5); w,d,h=.40,.29,.22
    for z in(.012,.082,.152): 
        for s in(-1,1): kutu(m,0,s*d/2,z,w,.012,.056,.004); kutu(m,s*w/2,0,z,.012,d,.056,.004)
    for sx in(-1,1):
        for sy in(-1,1): kutu(m2,sx*(w/2-.004),sy*(d/2-.004),0,.026,.026,h,.005)
    kutu(m2,0,0,.0,w,d,.01,.002); q=_r.Random(9); RR=['#17161d','#f3efe2','#17161d','#ff8426','#8a8a90','#17161d','#d9c79c']
    for i in range(20):
        P=[]; a=q.uniform(0,6.28); x,y=q.uniform(-.12,.12),q.uniform(-.08,.08)
        for j in range(9): a+=q.uniform(.5,1.4); x=max(-.165,min(.165,x+cos(a)*.085)); y=max(-.115,min(.115,y+sin(a)*.075)); P.append((x,y,.15+i*.0032+q.uniform(-.015,.035)))
        if i%6==0: s=q.choice((-1,1)); P+=[(s*.17,-.12,.25),(s*.12,-.165,.235),(s*.11,-.172,.13),(s*.09,-.168,.06)]
        boru(mal(RR[i%7],.5),P,.0034,'BEZ')
    for x,y,z,a,c in((-.09,.02,.215,.5,'#17161d'),(.07,-.04,.225,-.6,'#f3efe2'),(.02,.07,.235,1.4,'#17161d')):
        kutu(mal(c,.4,kabart=.05,olcek=700),x,y,z,.05,.075,.03,.005,a,rd(18),rd(-14)); 
        for s in(-1,1): boru(mal('#c9cdcf',.2,1),[(x+cos(a)*s*.009-sin(a)*.036,y+sin(a)*s*.009+cos(a)*.036,z+.027),(x+cos(a)*s*.009-sin(a)*.056,y+sin(a)*s*.009+cos(a)*.056,z+.034)],.0024)
def tezgah(L,d=.62,h=.75,renk='#ff8426',cekm=True):
    AH=dugum('#d8a868','#a97440','ahsap',3,.42,.25); M=mal(renk,.4,kat=.3,kabart=.04,olcek=300); K=mal('#22202b',.5)
    kutu(AH,0,0,h-.045,L,d,.045,.006); kutu(K,0,-d/2+.012,h-.075,L-.05,.02,.03,.003)
    return AH,M,K
