"""Araç dolabı: kart kataloğu dolabı. Önden ortografik; sayfada çekmeceler bu görüntüden kesilir.
cizim.py YATAY|TABLET|DIKEY kapali|bos|ust|yan EN ORNEK CIKTI"""
import bpy, bmesh, sys, math, json, random, os
from mathutils import Vector as V
DUZEN,HAL,EN,ORN,CIK=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),sys.argv[5]
bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene; R=random.Random(4)
Y=DUZEN!="DIKEY"; T=DUZEN=="TABLET"
# ölçüler: yatayda birim = görüntü yüksekliği, dikeyde = görüntü eni (telefon). z yukarı, ön yüz -y.
if Y and not T: GEN,YUK,COL,SAT=2.4,1.0,6,3; X0,X1=-.79,.79; Z1,Z0=1-.235,1-.86; DX=.83; UST=1-.035; FR=(1-.215,1-.075); TAB=.10
elif T: YUK=1.42; GEN,COL,SAT=1.0,3,6; X0,X1=-.452,.452; Z1,Z0=YUK-.285,.075; DX=.485; UST=YUK-.012; FR=(YUK-.262,YUK-.055); TAB=.1
else: YUK=3.42; GEN,COL,SAT=1.0,2,9; X0,X1=-.462,.462; Z1,Z0=YUK-.80,.17; DX=.50; UST=YUK-.0; FR=(YUK-.76,YUK-.06); TAB=.13
CW,CH=(X1-X0)/COL,(Z1-Z0)/SAT; K=.42 if Y else 1.0 # ayrıntı ölçeği (dikeyde her şey ekranda daha büyük birim)
b=.0115*(1 if Y else 1.7)  # çekmece arası kayıt yarı eni
json.dump({"gen":GEN,"yuk":YUK,"sut":COL,"sat":SAT,"x0":X0+GEN/2,"y0":YUK-Z1,"cw":CW,"ch":CH,"b":b},open(CIK.rsplit(".",1)[0]+".json","w"))
def yeni(ad): m=bpy.data.materials.new(ad); n,l=m.node_tree.nodes,m.node_tree.links; return m,n,l,next(x for x in n if x.type=="BSDF_PRINCIPLED")
def N(n,t,**k):
    x=n.new(t)
    for a,v in k.items():
        if a[0]=="i": x.inputs[int(a[1:]) if a[1:].isdigit() else a[1:].replace("_"," ")].default_value=v
        else: setattr(x,a,v)
    return x
# gerçek ölçekli tahta: 1 birim kaç metre. Doku 1 m x .75 m, dört ayrı tahta (doku/yap.py)
MT={"YATAY":.65,"TABLET":.63,"DIKEY":.41}[DUZEN]; DOKU=os.path.dirname(os.path.abspath(__file__))+"/"
def tahta(ad,dosyalar,yon,ton=(1,1,1),puruz=(.34,.66),cila=.20,oyna=.16,olc=(1.0,.75,4)):
    """yon: damarın aktığı eksen (0 x, 1 y, 2 z). Her parça kendi tahtasından kesilir."""
    m,n,l,B=yeni(ad); M=lambda op,a,b=0,c=0:(lambda x:([l.new(v,x.inputs[i]) if hasattr(v,"links") else setattr(x.inputs[i],"default_value",v) for i,v in enumerate((a,b,c))],x.outputs[0])[1])(N(n,"ShaderNodeMath",operation=op))
    tc=N(n,"ShaderNodeTexCoord"); oi=N(n,"ShaderNodeObjectInfo"); sp=N(n,"ShaderNodeSeparateXYZ"); l.new(tc.outputs["Object"],sp.inputs[0]); q=sp.outputs; r=oi.outputs["Random"]
    fr=lambda k:M("FRACT",M("MULTIPLY",r,k)); boy=q[yon]; en=M("ADD",*[q[i] for i in range(3) if i!=yon])
    kay=.6 if olc[0]==1 else .18; U=M("DIVIDE",M("ADD",M("MULTIPLY",boy,MT),M("ADD",M("MULTIPLY",M("SUBTRACT",fr(37.13),.5),kay),olc[0]/2)),olc[0]); V_=M("ADD",M("DIVIDE",M("MULTIPLY",en,MT),olc[1]),M("ADD",M("DIVIDE",M("ADD",M("FLOOR",M("MULTIPLY",fr(91.7),olc[2])),.5),olc[2]),M("MULTIPLY",M("SUBTRACT",fr(211.3),.5),.05)))
    cb=N(n,"ShaderNodeCombineXYZ"); l.new(U,cb.inputs[0]); l.new(V_,cb.inputs[1]); sec=M("GREATER_THAN",fr(53.9),.5)
    def gor(ek,renk):
        o=[]
        for d in dosyalar:
            t=N(n,"ShaderNodeTexImage",extension="MIRROR"); t.interpolation="Cubic"; t.image=bpy.data.images.load(DOKU+d+ek,check_existing=True); t.image.colorspace_settings.name="sRGB" if renk else "Non-Color"; l.new(cb.outputs[0],t.inputs[0]); o.append(t.outputs[0])
        if len(o)==1: return o[0]
        mx=N(n,"ShaderNodeMix",data_type="RGBA"); l.new(sec,mx.inputs[0]); l.new(o[0],mx.inputs[6]); l.new(o[1],mx.inputs[7]); return mx.outputs[2]
    hs=N(n,"ShaderNodeHueSaturation"); hs.inputs["Saturation"].default_value=.90; mr=N(n,"ShaderNodeMapRange"); mr.inputs["To Min"].default_value=1-oyna; mr.inputs["To Max"].default_value=1+oyna; l.new(fr(17.9),mr.inputs[0]); l.new(mr.outputs[0],hs.inputs["Value"])
    tn=N(n,"ShaderNodeMix",data_type="RGBA",blend_type="MULTIPLY"); tn.inputs[0].default_value=1; tn.inputs[7].default_value=(*ton,1); l.new(gor("-r.png",1),tn.inputs[6]); l.new(tn.outputs[2],hs.inputs["Color"])
    ao=N(n,"ShaderNodeAmbientOcclusion"); ao.inputs["Distance"].default_value=.012*(1 if Y else 2); ao.samples=6; am=N(n,"ShaderNodeMapRange"); am.inputs["From Min"].default_value=.35; am.inputs["From Max"].default_value=.95; am.inputs["To Min"].default_value=.34; l.new(ao.outputs["AO"],am.inputs[0]); ks=N(n,"ShaderNodeMix",data_type="RGBA",blend_type="MULTIPLY"); ks.inputs[0].default_value=.85; l.new(hs.outputs[0],ks.inputs[6]); l.new(am.outputs[0],ks.inputs[7])
    bv=N(n,"ShaderNodeBevel"); bv.samples=4; bv.inputs[0].default_value=.0016*(1 if Y else 2); ge=N(n,"ShaderNodeNewGeometry"); dt=N(n,"ShaderNodeVectorMath",operation="DOT_PRODUCT"); l.new(bv.outputs[0],dt.inputs[0]); l.new(ge.outputs["Normal"],dt.inputs[1]); ken=N(n,"ShaderNodeMapRange"); ken.inputs["From Min"].default_value=.995; ken.inputs["From Max"].default_value=.90; ken.inputs["To Max"].default_value=.42; l.new(dt.outputs["Value"],ken.inputs[0]); knz=N(n,"ShaderNodeTexNoise"); knz.inputs["Scale"].default_value=34; l.new(tc.outputs["Object"],knz.inputs[0])
    as_=N(n,"ShaderNodeMix",data_type="RGBA"); l.new(M("MULTIPLY",ken.outputs[0],knz.outputs[0]),as_.inputs[0]); l.new(ks.outputs[2],as_.inputs[6]); as_.inputs[7].default_value=(.30*ton[0],.165*ton[1],.09*ton[2],1); l.new(as_.outputs[2],B.inputs["Base Color"])
    rr=N(n,"ShaderNodeMapRange"); rr.inputs["From Min"].default_value=.3; rr.inputs["From Max"].default_value=.95; rr.inputs["To Min"].default_value,rr.inputs["To Max"].default_value=puruz; l.new(gor("-p.png",0),rr.inputs[0]); l.new(rr.outputs[0],B.inputs["Roughness"])
    bu=N(n,"ShaderNodeBump"); bu.inputs["Strength"].default_value=.6; bu.inputs["Distance"].default_value=.00030/MT; l.new(gor("-h.png",0),bu.inputs["Height"]); l.new(bv.outputs[0],bu.inputs["Normal"]); l.new(bu.outputs[0],B.inputs["Normal"]); B.inputs["Coat Weight"].default_value=cila; B.inputs["Coat Roughness"].default_value=.16; B.inputs["Specular IOR Level"].default_value=.4; return m
CEVIZ=tahta("ceviz",("cev1","cev2"),0); UZ=dict(olc=(1.6,.4,2)); CEVIZU=tahta("ceviz_uzun",("uzun",),0,**UZ); CEVIZD=tahta("ceviz_dikey",*((("cev1","cev2"),2,(.80,.78,.76)) if Y else (("uzun",),2,(.80,.78,.76))),**({} if Y else UZ)); IC=tahta("ic",("ic",),0,(.62,.56,.52),(.5,.8),.05); YANT=tahta("yan",("ic",),1,(.62,.56,.52),(.5,.8),.05)
def metal(ad,r,p):
    """eski pirinç: ince yönlü çizik, yer yer kararma, köşede birikmiş koyuluk, kenarda parlamış metal"""
    m,n,l,B=yeni(ad); B.inputs["Metallic"].default_value=1; s_=1 if Y else 1/2.1; tc=N(n,"ShaderNodeTexCoord"); oi=N(n,"ShaderNodeObjectInfo"); ky=N(n,"ShaderNodeVectorMath",operation="MULTIPLY_ADD"); ky.inputs[1].default_value=(1,1,1); cb=N(n,"ShaderNodeCombineXYZ"); l.new(oi.outputs["Random"],cb.inputs[0]); l.new(oi.outputs["Random"],cb.inputs[2]); l.new(tc.outputs["Object"],ky.inputs[0]); l.new(cb.outputs[0],ky.inputs[2])
    def nz(olc,det,x=1,z=1):
        mp=N(n,"ShaderNodeMapping"); mp.inputs["Scale"].default_value=(olc*x*s_,olc*s_,olc*z*s_); l.new(ky.outputs[0],mp.inputs[0]); q=N(n,"ShaderNodeTexNoise"); q.inputs["Scale"].default_value=1; q.inputs["Detail"].default_value=det; l.new(mp.outputs[0],q.inputs[0]); return q.outputs[0]
    leke,ciz,ben=nz(75,7),nz(1500,2,.06),nz(620,3)
    cr=N(n,"ShaderNodeValToRGB"); e=cr.color_ramp.elements; e[0].position=.34; e[0].color=(r[0]*.34,r[1]*.29,r[2]*.27,1); e[1].position=.60; e[1].color=(*r,1); l.new(leke,cr.inputs[0])
    ao=N(n,"ShaderNodeAmbientOcclusion"); ao.inputs["Distance"].default_value=.006/s_; mx=N(n,"ShaderNodeMix",data_type="RGBA",blend_type="MULTIPLY"); mx.inputs[0].default_value=.85; l.new(cr.outputs[0],mx.inputs[6]); l.new(ao.outputs["AO"],mx.inputs[7])
    bv=N(n,"ShaderNodeBevel"); bv.samples=4; bv.inputs[0].default_value=.0009/s_; ge=N(n,"ShaderNodeNewGeometry"); dt=N(n,"ShaderNodeVectorMath",operation="DOT_PRODUCT"); l.new(bv.outputs[0],dt.inputs[0]); l.new(ge.outputs["Normal"],dt.inputs[1]); kn=N(n,"ShaderNodeMapRange"); kn.inputs["From Min"].default_value=.99; kn.inputs["From Max"].default_value=.86; kn.inputs["To Max"].default_value=.6; l.new(dt.outputs["Value"],kn.inputs[0]); pk=N(n,"ShaderNodeMix",data_type="RGBA"); l.new(kn.outputs[0],pk.inputs[0]); l.new(mx.outputs[2],pk.inputs[6]); pk.inputs[7].default_value=(.86,.62,.30,1); l.new(pk.outputs[2],B.inputs["Base Color"])
    k1=N(n,"ShaderNodeMix",data_type="FLOAT"); k1.inputs[0].default_value=.45; l.new(leke,k1.inputs[2]); l.new(ciz,k1.inputs[3]); rr=N(n,"ShaderNodeMapRange"); rr.inputs["From Min"].default_value=.32; rr.inputs["From Max"].default_value=.66; rr.inputs["To Min"].default_value=p+.22; rr.inputs["To Max"].default_value=p-.08; l.new(k1.outputs[0],rr.inputs[0]); l.new(rr.outputs[0],B.inputs["Roughness"])
    k2=N(n,"ShaderNodeMix",data_type="FLOAT"); k2.inputs[0].default_value=.5; l.new(ciz,k2.inputs[2]); l.new(ben,k2.inputs[3]); bu=N(n,"ShaderNodeBump"); bu.inputs["Strength"].default_value=.22; bu.inputs["Distance"].default_value=.00022/s_; l.new(k2.outputs[0],bu.inputs["Height"]); l.new(bv.outputs[0],bu.inputs["Normal"]); l.new(bu.outputs[0],B.inputs["Normal"]); return m
PIR=metal("pirinc",(.66,.42,.17),.30)
def duz(ad,c,p=.8,kab=0,olc=90):
    m,n,l,B=yeni(ad); B.inputs["Roughness"].default_value=p; tc=N(n,"ShaderNodeTexCoord"); nz=N(n,"ShaderNodeTexNoise"); nz.inputs["Scale"].default_value=olc; nz.inputs["Detail"].default_value=7; l.new(tc.outputs["Object"],nz.inputs[0]); mr=N(n,"ShaderNodeMapRange"); mr.inputs["To Min"].default_value=.82; mr.inputs["To Max"].default_value=1.12; l.new(nz.outputs[0],mr.inputs[0]); mx=N(n,"ShaderNodeMix",data_type="RGBA",blend_type="MULTIPLY"); mx.inputs[0].default_value=1; mx.inputs[6].default_value=(*c,1); l.new(mr.outputs[0],mx.inputs[7]); l.new(mx.outputs[2],B.inputs["Base Color"])
    if kab: bu=N(n,"ShaderNodeBump"); bu.inputs["Strength"].default_value=kab; bu.inputs["Distance"].default_value=.002; l.new(nz.outputs[0],bu.inputs["Height"]); l.new(bu.outputs[0],B.inputs["Normal"])
    return m
def ortam(w,kat=.45):
    n,l=w.node_tree.nodes,w.node_tree.links; b_=next(x for x in n if x.type=="BACKGROUND"); lp=N(n,"ShaderNodeLightPath"); g=b_.inputs[1].default_value; a=N(n,"ShaderNodeMath",operation="MULTIPLY_ADD"); a.inputs[1].default_value=g*(kat-1); a.inputs[2].default_value=g; l.new(lp.outputs["Is Glossy Ray"],a.inputs[0]); l.new(a.outputs[0],b_.inputs[1])
def kagit(ad,c,lif=1.0):
    """eski kart kâğıdı: lif, ince leke, kenara doğru sararma yok sayılacak kadar az, mat"""
    m,n,l,B=yeni(ad); s_=1 if Y else 1/2.1; B.inputs["Roughness"].default_value=.88; B.inputs["Specular IOR Level"].default_value=.25; tc=N(n,"ShaderNodeTexCoord"); oi=N(n,"ShaderNodeObjectInfo"); va=N(n,"ShaderNodeVectorMath",operation="ADD"); l.new(tc.outputs["Object"],va.inputs[0]); l.new(oi.outputs["Random"],va.inputs[1])
    def nz(olc,det,x=1,dist=0):
        mp=N(n,"ShaderNodeMapping"); mp.inputs["Scale"].default_value=(olc*x*s_,olc*s_,olc*s_); l.new(va.outputs[0],mp.inputs[0]); q=N(n,"ShaderNodeTexNoise"); q.inputs["Scale"].default_value=1; q.inputs["Detail"].default_value=det; q.inputs["Distortion"].default_value=dist; l.new(mp.outputs[0],q.inputs[0]); return q.outputs[0]
    leke,lf,ince=nz(22,5),nz(900,4,.35,1.2),nz(2400,2)
    def gec(v,a,b,c_,d_): r=N(n,"ShaderNodeMapRange"); [setattr(r.inputs[k_],"default_value",q) for k_,q in(("From Min",a),("From Max",b),("To Min",c_),("To Max",d_))]; l.new(v,r.inputs[0]); return r.outputs[0]
    def carp(a,b): x=N(n,"ShaderNodeMath",operation="MULTIPLY"); l.new(a,x.inputs[0]); l.new(b,x.inputs[1]); return x.outputs[0]
    to=carp(carp(gec(leke,.3,.7,.90,1.04),gec(lf,.3,.7,1-.09*lif,1+.05*lif)),gec(oi.outputs["Random"],0,1,.94,1.03)); mx=N(n,"ShaderNodeMix",data_type="RGBA",blend_type="MULTIPLY"); mx.inputs[0].default_value=1; mx.inputs[6].default_value=(*c,1); l.new(to,mx.inputs[7]); l.new(mx.outputs[2],B.inputs["Base Color"])
    ad_=N(n,"ShaderNodeMix",data_type="FLOAT"); ad_.inputs[0].default_value=.4; l.new(lf,ad_.inputs[2]); l.new(ince,ad_.inputs[3]); bu=N(n,"ShaderNodeBump"); bu.inputs["Strength"].default_value=.35*lif; bu.inputs["Distance"].default_value=.0004/s_; l.new(ad_.outputs[0],bu.inputs["Height"]); l.new(bu.outputs[0],B.inputs["Normal"]); return m
KAGIT=kagit("kagit",(.86,.79,.645)); DUVAR=duz("duvar",(.060,.0085,.0155),.78,.22,26); KARANLIK=duz("karanlik",(.012,.005,.004),.9)
def nesne(ad,bm,m,yer=(0,0,0)):
    me=bpy.data.meshes.new(ad); bm.normal_update(); bm.to_mesh(me); bm.free(); o=bpy.data.objects.new(ad,me); o.location=yer; S.collection.objects.link(o); me.materials.append(m); return o
def kutu(ad,x0,x1,z0,z1,y0,y1,m,p=.0015,seg=3):
    bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1); cx,cy,cz=(x0+x1)/2,(y0+y1)/2,(z0+z1)/2
    for v in bm.verts: v.co=(v.co.x*(x1-x0),v.co.y*(y1-y0),v.co.z*(z1-z0))
    if p: bmesh.ops.bevel(bm,geom=bm.edges[:],offset=p,segments=seg,profile=.6,affect="EDGES")
    o=nesne(ad,bm,m,(cx,cy,cz)); [setattr(f,"use_smooth",bool(p)) for f in o.data.polygons]; return o
def pisir(o): # nesne ölçeğini ağa yaz: doku gerçek boyda kalsın
    x,y_,z=o.scale; [setattr(v,"co",(v.co.x*x,v.co.y*y_,v.co.z*z)) for v in o.data.vertices]; o.scale=(1,1,1); return o
def silme(ad,x0,x1,prof,m):  # yatay profil (y,z) listesi, x boyunca
    bm=bmesh.new(); a=[bm.verts.new((x0,y,z)) for y,z in prof]; c=[bm.verts.new((x1,y,z)) for y,z in prof]
    for i in range(len(prof)-1): bm.faces.new((a[i],c[i],c[i+1],a[i+1]))
    bm.faces.new(a[::-1]); bm.faces.new(c); bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:]); return nesne(ad,bm,m)
k=1 if Y else 2.1; D=-.02*k
def yay(y0,z0,y1,z1,ters=False,n=7): # çeyrek yay profil
    r=[]
    for i in range(n+1):
        t=i/n*math.pi/2; s,c=math.sin(t),math.cos(t); r.append((y0+(y1-y0)*(1-c if ters else s),z0+(z1-z0)*(s if ters else 1-c)))
    return r
if HAL in("kapali","bos"):
    kutu("duvar",-3,3,-.5,YUK+.6,.10*k,.12*k,DUVAR,0)
    # gövde: arkalık, yanlar, kayıtlar
    kutu("arka",-DX+.01,DX-.01,.0,UST-.01,.075*k,.08*k,KARANLIK,0)
    for sx in(-1,1): kutu("yan",*(sorted((sx*DX,sx*(X1+b)))),0,UST-.03*k,D,.10*k,CEVIZD,.002*k)
    for i in range(COL+1):
        x=X0+i*CW; kutu("dik",x-b,x+b,Z0-b,Z1+b,-.012*k,.075*k,CEVIZD,.0016*k)
    for j in range(SAT+1):
        for i in range(COL):
            z=Z0+j*CH; x=X0+i*CW; kutu("yatay",x+b-.0005,x+CW-b+.0005,z-b,z+b,-.0105*k,.075*k,CEVIZ,.0014*k)
    f0,f1=FR; kutu("friz",-DX+.004,DX-.004,f0,f1,-.006*k,.05*k,CEVIZU,.001*k)
    # friz çevresi ve kornişler
    o=.012*k
    silme("silme1",-DX-.004,DX+.004,[(.05*k,f0-.021*k),(-.018*k,f0-.021*k)]+yay(-.018*k,f0-.021*k,-.034*k,f0-.010*k)+[(-.034*k,f0-.006*k)]+yay(-.034*k,f0-.006*k,-.010*k,f0+.004*k,True)+[(.05*k,f0+.004*k)],CEVIZU)
    if Y or 1:
        t=min(UST,f1+.04*k); silme("korn",-DX-.022*k,DX+.022*k,[(.05*k,f1-.004*k),(-.012*k,f1-.004*k),(-.012*k,f1+.004*k)]+yay(-.014*k,f1+.004*k,-.046*k,f1+.024*k)+[(-.052*k,f1+.024*k),(-.052*k,t-.006*k)]+yay(-.052*k,t-.006*k,-.046*k,t,True)+[(.05*k,t)],CEVIZU)
    # taban
    silme("silme2",-DX-.004,DX+.004,[(.05*k,Z0-b-.026*k),(-.040*k,Z0-b-.026*k),(-.040*k,Z0-b-.020*k)]+yay(-.040*k,Z0-b-.020*k,-.016*k,Z0-b-.002*k,True)+[(.05*k,Z0-b-.002*k)],CEVIZU)
    kutu("taban",-DX-.002,DX+.002,-.2,Z0-b-.026*k,-.030*k,.05*k,CEVIZU,.002*k)
    if HAL=="kapali":
        for j in range(SAT):
            for i in range(COL):
                x0,x1=X0+i*CW+b,X0+(i+1)*CW-b; z1,z0=Z1-j*CH-b,Z1-(j+1)*CH+b; g=.0014*k; cx,cz=(x0+x1)/2,(z0+z1)/2; oy=R.uniform(-.0008,.0008)*k
                kutu("on%d"%(j*COL+i),x0+g,x1-g,z0+g,z1-g,-.0135*k+oy,.02*k,CEVIZ,.0022*k,4)
                p=.0135*k; bm=bmesh.new(); W,H=(x1-x0)/2-g-p,(z1-z0)/2-g-p; q=.0075*k   # kabarık orta tabla
                a=[bm.verts.new((sx*W,0,sz*H)) for sx,sz in((-1,-1),(1,-1),(1,1),(-1,1))]; c=[bm.verts.new((sx*(W-q),-.0042*k,sz*(H-q))) for sx,sz in((-1,-1),(1,-1),(1,1),(-1,1))]; bm.faces.new(c)
                for t in range(4): bm.faces.new((a[t],a[(t+1)%4],c[(t+1)%4],c[t]))
                bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:]); nesne("tabla%d"%(j*COL+i),bm,CEVIZ,(cx,-.0137*k+oy,cz))
                y=-.018*k+oy; lw,lh=(.100 if T else .080 if Y else .165),(.0275 if Y else .052); lz=cz+(.027 if T else .030 if Y else .040); fr=.0052*k  # etiketlik
                kutu("kart",cx-lw,cx+lw,lz-lh,lz+lh,y-.0008*k,y,KAGIT,0)
                for a_ in((cx-lw-fr,cx+lw+fr,lz+lh-.0006*k,lz+lh+fr),(cx-lw-fr,cx+lw+fr,lz-lh-fr,lz-lh+.0006*k),(cx-lw-fr,cx-lw+.0006*k,lz-lh,lz+lh),(cx+lw-.0006*k,cx+lw+fr,lz-lh,lz+lh)): kutu("cer",*a_,y-.0042*k,y,PIR,.0014*k)
                for sx in(-1,1):   # kulak ve vida
                    bm=bmesh.new(); bmesh.ops.create_cone(bm,cap_ends=True,segments=28,radius1=.0072*k,radius2=.0066*k,depth=.0026*k,matrix=__import__("mathutils").Matrix.Rotation(math.pi/2,4,"X")); nesne("kulak",bm,PIR,(cx+sx*(lw+fr+.003*k),y-.0013*k,lz))
                    bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=20,v_segments=10,radius=.0034*k); vv=nesne("vida",bm,PIR,(cx+sx*(lw+fr+.004*k),y-.0022*k,lz)); vv.scale.y=.5; [setattr(f,"use_smooth",True) for f in vv.data.polygons]
                # çanak kulp
                bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=40,v_segments=24,radius=1); bmesh.ops.delete(bm,geom=[v for v in bm.verts if v.co.y>.02 or v.co.z<-.02],context="VERTS")
                kz=cz-(.046 if T else .050 if Y else .078); kp=nesne("kulp",bm,PIR,(cx,y,kz-.008*k)); kp.scale=(.030*k*(1 if Y else .9),.0165*k,.0205*k); pisir(kp); [setattr(f,"use_smooth",True) for f in kp.data.polygons]; so=kp.modifiers.new("k","SOLIDIFY"); so.thickness=.0018*k; so.offset=-1
                kutu("kulpalt",cx-.034*k*(1 if Y else .9),cx+.034*k*(1 if Y else .9),kz-.0105*k,kz+.0155*k,y-.0012*k,y,PIR,.0010*k)
elif HAL=="ust": # çekmecenin içi, tepeden: x en, y derinlik
    W,L=.118,.34; kutu("taban",-W,W,-.10,-.095,-L,0,IC,0)
    for a in((-W,-W+.009,-L,0),(W-.009,W,-L,0)): kutu("yan",a[0],a[1],-.1,0,a[2]+.013,a[3]-.008,IC,.001)
    kutu("on",-W,W,-.1,.004,-L,-L+.014,CEVIZ,.0012); kutu("ark",-W,W,-.1,0,-.009,0,IC,.001)
    y=-L+.018; i=0
    KR=[duz("kr%d"%q,c,.88,.05,120) for q,c in enumerate(((.78,.70,.54),(.74,.65,.48),(.80,.74,.60),(.70,.62,.47)))]; BO=duz("bordo",(.17,.012,.028),.7,.05); 
    while y<-.016:
        t=R.uniform(.0006,.0013); h=R.uniform(-.0035,0)-.012; ayr=i%19==9
        kt=kutu("k",-W+.012+R.uniform(0,.0014),W-.012-R.uniform(0,.0014),-.09,h+(.006 if ayr else 0),y,y+t,BO if ayr else R.choice(KR),0); kt.rotation_euler.x=R.uniform(-.05,.02)-.05
        y+=t+R.uniform(.0002,.0007); i+=1
elif HAL=="yan":
    kutu("yan",-.17,.17,-.058,.058,0,.01,IC,.001)
w=bpy.data.worlds.new("d"); S.world=w; bg=next(x for x in w.node_tree.nodes if x.type=="BACKGROUND"); bg.inputs[0].default_value=(.62,.50,.46,1); bg.inputs[1].default_value=.16; ortam(w)
def isik(yer,hedef,guc,en,by,renk):
    a=bpy.data.lights.new("a","AREA"); a.shape="RECTANGLE"; a.size,a.size_y=en,by; a.energy=guc; a.color=renk; o=bpy.data.objects.new("a",a); S.collection.objects.link(o); o.location=yer; o.rotation_euler=(V(hedef)-V(yer)).to_track_quat("-Z","Y").to_euler()
kd=bpy.data.cameras.new("k"); ko=bpy.data.objects.new("k",kd); S.collection.objects.link(ko); S.camera=ko; kd.type="ORTHO"; r=S.render
if HAL in("kapali","bos"):
    ko.location=(0,-4,YUK/2); ko.rotation_euler=(math.pi/2,0,0); kd.ortho_scale=max(GEN,YUK); r.resolution_x=EN; r.resolution_y=round(EN*YUK/GEN)
    if T: isik((-1.3,-1.8,YUK+.75),(0,0,YUK*.55),66,1.1,.8,(1,.80,.60)); isik((1.4,-1.4,YUK*.5),(.1,0,YUK*.4),14,.9,1.6,(1,.66,.54)); isik((0,-.42,YUK+.35),(0,.05,YUK*.8),2.0,1.1,.10,(1,.74,.46))
    elif Y: isik((-1.5,-1.55,1.75),(-.05,0,.45),42,.9,.55,(1,.80,.60)); isik((1.7,-1.2,.9),(.2,0,.4),5,.8,1.2,(1,.62,.52)); isik((0,-.42,1.42),(0,.05,.75),2.6,1.5,.10,(1,.74,.46))
    else: isik((-1.6,-2.4,YUK+.9),(0,0,YUK*.62),190,1.4,1.4,(1,.80,.60)); isik((1.6,-2.2,YUK*.4),(0,0,YUK*.35),60,1.2,3.2,(1,.70,.56))
elif HAL=="ust":
    ko.location=(0,-.17,2); kd.ortho_scale=.34; r.resolution_x=EN; r.resolution_y=round(EN*.34/.236); isik((-.5,-.8,.9),(0,-.17,0),9,.5,.4,(1,.82,.62)); bg.inputs[1].default_value=.35
else: ko.location=(0,-2,0); ko.rotation_euler=(math.pi/2,0,0); kd.ortho_scale=.34; r.resolution_x=EN; r.resolution_y=round(EN*.116/.34); isik((-.6,-.9,.8),(0,0,0),8,.5,.4,(1,.82,.62))
r.engine="CYCLES"; c=S.cycles; c.device="CPU"; c.samples=ORN; c.use_denoising=True; c.use_adaptive_sampling=True; c.adaptive_threshold=.02; c.max_bounces=6; c.diffuse_bounces=3; c.glossy_bounces=3; c.sample_clamp_indirect=4
S.view_settings.view_transform="AgX"; S.view_settings.look="AgX - Medium High Contrast"; S.view_settings.exposure=.35; _k=os.environ.get("KES"); r.use_border=r.use_crop_to_border=bool(_k)
if _k: r.border_min_x,r.border_max_x,r.border_min_y,r.border_max_y=map(float,_k.split(","))
r.image_settings.file_format="PNG"; r.filepath=CIK; bpy.ops.render.render(write_still=True)
