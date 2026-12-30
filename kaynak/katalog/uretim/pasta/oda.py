import sys as _s; '/root/yeni/pasta' in _s.path or _s.path.insert(0,'/root/yeni/pasta')
import pasta3d as P3
def pasta():
    lib.CZ=1.95; np=P3.np; TAU=2*pi
    DV=mal('#7cc4e4',.75,kabart=.06,olcek=80,oyna=.02); KB=dugum('#e4532f','#d9482a','karo',5.2,.35,.25); BE=mal('#f6f3ec',.6); oda(DV,KB,tavan=mal('#eef6f8',.85),pervaz=None); site('pasta',resim=os.environ.get('RESIM'),cer=mal('#f6f3ec',.4))
    CE=mal('#cfd3d5',.18,1,kabart=.03,olcek=25); TU=mal('#ee5a30',.25,kat=.6); LA=mal('#1f49c4',.3,kat=.5); SE=mal('#f7f4ec',.12,kat=1); AH=dugum('#d8a468','#ad7a42','ahsap',4,.5); SA=mal('#efd32e',.45,kat=.2)
    # alt kuşak: beyaz fayans, üstünde mavi bordür
    FA=mal('#f8f6f0',.16,kat=.8); a=.148; y0=.0
    def fay(x,y,z,yan):
        for j in range(3):
            kutu(FA,x,y,z+j*(a+.006),*((a,.016) if not yan else (.016,a)),a,.006)
    n=int(W/(a+.006))+1
    for i in range(n): fay(-W/2+(i+.5)*W/n,D-.008,0,False)
    m=int(D/(a+.006))
    for i in range(m): [fay(s*(W/2-.008),(i+.5)*D/m,0,True) for s in(-1,1)]
    kutu(LA,0,D-.014,.462,W,.028,.045,.008); [kutu(LA,s*(W/2-.014),D/2,.462,.028,D,.045,.008) for s in(-1,1)]
    # üç katlı dev pasta, porselen ayaklıkta
    def buyuk():
        KR=P3.krema('#f8ebd2',.42,.5); z=.62; P3.ayak(SE,0,0,1.64,z); M=P3.meyveler(); K_=[(1.4,1.12),(1.02,1.02),(.66,.92)]
        for i,(R,h) in enumerate(K_):
            kt=P3.Kat(R,h,z,11*3+i*3+1,'vanilya',.8); kt.govde(KR); zt=z+h; L=[]
            if i==2:
                ku=[(R*.45*cos(rd(q)),R*.45*sin(rd(q)),R*.3,6) for q in range(0,360,52)]; L=P3.yigin(ku,zt+.012,34,lambda x,y,o:(x*x+y*y)<(R-o*1.1)**2)
            else:
                R2=K_[i+1][0]; rm=(R+R2)/2
                for q_,n_ in ((-140,9),(-42,8)) if i==0 else ((-75,8),(-160,6)):
                    ku=[(rm*cos(rd(q_+j*10-10)),rm*sin(rd(q_+j*10-10)),(R-R2)*.26,max(2,n_//3)) for j in range(3)]; L+=P3.yigin(ku,zt+.012,40+i,lambda x,y,o:(R2+o*.8)**2<(x*x+y*y)<(R-o*.75)**2)
            for tr,p,e,o_ in L: P3.kopya(M[tr],p,e,o_)
            z=zt
    grup(buyuk,(-1.88,1.18,.385),(-.56,.98,.31))
    # yer tipi hamur mikseri
    def mikser():
        kutu(TU,0,.05,0,.56,.70,.09,.03); kutu(TU,0,.30,.08,.30,.24,1.02,.06); kutu(TU,0,.02,1.02,.34,.78,.27,.09); sil(TU,0,-.12,.93,.115,.12,.02); sil(CE,0,-.12,.90,.095,.035,.008)
        for s in(-1,1): kutu(TU,s*.215,.02,.50,.05,.42,.055,.018); [sil(mal('#1c1a19',.5),s*.22,q,0,.03,.02) for q in(-.22,.32)]
        kutu(TU,0,.21,.50,.46,.07,.055,.018)
        donel(CE,0,-.12,.30,pr([(0,.0),(.11,.0),(.125,.01),(.19,.09),(.225,.22),(.232,.36),(.236,.372),(.246,.376),(.244,.386),(.228,.384),(.222,.36),(.21,.2),(.17,.1),(0,.03)],8),seg=140)
        donel(P3.krema('#fbf1dc',.45,.4),0,-.12,.30,pr([(.223,.27),(.17,.285),(.09,.32),(.03,.37),(0,.375)],8),seg=100)
        sil(CE,0,-.12,.86,.02,.06); 
        for i in range(9):
            t=i*pi/9; boru(CE,[(cos(t)*r,-.12+sin(t)*r,z) for r,z in((.016,.87),(.06,.80),(.12,.68),(.10,.56),(.0,.52),(-.10,.56),(-.12,.68),(-.06,.80),(-.016,.87))],.0035,'BEZ')
        for i,c in enumerate((SA,mal('#1c1a19',.4))): o=sil(c,.171,-.08+i*.16,1.15,.032,.02,.006); o.rotation_euler=(0,pi/2,0)
        boru(CE,[(.155,.26,.62),(.26,.26,.62),(.34,.26,.70)],.013,'BEZ'); yumak(mal('#1c1a19',.35),.35,.26,.71,.028)
        kutu(CE,0,-.375,1.13,.17,.012,.05,.004)
    grup(mikser,(1.98,1.30,1.06),(.74,1.30,.80),-24,-22)
    # pasta kutuları, kurdeleli
    def kutular():
        KU=mal('#fbf8f0',.7,kabart=.05,olcek=60); z=0
        for i,(w,h,c,r_) in enumerate(((.50,.24,TU,4),(.42,.20,LA,-7),(.33,.17,SA,9))):
            k=[kutu(KU,0,0,0,w,w,h,.004),kutu(KU,0,0,h-.045,w+.012,w+.012,.05,.004),kutu(c,0,0,-.0,.036,w+.018,h+.008,.002),kutu(c,0,0,0,w+.018,.036,h+.008,.002)]; e=bpy.data.objects.new('g',None); bpy.context.scene.collection.objects.link(e)
            for o in k: o.parent=e
            e.location=(0,0,z); e.rotation_euler=(0,0,rd(r_)); z+=h+.008
        for s in(-1,1):
            boru(SA,[(0,0,z+.005),(s*.05,-.01,z+.05),(s*.12,-.015,z+.055),(s*.125,-.005,z+.02),(s*.05,0,z+.008),(0,0,z+.005)],.0085,'BEZ')
        yumak(SA,0,0,z+.012,.02,1.1,1,.8)
    grup(kutular,(1.12,1.55,1.0),(.28,1.62,.86),12)
    # merdane, çırpıcı, un
    def merdane():
        donel(AH,0,0,0,pr([(0,0),(.018,.004),(.026,.03),(.02,.10),(.016,.13)],8)+[(.048,.135),(.052,.145),(.052,.575),(.048,.585),(.016,.59)]+pr([(.016,.59),(.02,.62),(.026,.69),(.018,.716),(0,.72)],8),(0,pi/2,0),seg=64)
    k=grup(merdane,(-.62,.62,1.25,.066),(-.16,.42,.95,.05)); k.rotation_euler=(0,0,rd(16))
    def cirpici():
        donel(LA,0,0,0,pr([(0,0),(.022,.005),(.026,.05),(.019,.16),(.017,.24),(0,.245)],8),(0,pi/2,0),seg=48)
        for i in range(7):
            t=i*pi/7; boru(CE,[(x,cos(t)*r,sin(t)*r) for x,r in((.24,.008),(.36,.045),(.48,.075),(.56,.055),(.585,0),(.56,-.055),(.48,-.075),(.36,-.045),(.24,-.008))],.0038,'BEZ')
    k=grup(cirpici,(.42,.52,1.05,.082),(.34,.36,.8,.062)); k.rotation_euler=(0,rd(0),rd(-20))
    # tavanda emaye abajurlar
    for x,c in K(((-1.25,TU),(0,SA),(1.25,TU)),((0,TU),)):
        boru(mal('#22252a',.5),[(x,1.0,H),(x,1.0,H-.20)],.006); donel(c,x,1.0,H-.42,[(.205,0),(.20,.012),(.16,.07),(.075,.13),(.045,.16),(.04,.22),(0,.225)],seg=96); donel(mal('#fbf7ee',.4),x,1.0,H-.424,[(.2,.003),(.155,.066),(.07,.124),(0,.13)],seg=96); yumak(mal('#ffe9c4',.3,em=6),x,1.0,H-.385,.045); isik('POINT',x,1.0,H-.44,12,'#ffe2b0',.05)
    anahtar(235,'#fff4e2',dolgu=165); return .3
