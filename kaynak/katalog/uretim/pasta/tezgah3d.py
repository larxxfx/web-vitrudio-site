"""Bugün tezgâhta: altı küçük ürün yan yana. python tezgah3d.py <genislik px> <örnek> <cikis>"""
import os,sys,time; sys.path.insert(0,'/root/yeni/pasta')
from pasta3d import *
import pasta3d
from mathutils import noise
import sahne3d
def hamur(h1,h2,p=.62,kab=.5,olc=26):
    m=mal(h1,p); nt=m.node_tree; b=nt.nodes['Principled BSDF']; tc=nt.nodes.new('ShaderNodeTexCoord'); n=nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=5; n.inputs['Detail'].default_value=8; n.inputs['Roughness'].default_value=.6; nt.links.new(tc.outputs['Object'],n.inputs[0]); r=nt.nodes.new('ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].position=.33; e[1].position=.68; e[0].color=lin(h2); e[1].color=lin(h1); nt.links.new(n.outputs[0],r.inputs[0]); nt.links.new(r.outputs[0],b.inputs['Base Color'])
    n2=nt.nodes.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value=olc; n2.inputs['Detail'].default_value=7; bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=kab; bp.inputs['Distance'].default_value=.02; nt.links.new(tc.outputs['Object'],n2.inputs[0]); nt.links.new(n2.outputs[0],bp.inputs['Height']); nt.links.new(bp.outputs[0],b.inputs['Normal']); b.inputs['Subsurface Weight'].default_value=.15; b.inputs['Subsurface Radius'].default_value=(.03,.02,.01); return m
def ekler():
    L,r=.52,.25; I,J=260,150; th=np.arange(I)/I*TAU; P=np.zeros((J,I,3)); G=np.zeros((J,I,3))
    for j in range(J):
        s_=j/(J-1); y=-1+2*s_; x=y*(L+r*.95); k=max(0,abs(x)-L)/(r*.95); rr=r*sqrt(max(0,1-k**2.4))
        for i in range(I):
            c,s=cos(th[i]),sin(th[i]); n_=noise.fractal(Vector((x*2.6,c*.9,s*.9)),1,2,4); n3=abs(noise.noise(Vector((x*1.6,c*3.4,s*3.4)))); R=rr*(1+.05*n_-.05*max(0,.10-n3)/.10*(1 if s>-.3 else 0)); z=max(R*s*.86,-r*.50); P[j,i]=(x,R*c,z+r*.5)
            u=R*c; ken=.10*noise.noise(Vector((x*3.1,1.7 if c>0 else 5.2,0)))+.03*sin(x*9); d=(s-(.30+ken*1.2)); ic=min(1,max(0,d)/.22); kx=max(0,1-max(0,abs(x)-L*1.02)/(r*.55)); kk=(.030*sqrt(max(0,1-(1-ic)**2)) if d>0 and kx>0 else -.02)*min(1,kx*3) if kx>0 else -.02; Rg=rr*(1+.02*n_)+kk+.004; G[j,i]=(x,Rg*c,max(Rg*s*.86,-r*.5)+r*.5+kk*.4)
    a=izgara_mesh(P,hamur('#b26c2a','#6f370f'),True); g=izgara_mesh(G,mal('#2a1007',.16,kat=.5,kabart=.06,olcek=6),True); o=[a,g]
    q=random.Random(3); m=[mal(c,.7,oyna=.2) for c in('#8fae3c','#a9bd55','#6d8f2a','#7a4a3a')]
    for i in range(70):
        x,y=q.uniform(-.5,.5),q.gauss(0,.045); bm=bmesh.new(); bmesh.ops.create_cube(bm,size=q.uniform(.012,.034)); [setattr(v,'co',v.co*q.uniform(.6,1.4)) for v in bm.verts]; o.append(bmob(bm,m[min(3,int(q.random()*3.3))],(x,y,r*.86+r*.5+.028-.9*y*y*3),(q.random()*3,q.random()*3,q.random()*3),.002,yum=False))
    return o
def tarthamuru(R,h):
    J,I=120,400; th=np.arange(I)/I*TAU; q=np.random.default_rng(int(R*100)); g=gurultu(q,J,I,5,9,4)*.012; pr_=np.array(pr([(R-.05,0),(R-.012,.008),(R,.03),(R+.012,h*.55),(R+.02,h-.02),(R+.012,h),(R-.045,h-.002),(R-.06,h-.03),(R-.065,h*.5),(R-.07,.05)],14)); t=np.linspace(0,len(pr_)-1,J); r=np.interp(t,range(len(pr_)),pr_[:,0]); z=np.interp(t,range(len(pr_)),pr_[:,1]); F=th[None,:]; Rr=r[:,None]+g; return izgara_mesh(np.stack([Rr*np.cos(F),Rr*np.sin(F),z[:,None]+g*.5*(z[:,None]>.03)],-1),hamur('#c07a30','#81430f',.75,.55,40),True)
def limon():
    tarthamuru(.48,.24); donel(mal('#ffc60a',.09,kat=1,sss=.5),0,0,.0,pr([(.425,.19),(.42,.205),(.40,.213),(.2,.216),(.001,.217)],8),seg=120)
    K=krema('#fff8ea',.5,.5,.05); q=random.Random(2); L=[(0,0,.17)]+[(.21*cos(a),.21*sin(a),.135) for a in[i*TAU/6+.3 for i in range(6)]]
    m=K; nt=m.node_tree; b=nt.nodes['Principled BSDF']; tc=nt.nodes.new('ShaderNodeTexCoord'); sx=nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(tc.outputs['Object'],sx.inputs[0]); n=nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=9; n.inputs['Detail'].default_value=5; nt.links.new(tc.outputs['Object'],n.inputs[0]); ad=nt.nodes.new('ShaderNodeMath'); ad.operation='MULTIPLY_ADD'; ad.inputs[1].default_value=.32; nt.links.new(n.outputs[0],ad.inputs[0]); nt.links.new(sx.outputs[2],ad.inputs[2]); r=nt.nodes.new('ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].position=.31; e[0].color=lin('#fff8ea'); e[1].position=.47; e[1].color=lin('#6e3a14'); x=e.new(.39); x.color=lin('#d79b52'); nt.links.new(ad.outputs[0],r.inputs[0]); nt.links.new(r.outputs[0],b.inputs['Base Color'])
    for x,y,R in L:
        J,I=90,120; th=np.arange(I)/I*TAU; P=np.zeros((J,I,3)); eg=q.uniform(-.05,.05)
        for j in range(J):
            t=j/(J-1); w=(1-t)**.72*(1-.35*max(0,.12-t)/.12); dal=1+.13*np.cos(7*(th+t*2.4)); r=R*w*dal; z=R*2.0*t**.92; P[j]=np.stack([r*np.cos(th)+eg*t*t,r*np.sin(th)+eg*.5*t*t,np.full(I,z)],-1)
        izgara_mesh(P,m,True).location=(x,y,.208)
def ahtart():
    tarthamuru(.48,.24); donel(krema('#ffe9ae',.4),0,0,0,[(.43,.19),(.3,.225),(0,.235)],seg=100); M=meyveler(); q=random.Random(5); z=.235
    for n,r in((1,0),(6,.185),(11,.345)):
        for i in range(n):
            a=i*TAU/n+r; e=rd(q.uniform(2,16)); v=Vector((sin(e)*cos(a),sin(e)*sin(a),cos(e))); kopya(M['a' if q.random()<.6 else 'a2'],(r*cos(a),r*sin(a),z+.055+.02*(r==0)),(v.to_track_quat('Z','Y')@Euler((0,0,q.random()*6)).to_quaternion()).to_euler(),.092*q.uniform(.95,1.06))
    kopya(M['n'],(.05,-.12,z+.16),Euler((rd(20),0,rd(200))),.22); kopya(M['n'],(-.03,-.1,z+.17),Euler((rd(26),0,rd(120))),.18)
def sebastian():
    """yanık cheesecake dilimi"""
    R,h,ac=1.02,.62,rd(38); q=np.random.default_rng(4); a0=-pi/2-.38-ac/2+pi/2*0; 
    # üst + dış yüz, renk köşe boyası
    pr_=np.concatenate([np.stack([np.full(60,R),np.linspace(0,h-.10,60)],1),np.stack([R-.10+.10*np.cos(np.linspace(0,pi/2,24)),h-.10+.10*np.sin(np.linspace(0,pi/2,24))],1),np.stack([np.linspace(R-.10,0,150),h-.055*np.linspace(0,1,150)**1.2],1)]); I=170; f=np.linspace(0,ac,I); g=gurultu(q,len(pr_),I,9,5,5,False); r=pr_[:,0][:,None]+.012*g; z=pr_[:,1][:,None]+.012*g; P=np.stack([r*np.cos(f),r*np.sin(f),z*np.ones(I)],-1)
    yan=np.clip((pr_[:,1]-.12)/.4,0,1)[:,None]; k=np.clip(yan*.9+.28*g,0,1); A,B,C_=(np.array(lin(x)[:3]) for x in('#d79a4a','#7a3b14','#33160a')); C=np.where(k[...,None]<.55,A+(B-A)*(k[...,None]/.55),B+(C_-B)*((k[...,None]-.55)/.45)); km=kesitmal(); 
    o=[izgara_mesh(P,km,renk={'renk':C.reshape(-1,3),'pur':(.38+.2*np.clip(g,0,1)).ravel()})]
    for aa,yn,sd in((0,-1,1),(ac,1,2)):
        nr,nz=420,250; q2=np.random.default_rng(sd); rr=np.linspace(0,R,nr); zz=np.linspace(0,1,nz); g2=gurultu(q2,nz,nr,4,6,3,False); g3=gurultu(q2,nz,nr,60,90,2,False); br=np.interp; top=np.interp(rr,pr_[::-1,0][:174],pr_[::-1,1][:174]); RR,ZN=np.meshgrid(rr,zz); ZZ=ZN*top[None,:]*(1-.0)+0; C=np.ones((nz,nr,3))*np.array(lin('#fbe6b4')[:3])*(1+.05*g2)[...,None]; kb=np.exp(-np.minimum((top[None,:]-ZZ),R-RR+.004)/.030); C=C*(1-kb[...,None])+np.array(lin('#6b3312')[:3])*kb[...,None]; kb2=np.exp(-np.minimum((top[None,:]-ZZ),R-RR)/.10)*.4; C=C*(1-kb2[...,None])+np.array(lin('#e2a851')[:3])*kb2[...,None]
        D=.006*g2+.0022*g3; T=np.array([-sin(aa),cos(aa)])*yn; o.append(izgara_mesh(np.stack([RR*cos(aa)+T[0]*D,RR*sin(aa)+T[1]*D,ZZ],-1),km,renk={'renk':C.reshape(-1,3),'pur':np.full(nz*nr,.42)}))
    k=bpy.data.objects.new('d',None); bpy.context.scene.collection.objects.link(k)
    for x in o: x.parent=k
    k.rotation_euler=(0,0,rd(-40)); k.scale=(.9,.9,.9); k.location=(-.40,.36,.045); return k
def kurabiye():
    q=random.Random(8); hm=hamur('#b87430','#7a4312',.8,.7,34); cm=mal('#2c1209',.28,kabart=.2,olcek=10)
    for n,(x,y,z,ex,ey,s) in enumerate(((0,.04,.02,0,0,1),(.05,-.02,.155,4,-3,2),(-.05,.03,.29,-5,3,3),(.03,.02,.425,3,4,4))):
        R=.40; J,I=130,280; th=np.arange(I)/I*TAU; P=np.zeros((J,I,3)); par=[(q.uniform(0,.31)*1.0,q.random()*TAU,q.uniform(.03,.062)) for _ in range(13)]
        for j in range(J):
            t=j/(J-1)
            if t<.12: r=R*(.86+.14*t/.12); z0=.0+.03*t/.12
            elif t<.32: a=(t-.12)/.2*pi/2; r=R*(1-.06*(1-cos(a))); z0=.03+.075*sin(a)
            else: r=R*.94*(1-(t-.32)/.68); z0=.105+.022*(1-(r/R)**2)
            for i in range(I):
                X,Y=r*cos(th[i]),r*sin(th[i]); d=1+.05*noise.noise(Vector((cos(th[i])*1.6,sin(th[i])*1.6,s*3))); v=abs(noise.noise(Vector((X*4.2+s,Y*4.2,s)))); c=-.022*max(0,.09-v)/.09 if t>.25 else 0; P[j,i]=(X*d,Y*d,z0+(.016*noise.fractal(Vector((X*7,Y*7,s*2)),1,2,4)+c)*(1 if t>.15 else 0))
        k=bpy.data.objects.new('d',None); bpy.context.scene.collection.objects.link(k); o=izgara_mesh(P,hm,True); o.parent=k
        for r,a,w in par:
            bm=bmesh.new(); bmesh.ops.create_cube(bm,size=w*1.7); [setattr(v_,'co',Vector((v_.co.x*q.uniform(.7,1.4),v_.co.y*q.uniform(.7,1.3),v_.co.z*.7))) for v_ in bm.verts]; o=bmob(bm,cm,(r*1.05*cos(a),r*1.05*sin(a),.118),(q.uniform(-.4,.4),q.uniform(-.4,.4),q.random()*3),.008); o.parent=k
        k.location=(x,y,z); k.rotation_euler=(rd(ex),rd(ey),s*1.3)
def dilim():
    kt=Kat(1.0,.98,0,63,'vanilya'); a,b=-20,18; KM=kesitmal(); KR=krema(RENK['vanilya']['k']); L=[kt.govde(KR,a,b),kt.kesit(b,1,3,KM),kt.kesit(a,-1,4,KM)]; M=meyveler()
    for tr,x,y,e in(('a',.78,.02,60),('m',.62,.10,30),('b',.88,-.13,70),('f',.70,-.12,20)): L.append(kopya(M[tr],(x,y,1.0+OLC[tr]*.78),(rd(e),rd(20),x*9),OLC[tr]))
    k=bpy.data.objects.new('d',None); bpy.context.scene.collection.objects.link(k)
    for o in L: o.parent=k
    k.rotation_euler=(0,0,rd(-20)); k.location=(-.52,.10,.045); kir(22,lambda q:(q.uniform(-.5,.45),q.uniform(-.55,-.1),.04),RENK['vanilya']['s'],5); return k
def kur(duvar,masa,ara=1.95):
    global SE; SE=mal('#f7f4ec',.12,kat=1)
    for i,(f,taban,h) in enumerate(((ekler,'t',0),(limon,'a',.42),(dilim,'t',0),(ahtart,'a',.62),(sebastian,'t',0),(kurabiye,'a',.30))):
        once=set(bpy.context.scene.collection.objects); f(); yeni=[o for o in bpy.context.scene.collection.objects if o not in once and o.parent is None]
        x=(i-2.5)*ara
        if taban=='t': tabak(SE,x,0,0,.80); z=.036
        else: ayak(SE,x,0,.74 if h>.3 else .84,h); z=h
        k=bpy.data.objects.new('g',None); bpy.context.scene.collection.objects.link(k); k.location=(x,0,z if f not in(sebastian,dilim) else z-.045); k.rotation_euler=(0,0,rd({ekler:-14,kurabiye:8}.get(f,0)))
        for o in yeni: o.parent=k
def kam(W_,oran,Z=5.2,alt=-.52,x0=0):
    s=bpy.context.scene; d=bpy.data.cameras.new('k'); o=bpy.data.objects.new('k',d); s.collection.objects.link(o); s.camera=o; CD=17; o.location=(x0,-CD,Z); o.rotation_euler=(pi/2,0,0); d.sensor_width=36; d.sensor_fit='HORIZONTAL'; d.lens=36*CD/W_; d.shift_y=(alt+W_*oran/2-Z)/W_; d.dof.use_dof=True; d.dof.focus_distance=CD-.3; d.dof.aperture_fstop=(d.lens/1000)/.13

def dilimler4():
    """İçinde ne var: dört kaplamanın dilimi, ayrı tabaklarda"""
    global SE; SE=mal('#f7f4ec',.12,kat=1); M=meyveler(); C=bpy.context.scene.collection.objects; D=2.0
    for n,t in enumerate(('vanilya','fistik','mersin','cikolata')):
        x=(n-1.5)*2.9; tabak(SE,x,0,0,.98); kt=Kat(1.18,1.06,0,63+n,t); a,b=-21,19; KM=kesitmal(); KR=krema(RENK[t]['k'],**({'sss':.3,'p':.4} if t=='cikolata' else {'sss':.5})); L=[kt.govde(KR,a,b),kt.kesit(b,1,3+n,KM),kt.kesit(a,-1,4+n,KM)]
        ust={'vanilya':(('a',.90,.02,60),('m',.73,.12,30),('f',.80,-.13,20)),'fistik':(('b',.90,-.02,64),('f',.76,.11,20),('f',.74,-.10,40)),'mersin':(('m',.92,.03,30),('m',.78,-.09,50),('m',.80,.13,12)),'cikolata':(('a2',.90,.03,70),('b',.72,-.08,40))}[t]
        for tr,r_,y,e in ust: L.append(kopya(M[tr],(r_,y,1.075+OLC[tr]*.78),(rd(e),rd(20),r_*9+n),OLC[tr]))
        k=bpy.data.objects.new('d',None); C.link(k)
        for o in L: o.parent=k
        k.rotation_euler=(0,0,rd(-22+3*n)); k.location=(x-.60,.12,.045); kir(20,lambda q:(x+q.uniform(-.6,.5),q.uniform(-.68,-.15),.04),RENK[t]['s'],5+n)
def zemin(d,m):
    D=2.0; return [kutu(sahne3d.kagit_(m),0,D-15,-.2,80,30,.2,0),kutu(sahne3d.kagit_(d),0,D+.1,-.2,80,.2,30,0)]
# iş: (en birim, oran, alt)
IS=dict(tezgah=(12.5,.22,-.62,2400),dilimler=(11.9,.25,-.62,2200))
if __name__=='__main__':
    """python tezgah3d.py tezgah|dilimler <ölçek 0-1> <örnek> <klasör>: _o nesneler (alfa), _g gölge, _z boş zemin"""
    ad,olc,orn_,kl=sys.argv[1],float(sys.argv[2]),int(sys.argv[3]),sys.argv[4]; os.makedirs(kl,exist_ok=True); W_,oran_,alt_,px=IS[ad]; random.seed(4); ac(); sahne3d.ORN=orn_; sahne3d.ayar(); C=bpy.context.scene.collection.objects; r=bpy.context.scene.render
    bg=zemin('#d2cbc4','#cfc8c2'); o0=set(C)
    if ad=='tezgah': kur(None,None)
    else: dilimler4()
    N=[o for o in C if o not in o0]; sahne3d.G=Vector((.74,.52,-.43)); sahne3d.isiklar(); kam(W_,oran_,alt=alt_); r.film_transparent=True; i=r.image_settings; i.file_format='OPEN_EXR'; i.color_mode='RGBA'; i.color_depth='16'; i.exr_codec='DWAA'
    def cek_(s,o,f):
        r.resolution_x=round(px*olc*f); r.resolution_y=round(r.resolution_x*oran_); bpy.context.scene.cycles.samples=o; r.filepath=f'{kl}/{ad}_{s}.exr'; t=time.time(); bpy.ops.render.render(write_still=True); print(f'@@ {ad}_{s} {time.time()-t:.0f}s',flush=True)
    for o in bg: o.visible_camera=False
    cek_('o',orn_,1)
    g=mal('#bbbbbb',1); g.node_tree.nodes['Principled BSDF'].inputs['Specular IOR Level'].default_value=0; bpy.context.view_layer.material_override=g
    for o in bg: o.visible_camera=True
    for o in N: o.visible_camera=False
    cek_('g',48,.5)
    for o in N: o.hide_render=True
    cek_('z',48,.5)
