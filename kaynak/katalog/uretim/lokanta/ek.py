"""tepsi (saydam), tezgâh dokusu, yakın çekim: ek.py tepsi|tezgah|yakin <yol> <px> <örnek>"""
import sys; sys.path.insert(0,'/root/yeni/lokanta')
from mutfak import *
import yemekler as Yk
ad,yol,px,orn=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]); ac(); s=bpy.context.scene
def ayar(w,h):
    r=s.render; r.resolution_x=w; r.resolution_y=h; r.image_settings.file_format='PNG'; r.filepath=yol; q=s.cycles; q.samples=orn; q.use_adaptive_sampling=True; q.adaptive_threshold=.02; q.use_denoising=True; q.denoiser='OPENIMAGEDENOISE'; q.max_bounces=10; q.sample_clamp_indirect=8; q.caustics_reflective=q.caustics_refractive=False
    s.view_settings.view_transform='AgX'; s.view_settings.look='AgX - Medium High Contrast'
if ad=='tepsi':
    TW,TH=42,56; C=celik(.42,'y','#d3d7d8'); e=.5
    kat=[(TW-1.2,TH-1.2,3.6,1.2),(TW-.4,TH-.4,4,1.25),(TW,TH,4.2,1.55),(TW-.3,TH-.3,4.1,1.9),(TW-.9,TH-.9,3.9,2.0),(TW-1.6,TH-1.6,3.6,1.85)]+[(TW-1.8-2.2*(1-cos(pi/2*i/7)),TH-1.8-2.2*(1-cos(pi/2*i/7)),3.5-.9*(1-cos(pi/2*i/7)),1.7-1.55*sin(pi/2*i/7)) for i in range(8)]
    kat+=[(TW-7,TH-7,2.0,.15),(TW-7.3,TH-7.3,1.9,.05),(TW-7.6,TH-7.6,1.8,.0)]
    loft(C,kat,True,n=20)
    # kâğıt peçete, kaşık, çatal
    pc=mal('#f4f3ee',.9,kabart=.05,olcek=6); y0=-19.6
    for i in range(3): kutu(pc,5.0+i*.12,y0+i*.08,.12+i*.07,17.5,9.2,.05,.02,rd(1.2*i-2))
    S=mal('#cfd3d4',.17,1)
    def kasik(x,y,z,a):
        bm=bmesh.new(); L=[]; N=60
        for i in range(N+1):
            t=i/N; X=(t-.5)*18.5
            if t<.33: u=t/.33; w=2.05*max(0,sin(pi*min(1,u*.93+.035)))**.62*(1.06-.28*u); d=-1.0*sin(pi*min(1,u))**.8
            else: u=(t-.33)/.67; w=.36+.62*u**2.2; d=.75*sin(pi*min(1,u*.9))
            if t<.33: w=max(w,.36*(u>.5))
            if t>.96: w*=(1-((t-.96)/.04)**2*.75)
            L.append([bm.verts.new((X,w*v,d*(1-v*v*(1 if t<.33 else .12))+(.0 if t<.33 else 0))) for v in np.linspace(-1,1,13)])
        for p,q_ in zip(L,L[1:]):
            for j in range(12): bm.faces.new((p[j],q_[j],q_[j+1],p[j+1]))
        o=bmob(bm,S,(x,y,z)); o.rotation_euler=(0,0,a); k=o.modifiers.new('k','SOLIDIFY'); k.thickness=.16; k.offset=1; b=o.modifiers.new('b','BEVEL'); b.width=.05; b.segments=2; b.limit_method='ANGLE'
    def catal(x,y,z,a):
        from mathutils import Matrix as M_
        Xs=np.linspace(-9.4,5.0,70); W_=np.interp(Xs,[-9.4,-9.25,-8.9,-8,-5,-1,2,3.2,4.2,5.0],[.35,.72,.95,.98,.68,.38,.40,.72,1.1,1.22]); W_=np.convolve(np.pad(W_,2,mode='edge'),np.ones(5)/5,'valid'); P=list(zip(Xs,W_))
        bm=bmesh.new(); L=[]
        zf=lambda X:.75*math.exp(-((X+1.5)/5)**2)-.35*math.exp(-((X-6)/2.2)**2)
        for X,w in P: L.append([bm.verts.new((X,w*v,zf(X))) for v in np.linspace(-1,1,9)])
        for p,q_ in zip(L,L[1:]):
            for j in range(8): bm.faces.new((p[j],q_[j],q_[j+1],p[j+1]))
        for d in range(4):
            c=-1.0+d*.667; R=[]
            for i in range(16): t=i/15; X=4.98+4.4*t; w=.21*(1-.55*t**2.5); R.append([bm.verts.new((X,c*(1+.0*t)+w*v,zf(X)+.25*t**2)) for v in(-1,-.5,0,.5,1)])
            for p,q_ in zip(R,R[1:]):
                for j in range(4): bm.faces.new((p[j],q_[j],q_[j+1],p[j+1]))
        o=bmob(bm,S,(x,y,z)); o.rotation_euler=(0,0,a); k=o.modifiers.new('k','SOLIDIFY'); k.thickness=.16; k.offset=1; b=o.modifiers.new('b','BEVEL'); b.width=.05; b.segments=2; b.limit_method='ANGLE'
    kasik(5.2,y0-1.9,1.35,rd(181)); catal(5.0,y0+2.0,1.0,rd(1))
    # iki dilim ekmek
    ka=ye('#b8702a','#8f4d18','#cf8c40',p=.6,sss=.1,kat=.0,ol=1.2,bump=.4,bol=3,bd=.1); ic=ye('#e6cd98','#d9ba7e','#f0deb4',p=.9,sss=.25,rad=(.4,.3,.15),kat=0,ol=1.4,bump=1,bol=2.6,bd=.5,spec=.2)
    def dilim(x,y,z,a,sd):
        n=90; pts=[]
        for i in range(n): t=2*pi*i/n; c_,s_=cos(t),sin(t); r=1/((abs(c_)/4.6)**2.7+(abs(s_)/3.1)**2.7)**(1/2.7); r*=1+.02*noise.noise(Vector((c_*2,s_*2,sd))); pts.append((r*c_,r*s_*(1 if s_>0 else .82)))
        def govd(m,k,z0,z1,ph):
            bm=bmesh.new(); A=[bm.verts.new((px_*k,py*k,z0)) for px_,py in pts]; B=[bm.verts.new((px_*k,py*k,z1)) for px_,py in pts]; bm.faces.new(B); bm.faces.new(A[::-1]); [bm.faces.new((A[i],A[(i+1)%n],B[(i+1)%n],B[i])) for i in range(n)]; bmesh.ops.recalc_face_normals(bm,faces=bm.faces); return bmob(bm,m,pah=ph)
        g=[govd(ka,1,0,1.5,.22),govd(ic,.94,.05,1.56,.06)]
        for o in g: o.location=(x,y,z); o.rotation_euler=(rd(3 if sd%2 else 11),rd(-4),a)
    dilim(-11.2,y0+1.6,.35,rd(14),1); dilim(-10.0,y0-1.4,1.25,rd(-9),2)
    class K_: tip='tepsi'
    isiklar(K_); c=bpy.data.cameras.new('k'); o=bpy.data.objects.new('k',c); s.collection.objects.link(o); s.camera=o; c.type='ORTHO'; c.sensor_fit='HORIZONTAL'; c.clip_end=600; c.ortho_scale=TW+.6; o.location=(0,0,100); s.render.film_transparent=True; s.render.image_settings.color_mode='RGBA'; ayar(px,round(px*4/3))
elif ad=="tezgah_":
    C=celik(.32,'x'); kutu(C,0,0,-1,140,90,1,0); isiklar(None); c=bpy.data.cameras.new('k'); o=bpy.data.objects.new('k',c); s.collection.objects.link(o); s.camera=o; c.type='ORTHO'; c.ortho_scale=100; c.clip_end=600; o.location=(0,0,100); ayar(px,round(px*.6))
else:
    k=kuvet(seviye=-1.2); Yk.kuru(k); isiklar(k)
    c=bpy.data.cameras.new('k'); o=bpy.data.objects.new('k',c); s.collection.objects.link(o); s.camera=o; c.lens=70; c.clip_end=600; o.location=(3.2,-27,15.5); h=Vector((.2,-.6,-1.4)); o.rotation_euler=(h-o.location).to_track_quat('-Z','Y').to_euler(); c.dof.use_dof=True; c.dof.focus_distance=(h-o.location).length-.6; c.dof.aperture_fstop=.022*1.0; ayar(px,round(px*2/3))
    print('fstop',c.dof.aperture_fstop)
bpy.ops.render.render(write_still=True); print(ad,'ok')
