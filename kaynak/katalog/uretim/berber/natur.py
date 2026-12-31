"""Hijyen natürmortu: kavanozda taraklar, rulo havlular, tek kullanımlık jiletli ustura"""
import sys; sys.path.insert(0,'/root/yeni/berber'); from mekan import *
def havlu_mal(h='#f1f1ee'):
    m=mal(h,.95,sheen=.6); nt=m.node_tree; b=nt.nodes['Principled BSDF']; N=nt.nodes.new; tc=N('ShaderNodeTexCoord'); v=N('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value=330; nt.links.new(tc.outputs['Object'],v.inputs['Vector']); n=N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=70; n.inputs['Detail'].default_value=6; nt.links.new(tc.outputs['Object'],n.inputs[0])
    b1=N('ShaderNodeBump'); b1.inputs['Strength'].default_value=.9; b1.inputs['Distance'].default_value=.0022; nt.links.new(v.outputs[0],b1.inputs['Height']); b2=N('ShaderNodeBump'); b2.inputs['Strength'].default_value=.5; b2.inputs['Distance'].default_value=.004; nt.links.new(n.outputs[0],b2.inputs['Height']); nt.links.new(b1.outputs[0],b2.inputs['Normal']); nt.links.new(b2.outputs[0],b.inputs['Normal']); return m
def havlu(m,x,y,z,r=.045,L=.2,rot=0,seed=1,serit=None):
    """Sarılmış havlu: sarmal kesitli silindir. Uzunluğu Y boyunca, ucu kameraya (−Y) bakar."""
    tur=5; n=60*tur; kal=r/(tur+.6); dis=[]; 
    for i in range(n+1):
        t=i/60; a=2*pi*t; R=kal*(.35+t); wob=1+.018*noise.noise(Vector((t*1.7,seed,0))); dis.append((R*wob,a))
    H=[]; K=26
    for k in range(K+1):
        v=k/K; yy=(v-.5)*L; h=[]
        uc=min(1,min(v,1-v)*K/1.5); d=kal*.43*(.55+.45*uc)
        for R,a in dis: h.append(((R+d)*cos(a),yy+.004*noise.noise(Vector((R*90,seed,k*.0))),(R+d)*sin(a)))
        for R,a in reversed(dis): h.append(((R-d)*cos(a),yy+.004*noise.noise(Vector((R*90,seed,k*.0))),(R-d)*sin(a)))
        H.append(h)
    # uç kapakları şerit hâlinde
    bm=bmesh.new(); V=[[bm.verts.new(p) for p in h] for h in H]; N_=len(V[0]); q=len(dis)
    for a,b in zip(V,V[1:]):
        for i in range(N_): bm.faces.new((a[i],a[(i+1)%N_],b[(i+1)%N_],b[i]))
    for U in(V[0],V[-1]):
        for i in range(q-1): bm.faces.new((U[i],U[i+1],U[N_-2-i],U[N_-1-i]))
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
    if serit:
        for f in bm.faces:
            c=f.calc_center_median(); 
            if -.38*L<c.y<-.31*L or -.29*L<c.y<-.275*L: f.material_index=1
    o=bmob(bm,m,(x,y,z),(0,rd(seed*47),rot)); 
    if serit: o.data.materials.append(serit)
    return o
def tarak(m,x,y,z,rx,ry,rz,L=.19,en=.032,dis=58):
    bm=bmesh.new(); k=.0032
    def kt(x0,x1,z0,z1,d,ince=0):
        v=[bm.verts.new((xx,yy*(ince if (ince and zz==z0) else 1),zz)) for xx in(x0,x1) for yy in(-d/2,d/2) for zz in(z0,z1)]
        for f in((0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)): bm.faces.new([v[i] for i in f])
    kt(-L/2,L/2,en*.68,en,k*1.25); kt(-L/2,-L/2+.004,0,en*.7,k); kt(L/2-.004,L/2,0,en*.7,k); 
    P=[]; x0=-L/2+.006; 
    while x0<L/2-.006:
        ad=.0022 if x0<0 else .0033; P.append(x0); kt(x0,x0+ad*.5,0,en*.7,k,.45); x0+=ad
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces); return bmob(bm,m,(x,y,z),(rx,ry,rz),.0004,False)
def kavanoz(x,y,z,taraklar=True,ol=1):
    CAM=mal('#ffffff',.015,gec=1,ior=1.47); SU=mal('#5f9bd0',.0,gec=1,ior=1.33); KR=krom_mal(); g=set(bpy.context.scene.collection.objects)
    R,h=.043,.17; donel(CAM,0,0,0,[(0,.0),(R-.004,0),(R,.004),(R,h-.004),(R-.0014,h),(R-.0028,h-.004),(R-.003,.012),(R-.007,.008),(0,.008)],seg=128)
    donel(SU,0,0,0,[(0,.0085),(R-.0072,.0085),(R-.0032,.0125),(R-.0032,.115),(0,.115)],seg=128)
    donel(KR,0,0,0,[(R+.0005,.0),(R+.004,.0),(R+.0045,.004),(R+.004,.012),(R+.0005,.013)],seg=128)
    if taraklar:
        SI=mal('#15171a',.32,kat=.3); BJ=mal('#7a2a1c',.3,kat=.5)
        for m,o_,b,c in((SI,-.0105,10,12),(BJ,.0,-9,5),(mal('#d9d4c6',.3,kat=.5),.0105,11,-4)): # üçü de bardağın içinde, kenara yaslı
            q,w=rd(b),rd(c); tarak(m,-o_*sin(w)-.016*cos(q)*cos(w),o_*cos(w)-.016*cos(q)*sin(w),.0125+.095*cos(q)+.016*abs(sin(q))+.016*sin(q),0,rd(90+b),w)
    e=bpy.data.objects.new('kv',None); bpy.context.scene.collection.objects.link(e)
    for o in [o for o in bpy.context.scene.collection.objects if o not in g and o is not e]: o.parent=e
    e.location=(x,y,z); e.scale=(ol,)*3; return e
def ustura(x,y,z,rot):
    """Değiştirilebilir jiletli ustura, açık; yatık"""
    KR=krom_mal(); SI=mal('#1b1d21',.3,kat=.5); CE=mal('#c4c8ca',.24,1); g=set(bpy.context.scene.collection.objects)
    # sap: iki yanak
    for s in(-1,1): yassi(SI,yol([(0,0),(.035,.004),(.08,.004),(.125,-.003),(.148,-.012)],12),s*.0032,.0026,lambda t:.0115+.004*sin(pi*t),2.6)
    for q,w in((.004,0),(.146,-.0115)): sil(KR,-.006,q,w,.0026,.012,.0008,(0,pi/2,0),32)
    # kol ve jilet yuvası
    yassi(CE,yol([(.0,0),(-.012,.010),(-.03,.016),(-.044,.018)],10),0,.0034,lambda t:.007+.002*t,3)
    kutu(CE,0,-.073,.0125,.0046,.06,.0125,.0012); kutu(KR,0,-.073,.0105,.0052,.056,.0035,.0008); kutu(mal('#eef1f2',.12,1),0,-.073,.0068,.0004,.052,.006,.0001)
    e=bpy.data.objects.new('us',None); bpy.context.scene.collection.objects.link(e)
    for o in [o for o in bpy.context.scene.collection.objects if o not in g and o is not e]: o.parent=e
    e.rotation_mode='XYZ'; e.location=(x,y,z); e.rotation_euler=(0,rd(90),rot); e.scale=(.92,)*3; return e
def jilet_zarf(x,y,z,rot,acik=False):
    KG=mal('#e9ecee',.7,kabart=.1,olcek=300); LA=mal('#1f3a6e',.6); kutu(KG,x,y,z,.046,.026,.0012,.0004,rot); kutu(LA,x,y,z+.0012,.046,.0075,.00008,0,rot)
if __name__=='__main__':
    px,orn=int(sys.argv[1]),int(sys.argv[2]); hy=int(px*(float(sys.argv[3]) if len(sys.argv)>3 else .8)); ac(); hdri('interior',.55,120)
    # tezgâh: beyaz karo, arkada fayans duvar
    karolar(karo_mal('#e6eaec'),karo_mal('#1a2c52'),-1.0,16,9,.33,T=.125,supur=0); kutu(mal('#a9b0b4',.9),0,.345,0,3,.02,1.3,0)
    bpy.ops.object.select_all(action='DESELECT')
    kutu(mal('#e9edee',.1,kat=.8,kabart=.02,olcek=5),0,-.09,-.05,2.4,.96,.05,.012)
    HM=havlu_mal(); LA=mal('#27457f',.95); 
    for i,(x,z) in enumerate(((-.255,.05),(-.155,.05),(-.055,.05),(-.205,.137),(-.105,.137),(-.155,.224))): havlu(HM,x,.08+.004*(i%2),z,.0475,.23,rd((-2,1,2,1,-2,1)[i]),i+1,LA)
    kavanoz(.115,.05,0)
    EL=mal('#14264a',.22,kat=.8); ek=lambda v:Vector((v.x+.075,v.y-.17,v.z)); 
    cerceve(EL,.31,.15,.03,[(-.012,.0),(-.006,.0),(0,.004),(.003,.011),(.002,.0125),(0,.012),(-.004,.006),(-.012,.004)],lambda v:Matrix.Rotation(rd(-5),3,'Z')@Vector((v.x,v.y,v.z))+Vector((.075,-.17,0)),(True,True))
    ustura(.062,-.165,.0102,rd(74)); jilet_zarf(.186,-.215,.0045,rd(-16)); jilet_zarf(.181,-.187,.0058,rd(7)); jilet_zarf(.196,-.15,.0045,rd(-38))
    isik('AREA',-1.1,-.5,1.0,17,'#e8f1ff',.5,.6,hedef=(0,0,.08)); isik('AREA',  .9,-.9,1.1,2.6,'#fff4e6',.6,.6,hedef=(.05,0,.1)); isik('AREA',.1,.2,1.3,2,'#ffffff',.9,.2,hedef=(0,0,.1))
    s,r=ayar(orn,px,hy); s.view_settings.exposure=-.12; s.cycles.max_bounces=12; s.cycles.transmission_bounces=12
    c=bpy.data.cameras.new('k'); o=bpy.data.objects.new('k',c); s.collection.objects.link(o); s.camera=o; o.location=(.0,-1.2,.47); o.rotation_euler=(Vector((-.015,-.02,.1))-o.location).to_track_quat('-Z','Y').to_euler(); c.lens=68; c.dof.use_dof=True; c.dof.focus_distance=(Vector((.03,-.1,.06))-o.location).length; c.dof.aperture_fstop=5.6; c.clip_start=.02
    r.filepath='/root/yeni/berber/natur.png'; bpy.ops.render.render(write_still=True)
