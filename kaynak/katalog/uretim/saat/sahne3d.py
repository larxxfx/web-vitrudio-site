"""python sahne3d.py <genis|dik> <mod> ... ; mod: dene T1,T2 [px] [orn] | durak | kare [sure sn]
Zaman T 0..5. Çıktı /root/yeni/saat/k/{genis,dik}/<T:.3f>.png, durak-*/i.png, deneme /tmp/sa/<b>-T.png"""
import sys,time,json,os; sys.path.insert(0,'/root/yeni/saat')
from kasa import *
BIC=sys.argv[1] if len(sys.argv)>1 else 'genis'; DK=BIC=='dik'
A=Vector((-95,0,0)); Bz=7.0
def e_(t,a,b): t=max(0,min(1,(t-a)/(b-a))); return t*t*(3-2*t)
def l_(t,a,b): return max(0,min(1,(t-a)/(b-a)))
# --- tepsi yerleri: ad: (x,y,rz°,eğim°)
GENIS={'kapak':(57,-28,20,180),'kovan-koprusu':(34,25,-6,0),'denge-koprusu':(54,24,8,0),'tren-koprusu':(35,7,5,0),'kurma':(50.5,7,10,0),'ara':(60,8.5,0,0),
 'denge':(27.5,-7.5,30,39),'merkez':(28,-21.5,10,14),'ucuncu':(38.3,-18.5,80,26),'dort':(38.5,-8,200,19),'maşa-çarkı':(45.5,-3.5,130,44),'masa':(52,-3.2,60,40),'masa-koprusu':(61,-4,20,0),
 'kovan':(21.5,-31,0,0),'kapakcik':(34.2,-30.3,0,0),'yay':(6,-30,-75,0)}
DIKEY={'kapak':(22,-78,20,180),'kovan-koprusu':(-22,-33,-8,0),'tren-koprusu':(0,-31.5,4,0),'denge-koprusu':(20,-31,6,0),'kurma':(-29,-48,10,0),'ara':(-20.5,-48.5,0,0),'denge':(-9.5,-47,30,39),'merkez':(3,-48,10,14),'ucuncu':(13.5,-48,80,26),'dort':(22.5,-47,200,19),'maşa-çarkı':(30,-47.5,130,44),
 'masa':(-28,-79,60,40),'masa-koprusu':(-19,-79,20,0),'kovan':(-6,-61.5,0,0),'kapakcik':(6.5,-60,0,0),'yay':(-23,-62,40,0)}
YER=DIKEY if DK else GENIS
VID=['dv','mv0','mv1','kurma-v','ara-v','kv0','kv1','kv2','tv0','tv1','tv2']
VO=dict(zip(VID,[(-6,6,20),(-9.5,1,70),(-7,-3,140),(1,8,60),(6.5,4,160),(-1.5,1.5,100),(3,-1,30),(8,-2.5,75),(-3,-7.5,10),(3.5,-7,125),(8.5,-7.5,50)]))
SOK=['dv','denge-koprusu','denge','mv0','mv1','masa-koprusu','masa','kurma-v','kurma','ara-v','ara','kv0','kv1','kv2','kovan-koprusu','tv0','tv1','tv2','tren-koprusu','ucuncu','maşa-çarkı','dort','merkez','kovan','kapakcik','yay']
TAK1=['kapakcik','kovan','merkez','dort','maşa-çarkı','ucuncu','tren-koprusu','tv0','tv1','tv2']; TAK2=['kovan-koprusu','kv0','kv1','kv2','ara','ara-v','kurma','kurma-v','masa','masa-koprusu','mv0','mv1','denge','denge-koprusu','dv']
ZS={p:(1.36+i*.0205,1.36+i*.0205+.115) for i,p in enumerate(SOK)}; ZS['kapakcik']=(1.885,1.96); ZS['yay']=(1.885,1.985)
ZT={'kapakcik':(2.50,2.575),'kovan':(2.585,2.70)}
for i,p in enumerate(['merkez','dort','maşa-çarkı','ucuncu']): ZT[p]=(2.64+i*.028,2.74+i*.028)
ZT['tren-koprusu']=(2.77,2.875); [ZT.__setitem__(f'tv{i}',(2.835+i*.02,2.93+i*.02)) for i in range(3)]
for i,p in enumerate(TAK2): ZT[p]=(3.16+i*.0375,3.16+i*.0375+.115)
YAYGIT=(2.03,2.13); KAPAK_AC=(.62,.80,.98); KAPAK_KOY=(4.36,4.47,4.56)
def sayac():
    """[T, tezgâhtaki parça] eşikleri"""
    L=[(.97,1)]+[(b-.01,1) for a,b in ZS.values()]+[(YAYGIT[1],-1)]+[(b-.01,-1) for a,b in ZT.values()]+[(KAPAK_KOY[1],-1)]; L.sort(); n=0; R=[]
    for t,d in L: n+=d; R.append([round(t,3),n])
    return R
def noktalar(e):
    bpy.context.view_layer.update(); iv=e.matrix_world.inverted(); V=[]
    for o in e.children_recursive:
        if o.type in('MESH','CURVE','FONT'):
            m=iv@o.matrix_world; me=o.data if o.type=='MESH' else None
            
            if me: c=np.empty(len(me.vertices)*3,'f'); me.vertices.foreach_get('co',c); c=c.reshape(-1,3)
            else: c=np.array([tuple(q) for q in o.bound_box])
            V.append(c@np.array(m.to_3x3()).T+np.array(m.translation))
    return np.concatenate(V)
def mat(loc,q,s=1): return Matrix.LocRotScale(Vector(loc),q,Vector((s,s,s)))
def ara_(m1,m2,t,yuk,bek=0):
    """Kalk, taşı, indir"""
    if t<=0: return m1
    if t>=1: return m2
    l1,q1,s1=m1.decompose(); l2,q2,s2=m2.decompose(); u=e_(t,.08,.92); l=l1.lerp(l2,u); l.z=max(l1.z,l2.z)*0+l1.z+(l2.z-l1.z)*u+yuk*sin(pi*t)**.75; return Matrix.LocRotScale(l,q1.slerp(q2,e_(t,.15,.85)),s1.lerp(s2,u))
class Sahne:
    def __init__(s):
        s.sc=ac(); s.W=saat(); s.M,s.P=makine(); s.kp=kapak(); s.kp['e'].parent=None; P=s.P; P['kapak']=s.kp; P['yay']=eski_yay(); s.tt=tutucu(); s.yy=yeni_yay(0); s.cm=cimbiz(); s.yg=yagdanlik(); s.kir=kir()
        kutu(minder(),0,0,-3,900,700,3,0)
        s.dam=yumak(mal('#ffe9a8',.0,gec=1,ior=1.47),0,0,0,.27); s.damla2=tornala([(.13,-.16),(.27,-.10),(.36,-.03),(.30,.035),(.16,.075),(.0,.085)],mal('#ffe9a8',.0,gec=1,ior=1.47),48)
        s.W['kadran'].parent=None; s.yer={}; s.ev={}
        for k,p in P.items():
            if k=='ayar': continue
            e=p['e']; e.parent=None; e.matrix_world=Matrix(); V=noktalar(e); s.ev[k]=Matrix.Translation(p['ev'])@Matrix.Rotation(p.get('aci',0),4,'Z')
            if k in VID:
                dx,dy,rz=VO[k]; X,Y=YER['kapak'][:2]; q=Quaternion((0,0,1),rd(rz))@Quaternion((1,0,0),rd(-90+(9 if k[0]!='m' else 7) if k[-1]!='v' or k=='dv' else -72)); loc=(X+dx,Y+dy); ek=1.31
            else: X,Y,rz,eg=YER[k]; q=Quaternion((0,0,1),rd(rz))@Quaternion((0,1,0) if k!='kapak' else (1,0,0),rd(eg)); loc=(X,Y); ek=0
            z=-float((V@np.array(q.to_matrix())[2]).min())+ek; s.yer[k]=mat((*loc,z+.01),q)
        s.kutup=mat((*(A+Vector((33,-17,0) if not DK else (9,-37,0))).xy,s.yer['kapak'].translation.z),s.yer['kapak'].to_quaternion())
        k=bos_('rig'); s.rig=k; L=[isik('AREA',-46,66,86,62000,'#fffaf3',84,50,hedef=(0,0,3)),isik('AREA',84,-10,60,9000,'#eef4ff',18,70,hedef=(0,0,3)),isik('AREA',-70,-55,46,9000,'#ffffff',60,18,hedef=(0,0,3))]
        for o in L: o.parent=k
        hdri('studio',.85,40); nt=s.sc.world.node_tree; b=nt.nodes['Background']  # tepeye geniş, yumuşak bir ışık tavanı: üstten bakışta metal kararmasın
        tc=nt.nodes.new('ShaderNodeTexCoord'); sx=nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(tc.outputs['Generated'],sx.inputs[0]); mr=nt.nodes.new('ShaderNodeMapRange'); mr.interpolation_type='SMOOTHSTEP'; nt.links.new(sx.outputs[2],mr.inputs[0]); mr.inputs[1].default_value=.72; mr.inputs[2].default_value=.99; mr.inputs[3].default_value=0; mr.inputs[4].default_value=.62
        gn=nt.nodes.new('ShaderNodeTexNoise'); gn.inputs['Scale'].default_value=3.2; nt.links.new(tc.outputs['Generated'],gn.inputs['Vector']); mu=nt.nodes.new('ShaderNodeMath'); mu.operation='MULTIPLY'; nt.links.new(mr.outputs[0],mu.inputs[0]); m3=nt.nodes.new('ShaderNodeMapRange'); nt.links.new(gn.outputs[0],m3.inputs[0]); m3.inputs[1].default_value=.35; m3.inputs[2].default_value=.65; m3.inputs[3].default_value=.45; m3.inputs[4].default_value=1.3; nt.links.new(m3.outputs[0],mu.inputs[1])
        b2=nt.nodes.new('ShaderNodeBackground'); nt.links.new(mu.outputs[0],b2.inputs[1]); ad=nt.nodes.new('ShaderNodeAddShader'); nt.links.new(b.outputs[0],ad.inputs[0]); nt.links.new(b2.outputs[0],ad.inputs[1]); nt.links.new(ad.outputs[0],next(q for q in nt.nodes if q.type=='OUTPUT_WORLD').inputs[0])
        t=tornavida(); t.location=((16,38.5,3.9) if not DK else (4,33,3.9)); t.rotation_euler=(0,pi/2,rd(4 if not DK else 14)); s.tv=t
        for q in t.children_recursive: q.hide_render=DK
        s.cam=bpy.data.objects.new('kam',bpy.data.cameras.new('kam')); s.sc.collection.objects.link(s.cam); s.sc.camera=s.cam
    def durum(s,T):
        W,P=s.W,s.P; e=W['e']
        # saat ve çevrilişi
        yuzu=Quaternion((0,0,1),rd(-13)); c1=e_(T,.10,.60); c2=e_(T,4.54,4.84); a=pi*(1-c1) if T<3 else pi*c2; z=(6.76 if a>pi/2 else 7.02)+20*sin(a); r=rd(-13)*(1-c1 if T<3 else c2)
        e.rotation_mode='QUATERNION'; e.matrix_world=mat(A+Vector((0,0,z)),Quaternion((0,0,1),r)@Quaternion((0,1,0),a)); Wm=e.matrix_world.copy()
        # mekanizma
        B=mat((0,0,Bz),Quaternion()); M=Wm if T<1.10 or T>4.36 else ara_(Wm,B,l_(T,1.10,1.34),16) if T<2 else ara_(B,Wm,l_(T,4.14,4.36),16); s.M.matrix_world=M; s.kir.matrix_world=M
        for q in s.kir.children: q.hide_render=T>2.2
        kd=W['kadran']; kd.matrix_world=M@Matrix.Rotation(pi,4,'Y'); 
        # parçalar
        for k in P:
            if k in('ayar','kapak'): continue
            o=P[k]['e']; ev=M@s.ev[k]; y=s.yer[k]; a,b=ZS[k]
            if k in('kapakcik','yay'):  # önce kovanla taşınır
                kv=s.P['kovan']['e'].matrix_world; ev=kv@(Matrix.Translation((0,0,.8))@Matrix.Scale(.56,4) if k=='yay' else Matrix())
            if T<=a: m=ev
            elif T<2.0: m=ara_(ev,y,l_(T,a,b),7 if k in('kapakcik','yay') else 15)
            elif k=='yay': m=ara_(y,Matrix.Translation((-60 if not DK else -50,-30,30))@y,l_(T,*YAYGIT),10)
            else:
                a,b=ZT[k]; m=y if T<=a else ev if T>=b else ara_(y,ev,l_(T,a,b),13 if k!='kapakcik' else 6)
            if k=='kapakcik' and 1.0<T<2 and T<=a: m=ev
            o.matrix_world=m
            for q in o.children_recursive: q.hide_render=(k=='yay' and not 1.88<T<YAYGIT[1])
        # kapak
        kp=P['kapak']['e']; ev=Wm@s.ev['kapak']; a,b,c=KAPAK_AC
        if T<c: 
            u=l_(T,a,b); d=ev@Matrix.Translation((0,0,1.6*u))@Matrix.Rotation(2.6*pi*e_(T,a,b),4,'Z'); m=d if T<=b else ara_(d,s.kutup,l_(T,b,c),30)
        elif T<4.2: m=ara_(s.kutup,s.yer['kapak'],l_(T,1.12,1.34),12)
        else:
            a,b,c=KAPAK_KOY; ust=lambda u:ev@Matrix.Translation((0,0,1.6*(1-u)))@Matrix.Rotation(-2.6*pi*(1-u),4,'Z'); m=ara_(Matrix.Translation(s.kutup.translation-s.kutup.translation)@s.kutup,ust(0),l_(T,a,b),30) if T<b else ust(l_(T,b,c))
        kp.matrix_world=m
        # yeni yay ve cımbız
        w=e_(T,2.15,2.50); g=2.06<T<2.6; yeni_yay(w,s.yy); s.yy.hide_render=T<2.06; kv=P['kovan']['e'].matrix_world; s.yy.matrix_world=kv@Matrix.Translation((0,0,55*(1-e_(T,2.06,2.15))))@Matrix.Rotation(0,4,'Z')
        cgel=e_(T,2.50,2.60); uc=s.yy.matrix_world@Vector(s.yy['uc']); 
        for q in s.cm.children_recursive: q.hide_render=not g
        s.cm.matrix_world=Matrix.Translation(uc+Vector((18*cgel,10*cgel,45*cgel+.7)))@Matrix.Rotation(rd(28),4,'Z')@Matrix.Rotation(rd(-38),4,'Y')
        # yağdanlık ve damla (üçüncü çarkın üst taşı)
        J=M@Vector((*C.UCUNCU,3.93)); gel=1-e_(T,2.82,2.98)+e_(T,3.07,3.2); od=.30+.25*l_(T,3.0,3.06)*0; uc=J+Vector((.10,0,.42))+Vector((22,6,34))*gel
        for q in s.yg.children_recursive: q.hide_render=not 2.8<T<3.2
        s.yg.matrix_world=Matrix.Translation(uc)@Matrix.Rotation(rd(20),4,'Z')@Matrix.Rotation(rd(47),4,'Y')
        s.dam.hide_render=not 2.8<T<3.03; s.dam.location=uc+Vector((-.03,0,-.14)); s.dam.scale=(.85,.85,1.12)
        k=e_(T,3.0,3.08); s.damla2.hide_render=not T>=3.03; s.damla2.location=J+Vector((0,0,-.005)); s.damla2.scale=(1,1,.75+.25*k)
        if T>3.03: s.damla2.matrix_world=M@Matrix.Translation((*C.UCUNCU,3.925))
        # denge ve yürüyen takım
        g=e_(T,3.80,3.96); phi=rd(118)*g*sin(2*pi*(T-3.80)/.31) if T>3.8 else 0; d=P['denge']
        if T>3.7 and abs(phi)>1e-4: d['e'].matrix_world=d['e'].matrix_world@Matrix.Rotation(phi,4,'Z')
        spiral(phi if T>3.7 else 0,d['spiral'])
        if T>3.8:
            vur=int((T-3.80)/.155)+l_(((T-3.80)/.155)%1,.4,.6); al=-vur*pi/15*2/2; P['masa']['e'].matrix_world=P['masa']['e'].matrix_world@Matrix.Rotation(rd(9)*(1 if cos(2*pi*(T-3.8)/.31)>0 else -1)*g,4,'Z')
            for k,o in(('maşa-çarkı',1),('dort',-.1),('ucuncu',.1/7.5),('merkez',-.1/60)): P[k]['e'].matrix_world=P[k]['e'].matrix_world@Matrix.Rotation(al*o,4,'Z')
        P['ayar'].rotation_euler=(0,0,rd(-10+8*e_(T,4.02,4.12)))
        # yaş, ibreler
        yas=1. if T<3 else 0.; W['yas_k'].default_value=yas; W['yas_c'].default_value=yas; sa,dk,sn=(3,47,22) if T<3 else (10,9,34+3*(T-5)*0); f=lambda v:-2*pi*v
        W['akrep'].rotation_euler=(0,0,f((sa+dk/60)/12)); W['yelkovan'].rotation_euler=(0,0,f((dk+sn/60)/60)); W['saniye'].rotation_euler=(0,0,f(sn/60))
        s.kamera(T)
    def kamera(s,T):
        yk=s.yer['kovan'].translation; a=A
        # T: hedef, uzaklık, yön, yükseliş, en, kayma x, kayma y, açıklık(mm)
        if not DK: K=[(0,(a.x,0,8),250,-90,50,86,-.17,0,5.5),(.5,(a.x+2,0,14),250,-88,52,92,-.15,0,4),(1,(a.x,-1,9),240,-90,60,72,-.175,-.01,5),(1.5,(4,0,6),320,-90,72,112,0,0,5),(2,(6.0,-3.4,3),340,-90,79,133,0,0,4),
            (2.33,(yk.x,yk.y,4),130,-76,40,36,-.06,.03,5),(2.68,(2,-6,10),190,-84,54,58,-.05,0,5),(3,(-3.8,-4.15,11),120,-74,40,25,-.19,.03,5),(3.45,(3,-1,9),220,-88,60,66,-.06,0,5),(4,(2.4,-.6,10),170,-82,50,45,-.17,.0,4.6),(4.4,(a.x,0,14),240,-90,58,96,-.12,0,4),(5,(a.x,0,8),250,-90,55,80,-.175,0,5.5)]
        else: K=[(0,(a.x,0,8),260,-90,56,50,0,.2,5),(.5,(a.x,-2,14),270,-89,56,60,0,.17,4),(1,(a.x,-5,8),260,-90,63,48,0,.24,4.5),(1.5,(0,-14,6),330,-90,74,70,0,.1,5),(2,(0,-8.5,3),360,-90,81,82,0,.0,4),
            (2.33,(yk.x,yk.y,4),140,-76,44,27,0,.12,4.5),(2.68,(0,-6,10),200,-84,56,42,0,.12,5),(3,(-3.2,-4.15,11),135,-80,44,17,0,-.2,4.6),(3.45,(1,-6,9),230,-88,62,46,0,.12,5),(4,(4.4,-2.2,11),165,-82,52,24.5,0,.27,4.4),(4.4,(a.x,-2,14),260,-90,60,58,0,.15,4),(5,(a.x,0,8),260,-90,60,47,0,.2,5)]
        t=[k[0] for k in K]; V=np.array([[*k[1],math.log(k[2]),k[3],k[4],math.log(k[5]),*k[6:]] for k in K]); i=min(len(K)-2,max(0,sum(1 for q in t if q<=T)-1)); h=t[i+1]-t[i]; u=(T-t[i])/h
        def tan(j): 
            if j in(0,len(K)-1) or t[j]==int(t[j]): return 0*V[0]
            return (V[j+1]-V[j-1])/(t[j+1]-t[j-1])
        v=V[i]*(2*u**3-3*u*u+1)+tan(i)*h*(u**3-2*u*u+u)+V[i+1]*(-2*u**3+3*u*u)+tan(i+1)*h*(u**3-u*u)
        H=Vector(v[:3]); uz=math.exp(v[3]); az,el=rd(v[4]),rd(v[5]); en=math.exp(v[6]); c=s.cam.data; s.cam.location=H+Vector((cos(az)*cos(el),sin(az)*cos(el),sin(el)))*uz; s.cam.rotation_euler=(H-s.cam.location).to_track_quat('-Z','Y').to_euler()
        c.sensor_fit='HORIZONTAL'; c.sensor_width=36; c.lens=36*uz/en; c.shift_x=v[7]; c.shift_y=v[8]; c.clip_start=5; c.clip_end=3000; c.dof.use_dof=True; c.dof.focus_distance=uz; c.dof.aperture_fstop=c.lens/1000/v[9]; c.dof.aperture_blades=0; s.rig.location=(H.x,H.y*.6,0)
    def ayar(s,px,py,orn):
        r,c,v=s.sc.render,s.sc.cycles,s.sc.view_settings; r.resolution_x,r.resolution_y=px,py; r.image_settings.file_format='PNG'; r.image_settings.color_mode='RGB'; c.samples=orn; c.use_adaptive_sampling=True; c.adaptive_threshold=.02; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.max_bounces=9; c.transmission_bounces=8; c.sample_clamp_indirect=6; c.caustics_reflective=False; c.caustics_refractive=False; c.use_animated_seed=False; c.seed=3; r.use_persistent_data=True; v.view_transform='AgX'; v.look='AgX - High Contrast'; v.exposure=float(os.environ.get('E',.22))
    def cek(s,T,yol): t=time.time(); s.durum(T); bpy.context.view_layer.update(); s.sc.render.filepath=yol+'.g.png'; bpy.ops.render.render(write_still=True); os.replace(yol+'.g.png',yol); print('@@',yol,round(time.time()-t,1),flush=True)
def anlar():
    L=[]
    for a,b,d in((0,.10,.1),(.10,.62,.047),(.62,1.0,.054),(1.0,1.1,.1),(1.10,1.34,.06),(1.34,1.98,.0457),(1.98,2.06,.04),(2.06,2.6,.054),(2.6,2.96,.045),(2.96,3.2,.048),(3.2,3.8,.05),(3.8,4.14,.0378),(4.14,4.56,.06),(4.56,4.86,.05),(4.86,5.0,.07)):
        n=max(1,round((b-a)/d)); L+=[round(a+(b-a)*i/n,3) for i in range(n)]
    return sorted(set([0,1,2,3,4,5]+[t for t in L if min(abs(t-i) for i in range(6))>.012]))
if __name__=='__main__':
    mod=sys.argv[2]; KK='/root/yeni/saat/k'
    if mod=='bilgi': print(len(anlar()),sayac()); sys.exit()
    S=Sahne(); T0=time.time(); print('kuruldu',flush=True)
    if mod=='dene':
        px=int(sys.argv[4]) if len(sys.argv)>4 else 600; S.ayar(px,px*2//3 if not DK else px*2,int(sys.argv[5]) if len(sys.argv)>5 else 12)
        for t in map(float,sys.argv[3].split(',')): S.cek(t,f'/tmp/sa/{BIC}-{t:.3f}.png')
    if mod=='durak':
        os.makedirs(f'{KK}/durak-{BIC}',exist_ok=True); S.ayar(*((2160,1440) if not DK else (1080,2160)),int(os.environ.get('N',40)))
        for i in ([int(q) for q in sys.argv[3].split(',')] if len(sys.argv)>3 else range(6)):
            y=f'{KK}/durak-{BIC}/{i}.png'; os.path.exists(y) or S.cek(i,y)
    if mod=='ek':  # aşağıdaki bölümün fotoğrafı: kapağın içi, kazınmış tarihler, vidalar
        px,orn=int(sys.argv[3]),int(sys.argv[4]); S.ayar(px,px*2//3,orn); S.kamera_ek=1; y=YER['kapak']; S.durum(2.0); H=Vector((y[0]-2.5,y[1]+.5,1.5)); az,el,uz,en=rd(-108),rd(56),170,38
        c=S.cam.data; S.cam.location=H+Vector((cos(az)*cos(el),sin(az)*cos(el),sin(el)))*uz; S.cam.rotation_euler=(H-S.cam.location).to_track_quat('-Z','Y').to_euler(); c.shift_x=c.shift_y=0; c.lens=36*uz/en; c.dof.focus_distance=uz; c.dof.aperture_fstop=c.lens/1000/5; S.rig.location=(H.x,H.y,0); bpy.context.view_layer.update(); S.sc.render.filepath=sys.argv[5]; bpy.ops.render.render(write_still=True); print('@@ ek')
    if mod=='kare':
        sure=float(sys.argv[3]); os.makedirs(f'{KK}/{BIC}',exist_ok=True); S.ayar(*((1350,900) if not DK else (720,1440)),int(os.environ.get('N',18))); L=anlar(); sira=[t for t in L if t==int(t)]
        for a in(8,4,2,1): sira+=[t for t in L[::a] if t not in sira]
        for t in sira:
            y=f'{KK}/{BIC}/{t:.3f}.png'
            if os.path.exists(y): continue
            if time.time()-T0>sure: print('@@ sure doldu'); break
            S.cek(t,y)
        else: print('@@ TAMAM')
