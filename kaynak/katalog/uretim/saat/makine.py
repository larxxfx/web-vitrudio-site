"""Yelkovan'ın 13 linyelik el kurmalı mekanizması. Her parça, kendi ekseninde bir boş nesne (evi: 'ev')."""
from malzeme import *
import cizgi as C
from math import sin,cos,pi,radians as rd,atan2,hypot
YAZI='/root/yeni/saat/f/'
PIRINC='#d9b36c'; ALTIN='#e2bd78'
def cocuk(o,e,loc=(0,0,0),rot=(0,0,0)): o.parent=e; o.location=loc; o.rotation_euler=rot; return o
def faz(c1,z1,f1,c2,z2):
    """c2'deki z2 dişlinin c1'dekini kavrayan açısı"""
    th=atan2(c2[1]-c1[1],c2[0]-c1[0]); u=((th-f1)/(2*pi/z1))%1; ub=(.5-u)%1; return th+pi-ub*2*pi/z2
def dondur(p,a): c,s=cos(a),sin(a); return np.asarray(p)@np.array([[c,s],[-s,c]])
def yaz(t,m,x,y,z,boy,font,a=0,aralik=1.0,kal=.004):
    cu=bpy.data.curves.new('y','FONT'); cu.body=t; cu.size=boy; cu.align_x='CENTER'; cu.align_y='CENTER'; cu.space_character=aralik; cu.extrude=kal; cu.font=bpy.data.fonts.load(YAZI+font,check_existing=True); cu.materials.append(m); o=bpy.data.objects.new('y',cu); bpy.context.scene.collection.objects.link(o); o.location=(x,y,z); o.rotation_euler=(0,0,a); return o
def vida(ad,R=.87,h=.5,L=2.4,aci=.4,m=None,e=None,ince=None):
    """Baş üstü z=0, yarık açısı aci"""
    m=m or mavi(); ce=parlak('#b9babb',.2); X,Y=C.g(.02,R+.1); yk=.13*R/.87+.02; F=C.smax(C.daire(X,Y,(0,0),R),.0+yk-np.abs(Y),.02); par=C.kontur(X,Y,F,.05)[:2]; o=[]
    for p in par: o.append(levha([p],-.20,0,m,parlak('#5f78bd',.08) if m is mavi() else m,m,pah=.075))
    r=.5*R; o.append(tornala([(0,-h),(R-.02,-h),(R,-h+.03),(R,-.19),(0,-.19)],m,96)); pr_=[(r,-h)]; n=int(L/.16)
    for i in range(n): z=-h-.12-i*.16; pr_+=[(r,z),(r-.09,z-.08)]
    pr_+=[(r-.12,-h-L),(0,-h-L)]; o.append(tornala(pr_,ce,40,kes=60)); e=e or bos_(ad); g=bos_(ad+'-g',o); g.rotation_euler=(0,0,aci); g.parent=e; e['alt']=-h-L; e['yan']=R; return e
def tas(e,x,y,z,R=.80,delik=.13,mil=.115,chaton=False):
    """Yakut yatak taşı: yağ çukuru, delik, içinde milin ucu. z: üst yüz"""
    L=[]; L.append(tornala([(delik,-.62),(R-.04,-.62),(R,-.56),(R,-.05),(R-.05,0),(.50*R,0),(.42*R,-.05),(.30*R,-.15),(delik+.03,-.21),(delik,-.23),(delik,-.62)],yakut(),72,kes=50)); L.append(tornala([(0,-.63),(R+.03,-.63),(R+.03,-.7),(0,-.7)],parlak('#d8c9a8',.3),48))
    if mil: L.append(tornala([(mil,-.6),(mil,-.17),(mil-.03,-.13),(0,-.115)],parlak('#d9dadb',.06),40))
    if chaton: L.append(tornala([(R+.01,-.3),(R+.01,-.02),(R+.05,.02),(R+.28,.02),(R+.33,-.03),(R+.33,-.3)],halkali(ALTIN,.16),72))
    for o in L: cocuk(o,e,(x,y,z))
    return L
def cark_(z,m,z0,kal,kollar,r0,kol,h=PIRINC,mil=.3):
    d=C.cark(z,m); rp=m*z/2; ic=rp-1.35*m-.34*(1 if rp>3.6 else .85); K=[d]+C.pencere(kollar,r0,ic,kol); return levha(K,z0,z0+kal,halkali(h,.2),parlak('#ecd29a',.12),firca(h,(0,0,1),.3),pah=.035)
def pin_(z,m,z0,z1,f): o=levha([dondur(C.pinyon(z,m),f)],z0,z1,parlak('#b4b6b8',.13),parlak('#d5d6d8',.08),parlak('#a9abad',.12),pah=.04,altpah=.04); return o
def mil(a,b,r=.26,ince=.115): return tornala([(0,a),(ince*.9,a),(ince,a+.05),(ince,a+.4),(r,a+.46),(r,b-.46),(ince,b-.4),(ince,b-.05),(ince*.9,b),(0,b)],parlak('#bfc1c3',.1),40)
KAL=(2.9,4.1)   # köprülerin alt ve üst yüzü
def makine():
    P={}
    M=bos_('makine')
    # ---- alt plaka
    pl=perlaj(); pk=parlak('#d6d4cc',.12); koyu=mal('#0b0b0c',.6,.6)
    X,Y=C.g(.05,14.2); kolcep=C.smax(C.daire(X,Y,(-14,0),2.2),np.abs(Y)-1.1,.2); ust=C.kontur(X,Y,C.smax(C.daire(X,Y,(0,0),13.95),-kolcep,.1))[:1]
    L=[tornala([(0,-.7),(13.9,-.7),(14.15,-.75),(14.15,-1.1),(13.6,-1.15),(13.6,-1.95),(13.5,-2.05),(0,-2.05)],[pl]), levha(ust+[p[::-1] if C.alan(p)>0 else p for p in C.oyuk()[:4]],-.7,0,pl,pk,pk,pah=.09)]
    L+=[levha([p],-.05,KAL[0]-.01,firca('#c9c8c2',(1,0,0),.3),pk,pk,pah=.08) for p in C.direkler()]+[levha([p],-.05,3.93,firca('#c9c8c2',(1,0,0),.3),pk,pk,pah=.08) for p in C.direk_denge()]
    plaka=bos_('plaka',L); plaka.parent=M
    for (x,y),z in((C.MERKEZ,-.68),(C.UCUNCU,.02),(C.DORT,.02),(C.ESK,-.68),(C.MASA,-.68 if hypot(C.MASA[0]-C.DENGE[0],C.MASA[1]-C.DENGE[1])<5.1 else .02),(C.DENGE,-.68)): tas(plaka,x,y,z,.78,mil=None)
    cocuk(tornala([(.6,.0),(.6,.25),(1.5,.25),(1.6,.18),(1.6,0)],halkali(ALTIN,.2)),plaka,(*C.KOVAN,-.7))
    for v,z in [(q,KAL[0]) for q in C.V_KOVAN+C.V_TREN]+[(C.V_DENGE,3.94)]+[(q,.001) for q in C.V_MASA]: cocuk(tornala([(0,.0),(.44,.0),(.5,.004),(.62,.004)],koyu,40),plaka,(*v,z))
    # ---- kovan (yay hariç)
    f0=0.; kv=halkali('#dcc08a',.22); L=[levha([C.cark(80,.15),C.cember((0,0),5.4,delik=True)],.80,1.2,kv,parlak('#ecd29a',.12),parlak('#d8b878',.16),pah=.05,altpah=.05)]
    L.append(tornala([(0,.55),(5.5,.55),(5.6,.62),(5.6,2.42),(5.53,2.5),(5.32,2.5),(5.27,2.45),(5.27,.8),(0,.8)],kv)); L.append(tornala([(0,3.98),(.52,3.98),(.6,3.9),(.6,2.75),(1.15,2.7),(1.2,2.64),(1.2,.8)],parlak('#c4c6c8',.12),64)); k=kutu(parlak('#c4c6c8',.12),0,0,1.3,.35,.34,.8,.05); k.location=(1.22,0,1.7); L.append(k)
    P['kovan']=dict(e=bos_('kovan',L),ev=(*C.KOVAN,0),alt=.55)
    P['kapakcik']=dict(e=bos_('kapakcik',[tornala([(.72,2.36),(5.2,2.36),(5.25,2.40),(5.25,2.56),(5.18,2.62),(1.35,2.62),(1.28,2.56),(.72,2.56),(.72,2.36)],halkali('#dcc08a',.2)),cocuk(tornala([(0,2.621),(.22,2.621)],koyu,32),bos_('q'),(3.6,1.2,0))]),ev=(*C.KOVAN,0),alt=2.36); 
    # ---- çark takımı, dişler kavrayacak açıda
    f_mp=faz(C.KOVAN,80,f0,C.MERKEZ,10); f_mc=.11; f_up=faz(C.MERKEZ,80,f_mc,C.UCUNCU,10); f_uc=.07; f_dp=faz(C.UCUNCU,75,f_uc,C.DORT,10); f_dc=.05; f_ep=faz(C.DORT,80,f_dc,C.ESK,8)
    def takim(ad,ev,parca): P[ad]=dict(e=bos_(ad,parca),ev=(*ev,0))
    w=cark_(80,.125,.13,.24,5,1.15,.55); w.rotation_euler=(0,0,f_mc); takim('merkez',C.MERKEZ,[w,pin_(10,.15,.5,1.5,f_mp),mil(-1.15,3.96,.42,.16),tornala([(.42,.37),(1.0,.37),(1.05,.32),(1.05,.05),(.42,.05)],halkali(ALTIN,.2),64)])
    w=cark_(75,.105,1.5,.2,4,.95,.46); w.rotation_euler=(0,0,f_uc); takim('ucuncu',C.UCUNCU,[w,pin_(10,.125,.03,.62,f_up),mil(-.45,3.96),tornala([(.26,1.7),(.75,1.7),(.8,1.66),(.8,1.42),(.26,1.42)],halkali(ALTIN,.2),64)])
    w=cark_(80,.085,.72,.18,4,.85,.4); w.rotation_euler=(0,0,f_dc); takim('dort',C.DORT,[w,pin_(10,.105,1.15,2.1,f_dp),mil(-.45,3.96),tornala([(.26,.9),(.65,.9),(.7,.86),(.7,.65),(.26,.65)],halkali(ALTIN,.2),64)])
    es=parlak('#c8cacd',.1); X,Y=C.g(.02,2.2); w=levha([C.esk_carki()]+C.pencere(4,.62,1.52,.3),1.36,1.50,es,es,es,pah=.025,altpah=.02); takim('maşa-çarkı',C.ESK,[w,pin_(8,.085,.5,1.15,f_ep),mil(-1.1,3.96,.2,.1)])
    # ---- maşa: x ekseni dengeye bakar
    X,Y=C.g(.02,4); kap=lambda a,b,r:np.hypot(X-a[0]-np.clip(((X-a[0])*(b[0]-a[0])+(Y-a[1])*(b[1]-a[1]))/((b[0]-a[0])**2+(b[1]-a[1])**2),0,1)*(b[0]-a[0]),Y-a[1]-np.clip(((X-a[0])*(b[0]-a[0])+(Y-a[1])*(b[1]-a[1]))/((b[0]-a[0])**2+(b[1]-a[1])**2),0,1)*(b[1]-a[1]))-r
    F=C.daire(X,Y,(0,0),.38)
    for a,b,r in(((0,0),(-.35,1.0),.2),((-.35,1.0),(-.62,1.42),.22),((0,0),(-.35,-1.0),.2),((-.35,-1.0),(-.62,-1.42),.22),((0,0),(2.35,0),.15),((2.3,0),(2.75,.33),.1),((2.3,0),(2.75,-.33),.1)): F=C.smin(F,kap(a,b,r),.14)
    fm=[levha(C.kontur(X,Y,F,.05)[:1],1.34,1.52,parlak('#cfd1d3',.07),es,es,pah=.045),mil(-1.1,2.36,.2,.1)]
    for s in(-1,1): k=kutu(yakut(),0,0,1.31,.2,.62,.24,.015); k.location=(-.80,s*1.14,1.43); k.rotation_euler=(0,0,s*rd(14)); fm.append(k)
    e=bos_('masa',fm); P['masa']=dict(e=e,ev=(*C.MASA,0),aci=C.MASA_ACI)
    # ---- denge: iki kollu, vidalı çember, spiral
    al=parlak('#e6c888',.13); L=[tornala([(4.02,2.74),(4.06,2.70),(4.52,2.70),(4.58,2.76),(4.58,3.30),(4.52,3.36),(4.06,3.36),(4.02,3.32),(4.02,2.74)],[halkali('#e2c07c',.17)],160)]
    X,Y=C.g(.04,4.4); k=C.smin(C.daire(X,Y,(0,0),.95),np.abs(Y)-.30-.05*np.abs(X)/4,.5); L.append(levha(C.kontur(X,Y,C.smax(k,np.hypot(X,Y)-4.1,.05),.1)[:1]+[C.cember((0,0),.3,delik=True)],2.86,3.12,halkali('#e2c07c',.17),al,al,pah=.07))
    for i in range(16):
        if i%8==0: continue
        a=2*pi*i/16; v=vida('dv',.30,.42,.2,.3+i,parlak('#ecd092',.12)); v.parent=None; q=bos_('dvq',[v]); q.rotation_euler=(0,pi/2,a); v.location=(0,0,.36); q.location=(4.58*cos(a),4.58*sin(a),3.03); L.append(q)
    L+=[mil(-1.05,4.42,.3,.1),tornala([(.3,3.2),(.62,3.2),(.66,3.24),(.66,3.72),(.3,3.75)],al,48),tornala([(.3,1.78),(.98,1.78),(1.02,1.82),(1.02,1.94),(.3,1.94)],es,64)]; L.append(tornala([(0,1.28),(.13,1.28),(.13,1.8),(0,1.8)],yakut(),24)); L[-1].location=(-.74*cos(C.MASA_ACI),-.74*sin(C.MASA_ACI),0)
    P['denge']=dict(e=bos_('denge',L),ev=(*C.DENGE,0)); sp=spiral(0); sp.parent=P['denge']['e']; P['denge']['spiral']=sp
    # ---- köprüler
    cn=cenevre(); an=parlak('#e4e3df',.07); yn=firca('#bcbbb6',(0,0,1),.3)
    def kopru(ad,K,taslar,vidalar,mrk,z=KAL,ust=cn,Rt=.80,rv=1.02,pah=.27):
        K=K+[C.cember(c,Rt+.03,delik=True) for c in taslar]+[C.cember(c,rv,delik=True) for c in vidalar]; e=bos_(ad); cocuk(levha(K,*z,ust,an,yn,pah=pah,altpah=.05,ad=ad),e,(-mrk[0],-mrk[1],0)); P[ad]=dict(e=e,ev=(*mrk,0),alt=z[0]); return e,(lambda x,y:(x-mrk[0],y-mrk[1]))
    e,q=kopru('kovan-koprusu',C.kopru_kovan(),[],C.V_KOVAN+[C.CIT],(-3.4,5.2))
    gravur=mal('#7d4d12',.4,.6); 
    # cırcır ve yayı
    X,Y=C.g(.03,4); ci=C.KOVAN[0]-C.CIT[0],C.KOVAN[1]-C.CIT[1]; ca=atan2(ci[1],ci[0]); F=C.smin(np.hypot(X,Y)-.92,C.smax(np.hypot(X,Y-1.2)-1.75,-(np.hypot(X+.55,Y-1.4)-1.5),.05),.2); F=C.smax(F,np.hypot(X,Y)-2.0,.05)
    cl=levha(C.kontur(X,Y,F,.06)[:1]+[C.cember((0,0),.5,delik=True)],4.16,4.62,firca('#c9cacb',(1,0,0),.22),parlak(),es,pah=.1); cocuk(cl,e,(*q(*C.CIT),0),(0,0,ca-rd(86))); cocuk(vida('cv',.78,.42,.5,1.1),e,(*q(*C.CIT),4.9))
    boru_=boru(parlak('#c9cbce',.12),[(*q(*n),4.3) for n in [(-9.6,6.6),(-10.2,8.0),(-9.3,9.6),(-7.4,10.2),(-6.7,9.6)]],.075,'BEZ'); boru_.parent=e; cocuk(vida('cy',.5,.3,.3,.2),e,(*q(-9.6,6.4),4.42))
    e,q=kopru('tren-koprusu',C.kopru_tren(),[C.MERKEZ,C.UCUNCU,C.DORT,C.ESK],C.V_TREN,(-3.2,-5.6))
    for c in(C.MERKEZ,C.UCUNCU,C.DORT,C.ESK): tas(e,*q(*c),3.93,mil=None)
    cocuk(yaz('YELKOVAN',gravur,0,0,0,.88,'yazi.ttf',0,1.22),e,(*q(-7.75,-8.2),4.102),(0,0,rd(-42))); cocuk(yaz('17 TAŞ',gravur,0,0,0,.92,'yazi.ttf',0,1.2),e,(*q(-.55,-9.35),4.102))
    e,q=kopru('denge-koprusu',C.kopru_denge(),[C.DENGE],[C.V_DENGE],(8.6,3.6),z=(3.95,5.05),Rt=.98)
    # darbe emici yatak: altın yuva, üst taş, lir yay
    for o in (tornala([(1.0,4.6),(1.0,5.08),(.95,5.13),(.80,5.13),(.75,5.08),(.74,4.95)],halkali(ALTIN,.14),72),tornala([(.76,4.7),(.76,4.93),(.70,4.98),(.45,5.03),(0,5.05)],yakut(),64,kes=60)): cocuk(o,e,(*q(*C.DENGE),0))
    ly=[(.62*cos(t),.62*sin(t)) for t in np.linspace(rd(-240),rd(60),30)]; ly=[(-.1,.86),(-.16,.5)]+[(x*.95,y*.95) for x,y in ly][2:-2]+[(.16,.5),(.1,.86)]; o=boru(parlak('#e8d39b',.1),[(x,y,5.08) for x,y in ly],.042,'BEZ'); cocuk(o,e,(*q(*C.DENGE),0))
    # ayar kolu: bakımda çok az döner
    X,Y=C.g(.03,5); F=C.smin(np.hypot(X,Y)-1.52,np.maximum(np.abs(X)-(.30-.055*Y),np.maximum(-Y,Y-4.35)),.35); rg=levha(C.kontur(X,Y,F,.07)[:1]+[C.cember((0,0),1.05,delik=True)],5.07,5.2,firca('#cfd0d2',(0,1,0),.2),parlak(),es,pah=.05); P['ayar']=cocuk(rg,e,(*q(*C.DENGE),0),(0,0,rd(-10)))
    kz=mal('#1a1a1c',.5,.3)
    for i in range(-3,4):
        a=rd(90-11+i*4.6); r0,r1=4.75,5.3+(.25 if i in(-3,3,0) else 0); o=kutu(kz,0,0,0,r1-r0,.075,.006,0); cocuk(o,e,(q(*C.DENGE)[0]+(r0+r1)/2*cos(a),q(*C.DENGE)[1]+(r0+r1)/2*sin(a),5.055),(0,0,a))
    for t,i in(('+',-4.3),('−',4.3)): a=rd(90-11+i*4.6); cocuk(yaz(t,kz,0,0,0,1.0,'yazi.ttf'),e,(q(*C.DENGE)[0]+5.05*cos(a),q(*C.DENGE)[1]+5.05*sin(a),5.053))
    cocuk(tornala([(0,3.4),(.26,3.4),(.26,4.0)],es,24),e,(*q(C.DENGE[0]+2.62*cos(rd(80)),C.DENGE[1]+2.62*sin(rd(80))),0))
    e,q=kopru('masa-koprusu',C.kopru_masa(),[C.MASA],[],(7.2,-5.8),z=(1.98,2.5),ust=firca('#cfcec9',(1,0,0),.24),Rt=.62,pah=.14)
    tas(e,*q(*C.MASA),2.45,.6,.11,None)
    # ---- kurma dişlileri
    a=atan2(C.KURMA[1]-C.KOVAN[1],C.KURMA[0]-C.KOVAN[0]); kare_=lambda r:np.array([(r,-r),(-r,-r),(-r,r),(r,r)])
    P['kurma']=dict(e=bos_('kurma',[levha([C.mandal(52,3.9,.34),C.yeniden(kare_(.62),.2)],4.2,4.78,gunes(),parlak(),es,pah=.15)]),ev=(*C.KOVAN,0),alt=4.2)
    P['ara']=dict(e=bos_('ara',[levha([dondur(C.mandal(32,2.4,.34),faz(C.KOVAN,52,0,C.KURMA,32)),C.cember((0,0),.9,delik=True)],4.2,4.78,gunes('#c5c6c7',.25),parlak(),es,pah=.15)]),ev=(*C.KURMA,0),alt=4.2)
    # ---- vidalar
    for i,(v,z,a) in enumerate([(q,KAL[1],b) for q,b in zip(C.V_KOVAN,(.5,2.2,1.2))]): P[f'kv{i}']=dict(e=vida(f'kv{i}',aci=a),ev=(*v,z))
    for i,(v,a) in enumerate(zip(C.V_TREN,(2.7,.9,.1))): P[f'tv{i}']=dict(e=vida(f'tv{i}',aci=a),ev=(*v,KAL[1]))
    P['dv']=dict(e=vida('dv_',.98,.55,2.8,1.9),ev=(*C.V_DENGE,5.06)); [P.__setitem__(f'mv{i}',dict(e=vida(f'mv{i}',.62,.36,1.7,.6+i),ev=(*v,2.62))) for i,v in enumerate(C.V_MASA)]
    P['kurma-v']=dict(e=vida('kurma-v',1.32,.36,1.5,.9),ev=(*C.KOVAN,5.12)); P['ara-v']=dict(e=vida('ara-v',1.28,.36,1.2,2.4),ev=(*C.KURMA,5.12))
    for k,p in P.items():
        if isinstance(p,dict): e=p['e']; e.parent=M; e.location=p['ev']; e.rotation_euler=(0,0,p.get('aci',0))
    return M,P
def spiral(phi,o=None):
    """Denge yayı: dış ucu köprüde sabit, iç ucu dengeyle döner; aralık buna göre nefes alır. Dengenin kendi ekseninde durur, dış uç geri döndürülür."""
    t=np.linspace(0,1,900); tur=2*pi*11.25; a0=rd(80)-tur; th=a0+phi+t*(tur-phi); r=.66+(2.62-.66)*t**(1+.10*phi/3); th=th-phi
    P=np.c_[r*np.cos(th),r*np.sin(th),np.full(900,3.42)]; return serit(P,.045,.24,mavi(.1),'spiral',o)
