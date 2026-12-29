import sys; sys.path.insert(0,'/root/oda')
from lib import *
from math import *
from mathutils import noise
import json
ad,px,orn=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); s=ac(); wd=bpy.context.scene.world.node_tree.nodes['Background']
def kare(ad,cam,hed,ol,w,h,orn,poz=0,per=None):
    c=bpy.data.cameras.new('k'); o=bpy.data.objects.new('k',c); s.collection.objects.link(o); s.camera=o; o.location=cam; o.rotation_euler=(Vector(hed)-Vector(cam)).to_track_quat('-Z','Y').to_euler()
    if per: c.lens=per
    else: c.type='ORTHO'; c.ortho_scale=ol
    c.sensor_fit='HORIZONTAL'; r=s.render; r.resolution_x=w; r.resolution_y=h; r.film_transparent=True; r.image_settings.color_mode='RGBA'; r.filepath=f'/root/oda/s/{ad}.png'; s.cycles.samples=orn; s.cycles.use_denoising=True; s.cycles.use_adaptive_sampling=True; s.cycles.adaptive_threshold=.02; s.view_settings.view_transform='AgX'; s.view_settings.look='AgX - Medium High Contrast'; s.view_settings.exposure=poz; s.cycles.max_bounces=6
    bpy.ops.render.render(write_still=True); return o
if ad=='torba':
    DE=mal('#17120f',.38,kabart=.28,olcek=70,oyna=.25,kat=.25); BE=mal('#f3efe6',.6,kabart=.15); ZI=mal('#c9cbcc',.2,1); DK=mal('#c8261c',.55)
    donel(DE,0,0,0,pr([(0,0),(.12,.0),(.17,.02),(.185,.07),(.18,.4),(.182,.8),(.178,1.12),(.165,1.17),(.12,1.185),(0,1.185)]))
    for z in(.2,.98): donel(BE,0,0,z,[(.1845,0),(.187,.004),(.187,.05),(.1845,.054)])
    donel(BE,0,0,.44,[(.1835,0),(.186,.004),(.186,.29),(.1835,.294)])
    for k in range(4):
        a=pi/4+k*pi/2; kutu(DK,.172*cos(a),.172*sin(a),1.06,.045,.012,.17,.003,a+pi/2); halka(ZI,.165*cos(a),.165*sin(a),1.245,.024,.005,(pi/2,0,a+pi/2)); n=9
        for i in range(n): t=(i+.7)/n; x,y,z=[u+(v-u)*t for u,v in zip((.16*cos(a),.16*sin(a),1.25),(0,0,1.62))]; o=halka(ZI,x,y,z,.02,.0045,(pi/2 if i%2 else 0,.35,a)); o.scale=(1,1,1)
    for i in range(16): halka(ZI,0,0,1.64+i*.034,.02,.005,(pi/2,0,pi/2*(i%2)))
    bpy.context.scene.world.node_tree.nodes['Background'].inputs[1].default_value=.5; isik('AREA',-1.6,-1.6,1.8,110,'#fff2e4',.8,1.6,hedef=(0,0,.6)); isik('AREA',1.8,.6,1.2,120,'#ffb9a8',.5,1.8,hedef=(0,0,.6)); isik('AREA',.9,-2.2,.3,14,'#ffffff',1,1,hedef=(0,0,.6))
    kare('torba',(0,-9,1.05),(0,0,1.05),.56,px,round(px*2.18/.56),orn,.2)
if ad=='ev':
    BOZUK=sys.argv[4]=='bozuk'; DV=mal('#f7efdf',.85,kabart=.08); DV2=mal('#f2b705',.8); MU=dugum('#ffffff','#d5dde0','karo',.16,.2,.3,rot=(pi/2,0,0)); BA=dugum('#2f8f83','#e8f2ef','karo',.16,.18,.4,rot=(pi/2,0,0)); BAy=dugum('#2f8f83','#e8f2ef','karo',.16,.18,.4,rot=(0,pi/2,0)); PA=dugum('#c98a4a','#9a5d28','ahsap',2.2,.45,.15); KZ=dugum('#e8f2ef','#8fb8b1','karo',.2,.25,.3); AH=dugum('#d9a566','#a8713a','ahsap',3,.5); BY=mal('#fbf8f1',.3,kat=.5); KR=mal('#dfe3e4',.14,1); KY=mal('#1c1a19',.5); KI=mal('#e2452c',.55); MV=mal('#2f63d6',.6); YE=mal('#3f7d4c',.8,oyna=.3); SU=mal('#8fd0ea',.03,gec=.7,ior=1.33); KES=mal('#1c1a19',.9)
    # taban, duvarlar (kesit siyah)
    X=6.2;Y=3.0;H_=2.5; kutu(KES,X/2,Y/2,-.16,X+.24,Y+.24,.14,.01); kutu(PA,2.05,Y/2,-.02,4.1,Y,.03,0); kutu(KZ,5.15,Y/2,-.02,2.1,Y,.03,0)
    def dv(m,x0,x1): kutu(m,(x0+x1)/2,Y+.04,0,x1-x0,.08,H_,0); 
    dv(MU,0,1.9); dv(DV,1.9,4.1); dv(BA,4.18,X); kutu(DV,-.04,Y/2,0,.08,Y+.08,H_,0); kutu(KES,X/2,Y+.04,H_,X+.24,.14,.06,.004); kutu(KES,-.05,Y/2,H_,.14,Y+.2,.06,.004); kutu(DV,4.14,Y-.75,0,.08,1.5,H_,0); kutu(BAy,4.185,Y-.75,0,.01,1.5,H_,0); kutu(KES,4.14,Y-.75,H_,.12,1.5,.06,.004); kutu(DV2,.002,Y/2,0,.006,Y,H_,0)
    N={}
    # mutfak: tezgah, evye, musluk
    kutu(mal('#2f63d6',.45),.95,Y-.3,.08,1.8,.58,.8,.008); kutu(AH,.95,Y-.31,.88,1.86,.64,.05,.006); [kutu(mal('#3a6fe2',.45),.36+i*.6,Y-.6,.13,.55,.02,.7,.006) for i in range(3)]; [kutu(KR,.36+i*.6,Y-.62,.72,.18,.02,.02,.004) for i in range(3)]
    kutu(KR,1.25,Y-.32,.925,.55,.4,.012,.02); kutu(KY,1.25,Y-.32,.93,.47,.32,.012,.02); boru(KR,[(1.25,Y-.1,.93),(1.25,Y-.1,1.25),(1.25,Y-.2,1.34),(1.25,Y-.34,1.28),(1.25,Y-.35,1.2)],.022,'BEZ'); N['musluk']=(1.25,Y-.3,1.12)
    if BOZUK:
        for z,r in((1.12,.018),(1.03,.024),(.97,.016)): yumak(SU,1.25,Y-.35,z,r,1,1,1.4)
        o=yumak(SU,1.1,Y-1.0,.012,.5,1.1,.62,.035,.1,seed=3); yumak(SU,1.2,Y-.62,.5,.05,.7,.3,5)
    # ocak + tencere
    kutu(KY,.45,Y-.32,.93,.5,.44,.02,.01); sil(KI,.36,Y-.3,.955,.13,.17,.012); sil(KI,.36,Y-.3,1.12,.135,.02,.006); yumak(KY,.36,Y-.3,1.16,.022)
    # üst dolap
    for i in range(3):
        if i==1 and BOZUK:
            kutu(KY,.36+i*.6,Y-.16,1.62,.56,.3,.6,.004); o=kutu(mal('#f2b705',.45),0,0,0,.55,.022,.58,.006); o.rotation_euler=(rd:=radians(4),radians(17),radians(-14)); o.location=(.36+i*.6+.03,Y-.36,1.82); [sil(BY,.8+j*.12,Y-.2,1.63,.045,.09) for j in range(3)]
        else: kutu(mal('#f2b705',.45),.36+i*.6,Y-.16,1.62,.57,.32,.6,.006); kutu(KR,.36+i*.6+.2,Y-.335,1.66,.02,.02,.14,.003)
    N['dolap']=(.96,Y-.3,1.9)
    # salon: koltuk, raf, priz, lamba
    kutu(KI,3.0,Y-.55,.12,1.5,.75,.28,.06); kutu(KI,3.0,Y-.24,.3,1.5,.2,.55,.06); [kutu(KI,3.0+q*.72,Y-.55,.12,.2,.78,.48,.06) for q in(-1,1)]; kutu(mal('#f7efdf',.9),2.7,Y-.42,.4,.34,.14,.32,.05,.2,-.3)
    raf=lambda z,e: [kutu(AH,0,0,0,1.1,.22,.035,.004)]
    if BOZUK: o=kutu(AH,2.75,Y-.13,1.62,1.1,.22,.035,.004); o.rotation_euler=(0,radians(20),0); K_=[(3.5,Y-1.25,.03,.3,0),(3.75,Y-1.05,.03,1.1,0),(3.45,Y-1.02,.09,-.4,0)]
    else: kutu(AH,2.75,Y-.13,1.62,1.1,.22,.035,.004); K_=[]
    R=['#2f63d6','#f2b705','#3f7d4c','#e2452c','#f7efdf','#1c1a19','#2f8f83']
    for i in range(7):
        if BOZUK:
            if i<4: a,b,z,r,_=[(3.5,Y-1.25,.03,.3,0),(3.82,Y-1.12,.03,1.1,0),(3.55,Y-1.2,.09,-.5,0),(3.2,Y-1.35,.03,-.9,0)][i]; kutu(mal(R[i],.6),a,b,z,.3,.22,.055,.004,r)
        else: kutu(mal(R[i],.6),2.4+i*.075,Y-.13,1.655,.06,.18,.26+.03*(i%3),.003)
    if not BOZUK: saksi_=donel(mal('#c4633c',.8),3.12,Y-.13,1.655,[(0,0),(.06,0),(.085,.12),(.075,.12),(0,.1)]); yumak(YE,3.12,Y-.13,1.86,.11,pur=.35)
    N['raf']=(2.8,Y-.2,1.68)
    px_,pz_=2.05,.42
    kutu(BY,px_,Y-.008,pz_,.17,.02,.17,.01); [sil(KY,px_+q*.03,Y-.022,pz_+.085,.012,.006,.001,(pi/2,0,0)) for q in(-1,1)]
    if BOZUK:
        yumak(mal('#1c1a19',1),px_+.02,Y-.004,pz_+.27,.17,.9,.04,1.35,.3)
        for i in range(11): a=random.uniform(0,2*pi); L=random.uniform(.1,.22); boru(mal('#ffd23c',.4,em=9),[(px_+.04*cos(a),Y-.05,pz_+.09+.04*sin(a)),(px_+L*.6*cos(a+.3),Y-.08,pz_+.09+L*.6*sin(a+.3)),(px_+L*cos(a),Y-.1,pz_+.09+L*sin(a))],.006)
    N['priz']=(px_,Y-.05,pz_+.1)
    lx=3.35
    if BOZUK: boru(KY,[(lx,Y-1.4,H_+.3),(lx,Y-1.4,2.2),(lx+.1,Y-1.4,1.98)],.01,'BEZ'); donel(mal('#8f8a80',.7),lx+.16,Y-1.4,1.7,[(.27,0),(.05,.24),(0,.25),(.045,.23),(.262,0)],(0,radians(-34),0))
    else: boru(KY,[(lx,Y-1.4,H_+.3),(lx,Y-1.4,2.0)],.01); donel(mal('#f2b705',.5),lx,Y-1.4,1.78,[(.27,0),(.05,.24),(0,.25),(.045,.23),(.262,0)]); yumak(mal('#fff0c4',.4,em=8),lx,Y-1.4,1.83,.07); isik('POINT',lx,Y-1.4,1.72,28,'#ffd58a',.07)
    N['lamba']=(lx+.05,Y-1.4,1.9)
    kutu(mal('#f7efdf',.95,kabart=.3),2.95,1.15,.012,1.7,1.0,.014,.004); kutu(mal('#2f8f83',.95,kabart=.3),2.95,1.15,.02,1.45,.76,.012,.004); [boru(AH,[(2.95+a*.3,1.1+b*.18,.03),(2.95+a*.24,1.1+b*.13,.36)],.018) for a in(-1,1) for b in(-1,1)]; sil(AH,2.95,1.1,.36,.4,.035,.008)
    # banyo: küvet, lavabo, klozet, fayans
    kutu(BY,5.55,Y-.42,0,1.25,.78,.56,.09); kutu(mal('#dfe9ea',.25),5.55,Y-.42,.545,1.08,.6,.02,.07); boru(KR,[(6.08,Y-.05,.8),(6.08,Y-.05,2.0),(5.98,Y-.2,2.12),(5.9,Y-.3,2.1)],.016,'BEZ'); sil(KR,5.9,Y-.32,2.05,.1,.025,.006)
    donel(BY,4.55,Y-.5,0,pr([(0,0),(.12,0),(.11,.18),(.17,.32),(.2,.4),(.16,.41),(.1,.36),(0,.34)])); kutu(BY,4.55,Y-.18,.38,.38,.18,.42,.03); 
    if BOZUK: sil(BY,4.98,Y-1.35,.0,.2,.03,.01); yumak(SU,4.75,Y-1.05,.012,.42,1.1,.7,.035,.1,seed=8)
    else: sil(BY,4.55,Y-.5,.405,.2,.03,.01)
    N['klozet']=(4.6,Y-.5,.45)
    if BOZUK:
        for a,b in((5.3,1.42),(5.46,1.42),(5.46,1.26),(5.62,1.58)): kutu(mal('#b8a68c',.95,kabart=.6),a,Y-.004,b,.155,.012,.155,.001)
        for a,b,r in((5.1,1.5,.4),(5.4,1.35,1.2),(5.62,1.62,.1)): kutu(mal('#2f8f83',.2,kat=.4),a,b,.015,.15,.15,.012,.002,r)
    N['fayans']=(5.46,Y-.05,1.48)
    boru(KR,[(4.75,Y-.03,1.25),(5.05,Y-.03,1.25)],.012); kutu(mal('#f2b705',.95,kabart=.3),4.9,Y-.05,.85,.24,.03,.42,.01)
    wd.inputs[1].default_value=.55; g=isik('SUN',0,0,5,3.2,'#fff1dc'); g.data.angle=.12; g.rotation_euler=(radians(42),radians(18),radians(-20)); isik('AREA',3,-3,4.5,120,'#ffffff',5,2,hedef=(3,2,.8))
    hed=Vector((3.1,1.55,1.12)); y=Vector((-.0,-1,.62)).normalized(); y=Vector((.28,-1,.66)).normalized()
    c=kare("ev-"+sys.argv[4],hed+y*30,hed,7.9,px,round(px*.68),orn,.25)
    from bpy_extras.object_utils import world_to_camera_view as pv
    json.dump({k:[round(100*pv(s,c,Vector(v))[0],2),round(100-100*pv(s,c,Vector(v))[1],2)] for k,v in N.items()},open('/root/oda/s/ev.json','w'))
