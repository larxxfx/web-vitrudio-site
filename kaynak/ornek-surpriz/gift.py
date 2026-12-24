import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'/../ornek-panel')
from lib import *
import lib
W=2.0; H=1.32; LH=.36; T=.035; LW=W+.09
RW=.27
def fade(m,c,r0,r1):
    nt=m.node_tree; p=nt.nodes['Principled BSDF']; out=[n for n in nt.nodes if n.type=='OUTPUT_MATERIAL'][0]
    g=nt.nodes.new('ShaderNodeNewGeometry'); ln=nt.nodes.new('ShaderNodeVectorMath'); ln.operation='LENGTH'; nt.links.new(g.outputs['Position'],ln.inputs[0])
    mr=nt.nodes.new('ShaderNodeMapRange'); mr.interpolation_type='SMOOTHERSTEP'; mr.inputs['From Min'].default_value=r0; mr.inputs['From Max'].default_value=r1; nt.links.new(ln.outputs['Value'],mr.inputs['Value'])
    e=nt.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value=(*c,1); mx=nt.nodes.new('ShaderNodeMixShader')
    nt.links.new(mr.outputs[0],mx.inputs[0]); nt.links.new(p.outputs[0],mx.inputs[1]); nt.links.new(e.outputs[0],mx.inputs[2]); nt.links.new(mx.outputs[0],out.inputs[0])
def build(w=960,h=960,spp=48,blur=False):
    s=reset(w,h,spp,world=(.0125,.0030,.0052),ws=1.0,blur=blur)
    G={}
    paper=mat('paper',(.150,.008,.022),.52,Specular_IOR_Level=.45,Coat_Weight=.12,Coat_Roughness=.35); bump(paper,420,.10,.004); bump(paper,38,.05,.01)
    inner=mat('inner',(.56,.37,.18),.36,.85); bump(inner,300,.08,.003)
    satin=mat('satin',(.78,.52,.25),.30,.25,Anisotropic=.65,Sheen_Weight=.25,Sheen_Roughness=.3,Specular_IOR_Level=.7); bump(satin,260,.05,.002,stretch=(1,1,1))
    G['satin']=satin
    floor=mat('floor',(.060,.011,.019),.50,Specular_IOR_Level=.22); bump(floor,6,.03,.02)
    BGC=(.0125,.0030,.0052)
    fade(floor,BGC,1.7,4.0); G['lights']=[]
    # zemin
    N=8; mesh('floor',[(-30,-30,0),(30,-30,0),(30,30,0),(-30,30,0)],[(0,1,2,3)],floor)
    root=bpy.data.objects.new('root',None); s.collection.objects.link(root); G['root']=root
    base=box('base',W,W,T,paper,(0,0,T/2),.006); base.parent=root
    G['sides']=[]
    for i in range(4):
        piv=bpy.data.objects.new('piv',None); s.collection.objects.link(piv); piv.parent=root
        a=i*math.pi/2; piv.location=(math.cos(a)*(W/2-T/2),math.sin(a)*(W/2-T/2),T); piv.rotation_euler=(0,0,a)
        hinge=bpy.data.objects.new('h',None); s.collection.objects.link(hinge); hinge.parent=piv
        wd=W if i%2==0 else W-2*T
        o=box('side',T*.6,wd,H-T,paper,(T*.2,0,(H-T)/2),.005); o.parent=hinge
        q=box('sidein',T*.4,wd-.02,H-T-.02,inner,(-T*.28,0,(H-T)/2),.004); q.parent=hinge
        G['sides'].append(hinge)
    lid=bpy.data.objects.new('lid',None); s.collection.objects.link(lid); lid.parent=root; lid.location=(0,0,H-LH+.02); G['lid']=lid
    top=box('lt',LW,LW,T,paper,(0,0,LH-T/2),.012); top.parent=lid
    for i in range(4):
        a=i*math.pi/2; wd=LW if i%2==0 else LW-2*T
        o=box('ls',T,wd,LH-.01,paper,(math.cos(a)*(LW/2-T/2),math.sin(a)*(LW/2-T/2),(LH-.01)/2),.008); o.rotation_euler=(0,0,a); o.parent=lid
    li=box('li',LW-2*T-.01,LW-2*T-.01,.01,inner,(0,0,LH-T-.006),0); li.parent=lid
    G['ribbon']=[]
    root.rotation_euler=(0,0,math.radians(-31))
    cake(G)
    # ışık
    G['lights']=[(area((-4.2,-3.4,5.4),(0,0,.8),2.6,330,(1,.86,.70)),330),
     (area((4.6,2.6,3.6),(0,0,.9),1.6,260,(1,.62,.42)),260),
     (area((-1.5,5,3.2),(0,0,.8),2.5,150,(1,.45,.45)),150),
     (area((1.8,-5.5,2.6),(0,0,.8),3.0,45,(1,.80,.72)),45)]
    c=cam((0,-9.6,4.15),(0,0,.86),58); G['cam']=c
    tag(G); confetti(G)
    return s,G
def tag(G):
    s=bpy.context.scene
    card=mat('card',(.80,.72,.58),.75); bump(card,150,.18,.004)
    t=bpy.data.objects.new('tag',None); s.collection.objects.link(t); G['tag']=t
    w,h=1.02,.60; c=.13
    pts=[(-w/2,-h/2),(w/2,-h/2),(w/2,h/2),(-w/2+c,h/2),(-w/2,h/2-c*0),][:3]+[(-w/2,h/2)]
    # köşesi kırık etiket
    pts=[(-w/2+c,-h/2),(w/2,-h/2),(w/2,h/2),(-w/2+c,h/2),(-w/2,h/2-c*1.1),(-w/2,-h/2+c*1.1)]
    v=[(x,y,0) for x,y in pts]+[(x,y,.012) for x,y in pts]; n=len(pts)
    f=[tuple(range(n))[::-1],tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]
    o=mesh('tagm',v,f,card,smooth=False); o.parent=t
    gm=bpy.data.materials.get('gold')
    r=lathe('eye',[(.030,.012),(.050,.012),(.052,.018),(.045,.021),(.030,.018)],gm,32,(-w/2+.10,0,0)); r.parent=t
    hole=lathe('hole',[(0,.0125),(.031,.0125)],mat('hole',(.03,.004,.008),.9),24,(-w/2+.10,0,0)); hole.parent=t
    cord=tube('cord',smooth_path([(-w/2+.10,0,.02),(-w/2-.02,.05,.05),(-w/2-.10,.22,.03),(-w/2-.02,.44,.08),(-w/2+.12,.56,.10)],40),.008,gm,8); cord.parent=t
    G['tagsize']=(w,h)
    # kutunun önünde, yere yaslı
    t.location=(.10,-1.78,.045); t.rotation_euler=(math.radians(17),0,math.radians(-6)); G['tag0']=(t.location.copy(),t.rotation_euler.copy())
def tagpose(G,v):
    t=G['tag']; l,r=G['tag0']; x=ei(v)
    t.location=l+Vector((.9*x,-6.0*x,.25*math.sin(min(1,v*1.6)*math.pi)*.6)); t.rotation_euler=(r.x+.5*x,.25*x,r.z+1.3*x)
    for c in t.children: c.hide_render=v>=.999
def tagcorners(G):
    from bpy_extras.object_utils import world_to_camera_view as W2
    bpy.context.view_layer.update(); w,h=G['tagsize']; s=bpy.context.scene; out=[]
    for x,y in ((-w/2+.20,h/2-.05),(w/2-.04,h/2-.05),(w/2-.04,-h/2+.05),(-w/2+.20,-h/2+.05)):
        q=W2(s,G['cam'],G['tag'].matrix_world@Vector((x,y,.013))); out.append((round(q.x,5),round(1-q.y,5)))
    return out
def confetti(G,n=110):
    random.seed(11); G['conf']=[]
    M=[mat('foil1',(.85,.58,.24),.22,1.0),mat('foil2',(.72,.12,.16),.3,.8),mat('foil3',(.88,.80,.68),.35,.3)]
    for i in range(n):
        w=random.uniform(.030,.055); m=M[i%3 if i%5 else 0]
        if i%4==0: o=mesh('cf',[(-w*1.7,-w*.35,0),(w*1.7,-w*.35,0),(w*1.7,w*.35,.012),(-w*1.7,w*.35,.0)],[(0,1,2,3)],m,smooth=False)
        else:
            k=12; o=mesh('cf',[(w*.8*math.cos(2*math.pi*j/k),w*.8*math.sin(2*math.pi*j/k),.006*math.sin(j)) for j in range(k)],[tuple(range(k))],m)
        a=random.uniform(0,2*math.pi); sp=random.uniform(.6,3.2); vz=random.uniform(3.6,7.2)
        G['conf'].append((o,(random.uniform(-.5,.5),random.uniform(-.5,.5),.9),(math.cos(a)*sp,math.sin(a)*sp*.95,vz),[random.uniform(-9,9) for _ in range(3)],random.random()*.10,random.uniform(0,6)))
def confpose(G,t):
    for o,p,v,w,d,ph in G['conf']:
        q=t-d
        if q<=0 or t<=0: o.hide_render=True; continue
        o.hide_render=False
        g=9.5; k=1.15
        # hava direnci
        def at(q):
            e=(1-math.exp(-k*q))/k
            return p[0]+v[0]*e+.05*math.sin(ph+q*7),p[1]+v[1]*e+.05*math.cos(ph+q*6),p[2]+(v[2]+g/k)*e-g*q/k
        x,y,z=at(q); r=math.hypot(x,y)
        fl=.010
        # pastanın içinden geçmesin
        if z<=fl:
            lo,hi=0,q
            for _ in range(22):
                mid=(lo+hi)/2
                if at(mid)[2]>fl: lo=mid
                else: hi=mid
            q=lo; x,y,_z=at(q); r=math.hypot(x,y); z=fl+.004*(ph%1)
            if r<.98: f_=(.98+.25*(ph%1))/max(r,.01); x*=f_; y*=f_
            A=math.radians(31); bx,by=x*math.cos(A)-y*math.sin(A),x*math.sin(A)+y*math.cos(A); on=(abs(bx)<1 and abs(by)<2.34) or (abs(by)<1 and abs(bx)<2.34); o.location=(x,y,z+(.052 if on else 0)); o.rotation_euler=(.12*math.sin(ph),.12*math.cos(ph),w[2]*q); continue
        o.location=(x,y,z); o.rotation_euler=(w[0]*q,w[1]*q,w[2]*q)
def cake(G):
    s=bpy.context.scene; col=bpy.data.objects.new('cake',None); s.collection.objects.link(col); col.parent=G['root']; G['cake']=col
    icing=mat('icing',(.86,.76,.64),.42,Subsurface_Weight=.35,Subsurface_Scale=.05,Subsurface_Radius=(1,.5,.3)); bump(icing,14,.10,.02)
    gold=mat('gold',(.83,.55,.22),.28,1.0); bump(gold,60,.1,.01)
    wax=mat('wax',(.90,.80,.62),.38,Subsurface_Weight=.5,Subsurface_Scale=.05)
    berry=mat('berry',(.22,.004,.012),.16,Subsurface_Weight=.3,Subsurface_Scale=.04,Coat_Weight=.6,Coat_Roughness=.06)
    stem=mat('stem',(.16,.20,.05),.5)
    R=.66; h0=.09; h1=.80
    b=lathe('board',[(0,.045),(.80,.045),(.815,.055),(.815,.075),(.80,.085),(0,.085)],gold,128); b.parent=col
    prof=[(0,h1),(R*.6,h1),(R-.05,h1-.002),(R-.015,h1-.014),(R,h1-.045)]+[(R+.004*math.sin(j*1.35),h1-.045-(h1-h0-.05)*j/40) for j in range(1,41)]+[(R,h0)]
    def fn(a,r,z,j): return r*(1+.0035*math.sin(3*a+z*9)+.002*math.sin(11*a-z*25)),z+(.004*math.sin(5*a) if j<3 else 0)
    c=lathe('icing',prof[::-1],icing,160,fn=fn); c.parent=col
    # krema damlaları: üst kenar
    def shell(ang,r,z,sc,tw):
        v=[];f=[];n=40;k=14
        for j in range(k):
            t=j/(k-1); rad=(math.sin(min(1,t*1.9+.25)*math.pi/2)*(1-t)**.72)*.115*sc+.0004
            for i in range(n):
                a=2*math.pi*i/n; rr=rad*(1+.20*math.cos(6*(a+t*2.1*tw))); v.append((rr*math.cos(a),rr*math.sin(a),t*.16*sc))
        for j in range(k-1):
            for i in range(n): f.append((j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i))
        o=mesh('shell',v,f,icing); o.location=(r*math.cos(ang),r*math.sin(ang),z); o.rotation_euler=(random.uniform(-.1,.1),random.uniform(-.1,.1),random.random()*6); o.parent=col
    random.seed(4)
    n=16
    for i in range(n): shell(2*math.pi*i/n,R-.115,h1-.012,1.0+random.uniform(-.04,.04),1)
    nb=26
    for i in range(nb): shell(2*math.pi*i/nb,R+.035,h0-.005,.62,1)
    # vişneler
    for i in range(0,n,2):
        a=2*math.pi*(i+.5)/n; r=R-.20
        x,y=r*math.cos(a),r*math.sin(a)
        o=lathe('berry',[(.0005,-.062)]+[(.068*math.sin(t)*(1-.05*math.cos(t)),-.064*math.cos(t)-(.016*math.exp(-((math.pi-t)/.35)**2))) for t in [math.pi*k/16 for k in range(1,16)]]+[(.0005,.046)],berry,32,(x,y,h1+.058)); o.parent=col; o.rotation_euler=(random.uniform(-.4,.4),random.uniform(-.4,.4),0)
        q=tube('stem',smooth_path([(x,y,h1+.10),(x+.015,y+.01,h1+.17),(x+random.uniform(-.05,.05),y+.03,h1+.25)],10),lambda t:.0045+.003*t**4,stem,8); q.parent=col
    # mumlar
    G['flames']=[];G['cand']=[]
    P=[(0,0)]+[(.27*math.cos(a),.27*math.sin(a)) for a in [math.radians(x) for x in (31+45,31+135,31+225,31+315)]]
    wick=mat('wick',(.02,.015,.012),.9)
    fm=bpy.data.materials.new('flame'); fm.use_nodes=True; nt=fm.node_tree; nt.nodes.clear()
    out=nt.nodes.new('ShaderNodeOutputMaterial'); mx=nt.nodes.new('ShaderNodeMixShader'); tr=nt.nodes.new('ShaderNodeBsdfTransparent'); em=nt.nodes.new('ShaderNodeEmission')
    lw=nt.nodes.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value=.35; tc=nt.nodes.new('ShaderNodeTexCoord'); sp=nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(tc.outputs['Generated'],sp.inputs[0])
    cr=nt.nodes.new('ShaderNodeValToRGB'); e=cr.color_ramp.elements; e[0].position=0; e[0].color=(.12,.18,.9,1); e[1].position=1; e[1].color=(1,.32,.05,1)
    for p,cc in ((.16,(.9,.35,.12,1)),(.36,(1,.62,.22,1)),(.7,(1,.52,.14,1))): x=cr.color_ramp.elements.new(p); x.color=cc
    nt.links.new(sp.outputs[2],cr.inputs[0]); nt.links.new(cr.outputs[0],em.inputs[0])
    st=nt.nodes.new('ShaderNodeValToRGB'); st.color_ramp.elements[0].color=(.05,.05,.05,1); st.color_ramp.elements[1].position=.45; st.color_ramp.elements[1].color=(1,1,1,1)
    nt.links.new(sp.outputs[2],st.inputs[0]); mu=nt.nodes.new('ShaderNodeMath'); mu.operation='MULTIPLY'; mu.inputs[1].default_value=4.2; nt.links.new(st.outputs[0],mu.inputs[0]); nt.links.new(mu.outputs[0],em.inputs[1])
    pw=nt.nodes.new('ShaderNodeMath'); pw.operation='POWER'; pw.inputs[1].default_value=.8; nt.links.new(lw.outputs['Facing'],pw.inputs[0])
    nt.links.new(pw.outputs[0],mx.inputs[0]); nt.links.new(em.outputs[0],mx.inputs[1]); nt.links.new(tr.outputs[0],mx.inputs[2]); nt.links.new(mx.outputs[0],out.inputs[0])
    for i,(x,y) in enumerate(P):
        hh=.375 if i==0 else .315
        z=h1-.03
        o=lathe('candle',[(0,0),(.026,0),(.026,hh-.012),(.024,hh-.003),(.018,hh),(.008,hh-.008),(0,hh-.008)],wax,32,(x,y,z)); o.parent=col
        # sarmal altın şerit
        q=tube('spiral',[(x+.0268*math.cos(t),y+.0268*math.sin(t),z+.02+(hh-.05)*t/(7*math.pi)) for t in [7*math.pi*k/160 for k in range(161)]],.0045,gold,6); q.parent=col
        k=tube('wick',[(x,y,z+hh-.01),(x+.002,y,z+hh+.02),(x+.007,y,z+hh+.045)],.0035,wick,6); k.parent=col
        prof=[(.0004,0)]+[(.036*(math.sin(math.pi*t**.62))**1.15*(1-.25*t),.17*t) for t in [j/20 for j in range(1,20)]]+[(.0004,.17)]
        fl=lathe('flame',prof,fm,32,(x+.004,y,z+hh+.012)); fl.parent=col; fl.visible_shadow=False
        pl=point((x+.004,y,z+hh+.10),2.2,(1,.50,.17),.035); pl.parent=col
        G['flames'].append((fl,pl)); G['cand'].append((x,y,z+hh+.09))
def flames(G,level,fr=0):
    """level: mum başına 0..1"""
    for i,(f,p) in enumerate(G['flames']):
        L=level[i] if isinstance(level,(list,tuple)) else level
        a=fr*1.9+i*2.1
        k=1+.10*math.sin(a)+.05*math.sin(2.7*a)
        f.hide_render=L<=.02; f.scale=(max(.05,L)**.5*(1-.04*math.sin(a)),max(.05,L)**.5,max(.05,L)*k)
        f.rotation_euler=(.05*math.sin(a*.8+i),.09*math.sin(a*.6+1.3*i),0)
        p.data.energy=5.0*L*(1+.12*math.sin(a)); p.hide_render=L<=.02
def clear_ribbon(G):
    for o in G['ribbon']:
        me=o.data; bpy.data.objects.remove(o); bpy.data.meshes.remove(me)
    G['ribbon']=[]
ZT=H+.02+.006   # kapak üstü
def bow(G,u):
    """u 0..1: fiyonk çözülür. yerel koordinat: kutu"""
    clear_ribbon(G); m=G['satin']; R=G['ribbon']; root=G['root']
    def add(o): o.parent=root; R.append(o); return o
    e=LW/2+.008; r=.02
    slack=ease((u-.72)/.28)
    # haç bandı
    for ax in (0,1):
        X=lambda a,z:(a,0,z) if ax==0 else (0,a,z)
        lift=.0+.05*slack
        P=[X(-e-.0,.03),X(-e,.4),X(-e,ZT-.10),X(-e+.004,ZT-.02),X(-e+.03,ZT+.004+ax*.006)]
        P+= [X(-e*.6,ZT+.006+ax*.006+lift*.4),X(0,ZT+.012+ax*.006+lift),X(e*.6,ZT+.006+ax*.006+lift*.5)]
        P+= [X(e-.03,ZT+.004+ax*.006),X(e-.004,ZT-.02),X(e,ZT-.10),X(e,.4),X(e,.03)]
        pp=smooth_path(P,120)
        add(strip('band',pp,(0,1,0) if ax==0 else (1,0,0),RW,m,cup=.02))
    # fiyonk: kutu köşegenine göre kameraya dönük; yerel açı
    A=math.radians(31); ca,sa=math.cos(A),math.sin(A)
    def L(x,y,z): return Vector((x*ca-y*sa,x*sa+y*ca,z))   # x: ekranda sağ, y: içeri
    zc=ZT+.05
    k=1-ease(u/.74); 
    for sgn in (-1,1):
        kk=max(.0,k if sgn<0 else 1-ease(u/.62))
        if kk>.03:
            q=kk**.8
            P=[L(sgn*.03,.02,zc+.03),L(sgn*.26*q,-.02,zc+.24*q),L(sgn*.60*q,-.05,zc+.40*q),L(sgn*.88*q,-.07,zc+.30*q),L(sgn*.86*q,-.08,zc+.08*q),L(sgn*.55*q,-.04,zc-.005+.02*q),L(sgn*.24*q,-.01,zc+.01),L(sgn*.03,0,zc)]
            n=90; pp=smooth_path(P,n)
            wd=[L(-.18*sgn*math.sin(math.pi*i/(n-1)),1,.35*math.cos(math.pi*i/(n-1)))-L(0,0,0) for i in range(n)]
            add(strip('loop',pp,wd,lambda t:RW*(.42+.75*math.sin(math.pi*min(1,max(0,t)))**.7)*(.6+.4*q),m,cup=.10))
        # kuyruklar uzar
        ext=(1-kk)
        # kenardan aşağı: E kenar noktası, nn yüzün dışa bakanı, ed kenar yönü
        if sgn>0: E_=(.74,-.795); nn=(.857,-.515); ed=(.515,.857)
        else: E_=(-.50,-.918); nn=(-.515,-.857); ed=(-.857,.515)
        dn=.42+.62*ext+(.10 if sgn<0 else 0); zt=ZT+.02
        e=lambda k,z,s=0:L(E_[0]+nn[0]*k+ed[0]*s,E_[1]+nn[1]*k+ed[1]*s,z)
        P=[L(0,0,zc+.02),L(E_[0]*.30,E_[1]*.30,zc+.075),L(E_[0]*.62,E_[1]*.62,zc+.015),L(E_[0]*.88,E_[1]*.88,zc+.02),e(.035,zt-.015),e(.075,zt-.16),e(.055+.05*ext,zt-.16-dn*.45,-.03),e(.10+.16*ext,zt-.16-dn,.05)]
        if ext>.3: P.append(e(.16+.42*ext,max(.03,zt-.22-dn-.25*ext),.06))
        n=130; pp=smooth_path(P,n)
        wd0=L(ed[0],ed[1],0)*(1 if sgn>0 else -1)
        wd=[wd0+L(nn[0],nn[1],0)*(.22*math.sin(i*.065+sgn)*(i/n))+L(0,0,.10*math.sin(i*.05)*(1 if i<n*.5 else 0)) for i in range(n)]
        o=add(strip('tail',pp,wd,lambda t:RW*(.55+.45*min(1,t*4)),m,cup=.05))
        me=o.data; nv=7; N=len(pp); T_=(pp[-1]-pp[-4]).normalized(); B=16
        for j in range(nv):
            q_=abs(j/(nv-1)*2-1)
            for b_ in range(B): me.vertices[(N-1-b_)*nv+j].co+= -T_*(1-q_)*.11*(1-b_/B)
    # düğüm
    kn=1-ease((u-.6)/.3)
    if kn>.02:
        pr=[]
        n=40
        pp=[L(0,-.085*math.cos(2*math.pi*i/n)*(1+.5*(1-kn)),zc+.045+.082*math.sin(2*math.pi*i/n)*kn) for i in range(n+1)]
        add(strip('knot',pp,L(1,0,0)-L(0,0,0),RW*.62*(1+.4*(1-kn)),m,cup=-.18,thick=.012))
def pose(G,lid=0,fall=0):
    """lid 0..1 yukarı; fall 0..1 yanlar açılır"""
    l=G['lid']; t=lid
    l.location=(0-.5*ei(t),.6*ei(t),H-LH+.02+5.2*(t**2.1)); l.rotation_euler=(-.35*ease(t*1.3),.22*ease(t*1.2),.2*t)
    l.hide_render=False
    for c in l.children: c.hide_render=t>=.999
    for i,h in enumerate(G['sides']):
        x=max(0,min(1,(fall-.05*i)/.85))
        # sönümlü düşüş
        if x<.62: a=(x/.62)**2.2
        else:
            y=(x-.62)/.38; a=1-abs(math.sin(y*math.pi*1.5))*.075*(1-y)**1.6
        h.rotation_euler=(0,a*math.radians(90.0),0)
def slide(G,v):
    """çözülen kurdele kendi izi üzerinden öne kayıp çıkar"""
    x=ei(v)*.55+.45*v*v
    for k,o in enumerate(G['ribbon']):
        me=o.data; nv=7; N=len(me.vertices)//nv
        co=[me.vertices[i].co.copy() for i in range(N*nv)]
        C=[co[i*nv+3] for i in range(N)]
        A=math.radians(31); ca,sa=math.cos(A),math.sin(A)
        # iz: öndeki uç hangi tarafta
        def sc(p): X=p.x*ca+p.y*sa; Y=-p.x*sa+p.y*ca; return Y
        if sc(C[0])<sc(C[-1]): C=C[::-1]; co=[co[(N-1-i)*nv+j] for i in range(N) for j in range(nv)]
        end=C[-1]; X=end.x*ca+end.y*sa; Y=-end.x*sa+end.y*ca
        def L(a,b,z): return Vector((a*ca-b*sa,a*sa+b*ca,z))
        ext=[L(X*(1+.1*q)+.12*math.sin(q*1.3+k),Y-.10-q*.55,max(.02,end.z*(1-min(1,q*2.2))+.02+.03*abs(math.sin(q*1.7+k)))) for q in [j*.25 for j in range(1,60)]]
        # iz + genişlik vektörü
        W=[(co[i*nv+6]-co[i*nv])/2 for i in range(N)]
        TR=C+ext; wl=W[-1].length; fw=L(1,0,0).normalized()*wl
        WW=W+[W[-1].lerp(fw,min(1,(j+1)/6)).normalized()*wl for j in range(len(ext))]
        S=[0]
        for i in range(1,len(TR)): S.append(S[-1]+(TR[i]-TR[i-1]).length)
        sh=x*(S[N-1]+4.2+.5*k)
        def at(d):
            d=min(d,S[-1]-1e-4)
            import bisect; i=max(0,bisect.bisect(S,d)-1); f=(d-S[i])/max(1e-6,S[i+1]-S[i]); return TR[i].lerp(TR[i+1],f),WW[i].lerp(WW[i+1],f)
        for i in range(N):
            p,wv=at(S[i]+sh); tail=(1-i/(N-1))
            p=p+Vector((0,0,1))*(.16*tail*math.sin(min(1,v*1.3)*math.pi)+.03*math.sin(i*.12-v*9)*min(1,v*4)*min(1,sh))
            for j in range(nv): me.vertices[i*nv+j].co=p+wv*(j/3-1)
        me.update()
        o.hide_render=v>=.999
# ---- zaman çizelgesi
N1,N2=26,16           # çözülme, kayma
NL,NF=14,18           # kapak, yanlar
F_SL=N1; F_LID=N1+N2-5; F_FALL=F_LID+7; F_END=F_FALL+NF+10
def frame(G,f):
    s=bpy.context.scene
    if f<N1: bow(G,f/(N1-1)); tagpose(G,0)
    else:
        v=(f-N1+1)/N2
        bow(G,1); 
        if v<1: slide(G,v)
        else: clear_ribbon(G)
        tagpose(G,min(1,v*1.15))
    l=max(0,min(1,(f-F_LID)/NL)); fa=max(0,min(1,(f-F_FALL)/NF))
    pose(G,l,fa); confpose(G,(f-F_LID-2)/24*1.18)
    flames(G,max(0,min(1,(f-F_LID-2)/3)),f)
    d=ease((f-F_LID)/16)
    for o,e in G['lights']: o.data.energy=e*(1-.66*d)
    c=ease((f-F_LID-2)/(F_END-F_LID-3)); a=Vector((0,-9.6,4.15)); b=Vector((0,-7.35,3.05)); p=a.lerp(b,c); lk=Vector((0,0,.86)).lerp(Vector((0,0,.80)),c)
    G['cam'].location=p; G['cam'].rotation_euler=(lk-p).to_track_quat('-Z','Y').to_euler()
if __name__=='__main__':
    import time
    mode=sys.argv[1]
    if mode=='test':
        s,G=build(*[int(x) for x in sys.argv[2].split('x')],int(sys.argv[3]))
        for f in [int(x) for x in sys.argv[4:]]:
            frame(G,f); render(f'/home/user/w/b/out/t{f:03d}.png')
        print('END',F_LID,F_FALL,F_END,tagcorners(G))
    if mode=='job':
        import json,time,os
        what=sys.argv[2]; O='/home/user/w/b/gift/'; os.makedirs(O,exist_ok=True)
        s,G=build(1200,900,22 if what=='anim' else 26 if what=='mum' else 64); s.cycles.adaptive_threshold=.04 if what!='son' else .015
        if what=='anim':
            a,b=int(sys.argv[3]),int(sys.argv[4]); T={}
            for f in range(a,b): frame(G,f); T[f]=tagcorners(G); render(f'{O}f{f:03d}.png')
            json.dump(T,open(f'{O}tag_{a}.json','w'))
        if what=='mum':
            for m_ in range(32):
                frame(G,F_END); flames(G,[1 if m_>>i&1 else 0 for i in range(5)],F_END); render(f'{O}m{m_:02d}.png')
            for k in range(1,6): frame(G,F_END); flames(G,1,F_END+k*1.3); render(f'{O}a{k}.png')
            from bpy_extras.object_utils import world_to_camera_view as W2
            bpy.context.view_layer.update(); mw=G['cake'].matrix_world
            json.dump([[round(q.x,5),round(1-q.y,5)] for q in [W2(s,G['cam'],mw@Vector(p)) for p in G['cand']]],open(O+'mum.json','w'))
        if what=='son':
            s.render.resolution_x=1800; s.render.resolution_y=1350
            frame(G,0); render(O+'kapak.png')
            frame(G,F_END); flames(G,0)
            for o,e in G['lights']: o.data.energy=e*1.0
            render(O+'isik.png')
