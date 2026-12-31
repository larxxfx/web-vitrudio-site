"""python masa.py yatay|dikey|lup|kalem|album <px> <ornek> <cikis>   1 birim = 1 cm, kamera tepeden"""
import sys; sys.path.insert(0,'/root/oda'); from lib import *; from mathutils import noise; from math import *
MOD,PX,ORN,CIK=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]; D_='/root/yeni/dugun/doku/'
s=ac(); r=s.render
# şerit yerleri: (merkez x, merkez y, açı derece) sahne: yatay 50.8x25.4 (sağ kenar x=0, y yukarı), dikey 12.2x25.6
YAT=[(-12.95,10.32,-.35),(-12.55,6.24,.28),(-13.1,2.16,-.18),(-12.7,-1.95,.42),(-13.0,-6.08,-.3),(-12.6,-10.2,.2)]
DIY=[(-3.98,-.55,.25),(0.02,-.25,-.3),(3.98,-.8,.2)]
def fmal(ad):
    m=bpy.data.materials.new('film'); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); N=nt.nodes.new; L=nt.links.new
    t=N('ShaderNodeTexImage'); t.image=bpy.data.images.load(D_+ad+'.png'); t.interpolation='Cubic'; k=N('ShaderNodeTexImage'); k.image=bpy.data.images.load(D_+ad+'-m.png'); k.image.colorspace_settings.name='Non-Color'
    tr=N('ShaderNodeBsdfTransparent'); L(t.outputs[0],tr.inputs[0]); g=N('ShaderNodeBsdfGlossy'); g.inputs['Roughness'].default_value=.16; g.inputs[0].default_value=(1,1,1,1)
    fr=N('ShaderNodeFresnel'); fr.inputs[0].default_value=1.5; mm=N('ShaderNodeMath'); mm.operation='MULTIPLY'; mm.inputs[1].default_value=.9; L(fr.outputs[0],mm.inputs[0])
    m1=N('ShaderNodeMixShader'); L(mm.outputs[0],m1.inputs[0]); L(tr.outputs[0],m1.inputs[1]); L(g.outputs[0],m1.inputs[2])
    bos=N('ShaderNodeBsdfTransparent'); m2=N('ShaderNodeMixShader'); L(k.outputs[0],m2.inputs[0]); L(m1.outputs[0],m2.inputs[1]); L(bos.outputs[0],m2.inputs[2]); o=N('ShaderNodeOutputMaterial'); L(m2.outputs[0],o.inputs[0]); return m
def serit(ad,x,y,a,w,h,sd):
    """hafif kıvrık film"""
    uz=w>h; nx,ny=(160,16) if uz else (16,160); bm=bmesh.new(); uv=bm.loops.layers.uv.new(); V=[]
    for j in range(ny+1):
        for i in range(nx+1):
            u,v=i/nx-.5,j/ny-.5; b,e=(u,v) if uz else (v,u); z=.05+.42*max(0,abs(b*2)-.45)**2.2*(1 if (b>0)^(sd%2) else .55)+.16*(1-(2*e)**2)*(.6+.4*sin(b*9+sd*2))+.05*noise.noise(Vector((b*7,sd*3,0))); V.append((bm.verts.new((u*w,v*h,z)),(u+.5,v+.5)))
    for j in range(ny):
        for i in range(nx):
            q=[V[j*(nx+1)+i],V[j*(nx+1)+i+1],V[(j+1)*(nx+1)+i+1],V[(j+1)*(nx+1)+i]]; f=bm.faces.new([p[0] for p in q])
            for l,p in zip(f.loops,q): l[uv].uv=p[1]
    return bmob(bm,fmal(ad),(x,y,0),(0,0,radians(a)))
def isikli(x0,x1,y0,y1,guc=1.0):
    """buzlu akrilik: kendinden ışıklı, kenara doğru hafif düşer"""
    me=bpy.data.meshes.new('a'); me.from_pydata([(x0,y0,0),(x1,y0,0),(x1,y1,0),(x0,y1,0)],[],[(0,1,2,3)]); m=bpy.data.materials.new('akrilik'); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(.42,.42,.41,1); b.inputs['Roughness'].default_value=.35
    tc=nt.nodes.new('ShaderNodeTexCoord'); sx=nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(tc.outputs['Object'],sx.inputs[0])
    def rampa(ek,a,b_): # kenarda .8 ortada 1
        n=nt.nodes.new('ShaderNodeMapRange'); n.interpolation_type='SMOOTHSTEP'; n.inputs[1].default_value=a; n.inputs[2].default_value=b_; n.inputs[3].default_value=.72; n.inputs[4].default_value=1; nt.links.new(sx.outputs[ek],n.inputs[0]); return n.outputs[0]
    L=[rampa(0,x0-.5,x0+4.5)]+([rampa(1,y1+.5,y1-4)] if MOD=='dikey' else []); c=L[0]
    for q in L[1:]: k=nt.nodes.new('ShaderNodeMath'); k.operation='MULTIPLY'; nt.links.new(c,k.inputs[0]); nt.links.new(q,k.inputs[1]); c=k.outputs[0]
    k=nt.nodes.new('ShaderNodeMath'); k.operation='MULTIPLY'; nt.links.new(c,k.inputs[0]); k.inputs[1].default_value=guc; nt.links.new(k.outputs[0],b.inputs['Emission Strength']); b.inputs['Emission Color'].default_value=(1,.985,.95,1)
    return ob(me,m,yum=False)
def kam(w,h,cx=0,cy=0,boy=140,delta=0):
    c=bpy.data.cameras.new('k'); o=bpy.data.objects.new('k',c); s.collection.objects.link(o); s.camera=o; o.location=(cx,cy,boy); c.sensor_width=36; c.sensor_fit='HORIZONTAL'; c.lens=36*boy/w; c.clip_end=500; r.resolution_x=PX; r.resolution_y=round(PX*h/w); return o
def cek_(tm='Standard',poz=0,saydam=False,look='None'):
    r.image_settings.file_format='PNG'; r.image_settings.color_mode='RGBA' if saydam else 'RGB'; r.film_transparent=saydam; r.filepath=CIK; C=s.cycles; C.samples=ORN; C.use_denoising=True; C.denoiser='OPENIMAGEDENOISE'; C.max_bounces=10; C.transparent_max_bounces=24; C.sample_clamp_indirect=6
    s.view_settings.view_transform=tm; s.view_settings.look=look; s.view_settings.exposure=poz; bpy.ops.render.render(write_still=True)
CERC=lambda: mal('#1a1a1b',.42,.0,kat=.15,kabart=.12,olcek=9)
MASA=lambda: dugum('#2b2623','#120f0e','ahsap',.16,.62,.0,rot=1)
def kaset(x,y,a,z=0):
    """135 film kaseti, yan yatık"""
    et=bpy.data.materials.new('et'); et.use_nodes=True; nt=et.node_tree; b=nt.nodes['Principled BSDF']; t=nt.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(D_+'etiket.png'); nt.links.new(t.outputs[0],b.inputs['Base Color']); b.inputs['Roughness'].default_value=.28; b.inputs['Metallic'].default_value=.25; b.inputs['Coat Weight'].default_value=.4
    n0=set(s.collection.objects); bm=bmesh.new(); uv=bm.loops.layers.uv.new(); n=128; R=1.24; H_=3.9
    for i in range(n):
        A,B=2*pi*i/n,2*pi*(i+1)/n; f=bm.faces.new([bm.verts.new((R*cos(q),R*sin(q),h)) for q,h in((A,-H_/2),(B,-H_/2),(B,H_/2),(A,H_/2))])
        for l,c in zip(f.loops,((i/n+.065,0),((i+1)/n+.065,0),((i+1)/n+.065,1),(i/n+.065,1))): l[uv].uv=c
    bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-5); bmob(bm,et)
    SI=mal('#0c0c0d',.32); CE=mal('#b9bbbd',.3,1)
    for g in(-1,1): donel(CE,0,0,0,[(0,g*1.9),(1.27,g*1.9),(1.3,g*1.95),(1.3,g*2.06),(1.24,g*2.12),(.75,g*2.1),(.7,g*2.02),(0,g*2.02)])
    donel(SI,0,0,0,[(0,2.0),(.62,2.0),(.62,2.62),(.56,2.7),(.42,2.7),(.4,2.3),(0,2.3)]); donel(SI,0,0,0,[(0,-2.0),(.55,-2.0),(.55,-2.22),(0,-2.22)])
    # filmin çıktığı dudak
    kutu(SI,1.35,0,-1.9,.62,.22,3.8,.05); fl=mal('#2b2724',.22,kat=.4)
    bm=bmesh.new(); V=[]
    for i in range(41):
        t=i/40; X=1.5+3.4*t; Y=-.95*(t**1.4)+.0; V.append([bm.verts.new((X,Y+.0*k,k*1.75)) for k in(-1,-.5,0,.5,1)])
    for p,q in zip(V,V[1:]): [bm.faces.new((p[i],p[i+1],q[i+1],q[i])) for i in range(4)]
    if z==0: bmob(bm,fl)
    else: bm.free()
    k=bpy.data.objects.new('k',None); s.collection.objects.link(k)
    for o in s.collection.objects:
        if o not in n0 and o is not k and o.parent is None: o.parent=k
    k.location=(x,y,-2.0+1.26); k.rotation_euler=(pi/2,0,radians(a)); return k
if MOD in('yatay','kaset'):
    KX=-26.2; isikli(KX,6,-20,20); MOD=='yatay' and [serit(f'yatay{i}',x,y,a,23.4,3.5,i) for i,(x,y,a) in enumerate(YAT)]
    kutu(CERC(),KX-.7,0,-2,1.4,60,2.28,.12); me=kutu(MASA(),-50,0,-2.6,60,60,.6,0)
    if MOD=='kaset':
        for o in s.collection.objects: o.is_shadow_catcher=True
        kaset(KX-3.95,-8.6,97,1); kaset(KX-3.75,-3.6,84,1)
    a_=isik('AREA',-44,14,17,5200,'#ffe6cc',5,5,hedef=(-32,-5,-2)); a_.visible_glossy=False; b_=isik('AREA',-23,0,10,1100,'#fffaf0',30,3,hedef=(-33,0,-2)); b_.visible_glossy=False; isik('AREA',-37,-1,30,900,'#ffffff',4,16,hedef=(-29,-5,-1)); isik('AREA',10,30,50,2600,'#ffffff',30,16,hedef=(-12,0,0)); s.world.node_tree.nodes['Background'].inputs[1].default_value=.02
    if MOD=='kaset': kam(7,11,-30.0,-6.1); cek_(saydam=True)
    else: kam(50.8,25.4,-25.4,0); cek_()
if MOD=='dikey':
    isikli(-8,8,-30,11.95); [serit(f'dikey{i}',x,y,a,3.5,23.6,i) for i,(x,y,a) in enumerate(DIY)]
    kutu(CERC(),0,11.95+.45,-2,40,.9,2.28,.1); kutu(MASA(),0,20,-2.6,60,16,.6,0)
    isik('AREA',-6,20,22,500,'#ffe9d2',9,9,hedef=(0,12,0)); isik('AREA',10,30,50,2600,'#ffffff',30,16,hedef=(0,0,0)); s.world.node_tree.nodes['Background'].inputs[1].default_value=.02
    kam(12.2,25.6); cek_()
if MOD=='lup':
    s.world.node_tree.nodes['Background'].inputs[1].default_value=.45; R=3.2 # dış yarıçap
    SI=mal('#111112',.38,.3,kat=.2,kabart=.1,olcek=14); CE=mal('#c9cbcc',.2,1,kabart=.02,olcek=30); IC=mal('#050505',.6)
    # tırtıklı dış bilezik
    bm=bmesh.new(); n=720; P=[(3.02,0),(3.2,.12),(3.2,1.55),(3.12,1.66)]; H=[]
    for j,(a,z) in enumerate(P): H.append([bm.verts.new((( a-(.05 if i%8 in(0,1,2) and j in(1,2) else 0))*cos(2*pi*i/n),(a-(.05 if i%8 in(0,1,2) and j in(1,2) else 0))*sin(2*pi*i/n),z)) for i in range(n)])
    for p,q in zip(H,H[1:]): [bm.faces.new((p[i],p[(i+1)%n],q[(i+1)%n],q[i])) for i in range(n)]
    bmob(bm,SI,yum=False)
    donel(SI,0,0,0,[(3.13,1.6),(3.1,1.72),(3.02,1.78),(2.68,1.90),(2.65,1.88),(2.63,1.82)],seg=256)
    donel(CE,0,0,0,[(2.67,1.86),(2.655,1.94),(2.61,1.955),(2.57,1.91),(2.56,1.8)],seg=256)
    donel(IC,0,0,0,[(2.56,1.84),(2.53,1.6),(2.53,.0)],seg=256)
    # yazı, bileziğe oyulmuş beyaz
    f=bpy.data.fonts.load('/root/yeni/dugun/stint.ttf'); BY=mal('#e9e9e6',.6)
    def halkayazi(t,a0,rr,boy):
        A=a0
        for ch in t:
            cu=bpy.data.curves.new('y','FONT'); cu.body=ch if ch!=' ' else 'i'; cu.font=f; cu.size=boy; cu.align_x='CENTER'; cu.align_y='CENTER'; cu.extrude=.03; cu.offset=.004; o=bpy.data.objects.new('y',cu); s.collection.objects.link(o); cu.materials.append(BY); bpy.context.view_layer.update(); g=(o.dimensions.x if ch!=' ' else .1)+.055; A-=g/2/rr; o.location=(rr*cos(A),rr*sin(A),1.85); o.rotation_euler=(0,0,A-pi/2); A-=g/2/rr
            if ch==' ': bpy.data.objects.remove(o)
        return A
    halkayazi('KIRK SEKİZ POZ',radians(122),2.86,.31); halkayazi('BÜYÜTEÇ  3×',radians(-68),2.86,.31)
    # mercek: yalnız yansıma
    m=bpy.data.materials.new('cam'); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); N=nt.nodes.new; tr=N('ShaderNodeBsdfTransparent'); g=N('ShaderNodeBsdfGlossy'); g.inputs['Roughness'].default_value=.06; fr=N('ShaderNodeFresnel'); fr.inputs[0].default_value=1.55; mx=N('ShaderNodeMixShader'); o=N('ShaderNodeOutputMaterial'); nt.links.new(fr.outputs[0],mx.inputs[0]); nt.links.new(tr.outputs[0],mx.inputs[1]); nt.links.new(g.outputs[0],mx.inputs[2]); nt.links.new(mx.outputs[0],o.inputs[0])
    Rk=5.2; donel(m,0,0,0,[(2.56*i/40,1.72+sqrt(Rk*Rk-(2.56*i/40)**2)-sqrt(Rk*Rk-2.56**2)) for i in range(41)],seg=256)
    isik('AREA',-13,15,15,5200,'#ffffff',5,12,hedef=(0,0,1.8)); q_=isik('AREA',12,-6,14,900,'#fff1dd',6,6,hedef=(0,0,1.8)); q_.visible_glossy=False
    kam(6.6,6.6,boy=60); cek_('AgX',.1,True,'AgX - Medium High Contrast')
if MOD=='kalem':
    s.world.node_tree.nodes['Background'].inputs[1].default_value=.16; KI=mal('#b01a1c',.42,kat=.35,kabart=.12,olcek=7); MU=mal('#b51d1c',.6,sss=.1,kabart=.25,olcek=8); KG=mal('#e7e3da',.85,kabart=.25,olcek=12); BY=mal('#ffffff',.5,em=.25)
    g=[]; R=.46; bd=(0,pi/2,0)
    donel(KI,0,0,R,[(0,-8.1),(.40,-8.1),(.455,-8.03),(.46,-7.95),(.46,5.0),(.45,5.03)],bd,128); donel(BY,0,0,R,[(.4615,-6.9),(.4635,-6.88),(.4635,-6.55),(.4615,-6.53)],bd,128)
    # soyulmuş kâğıt basamakları
    for i in range(9): z=5.0+i*.17; q=.452-.026*i; donel(KG,0,0,R,[(q-.03,z-.02),(q,z),(q-.004,z+.17),(q-.03,z+.172)],(0,pi/2,0),96)
    donel(MU,0,0,R,pr([(.235,6.3),(.215,6.7),(.18,7.15),(.115,7.5),(.05,7.62),(0,7.63)]),bd,96)
    boru(mal('#e9e6dd',.9),[(4.95,-.2,.9),(5.4,-.42,.72),(5.9,-.62,.3),(6.5,-.5,.12),(6.9,-.75,.08)],.025,'BEZ')
    f=bpy.data.fonts.load('/root/yeni/dugun/stint.ttf'); cu=bpy.data.curves.new('y','FONT'); cu.body='YAĞLI KALEM  8'; cu.font=f; cu.size=.62; cu.space_character=1.12; cu.align_y='CENTER'; cu.extrude=.001; y=bpy.data.objects.new('y',cu); s.collection.objects.link(y); cu.materials.append(BY); y.location=(-6.1,0,.921)
    isik('AREA',-4,9,9,900,'#ffffff',14,2.2,hedef=(0,0,.4)); isik('AREA',4,-12,8,120,'#ffe9d2',10,4,hedef=(0,0,.4)); kam(16.6,2.0,-.2,0,boy=120); cek_('AgX',.15,True,'AgX - Medium High Contrast')
if MOD=='album':
    s.world.node_tree.nodes['Background'].inputs[1].default_value=.42; w=mal('#f4f4f2',.62,kabart=.05,olcek=30); KP=mal('#141415',.55,kabart=.3,olcek=20,sheen=.2)
    def z(x): # sayfa eğrisi: ortadaki dikişe iner
        a=abs(x); return 1.55-1.35*exp(-a/1.15)+.10*sin(min(1,a/30)*pi)
    kutu(KP,0,0,-.35,62.4,31.6,.35,.12)
    for j in range(9): # sayfa kenarları
        bm=bmesh.new(); V=[]
        for i in range(241):
            x=-30.2-.06*(8-j)+(60.4+.12*(8-j))*i/240; zz=z(x)*(.12+.88*j/8); V.append([bm.verts.new((x,yy,zz)) for yy in(-15.1-.035*(8-j),15.1+.035*(8-j))]+[])
        for p,q in zip(V,V[1:]): bm.faces.new((p[0],q[0],q[1],p[1]))
        bmob(bm,w)
    t_=kutu(mal('#d9dad7',.9),0,0,-.6,300,200,.25,0); t_.is_shadow_catcher=True
    isik('AREA',-60,46,50,52000,'#ffffff',22,22,hedef=(0,0,0)); isik('AREA',50,-10,70,16000,'#ffffff',50,50,hedef=(0,0,0)); kam(72,39,boy=260); cek_('Standard',-.08,True)
