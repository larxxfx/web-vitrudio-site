import sys; sys.path.insert(0,'.')
from lib import *
def kur(dik=False):
    sc=yeni(); kd=kadife(); al=altin(); mr=mermer()
    kumas('perde3' if 0 else 'perde',kd,loc=(0,2.6,-.4),scale=(1.8,1.2,1.15))
    kumas('yer',kd,loc=(0,-1.2 if dik else .2,-.02),rot=(0,0,.5),scale=(1.9,1.9,2.4))
    X=1.55
    silindir(1.75,.62,mr,(X,0,.12),pah=.05); silindir(1.79,.07,al,(X,0,.10),pah=.02)
    # altın dikdörtgen + sarmal
    a=1.72; w=a*PHI; ox,oz=X-w/2+.12,1.42; Y=0
    r=.014
    def P(x,z): return (ox+x,Y,oz+z)
    tup([P(0,0),P(w,0),P(w,a),P(0,a)],r,al,True)
    # iç bölmeler ve çeyrek yaylar
    x0,z0,W,H=0,0,w,a; pts=[]; yon=0
    R=[]
    for k in range(9):
        if yon==0: s=H; c=(x0+s,z0); ang=(math.pi,math.pi/2); R.append(((x0+s,z0),(x0+s,z0+H))); x0+=s; W-=s
        elif yon==1: s=W; c=(x0,z0+H-s); ang=(math.pi/2,0); R.append(((x0,z0+H-s),(x0+W,z0+H-s))); H-=s
        elif yon==2: s=H; c=(x0+W-s,z0+H); ang=(0,-math.pi/2); R.append(((x0+W-s,z0),(x0+W-s,z0+H))); W-=s
        else: s=W; c=(x0+W,z0+s); ang=(-math.pi/2,-math.pi); R.append(((x0,z0+s),(x0+W,z0+s))); z0+=s; H-=s
        for t in np.linspace(*ang,48)[(1 if k else 0):]: pts.append(P(c[0]+s*math.cos(t),c[1]+s*math.sin(t)))
        yon=(yon+1)%4
    for p,q in R[:7]: tup([P(*p),P(*q)],r*.8,al)
    n=len(pts); tup(pts,.036,al,rs=np.linspace(1,.28,n),res=8)
    # karmaşa: düzensiz teller sarmalın başına akar
    rng=np.random.default_rng(4); T=np.linspace(0,1,170); s0=np.array(pts[0])
    for i in range(46):
        uz=i<20
        st=s0+np.array([-rng.uniform(4.5,7.5) if uz else -rng.uniform(1.2,3.6),rng.uniform(-.9,.9),rng.uniform(-.1,2.6) if uz else rng.uniform(-.5,2.1)])
        amp=rng.uniform(.10,.34) if uz else rng.uniform(.18,.5); C=[]
        fr=rng.uniform(1.2,4.2,(3,3))*(1.7 if uz else 1.2); ph=rng.uniform(0,6.28,(3,3)); am=rng.uniform(.3,1,(3,3))
        for t in T:
            e=t**1.15; base=st*(1-e)+s0*e
            base[2]-= (.30 if uz else .16)*math.sin(t*math.pi)*(t**2)
            nz=np.array([sum(am[d,j]*math.sin(fr[d,j]*t*3+ph[d,j]) for j in range(3)) for d in range(3)])*amp*(1-t)**.85*np.array([.7,.8,1.15])
            C.append(base+nz)
        tup(C,rng.choice([.0035,.005,.0075]),al,res=2)
    silindir(.026,.72,al,(ox+a,0,.72),pah=.005,n=32); silindir(.16,.035,al,(ox+a,0,.735),pah=.012,n=64)
    L={'sol':isik((-6.2,.2,5.2),(X-.6,1.2,1.4),900,(.8,2.4)),
       'orta':isik((X-1.2,-3.0,7.4),(X-.3,.3,1.0),620,(2.2,.8)),
       'sag':isik((7.4,.5,4.2),(X-.5,1.2,1.3),900,(.8,3.0)),
       'arka':isik((X+.6,1.7,6.4),(X-.2,.4,.6),330,(3,.5),(1,.72,.5))}
    if dik: kamera((X-.42,-11.5,2.6),(X-.42,0,1.55),54,f=2.8,odak=(X,-.1,2),kay=(0,-.22))
    else: kamera((0.0,-10.6,2.75),(0,0,1.75),44,f=2.8,odak=(X,-.1,2),kay=(0,-.085))
    return sc,L
if __name__=='__main__':
    import argparse; p=argparse.ArgumentParser(); p.add_argument('--w',type=int,default=640); p.add_argument('--h',type=int,default=400); p.add_argument('--s',type=int,default=48); p.add_argument('--dik',action='store_true'); p.add_argument('--isik',default=''); p.add_argument('--o',default='r/hero'); a=p.parse_args()
    sc,L=kur(a.dik)
    if a.isik:
        for k in a.isik.split(','):
            for n,o in L.items(): o.hide_render=(n!=k)
            sc.world.node_tree.nodes['Background'].inputs[1].default_value=.25 if k=='orta' else 0
            cek(f'{a.o}-{k}.png',a.w,a.h,a.s)
    else: cek(a.o+'.png',a.w,a.h,a.s)
