def lokanta():
    import sys; sys.path.insert(0,'/root/yeni/lokanta')
    import mutfak as MF, numpy as np
    from mathutils import noise
    lib.CZ=1.95; hdri('interior',.30,60)
    KIR=mal('#c71f10',.24,kat=.8); BE=mal('#f4f1e8',.3,kat=.5); CE=mal('#c6caca',.27,1,kabart=.05,olcek=30); SI=mal('#1d2120',.45); AH=dugum('#c98d52','#8f5a2c','ahsap',3,.45,.2)
    YE=mal('#5f9152',.55,kabart=.08,olcek=70,oyna=.05); YK=mal('#2f5a33',.3,kat=.45,kabart=.05,olcek=30,oyna=.05)
    oda(YE,dugum('#ece4d0','#b5301d','dama',1/.245,.3,.35),tavan=mal('#f3f0e4',.85),pervaz=None)
    # alt duvarda koyu yeşil yağlı boya ve ahşap çıta
    kutu(YK,0,D-.006,0,W,.012,1.12,0); [kutu(YK,s*(A-.006),D/2,0,.012,D,1.12,0) for s in(-1,1)]
    kutu(BE,0,D-.014,1.12,W,.028,.045,.006); [kutu(BE,s*(A-.014),D/2,1.12,.028,D,.045,.006) for s in(-1,1)]
    kutu(BE,0,D-.012,0,W,.024,.12,.006); [kutu(BE,s*(A-.012),D/2,0,.024,D,.12,.006) for s in(-1,1)]
    site('lokanta',cer=KIR,kal=.045)
    # bakır kazan: dövme yüzey, kalaylı iç, demir sacayak
    def kazan():
        BK=mal('#c0693a',.2,1); nt=BK.node_tree; b=nt.nodes['Principled BSDF']; tc=nt.nodes.new('ShaderNodeTexCoord'); v=nt.nodes.new('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value=17; v.feature='SMOOTH_F1'; bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.32; bp.inputs['Distance'].default_value=.02; nt.links.new(tc.outputs['Object'],v.inputs['Vector']); nt.links.new(v.outputs['Distance'],bp.inputs['Height']); nt.links.new(bp.outputs[0],b.inputs['Normal'])
        z=.24; donel(BK,0,0,z,pr([(0,0),(.2,.005),(.34,.05),(.44,.17),(.47,.32),(.455,.5),(.435,.6),(.44,.66),(.485,.7)],8)); halka(BK,0,0,z+.705,.487,.014); donel(mal('#cfcdc6',.3,1),0,0,z,pr([(.47,.7),(.425,.655),(.42,.6),(.44,.48),(.45,.32)],6))
        # içinde mercimek çorbası
        co=mal('#d98a1e',.18,0,.5,sss=.3); sil(co,0,0,z+.5,.438,.06,.01)
        for s_ in(-1,1):
            kutu(BK,s_*.455,0,z+.5,.03,.17,.09,.012); boru(BK,[(s_*.47,-.09,z+.55),(s_*.56,-.095,z+.56),(s_*.6,-.05,z+.565),(s_*.6,.05,z+.565),(s_*.56,.095,z+.56),(s_*.47,.09,z+.55)],.014,'BEZ')
        halka(SI,0,0,.225,.33,.014)
        for i in range(3): a=2*pi*i/3+.5; boru(SI,[(.33*cos(a),.33*sin(a),.23),(.37*cos(a),.37*sin(a),.12),(.41*cos(a),.41*sin(a),.012)],.014,'BEZ')
        # uzun saplı kepçe
        k=boru(CE,[(.05,-.05,z+.6),(.2,-.02,z+.9),(.4,.02,z+1.28),(.45,.03,z+1.34),(.49,.04,z+1.3)],.012,'BEZ')
    grup(kazan,(-1.98,1.12,.98),(-.66,.95,.72),0)
    # emaye sefer tası
    def sefer():
        R=.2; h=.17
        for i in range(3):
            z=.03+i*(h+.012); donel(KIR,0,0,z,pr([(0,0),(R-.03,.0),(R-.006,.02),(R,.05),(R,h-.014),(R+.008,h-.006),(R+.008,h),(R-.01,h)],6)); halka(SI,0,0,z+h-.002,R+.006,.0055)
            for s_ in(-1,1): kutu(CE,s_*(R+.012),0,z+h*.45,.018,.06,.045,.006)
        z=.03+3*(h+.012); donel(KIR,0,0,z,pr([(R+.01,0),(R+.012,.012),(R*.92,.045),(R*.5,.075),(0,.085)],8)); sil(SI,0,0,z+.08,.012,.03); yumak(SI,0,0,z+.125,.026)
        for s_ in(-1,1): kutu(CE,s_*(R+.026),0,.04,.008,.03,z+.02,.003)
        boru(CE,[(-R-.026,0,z+.05),(-R-.0,0,z+.2),(-.1,0,z+.27),(.1,0,z+.27),(R+.0,0,z+.2),(R+.026,0,z+.05)],.009,'BEZ'); boru(AH,[(-.085,0,z+.272),(.085,0,z+.272)],.02); kutu(CE,0,0,.018,2*R+.06,.03,.008,.003)
    grup(sefer,(-.98,.62,.92),(-.10,.42,.66),-24)
    # fasulye çuvalı
    def cuval():
        JU=mal('#b99a66',.95,kabart=.6,olcek=160,oyna=.1); pf=pr([(0,0),(.2,.0),(.27,.05),(.3,.18),(.285,.36),(.26,.47),(.255,.53)],8); n=120; bm=bmesh.new(); RR=[]
        for r,z in pf+[(.275,.565),(.31,.56),(.33,.525),(.325,.485)]:
            RR.append([bm.verts.new(((r*(1+.05*noise.noise(Vector((cos(2*pi*i/n)*1.5,sin(2*pi*i/n)*1.5,z*4)))+.018*sin(i*2*pi/n*17+z*9)*(1 if z>.3 else z*3)))*cos(2*pi*i/n),(r*(1+.05*noise.noise(Vector((cos(2*pi*i/n)*1.5,sin(2*pi*i/n)*1.5,z*4)))+.018*sin(i*2*pi/n*17+z*9)*(1 if z>.3 else z*3)))*sin(2*pi*i/n),z+.02*noise.noise(Vector((cos(2*pi*i/n)*2,sin(2*pi*i/n)*2,z*2+5))))) for i in range(n)] if r>0 else None)
        RR=[r for r in RR if r]
        for a_,b_ in zip(RR,RR[1:]):
            for i in range(n): bm.faces.new((a_[i],a_[(i+1)%n],b_[(i+1)%n],b_[i]))
        bmesh.ops.recalc_face_normals(bm,faces=bm.faces); o=bmob(bm,JU); k=o.modifiers.new('k','SOLIDIFY'); k.thickness=.008
        FM=mal('#efe3c8',.3,kat=.4,sss=.15,oyna=.06); T=[MF.elips(FM,.0135,.0078,.007,3,0,1,i,.003) for i in range(3)]; g=np.random.default_rng(3); N=2600; r=.255*g.random(N)**.5; a=g.uniform(0,2*pi,N); z=.50+.085*(1-(r/.255)**2)-g.random(N)*.012
        yumak(FM,0,0,.49,.25,1,1,.32); MF.ornekle(T,np.stack([r*np.cos(a),r*np.sin(a),z],1),MF.donR(N,.4),g.uniform(.9,1.15,N))
        # tahta kürek
        k=kutu(AH,.03,-.05,.58,.13,.2,.018,.008,rd(20),rd(-14)); boru(AH,[(.0,.04,.6),(-.05,.24,.70)],.016)
    grup(cuval,(.86,.62,.98),(.44,.5,.72),0)
    # çelik tezgâh: tabak, kâse, bardak, ekmek
    def tezgah():
        w,d,h=.98,.62,.9; kutu(CE,0,0,h-.05,w,d,.05,.012); kutu(CE,0,0,.16,w-.06,d-.06,.025,.004); kutu(KIR,0,-d/2+.03,.42,w-.05,.02,h-.48,.004); [kutu(CE,sx*(w/2-.04),sy*(d/2-.04),0,.045,.045,h-.05,.006) for sx in(-1,1) for sy in(-1,1)]
        tb=pr([(0,0),(.06,0),(.075,.004),(.105,.014),(.125,.021),(.13,.024),(.126,.026),(.1,.02),(.07,.008),(0,.008)],3); ks=pr([(0,0),(.04,0),(.045,.012),(.07,.035),(.083,.066),(.086,.07),(.081,.07),(.066,.04),(.03,.016),(0,.014)],3)
        q=random.Random(2)
        for i in range(16): donel(BE,-.29+q.uniform(-.002,.002),-.05+q.uniform(-.002,.002),h+i*.0105,tb,seg=72)
        for i in range(9): donel(BE,-.02+q.uniform(-.002,.002),-.1,h+i*.02,ks,seg=72)
        # ekmek sepeti
        SE=mal('#b98a4c',.7,kabart=.8,olcek=60,oyna=.12); donel(SE,.28,.0,h,pr([(0,0),(.13,0),(.16,.03),(.185,.1),(.19,.115),(.18,.115),(.15,.03),(0,.02)],4)); halka(SE,.28,.0,h+.112,.186,.011); EK=mal('#c9853c',.55,kabart=.25,olcek=26,oyna=.22,sss=.1)
        for i,(x,y,z,a_) in enumerate(((.2,-.03,.12,.5),(.35,.0,.13,-.4),(.28,.03,.2,1.3),(.27,-.08,.16,.1))): yumak(EK,x,y,h+z,.1,1.18,.68,.55,.06,(.1,.15*(i-1),a_),i)
        for i in range(5): donel(mal('#ffffff',.02,gec=1,ior=1.3),-.40+(i%5)*.075,-.24,h,[(0,0),(.026,0),(.031,.1),(.0295,.1),(.0245,.006),(0,.006)],seg=48)
    grup(tezgah,(1.88,1.15,1.0),(.70,1.45,.72),-7)
    # yan duvarlar: kepçe askısı ve kuru biber dizileri
    MB=mal('#8e130b',.25,kat=.7,kabart=.4,olcek=14,oyna=.25); IP=mal('#d8c79e',.9); SP=mal('#5b6a2a',.6)
    x=A-.05
    boru(CE,[(x-.03,.55,2.62),(x-.03,2.1,2.62)],.012)
    for i,(y,L,t) in enumerate(((.72,.62,0),(1.0,.55,1),(1.28,.66,2),(1.56,.52,0),(1.84,.6,1))):
        boru(CE,[(x-.03,y,2.60),(x-.05,y,2.63),(x-.05,y,2.6),(x-.03,y,2.5),(x-.03,y,2.62-L)],.0085,'BEZ')
        if t==0: donel(CE,x-.08,y,2.62-L-.055,pr([(0,0),(.045,.012),(.075,.045),(.082,.08),(.078,.08),(.07,.047),(.04,.017),(0,.006)],4))
        elif t==1: sil(CE,x-.03,y,2.62-L-.07,.085,.008,.003,(0,pi/2,0))
        else: kutu(CE,x-.03,y,2.62-L-.15,.008,.11,.17,.004)
    def biberdizi(X,Y,Z,n,sd):
        q=random.Random(sd); boru(IP,[(X,Y,Z+.16),(X,Y,Z-n*.052)],.004)
        halka(IP,X,Y,Z+.18,.022,.004,(0,pi/2,0)); yumak(SI,X,Y,Z+.195,.012)
        for i in range(n):
            for j in range(3):
                a_=j*2.1+i*1.27+q.uniform(-.3,.3); L=q.uniform(.12,.17); z=Z-i*.052; ux,uy=cos(a_),sin(a_); P=[]; r=[]
                for k in range(15): t=k/14; P.append((ux*(.012+.055*t+.02*sin(t*3+i)),uy*(.012+.055*t),-t*L+.02*sin(t*2.5))); r.append(.0165*(min(1,t*8+.2)**.5)*(1-t**2.4)**.7+.001)
                o=MF.govde(P,r,MB,16,lambda an,t,s=i*3+j:1+.22*noise.noise(Vector((cos(an)*1.5,sin(an)*1.5,t*5+s)))); o.location=(X,Y,z); boru(SP,[(X,Y,z+.006),(X+ux*.014,Y+uy*.014,z)],.004)
    x=-(A-.09)
    for y,z,n,sd in((.72,2.75,15,1),(1.05,2.75,20,2),(1.38,2.75,17,3),(1.71,2.75,21,4)) if not DIK else ((.7,3.0,15,1),(1.1,3.0,20,2),(1.5,3.0,17,3)): biberdizi(x,y,z,n,sd)
    # emaye lambalar
    for lx in K((-1.15,1.15),(0,)):
        boru(SI,[(lx,.95,H),(lx,.95,H-.16)],.006); donel(KIR,lx,.95,H-.34,[(.2,0),(.203,.006),(.17,.055),(.085,.105),(.045,.14),(.04,.2),(0,.2)]); donel(BE,lx,.95,H-.342,[(.196,.004),(.165,.052),(.08,.1),(0,.11)]); yumak(mal('#fff0cf',.3,em=7),lx,.95,H-.3,.045); isik('SPOT',lx,.95,H-.31,50,'#ffe6bf',.06,hedef=(lx,.95,0),aci=115,yumusak=.6)
    anahtar(270,'#fff1dc'); return .35
