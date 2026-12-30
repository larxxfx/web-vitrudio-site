"""Boya masası: kase, fırça, tarak, folyo, bir tutam saç. python arac.py <px> <örnek> <çıktı>  (1 birim = 10 cm)"""
import sys,os; sys.path[:0]=['/root/oda','/root/yeni/kuafor']
from lib import *; import sac, numpy as np, time
from mathutils import noise
def folyo(en,boy,sd,mat):
    bm=bmesh.new(); nx,ny=int(en*60),int(boy*60); V=[]
    for i in range(nx+1):
        r=[]
        for j in range(ny+1):
            x,y=(i/nx-.5)*en,(j/ny-.5)*boy; p=Vector((x*2.1+sd,y*2.1,sd)); k=noise.voronoi(Vector((x*3.2+sd,y*3.2,sd)))[0]; z=.022*noise.noise(p)+.03*(k[1]-k[0])*.5+.006*noise.noise(p*7)
            kat=min(1,(boy/2-abs(y))/.22); z=z*1+(.02 if kat<1 else 0)+max(0,(abs(x)/(en/2))-.9)*.25
            r.append(bm.verts.new((x,y,max(.002,z+.012))))
        V.append(r)
    for i in range(nx):
        for j in range(ny): bm.faces.new((V[i][j],V[i+1][j],V[i+1][j+1],V[i][j+1]))
    return bmob(bm,mat)
def kase(boya_='#c9753f',D_=None):
    SI=mal('#e9ecee',.32,kat=.25); S=D_ or SI
    donel(S,0,0,0,pr([(0,.02),(.38,.02),(.42,0),(.45,.02),(.56,.22),(.66,.50),(.69,.52),(.70,.505),(.705,.53),(.685,.55),(.64,.53),(.53,.24),(.42,.07),(0,.06)]),seg=128)
    # krem boya: kaşıkla karıştırılmış yüzey
    bm=bmesh.new(); N=160; R=46; C=bm.verts.new((0,0,.31)); once=None
    for i in range(1,R+1):
        q=i/R; row=[]
        for j in range(N):
            a=2*math.pi*j/N; rr=q*.598; sp=math.sin(3*a-q*11)*.018*math.sin(math.pi*min(1,q*1.05)); n=.02*noise.noise(Vector((rr*4*math.cos(a),rr*4*math.sin(a),2)))+.02*noise.noise(Vector((rr*11*math.cos(a+q*2),rr*11*math.sin(a+q*2),5)))
            row.append(bm.verts.new((rr*math.cos(a),rr*math.sin(a),.31+sp*1.3+n*(1-q**6)+.035*q**8)))
        for j in range(N):
            if once: bm.faces.new((once[j],row[j],row[(j+1)%N],once[(j+1)%N]))
            else: bm.faces.new((C,row[j],row[(j+1)%N]))
        once=row
    bmob(bm,mal(boya_,.24,sss=.35,kat=.35))
def firca(renk='#17191b',ucrenk='#b86834'):
    """sap x ekseninde, kıl ucu +x"""
    S=mal(renk,.34,kat=.2); cu=bm=bmesh.new(); prof=[(-2.05,.035,.03),(-2.0,.05,.04),(-1.5,.052,.045),(-.6,.075,.05),(-.35,.10,.052),(-.2,.24,.058),(-.05,.275,.062),(.12,.278,.062),(.14,.272,.058)]
    prof=[(x,w,h) for x,w,h in prof]; K_=40; P=None
    for x,w,h in prof:
        r=[bm.verts.new((x,w*math.copysign(abs(math.cos(t))**.55,math.cos(t)),h*math.copysign(abs(math.sin(t))**.55,math.sin(t)))) for t in [2*math.pi*k/K_ for k in range(K_)]]
        if P: [bm.faces.new((P[k],r[k],r[(k+1)%K_],P[(k+1)%K_])) for k in range(K_)]
        else: bm.faces.new(r[::-1])
        P=r
    bm.faces.new(P); bmob(bm,S,sub=2)
    g=np.random.default_rng(4); n=5200; M=10; t=np.linspace(0,1,M); y=g.uniform(-.262,.262,n); z=g.uniform(-.046,.046,n); L=.50+.02*g.standard_normal(n)-(y+.262)*.16
    Q=np.empty((n,M,3)); Q[:,:,0]=.1+t[None]*L[:,None]; Q[:,:,1]=y[:,None]*(1+.10*t[None]**2)+.012*g.standard_normal((n,1))*t; Q[:,:,2]=z[:,None]*(1-.35*t[None])+.01*g.standard_normal((n,1))*t-.05*t[None]**2
    m=mal('#1d1f21',.45); sac.nesne(Q,m,.0042,.7)
    # uçtaki boya
    bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=6,radius=1)
    for v in bm.verts:
        c=v.co.copy(); q=1+.16*noise.noise(c*2.2)+.07*noise.noise(c*6); v.co=Vector((.53+c.x*.13*q,c.y*.285*q,-.045+c.z*.075*q))
    bmob(bm,mal(ucrenk,.24,sss=.35,kat=.35))
def tarak(renk='#202224'):
    T=mal(renk,.3,kat=.3); L=1.35; n=58
    kutu(T,0,.10,0,L,.12,.05,.02)
    for i in range(n):
        x=-L/2+.03+i*(L-.06)/(n-1); bm=bmesh.new(); a=.0065; v=[bm.verts.new(c) for c in((x-a,.05,.012),(x+a,.05,.012),(x+a,.05,.04),(x-a,.05,.04),(x-a*.5,-.20,.018),(x+a*.5,-.20,.018),(x+a*.5,-.20,.03),(x-a*.5,-.20,.03))]
        for f in((0,1,2,3),(7,6,5,4),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)): bm.faces.new([v[q] for q in f])
        bmob(bm,T,yum=False)
    donel(mal('#c9cdd0',.18,1),L/2-.01,.10,.025,pr([(0,0),(.024,.0),(.022,.3),(.012,1.05),(.004,1.12),(0,1.13)]),(0,math.pi/2,0),24)
def koy(fn,x,y,z,rz,rx=0,ry=0,ol=1):
    kol=bpy.context.scene.collection; o0=set(kol.objects); fn(); k=bpy.data.objects.new('g',None); kol.objects.link(k)
    for o in list(kol.objects):
        if o not in o0 and o is not k and o.parent is None: o.parent=k
    k.location=(x,y,z); k.rotation_euler=(math.radians(rx),math.radians(ry),math.radians(rz)); k.scale=(ol,)*3; return k
def tut(renk,boy=3.6,bukle=26):
    P,_=sac.tutam(boy=boy,bukle=bukle,alt=8,tel=34,kok=.20,derin=.05,acil=1.7,dalga=.09,lam=2.6,seed=8,daral=0,kacak=.02,uc=.12)
    # yere yatır: -z -> +x, derinlik -> yükseklik
    Q=np.stack([-P[:,:,2],P[:,:,0],P[:,:,1]*.42],-1); Q[:,:,2]=np.maximum(Q[:,:,2]+.10,.045+.02*np.random.default_rng(2).random(Q.shape[0])[:,None]); return sac.nesne(Q,sac.boya(renk,puruz=.17,radyal=.3),.0019)
if __name__=='__main__':
    px,orn,cik=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]; s=ac(); hdri('studio',.5,60)
    kutu(mal('#b7c3d3',.55,kabart=.03,olcek=8),0,0,-.1,60,60,.1,0)
    FO=mal('#eceef0',.27,1,kabart=.03,olcek=30)
    koy(lambda:folyo(1.35,3.7,1.3,FO),1.55,.25,0,-74); koy(lambda:folyo(1.35,3.7,4.7,FO),1.9,1.35,.0,-66)
    koy(lambda:tut('#a8481a'),-.05,.02,.02,16)
    koy(lambda:kase(),-1.42,.72,0,0); k=koy(lambda:firca(),-1.72,.62,.50,0); k.rotation_euler=(math.radians(8),math.radians(16),math.radians(152)); k.location=(-.92,.39,.62)
    koy(lambda:tarak(),.35,-1.25,0,-9)
    k=isik('AREA',2.2,4.6,6.5,170,'#ffffff',9,5,hedef=(1.6,.6,0))
    isik('AREA',-4.5,3.5,5.5,900,'#fff5ea',1.4,3.4,hedef=(0,0,0)); isik('AREA',5,2,4,160,'#e8f1ff',4,4,hedef=(0,0,0))
    c=bpy.data.cameras.new('k'); o=bpy.data.objects.new('k',c); s.collection.objects.link(o); s.camera=o; o.location=(-.1,-6.2,8.2); o.rotation_euler=(Vector((-.1,.10,0))-o.location).to_track_quat('-Z','Y').to_euler(); c.lens=77; c.dof.use_dof=True; c.dof.focus_distance=(o.location-Vector((0,0,.3))).length; c.dof.aperture_fstop=.35
    r=s.render; r.resolution_x=px; r.resolution_y=round(px*.72); r.filepath=cik; r.image_settings.file_format='PNG'; q=s.cycles; q.samples=orn; q.use_adaptive_sampling=True; q.adaptive_threshold=.02; q.use_denoising=True; q.denoiser='OPENIMAGEDENOISE'; q.max_bounces=12; q.sample_clamp_indirect=6; q.caustics_reflective=False
    s.view_settings.view_transform='AgX'; s.view_settings.look='AgX - Medium High Contrast'; t=time.time(); bpy.ops.render.render(write_still=True); print('SURE',round(time.time()-t))
