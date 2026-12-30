import sys; sys.path.insert(0,'/root/yeni/tamir')
import esya as _e
def tamir():
    lib.CZ=1.75
    N=mal('#84dcbf',.78,kabart=.12,olcek=90,oyna=.05); ZE=mal('#22308f',.3,kat=.45,oyna=.10,kabart=.04,olcek=40)
    oda(N,ZE,pervaz=mal('#f3efe2',.4),tavan=mal('#e6f6ee',.8)); site('tamir',3.42,cer=mal('#1b1240',.4),z=.98,zd=.98,gd=1.62)
    hdri('interior',.22,30)
    # boydan boya tezgâh: ahşap tabla, mandalina çekmeceler
    AH=dugum('#d8a868','#a97440','ahsap',3,.42,.3); TU=mal('#f2751c',.38,kat=.35,kabart=.03,olcek=300); KO=mal('#1b1a24',.5); ME=mal('#c9cdcf',.22,1); L=K(4.86,2.18); yb=2.12; T=K(.60,.62)
    kutu(AH,0,yb,T-.05,L,.88,.05,.007); [kutu(KO,sx*(L/2-.05),yb+q,0,.05,.05,T-.05,.004) for sx in(-1,1) for q in(-.38,.38)]
    def dolap(x):
        def f():
            kutu(mal('#f3efe2',.42),0,.0,.05,.74,.72,T-.105,.006); kutu(KO,0,.02,0,.70,.64,.05,.002); hh=(T-.105)/3
            for i in range(3): kutu(TU,0,-.368,.056+i*hh,.715,.022,hh-.012,.006); boru(ME,[(-.09,-.40,.056+hh*(i+.55)),(.09,-.40,.056+hh*(i+.55))],.0075); [boru(ME,[(s*.08,-.40,.056+hh*(i+.55)),(s*.08,-.375,.056+hh*(i+.55))],.006) for s in(-1,1)]; kutu(mal('#fbfaf1',.6),.24,-.381,.056+hh*(i+.42),.11,.002,.045,.001)
        return f
    for x in K((-1.98,1.98),(-.62,.62)): grup(dolap(x),(x,yb+.02,1),(x,yb+.02,1))
    # tezgâh üstü (gerçek ölçünün büyütülmüşü)
    grup(lambda:_e.monitor(em=1.6),(-2.0,2.12,1.62,T),(-.77,2.14,1.06,T),15,14)
    def egik(fn,aci,gx,gy,arka):
        """tezgâhta öne eğik duran sehpa: üstündeki iş görünsün"""
        def f():
            once=set(bpy.context.scene.collection.objects); fn(); kutu(mal('#f3efe2',.45),0,0,-.012,gx,gy,.011,.002); kutu(mal('#f3efe2',.45),0,-gy/2+.004,-.012,gx,.008,.022,.002)
            yeni=[o for o in bpy.context.scene.collection.objects if o not in once and o.parent is None]; e=bpy.data.objects.new('e',None); bpy.context.scene.collection.objects.link(e); e.rotation_euler=(rd(aci),0,0); e.location=(0,0,sin(rd(aci))*gy/2+.012)
            for o in yeni: o.parent=e
            if arka:
                for s_ in(-1,1): boru(ME,[(s_*gx*.36,gy*.30,sin(rd(aci))*gy*.80),(s_*gx*.36,gy*.62,.004)],.005)
        return f
    grup(egik(_e.klavye,16,.45,.16,False),(-1.05,1.92,1.42,T),(-.22,1.88,.98,T),5,4)
    grup(egik(_e.telefon,40,.44,.30,True),(.12,1.98,1.52,T),(.36,1.94,.98,T),-3,-6)
    grup(lambda:_e.buyutec(-1,9),(1.90,2.34,1.5,T),(.80,2.32,.92,T),0,0)
    grup(_e.havya,(1.32,2.16,1.55,T),None,-10)
    grup(egik(_e.vidakutusu,24,.26,.18,True),(.78,2.12,1.35,T),None,-5)
    # yan duvarlarda delikli pano
    def pn(sd):
        def f():
            ka,kg,ek=_e.pano(1.10,.86)
            if sd<0: kg(-.38,.74,'#ff8426'); kg(-.21,.74,'#f3efe2',.05,.16); kg(-.04,.74,'#1f2fd2',.048,.15); ek(.16,.74,2); ek(.30,.74,-2); ek(.44,.74,1); kg(-.30,.38,'#17161d',.05,.16); kg(-.10,.38,'#ff8426',.045,.14); ek(.12,.38,-1); ek(.27,.38,2)
            else: ek(-.42,.74,1); ek(-.28,.74,-2); kg(-.06,.74,'#17161d',.05,.16); kg(.12,.74,'#ff8426'); kg(.29,.74,'#1f2fd2',.05,.17); kg(.44,.74,'#f3efe2'); kg(-.34,.38,'#f3efe2',.05,.16); ek(-.14,.38,2); ek(0,.38,-1); kg(.22,.38,'#17161d',.05,.15)
        return f
    for sd in(-1,1):
        k=grup(pn(sd),(sd*(A-.001),1.22,1.32,1.22),(sd*(A-.001),1.25,1.2,2.05)); k.rotation_euler=(0,0,-sd*pi/2)
    # önde: eski şarj aletleri sandığı ve tabure
    grup(_e.kasa_kablo,(1.42,.72,1.75),(.56,.78,1.25),-14,-12)
    def tabure():
        sil(TU,0,0,.60,.20,.06,.022); donel(ME,0,0,.0,[(0,.10),(.028,.10),(.028,.46),(.018,.46),(.018,.60),(0,.60)]); halka(ME,0,0,.30,.15,.011); [boru(ME,[(.02*cos(a),.02*sin(a),.30),(.15*cos(a),.15*sin(a),.30)],.008) for a in(0,2*pi/3,4*pi/3)]
        for i in range(5):
            a=2*pi*i/5+.3; boru(ME,[(.02*cos(a),.02*sin(a),.12),(.25*cos(a),.25*sin(a),.075)],.016); sil(KO,.25*cos(a),.25*sin(a)-.012,.03,.03,.024,.005,(pi/2,0,a))
    grup(tabure,(-.72,.95,.92),(-.42,.95,.72))
    # ışık: sıcak tepe, monitörden mavi, tavanda lineer lamba
    for x in K((-1.05,1.05),(0,)):
        kutu(mal('#f3efe2',.4),x,1.35,H-.05,K(1.25,1.2),.11,.05,.008); kutu(mal('#fff3df',.4,em=7),x,1.35,H-.062,K(1.18,1.13),.075,.014,.004); isik('AREA',x,1.35,H-.08,58,'#fff0d8',K(1.18,1.13),.08,hedef=(x,1.35,0))
    isik('AREA',K(-1.72,-.62),1.55,T+K(.50,.34),26,'#2f49ff',.5,.4,hedef=(K(-1.2,-.3),.4,0))
    anahtar(190,'#ffefd8',dolgu=170); return .18
