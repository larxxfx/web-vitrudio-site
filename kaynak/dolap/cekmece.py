"""Araç dolabı, yakın plan: gerçek çekmece, raylar, tek tek kımıldayan fişler. Kamera, sayfadaki CSS kamerasıyla aynı (dolap.js hedef()).
cekmece.py KIP(yatay|tablet|dikey) IS(kare|fon) NO EN ORNEK CIKTI   kare: çekmecenin NO. karesi, saydam zemin; fon: NO. çekmecenin gözü boş dolap"""
import sys, math, random
KIP,IS,NO,EN,ORN,CIK=sys.argv[1],sys.argv[2],sys.argv[3],int(sys.argv[4]),int(sys.argv[5]),sys.argv[6]
import os; B=os.path.dirname(os.path.abspath(__file__))
src=open(next(p for p in(B+"/cizim.py",B+"/../dolap.py") if os.path.exists(p))).read()
ARAC=["Claude","ChatGPT","Gemini","Midjourney","Adobe Firefly","Runway","Google Flow","Claude Code","GitHub\nCopilot","n8n","Cloudflare\nWorkers AI","ElevenLabs","Whisper","Figma","Blender","Perplexity","Gemini\nNotebook","Karşılaştır"]
SEC=int(NO) if IS=="fon" else {"yatay":7,"tablet":7,"dikey":6}[KIP]   # hangi göz
src=src.replace('DUZEN,HAL,EN,ORN,CIK=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),sys.argv[5]','DUZEN,HAL=KIP.upper(),("kapali" if IS=="fon" else "yok")').replace('json.dump(','(lambda *a:0)(').replace('open(CIK.rsplit(".",1)[0]+".json","w")','0')
src=src.replace("oy=R.uniform(-.0008,.0008)*k\n","oy=R.uniform(-.0008,.0008)*k\n                if j*COL+i==SEC: continue\n",1)
exec(compile(src.split("\nw=bpy.data.worlds.new")[0],"cizim","exec"))
from mathutils import Matrix
ci,cj=SEC%COL,SEC//COL; CX=X0+(ci+.5)*CW; CZ=Z1-(cj+.5)*CH; FY=-.0135*k
Q={"yatay":1,"tablet":1,"dikey":.462/.30133}[KIP]   # telefon dolabı bu kadar büyük birimle çizildi; çekmece küçük ölçüde kurulup büyütülür
W,H=(CW/2-b-.0014*k)/Q,(CH/2-b-.0014*k)/Q          # ön yüzün yarı ölçüsü
LW,LH,LZ,KZ,KK={"yatay":(.080,.0275,.030,-.050,1),"tablet":(.100,.0275,.027,-.046,1),"dikey":(.165/Q,.052/Q,.040/Q,-.078/Q,1.2)}[KIP]
# ---------------------------------------------------------------- hareket
L=.40; Dm=.292; HK=2*H-.0404; GK=W-.016      # sandık boyu, açılma payı, fiş boyu, fiş yarı eni
KARE=[i/45 for i in range(34)]+[34/45+i/30 for i in range(25)]
def konum(t):
    if t<=0: return 0
    if t<.07: return .0035*(t/.07)**2                                   # önce takılır
    u=min(1,(t-.07)/.66); g=(u*u*(3-2*u))*.35+(1-(1-u)**3)*.65 if u<1 else 1
    g=.012+(1-.012)*g; x=Dm*g
    if u>=1: v=t-.73; x=Dm*(1-.020*math.exp(-11*v)*abs(math.sin(23*v)))   # durdurucuya vurur, azıcık teper
    return x
def yum(a,b_,t): u=max(0,min(1,(t-a)/(b_-a))); return u*u*u*(u*(6*u-15)+10)
RK=random.Random(11); NK=76; SK=33      # fiş sayısı, çekilen fiş
Yk=[-.030-(L-.075)*(i/(NK-1)) for i in range(NK)]   # öne doğru (eksi y), sandık arkasına göre; 0 arkadaki
Yk=[y+RK.uniform(-.0009,.0009) for y in Yk]
T0=[math.radians(-7.5+2.2*math.sin(i*.21)+RK.uniform(-2.1,2.1)) for i in range(NK)]  # arkaya yaslı duruş
def acilar(t):
    """her fiş kendi yayında sallanır: çekmecenin ivmesi iter, duruşta öne savrulur; sonra parmak aralar"""
    dt=1/240; th=T0[:]; om=[0]*NK; n=int(round(max(t,0)/dt)); p1=p0=konum(-dt)
    P=[konum(i*dt) for i in range(-2,n+2)]
    for s in range(n):
        q=s*dt; 
        for i in range(NK):
            g=min(s,max(0,s-int((NK-i)*.16))); a=(P[g+2]-2*P[g+1]+P[g])/dt/dt; a=max(-9,min(9,a))
            hed=T0[i]; d_=i-SK
            if q>.80:
                m=yum(.80,1.05,q)*(1-.45*yum(1.42,1.60,q)); hed+=m*(math.radians(17)*math.exp(-abs(d_)/11) if d_>0 else -math.radians(9)*math.exp(-abs(d_)/9) if d_<0 else math.radians(3))
            w0=15+3*math.sin(i*1.7); om[i]+=(-(w0*w0)*(th[i]-hed)-2*.30*w0*om[i]-a*5.2)*dt; th[i]+=om[i]*dt
            th[i]=max(-.42,min(.52,th[i]))
        # fişler birbirinin içinden geçemez
        for _ in range(2):
            for i in range(1,NK):   # i arttıkça öne
                ust0,ust1=-Yk[i-1]+HK*math.sin(th[i-1]),-Yk[i]+HK*math.sin(th[i])
                if ust1<ust0+.0014:
                    e=(ust0+.0014-ust1)/2/HK; th[i]+=e; th[i-1]-=e
    return th
def yuksel(t): u=yum(.86,1.32,t); return u
# ---------------------------------------------------------------- çekmece
def cekmece(t):
    d=konum(t); kok=bpy.data.objects.new("kok",None); kok.scale=(Q,)*3; S.collection.objects.link(kok); P=[]
    def ek(o): o.parent=kok; P.append(o); return o
    g=.0014
    ek(kutu("on",-W,W,-H,H,0,.0215,CEVIZ,.0022,4))
    p=.0135; bm=bmesh.new(); w_,h_=W-p,H-p; q=.0075
    a=[bm.verts.new((sx*w_,0,sz*h_)) for sx,sz in((-1,-1),(1,-1),(1,1),(-1,1))]; c=[bm.verts.new((sx*(w_-q),-.0042,sz*(h_-q))) for sx,sz in((-1,-1),(1,-1),(1,1),(-1,1))]; bm.faces.new(c)
    for i in range(4): bm.faces.new((a[i],a[(i+1)%4],c[(i+1)%4],c[i]))
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:]); ek(nesne("tabla",bm,CEVIZ,(0,-.0002,0)))
    y=-.0045; lw,lh,lz,fr=LW,LH,LZ,.0052
    ek(kutu("kart",-lw,lw,lz-lh,lz+lh,y-.0008,y,KAGIT,0))
    for a_ in((-lw-fr,lw+fr,lz+lh-.0006,lz+lh+fr),(-lw-fr,lw+fr,lz-lh-fr,lz-lh+.0006),(-lw-fr,-lw+.0006,lz-lh,lz+lh),(lw-.0006,lw+fr,lz-lh,lz+lh)): ek(kutu("cer",*a_,y-.0042,y,PIR,.0014))
    for sx in(-1,1):
        bm=bmesh.new(); bmesh.ops.create_cone(bm,cap_ends=True,segments=36,radius1=.0072,radius2=.0066,depth=.0026,matrix=Matrix.Rotation(math.pi/2,4,"X")); ek(nesne("kulak",bm,PIR,(sx*(lw+fr+.003),y-.0013,lz)))
        bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=24,v_segments=12,radius=.0034); vv=ek(nesne("vida",bm,PIR,(sx*(lw+fr+.004),y-.0022,lz))); vv.scale.y=.5; [setattr(f,"use_smooth",True) for f in vv.data.polygons]
        yk=ek(kutu("yarik",sx*(lw+fr+.004)-.0026,sx*(lw+fr+.004)+.0026,lz-.0003,lz+.0003,y-.0042,y-.0036,KARANLIK,0)); 
    bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=56,v_segments=32,radius=1); bmesh.ops.delete(bm,geom=[v for v in bm.verts if v.co.y>.02 or v.co.z<-.02],context="VERTS")
    kz=KZ; kp=ek(nesne("kulp",bm,PIR,(0,y,kz-.008))); kp.scale=(.030*KK,.0165,.0205); [setattr(f,"use_smooth",True) for f in kp.data.polygons]; so=kp.modifiers.new("k","SOLIDIFY"); so.thickness=.09; so.offset=-1
    ek(kutu("kulpalt",-.034*KK,.034*KK,kz-.0105,kz+.0155,y-.0012,y,PIR,.0010))
    # sandık: yan tahtalar, taban, arka; önde kırlangıç kuyruğu geçme
    SH=H-.020; wb=W-.0035; tk=.0085
    for sx in(-1,1): ek(kutu("yan",*sorted((sx*wb,sx*(wb-tk))),-H+.004,SH,  .0205,L,YANT,.0011))
    ek(kutu("taban",-wb+.002,wb-.002,-H+.010,-H+.014,.02,L,IC,0)); ek(kutu("arka",-wb,wb,-H+.004,SH-.006,L-.009,L,IC,.001))
    for sx in(-1,1):
        for n in range(4):
            z0=-H+.012+n*(SH+H-.016)/4; z1=z0+(SH+H-.016)/4*.56; bm=bmesh.new(); e=.0035; x=sx*(wb+.0002); xx=[(z0+e,.0045),(z1-e,.0045),(z1,.0210),(z0,.0210)]
            v0=[bm.verts.new((x,yy,zz)) for zz,yy in xx]; v1=[bm.verts.new((x-sx*.004,yy,zz)) for zz,yy in xx]; bm.faces.new(v0); 
            for i in range(4): bm.faces.new((v0[i],v0[(i+1)%4],v1[(i+1)%4],v1[i]))
            bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:]); ek(nesne("gecme",bm,IC))
    # fişler
    th=acilar(t); yk=yuksel(t); TK=.00085
    KR=KAGITLAR
    for i in range(NK):
        ayr=i in AYRAC; s=i==SK
        if s and t>BIT: continue
        hh=HK+(RB[i][0] if not ayr else 0); gw=GK-RB[i][1]; bm=bmesh.new(); nx,nz=14,5; eg=RB[i][2]
        seg=[[bm.verts.new(((-1+2*u/nx)*gw,eg*(1-(-1+2*u/nx)**2)*(v/nz)+(eg*1.3)*(v/nz)**2,v/nz*hh)) for u in range(nx+1)] for v in range(nz+1)]
        for v in range(nz):
            for u in range(nx): bm.faces.new((seg[v][u],seg[v][u+1],seg[v+1][u+1],seg[v+1][u]))
        if ayr:  # ayraç kulağı
            x0=-gw+.012+AYRAC[i]*.052; x1=x0+.044; top=seg[nz][0].co.y; e=.004
            f=[bm.verts.new((x,eg*(1-(x/gw)**2)+eg*1.3,z)) for x,z in((x0,hh-.0005),(x1,hh-.0005),(x1-.001,hh+.0085),(x1-e,hh+.0115),(x0+e,hh+.0115),(x0+.001,hh+.0085))]; bm.faces.new(f)
        o=ek(nesne("fis",bm,(BORDO if ayr else SEFIS if s else KR[RB[i][3]]))); [setattr(f,"use_smooth",True) for f in o.data.polygons]; so=o.modifiers.new("k","SOLIDIFY"); so.thickness=TK*(1.5 if ayr else 1); so.offset=0
        o.location=(RB[i][4],L-.0+Yk[i],-H+.0145); o.rotation_euler=(th[i],0,RB[i][5])
        if s:
            cz_=ek(kutu("cizgi",-gw+.012,gw-.012,hh*.78,hh*.78+.0011,-.0009,-.0006,BORDO,0)); cz_.parent=o
            o.location.z+=yk*(HK*1.02); o.location.y-=yk*.020; o.rotation_euler.x=th[i]*(1-yk)+yk*math.radians(4); FISO.append(o)
    # raydaki boşluk: açıldıkça burun azıcık düşer, sürüklenirken yalpalar
    y_=.0; o_=d/Dm; kok.rotation_euler=(math.radians(.75)*o_**2,0,math.radians(.35)*math.sin(t*19)*math.exp(-3.2*t)*(1 if t>0 else 0)); kok.location=(CX,FY-d*Q,CZ)
    return kok
# bükülme komşudan komşuya yavaş değişir: fişler ayraçların içinden geçmesin
RB=[(RK.uniform(-.0052,.0022),RK.uniform(0,.0022),.0013*math.sin(i_*.33)+.0004+RK.uniform(-.00035,.00035),RK.randrange(5),RK.uniform(-.0009,.0009),math.radians(RK.uniform(-.25,.25))) for i_ in range(NK)]
AYRAC={5:0,19:2,30:1,46:3,61:0,71:2}; BIT=1.315; FISO=[]
def kagit(ad,c): return duz(ad,c,.86,.07,130)
KAGITLAR=[kagit("k%d"%q,c) for q,c in enumerate(((.80,.73,.58),(.76,.67,.50),(.84,.78,.65),(.71,.62,.46),(.79,.70,.55)))]; SEFIS=kagit("sefis",(.90,.85,.74)); BORDO=duz("bordo",(.085,.0085,.019),.62,.05)
YANT=IC.copy()  # yan tahtanın damarı derinlik boyunca akar
for x in YANT.node_tree.nodes:
    if x.type=="MAPPING": a,b_,c_=x.inputs["Scale"].default_value; x.inputs["Scale"].default_value=(b_,a,c_)
# ---------------------------------------------------------------- kamera: CSS ile aynı izdüşüm (birim V=1)
if KIP=="yatay": BR=.235/CW; TX,TY,PP,AC=-.264/BR,-.060/BR,1.15/BR,-34; FEN=1/BR; KES=(-.5,-.02,-.33,.30); FK=(-.39,.39)
else: BR=1/CW; TX,TY,PP,AC=0,None,3.1/BR,-30; FEN=(1.96 if KIP=="tablet" else 1.40)/BR; KES=(-.72,.72,-.56,1.16); FK=(-2.0,1.24)
r_=math.radians(AC); ca,sa=math.cos(r_),math.sin(r_)
if KIP!="yatay":  # açık çekmecenin önü izdüşümde ufkun ,72 en altına gelsin
    D3=Dm*Q; f=PP/(PP-D3*ca); TY=.72/BR/f+D3*sa
inv=lambda v:(v[0],ca*v[1]+sa*v[2],-sa*v[1]+ca*v[2])
bl=lambda v:V((v[0],-v[2],-v[1]))
kd=bpy.data.cameras.new("k"); ko=bpy.data.objects.new("k",kd); S.collection.objects.link(ko); S.camera=ko
yer=bl(inv((-TX,-TY,PP)))+V((CX,FY,CZ)); sg,uk,ge=bl(inv((1,0,0))),bl(inv((0,-1,0))),bl(inv((0,0,1)))
ko.matrix_world=Matrix(((sg.x,uk.x,ge.x,yer.x),(sg.y,uk.y,ge.y,yer.y),(sg.z,uk.z,ge.z,yer.z),(0,0,0,1)))
kd.sensor_fit="HORIZONTAL"; kd.angle=2*math.atan(FEN/2/PP); kd.clip_start=.01
r=S.render; r.film_transparent=IS=="kare"
KS=KES if IS=="kare" else (-FEN*BR/2,FEN*BR/2,*FK)
gx=KS[1]-KS[0]; gy=KS[3]-KS[2]; tam=FEN*BR if IS=="fon" or KIP=="yatay" else 1.96; kd.angle=2*math.atan(tam/BR/2/PP); r.resolution_x=round(EN*tam/gx); yb=2*max(abs(KS[2]),abs(KS[3])); r.resolution_y=round(r.resolution_x*yb/tam)
if r.resolution_y>r.resolution_x: kd.sensor_fit="HORIZONTAL"
r.use_border=r.use_crop_to_border=True; r.border_min_x=.5+KS[0]/tam; r.border_max_x=.5+KS[1]/tam; r.border_max_y=.5-KS[2]/yb; r.border_min_y=.5-KS[3]/yb
# ---------------------------------------------------------------- ışık: kameraya bağlı, her çekmecede aynı
w=bpy.data.worlds.new("d"); S.world=w; bg=next(x for x in w.node_tree.nodes if x.type=="BACKGROUND"); bg.inputs[0].default_value=(.60,.47,.42,1); bg.inputs[1].default_value=.12
O=V((CX,FY,CZ))
def alan(kay,hed,guc,en,by,renk):
    a=bpy.data.lights.new("a","AREA"); a.shape="RECTANGLE"; a.size,a.size_y=en*Q,by*Q; a.energy=guc*Q*Q; a.color=renk; o=bpy.data.objects.new("a",a); S.collection.objects.link(o); o.location=O+V(kay)*Q; o.rotation_euler=((O+V(hed)*Q)-o.location).to_track_quat("-Z","Y").to_euler()
alan((-.62,-.95,.92),(0,-.15,0),15,.34,.26,(1,.80,.58)); alan((.95,-.75,.35),(0,-.15,0),2.6,.5,.7,(1,.60,.46)); alan((.10,-.30,.95),(0,-.15,.05),3.0,.7,.10,(1,.78,.52))
if IS=="kare":
    t=KARE[int(NO)]
    # gölge düşen düzlem: dolabın yüzü, ortası delik
    bm=bmesh.new(); X=2.2
    for a_ in((-X,-W-.003,-X,X),(W+.003,X,-X,X),(-W-.003,W+.003,H+.003,X),(-W-.003,W+.003,-X,-H-.003)):
        a_=[u*Q if abs(u)<X else u for u in a_]
        v=[bm.verts.new((xx,0,zz)) for xx,zz in((a_[0],a_[2]),(a_[1],a_[2]),(a_[1],a_[3]),(a_[0],a_[3]))]; bm.faces.new(v)
    pl=nesne("golge",bm,KARANLIK,(CX,FY+.0017*k,CZ)); pl.is_shadow_catcher=True
    # göz: çekmecenin içinden çıktığı karanlık
    if t>0:
        for a_ in[[u*Q for u in g_] for g_ in((-W-.004,W+.004,H+.0005,H+.003),(-W-.004,W+.004,-H-.003,-H-.0005),(-W-.004,-W-.0008,-H,H),(W+.0008,W+.004,-H,H))]: kutu("goz",CX+a_[0],CX+a_[1],CZ+a_[2],CZ+a_[3],-.010*k,.45*Q,KARANLIK,0)
        kutu("gozd",CX-(W+.004)*Q,CX+(W+.004)*Q,CZ-(H+.004)*Q,CZ+(H+.004)*Q,.44*Q,.45*Q,KARANLIK,0)
    dt=.0085; S.frame_start,S.frame_end=0,2; 
    k0=cekmece(t)
    if 0<int(NO)<56:   # hareket bulanıklığı: kök ve çekilen fiş
        k1=konum(t+dt); kd0=k0.location.copy()
        k0.location.y=FY-konum(t-dt)*Q; k0.keyframe_insert("location",frame=0); k0.location.y=FY-k1*Q; k0.keyframe_insert("location",frame=2)
        for o in FISO:
            z=o.location.z; o.location.z=z+(yuksel(t-dt)-yuksel(t))*HK*1.02; o.keyframe_insert("location",frame=0); o.location.z=z+(yuksel(t+dt)-yuksel(t))*HK*1.02; o.keyframe_insert("location",frame=2)
        S.frame_set(1); r.use_motion_blur=True; r.motion_blur_shutter=1.0
else:
    fnt=bpy.data.fonts.load(B+"/ebg.ttf"); mu=duz("murekkep",(.030,.012,.009),.7); mb=duz("murb",(.16,.008,.022),.7)
    for n,ad in enumerate(ARAC):
        if n==SEC: continue
        i,j=n%COL,n//COL; cu=bpy.data.curves.new(ad,"FONT"); cu.body=ad; cu.font=fnt; cu.size={"yatay":.0255,"tablet":.0245,"dikey":.054}[KIP]; cu.align_x="CENTER"; cu.align_y="CENTER"; cu.space_line=.78
        o=bpy.data.objects.new(ad,cu); S.collection.objects.link(o); cu.materials.append(mb if n==17 else mu); o.rotation_euler=(math.pi/2,0,0); o.location=(X0+(i+.5)*CW,-.0199*k,Z1-(j+.5)*CH+LZ*Q)
    kd.dof.use_dof=True; kd.dof.focus_distance=(ko.location-(O+V((0,-Dm*.8,0)))).dot(-ge)*-1 if False else abs((ko.location-(O)).dot(ge)); kd.dof.aperture_fstop=2.4*Q
    # gözün içi
    kutu("goz",CX-W*Q-.01,CX+W*Q+.01,CZ-H*Q-.01,CZ+H*Q+.01,.074*k,.0745*k,KARANLIK,0)
    # taban altı ve yan duvar karede boş kalmasın
r.engine="CYCLES"; c=S.cycles; c.device="CPU"; c.samples=ORN; c.use_denoising=True; c.use_adaptive_sampling=True; c.adaptive_threshold=.025; c.max_bounces=5; c.diffuse_bounces=3; c.glossy_bounces=3; c.sample_clamp_indirect=4
S.view_settings.view_transform="AgX"; S.view_settings.look="AgX - Medium High Contrast"; S.view_settings.exposure=.35; r.image_settings.file_format="PNG"; r.image_settings.color_mode="RGBA" if IS=="kare" else "RGB"; r.filepath=CIK; bpy.ops.render.render(write_still=True)
