# Kâğıt Gemi dükkânı: gün ışığı alan oyun odası. Tavandan sarkan kâğıt gemiler, huş dolap, ahşap küpler, sarı çizmeler, keçe halı
def kres():
    import numpy as np
    hdri('interior',.34,40)
    MV=mal('#8ccbe0',.85,kabart=.12,olcek=60,oyna=.03); AK=mal('#f6f1e6',.9); HU=dugum('#e3c79a','#c9a572','ahsap',2.2,.5,.12); ZE=dugum('#d9b98a','#b98f5c','ahsap',1.5,.42,.15); BE=mal('#fbf7ee',.92,kabart=.2,olcek=120)
    SA=mal('#f7a600',.3,kat=.35); KI=mal('#dd4230',.5,kabart=.1,olcek=90); LA=mal('#24396f',.55,kabart=.1,olcek=90); YE=mal('#3a9460',.55,kabart=.1,olcek=90); TU=mal('#f08a35',.5,kabart=.1,olcek=90); PE=mal('#f2a9b3',.55)
    oda(MV,ZE,tavan=AK,pervaz=AK); site('' if os.environ.get('BOS') else 'kres',cer=HU)
    ip=mal('#f4efe4',.9)
    def gemi(m,x,y,z,o,don,egim=0):
        bm=bmesh.new(); V=lambda *p:bm.verts.new(p); e1,e2=V(-1.6,0,1.0),V(1.6,0,1.0)
        for s_ in(-1,1):
            S_=V(0,s_*.50,.66); a,b=V(-.8,s_*.05,0),V(.8,s_*.05,0)
            for f in((e1,a,S_),(a,b,S_),(b,e2,S_)): bm.faces.new(f if s_<0 else f[::-1])
            A=V(0,s_*.02,1.95); l,r_,o_=V(-.93,s_*.02,.62),V(.93,s_*.02,.62),V(0,s_*.26,.40); bm.faces.new((l,o_,A)); bm.faces.new((o_,r_,A))
        q=bmob(bm,m,(x,y,z),(0,egim,don),yum=False); q.scale=(o,)*3; k_=q.modifiers.new('s','SOLIDIFY'); k_.thickness=.022
        boru(ip,[(x+1.95*o*sin(egim),y,z+1.95*o*cos(egim)),(x+1.95*o*sin(egim),y,H+.05)],.0035); return q
    KG=[mal(h,.9,kabart=.2,olcek=120) for h in('#fbf7ee','#e4513d','#f7c13a','#3b8fb8')]
    if DIK: L=((0,-.78,1.2,3.30,.15,.4),(2,.72,1.1,3.42,.13,-.5),(3,-.1,1.6,3.52,.10,.2))
    else: L=((0,-2.0,1.0,2.42,.19,.35),(1,-1.55,1.7,2.86,.13,-.4),(2,2.02,1.1,2.62,.16,-.45),(3,1.5,1.8,2.95,.10,.3),(0,.6,1.9,3.02,.08,-.2))
    for i,(c_,x,y,z,o,d) in enumerate(L): gemi(KG[c_],x,y,z,o,d,.06*(-1)**i)
    # huş dolap: kitaplar, halkalı kule
    def dolap():
        for x in(-.47,.47): kutu(HU,x,0,.04,.03,.34,.80,.004)
        for z in(.04,.42,.82): kutu(HU,0,0,z,.94+.03,.34,.028,.004)
        kutu(HU,0,.16,.04,.94,.014,.80,.002)
        q=random.Random(3); x=-.43
        for i in range(11):
            w=q.uniform(.022,.05); h=q.uniform(.22,.31); kutu([KI,SA,LA,YE,BE,TU,PE][i%7],x+w/2,-.03,.448,w,.22,h,.003); x+=w+.002
        kutu(KI,.2,-.02,.448,.05,.22,.26,.003,ry=rd(-14))
        for j,m in enumerate((TU,LA)): 
            kutu(m,-.23+.46*j,-.02,.07,.40,.27,.24,.012)
        sil(HU,.24,-.01,.85,.085,.02,.006); sil(HU,.24,-.01,.86,.012,.27,.005)
        for i,(m,r) in enumerate(((KI,.088),(TU,.078),(SA,.068),(YE,.058),(LA,.048))): halka(m,.24,-.01,.895+i*.043,r-.021,.0215)
        yumak(KI,.24,-.01,1.135,.028)
        gemi_=None
    grup(dolap,(-1.92,1.75,1.06),(-.62,1.75,.92),6)
    # keçe halı ve küpler
    def hali():
        KE=mal('#f2b01f',.98,kabart=.7,olcek=190,sheen=.6); sil(KE,0,0,0,.86,.022,.01); halka(mal('#fbf7ee',.98,kabart=.7,olcek=190,sheen=.6),0,0,.022,.74,.008)
    grup(hali,(.05,.86,1.12),(.05,.72,.86),0)
    def kupler():
        o=.135
        def kup(x,y,z,m,a): kutu(HU,x,y,z,o,o,o,.012,rd(a)); 
        P=[(-.24,.02,0,8),(-.08,-.03,0,-14),(.10,.05,0,22),(-.17,.0,1,30),(.02,.02,1,-6),(-.08,.01,2,14)]
        for i,(x,y,k_,a) in enumerate(P):
            m=[KI,LA,SA,YE,TU,PE][i]; kup(x,y,k_*o*1.005,m,a); c,s_=math.cos(rd(a)),math.sin(rd(a))
            kutu(m,x+s_*(o/2),y-c*(o/2),k_*o*1.005+.016,o-.032,.004,o-.032,.004,rd(a)); kutu(m,x+c*(o/2),y+s_*(o/2),k_*o*1.005+.016,.004,o-.032,o-.032,.004,rd(a))
        for x,y,a,m in((.36,-.12,35,SA),): kutu(m,x,y,0,o,o,o,.012,rd(a))
        halka(KI,-.55,-.05,.03,.075,.028); halka(YE,-.42,-.17,.03,.055,.026)
    grup(kupler,(-.42,.72,1.12,.024),(-.30,.62,.9,.02),0)
    # küçük masa, iki tabure, boya kabı
    def masa():
        sil(BE,0,0,.50,.36,.026,.008); sil(HU,0,0,.478,.355,.022,.006)
        for a in range(4): t=pi/4+a*pi/2; boru(HU,[(.24*cos(t),.24*sin(t),.485),(.31*cos(t),.31*sin(t),0)],.019)
        sil(BE,.05,.04,.526,.055,.12,.006); 
        for i,(m,dx) in enumerate(((KI,-.03),(SA,.0),(LA,.03))): boru(HU,[(.05+dx*.6,.04,.54),(.05+dx*2.2,.04+.02*i,.76)],.006); yumak(m,.05+dx*2.35,.04+.021*i,.775,.016,.8,.8,1.6)
        kutu(mal('#fffdf6',.9),-.13,-.10,.526,.2,.15,.003,.001,rd(-18)); yumak(KI,-.15,-.1,.5295,.032,1,1,.04); yumak(SA,-.09,-.13,.5295,.022,1,1,.05)
    grup(masa,(1.66,1.35,1.12),(.68,1.40,.92),0)
    def tabure():
        sil(TU,0,0,.27,.145,.03,.01)
        for a in range(3): t=.4+a*2*pi/3; boru(HU,[(.09*cos(t),.09*sin(t),.275),(.125*cos(t),.125*sin(t),0)],.015)
    grup(tabure,(1.12,.98,1.12),(.32,1.06,.86),0); 
    if not DIK: grup(tabure,(2.16,.86,1.12),None,40)
    # sarı çizme çifti
    def cizme():
        def tek(x,a):
            from mathutils import Matrix
            bm=bmesh.new(); N=44; R=[]
            pro=[(0,0,.052,.118,.036),(.012,0,.057,.126,.038),(.05,0,.056,.122,.036),(.085,.004,.053,.10,.026),(.115,.012,.049,.072,.012),(.16,.018,.047,.054,.004),(.24,.018,.05,.054,.002),(.30,.018,.055,.058,0),(.305,.018,.058,.061,0),(.325,.018,.058,.061,0),(.325,.018,.050,.053,0),(.10,.016,.040,.046,0)]
            for z,yo,rx,ry,on in pro: R.append([bm.verts.new((rx*cos(t),yo-on+ry*sin(t)*(1.0),z)) for t in (2*pi*i/N for i in range(N))])
            for A,B in zip(R,R[1:]):
                for i in range(N): bm.faces.new((A[i],A[(i+1)%N],B[(i+1)%N],B[i]))
            bm.faces.new(R[0][::-1]); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); q=bmob(bm,SA,(x,0,.0),(0,0,rd(a)),sub=1)
            bm=bmesh.new(); A=[bm.verts.new((.060*cos(t),-.036+.130*sin(t),0)) for t in (2*pi*i/N for i in range(N))]; B=[bm.verts.new((.061*cos(t),-.037+.131*sin(t),.02)) for t in (2*pi*i/N for i in range(N))]
            for i in range(N): bm.faces.new((A[i],A[(i+1)%N],B[(i+1)%N],B[i]))
            bm.faces.new(B); bmob(bm,TU,(x,0,0),(0,0,rd(a)))
        tek(-.075,-9); tek(.082,12)
    grup(cizme,(1.02,.34,1.35),(.62,.42,1.0),18)
    anahtar(300,'#fff2df'); return .30
