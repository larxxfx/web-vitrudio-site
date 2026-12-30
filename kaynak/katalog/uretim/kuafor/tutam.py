"""python tutam.py <renk|maske> <px genişlik> <örnek> <çıktı> [kesim boyu]"""
import sys,os; sys.path[:0]=['/root/oda','/root/yeni/kuafor']
from lib import *; import sac, numpy as np, time
RENK={'siyah':'#0d0b0b','kestane':'#2b1610','kahve':'#4e2c1a','bakir':'#a8481a','bal':'#b57a3a','kullu':'#a89272','platin':'#e2d6bf','kizil':'#7a1712'}
ad,px,orn,cik=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]; boy=float(sys.argv[5]) if len(sys.argv)>5 else 0
EN,BOY,UST=4.0,8.6,1.0   # kadraj: 40 cm x 86 cm, klipsin 10 cm üstünden başlar
def kur():
    s=ac(); hdri('studio',.30,40)
    P,r=sac.tutam(dalga=.20,lam=3.0,bukle=130,tel=34,acil=1.42)
    if boy: P=sac.kes(P,boy,r)
    m=sac.boya(RENK.get(ad,'#5a3018'),puruz=.17,radyal=.3); sac.nesne(P,m)
    # klips: iki fırçalı çelik lama, iki vida, askı halkası
    CE=mal('#dfe2e3',.36,1); nt=CE.node_tree; b=nt.nodes['Principled BSDF']; tc=nt.nodes.new('ShaderNodeTexCoord'); mp=nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(90,90,1.2); n=nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=3; n.inputs['Detail'].default_value=4; bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.06; bp.inputs['Distance'].default_value=.01
    nt.links.new(tc.outputs['Object'],mp.inputs[0]); nt.links.new(mp.outputs[0],n.inputs[0]); nt.links.new(n.outputs[0],bp.inputs['Height']); nt.links.new(bp.outputs[0],b.inputs['Normal'])
    # yarım yuvarlak çelik çubuk, iki ucunda tırtıklı somun
    o=donel(CE,-.84,0,.03,pr([(0,0),(.12,0),(.165,.03),(.17,.08),(.17,1.60),(.165,1.65),(.12,1.68),(0,1.68)]),(0,math.pi/2,0)); o.scale=(1,1.5,1)
    for x in(-.62,.62):
        q=donel(CE,x,-.24,.03,[(0,0),(.075,0),(.08,.006),(.08,.055),(.072,.065),(0,.065)],(math.pi/2,0,0),28); kutu(mal('#3c4144',.5,1),x,-.307,.021,.11,.004,.018,.001,0,0,.6 if x<0 else -.5)
    boru(CE,[(-.5,0,.1),(-.5,0,.22),(-.38,0,.42),(0,0,.62),(.38,0,.42),(.5,0,.22),(.5,0,.1)],.022,'BEZ')
    halka(CE,0,0,.715,.085,.02,(math.pi/2,0,0)); boru(CE,[(0,0,.79),(0,0,2.2)],.012)
    g=isik('SUN',0,0,0,float(os.environ.get('G','4.1')),'#fff4e8'); g.data.angle=math.radians(26); e=math.radians(float(os.environ.get('E','40'))); a=math.radians(-24); g.rotation_euler=Vector((-math.sin(a)*math.cos(e),math.cos(a)*math.cos(e),-math.sin(e))).to_track_quat('-Z','Y').to_euler()
    isik('AREA',4.4,.6,-3.2,150,'#eaf3ff',.8,7,hedef=(0,0,-3.2)); isik('AREA',-3.4,3.6,-3,130,'#ffffff',1.2,8,hedef=(0,0,-3.2)); isik('AREA',2.8,3.8,-3,85,'#ffffff',1.2,8,hedef=(0,0,-3.2)); isik('AREA',-1,-8,-3.4,60,'#ffffff',4,8,hedef=(0,0,-3.4))
    isik('AREA',0,-2.2,2.6,26,'#ffffff',3,1,hedef=(0,0,0))
    for o in s.collection.objects:
        if o.type in('MESH','CURVE'): o.visible_shadow=False
    c=bpy.data.cameras.new('k'); o=bpy.data.objects.new('k',c); s.collection.objects.link(o); s.camera=o; c.type='ORTHO'; c.ortho_scale=BOY; c.sensor_fit='VERTICAL'; o.location=(0,-14,UST-BOY/2); o.rotation_euler=(math.pi/2,0,0)
    return s
s=kur(); r=s.render; r.film_transparent=True; r.resolution_x=px; r.resolution_y=round(px*BOY/EN); r.image_settings.file_format='PNG'; r.image_settings.color_mode='RGBA'; r.filepath=cik; r.hair_type='STRIP'
c=s.cycles; c.samples=orn; c.use_adaptive_sampling=True; c.adaptive_threshold=.02; c.use_denoising=ad!='maske'; c.denoiser='OPENIMAGEDENOISE'; c.max_bounces=13; c.transmission_bounces=12; c.glossy_bounces=12; c.diffuse_bounces=4; c.transparent_max_bounces=16; c.sample_clamp_indirect=8; c.pixel_filter_type='BLACKMAN_HARRIS'; c.filter_width=1.3
s.view_settings.view_transform='AgX'; s.view_settings.look='AgX - High Contrast'; s.view_settings.exposure=float(os.environ.get('POZ','0'))
if ad=='maske': c.max_bounces=0; c.film_transparent_glass=False
t=time.time(); bpy.ops.render.render(write_still=True); print('SURE',round(time.time()-t))
