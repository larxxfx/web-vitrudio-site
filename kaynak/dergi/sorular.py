"""'Web sitesi yaptırmadan önce' yazısının görseli: ceviz masa, dikişli bordo deri altlık, iki yaprak kâğıt, dolma kalem. sorular.py CIKTI EN BOY ORNEK [acilis|dik|detay]
Parçalar ../satis3b/gercek.py, deri masa.py, ağaç ../dolap/yap.py. Birim metre."""
import sys,os,math,random
B=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,B); [sys.path.append(os.path.normpath(p)) for p in (B+"/../satis3b",os.environ.get("STUDYO",B+"/../../.claude/skills/blender-studyo/scripts"))]
import bpy, numpy as np
from mathutils import Vector as V, noise, Matrix
import studyo as s, malz as z, cihaz as c, dogal as d
CIK,EN,BOY,ORN=sys.argv[1],*map(int,sys.argv[2:5]); sc=s.temiz_sahne(); s.temiz_sahne; import gercek as g
g.N2=os.path.normpath(B+"/../dolap")+"/"   # ağaç dokusu: önce ../dolap/yap.py
R=random.Random(3)
# ceviz masa
mt=g.ahsap_mat("cev2",(.5,.42,0),3,.03,(.52,.80),.6,"#A88C80"); masa=g.duzlem("Masa",1.6,1.2,mt)
# deri
def deri():
    m=bpy.data.materials.new("deri"); n,l=m.node_tree.nodes,m.node_tree.links; Bs=next(x for x in n if x.type=="BSDF_PRINCIPLED"); o=n.new("ShaderNodeTexCoord").outputs["Object"]; k=n.new("ShaderNodeVectorMath"); k.operation="SCALE"; k.inputs[3].default_value=10; l.new(o,k.inputs[0])
    src=open(B+"/masa.py").read(); a=src.index("def mat("); b=src.index("def isik("); ns=dict(bpy=bpy,n=n,l=l,B=Bs,tc=k.outputs[0],V=V,math=math); exec(src[a:b],ns)
    for x in n:
        if x.type=="BUMP": x.inputs["Distance"].default_value*=.1
        if x.type=="BUMP" and abs(x.inputs["Strength"].default_value-.46)<.01: x.inputs["Strength"].default_value=.62
        if x.type=="VALTORGB":
            for e in x.color_ramp.elements: r_,g_,b_,_=e.color; e.color=(r_*.86,g_*.52,b_*.80,1)
    return m
DE=deri(); AW,AH=.560,.400; AX,AY=-.085,.000; AK=.0042
bpy.ops.mesh.primitive_cube_add(size=1); al=bpy.context.object; al.scale=(AW,AH,AK); bpy.ops.object.transform_apply(scale=True); pb=al.modifiers.new("p","BEVEL"); pb.width=.0014; pb.segments=4; s.ata(al,DE); al.location=(AX,AY,AK/2); [setattr(p,"use_smooth",True) for p in al.data.polygons]
# saraç dikişi: 5 mm içeride, iplik iplik, hafif çapraz, deriye gömülü
ip=s.malzeme("iplik","#B99A72",0,.75); N,L,Bs=d.dn(ip); n_=z._nz(N,L,d._ko(N),2600,3); L.new(d._bump(N,L,n_.outputs[0],.5,.0002),Bs.inputs["Normal"])
def ip_(p,q):
    cu=bpy.data.curves.new("dik","CURVE"); cu.dimensions="3D"; cu.bevel_depth=.00042; cu.bevel_resolution=3; sp=cu.splines.new("POLY"); sp.points.add(8)
    for i,t in enumerate(np.linspace(0,1,9)): a=p.lerp(q,t); sp.points[i].co=(a.x,a.y,AK+.00030*(1-abs(2*t-1)**4)-.00025,1)
    o=bpy.data.objects.new("dik",cu); sc.collection.objects.link(o); cu.materials.append(ip)
pay=.0058; X0,X1,Y0,Y1=AX-AW/2+pay,AX+AW/2-pay,AY-AH/2+pay,AY+AH/2-pay; ad=.0044
def sira(a,b):
    y=(b-a); u=y.length; y.normalize(); nr=V((-y.y,y.x,0)); k=int(u/ad)
    for i in range(k): p=a+y*(i*ad+.0004+R.uniform(-1,1)*.00012); ip_(p+nr*.00030,p+y*(ad-.0010)-nr*.00030)
sira(V((X1,Y0,0)),V((X1,Y1,0))); sira(V((X0,Y1,0)),V((X1,Y1,0))); sira(V((X0,Y0,0)),V((X1,Y0,0)))
# kâğıt: 0,17 mm, elle yırtılmış gibi ince düzensiz kenar, köşesi kalkık
KA=g.kagit_mat("Kagit","#F2EADB",None,.30,.10,0)
def yaprak(ad_,w,h,yer,don,kal,mt):
    nx,ny=150,210; f1=R.uniform(0,99)
    def kx(t,k): return .00042*noise.noise(V((t*46,k,f1)))+.00020*noise.noise(V((t*190,k,f1)))
    vs=[]
    for j in range(ny+1):
        v=j/ny
        for i in range(nx+1):
            u=i/nx; x=(u-.5)*w; y=(v-.5)*h; e=lambda t:max(0,1-t/.05)
            x+=kx(v,1)*(-e(u))+kx(v,2)*e(1-u); y+=kx(u,3)*(-e(v))+kx(u,4)*e(1-v)
            q=.0006*noise.noise(V((x*9,y*9,f1)))+.0006; zz=q*min(1,min(u,1-u,v,1-v)*9+.35)*1.0+kal(u,v); vs.append((x,y,zz))
    fs=[(j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i) for j in range(ny) for i in range(nx)]
    o=s._nesne(ad_,vs,fs,yer); g.yumusak(o); o.rotation_euler.z=math.radians(don); so=o.modifiers.new("k","SOLIDIFY"); so.thickness=.00017; so.offset=1; return s.ata(o,mt)
yum=g.yum
yaprak("Alt",.170,.240,(-.075,.012,AK+.0002),2.2,lambda u,v:.0030*yum((u-.72)/.3)*yum((v-.7)/.3),g.kagit_mat("Kagit2","#E9DEC9",None,.30,.10,0))
yaprak("Ust",.170,.240,(-.083,.004,AK+.0016),-3.4,lambda u,v:.0085*yum((u-.66)/.40)**1.7*yum((.24-v)/.30)**1.5+.0022*yum((.25-u)/.3)*yum((v-.7)/.3),KA)
bpy.context.view_layer.update()
KL_=g.kalem(); [setattr(o,"hide_viewport",True) for o in KL_]; bpy.context.view_layer.update(); g.yatir(KL_,(-.062,-.034),(.030,.066)); [setattr(o,"hide_viewport",False) for o in KL_]
# ışık: öğleden sonra, soldan alçak güneş; dal gölgesi yalnız köşede
w=sc.world; w.use_nodes=True; N,L=w.node_tree.nodes,w.node_tree.links; bg=next(x for x in N if x.type=="BACKGROUND"); e=N.new("ShaderNodeTexEnvironment"); e.image=bpy.data.images.load(bpy.utils.system_resource("DATAFILES")+"/studiolights/world/interior.exr"); L.new(e.outputs[0],bg.inputs[0]); bg.inputs[1].default_value=.50
yon=V((-.66,.44,.60)).normalized(); gd=bpy.data.lights.new("gunes","SUN"); gd.energy=4.6; gd.angle=math.radians(.9); gd.color=s.renk("#FFE4C6")[:3]; go=bpy.data.objects.new("gunes",gd); sc.collection.objects.link(go); go.rotation_euler=yon.to_track_quat("Z","Y").to_euler()
kr=s.malzeme("Golge","#17120F",0,1); e1=V((0,0,1)).cross(yon).normalized(); e2=yon.cross(e1).normalized()
for k_,pts in enumerate((((-.30,.20),(-.20,.155),(-.11,.135),(-.02,.140)),)):
    for q in d.dal([V((*p,0))+yon*(.38+.05*k_)+e2*.012*math.sin(i*2) for i,p in enumerate(pts)],10,0,.0018,31+k_,1.15): q.visible_camera=q.visible_glossy=q.visible_diffuse=False
OD=(.0,-.005,.012)
if "acilis" in sys.argv: d.kamera((-.046,-.58,.90),(-.046,-.034,0),116,10,OD,EN,BOY)      # derginin açılış sayfası: yazı altta
elif "dik" in sys.argv: d.kamera((-.040,-.58,.90),(-.040,-.046,0),112,10,OD,EN,BOY)         # telefonda açılış
elif "detay" in sys.argv: d.kamera((.05,-.36,.40),(-.022,.004,.010),100,9,(-.045,-.018,.014),EN,BOY)
else: d.kamera((.004,-.52,.90),(.004,.006,0),88,10,OD,EN,BOY)
sc.render.resolution_x,sc.render.resolution_y=EN,BOY; s.render_ayar(EN,BOY,ORN,"AgX - Medium High Contrast"); cy=sc.cycles; cy.max_bounces=8; cy.adaptive_threshold=.015; cy.sample_clamp_indirect=6; cy.caustics_reflective=cy.caustics_refractive=False; sc.view_settings.exposure=float(os.environ.get("POZ","-.06")); print(s.render(CIK))
