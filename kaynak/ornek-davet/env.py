import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'/../ornek-panel')
from lib import *
# Zarf: yatay 3.2 x 2.24, tepeden bakış; kart dikey 2.0 x 2.9 (zarf dikey durur, ağzı üstte)
W,H=3.05,2.15   # zarf (dikey kart için kapak üstte; kart yan yatar değil, 2.9 x 2.0 yatay)
def leaf(name,L,wd,m,curl=.12):
    v=[];f=[];n=14;k=6
    for i in range(n+1):
        t=i/n; ww=wd*math.sin(math.pi*t**.85)**.8+.0005
        for j in range(k+1):
            q=j/k*2-1; v.append((L*t,q*ww/2,curl*L*(t*t*.7)+.10*wd*q*q-.02*wd))
    for i in range(n):
        for j in range(k): a=i*(k+1)+j; f.append((a,a+1,a+k+2,a+k+1))
    return mesh(name,v,f,m)
def olive(origin,ang,length,leafm,stemm,olivem,seed=1,z=.05,nl=11,par=None,lift=.12):
    random.seed(seed); pts=[]
    for i in range(12):
        t=i/11; a=ang+.35*math.sin(t*2.2)*(1 if seed%2 else -1)
        if i==0: p=Vector(origin)+Vector((0,0,z))
        else: p=pts[-1]+Vector((math.cos(a),math.sin(a),0))*length/11
        p=Vector((p.x,p.y,z+lift*math.sin(t*math.pi*.9))); pts.append(p)
    objs=[tube('st',pts,lambda t:.022*(1-t*.75),stemm,8)]
    for i in range(nl):
        t=(i+1.2)/(nl+1.2); k=min(10,int(t*11)); p=pts[k].lerp(pts[k+1],t*11-k); d=(pts[k+1]-pts[k]).normalized(); base=math.atan2(d.y,d.x)
        for sd in (-1,1):
            if random.random()<.06: continue
            l=leaf('leaf',random.uniform(.42,.62)*(1.1-.45*t),random.uniform(.105,.14),leafm[random.randrange(len(leafm))],random.uniform(-.05,.22))
            l.location=p; l.rotation_euler=(random.uniform(-.6,.6),random.uniform(-.35,.05),base+sd*random.uniform(.55,.95)); objs.append(l)
        if i in (2,5) or (i==8 and seed%2):
            r=random.uniform(.075,.092); a=base+random.choice((-1,1))*1.3; q=p+Vector((math.cos(a),math.sin(a),0))*.13; q.z=max(r*.95,p.z-.03)
            o=lathe('ol',[(.0004,-r*1.25)]+[(r*math.sin(math.pi*j/14),-r*1.25*math.cos(math.pi*j/14)) for j in range(1,14)]+[(.0004,r*1.25)],olivem,28,q); o.rotation_euler=(1.4,random.random(),a); objs.append(o)
            objs.append(tube('os',[p,(p+q)/2+Vector((0,0,.02)),q],.007,stemm,6))
    if par:
        for o in objs: o.parent=par
    return objs
def paper(name,c,bs=.25,rough=.82):
    m=mat(name,c,rough,Specular_IOR_Level=.25); bump(m,55,bs*.55,.006,detail=8); bump(m,340,bs,.0025,detail=3); return m
def patmat(m,gold=(.62,.40,.16),sc=1.45):
    nt=m.node_tree; p=nt.nodes['Principled BSDF']; tc=nt.nodes.new('ShaderNodeTexCoord'); mp=nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1/.62*1.0,1/.80,1)
    im=nt.nodes.new('ShaderNodeTexImage'); im.image=bpy.data.images.load('/home/user/w/b/pat.png'); im.image.colorspace_settings.name='Non-Color'
    nt.links.new(tc.outputs['UV'],mp.inputs[0]); nt.links.new(mp.outputs[0],im.inputs[0])
    mx=nt.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; c=p.inputs['Base Color'].default_value[:]
    a=[i for i in mx.inputs if i.type=='RGBA']; a[0].default_value=c; a[1].default_value=(*gold,1); nt.links.new(im.outputs[0],mx.inputs[0]); nt.links.new([o for o in mx.outputs if o.type=='RGBA'][0],p.inputs['Base Color'])
    mu=nt.nodes.new('ShaderNodeMath'); mu.operation='MULTIPLY'; mu.inputs[1].default_value=.85; nt.links.new(im.outputs[0],mu.inputs[0]); nt.links.new(mu.outputs[0],p.inputs['Metallic'])
    mr=nt.nodes.new('ShaderNodeMapRange'); mr.inputs['To Min'].default_value=.62; mr.inputs['To Max'].default_value=.34; nt.links.new(im.outputs[0],mr.inputs[0]); nt.links.new(mr.outputs[0],p.inputs['Roughness'])
def uvxy(o):
    me=o.data; uv=me.uv_layers.new(name='uv')
    for l in me.loops: v=me.vertices[l.vertex_index].co; uv.data[l.index].uv=(v.x,v.y)
def text(t,font,size,m,loc,par,ext=.0025):
    c=bpy.data.curves.new('t','FONT'); c.body=t; c.font=bpy.data.fonts.load(font); c.size=size; c.align_x='CENTER'; c.align_y='CENTER'; c.extrude=ext; c.resolution_u=8
    o=bpy.data.objects.new('t',c); bpy.context.scene.collection.objects.link(o); c.materials.append(m); o.location=loc; o.parent=par; return o
def build(w=1200,h=900,spp=32):
    s=reset(w,h,spp,world=(.80,.80,.82),ws=.36,look='AgX - High Contrast',exposure=.42)
    G={}
    linen=mat('linen',(.40,.325,.235),.9,Specular_IOR_Level=.12,Sheen_Weight=.25)
    nt=linen.node_tree; p=nt.nodes['Principled BSDF']
    # keten dokusu: iki yönlü dalga
    tc=nt.nodes.new('ShaderNodeTexCoord'); hs=[]
    for ax in ('X','Y'):
        wv=nt.nodes.new('ShaderNodeTexWave'); wv.bands_direction=ax; wv.inputs['Scale'].default_value=15.5; wv.inputs['Distortion'].default_value=1.1; wv.inputs['Detail'].default_value=2; wv.inputs['Detail Scale'].default_value=1.4
        nt.links.new(tc.outputs['Object'],wv.inputs['Vector']); hs.append(wv.outputs.get('Fac') or wv.outputs[1])
    ad=nt.nodes.new('ShaderNodeMath'); ad.operation='MAXIMUM'; nt.links.new(hs[0],ad.inputs[0]); nt.links.new(hs[1],ad.inputs[1])
    bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.38; bp.inputs['Distance'].default_value=.012; nt.links.new(ad.outputs[0],bp.inputs['Height']); nt.links.new(bp.outputs[0],p.inputs['Normal'])
    # kırışıklı örtü
    v=[];f=[];n=170;S=9.0
    for i in range(n+1):
        for j in range(n+1):
            x=(i/n-.5)*2*S*.75; y=(j/n-.5)*2*S*.62
            r=math.hypot(x*.8,y); k=min(1,max(0,(r-1.7)/2.2))
            z=.16*k*(noise.noise(Vector((x*.55+.3*y,y*.35,2.0)))+.45*noise.noise(Vector((x*1.3,y*.8+.5*x,5))))-.05*k
            v.append((x,y,z))
    for i in range(n):
        for j in range(n): a=i*(n+1)+j; f.append((a,a+n+1,a+n+2,a+1))
    mesh('cloth',v,f,linen)
    env=paper('env',(.76,.66,.52),.30); liner=mat('liner',(.105,.006,.016),.6,Specular_IOR_Level=.3); card=paper('card',(.87,.80,.69),.30); patmat(liner)
    gold=mat('gold',(.78,.52,.22),.26,1.0); bump(gold,90,.10,.004)
    G['mats']=(env,liner,card,gold)
    root=bpy.data.objects.new('root',None); s.collection.objects.link(root); G['root']=root
    T=.012
    # arka yaprak (altta)
    back=box('back',W,H,T,env,(0,0,T/2+.004),.004); back.parent=root
    linp=mesh('linb',[(-W/2+.05,-H/2+.05,T+.0065),(W/2-.05,-H/2+.05,T+.0065),(W/2-.05,H/2-.03,T+.0065),(-W/2+.05,H/2-.03,T+.0065)],[(0,1,2,3)],liner); linp.parent=root; uvxy(linp)
    # ön cepler: sol, sağ, alt üçgenler (kıvrık kenarlı)
    def panel(pts,z,m,nm,puff=.02):
        # yuvarlatılmış çokgen, hafif bombeli
        cx=sum(p[0] for p in pts)/len(pts); cy=sum(p[1] for p in pts)/len(pts)
        ring=[]; N=len(pts)
        for i in range(N):
            a=Vector(pts[i-1]);b=Vector(pts[i]);c=Vector(pts[(i+1)%N]); r=pts_r[i] if False else (.10 if i==rn else .012)
            u=(a-b).normalized();w_=(c-b).normalized(); A=b+u*r;C=b+w_*r
            for k in range(7): t=k/6; ring.append(A*(1-t)**2+b*2*t*(1-t)+C*t*t)
        # kenarları sıkça böl
        R=[]
        for i in range(len(ring)):
            a=ring[i];b=ring[(i+1)%len(ring)]; d=max(1,int((b-a).length/.08))
            for k in range(d): R.append(a.lerp(b,k/d))
        v=[];f=[];L=8
        for l in range(L+1):
            t=max(l/L,.04)
            for q in R:
                x=cx+(q.x-cx)*t; y=cy+(q.y-cy)*t; v.append((x,y,z+puff*(1-t**2.2)))
        M=len(R)
        for l in range(L):
            for i in range(M): f.append((l*M+i,l*M+(i+1)%M,(l+1)*M+(i+1)%M,(l+1)*M+i))
        f.append(tuple(range(M))[::-1])
        o=mesh(nm,v,f,m); sd=o.modifiers.new('s','SOLIDIFY'); sd.thickness=.010; sd.offset=1; o.parent=root; return o
    global rn
    hw,hh=W/2,H/2
    rn=1; panel([(-hw,-hh),(.10,-.02),(-hw,hh)],.056,env,'pl',.010)
    rn=1; panel([(hw,hh),(-.10,-.02),(hw,-hh)],.056,env,'pr',.010)
    rn=1; panel([(-hw,-hh),(0,.16),(hw,-hh)][::1],.070,env,'pb',.014)
    # kapak: üst kenardan menteşeli
    hinge=bpy.data.objects.new('hinge',None); s.collection.objects.link(hinge); hinge.parent=root; hinge.location=(0,hh,.054); G['hinge']=hinge
    def flap(z,m,ins,nm,offs):
        pts=[Vector((-hw+ins,0-ins*.35)),Vector((hw-ins,0-ins*.35)),Vector((0,-1.32+ins*1.5))]
        ring=[]
        for i in range(3):
            a=pts[i-1];b=pts[i];c=pts[(i+1)%3]; r=(.02,.02,.16)[i]; u=(a-b).normalized();w_=(c-b).normalized();A=b+u*r;C=b+w_*r
            for k in range(11): t=k/10; ring.append(A*(1-t)**2+b*2*t*(1-t)+C*t*t)
        R=[]
        for i in range(len(ring)):
            a=ring[i];b=ring[(i+1)%len(ring)]; d=max(1,int((b-a).length/.07))
            for k in range(d): R.append(a.lerp(b,k/d))
        v=[];f=[];L=10;cx,cy=0,-.45;M=len(R)
        for l in range(L+1):
            t=max(l/L,.04)
            for q in R: v.append((cx+(q.x-cx)*t,cy+(q.y-cy)*t,0))
        for l in range(L):
            for i in range(M): f.append((l*M+i,(l+1)*M+i,(l+1)*M+(i+1)%M,l*M+(i+1)%M))
        f.append(tuple(range(M)))
        o=mesh(nm,v,f,m); o.parent=hinge; uvxy(o)
        G.setdefault('flap',[]).append((o,[x[:] for x in v],offs))
        if offs>=0:
            sd=o.modifiers.new('s','SOLIDIFY'); sd.thickness=.011; sd.offset=0
        return o
    flap(0,env,0,'flap',.0); flap(0,liner,.075,'flapl',-.0095)
    # astar deseni: altın zeytin dalları (kabartma çizgiler) hem arka astarda hem kapakta
    G['orn']=[]
    # mühür
    wax=mat('wax',(.120,.004,.012),.33,Specular_IOR_Level=.6,Coat_Weight=.35,Coat_Roughness=.18,Subsurface_Weight=.12,Subsurface_Scale=.03); bump(wax,7,.10,.02)
    sr=.36; v=[];f=[];NA=220;NR=70
    import json
    HM=None
    try:
        im=np.load('/home/user/w/b/seal.npy'); HM=im
    except Exception: pass
    random.seed(3)
    ph=[random.uniform(0,6.28) for _ in range(6)]
    for i in range(NR+1):
        t=i/NR
        for j in range(NA):
            a=2*math.pi*j/NA
            R0=sr*(1+.045*math.sin(3*a+ph[0])+.03*math.sin(5*a+ph[1])+.018*math.sin(9*a+ph[2]))
            inner=.80
            if t<inner/1.0: r=t/inner*sr*.80; z=.035
            else:
                u=(t-inner)/(1-inner); r=sr*.80+(R0-sr*.80)*math.sin(u*math.pi/2)**.9; z=.035+.034*math.sin(min(1,u*1.55)*math.pi)**1 if u<.645 else .035*math.cos((u-.645)/.355*math.pi/2)
                if u<.645: z=.035+.030*math.sin(u/.645*math.pi)
            x=r*math.cos(a);y=r*math.sin(a)
            if HM is not None and t<=inner:
                n_=HM.shape[0]; ix=(x/(sr*.80)+1)/2*(n_-1); iy=(1-(y/(sr*.80)+1)/2)*(n_-1)
                z+=.020*float(HM[int(min(n_-1,max(0,iy))),int(min(n_-1,max(0,ix)))])
            v.append((x,y,z))
    for i in range(NR):
        for j in range(NA): f.append((i*NA+j,(i+1)*NA+j,(i+1)*NA+(j+1)%NA,i*NA+(j+1)%NA))
    seal=mesh('seal',v,f,wax); seal.parent=hinge; G['seal']=seal
    # kart
    cw,ch=2.72,1.86
    c=box('card',cw,ch,.014,card,(0,0,0),.006); c.parent=root; G['card']=c; G['cs']=(cw,ch)
    # altın varak kenar çizgisi kartta
    fr=[]
    for (x0,y0,x1,y1) in ((-1,-1,1,-1),(1,-1,1,1),(1,1,-1,1),(-1,1,-1,-1)):
        ix,iy=cw/2-.10,ch/2-.10; q=box('gl',abs(x1-x0)/2*2*ix+.007 if y0==y1 else .007,abs(y1-y0)/2*2*iy+.007 if x0==x1 else .007,.003,gold,((x0+x1)/2*ix,(y0+y1)/2*iy,.0075),0); q.parent=c
    ink=mat('ink',(.10,.006,.014),.5)
    F='/home/user/w/b/'
    text('Deniz & Arda',F+'imperial-script-latin.ttf',.62,gold,(0,.13,.0072),c)
    text('12 Haziran 2027',F+'eb-garamond-latin.ttf',.135,ink,(0,-.38,.0072),c,.001)
    root.rotation_euler=(0,0,math.radians(-4))
    lm=[mat('lf1',(.145,.185,.085),.50,Subsurface_Weight=.1,Subsurface_Scale=.02),mat('lf2',(.20,.235,.125),.55),mat('lf3',(.30,.33,.22),.62)]
    sm=mat('stem',(.21,.15,.08),.7); om=mat('olive',(.060,.055,.022),.26,Coat_Weight=.4,Coat_Roughness=.2)
    tall=h>w; G['tall']=tall
    if tall:
        olive((-1.25,-2.75,0),.62,2.5,lm,sm,om,1,.07); olive((1.95,3.05,0),-2.80,1.9,lm,sm,om,2,.07)
    else:
        olive((-2.75,-2.05,0),1.10,2.5,lm,sm,om,1,.09); None
    # güneş + yaprak gölgesi
    sun=bpy.data.lights.new('sun','SUN'); sun.energy=5.0; sun.angle=math.radians(1.6); sun.color=(1,.84,.64)
    so=bpy.data.objects.new('sun',sun); s.collection.objects.link(so); d=Vector((.62,-.42,-.66)); so.rotation_euler=d.to_track_quat('-Z','Y').to_euler(); G['sun']=so
    # gölge dalları kadraj dışında, ışığın önünde
    gob=bpy.data.objects.new('gobo',None); s.collection.objects.link(gob); G['gobo']=gob
    k=7.0; o0=-d.normalized()*k
    for sd,(ox,oy,an,le) in enumerate(((-1.9,2.7,-.75,3.4),(1.5,3.0,-1.5,2.6),(3.2,1.9,-2.2,2.8),(-3.6,.6,-.2,2.6))):
        for o in olive((ox,oy,0),an,le,lm,sm,om,5+sd,0,13,gob): o.visible_camera=False; o.scale=(1.5,1.5,1.5) if o.name.startswith('leaf') else (1,1,1); o.visible_glossy=False
    gob.location=o0
    area((-3,4,5),(0,0,0),4,60,(.80,.90,1))
    cc=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',cc); s.collection.objects.link(co); s.camera=co; cc.lens=70; co.location=(0,-.03,9.8) if not tall else (0,.05,9.8); cc.sensor_fit='HORIZONTAL'; cc.lens=59 if not tall else 98; G['cam']=co
    return s,G
def setflap(G,a):
    """a: 0 kapalı, 1 tam açık (180°)"""
    th=a*math.pi*.984
    b=.55*math.sin(a*math.pi)  # kâğıdın esnemesi
    for o,v,off in G['flap']:
        for i,p in enumerate(v):
            y=-p[1]   # menteşeden uzaklık
            z0=.034
            ang=th-b*(y/1.32)*.9
            # yay boyunca: basitçe yerel eğim
            yy=0;zz=0;n=6
            for k in range(n):
                q=(k+.5)/n*y/1.32; g=th-b*q*1.3; yy+=-math.cos(g)*y/n; zz+=math.sin(g)*y/n
            nx=Vector((0,math.sin(th-b*y/1.32),math.cos(th-b*y/1.32)))
            pp=Vector((p[0],yy,zz+z0*(1-a)+.004))+nx*off
            o.data.vertices[i].co=pp
        o.data.update()
    # mühür kapağın ucunda
    y=1.13; yy=zz=0
    for k in range(12):
        q=(k+.5)/12*y/1.32; g=th-b*q*1.3; yy+=-math.cos(g)*y/12; zz+=math.sin(g)*y/12
    g=th-b*y/1.32; nx=Vector((0,math.sin(g),math.cos(g)))
    s=G['seal']; s.location=Vector((0,yy,zz+.044*(1-a)+.004))+nx*.006; s.rotation_euler=(-g,0,math.radians(8))
def setcard(G,x):
    c=G['card']; a=ease(x/.5); b=ease((x-.40)/.60); up=1.5 if G['tall'] else 1.95; zt=7.25 if G['tall'] else 5.75
    c.location=(0,-.02+up*a*(1-ease((x-.42)/.45)),.040+.012*min(1,a*4)+.055*a+ zt*b**1.35); c.rotation_euler=(.062*min(1,a*2)*(1-b)+.12*math.sin(min(1,b*1.6)*math.pi),0,math.radians(4)*b)
A_FLAP=22; A_KART=30; SON=A_FLAP+A_KART-6
def frame(G,f):
    t=f/A_FLAP; t=max(0,min(1,t)); 
    setflap(G,ease(t)*.999); setcard(G,max(0,min(1,(f-A_FLAP+6)/A_KART)))
    G['gobo'].rotation_euler=(0,0,.012*math.sin(f*.12))
def txt(G):
    from bpy_extras.object_utils import world_to_camera_view as W2
    bpy.context.view_layer.update(); s=bpy.context.scene; out=[]
    for x,y in ((-1.0,-.52),(1.0,-.52),(1.0,-1.0),(-1.0,-1.0)):
        q=W2(s,G['cam'],G['root'].matrix_world@Vector((x,y,.07))); out.append((round(q.x,5),round(1-q.y,5)))
    q=W2(s,G['cam'],G['root'].matrix_world@Vector((0,-.06,.09))); return dict(ad=out,muhur=(round(q.x,5),round(1-q.y,5)))
if __name__=='__main__':
    m=sys.argv[1]
    w,h=[int(q) for q in sys.argv[2].split('x')]
    s,G=build(w,h,int(sys.argv[3]))
    if m=='test':
        for q in sys.argv[4:]: frame(G,int(q)); render(f'/home/user/w/b/out/e{sys.argv[2]}_{int(q):02d}.png')
        print('SON',SON,txt(G))
    if m=='job':
        s.cycles.adaptive_threshold=.04
        import os,json
        O=f'/home/user/w/b/env_{sys.argv[4]}/'; os.makedirs(O,exist_ok=True); json.dump(txt(G),open(O+'yer.json','w'))
        for f in range(SON+1):
            if os.path.exists(f'{O}f{f:03d}.png'): continue
            frame(G,f); render(f'{O}f{f:03d}.png')
