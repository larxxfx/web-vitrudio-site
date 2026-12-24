import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *
RW,RD,RH=3.3,2.3,1.86; TW=.10; FT=.13
def build(w,h,spp):
    s=reset(w,h,spp,world=(.10,.16,.34),ws=.42,look='AgX - Medium High Contrast',exposure=.75)
    s.render.film_transparent=True; s.render.image_settings.color_mode='RGBA'
    random.seed(6)
    M=lambda n,c,r=.6,m=0,**k: mat(n,c,r,m,**k)
    ext=M('ext',(.022,.040,.095),.45); brass=M('brass',(.80,.54,.25),.28,1.0); wood=M('wood',(.26,.13,.06),.5); wood2=M('wood2',(.42,.26,.14),.55); dark=M('dark',(.03,.03,.035),.4); white=M('white',(.78,.75,.70),.5); green=M('green',(.06,.13,.04),.6); clay=M('clay',(.48,.20,.11),.75); cream=M('cream',(.72,.62,.48),.7); wine=M('wine',(.20,.016,.032),.8,Sheen_Weight=.3); teal=M('teal',(.03,.15,.15),.8); blue=M('blue',(.06,.11,.24),.8); steel=M('steel',(.55,.55,.57),.3,1); screen=emis('screen',(.45,.70,1),1.6); black=M('blk',(.01,.01,.012),.3)
    walls=[(.30,.33,.42),(.50,.40,.28),(.55,.44,.36),(.34,.17,.12),(.28,.36,.30),(.46,.33,.30),(.24,.30,.42),(.20,.12,.10)]
    W2=RW+TW/2+TW; tot=4*(RH+FT)
    # gövde
    for f in range(5):
        z=f*(RH+FT); box('slab',2*RW+3*TW+.10,RD+.16,FT,ext,(0,0,z+FT/2),.015)
        box('trim',2*RW+3*TW+.13,.03,.035,brass,(0,-RD/2-.085,z+FT/2),.006)
    for x in (-RW-TW,0,RW+TW): box('wl',TW,RD,tot,ext,(x,.0,tot/2),.01)
    box('bk',2*RW+3*TW,.1,tot,ext,(0,RD/2+.05,tot/2+.05),.01)
    # çatı: korkuluk, bitki, tabela direği
    zt=tot+FT
    box('par',2*RW+3*TW+.10,.05,.16,ext,(0,-RD/2-.05,zt+.08),.01); box('par2',2*RW+3*TW+.13,.02,.02,brass,(0,-RD/2-.08,zt+.165),.004)
    G={'rooms':[],'lights':[],'ems':[(screen,1.6)]}
    def em(name,c,st):
        m=emis(name,c,st); G['ems'].append((m,st)); return m
    def lamp(p,pw,c=(1,.66,.36),r=.12,room=0):
        o=point(p,pw,c,r); G['lights'].append((o,pw,room)); return o
    def pend(x,y,z,l,room,r=.16,m=None):
        tube('cord',[(x,y,z),(x,y,z-l)],.008,dark,6)
        lathe('shade',[(.03,0),(r*.6,-.05),(r,-.16),(r-.012,-.16),(r*.55,-.055),(.02,-.012)],m or brass,40,(x,y,z-l))
        lathe('bulb',[(.0004,-.17),(.05,-.15),(.06,-.11),(.03,-.05),(.0004,-.04)],em('b%d%.1f'%(room,x),(1,.62,.30),16),20,(x,y,z-l))
        lamp((x,y,z-l-.22),26,room=room,r=.07)
    def plant(x,y,z,s=1,n=16):
        lathe('pot',[(0,0),(.09*s,0),(.12*s,.20*s),(.10*s,.20*s),(.09*s,.17*s),(0,.17*s)],clay,24,(x,y,z))
        for i in range(n):
            a=random.uniform(0,6.28); L=random.uniform(.25,.5)*s; b=random.uniform(.5,1.15); P=[(x+math.cos(a)*L*t*math.cos(b*(1-.6*t)),y+math.sin(a)*L*t*math.cos(b*(1-.6*t)),z+.17*s+L*t*math.sin(b)*(1.35-.6*t)) for t in [k/6 for k in range(7)]]
            strip('lf',[Vector(p) for p in P],Vector((-math.sin(a),math.cos(a),0)),lambda t:.075*s*math.sin(math.pi*min(1,t*.95+.03))**.8+.002,green,0,nw=2)
    def vase(x,y,z,s,m,k):
        pr=[[(0,0),(.05,0),(.10,.09),(.085,.19),(.035,.26),(.045,.31)],[(0,0),(.06,0),(.075,.12),(.07,.22),(.075,.24)],[(0,0),(.045,0),(.12,.06),(.125,.12),(.06,.18),(.07,.20)],[(0,0),(.04,0),(.055,.15),(.03,.30),(.042,.36)]][k%4]
        q=smooth_path([(a,0,b) for a,b in pr],22); lathe('v',[(max(0,p.x)*s,p.z*s) for p in q],m,28,(x,y,z))
    def chair(x,y,z,r,m):
        O=bpy.data.objects.new('ch',None); s.collection.objects.link(O); O.location=(x,y,z); O.rotation_euler=(0,0,r)
        L=[box('st',.32,.32,.05,m,(0,0,.38),.02),box('bk',.32,.04,.36,m,(0,.15,.62),.015)]
        for a in (-.13,.13):
            for b in (-.13,.13): L.append(tube('lg',[(a,b,0),(a*.9,b*.9,.37)],.012,brass,6))
        for o in L: o.parent=O
    def shelf(x,y,z,w,h,n,m,fill):
        for i in range(n+1): box('sh',w,.26,.025,m,(x,y,z+i*h/n),.004)
        for q in (-w/2,w/2): box('ss',.025,.26,h+.025,m,(x+q,y,z+h/2),.004)
        for i in range(n): fill(x,y,z+i*h/n+.013,w,h/n)
    def books(x,y,z,w,h):
        q=x-w/2+.03
        while q<x+w/2-.06:
            t=random.uniform(.022,.05); hh=random.uniform(.55,.85)*h
            if random.random()<.10: q+=random.uniform(.05,.14); continue
            box('bo',t,.17,hh,random.choice((wine,cream,blue,teal,clay,white,wood2,dark)),(q+t/2,y-.02,z+hh/2),.003); q+=t+.003
    def pots(x,y,z,w,h):
        n=int(w/.2)
        for i in range(n): vase(x-w/2+.12+i*(w-.2)/max(1,n-1),y+random.uniform(-.04,.04),z,min(1,h/.38)*random.uniform(.75,1),random.choice((clay,cream,white,teal)),random.randrange(4))
    def parcels(x,y,z,w,h):
        q=x-w/2+.03
        while q<x+w/2-.15:
            t=random.uniform(.14,.28); hh=random.uniform(.45,.85)*h; box('pr',t,.2,hh,wood2,(q+t/2,y,z+hh/2),.004); box('tp',.03,.203,hh+.002,cream,(q+t/2,y,z+hh/2),0); q+=t+.02
    def pic(x,z,w,h,m,back): box('fr',w+.05,.03,h+.05,brass,(x,back-.02,z),.004); box('pc',w,.034,h,m,(x,back-.022,z),0)
    def win(x,z,w,h,back):
        box('wf',w+.07,.05,h+.07,white,(x,back-.01,z),.006); box('wg',w,.056,h,M('ng',(.012,.022,.06),.08),(x,back-.012,z),0); box('m1',.022,.07,h,white,(x,back-.015,z),0); box('m2',w,.07,.022,white,(x,back-.015,z),0)
    for f in range(4):
        for c in range(2):
            i=(3-f)*2+c; x0=(-1 if c==0 else 1)*(RW+TW)/2; z0=f*(RH+FT)+FT; B=RD/2
            wm=M('wall%d'%i,walls[i],.9); box('wall',RW,.02,RH,wm,(x0,B-.01,z0+RH/2),0)
            for q in (-1,1): box('ws',.012,RD,RH,wm,(x0+q*(RW/2-.004),0,z0+RH/2),0)
            box('fl',RW,RD,.02,wood if f!=2 else M('tile%d'%i,(.36,.33,.30),.4),(x0,0,z0+.01),0); box('ce',RW,RD,.01,white,(x0,0,z0+RH-.005),0)
            box('sk',RW,.03,.08,white,(x0,B-.03,z0+.06),.004)
            z=z0+.02; G['rooms'].append((x0,z0)); T=z0+RH
            if i==0: # toplantı
                lathe('tb',[(0,.52),(.52,.52),(.53,.54),(.52,.56),(0,.56)],wood2,64,(x0,-.05,z)); lathe('lg',[(0,0),(.22,0),(.05,.05),(.04,.52)],brass,32,(x0,-.05,z))
                for a in (.3,2.4,4.3,5.5): chair(x0+.72*math.cos(a),-.05+.62*math.sin(a),z,a-math.pi/2,wine)
                pend(x0,-.05,T,.48,i,.24); win(x0-1.0,z+1.05,.55,.8,B); pic(x0+.95,z+1.1,.7,.5,teal,B); plant(x0+1.35,.7,z,1.2); vase(x0+.05,-.05,z+.56,.6,cream,2)
                box('lp',.24,.17,.012,steel,(x0-.25,-.12,z+.57),.003)
            if i==1: # siparişler
                box('dk',1.25,.55,.045,wood2,(x0-.55,.25,z+.60),.01); [tube('l',[(x0-.55+a,.25+b,z),(x0-.55+a,.25+b,z+.58)],.016,brass,8) for a in (-.58,.58) for b in (-.22,.22)]
                box('mon',.56,.02,.34,black,(x0-.6,.38,z+.90),.008); box('scr',.52,.004,.30,screen,(x0-.6,.366,z+.90),0); box('mst',.05,.03,.12,steel,(x0-.6,.40,z+.68),0); chair(x0-.55,-.28,z,math.pi,cream)
                shelf(x0+.85,B-.2,z+.02,1.15,1.35,3,wood,parcels); box('p1',.36,.3,.26,wood2,(x0+.55,-.45,z+.13),.006); box('p2',.26,.24,.2,wood2,(x0+.57,-.43,z+.36),.006); box('p1t',.05,.304,.264,cream,(x0+.55,-.45,z+.13),0)
                pend(x0-.55,.05,T,.42,i,.17,dark); pic(x0-1.25,z+1.2,.34,.46,wine,B); lamp((x0+.8,-.4,T-.15),13,room=i)
            if i==2: # atölye
                box('tb',1.7,.62,.06,wood2,(x0-.3,-.05,z+.58),.01); [box('l',.07,.07,.56,wood,(x0-.3+a,-.05+b,z+.28),.006) for a in (-.76,.76) for b in (-.23,.23)]
                for k,(a,b,sc) in enumerate(((-.7,.0,1.25),(-.35,-.12,.85),(.0,.06,1.35),(.33,-.10,1),(-.95,-.15,.7))): vase(x0-.3+a+.15,-.05+b,z+.61,sc,(clay,cream,clay,teal,white)[k],k)
                shelf(x0+1.05,B-.2,z+.55,.95,1.05,3,wood,pots); shelf(x0-.65,B-.2,z+1.05,1.5,.32,1,wood,pots)
                lathe('wh',[(0,.34),(.26,.34),(.27,.37),(.26,.39),(0,.39)],steel,48,(x0+1.02,-.35,z)); lathe('wb',[(0,0),(.2,0),(.16,.33),(0,.33)],dark,32,(x0+1.02,-.35,z)); vase(x0+1.02,-.35,z+.39,.9,clay,2)
                pend(x0-.75,-.05,T,.36,i,.17); pend(x0+.2,-.05,T,.36,i,.17)
            if i==3: # fırın
                lathe('kl',[(0,.12),(.44,.12),(.45,.14),(.45,.92),(.44,.95),(0,.95)],steel,64,(x0-.75,.25,z)); [lathe('bd',[(.452,q),(.462,q+.01),(.462,q+.05),(.452,q+.06)],dark,64,(x0-.75,.25,z)) for q in (.25,.52,.80)]
                box('ld',.05,.05,.05,brass,(x0-.75,-.22,z+.9),.01); g=em('kor',(1,.22,.04),22); lathe('gz',[(0,0),(.055,0)],g,20,(x0-.75,-.206,z+.55)).rotation_euler=(math.pi/2,0,0); lamp((x0-.75,-.42,z+.55),7,(1,.30,.08),.05,i)
                shelf(x0+.75,B-.22,z+.1,1.35,1.45,4,steel,pots); pend(x0+.35,-.15,T,.34,i,.17,clay); box('bag',.3,.24,.36,cream,(x0+.05,-.35,z+.18),.05); box('bag',.3,.24,.32,cream,(x0+1.25,-.45,z+.16),.05); pic(x0-1.2,z+1.35,.4,.3,cream,B)
            if i==4: # mutfak
                box('ct',2.0,.5,.66,teal,(x0-.45,B-.29,z+.33),.01); box('ctt',2.06,.54,.04,white,(x0-.45,B-.29,z+.68),.006); [box('dl',.012,.51,.56,dark,(x0-.45+a,B-.292,z+.33),0) for a in (-.5,0,.5)]; [box('kn',.12,.02,.015,brass,(x0-.70+a,B-.55,z+.56),.003) for a in (-.5,0,.5,1.0)]
                shelf(x0-.75,B-.15,z+1.10,1.3,.34,1,wood,pots); box('fr',.55,.5,1.38,cream,(x0+1.15,B-.29,z+.69),.05); tube('fh',[(x0+.93,B-.56,z+.75),(x0+.93,B-.56,z+1.15)],.012,brass,8)
                box('is',1.1,.42,.05,wood2,(x0-.1,-.45,z+.62),.01); [tube('l',[(x0-.1+a,-.45+b,z),(x0-.1+a,-.45+b,z+.6)],.018,wood,8) for a in (-.48,.48) for b in (-.15,.15)]
                lathe('bw',[(0,.0),(.07,.0),(.17,.09),(.16,.09),(.06,.02),(0,.02)],cream,36,(x0-.2,-.45,z+.645)); [lathe('or',[(.0004,-.045)]+[(.045*math.sin(math.pi*j/8),-.045*math.cos(math.pi*j/8)) for j in range(1,8)]+[(.0004,.045)],M('lim',(.75,.42,.03),.4),16,(x0-.2+a,-.45+b,z+.735)) for a,b in ((-.05,.0),(.05,.02),(0,-.04),(.0,.06))]
                pend(x0-.4,-.4,T,.36,i,.15,dark); pend(x0+.2,-.4,T,.36,i,.15,dark); lamp((x0-.75,B-.45,z+1.02),7,room=i)
            if i==5: # salon
                box('rg',1.7,1.0,.015,cream,(x0-.2,-.25,z+.008),.004); box('s1',1.5,.55,.24,wine,(x0-.3,.55,z+.26),.07); box('s2',1.5,.18,.52,wine,(x0-.3,.80,z+.44),.07); [box('s3',.18,.58,.40,wine,(x0-.3+a,.55,z+.28),.07) for a in (-.76,.76)]; [box('ps',.32,.12,.30,(cream,teal)[k],(x0-.3+a,.62,z+.52),.06) for k,a in enumerate((-.48,.46))]
                lathe('st',[(0,.28),(.30,.28),(.31,.30),(.30,.32),(0,.32)],wood2,48,(x0-.25,-.25,z)); [tube('l',[(x0-.25+.2*math.cos(a),-.25+.2*math.sin(a),z+.28),(x0-.25+.27*math.cos(a),-.25+.27*math.sin(a),z)],.013,brass,6) for a in (.5,2.6,4.7)]; box('bk',.2,.15,.03,blue,(x0-.3,-.25,z+.335),.003)
                tube('fl',[(x0+1.1,.55,z),(x0+1.1,.55,z+1.0)],.012,brass,8); lathe('fb',[(0,0),(.14,0),(.14,.02),(0,.03)],brass,32,(x0+1.1,.55,z)); lathe('fs',[(.13,1.24),(.22,.96)],em('abaj%d'%i,(1,.60,.30),3.2),40,(x0+1.1,.55,z)); lamp((x0+1.1,.45,z+1.08),20,room=i,r=.12); lamp((x0-.2,-.5,T-.2),13,room=i,r=.25)
                pic(x0-.65,z+1.18,.46,.56,clay,B); pic(x0-.02,z+1.18,.56,.56,blue,B); plant(x0-1.35,.65,z,1.35)
            if i==6: # spor
                m=box('mt',.55,1.35,.02,teal,(x0-.45,-.1,z+.01),.005); lathe('bl',[(.0004,-.27)]+[(.27*math.sin(math.pi*j/20),-.27*math.cos(math.pi*j/20)) for j in range(1,20)]+[(.0004,.27)],M('top',(.36,.10,.12),.45),48,(x0+.6,.25,z+.27))
                box('mr',.75,.02,1.4,M('ayna',(.8,.82,.85),.03,1.0),(x0-.75,B-.04,z+.82),.004); box('mrf',.80,.015,1.45,brass,(x0-.75,B-.028,z+.82),.004)
                shelf(x0+1.05,B-.2,z+.02,.85,.62,2,wood,lambda x,y,q,w,h:[(lathe('dm',[(0,-.05),(.05,-.05),(.05,.05),(0,.05)],dark,20,(x+a+b,y,q+.05)).__setattr__('rotation_euler',(0,math.pi/2,0))) for a in (-.25,.12) for b in (-.07,.07)]); plant(x0+1.05,B-.2,z+.66,.8)
                pend(x0-.1,-.1,T,.30,i,.17); win(x0+.35,z+1.12,.5,.7,B); lamp((x0+.8,-.4,T-.2),9,room=i,r=.2)
            if i==7: # kitaplık
                shelf(x0-.55,B-.17,z+.02,2.0,1.65,5,wood,books); box('a1',.62,.55,.22,blue,(x0+.75,.25,z+.26),.07); box('a2',.62,.16,.62,blue,(x0+.75,.50,z+.50),.07); [box('a3',.13,.55,.40,blue,(x0+.75+a,.25,z+.30),.05) for a in (-.33,.33)]
                tube('fl',[(x0+1.32,.45,z),(x0+1.32,.45,z+1.12),(x0+1.22,.30,z+1.22),(x0+1.05,.18,z+1.18)],.012,brass,8); lathe('fs',[(.03,.05),(.13,-.08),(.12,-.08),(.02,.035)],brass,32,(x0+1.05,.18,z+1.15)); lathe('bb',[(.0004,-.09),(.05,-.06),(.0004,-.03)],em('o%d'%i,(1,.62,.30),16),16,(x0+1.05,.18,z+1.16)); lamp((x0+1.0,.10,z+1.0),20,room=i,r=.06)
                lathe('rg',[(0,.0),(.55,.0),(.55,.014),(0,.014)],wine,64,(x0+.45,-.35,z)); lathe('sf',[(0,.36),(.17,.36),(.17,.38),(0,.38)],wood2,32,(x0+.2,-.1,z)); tube('sl',[(x0+.2,-.1,z),(x0+.2,-.1,z+.36)],.012,brass,8); vase(x0+.2,-.1,z+.38,.45,white,1); lamp((x0-.55,-.35,T-.2),14,room=i,r=.2)
    # çatı katı: saksılar, ip ışık
    for x in (-2.9,-2.3,2.6): plant(x,-.4,zt,1.3)
    box('hut',1.5,1.1,.75,ext,(1.1,.35,zt+.37),.015); box('hr',1.6,1.2,.06,brass,(1.1,.35,zt+.77),.01)
    tube('mast',[(-.6,.2,zt),(-.6,.2,zt+1.35)],.014,brass,8)
    lathe('tepe',[(.0004,-.05)]+[(.05*math.sin(math.pi*j/10),-.05*math.cos(math.pi*j/10)) for j in range(1,10)]+[(.0004,.05)],em('tepe',(1,.62,.28),30),20,(-.6,.2,zt+1.38)); lamp((-.6,-.1,zt+1.3),5,room=8)
    area((-7,-8,11),(0,0,4),5,420,(.45,.62,1)); area((8,-3,9),(0,0,4),3,330,(.80,.80,1))
    c=cam((-3.1,-23.5,5.9),(0,0,tot/2+.50),80); G['cam']=c
    G['tot']=tot; return s,G
def on(G,rooms):
    for o,pw,r in G['lights']: o.data.energy=pw*(1.9 if r==0 else 1.15) if r in rooms else 0
    for m,st in G['ems']:
        e=[n for n in m.node_tree.nodes if n.type=='EMISSION'][0]; e.inputs[1].default_value=st if rooms else .02
if __name__=='__main__':
    w,h=[int(x) for x in sys.argv[1].split('x')]; s,G=build(w,h,int(sys.argv[2])); P=sys.argv[3]
    from bpy_extras.object_utils import world_to_camera_view as W2
    import json
    bpy.context.view_layer.update(); R=[]
    for x0,z0 in G['rooms']: R.append([(round(q.x,4),round(1-q.y,4)) for q in [W2(s,G['cam'],Vector(p)) for p in ((x0-RW/2,-RD/2,z0+RH),(x0+RW/2,-RD/2,z0+RH),(x0+RW/2,-RD/2,z0),(x0-RW/2,-RD/2,z0))]])
    json.dump(R,open(P+'oda.json','w'))
    on(G,range(9)); render(P+'acik.png'); on(G,[]); render(P+'kapali.png')
