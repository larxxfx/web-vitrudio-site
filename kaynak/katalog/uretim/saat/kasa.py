"""Kasa, kadran, ibreler, cam, arka kapak, tutucu, takımlar. Kasa 'ön' çerçevede kurulur (z = kadran yönü)."""
from makine import *
from mathutils import Matrix,Quaternion
F_='/root/yeni/saat/f/'
def resim(ad,renk=True): i=bpy.data.images.load(F_+ad,check_existing=True); i.colorspace_settings.name='sRGB' if renk else 'Non-Color'; return i
def duz_uv(n,R):
    x,y,z=n.ayir(n.p); return n.xyz(n.m('ADD',n.m('DIVIDE',x,2*R),.5),n.m('ADD',n.m('DIVIDE',y,2*R),.5),0)
def kadran_mal():
    m=mal('#ffffff',.42,0,.15); n=N(m); u=duz_uv(n,15.65); T=[]
    for ad in('kadran-eski.png','kadran-temiz.png'): t=n.nt.nodes.new('ShaderNodeTexImage'); t.image=resim(ad); n.koy(t.inputs[0],u); T.append(t.outputs[0])
    v=n.nt.nodes.new('ShaderNodeValue'); v.label='yas'; n.koy(n.b.inputs['Base Color'],n.kar(v.outputs[0],T[1],T[0])); bp=n.nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.06; bp.inputs['Distance'].default_value=.05; n.koy(bp.inputs['Height'],n.gur(n.p,5,5,.7)); n.koy(n.b.inputs['Normal'],bp.outputs[0]); return m,v.outputs[0]
def cam_mal():
    """Pleksi: gölge ışını geçirir. yeni=0 çizik, 1 temiz"""
    m=mal('#ffffff',.0,0,gec=1,ior=1.49); n=N(m); n.b.inputs['Specular IOR Level'].default_value=.32; t=n.nt.nodes.new('ShaderNodeTexImage'); t.image=resim('cizik.png',False); n.koy(t.inputs[0],duz_uv(n,16.3)); v=n.nt.nodes.new('ShaderNodeValue'); v.label='yas'; k=n.m('MULTIPLY',t.outputs[0],v.outputs[0])
    n.koy(n.b.inputs['Roughness'],n.m('MULTIPLY',k,.5)); bp=n.nt.nodes.new('ShaderNodeBump'); bp.invert=True; bp.inputs['Strength'].default_value=.7; bp.inputs['Distance'].default_value=.05; n.koy(bp.inputs['Height'],k); n.koy(n.b.inputs['Normal'],bp.outputs[0])
    beyaz=n.nt.nodes.new('ShaderNodeBsdfDiffuse'); beyaz.inputs[0].default_value=(.8,.8,.78,1); m1=n.nt.nodes.new('ShaderNodeMixShader'); n.koy(m1.inputs[0],n.m('MULTIPLY',k,.9)); n.nt.links.new(n.b.outputs[0],m1.inputs[1]); n.nt.links.new(beyaz.outputs[0],m1.inputs[2])
    lp=n.nt.nodes.new('ShaderNodeLightPath'); tr=n.nt.nodes.new('ShaderNodeBsdfTransparent'); m2=n.nt.nodes.new('ShaderNodeMixShader'); n.koy(m2.inputs[0],n.m('MAXIMUM',lp.outputs['Is Shadow Ray'],lp.outputs['Is Diffuse Ray'])); n.nt.links.new(m1.outputs[0],m2.inputs[1]); n.nt.links.new(tr.outputs[0],m2.inputs[2]); o=next(q for q in n.nt.nodes if q.type=='OUTPUT_MATERIAL'); n.nt.links.new(m2.outputs[0],o.inputs[0]); return m,v.outputs[0]
def ibre(uz,kuy,gen,z,m,r=.55,tip='yaprak'):
    X,Y=C.g(.03,uz+1); t=np.clip(Y/uz,0,1); w=gen*np.sin(np.pi*np.clip(t,0,1)**.62)**.8*.5+.07; F=np.where((Y>0)&(Y<uz),np.abs(X)-w,9.); F=C.smin(F,np.hypot(X,Y)-r,.25)
    if kuy: F=C.smin(F,np.maximum(np.abs(X)-.13,np.maximum(Y,-Y-kuy)),.15)
    return levha(C.kontur(X,Y,F,.07)[:1],z,z+.2,m,m,m,pah=.16 if gen>.5 else .05)
def saat():
    """Dönen: {'e':saat boşluğu, 'kadran':..., ibreler, yas değerleri}"""
    e=bos_('saat'); on=bos_('on'); on.parent=e; on.rotation_euler=(0,pi,0); R={}
    fp=parlak('#d4d4d2',.10); yan=firca('#c6c7c7',(0,0,1),.26,.10,16)
    yan=halkali('#c6c7c7',.24,3.5,.12,.6)
    kasa=tornala([(15.7,-5.3,0),(17.2,-5.3,0),(17.5,-5.05,0),(18.0,-4.3,0),(18.12,-1,1),(18.05,2.7,1),(17.85,3.05,0),(17.55,3.15,0),(17.6,3.35,0),(17.45,4.1,0),(17.0,4.75,0),(16.5,5.0,0),(16.25,4.95,0),(16.2,4.6,0),(15.72,2.75,0),(15.72,2.2,0),(14.3,2.2,0),(14.3,.05,0),(15.7,.05,2),(15.7,-5.3,2)],[fp,yan,gunes('#bfc0bf',.3)],256); kasa.parent=on
    K=[(13.6,2.6),(16.6,2.75),(18.4,2.45),(20.0,1.5),(21.4,.2),(22.2,-1.5),(22.6,-3.3),(22.35,-4.3),(21.7,-4.7),(20.6,-4.45),(19.4,-4.35),(17.0,-4.75),(13.6,-5.0)]
    kn=C.yeniden(np.array(C.yumusak(K,8)+[K[0]])[:-1],.22); kn=kn if C.alan(kn)>0 else kn[::-1]; B=Matrix(((0,0,1,0),(1,0,0,0),(0,1,0,0),(0,0,0,1)))
    for sx in(-1,1):
        for sy in(0,1):
            k=levha([kn],-1.55,1.55,firca('#c9caca',(1,0,0),.2,.08,18),fp,fp,pah=.34,altpah=.34); k.parent=on; k.matrix_local=Matrix.Rotation(pi*sy,4,'Z')@Matrix.Translation((sx*10.65,0,0))@B
    for s in(-1,1):
        o=tornala([(0,-9.2),(.45,-9.2),(.45,-8.7),(.8,-8.65),(.8,8.65),(.45,8.7),(.45,9.2),(0,9.2)],parlak('#aeb0b2',.18),40); o.parent=on; o.rotation_euler=(0,pi/2,0); o.location=(0,s*20.1,-1.9)
    # kurma kolu
    kr=bos_('kol'); kr.parent=on; kr.location=(18.1,0,.95); kr.rotation_euler=(0,pi/2,0); P=[]; nd=40
    for i in range(nd):
        a=2*pi*i/nd; w=2*pi/nd
        for f,r in((-.42,2.62),(-.2,2.95),(.2,2.95),(.42,2.62)): P.append((r*cos(a+f*w),r*sin(a+f*w)))
    for o in(levha([np.array(P)],.55,2.75,fp,fp,parlak('#c9caca',.14),pah=.22,altpah=.22),tornala([(0,2.7),(2.3,2.75),(2.1,3.0),(1.2,3.15),(0,3.2)],fp),tornala([(1.5,-.4),(1.5,.6)],parlak('#8d8f91',.2),48)): o.parent=kr
    # kadran takımı: mekanizmayla birlikte çıkabilir
    kd=bos_('kadran'); kd.parent=on; m,R['yas_k']=kadran_mal(); o=tornala([(0,2.44),(15.6,2.44),(15.66,2.4),(15.66,2.22),(0,2.22)],[m]); o.data.materials.append(halkali('#b99a5c',.35))
    for f in o.data.polygons:
        if f.center.z<2.43: f.material_index=1
    o.parent=kd; cz=mavi(.12)
    for ad,a in(('akrep',(8.0,0,1.3,2.85,cz,.8)),('yelkovan',(12.9,0,1.0,3.25,cz,.68))): h=bos_(ad,[ibre(*a)]); h.parent=kd; R[ad]=h
    s_=bos_('saniye',[ibre(3.1,1.1,.22,2.66,cz,.36)]); s_.parent=kd; s_.location=(0,-6.5,0); R['saniye']=s_
    for o in(tornala([(0,3.62),(.36,3.6),(.42,3.52),(.42,2.5)],parlak('#dadbdc',.07),40),): o.parent=kd
    m,R['yas_c']=cam_mal(); c=tornala([(16.22,4.4),(16.22,5.5),(15.9,5.85),(15.0,6.15),(12,6.55),(8,6.83),(4,6.97),(0,7.0),(0,6.1),(4,6.07),(8,5.93),(12,5.65),(14.6,5.2),(15.1,4.9),(15.2,4.4),(16.22,4.4)],m,192,kes=50); c.parent=on; R['cam']=c
    R.update(e=e,on=on,kadran=kd); return R
def kapak():
    """Arka kapak, dışa bakan yüz z yukarı. Taban (kasaya oturan yüz) z=0"""
    e=bos_('kapak'); g=gunes('#c3c4c4',.26,.09,60); pr=parlak('#d2d2d0',.10); X,Y=C.g(.05,17.5); r=np.hypot(X,Y); F=r-16.35
    for i in range(6): a=pi/3*i+.3; u=X*cos(a)+Y*sin(a); v=-X*sin(a)+Y*cos(a); F=C.smax(F,-np.maximum(14.95-u,np.abs(v)-1.7),.12)
    L=[tornala([(0,.12),(14.2,.10),(14.6,-.05),(14.6,-.95),(15.5,-.95),(15.58,-.85),(15.58,0),(16.7,0),(16.95,.2),(16.95,.62),(16.75,.78),(0,.78)],[gunes('#bcbcb8',.3,.035,70),g,pr],192),levha(C.kontur(X,Y,F,.14)[:1],.7,1.42,g,pr,pr,pah=.24)]
    for f in L[0].data.polygons:
        if f.center.z>.15 or f.center.xy.length>14.3: f.material_index=2
    kz=mal('#3a3a3c',.5,.6); t='PASLANMAZ ÇELİK · 17 TAŞ · YELKOVAN · '; n=len(t)
    for i,c in enumerate(t):
        if c==' ': continue
        a=-2*pi*i/n; L.append(yaz(c,kz,11.6*sin(-a),11.6*cos(a),1.421,1.35,'yazi.ttf',a))
    for tt,x,y,b,a in(('3·84',-4,4.5,1.5,.25),('11·97',4.6,1.2,1.35,-.12),('6·12',-2.4,-5.2,1.4,.1)) if 'ek' not in sys.argv else (('3·84',-4,4.5,1.5,.25),('11·97',-10.6,1.4,1.35,.12),('6·12',-3.6,10.6,1.4,.2)): # eski ustaların kazıdığı tarihler, iç yüzde
        o=yaz(tt,kz,x,y,.100,b*1.25,'ince.ttf',a); o.rotation_euler=(pi,0,a); L.append(o)
    for o in L: o.parent=e
    return dict(e=e,ev=(0,0,5.3),alt=-.95,ust=1.42)
def tutucu():
    m=mal('#8b9a92',.45,kabart=.03,olcek=3); a=np.linspace(0,2*pi,360,endpoint=False); r=np.minimum(20.6,18.9/np.maximum(np.abs(np.cos(a)),.2)); P=np.c_[r*np.cos(a),r*np.sin(a)]
    L=[levha([C.yeniden(P,.3),C.cember((0,0),14.3,delik=True)],0,6.2,m,m,m,pah=.5,altpah=.3)]
    for s in(-1,1): L.append(tornala([(0,0),(2.2,0),(2.4,.2),(2.4,1.0),(2.1,1.25),(0,1.25)],gunes('#c9caca',.24,.05),64)); L[-1].location=(s*16.7*cos(rd(-62)),16.7*sin(rd(-62))*1,6.2)
    return bos_('tutucu',L)
def cimbiz(m=None):
    """Uç orijinde, gövde +x yönünde, iki kanat y'de"""
    m=m or firca('#c4c6c7',(1,0,0),.24,.08,16); e=bos_('cimbiz')
    for s in(-1,1):
        P=[(0,.12),(6,.42),(16,1.6),(32,3.9),(60,4.4),(96,3.2),(112,2.6)]; ust=C.yumusak(P,8); K=np.array(ust+[(x,-y) for x,y in ust[::-1]]); K=C.yeniden(K,.6); K=K if C.alan(K)>0 else K[::-1]
        o=levha([K],-.45,.45,m,parlak('#d5d6d7',.1),m,pah=.12,altpah=.12); o.parent=e; o.rotation_euler=(pi/2,0,0); o.rotation_euler=(pi/2+0,0,rd(3.1)*s); o.location=(0,.18*s,0)
        for v in o.data.vertices: x=v.co.x; v.co.z+=-s*(.0011*max(0,x-40)**1.75)*.5
    return e
def yagdanlik():
    """Uç orijinde, sap +z"""
    cl=parlak('#cdd0d2',.10); K=mal('#c2183f',.28,kat=.6); L=[]
    X,Y=C.g(.01,1.2); F=C.smin(np.hypot(X*2.0,(Y-.42))-.36,np.maximum(np.abs(X)-.085,np.maximum(-(Y-.3),Y-1.15)),.1); o=levha(C.kontur(X,Y,F,.03)[:1],-.05,.05,cl,cl,cl,pah=.025,altpah=.025); o.rotation_euler=(pi/2,0,0); L.append(o)
    L.append(tornala([(0,1.0),(.10,1.05),(.16,4),(.42,16),(.8,22),(1.0,24),(1.0,26)],cl,48)); pr_=[(1.0,25.5),(1.9,26),(2.0,26.5)]
    for i in range(18): pr_+=[(2.0,27+i*1.1),(1.82,27.3+i*1.1),(1.82,27.6+i*1.1),(2.0,27.9+i*1.1)]
    pr_+=[(2.0,48),(2.4,52),(2.4,70),(1.6,74),(0,74)]; L.append(tornala(pr_,K,64)); return bos_('yagdanlik',L)
def tornavida():
    """Yatık: x boyunca, uç -x"""
    cl=parlak('#cfd1d3',.12); L=[tornala([(0,0),(.55,0),(.62,3),(.9,6),(1.1,8),(1.1,30),(2.2,31),(2.2,33)],cl,48)]; P=[]; nd=22
    for i in range(nd):
        a=2*pi*i/nd; w=2*pi/nd
        for f,r in((-.4,2.75),(-.2,3.0),(.2,3.0),(.4,2.75)): P.append((r*cos(a+f*w),r*sin(a+f*w)))
    L.append(levha([np.array(P)],33,78,cl,cl,firca('#c2c4c5',(0,0,1),.25),pah=.4,altpah=.4)); L.append(tornala([(0,78),(2.3,78),(2.3,80),(3.6,80.3),(3.7,81),(3.7,85),(3.2,86),(0,86.2)],mal('#c2183f',.35,.0,.4),64)); e=bos_('tornavida',L); return e
def eski_yay():
    """Kopmuş ana yay: gevşek sarım + ayrı parça. Kırık uçlar bakışır."""
    m=metal('#5b5a5e',.34); n=N(m); n.koy(n.b.inputs['Base Color'],n.kar(n.rampa(n.gur(n.p,.55,5),.42,.66),lin('#5d6470'),lin('#7b4e30'))); n.koy(n.b.inputs['Roughness'],n.rampa(n.gur(n.p,.9,4),.4,.65,.24,.6))
    t=np.linspace(0,1,700); th=2*pi*4.3*t; r=1.7+6.6*t**1.35; A=np.c_[r*np.cos(th),r*np.sin(th)*.96,.02+0*t]; k=int(700*.93); a=serit(A[:k],.17,1.5,m,'yay-a'); B=A[k+4:].copy(); q=np.linspace(0,1,60); a1=th[-1]; ek=np.c_[(8.3+q*2.6)*np.cos(a1+q*1.5),(8.3+q*2.6)*np.sin(a1+q*1.5),.02+0*q]; B=np.vstack([B,ek[1:]]); c=B[0].copy(); b=serit(B-c,.17,1.5,m,'yay-b'); b.location=c+np.array([3.2,-2.6,0]); b.rotation_euler=(0,0,.55); return dict(e=bos_('yay',[a,b]),ev=(*C.KOVAN,.8),alt=0)
def yeni_yay(w,o=None,N_=1500):
    """w: 0 boşta .. 1 tümü kovanda. Kovan ekseninde, z kovan ölçüsünde"""
    m=parlak('#d6d8d8',.12); tur=11.; ic=5.12-.185*tur*w; tw=2*pi*tur*w; son_=1.15 if w>.999 else 1.15+1.9*(1-w)
    n1=int(N_*(.75*w+.02)); n2=N_-n1; th1=np.linspace(0,tw,n1); r1=5.12-(5.12-ic)*np.linspace(0,1,n1); z1=np.full(n1,.84); q=np.linspace(0,1,n2+1)[1:]; th2=tw+q*2*pi*son_; rs=1.32+(11.5-1.32)*min(1,(1-w)*1.6)**.8; r2=ic+(rs-ic)*q; ku=min(1,(1-w)*3); z2=.84+ku*(3.0*np.clip(q*3.2,0,1)**1.5+13*q**1.6); P=np.c_[np.r_[r1*np.cos(th1),r2*np.cos(th2)],np.r_[r1*np.sin(th1),r2*np.sin(th2)],np.r_[z1,z2]]; o=serit(P,.105,1.4,m,'yeniyay',o); o['uc']=[float(x) for x in P[-1]]; return o

def kir():
    """Kurumuş yağ: alt plakadaki taşların çevresinde koyu, düzensiz lekeler"""
    m=mal('#6b4413',.22,0,.5); n=N(m); g=n.gur(n.p,2.2,5,.65); n.koy(n.b.inputs['Alpha'],n.rampa(g,.36,.6,.25,.95)); L=[]; q=np.random.default_rng(3)
    for c,z,r in((C.UCUNCU,.03,1.5),(C.DORT,.03,1.35),(C.ESK,-.66,1.3),(C.MASA,-.66,1.2),(C.DENGE,-.66,1.4),(C.MERKEZ,-.66,1.7),(C.KOVAN,-.67,2.9)):
        a=np.linspace(0,2*pi,90,endpoint=False); f=q.random(4)*6.3; R=r*(1+.16*np.sin(2*a+f[0])+.12*np.sin(3*a+f[1])+.07*np.sin(5*a+f[2])); d=C.cember((0,0),.79 if c!=C.KOVAN else 1.62,60,True); o=levha([np.c_[R*np.cos(a),R*np.sin(a)],d],z-.01,z,m,m,m,pah=.004); o.location=(*c,0); L.append(o)
    return bos_('kir',L)
