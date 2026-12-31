"""Karşı Köşe Optik çerçeveleri: cam yollarından 3B asetat ve metal çerçeve, önden, saydam zemin. python cerceve.py <px> <örnek> [ad...]"""
import sys,re; sys.path.insert(0,'/root/oda'); from lib import *; import numpy as np
from math import pi,sin,cos
px,orn=int(sys.argv[1]),int(sys.argv[2]); AD=sys.argv[3:] or ['yuvarlak','kose','kedi','damla']
CAM={'yuvarlak':"M34 60C34 0 126 0 126 60C126 120 34 120 34 60Z",'kose':"M34 40C34 30 38 28 46 28L114 28C122 28 126 30 126 40L126 80C126 90 122 92 114 92L46 92C38 92 34 90 34 80Z",'kedi':"M27 25C62 27 108 31 126 43C133 76 110 95 80 95C47 95 32 70 27 25Z",'damla':"M32 30C59 18 111 20 128 33C134 69 115 104 80 104C47 104 28 71 32 30Z"}
def yol(d,n=26):
    P=[];c=None
    for k,a in re.findall(r'([MCLZ])([^MCLZ]*)',d):
        v=[float(x) for x in re.findall(r'-?[\d.]+',a)]
        if k=='M': c=v; bas=v; P.append(tuple(v))
        elif k=='L': P+= [(c[0]+(v[0]-c[0])*t/8,c[1]+(v[1]-c[1])*t/8) for t in range(1,9)]; c=v
        elif k=='C':
            for i in range(1,n+1): t=i/n;u=1-t; P.append(tuple(u**3*c[j]+3*u*u*t*v[j]+3*u*t*t*v[2+j]+t**3*v[4+j] for j in(0,1)))
            c=v[4:]
        else: P+= [(c[0]+(bas[0]-c[0])*t/8,c[1]+(bas[1]-c[1])*t/8) for t in range(1,8)] if abs(c[0]-bas[0])+abs(c[1]-bas[1])>.5 else []
    q=[P[0]]
    for p in P[1:]:
        if abs(p[0]-q[-1][0])+abs(p[1]-q[-1][1])>.4: q.append(p)
    if abs(q[0][0]-q[-1][0])+abs(q[0][1]-q[-1][1])<.5: q.pop()
    return np.array(q)
def disa(P,w):
    """w: açıya göre genişlik işlevi"""
    t=np.roll(P,-1,0)-np.roll(P,1,0); t/=np.linalg.norm(t,axis=1)[:,None]; n=np.stack([t[:,1],-t[:,0]],1); m=P.mean(0); n*=np.sign(((P-m)*n).sum(1).mean())
    for _ in range(6): n=(np.roll(n,1,0)+n*2+np.roll(n,-1,0)); n/=np.linalg.norm(n,axis=1)[:,None]
    return P+n*np.array([w(p) for p in P])[:,None]
B=lambda p:((p[0]-150)/100,(60-p[1])/100)
KUB=lambda u,t:t/2*(.18+.82*max(0,1-abs(2*u-1)**2.6)**.5)
def halka_kat(ic,dis,t,K=12):
    bm=bmesh.new(); L=[]; n=len(ic)
    for yon in(1,-1):
        for k in(range(K+1) if yon==1 else range(K,-1,-1)): u=k/K; z=KUB(u,t) if yon==1 else -t*.42; L.append([bm.verts.new((*B(p),z)) for p in ic+(dis-ic)*u])
    for a in range(len(L)):
        A,C=L[a],L[(a+1)%len(L)]
        for i in range(n): bm.faces.new((A[i],A[(i+1)%n],C[(i+1)%n],C[i]))
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces); return bm
def serit_kat(nok,t):
    """nok: [(x,y,yarı kalınlık)] düz yüzlü şerit"""
    P=np.array([n[:2] for n in nok],float); w=np.array([n[2] for n in nok],float); s=np.linspace(0,len(P)-1,40); i=np.arange(len(P))
    # yumuşak ara değer
    x=np.interp(s,i,P[:,0]); y=np.interp(s,i,P[:,1]); ww=np.interp(s,i,w)
    for _ in range(12):
        for a in(x,y,ww): a[1:-1]=(a[:-2]+2*a[1:-1]+a[2:])/4
    d=np.stack([np.gradient(x),np.gradient(y)],1); d/=np.linalg.norm(d,axis=1)[:,None]; n=np.stack([-d[:,1],d[:,0]],1); bm=bmesh.new(); K=10; L=[]; m=len(x)
    for yon in(1,-1):
        for k in(range(K+1) if yon==1 else range(K,-1,-1)): u=k/K; z=KUB(u,t) if yon==1 else -t*.42; H=np.stack([x,y],1)+n*(ww*(2*u-1))[:,None]; L.append([bm.verts.new((*B(p),z)) for p in H])
    N=len(L)
    for a in range(N):
        for q in range(m-1): bm.faces.new((L[a][q],L[a][q+1],L[(a+1)%N][q+1],L[(a+1)%N][q]))
    bm.faces.new([l[0] for l in L]); bm.faces.new([l[-1] for l in L]); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); return bm
def birles(L,m,vox=.0055,yum_=7):
    me=bpy.data.meshes.new('b'); bm=bmesh.new()
    for b in L: q=bpy.data.meshes.new('q'); b.to_mesh(q); bm.from_mesh(q)
    bm.to_mesh(me); o=ob(me,m); r=o.modifiers.new('r','REMESH'); r.mode='VOXEL'; r.voxel_size=vox; r.use_smooth_shade=True; s=o.modifiers.new('s','SMOOTH'); s.factor=.5; s.iterations=yum_; return o
def kaplumbaga():
    m=mal('#8a3c12',.18,kat=1); nt=m.node_tree; b=nt.nodes['Principled BSDF']; tc=nt.nodes.new('ShaderNodeTexCoord'); n=nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=5.2; n.inputs['Detail'].default_value=3; n.inputs['Distortion'].default_value=1.8; r=nt.nodes.new('ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].position=.40; e[0].color=lin('#1c0a05'); e[1].position=.66; e[1].color=lin('#d9822b'); q=e.new(.52); q.color=lin('#7a2c0c'); nt.links.new(tc.outputs['Object'],n.inputs[0]); nt.links.new(n.outputs[0],r.inputs[0]); nt.links.new(r.outputs[0],b.inputs['Base Color']); b.inputs['Subsurface Weight'].default_value=.25; b.inputs['Subsurface Radius'].default_value=(.12,.05,.02); return m
for ad in AD:
    s=ac(); hdri('studio',.55,30); ic=yol(CAM[ad]); ay=ic.copy(); ay[:,0]=300-ay[:,0]
    if ad=='damla':
        m=mal('#c79a3c',.16,1); CP=mal('#d9d2c0',.15,0,.6,gec=.6)
        for H in(ic,ay): boru(m,[(*B(p),0) for p in disa(H,lambda p:2.0)],.024,kapali=True)
        boru(m,[(*B(p),.02) for p in((129,41),(138,36.5),(150,34.5),(162,36.5),(171,41))],.022,'BEZ'); boru(m,[(*B(p),.02) for p in((98,18.2),(122,19.6),(150,20),(178,19.6),(202,18.2))],.020,'BEZ')
        for s_ in(-1,1):
            X=lambda x:150+s_*(x-150)
            boru(m,[(*B((X(270),33)),0),(*B((X(280),31)),0),(*B((X(289),34)),-.05),(*B((X(291),35)),-.5)],.024,'BEZ'); boru(m,[(*B((X(171),52)),-.02),(*B((X(166),56)),-.08),(*B((X(165),63)),-.10)],.008,'BEZ'); yumak(CP,*B((X(165),66)),-.10,.052,.55,1.15,.4,rot=(0,0,s_*.25))
    else:
        t=.11 if ad!='kose' else .15
        m={'yuvarlak':kaplumbaga,'kose':lambda:mal('#0d0d0e',.12,kat=1),'kedi':lambda:mal('#0b6b4b',.14,kat=1,sss=.2,oyna=.12)}[ad]()
        w={'yuvarlak':lambda p:8.2,'kose':lambda p:12.5+2.5*max(0,(50-p[1])/22),'kedi':lambda p:7.5+7*max(0,(62-p[1])/40)+6*max(0,(52-p[0])/26)*max(0,(60-p[1])/35)}[ad]
        L=[halka_kat(ic,disa(ic,w),t)]; wy=lambda p:w((300-p[0],p[1])); L.append(halka_kat(ay,disa(ay,wy),t))
        kop={'yuvarlak':[(131,51,3.4),(138,42,4.4),(150,38,4.4),(162,42,4.4),(169,51,3.4)],'kose':[(134,42,5.5),(140,37,6),(150,35,6),(160,37,6),(166,42,5.5)],'kedi':[(132,49,3.6),(140,42,5),(150,40,5),(160,42,5),(168,49,3.6)]}[ad]; L.append(serit_kat(kop,t))
        uc={'yuvarlak':[(27,47,6),(19,43,6),(9,41,5.2)],'kose':[(25,36,9.5),(18,34,9),(6,34,8.2)],'kedi':[(24,24,8),(13,17,7),(1,9,3.4)]}[ad]; L.append(serit_kat(uc,t)); L.append(serit_kat([(300-a,b_,c) for a,b_,c in uc],t)); birles(L,m)
        # burun yastığı çıkıntısı, perçinler
        ME=mal('#d8dadc',.18,1); u=uc[1]
        for s_ in(-1,1):
            yumak(m,*B((150+s_*20.5,68 if ad!='kedi' else 64)),-.03,.055,.62,1.55,.7,rot=(0,0,s_*.22))
            for dx in(-4,3): x,y=B((150+s_*(150-u[0]-dx),u[1])); sil(ME,x,y,t/2-.006,.013,.010,.002)
    isik('AREA',-1.2,2.6,3.0,70,'#ffffff',3.2,.55,(0,0,0)); isik('AREA',2.6,.4,2.6,34,'#fff3e2',.45,2.6,(0,0,0)); isik('AREA',-2.8,-.6,2.4,22,'#e8f0ff',.4,2.2,(0,0,0)); isik('AREA',0,-2.8,2.6,18,'#ffffff',3,.35,(0,0,0)); isik('AREA',.6,.5,5.5,60,'#ffffff',4,3,(0,0,0))
    c=bpy.data.cameras.new('k'); k=bpy.data.objects.new('k',c); s.collection.objects.link(k); s.camera=k; k.location=(0,0,5); c.type='ORTHO'; c.ortho_scale=3.4
    r=s.render; r.resolution_x=px; r.resolution_y=round(px*160/340); r.film_transparent=True; r.image_settings.file_format='PNG'; r.image_settings.color_mode='RGBA'; s.cycles.samples=orn; s.cycles.use_denoising=True; s.cycles.denoiser='OPENIMAGEDENOISE'; s.view_settings.view_transform='AgX'; s.view_settings.look='AgX - Medium High Contrast'; s.view_settings.exposure=.35; r.filepath=f'/root/yeni/optik/{ad}.png'; bpy.ops.render.render(write_still=True); print('@@',ad)
