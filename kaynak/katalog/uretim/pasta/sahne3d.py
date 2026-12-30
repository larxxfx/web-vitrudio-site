"""python sahne3d.py is1 is2 ... ; is = kat-tur-ust[-k]  örn. 2-fistik-meyve-k
ortam: PX (yükseklik), ORN, CIK klasörü, KIRP=1 yalnız pasta çevresi"""
import os,sys,time,json; sys.path.insert(0,'/root/yeni/pasta')
from pasta3d import *
import pasta3d
PX=int(os.environ.get('PX',1000)); ORN=int(os.environ.get('ORN',96)); CIK=os.environ.get('CIK','/root/yeni/pasta/r'); os.makedirs(CIK,exist_ok=True)
CD=17; DUV=2.4
KATLAR={1:dict(k=[(1.0,1.15)],ay=1.35,F=4.5,Z=5.5),2:dict(k=[(1.2,1.12),(.8,1.0)],ay=.95,F=5.0,Z=6.0),3:dict(k=[(1.4,1.12),(1.02,1.02),(.66,.92)],ay=.6,F=5.8,Z=6.6)}
FON={'vanilya':('#0f3fd0','#ff4a2a'),'fistik':('#ff4a2a','#f2e000'),'mersin':('#eef000','#ff5a1f'),'cikolata':('#2a9fe8','#eef000')}
K1,K2=-66,-14   # dilim açıları (derece, kamera -90)
K1,K2=-72,-22
G=Vector((.80,.50,-.37))
def kamera(k):
    c=KATLAR[k]; F,Z=c['F'],c['Z']; zb=(1-CD/(CD+DUV))*Z-.32*F; W_=2*F; s=bpy.context.scene; d=bpy.data.cameras.new('k'); o=bpy.data.objects.new('k',d); s.collection.objects.link(o); s.camera=o; o.location=(0,-CD,Z); o.rotation_euler=(pi/2,0,0); d.sensor_fit='HORIZONTAL'; d.sensor_width=36; d.lens=36*CD/W_; d.shift_x=-.18; d.shift_y=(zb+F/2-Z)/W_; d.clip_start=.1
    d.dof.use_dof=True; d.dof.focus_distance=CD-c['k'][0][0]*.8; d.dof.aperture_fstop=5.6; 
    d.dof.aperture_fstop=(d.lens/1000)/ .11 # mercek açıklığı ~ gerçek ürün çekimi
    return zb
def ayar():
    s=bpy.context.scene; r=s.render; r.resolution_x=2*PX; r.resolution_y=PX; r.image_settings.file_format='PNG'; c=s.cycles; c.samples=ORN; c.use_adaptive_sampling=True; c.adaptive_threshold=.02; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.max_bounces=7; c.diffuse_bounces=3; c.glossy_bounces=3; c.transmission_bounces=4; c.sample_clamp_indirect=5; c.caustics_reflective=False; c.caustics_refractive=False; r.use_persistent_data=False
    s.view_settings.view_transform=os.environ.get('VT','AgX'); s.view_settings.look=os.environ.get('LOOK','AgX - High Contrast' if s.view_settings.view_transform=='AgX' else 'None'); s.view_settings.exposure=float(os.environ.get('POZ','1.0'))
def kagit_(h):
    m=mal(h,.95,kabart=.10,olcek=9,oyna=.015); m.node_tree.nodes['Principled BSDF'].inputs['Specular IOR Level'].default_value=.06; return m
def fon(tur):
    d,m=FON[tur]
    def kagit(h): return kagit_(h)
    kutu(kagit(m),0,DUV-15,-.2,60,30,.2,0); kutu(kagit(d),0,DUV+.1,-.2,60,.2,30,0)
def dunya(guc):
    hdri('interior',1.0,200); nt=bpy.context.scene.world.node_tree; b=nt.nodes['Background']; o=nt.nodes['World Output']; d=nt.nodes.new('ShaderNodeBackground'); d.inputs[0].default_value=(.80,.90,1,1); d.inputs[1].default_value=guc; l=nt.nodes.new('ShaderNodeLightPath'); m=nt.nodes.new('ShaderNodeMixShader'); nt.links.new(l.outputs['Is Glossy Ray'],m.inputs[0]); nt.links.new(d.outputs[0],m.inputs[1]); nt.links.new(b.outputs[0],m.inputs[2]); nt.links.new(m.outputs[0],o.inputs[0])
def isiklar():
    dunya(.62); g=bpy.data.lights.new('g','SUN'); g.energy=5.2; g.angle=rd(1.3); g.color=(1,.90,.76); o=bpy.data.objects.new('g',g); bpy.context.scene.collection.objects.link(o); o.rotation_euler=G.to_track_quat('-Z','Y').to_euler()
    # pencere: porselen ve çikolatada parlayan yumuşak ışık
    p=isik('AREA',-9,-9,7,900,'#fff4e4',3.2,5,hedef=(0,0,2)); p.visible_diffuse=False
def otur(L,yuk):
    """altından komşusu alınan meyve havada kalmasın"""
    A=[]
    for t,p,e,o in sorted(L,key=lambda m:m[1].z):
        if t=='n': continue
        ta=yuk+o*.80; des=[q for q in A if (q[1]-p).length<(o+q[3])*1.02]; 
        if p.z>ta+.02 and len(des)<2:
            if any(math.hypot(q[1].x-p.x,q[1].y-p.y)<(o+q[3])*.86 for q in A): continue
            p=Vector((p.x,p.y,ta))
        A.append((t,p,e,o))
    return A+[m for m in L if m[0]=='n']
def dilimle(obj,Rk):
    pass
def pasta(k,tur,ust,kesik,ayakli=True,ince=1.0):
    c=KATLAR[k]; t=RENK[tur]; KR=krema(t['k'],**({'sss':.30,'p':.40} if tur=='cikolata' else {'sss':.5})); CI=mal('#2a1109',.30,kat=.12,kabart=.10,olcek=5); CI.name='AKIT'; CI.node_tree.nodes['Principled BSDF'].inputs['Coat Roughness'].default_value=.14; CI.node_tree.nodes['Principled BSDF'].inputs['Specular IOR Level'].default_value=.38; KM=kesitmal(); SE=mal('#f7f4ec',.12,kat=1); z=c['ay']; KG=mal('#fbf8f0',.75)
    ayak(SE,0,0,c['k'][0][0]+.24,z); M=meyveler() if ust=='meyve' else None
    for i,(R,h) in enumerate(c['k']):
        son=i==len(c['k'])-1; sil(KG,0,0,z,R+.035 if i==0 else R-.03,.012,.003); z+=.012; kt=Kat(R,h,z,11*k+i*3+1,tur,ince)
        kes=kesik and son; L=[]
        if kes:
            kt.govde(KR,K2,K1+360); kt.kesit(K2,-1,5+i,KM); kt.kesit(K1,1,9+i,KM); once=set(bpy.context.scene.collection.objects); kt.govde(KR,K1,K2); kt.kesit(K2,1,21+i,KM); kt.kesit(K1,-1,23+i,KM); par=[o for o in bpy.context.scene.collection.objects if o not in once]
        else: kt.govde(KR)
        if ust=='cikolata':
            if kes: kt.akitma(CI,K2,K1+360,i==0); par.append(kt.akitma(CI,K1,K2,i==0))
            else: kt.akitma(CI,kisa=i==0)
        zt=z+h
        if ust=='meyve':
            ek=.012
            if son:
                ku=[(R*.52*cos(rd(a_)),R*.52*sin(rd(a_)),R*.24,max(2,int(n_*R+.5))) for a_,n_ in ((-170,4),(-140,6),(-112,8),(-84,7),(-55,4),(150,3),(-20,2))]; L=yigin(ku,zt+ek,31+k,lambda x,y,o:(x*x+y*y)<(R-o*1.1)**2)
                for a_,e_,b_ in ((-2.75,1.1,.30),(-1.15,1.25,.27),(-1.9,.55,.28)): L.append(('n',Vector((cos(a_)*R*.42,sin(a_)*R*.42,zt+.10)),Euler((rd(28),0,a_-pi/2)),b_))
            else:
                R2=c['k'][i+1][0]; L=[]; rm=(R+R2)/2
                for a_,n_,sd in ((-142,9,1),(-52,5,2)) if i==0 else ((-60,7,3),(-150,3,4)):
                    ku=[(rm*cos(rd(a_+j*9-n_)),rm*sin(rd(a_+j*9-n_)),(R-R2)*.26,max(2,n_//3)) for j in range(3)]; L+=yigin(ku,zt+ek,sd+40+k,lambda x,y,o:(R2+o*.8)**2<(x*x+y*y)<(R-o*.75)**2)
            if kes:
                D_,K_=[],[]
                for m in L:
                    p,o_=m[1],m[3]; a=math.degrees(atan2(p.y,p.x)); marj=math.degrees(o_*.6/max(.12,math.hypot(p.x,p.y)))
                    if K1+marj<a<K2-marj: D_.append(m)
                    elif not(K1-marj*1.2<a<K2+marj*1.2 or math.hypot(p.x,p.y)<.10): K_.append(m)
                if len(D_)<2: om=rd((K1+K2)/2); D_=[('a',Vector((cos(om)*R*.70,sin(om)*R*.70,zt+ek+OLC['a']*.8)),Euler((rd(65),0,om+.6)),OLC['a']),('m',Vector((cos(om+.03)*R*.70+.12*sin(om),sin(om)*R*.70-.13*cos(om),zt+ek+OLC['m']*.8)),Euler((rd(40),0,0)),OLC['m'])]
                for tr,p,e,o_ in otur([m for m in D_ if m[0]!='n'],zt+ek): par.append(kopya(M[tr],p,e,o_))
                L=otur(K_,zt+ek)
            for tr,p,e,o_ in L: kopya(M[tr],p,e,o_)
        if kes: # dilimi tabağa taşı
            px,py={1:(1.45,-1.0),2:(1.55,-1.35),3:(1.80,-1.5)}[k]; T=bpy.data.objects.new('dil',None); bpy.context.scene.collection.objects.link(T)
            for o in par: o.parent=T
            tz=.045; PR={1:.70,2:.64,3:.62}[k]; tabak(SE,px,py,0,PR); orta=rd((K1+K2)/2); don=rd(32); T.rotation_euler=(0,0,don); mx,my=.52*R*cos(orta+don),.52*R*sin(orta+don); T.location=(px-mx,py-my,tz-z)
            sc=RENK[tur]['s']; kir(26,lambda q:(px+q.uniform(-.8,.8)*PR*.75,py+q.uniform(-.95,-.35)*PR*.8,tz),sc,5); 
            zz=z; kir(10,lambda q:((lambda a,r:(r*cos(a),r*sin(a),zz-.012))(rd(q.uniform(K1+6,K2-6)),q.uniform(.55,.98)*R)),sc,6)
        z=zt
def uret(isim):
    p=isim.split('-'); k,tur,ust,kes=int(p[0]),p[1],p[2],len(p)>3; t0=time.time(); random.seed(4); pasta3d._M.clear(); ac(); ayar(); fon(tur); isiklar(); kamera(k); pasta(k,tur,ust,kes)
    r=bpy.context.scene.render; r.filepath=f'{CIK}/{isim}.png'; t1=time.time()
    if os.environ.get('SAMPLEBOX'): 
        a=[float(x) for x in os.environ['SAMPLEBOX'].split(',')]; r.use_border=r.use_crop_to_border=True; r.border_min_x,r.border_min_y,r.border_max_x,r.border_max_y=a
    bpy.ops.render.render(write_still=False); sc=bpy.context.scene; im=bpy.data.images['Render Result']; im.save_render(r.filepath)
    i=r.image_settings; i.file_format='OPEN_EXR'; i.color_depth='16'; i.exr_codec='DWAA'; im.save_render(r.filepath[:-3]+'exr'); print(f'@@ {isim} kurulum {t1-t0:.0f} render {time.time()-t1:.0f}',flush=True)
def kutular(isim):
    p=isim.split('-'); return p
if __name__=='__main__':
    t=time.time(); sure=float(os.environ.get('SURE',1e9))
    for i in sys.argv[1:]:
        if time.time()-t>sure: break
        if os.environ.get('ATLA') and os.path.exists(f'{CIK}/{i}.exr'): continue
        uret(i)
