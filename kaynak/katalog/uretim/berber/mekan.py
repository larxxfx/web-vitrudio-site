import sys; sys.path.insert(0,'/root/yeni/berber'); from koltuk import *
T=.175; GAP=.95; CD_=6.0; KZ=1.5; OL=(CD_+GAP)/CD_   # karo, duvar uzaklığı, kamera
def zemin_mal(uv=True):
    m=mal('#d8dde0',.3); nt=m.node_tree; b=nt.nodes['Principled BSDF']; N=nt.nodes.new; L=nt.links.new
    tc=N('ShaderNodeTexCoord'); t=N('ShaderNodeTexImage'); t.image=bpy.data.images.load('/root/yeni/berber/zemin.png'); h=N('ShaderNodeTexImage'); h.image=bpy.data.images.load('/root/yeni/berber/zemin-h.png'); h.image.colorspace_settings.name='Non-Color'
    for q in(t,h): L(tc.outputs['Object'],q.inputs[0])
    L(t.outputs[0],b.inputs['Base Color']); bp=N('ShaderNodeBump'); bp.inputs['Strength'].default_value=.5; bp.inputs['Distance'].default_value=.0016; L(h.outputs[0],bp.inputs['Height']); L(bp.outputs[0],b.inputs['Normal'])
    r=N('ShaderNodeMapRange'); r.inputs['To Min'].default_value=.8; r.inputs['To Max'].default_value=.24; L(h.outputs[0],r.inputs[0]); L(r.outputs[0],b.inputs['Roughness']); return m
def karo_mal(h='#e3e8ea'):
    m=mal(h,.13,kat=.6); nt=m.node_tree; b=nt.nodes['Principled BSDF']; N=nt.nodes.new; L=nt.links.new; oi=N('ShaderNodeObjectInfo'); g=N('ShaderNodeNewGeometry'); a=lin(h)
    r=N('ShaderNodeValToRGB'); r.color_ramp.elements[0].color=tuple(c*.93 for c in a[:3])+(1,); r.color_ramp.elements[1].color=tuple(min(1,c*1.04) for c in a[:3])+(1,); L(g.outputs['Random Per Island'],r.inputs[0]); L(r.outputs[0],b.inputs['Base Color'])
    tc=N('ShaderNodeTexCoord'); n=N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=11; n.inputs['Detail'].default_value=2; L(tc.outputs['Object'],n.inputs[0]); bp=N('ShaderNodeBump'); bp.inputs['Strength'].default_value=.12; bp.inputs['Distance'].default_value=.004; L(n.outputs[0],bp.inputs['Height']); L(bp.outputs[0],b.inputs['Normal']); return m
def karolar(m,ms,x0,nx,nz,y,T=T,supur=1,seed=3,eks='y'):
    """Tek tek pahlı, milim oynak karolar. supur: alttan kaç sıra lacivert"""
    rr=random.Random(seed); 
    for mat,sira in((ms,range(0,supur)),(m,range(supur,nz))):
        bm=bmesh.new(); g=T-.0032
        for j in sira:
            for i in range(nx):
                a,b=rr.gauss(0,.0022),rr.gauss(0,.0022); cx,cz=x0+(i+.5)*T,(j+.5)*T; d0=rr.gauss(0,.0003); V=[]
                for o,yy in((0,.006),(0,.0018),(.0009,.0005),(.0022,0)):
                    s=g/2-o; V.append([bm.verts.new((cx+sx*s,yy+d0+sx*s*a+sz*s*b,cz+sz*s)) for sx,sz in((-1,-1),(1,-1),(1,1),(-1,1))])
                for p,q in zip(V,V[1:]):
                    for k in range(4): bm.faces.new((p[k],p[(k+1)%4],q[(k+1)%4],q[k]))
                bm.faces.new(V[-1])
        bmesh.ops.recalc_face_normals(bm,faces=bm.faces); o=bmob(bm,mat,(0,y,0)); 
        for f in o.data.polygons: f.use_smooth=False
def mekan(plaka=True,guc=1):
    """Karoya bakan gerçek oda; koltuk karelerinde yalnız yansımada görünür"""
    once=set(bpy.context.scene.collection.objects)
    z=ob(bpy.data.meshes.new('z'),None); me=z.data; me.from_pydata([(-6,-9,0),(8,-9,0),(8,GAP,0),(-6,GAP,0)],[],[(0,1,2,3)]); me.materials.append(zemin_mal())
    karolar(karo_mal(),karo_mal('#16284a'),-9*T,40,17,GAP-.0165)
    kutu(mal('#a9b0b4',.9),2,GAP,0,12,.02,4,0)
    # yansıma için odanın kalanı
    BE=mal('#dfe3e4',.7); KO=mal('#20283a',.6); kutu(BE,-3.3,-4,0,.1,11,3.4,0); kutu(BE,6.8,-4,0,.1,11,3.4,0); kutu(mal('#f1f1ee',.8),2,-4,3.4,12,11,.1,0); kutu(KO,2,-8.6,0,12,.1,3.4,0)
    pen=lambda x,y,z,w,h,rz,g,c='#dfeaff': (lambda m: [None for _ in[0]] and ob_pen(m,x,y,z,w,h,rz))(mal(c,1,em=g))
    def ob_pen(m,x,y,z,w,h,rz):
        o=kutu(m,x,y,z,w,.01,h,0,rz); return o
    # solda büyük vitrin (üç göz), arkada kapı camı
    for i in range(3): pen(-3.22,-1.6-i*1.25,.7,1.1,2.2,pi/2,2.6)
    for i in range(2): pen(-.6+i*1.9,-8.5,.9,1.5,2.0,0,1.5,'#eef3ff')
    pen(3.6,-8.5,.2,.9,2.4,0,.7)
    # koyu eşya lekeleri: kromda kontrast verir
    kutu(mal('#2a1f1a',.5),-2.2,-5.6,0,.5,1.6,1.9,.02); kutu(mal('#1f3358',.5),5.2,-3.2,0,.6,2.6,1.1,.02); kutu(mal('#26292e',.4),1.6,-7.6,0,2.4,.4,.95,.02); lv=kutu(mal('#17191d',.4),2.6,-1.6,1.1,.05,1.2,1.5,.02); lv.visible_camera=False
    # gün ışığı
    isik('AREA',-3.0,-2.6,2.1,265*guc,'#e9f1ff',2.6,1.8,hedef=(.6,.6,.7)); isik('AREA',1.5,-3.2,3.3,44*guc,'#fff7ee',4,1.6,hedef=(1.2,.4,.4))
    isik('AREA',2.0,-.4,3.2,18*guc,'#fff4e6',1.4,.3,hedef=(0,.0,.9))
    l=None
    if 0: l=bpy.data.lights.new('g','SUN'); l.energy=1.5*guc; l.angle=rd(1.6); l.color=lin('#fff0d8')[:3]; o=bpy.data.objects.new('g',l); bpy.context.scene.collection.objects.link(o); d=Vector((.86,.62,-.5)); o.rotation_euler=d.to_track_quat('-Z','Y').to_euler()
    # güneş yalnız pencereden: ışığın önüne delikli levha
    yeni=[o for o in bpy.context.scene.collection.objects if o not in once]
    return z,yeni
def ayar(orn,px,py):
    s=bpy.context.scene; r=s.render; r.resolution_x=px; r.resolution_y=py; r.image_settings.file_format='PNG'; s.cycles.samples=orn; s.cycles.use_adaptive_sampling=True; s.cycles.adaptive_threshold=.012; s.cycles.use_denoising=True; s.cycles.denoiser='OPENIMAGEDENOISE'; s.cycles.max_bounces=8; s.cycles.sample_clamp_indirect=5; s.cycles.caustics_reflective=False; r.use_persistent_data=True; s.view_settings.view_transform='AgX'; s.view_settings.look='AgX - Medium High Contrast'; s.view_settings.exposure=POZ; return s,r
POZ=.68
def kamera(sol,sag,alt,ust,duzlem):
    """Kadraj, verilen düzlemde (y) metre olarak"""
    s=bpy.context.scene; c=bpy.data.cameras.new('k'); o=bpy.data.objects.new('k',c); s.collection.objects.link(o); s.camera=o; o.location=(0,-CD_,KZ); o.rotation_euler=(pi/2,0,0); d=CD_+duzlem; g=sag-sol; c.sensor_fit='HORIZONTAL'; c.sensor_width=36; c.lens=36*d/g; c.shift_x=(sol+sag)/2/g; c.shift_y=((alt+ust)/2-KZ)/g; c.clip_start=.05; return o
ZA=0 # duvar dibinin alt sınırı
if __name__=='__main__':
    tur=sys.argv[1]; orn=int(sys.argv[2]); pt=float(sys.argv[3])  # pt: karo başına piksel
    ac(); bpy.context.scene.world.node_tree.nodes['Background'].inputs[1].default_value=.05
    if tur=='bak': # her şey bir arada, deneme
        e=koltuk('#6d1c10'); mekan(); s,r=ayar(orn,round(18*pt),round(11*pt)); kamera(-4*T,14*T,-2.2*T,8.8*T,GAP); e.rotation_euler=(0,0,rd(float(sys.argv[4]))); r.filepath='/tmp/ber/bak.png'; bpy.ops.render.render(write_still=True)
    if tur=='duvar':
        mekan()
        for i in map(int,sys.argv[4].split(',')):
            s,r=ayar(orn,round(6*pt),round(16*pt)); kamera((-9+6*i)*T,(-3+6*i)*T,-4*T,12*T,GAP); r.filepath=f'/root/yeni/berber/duvar{i}.png'; bpy.ops.render.render(write_still=True)
    if tur=='kare':
        e=koltuk('#6d1c10'); z,Y=mekan()
        for o in Y:
            if o.type=='LIGHT': continue
            o.visible_camera=False
        s,r=ayar(orn,round(9*pt),round(9.5*pt)); r.film_transparent=True; r.image_settings.color_mode='RGBA'; k=T/OL; kamera(-4.5*k,4.5*k,-1.5*k,8*k,0)
        for a in sys.argv[4].split(','):
            import os; yol=f'/root/yeni/berber/k/{int(a):02d}.png'; e.rotation_euler=(0,0,rd(int(a)*10)); r.filepath=yol; bpy.ops.render.render(write_still=True)

    if tur=='golge': # zeminin koltuklu/koltuksuz oranı
        e=koltuk('#6d1c10'); K0=[o for o in bpy.context.scene.collection.objects if o.type in('MESH','CURVE')]; z,Y=mekan(); z.data.materials[0]=mal('#cfd4d6',.7)
        for o in Y:
            if o is not z and o.type!='LIGHT': o.visible_camera=False
        s,r=ayar(orn,round(9*pt),round(3*pt)); s.view_settings.view_transform='Raw'; s.view_settings.look='None'; s.view_settings.exposure=-1; r.image_settings.color_depth='16'; r.image_settings.color_mode='BW'; k=T/OL; kamera(-4.5*k,4.5*k,-1.5*k,1.5*k,0)
        for o in K0: o.visible_camera=False
        import os; os.makedirs('/root/yeni/berber/g',exist_ok=True)
        for a in range(36): e.rotation_euler=(0,0,rd(a*10)); r.filepath=f'/root/yeni/berber/g/{a:02d}.png'; bpy.ops.render.render(write_still=True)
        for o in K0: o.hide_render=True
        r.filepath='/root/yeni/berber/g/bos.png'; bpy.ops.render.render(write_still=True)

    if tur=='tahta':
        e=koltuk('#6d1c10',tahta=True); z,Y=mekan(); e.rotation_euler=(0,0,rd(-28))
        for o in Y:
            if o.type!='LIGHT': o.visible_camera=False
        s,r=ayar(orn,round(1.25*pt),round(1.0*pt)); r.film_transparent=True; r.image_settings.color_mode='RGBA'
        c=bpy.data.cameras.new('k'); o=bpy.data.objects.new('k',c); s.collection.objects.link(o); s.camera=o; o.location=(0,-3.6,1.75); o.rotation_euler=(Vector((.03,0,.755))-o.location).to_track_quat('-Z','Y').to_euler(); c.sensor_fit='HORIZONTAL'; c.sensor_width=36; c.lens=36*o.location.length/1.32
        r.filepath='/root/yeni/berber/tahta.png'; bpy.ops.render.render(write_still=True)
