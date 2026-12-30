sys.path.insert(1,'/root/yeni/kuafor')
def kuafor():
    import sac,arac
    lib.CZ=1.85
    M=mal('#c3b8dc',.8,kabart=.08,olcek=90,oyna=.03); ZE=mal('#dfe2e8',.28,kat=.35,kabart=.02,olcek=6,oyna=.035)
    oda(M,ZE,pervaz=mal('#f2f1f6',.45),tavan=mal('#ece9f4',.8)); site('kuafor',cer=mal('#f4f3f8',.35))
    KR=mal('#d7dadd',.12,1); CE=mal('#c9cdd0',.28,1); BE=mal('#f3f3f5',.3,kat=.4); DE=mal('#a4522b',.42,kat=.12,kabart=.09,olcek=55,oyna=.08); SI=mal('#1a1d20',.35,kat=.3)
    RE=['#0d0b0b','#2b1610','#4e2c1a','#7a1712','#a8481a','#b57a3a','#a89272','#e2d6bf']
    # duvarda saç kartelası: çelik çubuğa asılı tutamlar
    def askilik(sd,satir,ys,ol):
        for r,z in enumerate(satir):
            x=sd*(A-.10); boru(CE,[(x,ys[0]-.18,z),(x,ys[-1]+.18,z)],.011)
            for y in(ys[0]-.14,ys[-1]+.14): boru(CE,[(x,y,z),(sd*A,y,z)],.009); sil(CE,sd*A,y,z,.028,.012,.003,(0,-sd*pi/2,0))
            for i,y in enumerate(ys):
                def bir():
                    P,_=sac.tutam(boy=4.3-.5*(i%2),bukle=34,alt=6,tel=17,kok=.44,derin=.12,acil=1.32,dalga=.13,lam=2.4,seed=20+i+r*9,daral=0,kacak=.014,uc=.05); sac.nesne(P,sac.boya(RE[(i+r*4)%8],puruz=.2),.0052)
                    kutu(CE,0,0,-.14,1.06,.32,.34,.04); boru(CE,[(0,0,.2),(0,0,.34)],.03)
                k=grup(bir,(x,y,ol,z-.036),(x,y,ol,z-.036)); k.rotation_euler=(0,0,rd(sd*52))
    askilik(-1,K((2.72,1.72),(3.2,2.25,1.35)),K((.52,.98,1.44,1.90,2.32),(.42,.86,1.3,1.74,2.18)),K(.165,.15))
    if DIK: askilik(1,(3.2,),(.42,.86,1.3,1.74,2.18),.15)
    # yuvarlak ayna, sağ yan duvarda
    def ayna():
        R=K(.62,.5); z=K(1.95,2.05); y=K(1.25,1.2); sil(CE,A-.001,y,z,R+.02,.045,.01,(0,-pi/2,0),160); sil(mal('#eef1f3',.02,1),A-.047,y,z,R,.006,.002,(0,-pi/2,0),160)
        kutu(BE,A-.13,y,z-R-.22,.26,1.0,.035,.012)
        sil(SI,A-.13,y-.3,z-R-.185,.035,.19,.01); sil(mal('#d9d4ea',.25,kat=.5),A-.13,y-.17,z-R-.185,.032,.15,.01); sil(mal('#c98c63',.3,kat=.5),A-.13,y+.2,z-R-.185,.045,.09,.01)
    ayna()
    # hidrolik kuaför koltuğu
    def koltuk():
        donel(KR,0,0,0,pr([(0,0),(.31,0),(.325,.012),(.31,.03),(.12,.055),(.062,.09),(.055,.12),(.055,.3),(0,.3)])); sil(CE,0,0,.28,.034,.16); 
        kutu(DE,0,0,.43,.56,.54,.15,.055); kutu(DE,0,-.01,.555,.50,.47,.05,.024)
        # sırt: hafif kavisli
        bm=bmesh.new(); n,mm=24,18; G=[[],[]]
        for s_ in(0,1):
            for i in range(n+1):
                u=i/n*2-1
                for j in range(mm+1):
                    v=j/mm; w=.285*(1-.10*v**3); G[s_].append(bm.verts.new((u*w,.265+.09*v-.075*u*u+(.0 if s_ else .085),.56+.52*v-.03*u*u*v)))
        q=lambda s_,i,j:G[s_][i*(mm+1)+j]
        for i in range(n):
            for j in range(mm): bm.faces.new((q(1,i,j),q(1,i+1,j),q(1,i+1,j+1),q(1,i,j+1))); bm.faces.new((q(0,i,j+1),q(0,i+1,j+1),q(0,i+1,j),q(0,i,j)))
        for i in range(n): bm.faces.new((q(0,i,0),q(0,i+1,0),q(1,i+1,0),q(1,i,0))); bm.faces.new((q(1,i,mm),q(1,i+1,mm),q(0,i+1,mm),q(0,i,mm)))
        for j in range(mm): bm.faces.new((q(0,0,j+1),q(0,0,j),q(1,0,j),q(1,0,j+1))); bm.faces.new((q(0,n,j),q(0,n,j+1),q(1,n,j+1),q(1,n,j)))
        bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bmob(bm,DE,pah=.032)
        for sx in(-1,1):
            boru(KR,[(sx*.30,.22,.47),(sx*.325,.24,.66),(sx*.325,.18,.76),(sx*.325,-.16,.76),(sx*.325,-.23,.68),(sx*.30,-.2,.47)],.015,'BEZ'); kutu(SI,sx*.325,.01,.768,.062,.32,.035,.015)
        boru(KR,[(-.17,-.2,.44),(-.18,-.36,.30),(-.18,-.47,.17),(0,-.5,.155),(.18,-.47,.17),(.18,-.36,.30),(.17,-.2,.44)],.014,'BEZ'); kutu(CE,0,-.455,.165,.34,.13,.014,.005,0,rd(12)); boru(KR,[(.05,.02,.2),(.2,.1,.22),(.34,.17,.27)],.01,'BEZ'); yumak(SI,.345,.172,.273,.022)
    grup(koltuk,(-1.62,.92,1.14),(-.56,.72,.86),148,146)
    # tekerlekli tepsi
    def tepsi():
        for sx in(-1,1):
            for sy in(-1,1): boru(KR,[(sx*.25,sy*.17,.07),(sx*.25,sy*.17,.86)],.0105); halka(SI,sx*.25,sy*.17,.034,.022,.012,(pi/2,0,.4*sx)); sil(CE,sx*.25,sy*.17,.055,.014,.03)
        for z in(.17,.46,.76):
            kutu(BE,0,0,z,.52,.36,.012,.004); [kutu(BE,0,sy*.178,z,.52,.008,.055,.003) for sy in(-1,1)]; [kutu(BE,sx*.258,0,z,.008,.36,.055,.003) for sx in(-1,1)]
        k=arac.koy(lambda:arac.kase('#c9753f',mal('#26292d',.32,kat=.35)),-.09,-.03,.772,0,ol=.155); f=arac.koy(lambda:arac.firca('#f1f1f3'),-.03,-.05,.862,0,ol=.15); f.rotation_euler=(rd(8),rd(17),rd(150))
        ST=mal('#d5d8da',.16,1,kabart=.05,olcek=40); sil(ST,.15,.05,.80,.034,.24,.003,(0,pi/2,0)).location=(.03,.105,.808)
        for i,c in enumerate(('#b9a7d8','#f3f3f5','#1a1d20')): sil(mal(c,.28,kat=.5),-.17+i*.1,.03,.472,.034,.16+.02*(i%2),.008); sil(CE,-.17+i*.1,.03,.632+.02*(i%2),.013,.035,.004)
        for i in range(5): kutu(mal(['#f3f3f5','#e9e6f2'][i%2],.85),.13,.02,.472+i*.022,.17,.24,.02,.009)
        for i in range(4): kutu(mal(['#f3f3f5','#d8cfea','#f3f3f5','#e3b596'][i],.6),-.18+i*.12,0,.182,.095,.24,.085,.006)
        # fön makinesi, yandaki halkada
        def fon():
            S=mal('#efeef4',.25,kat=.6); donel(S,0,0,-.13,pr([(0,0),(.045,.0),(.062,.02),(.066,.06),(.06,.13),(.047,.20),(.044,.215),(.036,.215),(.034,.19),(0,.19)])); donel(SI,0,0,.085,pr([(.043,0),(.045,.02),(.036,.075),(.03,.08),(.026,.07)])).scale=(1.25,.55,1)
            halka(mal('#c98c63',.2,1),0,0,-.126,.052,.006); donel(S,0,0,-.05,pr([(.0,.03),(.026,.05),(.024,.12),(.027,.19),(.02,.21),(0,.21)]),(0,pi/2,0)); boru(SI,[(.205,0,-.05),(.25,0,-.045),(.285,.01,.06),(.27,.03,.3),(.17,.06,.5),(.02,.08,.56),(-.12,.10,.42)],.0055,'BEZ')
        k=arac.koy(fon,.35,-.02,.77,0); k.rotation_euler=(rd(180),0,rd(-35)); halka(KR,.33,-.02,.79,.058,.006); boru(KR,[(.262,-.02,.79),(.275,-.02,.79)],.006)
    grup(tepsi,(1.52,.92,1.0),(.58,.62,.82),-14,-20)
    # yerde kesilmiş birkaç tutam
    if 0:
        for i,(x,y,a,c) in enumerate(K(((-.95,.42,20,'#a8481a'),(-.62,.62,-55,'#a8481a'),(-1.02,.72,95,'#7a3414')),((-.12,.32,20,'#a8481a'),(.12,.42,-60,'#7a3414')))): arac.koy(lambda:arac.tut(c,1.5,7),x,y,.0,a,ol=.13)
    # tavanda ince ışık çubuğu
    L=K(2.6,1.15); 
    for x in(-L*.36,L*.36): boru(CE,[(x,1.0,H),(x,1.0,H-.24)],.004)
    kutu(BE,0,1.0,H-.29,L,.05,.05,.008); kutu(mal('#fdfbff',.4,em=7),0,1.0,H-.297,L-.05,.034,.008,.002); isik('AREA',0,1.0,H-.31,K(46,26),'#fbf8ff',L,.05,hedef=(0,1.0,0))
    hdri('interior',.22,40); anahtar(235,'#fff6ec'); return .3
