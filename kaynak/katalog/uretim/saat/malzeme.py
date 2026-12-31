"""Malzemeler ve ağ kurucu. 1 birim = 1 mm."""
import sys; sys.path[:0]=['/root/oda','/root/yeni/saat']
from lib import *
import numpy as np
from mathutils.geometry import delaunay_2d_cdt
from cizgi import alan
_M={}
def bir(ad):
    def dek(f):
        def ic(*a,**k):
            q=(ad,a,tuple(sorted(k.items())))
            if q not in _M: _M[q]=f(*a,**k); _M[q].name=ad+str(len(_M))
            return _M[q]
        return ic
    return dek
def temizle(): _M.clear()
class N:
    """Kısa düğüm yazımı"""
    def __init__(s,m): s.nt=m.node_tree; s.b=s.nt.nodes['Principled BSDF']; s.tc=s.nt.nodes.new('ShaderNodeTexCoord'); s.p=s.tc.outputs['Object']
    def koy(s,i,v):
        if hasattr(v,'is_output'): s.nt.links.new(v,i)
        else: i.default_value=v
    def m(s,op,*a):
        n=s.nt.nodes.new('ShaderNodeMath'); n.operation=op
        for i,v in zip(n.inputs,a): s.koy(i,v)
        return n.outputs[0]
    def v(s,op,*a):
        n=s.nt.nodes.new('ShaderNodeVectorMath'); n.operation=op
        for i,v in zip(n.inputs,a): s.koy(i,v)
        return n.outputs['Value' if op in('DOT_PRODUCT','LENGTH','DISTANCE') else 'Vector']
    def xyz(s,x=0,y=0,z=0): n=s.nt.nodes.new('ShaderNodeCombineXYZ'); [s.koy(i,v) for i,v in zip(n.inputs,(x,y,z))]; return n.outputs[0]
    def ayir(s,v): n=s.nt.nodes.new('ShaderNodeSeparateXYZ'); s.koy(n.inputs[0],v); return n.outputs
    def gur(s,vec,olcek,det=2,puru=.5,tip='ShaderNodeTexNoise',cik=0):
        n=s.nt.nodes.new(tip); s.koy(n.inputs['Vector'],vec); n.inputs['Scale'].default_value=olcek; 
        if 'Detail' in n.inputs: n.inputs['Detail'].default_value=det
        if 'Roughness' in n.inputs: n.inputs['Roughness'].default_value=puru
        return n.outputs[cik]
    def dunya(s,v): n=s.nt.nodes.new('ShaderNodeVectorTransform'); n.vector_type='NORMAL'; n.convert_from='OBJECT'; n.convert_to='WORLD'; s.koy(n.inputs[0],v); return n.outputs[0]
    def norm(s,v): s.nt.links.new(s.v('NORMALIZE',v),s.b.inputs['Normal'])
    def kar(s,t,a,b):
        n=s.nt.nodes.new('ShaderNodeMix'); n.data_type='RGBA'; s.koy(n.inputs[0],t); s.koy(n.inputs[6],a); s.koy(n.inputs[7],b); return n.outputs[2]
    def rampa(s,t,a,b,x=0,y=1):
        n=s.nt.nodes.new('ShaderNodeMapRange'); s.koy(n.inputs[0],t); n.inputs[1].default_value=a; n.inputs[2].default_value=b; n.inputs[3].default_value=x; n.inputs[4].default_value=y; return n.outputs[0]
    def geo(s): return s.nt.nodes.new('ShaderNodeNewGeometry').outputs['Normal']
def metal(h,p,**k): return mal(h,p,1,**k)
@bir('parlak')
def parlak(h='#d3d2cf',p=.11,dalga=.012):
    """Parlak çelik: neredeyse ayna, çok hafif dalga ve ince kılcal iz"""
    m=metal(h,p); n=N(m); a=n.gur(n.p,.9,2,cik=1); f=n.v('MULTIPLY',n.v('SUBTRACT',a,(.5,.5,.5)),(dalga,)*3); n.norm(n.v('ADD',n.geo(),f)); n.koy(n.b.inputs['Roughness'],n.rampa(n.gur(n.p,3.5,5),.3,.75,p*.7,p*1.6)); return m
@bir('cizgili')
def cenevre(h='#c9c8c3',aci=62,en=1.75,egim=.115,p=.21):
    """Cenevre çizgisi: her şerit küçük bir oluk, içinde kavisli taşlama izi. Yalnız z yönündeki düz yüzler için."""
    m=metal(h,p); n=N(m); a=math.radians(aci); u,v=(math.cos(a),math.sin(a),0),(-math.sin(a),math.cos(a),0)
    s=n.m('SUBTRACT',n.m('FRACT',n.m('DIVIDE',n.v('DOT_PRODUCT',n.p,u),en)),.5); id_=n.m('FLOOR',n.m('DIVIDE',n.v('DOT_PRODUCT',n.p,u),en)); y=n.m('ADD',n.v('DOT_PRODUCT',n.p,v),n.m('MULTIPLY',n.m('MULTIPLY',s,s),en*1.5))
    iz=n.gur(n.xyz(n.m('MULTIPLY',s,.35),n.m('MULTIPLY',y,9.),id_),2.4,3,.65); ince=n.m('SUBTRACT',iz,.5)
    t=n.v('ADD',n.v('SCALE',u,(0,0,0)),(0,0,0)); k=n.nt.nodes.new('ShaderNodeVectorMath'); k.operation='SCALE'; k.inputs[0].default_value=u; n.koy(k.inputs['Scale'],n.m('MULTIPLY',s,egim*2)); k2=n.nt.nodes.new('ShaderNodeVectorMath'); k2.operation='SCALE'; k2.inputs[0].default_value=v; n.koy(k2.inputs['Scale'],n.m('MULTIPLY',ince,.26))
    n.norm(n.dunya(n.v('ADD',n.v('ADD',k.outputs[0],k2.outputs[0]),(0,0,1)))); n.koy(n.b.inputs['Roughness'],n.rampa(iz,.25,.8,p*.8,p*1.35))
    n.koy(n.b.inputs['Base Color'],n.kar(n.rampa(n.gur(n.p,.35,4),.35,.7),lin(h),tuple(c*.93 for c in lin(h)[:3])+(1,))); return m
@bir('halkali')
def halkali(h='#dcb56e',p=.2,sik=5.5,guc=.10,aniz=.72):
    """Merkezden taşlanmış çark yüzü: ince halkalar + ışında dönen parlama"""
    m=metal(h,p); n=N(m); x,y,z=n.ayir(n.p); r=n.m('SQRT',n.m('ADD',n.m('MULTIPLY',x,x),n.m('MULTIPLY',y,y))); g=n.m('SUBTRACT',n.gur(n.xyz(n.m('MULTIPLY',r,sik),0,0),4,5,.75),.5)
    k=n.nt.nodes.new('ShaderNodeVectorMath'); k.operation='SCALE'; n.koy(k.inputs[0],n.v('NORMALIZE',n.xyz(x,y,0))); n.koy(k.inputs['Scale'],n.m('MULTIPLY',g,guc)); n.norm(n.v('ADD',n.geo(),n.dunya(k.outputs[0])))
    t=n.nt.nodes.new('ShaderNodeTangent'); t.direction_type='RADIAL'; t.axis='Z'; n.koy(n.b.inputs['Tangent'],t.outputs[0]); n.b.inputs['Anisotropic'].default_value=aniz; return m
@bir('gunes')
def gunes(h='#c7c8c8',p=.24,guc=.16,sik=26):
    """Işınsal fırça: kurma dişlisi, kapak"""
    m=metal(h,p); n=N(m); x,y,z=n.ayir(n.p); a=n.m('ARCTAN2',y,x); r=n.m('SQRT',n.m('ADD',n.m('MULTIPLY',x,x),n.m('MULTIPLY',y,y))); g=n.m('SUBTRACT',n.gur(n.xyz(n.m('MULTIPLY',n.m('ADD',a,n.m('MULTIPLY',r,.05 if sik>30 else .22)),sik),n.m('MULTIPLY',r,.1 if sik>30 else .3),0),4,4,.7),.5)
    k=n.nt.nodes.new('ShaderNodeVectorMath'); k.operation='SCALE'; n.koy(k.inputs[0],n.v('NORMALIZE',n.xyz(n.m('MULTIPLY',y,-1),x,0))); n.koy(k.inputs['Scale'],n.m('MULTIPLY',g,guc*2)); n.norm(n.v('ADD',n.geo(),n.dunya(k.outputs[0]))); return m
@bir('perlaj')
def perlaj(h='#c9c8c2',ad=1.15,p=.3):
    """İnci taşlama: sıra sıra küçük daireler"""
    m=metal(h,p); n=N(m); Q=[]
    for i,(dx,dy) in enumerate(((0,0),(.5,.5))):
        q=n.v('SUBTRACT',n.v('FRACTION',n.v('ADD',n.v('MULTIPLY',n.p,(1/ad,.58/ad,0)),(dx,dy,0))),(.5,.5,0)); q=n.v('MULTIPLY',q,(1,1/.58,0)); Q.append((q,n.v('LENGTH',q)))
    top=None; bir_=n.m('LESS_THAN',Q[0][1],Q[1][1])
    for i,(q,L) in enumerate(Q):
        g=n.m('SUBTRACT',n.gur(n.xyz(n.m('MULTIPLY',L,22),i*3.7,0),2.2,3),.5); k=n.nt.nodes.new('ShaderNodeVectorMath'); k.operation='SCALE'; n.koy(k.inputs[0],n.v('NORMALIZE',q)); n.koy(k.inputs['Scale'],n.m('MULTIPLY',n.m('ADD',.012,n.m('MULTIPLY',g,.10)),bir_ if i==0 else n.m('SUBTRACT',1,bir_))); top=k.outputs[0] if top is None else n.v('ADD',top,k.outputs[0])
    n.norm(n.v('ADD',n.geo(),n.dunya(top))); return m
@bir('firca')
def firca(h='#c3c4c4',yon=(1,0,0),p=.27,guc=.13,sik=22):
    """Düz fırça: iz, yon doğrultusunda uzar"""
    m=metal(h,p); n=N(m); y=Vector(yon).normalized(); olc=tuple(sik*(1-abs(c))+.25*abs(c) for c in y); g=n.gur(n.v('MULTIPLY',n.p,olc),1.6,5,.72,cik=1); f=n.v('MULTIPLY',n.v('SUBTRACT',g,(.5,.5,.5)),(guc,)*3); n.norm(n.v('ADD',n.geo(),n.dunya(f))); return m
@bir('mavi')
def mavi(p=.16): m=metal('#27418f',p); n=N(m); n.koy(n.b.inputs['Base Color'],n.kar(n.rampa(n.gur(n.p,1.1,2),.35,.65),lin('#223a92'),lin('#4664c2'))); return m
@bir('yakut')
def yakut():
    m=mal('#d4124a',.035,0,gec=.55,ior=1.76,sss=.25); b=m.node_tree.nodes['Principled BSDF'].inputs; b['Subsurface Radius'].default_value=(1.2,.12,.2); b['Emission Color'].default_value=lin('#e0104a'); b['Emission Strength'].default_value=.10; return m
@bir('minder')
def minder(h='#b3c9b7'):
    m=mal(h,.62); n=N(m); a=n.gur(n.p,2.6,6,.6); b=n.gur(n.p,.02,4,.55); c=n.gur(n.v('MULTIPLY',n.p,(.35,5,1)),.55,3,.6); bp=n.nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.35; bp.inputs['Distance'].default_value=.05; n.koy(bp.inputs['Height'],a); n.koy(n.b.inputs['Normal'],bp.outputs[0])
    L=lin(h); n.koy(n.b.inputs['Base Color'],n.kar(n.rampa(b,.3,.72),tuple(q*.9 for q in L[:3])+(1,),tuple(min(1,q*1.06) for q in L[:3])+(1,))); n.koy(n.b.inputs['Roughness'],n.rampa(c,.3,.75,.52,.7)); return m
# --- ağ
def levha(konturlar,z0,z1,mu,mp=None,my=None,pah=.16,altpah=0,ad='levha'):
    """Dış + delik konturlarından pahlı levha. mu üst yüz, mp pah, my yan ve alt. konturlar: malzeme solda."""
    V=[];F=[];Mi=[]; mp=mp or mu; my=my or mp; ust=[];alt=[]
    for c in konturlar:
        c=np.asarray(c,float); t=np.roll(c,-1,0)-np.roll(c,1,0); t/=np.maximum(np.hypot(*t.T)[:,None],1e-9); nr=np.c_[-t[:,1],t[:,0]]; n=len(c)
        halk=([(altpah,z0)] if altpah else [])+[(0,z0+altpah),(0,z1-pah),(pah,z1)]; b=len(V)
        for ic,z in halk: V+= [(x,y,z) for x,y in c+nr*ic]
        for k in range(len(halk)-1):
            for i in range(n): j=(i+1)%n; F.append((b+k*n+i,b+k*n+j,b+(k+1)*n+j,b+(k+1)*n+i)); Mi.append(1 if k==len(halk)-2 else 2)
        alt.append(range(b,b+n)); ust.append(range(b+(len(halk)-1)*n,b+len(halk)*n))
    for G,mi,ters in((ust,0,False),(alt,2,True)):
        ix=[i for q in G for i in q]; P=[Vector(V[i][:2]) for i in ix]; E=[];s=0
        for q in G: E+=[(s+i,s+(i+1)%len(q)) for i in range(len(q))]; s+=len(q)
        vv,_,ff,ov,_,_=delaunay_2d_cdt(P,E,[],1,1e-5); halka_=[np.array([P[i] for i in range(a,b)]) for a,b in zip(np.cumsum([0]+[len(q) for q in G[:-1]]),np.cumsum([len(q) for q in G]))]
        C=np.array([[sum(vv[i][e] for i in f)/3 for e in(0,1)] for f in ff]); ic=np.zeros(len(C),bool)
        for h in halka_:
            x,y=h.T; x2,y2=np.roll(x,-1),np.roll(y,-1)
            for a in range(0,len(C),400): 
                X,Y=C[a:a+400,0][:,None],C[a:a+400,1][:,None]; k=(y>Y)!=(y2>Y); ic[a:a+400]^=(np.sum(k&(X<(x2-x)*(Y-y)/np.where(y2==y,1e-12,y2-y)+x),1)%2).astype(bool)
        ek={}
        def es(i):
            if ov[i]: return ix[ov[i][0]]
            if i not in ek: ek[i]=len(V); V.append((vv[i][0],vv[i][1],z0 if ters else z1))
            return ek[i]
        for f,k in zip(ff,ic):
            if k: q=[es(i) for i in f]; q=q[::-1] if ters else q; (len(set(q))==3) and (F.append(tuple(q)),Mi.append(mi))
    me=bpy.data.meshes.new(ad); me.from_pydata(V,[],F); [me.materials.append(m) for m in(mu,mp,my)]; me.polygons.foreach_set('material_index',Mi); me.polygons.foreach_set('use_smooth',[True]*len(F)); me.update(); me.set_sharp_from_angle(angle=math.radians(24)); o=bpy.data.objects.new(ad,me); bpy.context.scene.collection.objects.link(o); return o
def tornala(prof,mats=None,seg=128,ad='torna',kes=28):
    """(r,z[,malzeme no]) profili; kesin kenarlar açıdan bulunur"""
    if not isinstance(mats,(list,tuple)): mats=[mats]
    bm=bmesh.new(); R=[]
    for q in prof: R.append([bm.verts.new((q[0]*math.cos(2*math.pi*i/seg),q[0]*math.sin(2*math.pi*i/seg),q[1])) for i in range(seg)] if q[0]>1e-6 else [bm.verts.new((0,0,q[1]))])
    for a,b,q in zip(R,R[1:],prof[1:]):
        mi=q[2] if len(q)>2 else 0
        for i in range(seg):
            j=(i+1)%seg
            if len(a)==1 and len(b)==1: continue
            f=bm.faces.new((a[0],b[i],b[j])) if len(a)==1 else bm.faces.new((a[i],b[0],a[j])) if len(b)==1 else bm.faces.new((a[i],b[i],b[j],a[j])); f.material_index=mi; f.smooth=True
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces); me=bpy.data.meshes.new(ad); bm.to_mesh(me); bm.free(); [me.materials.append(m) for m in mats]; me.set_sharp_from_angle(angle=math.radians(kes)); o=bpy.data.objects.new(ad,me); bpy.context.scene.collection.objects.link(o); return o
def serit(P,kal,yuk,m,ad='serit',o=None):
    """Dik duran ince şerit (yay). P: Nx3 alt orta çizgi"""
    P=np.asarray(P,float); t=np.gradient(P,axis=0); t[:,2]*=0; t/=np.maximum(np.linalg.norm(t,axis=1)[:,None],1e-9); n=np.c_[-t[:,1],t[:,0],0*t[:,0]]*kal/2; U=np.array([0,0,yuk]); V=np.concatenate([P-n,P+n,P+n+U,P-n+U]); N_=len(P)
    if o is not None and len(o.data.vertices)==4*N_: o.data.vertices.foreach_set('co',V.ravel()); o.data.update(); return o
    F=[(a*N_+i,b*N_+i,b*N_+i+1,a*N_+i+1) for a,b in((0,1),(1,2),(2,3),(3,0)) for i in range(N_-1)]+[(0,N_,2*N_,3*N_),(N_-1,4*N_-1,3*N_-1,2*N_-1)]
    me=bpy.data.meshes.new(ad); me.from_pydata([tuple(v) for v in V],[],F); me.materials.append(m); me.polygons.foreach_set('use_smooth',[True]*len(F)); me.update(); me.set_sharp_from_angle(angle=math.radians(40))
    if o is not None: o.data=me; return o
    o=bpy.data.objects.new(ad,me); bpy.context.scene.collection.objects.link(o); return o
def bos_(ad,cocuk=(),loc=(0,0,0)):
    e=bpy.data.objects.new(ad,None); bpy.context.scene.collection.objects.link(e); e.location=loc
    for c in cocuk: c.parent=e
    return e
