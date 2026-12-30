"""Markasız, 1950'ler ölçüsünde berber koltuğu. Önü -Y. Metre."""
import sys; sys.path.insert(0,'/root/oda')
from lib import *
from math import sin,cos,pi,radians as rd,hypot
from mathutils import noise,Matrix

# ------------------------------------------------------------ malzemeler
def deri_mal(h,yipran=.6):
    """Boyalı dana derisi: ince gözenek, dikişe yakın koyulaşma, üst yüzde hafif aşınma parlaklığı."""
    m=mal(h,.42); nt=m.node_tree; b=nt.nodes['Principled BSDF']; I=b.inputs; N=nt.nodes.new; L=nt.links.new
    tc=N('ShaderNodeTexCoord')
    v=N('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value=420; v.feature='DISTANCE_TO_EDGE'; L(tc.outputs['Object'],v.inputs['Vector'])
    n=N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=95; n.inputs['Detail'].default_value=8; L(tc.outputs['Object'],n.inputs['Vector'])
    n2=N('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value=9; n2.inputs['Detail'].default_value=6; n2.inputs['Distortion'].default_value=1.2; L(tc.outputs['Object'],n2.inputs['Vector'])
    b1=N('ShaderNodeBump'); b1.inputs['Strength'].default_value=.22; b1.inputs['Distance'].default_value=.0006; L(v.outputs[0],b1.inputs['Height'])
    b2=N('ShaderNodeBump'); b2.inputs['Strength'].default_value=.35; b2.inputs['Distance'].default_value=.0016; L(n.outputs[0],b2.inputs['Height']); L(b1.outputs[0],b2.inputs['Normal'])
    b3=N('ShaderNodeBump'); b3.inputs['Strength'].default_value=.45; b3.inputs['Distance'].default_value=.006; L(n2.outputs[0],b3.inputs['Height']); L(b2.outputs[0],b3.inputs['Normal']); L(b3.outputs[0],I['Normal'])
    a=lin(h); g=N('ShaderNodeNewGeometry'); r=N('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=.44; r.color_ramp.elements[1].position=.56
    r.color_ramp.elements[0].color=tuple(c*.55 for c in a[:3])+(1,); r.color_ramp.elements[1].color=tuple(min(1,c*1.12) for c in a[:3])+(1,); L(g.outputs['Pointiness'],r.inputs[0])
    mx=N('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs[0].default_value=yipran; L(r.outputs[0],mx.inputs[6]); r2=N('ShaderNodeValToRGB'); r2.color_ramp.elements[0].position=.3; r2.color_ramp.elements[0].color=(.6,.6,.6,1); r2.color_ramp.elements[1].position=.62; L(n2.outputs[0],r2.inputs[0]); L(r2.outputs[0],mx.inputs[7]); L(mx.outputs[2],I['Base Color'])
    mr=N('ShaderNodeMapRange'); mr.inputs['From Min'].default_value=.3; mr.inputs['From Max'].default_value=.7; mr.inputs['To Min'].default_value=.34; mr.inputs['To Max'].default_value=.52; L(n2.outputs[0],mr.inputs[0]); L(mr.outputs[0],I['Roughness'])
    I['Specular IOR Level'].default_value=.5
    return m
def krom_mal():
    m=mal('#e4e6e7',.07,1); nt=m.node_tree; b=nt.nodes['Principled BSDF']; tc=nt.nodes.new('ShaderNodeTexCoord'); n=nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=16; n.inputs['Detail'].default_value=8; nt.links.new(tc.outputs['Object'],n.inputs[0])
    mr=nt.nodes.new('ShaderNodeMapRange'); mr.inputs['From Min'].default_value=.35; mr.inputs['From Max'].default_value=.75; mr.inputs['To Min'].default_value=.045; mr.inputs['To Max'].default_value=.15; nt.links.new(n.outputs[0],mr.inputs[0]); nt.links.new(mr.outputs[0],b.inputs['Roughness'])
    bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.05; bp.inputs['Distance'].default_value=.002; nt.links.new(n.outputs[0],bp.inputs['Height']); nt.links.new(bp.outputs[0],b.inputs['Normal']); return m
def emaye_mal(h='#eceae3'): return mal(h,.24,kat=.85,kabart=.05,olcek=7,oyna=.03)

# ------------------------------------------------------------ biçimler
def cevre(w,d,r,n=26):
    """Yuvarlak köşeli dikdörtgen: (nokta, dış normal) listesi, eşit aralıklı kenar noktalarıyla"""
    P=[]; hx,hy=w/2-r,d/2-r
    for cx,cy,a0 in((hx,hy,0),(-hx,hy,90),(-hx,-hy,180),(hx,-hy,270)):
        for i in range(n+1):
            a=rd(a0+90*i/n); P.append((cx+r*cos(a),cy+r*sin(a),cos(a),sin(a)))
    Q=[]
    for i,p in enumerate(P):
        q=P[(i+1)%len(P)]; Q.append(p); l=hypot(q[0]-p[0],q[1]-p[1]); k=int(l/.008)
        for j in range(1,k): t=j/k; Q.append((p[0]+(q[0]-p[0])*t,p[1]+(q[1]-p[1])*t,p[2],p[3]))
    return Q
def orgu(halkalar,m,kapa=(True,True),es=lambda v:v):
    """Halkaları (aynı sayıda nokta) birbirine diker"""
    bm=bmesh.new(); R=[[bm.verts.new(es(Vector(p))) for p in h] for h in halkalar]; n=len(R[0])
    for a,b in zip(R,R[1:]):
        for i in range(n): bm.faces.new((a[i],a[(i+1)%n],b[(i+1)%n],b[i]))
    if kapa[0]: bm.faces.new(R[0][::-1])
    if kapa[1]: bm.faces.new(R[-1])
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces); return bmob(bm,m)
def cerceve(m,w,d,r,prof,es=lambda v:v,kapa=(True,True)):
    """prof: [(dışa kaçıklık, z)]"""
    C=cevre(w,d,r); return orgu([[(x+nx*o,y+ny*o,z) for x,y,nx,ny in C] for o,z in prof],m,kapa,es)
def yuv(o,z,r,k=5,yon=1):
    """köşe yuvarlatma yardımcıları: (o,z) köşesinde çeyrek daire"""
    return [(o-r+r*cos(a),z-yon*r+yon*r*sin(a)) for a in [pi/2*i/k for i in range(k+1)]]
def fitil(m,w,d,r,o,z,kal=.0042,es=lambda v:v,zf=None):
    C=cevre(w,d,r); n=10; H=[]
    for j in range(n):
        a=2*pi*j/n; H.append([(x+nx*(o+kal*cos(a)),y+ny*(o+kal*cos(a)),z+(zf(x,y) if zf else 0)+kal*sin(a)) for x,y,nx,ny in C])
    H.append(H[0]); return orgu(H,m,(False,False),es)
def minder(m,mf,w,d,h,r,sis=.03,kanal=0,kd=.008,yon=0,cok=0,bant=.004,seed=1,es=lambda v:v,ic=.0,kir=.0022,ust=None,alt_fitil=True):
    """Dikişli deri minder. Üst yüz ayrı parça (fitille birleşir), yan bant hafif bombeli."""
    C=cevre(w,d,r); M=70; H=[]; ust=ust or (lambda x,y:0)
    for i in range(1,M+1):
        s=(i/M)**.8; k=[]
        for x,y,nx,ny in C:
            px,py=x*s,y*s; sx=min(1,abs(px)/(w/2)); sy=min(1,abs(py)/(d/2))
            e=s**7; z=h+sis*(1-e)**.55*(1-.35*(sx**2+sy**2)/2)
            if kanal: # boyuna kapitone kanal, kenarda erir
                q=(px if yon==0 else py)/((w if yon==0 else d)-ic*2); f=(q+.5)*kanal; c=abs(sin(pi*f)); z-=kd*(1-c**.42)*(1-s**12)
            z-=cok*math.exp(-((px/(w*.27))**2+((py-d*.03)/(d*.27))**2))
            v=Vector((px*9+seed*7,py*9,seed)); z+=kir*noise.fractal(v,1,2,4)*(1-e)
            # kenara yakın gerilme kırışığı
            a=math.atan2(py/d,px/w); z+=kir*.55*sin(a*46+3*noise.noise(Vector((px*14,py*14,seed*3))))*max(0,1-abs(s-.9)/.12)
            k.append((px,py,z+ust(px,py)))
        H.append(k)
    orgu(H,m,(True,False),es)
    B=[]; n=14
    for i in range(n+1):
        t=i/n; o=bant+.0075*sin(pi*t)**.8; k=[]
        for j,(x,y,nx,ny) in enumerate(C): 
            w_=.0011*noise.fractal(Vector((x*26+seed,y*26,t*2.0)),1,2,3)*sin(pi*t); k.append((x+nx*(o-bant+w_),y+ny*(o-bant+w_),h*(1-t)+ust(x,y)*(1-t)))
        B.append(k)
    orgu(B,m,(False,True),es)
    fitil(mf,w,d,r,.0015,h,.0046,es,ust)
    if alt_fitil: fitil(mf,w,d,r,.0015,.004,.0042,es)
def yol(P,n=14):
    """Catmull-Rom, 2B"""
    Q=[P[0]]+list(P)+[P[-1]]; R=[]
    for i in range(1,len(Q)-2):
        for q in range(n):
            t=q/n; f=lambda a,b,c,d:.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3); R.append(tuple(f(*[Q[i+j][e] for j in(-1,0,1,2)]) for e in range(len(P[0]))))
    return R+[tuple(P[-1])]
def yassi(m,P,x,en,kal,us=3.2,es=lambda v:v):
    """YZ düzleminde kıvrılan dökme kol. P: [(y,z)], en/kal: sayı ya da f(t)"""
    f=lambda a,t:a(t) if callable(a) else a; H=[]; n=28
    for i,p in enumerate(P):
        a=P[max(0,i-1)]; b=P[min(len(P)-1,i+1)]; ty,tz=b[0]-a[0],b[1]-a[1]; l=hypot(ty,tz) or 1; ny,nz=-tz/l,ty/l; t=i/(len(P)-1); W_,T_=f(en,t)/2,f(kal,t)/2; h=[]
        for j in range(n):
            q=2*pi*j/n; c,s=cos(q),sin(q); u=abs(c)**(2/us)*(1 if c>0 else -1)*W_; v=abs(s)**(2/us)*(1 if s>0 else -1)*T_; h.append((x+u,p[0]+ny*v,p[1]+nz*v))
        H.append(h)
    return orgu(H,m,es=es)

# ------------------------------------------------------------ koltuk
def koltuk(renk='#8f2a1c',dondur=0,tahta=False,yalniz_ust=False):
    DE=deri_mal(renk); DF=deri_mal(renk,.1); DF.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value=.4
    KR=krom_mal(); EM=emaye_mal(); KA=mal('#17191b',.55); VI=mal('#b9bcbe',.2,1)
    once=set(bpy.context.scene.collection.objects)
    # taban: krom etek, emaye kubbe, krom bilezik
    donel(KR,0,0,0,[(0,.0),(.3,0),(.312,.004),(.316,.012),(.314,.022),(.306,.029),(.296,.031)],seg=160)
    donel(EM,0,0,0,[(.298,.028),(.296,.036),(.288,.042),(.262,.05),(.215,.06),(.16,.074),(.118,.094),(.098,.112),(.09,.122)],seg=160)
    donel(KR,0,0,0,[(.094,.116),(.1,.119),(.102,.126),(.1,.133),(.092,.137),(.078,.139),(.074,.146),(.0735,.215),(.076,.219),(.076,.226),(.0725,.23),(.056,.231)],seg=128)
    donel(KR,0,0,0,[(.05,.2),(.05,.352),(.0,.352)],seg=128)
    for i in range(4):
        a=rd(45+90*i); sil(VI,.255*cos(a),.255*sin(a),.0445,.0105,.0095,.003)
    taban=set(bpy.context.scene.collection.objects)-once
    # gövde altı döküm
    cerceve(EM,.2,.2,.09,[(-.04,.318),(-.02,.32),(-.012,.326),(-.008,.34),(.02,.372),(.075,.396),(.1,.402)]) 
    cerceve(KR,.2,.2,.09,[(-.034,.31),(-.012,.31),(-.006,.314),(-.006,.32),(-.012,.324),(-.03,.324)])
    # oturak çerçevesi: emaye kasa, iki krom çıta
    F=dict(w=.5,d=.48,r=.075)
    cerceve(EM,F['w'],F['d'],F['r'],[(-.03,.4),(.0,.402),(.012,.407),(.018,.418),(.0185,.448),(.016,.458),(.0,.463),(-.03,.464)])
    for z in(.4225,.4445): cerceve(KR,F['w'],F['d'],F['r'],[(.017,z-.0036),(.0205,z-.0036),(.0222,z-.0015),(.0222,z+.0015),(.0205,z+.0036),(.017,z+.0036)],kapa=(False,False))
    # oturma minderi: önde şelale, ortada çökme
    on=lambda x,y:-.02*max(0,min(1,(-y-.12)/.13))**2
    es=lambda v:Vector((v.x,v.y,v.z+.466))
    minder(DE,DF,.5,.48,.078,.075,sis=.034,cok=.017,seed=2,es=es,ust=on,kir=.0028)
    # içteki panel dikişi: fitil
    def yuzey(x,y,w=.5,d=.48):
        s=max(abs(x)/(w/2),abs(y)/(d/2)); sx,sy=abs(x)/(w/2),abs(y)/(d/2); return .078+.034*(1-s**7)**.55*(1-.35*(sx**2+sy**2)/2)-.017*math.exp(-((x/(w*.27))**2+((y-d*.03)/(d*.27))**2))+on(x,y)
    fitil(DF,.37,.35,.05,0,0,.0036,es,zf=lambda x,y:yuzey(x,y)-.0002)
    # sırt: 11 derece yatık, boyuna 6 kanal, hafif içbükey
    A=rd(12); PY,PZ=.215,.5
    def sirt(v): # yerel: x yana, y yukarı, z öne
        k=.32*v.x*v.x; y0=-(v.z+k*(1 if v.z>.0 else .55)); z0=v.y
        return Vector((v.x,PY+y0*cos(A)+z0*sin(A),PZ+z0*cos(A)-y0*sin(A)))
    ys=lambda f:(lambda v:f(Vector((v.x,v.y+.275,v.z))))
    S=ys(sirt)
    minder(DE,DF,.47,.49,.05,.085,sis=.036,kanal=5,kd=.026,seed=5,es=S,kir=.0018)
    # sırt kabuğu (arkadan görünen): emaye bombe, krom kenar
    C=cevre(.474,.494,.087); H=[]
    for i in range(1,41):
        s=i/40; H.append([(x*s,y*s,-.03+.026*(s**4)) for x,y,_,_ in C])
    orgu(H,EM,(True,False),S)
    cerceve(EM,.474,.494,.087,[(-.002,-.006),(.002,-.002),(.003,.002),(-.004,.006)],S,(False,False))
    cerceve(KR,.474,.494,.087,[(-.004,-.008),(.004,-.0075),(.0075,-.004),(.0075,.003),(.004,.0065),(-.004,.007)],S,(False,False))
    # arka krom üç çıta ve kafalık yatağı
    for x in(-.055,.055):
        cerceve(KR,.026,.2,.012,[(0,-.046),(.0,-.034),(-.002,-.026)],lambda v,x=x:S(Vector((v.x+x,v.y+.155,v.z))))
    cerceve(KR,.165,.036,.014,[(-.004,-.052),(0,-.049),(0,-.03)],lambda v:S(Vector((v.x,v.y+.12,v.z))))
    o=[]
    kn=S(Vector((.0,.12,-.052))); sil(KR,kn.x,kn.y,kn.z,.018,.022,.004,(-pi/2-A,0,0),48)
    # kafalık çubukları ve minderi
    for x in(-.055,.055):
        P=[S(Vector((x,.1,-.037))),S(Vector((x,.27,-.037))),S(Vector((x,.31,-.03))),S(Vector((x,.345,-.012)))]; boru(KR,[tuple(p) for p in P],.0065,'BEZ')
    def kafa(v):
        q=Vector((v.x,v.y,v.z+1.05*v.x*v.x*(1 if v.z>.02 else .6))); return S(Vector((q.x,.335+q.y*cos(.12)-q.z*sin(-.12)*0,-.012+q.z+q.y*.16)))
    minder(DE,DF,.265,.125,.045,.045,sis=.024,seed=9,es=kafa,kir=.0014)
    cerceve(KR,.235,.095,.035,[(-.02,-.008),(0,-.007),(.004,-.003),(.004,.003),(-.0,.004)],kafa,(True,False))
    # kolçaklar: tek parça krom döküm, üstünde deri yastık
    for s in(-1,1):
        x=s*.302
        P=yol([(.205,.43),(.215,.5),(.222,.58),(.212,.655),(.165,.692),(.08,.7),(-.04,.7),(-.13,.694),(-.185,.668),(-.2,.62),(-.178,.565),(-.15,.51),(-.142,.43)],14)
        yassi(KR,P,x,lambda t:.034+.016*sin(pi*min(1,max(0,(t-.22)/.5)))**.7,.0145,4)
        ek=lambda v,x=x:Vector((x+v.x,v.y+.015,v.z+.7065-1.2*max(0,-v.y-.09)**2))
        cerceve(KR,.05,.27,.024,[(-.004,-.004),(0,-.002),(0,.004)],ek)
        minder(DE,DF,.062,.29,.022,.03,sis=.014,seed=11+s,es=lambda v,ek=ek:ek(Vector((v.x,v.y,v.z+.004))),kir=.0009,alt_fitil=True)
        # gövdeye bağlayan pabuçlar, mafsal
        for y in(.205,-.142): kutu(KR,s*.283,y,.412,.03,.05,.044,.008); sil(VI,s*.318,y,.434,.0085,.006,.002,(0,s*pi/2,0),32)
        sil(KR,s*.262,.232,.515,.034,.03,.006,(0,s*pi/2,0),64); sil(EM,s*.292,.232,.515,.024,.004,.002,(0,s*pi/2,0),64)
    # ayaklık: iki yassı kol, ızgaralı döküm basamak
    for s in(-1,1):
        P=yol([(-.12,.405),(-.215,.4),(-.262,.372),(-.292,.31),(-.335,.225),(-.39,.165),(-.45,.142)],14); yassi(KR,P,s*.15,.03,.013,4)
    T=rd(3); bas=lambda v:Vector((v.x,-.53+v.y*cos(T)-v.z*sin(T)*-1,.158-v.y*sin(T)+v.z*cos(T)))
    C1=cevre(.38,.2,.05); C2=cevre(.33,.15,.03)
    n=min(len(C1),len(C2))
    def esit(C,n=220):
        L=[0]; 
        for i in range(len(C)): q=C[(i+1)%len(C)]; L.append(L[-1]+hypot(q[0]-C[i][0],q[1]-C[i][1]))
        R=[]; j=0
        for k in range(n):
            t=L[-1]*k/n
            while L[j+1]<t: j+=1
            a=C[j]; b=C[(j+1)%len(C)]; u=(t-L[j])/((L[j+1]-L[j]) or 1); R.append((a[0]+(b[0]-a[0])*u,a[1]+(b[1]-a[1])*u))
        return R
    E1,E2=esit(C1),esit(C2); ko=lambda t:[(a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t) for a,b in zip(E1,E2)]
    H=[[(x,y,z) for x,y in ko(t)] for t,z in((.0,-.004),(.0,.004),(.12,.011),(.35,.014),(.65,.014),(.88,.011),(1,.004),(1,-.004),(.8,-.008),(.2,-.008),(0,-.004))]
    orgu(H,KR,(False,False),bas)
    for i in range(9):
        x=-.144+i*.036; P=[(y,0) for y in(-.082,.082)]; yassi(KR,P,0,.012,.011,3,es=lambda v,x=x:bas(Vector((v.x+x,v.y,v.z+.003))))
    yassi(KR,[(-.005,-.004),(.005,-.004)],0,.32,.006,8,es=lambda v:bas(v))
    # baldır yastığı
    B=rd(24); bal=lambda v:Vector((v.x,-.268-(v.y+.0)*-sin(B)*1-v.z*cos(B),.33+v.y*cos(B)-v.z*sin(B)))
    minder(DE,DF,.25,.12,.024,.03,sis=.018,seed=21,es=bal,kir=.0012)
    cerceve(KR,.24,.11,.026,[(-.01,-.007),(0,-.005),(.0,.004)],bal)
    # yağ kolu ve yatırma kolu
    boru(KR,[(.08,.02,.345),(.2,.03,.345),(.3,.04,.335),(.36,.045,.29),(.385,.047,.25)],.0085,'BEZ'); yumak(KA,.392,.048,.236,.019,1,1,1.25)
    donel(KR,.08,.02,.345,[(.016,0),(.017,.03),(.012,.04),(0,.04)],(0,pi/2,0),48)
    boru(KR,[(-.262,.1,.437),(-.35,.09,.437),(-.365,.06,.445),(-.368,-.02,.47)],.006,'BEZ'); yumak(KA,-.3685,-.03,.473,.012,1,1.6,1)
    if tahta: # çocuk tahtası: kolçakların üstünde kayın
        AH=dugum('#d6a873','#b07c48','ahsap',2.6,.42,.25); o=kutu(AH,0,-.01,.746,.76,.22,.022,.008); 
        for s in(-1,1): kutu(AH,s*.253,-.01,.722,.022,.19,.026,.004)
        minder(DE,DF,.36,.17,.016,.04,sis=.02,seed=31,es=lambda v:Vector((v.x,v.y-.01,v.z+.7685)),kir=.0012)
    ustler=[o for o in bpy.context.scene.collection.objects if o not in once and o not in taban]
    e=bpy.data.objects.new('ust',None); bpy.context.scene.collection.objects.link(e)
    for o in ustler: o.parent=e
    for o in (list(ustler)+list(taban)):
        if o.type=='MESH' and not any(m.type=='WEIGHTED_NORMAL' for m in o.modifiers):
            pass
    e.rotation_euler=(0,0,rd(dondur)); return e
