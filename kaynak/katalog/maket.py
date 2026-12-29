import sys,math,random; import bpy,bmesh
from mathutils import Vector,noise
W=int(sys.argv[1]); ORN=int(sys.argv[2]); KAT=sys.argv[3].split(',') if len(sys.argv)>3 else ['arsa','zemin','ust','cati','on']
random.seed(4)
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene
def lin(h): return tuple(((int(h[i:i+2],16)/255+.055)/1.055)**2.4 for i in(1,3,5))+(1,)
def mal(ad,h,p=.8,doku=0,damar=False,met=0):
    m=bpy.data.materials.new(ad); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=lin(h); b.inputs['Roughness'].default_value=p; b.inputs['Metallic'].default_value=met
    if damar:
        t=nt.nodes.new('ShaderNodeTexCoord'); mp=nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1.2,14,14); n=nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=1.4; n.inputs['Detail'].default_value=8
        r=nt.nodes.new('ShaderNodeValToRGB'); c=lin(h); r.color_ramp.elements[0].color=tuple(x*.62 for x in c[:3])+(1,); r.color_ramp.elements[1].color=tuple(min(1,x*1.25) for x in c[:3])+(1,); r.color_ramp.elements[0].position=.3; r.color_ramp.elements[1].position=.7
        nt.links.new(t.outputs['Object'],mp.inputs['Vector']); nt.links.new(mp.outputs['Vector'],n.inputs['Vector']); nt.links.new(n.outputs['Fac'],r.inputs['Fac']); nt.links.new(r.outputs['Color'],b.inputs['Base Color'])
    return m
BEYAZ=mal('beyaz','#F2F1EC'); ZEM=mal('zem','#E3E1D9'); AHS=mal('ahsap','#C68A4E',.6,damar=True); KON=mal('kontra','#D9B98A',.7,damar=True); CAMM=mal('cam','#BBD6E4',.08); SU=mal('su','#3E8FB8',.05); KOYU=mal('koyu','#22303E',.35); YES=mal('yesil','#8FA76B',.95); KIR=mal('kir','#E4502B',.6)
kol={}
def yeni(ad):
    c=bpy.data.collections.new(ad); sc.collection.children.link(c); kol[ad]=c; return c
def ekle(ad,bm,m,kat,pah=0,puruz=False):
    me=bpy.data.meshes.new(ad); bm.to_mesh(me); bm.free(); o=bpy.data.objects.new(ad,me); me.materials.append(m); kol[kat].objects.link(o)
    if pah: b=o.modifiers.new('p','BEVEL'); b.width=pah; b.segments=2; b.limit_method='ANGLE'
    if puruz:
        for p in me.polygons: p.use_smooth=True
    return o
def kutu(kat,x0,y0,z0,x1,y1,z1,m=BEYAZ,pah=.015):
    bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1); 
    for v in bm.verts: v.co=Vector(((x0+x1)/2+v.co.x*(x1-x0),(y0+y1)/2+v.co.y*(y1-y0),(z0+z1)/2+v.co.z*(z1-z0)))
    return ekle('k',bm,m,kat,pah)
def duvar(kat,x0,y0,x1,y1,z,h,bos=(),k=.22,m=BEYAZ,cam=True):
    """Duvar: bos = [(başlangıç,bitiş,alt,üst)] duvar boyunca metre"""
    L=math.hypot(x1-x0,y1-y0); yat=abs(x1-x0)>abs(y1-y0)
    def par(a,b,za,zb,mm=m,kk=k):
        if b-a<.01 or zb-za<.01: return
        if yat: kutu(kat,x0+a,y0-kk/2,za,x0+b,y0+kk/2,zb,mm)
        else: kutu(kat,x0-kk/2,y0+a,za,x0+kk/2,y0+b,zb,mm)
    s=0
    for a,b,al,us in sorted(bos):
        par(s,a,z,z+h); par(a,b,z,z+al); par(a,b,z+us,z+h)
        if cam and al<.05 and us>2: 
            par(a,b,z+al,z+us,CAMM,.04)
            n=max(1,round((b-a)/1.2))
            for i in range(n+1): c=a+(b-a)*i/n; par(max(a,c-.035),min(b,c+.035),z+al,z+us,KOYU,.08)
        elif cam and al>.05: par(a,b,z+al,z+us,CAMM,.04)
        s=b
    par(s,L,z,z+h)
def kure(kat,x,y,z,r,m,ez=1):
    bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=4,radius=r); o=Vector((x*3,y*3,z))
    for v in bm.verts: n=1+.16*noise.noise(v.co*2.2/r+o)+.06*noise.noise(v.co*7/r+o); v.co=Vector((x+v.co.x*n,y+v.co.y*n,z+v.co.z*n*ez))
    return ekle('kure',bm,m,kat,0,True)
def boru(kat,x,y,z0,z1,r,m):
    bm=bmesh.new(); bmesh.ops.create_cone(bm,cap_ends=True,segments=20,radius1=r,radius2=r*.8,depth=z1-z0); 
    for v in bm.verts: v.co+=Vector((x,y,(z0+z1)/2))
    return ekle('boru',bm,m,kat,0,True)
def agac(kat,x,y,z,h,r):
    boru(kat,x,y,z,z+h,.07,AHS); kure(kat,x,y,z+h,r,BEYAZ,.95)
def insan(kat,x,y,z,m=KOYU): boru(kat,x,y,z,z+1.35,.16,m); kure(kat,x,y,z+1.58,.15,m)
for a in ('arsa','zemin','ust','cati','on'): yeni(a)
# --- arsa: eş yükselti katmanları
def plaka(z0,z1,fn,m):
    bm=bmesh.new(); N=160; al=[];us=[]
    for i in range(N):
        a=2*math.pi*i/N; x,y=fn(a); al.append(bm.verts.new((x,y,z0))); us.append(bm.verts.new((x,y,z1)))
    bm.faces.new(us); bm.faces.new(al[::-1])
    for i in range(N): bm.faces.new((al[i],al[(i+1)%N],us[(i+1)%N],us[i]))
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces); return ekle('plaka',bm,m,'arsa',.02)
def kare(cx,cy,ax,ay,n,dal,t):
    def f(a):
        c,s=math.cos(a),math.sin(a); r=(abs(c/ax)**n+abs(s/ay)**n)**(-1/n); r*=1+dal*noise.noise(Vector((c*1.6,s*1.6,t))); return cx+c*r,cy+s*r
    return f
plaka(-1.9,-1.45,kare(7,4.6,14.6,12.2,7,.0,1),KON)
plaka(-1.45,-1.0,kare(7,5.2,13.2,11.0,4,.12,2),BEYAZ); plaka(-1.0,-.5,kare(7,6.0,11.9,9.4,4,.12,5),BEYAZ); plaka(-.5,-.05,kare(7,6.2,10.6,7.9,4.5,.07,9),BEYAZ)
# arkadaki yükselen katmanlar
for i in range(4): plaka(-.05+i*.55,.5+i*.55,kare(6.2-i*.4,14.6+i*.55,10.6-i*1.5,3.0-i*.55,3,.16,20+i),BEYAZ)
for i in range(6): kutu('arsa',11.2,-1.2-i*1.05,-.5-i*.16,12.7,-.35-i*1.05,-.42-i*.16,ZEM)
agac('arsa',-2.4,9.5,-.05,2.6,1.35); agac('arsa',-1.6,12.3,.5,2.4,1.1); agac('arsa',3.5,13.6,1,2.6,1.5); agac('arsa',8.4,13.4,1,2.3,1.2); agac('arsa',12.6,13.0,.5,2.9,1.45); agac('arsa',16.4,9.4,-.05,2.6,1.3); agac('arsa',16.9,5.4,-.5,2.1,1.0)
# --- zemin kat
K='zemin'; kutu(K,-.3,-.3,-.05,14.3,10.3,.12,ZEM)
kutu(K,.1,.1,.12,4.9,9.9,.16,KON); kutu(K,4.9,5.1,.12,13.9,9.9,.16,KON)
h=2.75;z=.12
duvar(K,0,10,14,10,z,h,[(1.2,2.6,.9,2.2),(6.2,8.6,1.5,2.2),(11,12.6,.9,2.2)]); duvar(K,0,0,0,10,z,h,[(1.2,3.6,0,2.4),(6.6,8.2,.9,2.2)]); duvar(K,0,0,5,0,z,h,[(1.0,4.0,0,2.4)]); duvar(K,14,5,14,10,z,h,[(1.2,3.8,0,2.4)])
duvar(K,5,0,5,5,z,h,[(.5,4.5,0,2.4)]); duvar(K,5,5,14,5,z,h,[(.5,4.4,0,2.4),(5.0,8.4,0,2.4)])
duvar(K,5,5.0,5,10,z,h,[(1.2,3.0,0,2.5)],.14,cam=False); duvar(K,0,4.6,5,4.6,z,h,[(3.6,4.6,0,2.2)],.14,cam=False); duvar(K,10.6,5,10.6,10,z,h,[(.6,1.6,0,2.2)],.14,cam=False)
# avlu
kutu(K,5.2,.0,.12,13.8,4.8,.15,ZEM); kutu(K,8.6,.7,.10,13.0,2.5,.165,SU,0)
duvar(K,5,0,14,0,.12,.7,[(6.2,7.7,0,.7)],.2,cam=False); duvar(K,14,0,14,5,.12,.7,(),.2)
agac(K,6.7,2.0,.12,2.5,1.05)
for i in range(4): kutu(K,9.2+i*.95,3.3,.15,9.95+i*.95,4.4,.32,AHS)
# mobilya
kutu(K,1.0,1.2,.16,1.9,3.8,.55,KIR); kutu(K,.75,1.2,.16,1.05,3.8,.95,KIR); kutu(K,2.5,1.9,.16,3.5,3.1,.42,AHS)
kutu(K,6.6,7.0,.62,9.0,8.0,.72,AHS); [boru(K,x,y,.16,.62,.05,KOYU) for x in(6.8,8.8) for y in(7.2,7.8)]
for x in(6.9,7.6,8.3): kutu(K,x,6.3,.16,x+.45,6.75,.6,BEYAZ); kutu(K,x,8.25,.16,x+.45,8.7,.6,BEYAZ)
kutu(K,5.3,9.2,.16,10.2,9.8,1.05,BEYAZ); kutu(K,5.3,9.2,1.05,10.2,9.8,1.1,KOYU)
kutu(K,11.4,7.0,.16,13.4,9.0,.6,BEYAZ,.05); kutu(K,11.4,8.6,.6,13.4,9.0,.78,BEYAZ,.05)
for i in range(11): kutu(K,1.0+i*.3,8.4,.16,1.3+i*.3,9.7,.16+.24*(i+1),AHS)
insan(K,7.9,3.4,.15); insan(K,9.0,3.0,.15,KIR)
# --- üst kat
K='ust'; z=3.0; kutu(K,-.35,-.35,2.87,5.2,5.2,3.05,BEYAZ); kutu(K,-.35,4.7,2.87,14.35,10.35,3.05,BEYAZ)
kutu(K,.0,.0,3.05,4.85,4.6,3.1,KON)
for a in((-.2,-.2,5.05,-.12),(-.2,-.2,-.12,4.7),(4.97,-.2,5.05,4.7)): kutu(K,a[0],a[1],3.05,a[2],a[3],4.05,CAMM,0)
kutu(K,9.6,5.1,3.05,14.0,10.0,3.16,YES); kutu(K,.1,4.9,3.05,9.3,9.9,3.1,KON)
h=2.6; z=3.05
duvar(K,0,10,9.4,10,z,h,[(1.0,2.4,.9,2.1),(5.0,6.2,.9,2.1)]); duvar(K,0,4.8,0,10,z,h,[(1.6,3.4,.9,2.1)]); duvar(K,9.4,4.8,9.4,10,z,h,[(1.0,3.6,0,2.3)]); duvar(K,0,4.8,9.4,4.8,z,h,[(.7,4.2,0,2.35),(5.4,8.6,.7,2.1)])
duvar(K,4.7,4.8,4.7,10,z,h,[(2.6,3.5,0,2.1)],.14,cam=False); duvar(K,4.7,7.7,9.4,7.7,z,h,[(.6,1.5,0,2.1)],.14,cam=False)
kutu(K,1.2,7.2,3.1,3.4,9.4,3.6,BEYAZ,.05); kutu(K,1.2,9.0,3.6,3.4,9.4,3.8,BEYAZ,.05); kutu(K,1.2,7.2,3.6,3.4,8.2,3.66,KIR,.02); kutu(K,6.2,5.6,3.1,8.2,7.2,3.55,BEYAZ,.05); kutu(K,6.2,8.4,3.1,8.4,9.6,3.55,AHS,.02)
for i in range(24): kutu(K,9.52,4.9+i*.21,3.05,9.62,4.98+i*.21,5.65,AHS,0) if not 1<i*.21+.1<3.7 else None
insan(K,2.4,2.6,3.1)
kutu(K,1.0,.8,3.1,2.8,1.6,3.45,AHS)
# --- çatı
K='cati'; kutu(K,-.7,4.1,5.67,10.1,10.7,5.9,BEYAZ,.03); kutu(K,-.35,4.45,5.9,9.75,10.35,5.98,ZEM)
for i in range(3):
    for j in range(2): 
        o=kutu(K,-.85,-.55,0,.85,.55,.06,KOYU,.0); o.location=(1.2+i*1.9,8.9-j*1.35,6.25); o.rotation_euler=(math.radians(-18),0,0)
        kutu(K,.45+i*1.9,8.75-j*1.35,5.98,1.95+i*1.9,8.85-j*1.35,6.2,BEYAZ,0)
kutu(K,7.2,5.6,5.98,8.8,7.2,6.2,BEYAZ); kutu(K,7.35,5.75,6.2,8.65,7.05,6.24,CAMM,0)
boru(K,8.9,9.3,5.9,7.0,.22,BEYAZ)
# --- öndeki ağaçlar
K='on'; agac(K,-3.6,-1.2,-1.0,2.7,1.35); agac(K,-1.5,-3.9,-1.45,2.2,1.05); agac(K,16.0,-1.6,-1.0,2.6,1.25); agac(K,3.0,-3.0,-1.0,1.6,.8); insan(K,12.0,-3.4,-1.0,KIR); insan(K,11.4,-2.9,-1.0)
# --- ışık ve kamera
su=bpy.data.lights.new('g','SUN'); su.energy=3.3; su.angle=.03; su.color=(1,.965,.9); so=bpy.data.objects.new('g',su); so.rotation_euler=Vector((.95,.55,-.95)).to_track_quat('-Z','Y').to_euler(); sc.collection.objects.link(so)
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; b=w.node_tree.nodes['Background']; b.inputs[0].default_value=(.72,.82,1,1); b.inputs[1].default_value=.34
c=bpy.data.cameras.new('k'); co=bpy.data.objects.new('k',c); sc.collection.objects.link(co); sc.camera=co; c.type='ORTHO'; c.ortho_scale=36; hed=Vector((7,4.6,1.4)); y=Vector((.62,-.78,.66)).normalized(); co.location=hed+y*60; co.rotation_euler=(-y).to_track_quat('-Z','Y').to_euler()
sc.render.engine='CYCLES'; sc.cycles.samples=ORN; sc.cycles.use_denoising=True; sc.cycles.max_bounces=5; sc.render.film_transparent=True; sc.render.image_settings.color_mode='RGBA'; sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'; sc.view_settings.exposure=-.12
sc.render.resolution_x=W; sc.render.resolution_y=int(W*.78)
for k in KAT:
    for a,cc in kol.items():
        cc.hide_render=(a!=k) if k!='hepsi' else False
        if k=='arsa' and a in('zemin','ust','cati','on'): cc.hide_render=False
        for o in cc.objects: o.visible_camera=not(k=='arsa' and a!='arsa')
    sc.render.filepath=f'cikti/maket-{k}.png'; bpy.ops.render.render(write_still=True); print(k,flush=True)
bpy.ops.wm.save_as_mainfile(filepath='cikti/maket.blend')
