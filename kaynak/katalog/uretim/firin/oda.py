# Dört Buçuk dükkânı: gece mavisi duvar, köz yanan taş fırın, dev somun, ekmek arabası, un çuvalı
def firin():
    sys.path.insert(0,'/root/yeni/firin'); import film as F, numpy as np
    lib.CZ=1.9; hdri('interior',.28,60)
    LA=mal('#2a3767',.8,kabart=.1,olcek=70,oyna=.05); KR=mal('#f3ecdc',.85); AH=dugum('#c08a50','#8a5a2e','ahsap',2.4,.45,.2); KO=dugum('#8a5a34','#53331c','ahsap',2.6,.45,.2); SV=mal('#ece4d3',.92,kabart=.35,olcek=14,oyna=.05); SI=mal('#22262c',.45); SA=mal('#f2c14b',.5,kat=.2)
    oda(LA,dugum('#f0e7d2','#27387f','dama',1/.245,.35,.3),tavan=KR,pervaz=SA); site('' if os.environ.get('BOS') else 'firin',cer=SA)
    S=F.Somun(420,1024); S.sekil(F.HAL['pis'],2.57,1,1,.75,1.0,1.0,0); S.dokula(.68,1.0); som=S.ob
    def ekmek(x,y,z,o,a,e=0):
        q=som.copy(); q.parent=None; bpy.context.scene.collection.objects.link(q); q.location=(x,y,z); q.scale=(o,)*3; q.rotation_euler=(e,0,a); return q
    # taş fırın: film sahnesinin fırını, dışı sıvalı, ayaklı, bacalı
    def ocak():
        F.firin(); F.kozler(); Y=F.AY
        for o in [o for o in bpy.context.scene.collection.objects if o.type=='LIGHT']: pass
        for s in(-1,1): kutu(SV,s*4.85,Y+6.6,-.5,.6,13.4,10.4,.12)
        kutu(SV,0,Y+6.6,9.45,10.3,13.4,.6,.15); kutu(SV,0,Y+7.0,10,5.2,5.6,1.3,.4); kutu(SV,0,Y+7.4,11.2,3.0,3.0,14,.15)
        kutu(AH,0,Y-.1,-1.1,10.6,2.2,.62,.08); kutu(SV,0,Y+6.7,-9.0,10.2,13.0,8.0,.12)
        kutu(SI,0,Y+.12,-8.0,6.6,.1,5.4,.05); q=random.Random(4)
        for i in range(6):
            for j in range(4): sil(KO,-2.6+i*1.04+q.uniform(-.06,.06),Y+.1,-7.3+j*1.08+q.uniform(-.05,.05),.5,1.3,.05,(pi/2,0,q.uniform(0,3)),24); sil(AH,-2.6+i*1.04,Y-.0,-7.3+j*1.08,.42,1.36,.03,(pi/2,0,0),24)
        isik('AREA',-1.6,Y+7.5,3.0,1900,'#ff9a4a',4,4,(0,Y+4,0)); isik('AREA',0,Y+4.4,3.6,1200,'#ff8a3c',3,3,(0,Y+3,0))
    k=grup(ocak,(-1.86,.10,.094,.88),(-.60,.42,.078,.76),9)
    # dev somun kürekte
    def dev(): ekmek(0,0,.07,.30,.35); sil(AH,0,0,0,.52,.05,.015)
    grup(dev,(-.55,.58,1.0),(-.42,.42,.74),0)
    def kese(): F.kese()
    grup(kese,(.42,.86,.20),(.22,.52,.15),-8)
    # ekmek arabası
    def araba():
        for sx in(-1,1):
            for sy in(-1,1): kutu(AH,sx*.40,sy*.21,.10,.045,.045,1.62,.006); sil(SI,sx*.40,sy*.21+.015,.05,.05,.03,.006,(pi/2,0,0)); 
        for i,z in enumerate((.30,.72,1.14,1.56)):
            kutu(AH,0,0,z,.84,.46,.024,.004); kutu(AH,0,-.215,z+.02,.80,.018,.05,.004)
            for j in range(3): ekmek(-.26+j*.26,-.02+.02*(j%2),z+.024,.088 if i%2 else .092,.3+j*1.9+i*.8)
    grup(araba,(2.0,1.2,.94),(.66,1.35,.88),-12)
    # un çuvalı
    def cuval():
        from mathutils import noise
        CU=mal('#e9dfc8',.95,kabart=.5,olcek=150,oyna=.05); n=120; bm=bmesh.new(); RR=[]
        for r,z in pr([(.02,0),(.2,.0),(.27,.05),(.3,.18),(.285,.36),(.26,.47),(.255,.53)],8)+[(.275,.565),(.31,.56),(.33,.525),(.325,.485)]:
            RR.append([bm.verts.new((r*(1+.05*noise.noise(Vector((cos(t)*1.5,sin(t)*1.5,z*4)))+.018*sin(t*17+z*9)*(1 if z>.3 else z*3))*cos(t),r*(1+.05*noise.noise(Vector((cos(t)*1.5,sin(t)*1.5,z*4)))+.018*sin(t*17+z*9)*(1 if z>.3 else z*3))*sin(t),z+.02*noise.noise(Vector((cos(t)*2,sin(t)*2,z*2+5))))) for t in [2*pi*i/n for i in range(n)]])
        for a_,b_ in zip(RR,RR[1:]):
            for i in range(n): bm.faces.new((a_[i],a_[(i+1)%n],b_[(i+1)%n],b_[i]))
        bmesh.ops.recalc_face_normals(bm,faces=bm.faces); o=bmob(bm,CU); m=o.modifiers.new('k','SOLIDIFY'); m.thickness=.008
        UN=mal('#faf6ec',.98,kabart=.25,olcek=9,sss=.1); yumak(UN,0,0,.485,.25,1,1,.40,.10,seed=3)
        q=kutu(KO,.06,-.06,.56,.12,.2,.018,.008,rd(20),rd(-22)); boru(KO,[(.03,.03,.61),(-.03,.22,.74)],.016)
        for a in(-1,1): kutu(mal('#27387f',.9),a*.0,-.291,.14+.0,.0001,.0001,.0001,0)
    grup(cuval,(1.10,.62,.92),(.70,.5,.74),0)
    som.hide_render=True; som.location=(0,60,0)
    anahtar(255,'#ffeeda'); return .32
