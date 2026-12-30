# Yelkovan dükkânı: sarkaçlı ayaklı saat, ustanın tezgâhı, dev mekanizma, duvarda durmuş ve yürüyen saatler
def saat():
    sys.path.insert(0,'/root/yeni/saat'); import kasa as KS, numpy as np
    lib.CZ=1.9
    DU=mal('#c3ccc1',.85,kabart=.12,olcek=80,oyna=.05); LA=mal('#8f2140',.5,kat=.15,oyna=.05); ZE=dugum('#b99a74','#8a6a48','ahsap',2.0,.42,.25)
    oda(DU,ZE,tavan=mal('#eef0ea',.85),pervaz=mal('#4a5650',.45)); site('' if os.environ.get('BOS') else 'saat',cer=mal('#4a5650',.4))
    CE=mal('#c9ccce',.2,1,kabart=.03,olcek=30); PI=mal('#c9a059',.26,1); CV=dugum('#7d4f2e','#472817','ahsap',2.6,.38,.35); CA=dugum('#caa06c','#96683a','ahsap',3,.45,.15); SI=mal('#23282a',.42,kat=.2); KA=mal('#f0ecdf',.55); YA=mal('#b30f3d',.35,kat=.4); YE=mal('#a9bfae',.7)
    def yuz(r,sa,dk,cer,kal=.06,rakam=True):
        """Duvar saati: -y'ye bakar, merkez orijinde"""
        L=[donel(cer,0,0,0,[(0,0),(r*1.12,0),(r*1.14,kal*.3),(r*1.1,kal),(r*1.03,kal*1.15),(r,kal*.8),(r,kal*.55)],(pi/2,0,0)),sil(KA,0,0,0,r*1.0,kal*.5,.001,(pi/2,0,0))]; y=-kal*.52
        for i in range(60): a=2*pi*i/60; b=i%5==0; q=kutu(SI,0,0,0,r*(.035 if b else .012),.002,r*(.13 if b else .05),0); q.location=(r*.86*sin(a),y,r*.86*cos(a)); q.rotation_euler=(0,a,0); L.append(q)
        if rakam:
            for i in range(1,13): a=2*pi*i/12; q=KS.yaz(str(i),SI,r*.66*sin(a),y-.002,0,r*.24,'rakam.ttf'); q.location=(r*.66*sin(a),y-.002,r*.66*cos(a)); q.rotation_euler=(pi/2,0,0); L.append(q)
        for a,uz,en in((2*pi*(sa+dk/60)/12,.5,.05),(2*pi*dk/60,.8,.035)): q=kutu(SI,0,0,0,r*en,.004,r*uz*1.18,.001); q.location=(r*uz*.41*sin(a),y-.012-.006*uz,r*uz*.41*cos(a)); q.rotation_euler=(0,a,0); L.append(q)
        L.append(sil(PI,0,y,0,r*.05,.03,.002,(pi/2,0,0))); k=bpy.data.objects.new('yuz',None); bpy.context.scene.collection.objects.link(k)
        for o in L: o.parent=k
        return k
    # ayaklı saat
    def ayakli():
        kutu(CV,0,0,0,.52,.32,.10,.012); kutu(CV,0,0,.10,.46,.28,.42,.01); kutu(CV,0,0,.52,.50,.31,.04,.012); kutu(CV,0,0,1.52,.50,.31,.05,.012); kutu(CV,0,.10,.56,.36,.04,.96,.004)
        for s in(-1,1): kutu(CV,s*.165,0,.56,.045,.26,.96,.006); donel(PI,s*.05,-.02,.86-s*.09,[(0,0),(.022,0),(.026,.01),(.026,.20),(.022,.21),(0,.21)]); boru(PI,[(s*.05,-.02,1.07-s*.09),(s*.05,-.02,1.5)],.003)
        boru(PI,[(.0,.03,1.5),(.028,.03,.78)],.006); sil(PI,.03,.035,.74,.07,.018,.004,(pi/2,0,0)); kutu(CV,0,0,1.57,.52,.31,.52,.012); kutu(CV,0,0,2.09,.60,.37,.05,.016); donel(CV,0,.155,2.14,[(.25,0),(.24,.0),(0,0)],seg=64)
        for s in(-1,1): donel(PI,s*.22,-.06,2.14,[(0,0),(.022,0),(.028,.03),(.012,.05),(.02,.075),(.006,.11),(0,.13)])
        k=yuz(.19,10,9,PI,.04); k.location=(0,-.156,1.83)
        yumak(PI,0,-.05,2.2,.045); kutu(CV,0,-.05,2.12,.12,.12,.06,.01)
    grup(ayakli,(-2.05,1.55,1.06),(-.78,1.5,.92),14)
    # tezgâh: çekmeceli, üstünde minder, lamba, fanus, takım
    def tezgah():
        kutu(CA,0,0,.94,1.05,.62,.05,.008); kutu(CA,0,.29,.99,1.05,.03,.12,.006)
        for s in(-1,1): kutu(CA,s*.50,0,.99,.03,.6,.07,.006)
        for s in(-1,1):
            kutu(CA,s*.36,.02,0,.30,.54,.94,.006)
            for i in range(5): kutu(CV,s*.36,-.258,.06+i*.175,.27,.02,.16,.006); sil(PI,s*.36,-.268,.14+i*.175,.014,.022,.003,(pi/2,0,0))
        kutu(YE,-.08,-.06,.99,.62,.38,.008,.003)
        donel(mal('#ffffff',.02,0,gec=1,ior=1.3),.28,.12,1.0,[(.10,0),(.102,.0),(.102,.1),(.09,.16),(.05,.2),(0,.212)]); sil(CV,.28,.12,.99,.115,.02,.004); 
        for i,(x,y,r) in enumerate(((-.3,-.1,.028),(-.22,-.13,.02),(-.16,-.06,.03),(-.1,-.15,.018),(-.28,.0,.022))): sil(PI if i%2 else CE,x,y,.999,r,.005,.001)
        sil(CE,.05,-.04,1.0,.07,.022,.005); boru(SI,[(-.44,.2,.99),(-.44,.2,1.32),(-.34,.1,1.60),(-.12,-.02,1.52)],.012,'BEZ'); sil(SI,-.44,.2,.99,.075,.025,.006); donel(LA,-.09,-.05,1.40,[(.13,0),(.127,.004),(.07,.075),(.035,.11),(0,.115)],(rd(12),rd(-14),0)); yumak(mal('#fff0cf',.3,em=8),-.10,-.05,1.44,.028); isik('SPOT',-.1,-.05,1.43,14,'#ffe8c2',.03,hedef=(-.06,-.08,1.0),aci=110,yumusak=.7)
        for i in range(5): boru((CE,PI,SI,CE,PI)[i],[(.40,.10+i*.035,1.0),(.40+.01*i,.09+i*.035,1.16+.02*(i%3))],.006); 
        donel(CV,.41,.16,.99,[(0,0),(.055,0),(.06,.08),(.05,.085),(.05,.02),(0,.02)])
    grup(tezgah,(1.92,1.35,1.02),(.62,1.4,.82),-13)
    def tabure(): sil(LA,0,0,.60,.17,.07,.025); boru(CE,[(0,0,.12),(0,0,.6)],.022); [boru(SI,[(0,0,.14),(.2*cos(a),.2*sin(a),.02)],.016) for a in [2*pi*i/5 for i in range(5)]]
    grup(tabure,(1.12,.95,1),None)
    # dev mekanizma: aynı ölçülerle, demir ayakta
    def dev():
        KS.temizle(); o0=set(bpy.context.scene.collection.objects); M,P=KS.makine(); k=bpy.data.objects.new('dev',None); bpy.context.scene.collection.objects.link(k); M.parent=k; k.scale=(.026,)*3; k.location=(0,0,.50); k.rotation_euler=(rd(74),0,0)
        halka(SI,0,.05,.50,.385,.018,(rd(74),0,0)); kutu(SI,0,.10,0,.62,.34,.03,.008); [boru(SI,[(s*.22,.12,.03),(s*.30,.07,.27)],.016) for s in(-1,1)]
    grup(dev,(-1.22,.72,1.0),(-.42,.55,.92),12)
    # yan duvarlardaki saatler: hepsi başka saatte, biri 3.47'de
    for x,y,z,r,sa,dk,c in ((-1,1.02,2.42,.17,3,47,SI),(-1,1.85,2.72,.13,7,5,PI),(-1,.42,2.2,.12,11,30,CV),(1,1.0,2.55,.19,1,20,CV),(1,1.82,2.35,.13,5,55,SI),(1,.40,2.35,.12,8,12,PI)): k=yuz(r,sa,dk,c); k.location=(x*(A-.005),y,z); k.rotation_euler=(0,0,-x*pi/2) 
    # yere dayalı dev çark ve bırakılmış yakut taş
    def cark(): o=KS.cark_(60,.2,-.5,1.0,5,1.5,.85,mil=.3); o.scale=(.05,)*3; o.location=(0,0,.31); o.rotation_euler=(rd(76),0,0)
    grup(cark,(.62,.42,.86),(.30,.36,.62),-16)
    anahtar(300,'#fff6e8'); return .35
