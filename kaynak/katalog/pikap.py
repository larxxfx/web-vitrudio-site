import sys,math,bpy,bmesh
from mathutils import Vector
W=int(sys.argv[1]); ORN=int(sys.argv[2]); KAT=sys.argv[3].split(',')
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene
def lin(h): return tuple(((int(h[i:i+2],16)/255+.055)/1.055)**2.4 for i in(1,3,5))+(1,)
def mal(ad,h,p=.4,met=0,kat=0,ani=0):
    m=bpy.data.materials.new(ad); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=lin(h); b.inputs['Roughness'].default_value=p; b.inputs['Metallic'].default_value=met; b.inputs['Coat Weight'].default_value=kat; b.inputs['Coat Roughness'].default_value=.06; b.inputs['Anisotropic'].default_value=ani; return m
TUR=mal('turuncu','#D24C08',.35,0,.8); KROM=mal('krom','#D8D8D6',.16,1); KOY=mal('koyu','#191513',.5); FIL=mal('fil','#F3E3BF',.4,0,.4); KEC=mal('kece','#2B211C',.95); ALT=mal('alu','#BDBBB6',.32,1,0,.7)
VIN=mal('vinil','#0B0A0A',.26,0,.35)
nt=VIN.node_tree; tc=nt.nodes.new('ShaderNodeTexCoord'); wv=nt.nodes.new('ShaderNodeTexWave'); wv.wave_type='RINGS'; wv.rings_direction='Z'; wv.inputs['Scale'].default_value=34; wv.inputs['Distortion'].default_value=0; bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.55; bp.inputs['Distance'].default_value=.01
nt.links.new(tc.outputs['Object'],wv.inputs['Vector']); nt.links.new(wv.outputs['Color'],bp.inputs['Height']); nt.links.new(bp.outputs['Normal'],nt.nodes['Principled BSDF'].inputs['Normal'])
kol={}
def yeni(a): c=bpy.data.collections.new(a); sc.collection.children.link(c); kol[a]=c
for a in('govde','plak','kol'): yeni(a)
def ekle(bm,m,k,pah=0,puruz=True,seg=4):
    me=bpy.data.meshes.new('n'); bm.to_mesh(me); bm.free(); o=bpy.data.objects.new('n',me); me.materials.append(m); kol[k].objects.link(o)
    if pah: b=o.modifiers.new('b','BEVEL'); b.width=pah; b.segments=seg; b.limit_method='ANGLE'
    if puruz:
        for p in me.polygons: p.use_smooth=True
        e=o.modifiers.new('w','WEIGHTED_NORMAL') if pah else None
    return o
def yuvkutu(k,cx,cy,w,h,r,z0,z1,m,pah=.03):
    bm=bmesh.new(); P=[]
    for sx,sy,a0 in((1,1,0),(-1,1,90),(-1,-1,180),(1,-1,270)):
        for i in range(13): a=math.radians(a0+i*7.5); P.append((cx+sx*(w/2-r)+r*math.cos(a),cy+sy*(h/2-r)+r*math.sin(a)))
    u=[bm.verts.new((x,y,z1)) for x,y in P]; al=[bm.verts.new((x,y,z0)) for x,y in P]; bm.faces.new(u); bm.faces.new(al[::-1]); n=len(P)
    for i in range(n): bm.faces.new((al[i],al[(i+1)%n],u[(i+1)%n],u[i]))
    return ekle(bm,m,k,pah)
def donel(k,cx,cy,prof,m,seg=160):
    bm=bmesh.new(); R=[]
    for r,z in prof: R.append([bm.verts.new((cx+r*math.cos(2*math.pi*i/seg),cy+r*math.sin(2*math.pi*i/seg),z)) for i in range(seg)] if r>1e-6 else [bm.verts.new((cx,cy,z))])
    for a,b in zip(R,R[1:]):
        for i in range(seg):
            j=(i+1)%seg
            if len(a)==1: bm.faces.new((a[0],b[i],b[j]))
            elif len(b)==1: bm.faces.new((a[i],b[0],a[j]))
            else: bm.faces.new((a[i],b[i],b[j],a[j]))
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces); return ekle(bm,m,k)
def boru(k,nok,r,m):
    cu=bpy.data.curves.new('c','CURVE'); cu.dimensions='3D'; cu.bevel_depth=r; cu.bevel_resolution=8; sp=cu.splines.new('BEZIER'); sp.bezier_points.add(len(nok)-1)
    for p,n in zip(sp.bezier_points,nok): p.co=n; p.handle_left_type=p.handle_right_type='AUTO'
    o=bpy.data.objects.new('c',cu); cu.materials.append(m); kol[k].objects.link(o); return o
SX,SY=-.42,0; PX,PY=1.78,1.12
yuvkutu('govde',0,0,4.8,3.8,.42,-.5,0,TUR,.09)
donel('govde',SX,SY,[(1.68,0),(1.68,-.03),(1.60,-.05),(1.60,-.02)],KOY); donel('govde',SX,SY,[(1.585,-.02),(1.585,.07),(1.56,.10),(1.5,.105),(0,.105)],ALT); donel('govde',SX,SY,[(1.53,.106),(1.53,.12),(0,.12)],KEC)
donel('govde',PX,PY,[(.36,0),(.36,.05),(.33,.08),(0,.08)],ALT)
for x,y,r in((1.78,-1.35,.20),(1.2,-1.55,.0)):
    if r: donel('govde',x,y,[(r*1.25,0),(r*1.25,.03),(r,.05),(r,.24),(r*.9,.27),(0,.27)],FIL); yuvkutu('govde',x,y+.09,.03,.18,.01,.27,.285,KOY,0)
yuvkutu('govde',2.02,-.55,.13,.5,.06,0,.02,KOY,.01); yuvkutu('govde',2.02,-.44,.11,.2,.05,.02,.10,FIL,.02)
donel('plak',0,0,[(1.5,.0),(1.5,.018),(1.47,.026),(1.44,.020),(.56,.020),(.54,.024),(0,.024)],VIN,256)
# kol: mil PX,PY; +x yönünde yatık çizilir, sayfada döndürülür
donel('kol',0,0,[(.23,0),(.23,.20),(.20,.24),(0,.24)],KROM); donel('kol',0,0,[(.10,.24),(.10,.34),(.08,.36),(0,.36)],ALT)
boru('kol',[(-.62,0,.30),(0,0,.30),(1.2,0,.30),(1.9,-.03,.29),(2.18,-.15,.27),(2.32,-.27,.24)],.040,KROM)
o=donel('kol',0,0,[(0,-.17),(.16,-.17),(.18,-.14),(.18,.14),(.16,.17),(0,.17)],KROM); o.rotation_euler=(0,math.pi/2,0); o.location=(-.60,0,.30)
o=yuvkutu('kol',0,0,.36,.17,.05,-.05,.05,KOY,.02); o.location=(2.42,-.36,.20); o.rotation_euler=(0,0,math.radians(-42)); o=yuvkutu('kol',0,0,.14,.12,.03,.0,.03,FIL,.0); o.location=(2.46,-.40,.255); o.rotation_euler=(0,0,math.radians(-42))
boru('kol',[(2.44,-.28,.22),(2.52,-.20,.25),(2.60,-.17,.30)],.014,KROM)
def alan(yer,boy,guc,renk=(1,1,1)):
    d=bpy.data.lights.new('a','AREA'); d.shape='RECTANGLE'; d.size=boy[0]; d.size_y=boy[1]; d.energy=guc; d.color=renk; o=bpy.data.objects.new('a',d); o.location=yer; o.rotation_euler=(Vector((0,0,0))-Vector(yer)).to_track_quat('-Z','Y').to_euler(); sc.collection.objects.link(o)
alan((-4.2,4.6,6.5),(2.2,3.2),900,(1,.96,.88)); alan((5.5,-2.5,5),(1.0,5),260,(1,.9,.8)); alan((-1,-6,4),(4,1),120)
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; b=w.node_tree.nodes['Background']; b.inputs[0].default_value=(1,.95,.86,1); b.inputs[1].default_value=.35
c=bpy.data.cameras.new('k'); co=bpy.data.objects.new('k',c); sc.collection.objects.link(co); sc.camera=co; c.type='ORTHO'; co.location=(0,0,20); co.rotation_euler=(0,0,0)
sc.render.engine='CYCLES'; sc.cycles.samples=ORN; sc.cycles.use_denoising=True; sc.render.film_transparent=True; sc.render.image_settings.color_mode='RGBA'; sc.view_settings.view_transform='Standard'; sc.view_settings.exposure=-.55
yer=bpy.data.meshes.new('y'); bm=bmesh.new(); bmesh.ops.create_grid(bm,x_segments=1,y_segments=1,size=8); bm.to_mesh(yer); yo=bpy.data.objects.new('y',yer); sc.collection.objects.link(yo); yo.is_shadow_catcher=True; yo.hide_render=True
for k in KAT:
    for a,cc in kol.items(): cc.hide_render=a!=k
    yo.hide_render=True; yo.location.z={'govde':-.5,'kol':.03,'plak':0}[k]
    if k=='govde': c.ortho_scale=5.6; en,boy=5.6,4.6; co.location=(0,0,20)
    if k=='plak': c.ortho_scale=3.04; en,boy=3.04,3.04; co.location=(0,0,20)
    if k=='kol': c.ortho_scale=3.9; en,boy=3.9,1.5; co.location=(.95,-.15,20)
    sc.render.resolution_x=int(W*en/5.6); sc.render.resolution_y=int(W*boy/5.6); sc.render.filepath=f'cikti/pikap-{k}.png'; bpy.ops.render.render(write_still=True); print(k,flush=True)
