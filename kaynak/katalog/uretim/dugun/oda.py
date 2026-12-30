# Kırk Sekiz Poz: karanlık oda. Kaynak fotoğraflar /root/yeni/dugun/doku/NN.png (siyah beyaz kareler)
def dugun():
    lib.CZ=1.8; DK='/root/yeni/dugun/doku/'
    DU=mal('#4a4746',.86,kabart=.2,olcek=55,oyna=.12); ZE=mal('#5a5653',.5,kabart=.16,olcek=26,oyna=.22,kat=.12); KA=dugum('#dcdad4','#8d8a84','karo',.21,.16,.55,rot=(pi/2,0,0),kalinlik=.022,oran=(1,.5)); KY=dugum('#dcdad4','#8d8a84','karo',.21,.16,.55,rot=(0,pi/2,0),kalinlik=.022,oran=(.5,1))
    oda(DU,ZE,tavan=mal('#2c2a2a',.9)); s=site('dugun',3.36,z=.86,zd=1.02,gd=1.56,cer=mal('#141313',.4),em=1.55); x0,g,z0,h,yy=s
    kt=K(.80,.96) # alt duvar: beyaz karo
    kutu(KA,0,D-.012,0,W,.024,kt,.002); [kutu(KY,q*(A-.012),D/2,0,.024,D,kt,.002) for q in(-1,1)]
    kutu(mal('#1b1a1a',.4),0,D-.02,kt,W,.04,.03,.004); [kutu(mal('#1b1a1a',.4),q*(A-.02),D/2,kt,.04,D,.03,.004) for q in(-1,1)]
    SI=mal('#131213',.38,kat=.25,kabart=.05,olcek=30); ZI=mal('#c6c8c9',.22,1); PI=mal('#b08a4a',.28,1,kabart=.04); CE=dugum('#8a5a33','#5b371d','ahsap',3.2,.42,.35); KG=mal('#f1f0ec',.6); KR=mal('#b3191b',.4,kat=.4)
    rnd=random.Random(8)
    def foto(n,w,hh,x,y,z,rot=(0,0,0),kiv=.05,yat=False):
        """beyaz kenarlı, kıvrık baskı; üstünden asılı (yat: yatık)"""
        m=bpy.data.materials.new('f'); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']; t=nt.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(DK+f'{n:02d}.png',check_existing=True); nt.links.new(t.outputs[0],b.inputs['Base Color']); b.inputs['Roughness'].default_value=.3; b.inputs['Coat Weight'].default_value=.35
        bm=bmesh.new(); uv=bm.loops.layers.uv.new(); N,M=14,18; k=.045; V=[]
        for j in range(M+1):
            for i in range(N+1):
                u,v=i/N,j/M; q=kiv*(1-v)**2.0*(1+.3*sin(u*3+n)); V.append((bm.verts.new(((u-.5)*w,-q-.012*cos((u-.5)*pi),(v-1)*hh)),((u-k)/(1-2*k),(v-k*w/hh)/(1-2*k*w/hh))))
        for j in range(M):
            for i in range(N):
                q=[V[a] for a in(j*(N+1)+i,j*(N+1)+i+1,(j+1)*(N+1)+i+1,(j+1)*(N+1)+i)]; f=bm.faces.new([p[0] for p in q]); f.material_index=1 if (i==0 or i==N-1 or j==0 or j==M-1) else 0
                for l,p in zip(f.loops,q): l[uv].uv=p[1]
        # kenar satırı ince olsun
        for j in range(M+1):
            for i in(1,N-1): V[j*(N+1)+i][0].co.x=(k-.5)*w if i==1 else (.5-k)*w
        for i in range(N+1):
            V[(N+1)+i][0].co.z=-hh+k*w; V[(M-1)*(N+1)+i][0].co.z=-k*w
        o=bmob(bm,m,(x,y,z),rot); o.data.materials.append(KG); return o
    def mandal(x,y,z,r=0):
        for q in(-1,1): kutu(mal('#c79b62',.6),x+q*.0065,y,z-.045,.010,.014,.085,.002,r,0,rd(q*4))
        halka(ZI,x,y,z-.005,.009,.0025,(pi/2,0,0))
    # ipler ve asılı baskılar
    def ip(p,q,sark,isler,w,hh):
        P=[(p[0]+(q[0]-p[0])*t,p[1]+(q[1]-p[1])*t,p[2]+(q[2]-p[2])*t-sark*4*t*(1-t)) for t in[i/30 for i in range(31)]]; boru(mal('#d9d4c8',.8),P,.0045)
        a=math.atan2(q[1]-p[1],q[0]-p[0])
        for t,n in isler:
            i=min(29,int(t*30)); f=t*30-i; c=[P[i][e]+(P[i+1][e]-P[i][e])*f for e in range(3)]; ww,h2=(w,hh) if n>0 else (hh*.94,w*.72); n=abs(n)
            foto(n,ww,h2,c[0],c[1]-.012,c[2]-.012,(rd(rnd.uniform(-3,2)),rd(rnd.uniform(-2,2)),a),rnd.uniform(.03,.075))
            for sg in(-.36,.36): mandal(c[0]+sg*ww*cos(a),c[1]-.014+sg*ww*sin(a),c[2]+.012,a)
    top=z0+h
    if DIK: ip((-A,1.55,H-.06),(A,1.55,H-.05),.035,[(.12,10),(.32,17),(.51,28),(.71,33),(.89,36)],.34,.225)
    else:
        ip((-A,1.75,H-.045),(A,1.75,H-.05),.05,[(.065,5),(.165,12),(.265,22),(.372,10),(.478,28),(.585,17),(.69,33),(.79,24),(.885,29),(.955,36)],.40,.265)
        for q,L in((-1,[(.2,15),(.47,14),(.74,30)]),(1,[(.2,26),(.47,1),(.74,19)])): ip((q*(A-.10),.12,2.62),(q*(A-.10),2.5,2.62),.06,L,.5,.335) if q<0 else ip((q*(A-.10),2.5,2.62),(q*(A-.10),.12,2.62),.06,L,.5,.335)
    # körüklü ayaklı kamera (markasız)
    def kamera():
        zb=1.12
        for a in(rd(90),rd(212),rd(328)):
            for o_ in(-.028,.028): kutu(CE,0,0,0,.01,.01,.01).hide_render=True; boru(CE,[(cos(a)*.05-sin(a)*o_,sin(a)*.05+cos(a)*o_,zb),(cos(a)*.25-sin(a)*o_*.8,sin(a)*.25+cos(a)*o_*.8,.55)],.016)
            boru(CE,[(cos(a)*.17,sin(a)*.17,.74),(cos(a)*.405,sin(a)*.405,.03)],.017); boru(PI,[(cos(a)*.405,sin(a)*.405,.05),(cos(a)*.42,sin(a)*.42,.0)],.010); boru(PI,[(cos(a)*.235-sin(a)*.05,sin(a)*.235+cos(a)*.05,.585),(cos(a)*.235+sin(a)*.05,sin(a)*.235-cos(a)*.05,.585)],.012)
        sil(PI,0,0,zb-.01,.085,.03,.006); sil(CE,0,0,zb+.02,.12,.035,.006)
        kutu(CE,0,-.03,zb+.055,.2,.62,.028,.004); [kutu(PI,q*.085,-.03,zb+.083,.012,.6,.007,.001) for q in(-1,1)]
        def cer(y,b,t): 
            for q in(-1,1): kutu(CE,q*(b/2-.014),y,zb+.1,.028,t,b,.004); kutu(CE,0,y,zb+.1+(0 if q<0 else b-.028),b,t,.028,.004)
        cer(.2,.42,.055); cer(-.27,.27,.03); kutu(CE,0,-.275,zb+.115,.24,.016,.24,.003); [kutu(PI,q*.17,.2,zb+.083,.02,.03,.44,.003) for q in(-1,1)]; [kutu(PI,q*.125,-.27,zb+.083,.016,.025,.27,.003) for q in(-1,1)]
        # körük
        bm=bmesh.new(); R=[]; N=34; cz=zb+.1
        for i in range(N+1):
            t=i/N; b=.185-.07*t-(.016 if i%2 else 0); y=.17-.42*t; c=cz+.21-.075*t; R.append([bm.verts.new((u*b,y,c+v*b)) for u,v in((-1,-.86),(-.86,-1),(.86,-1),(1,-.86),(1,.86),(.86,1),(-.86,1),(-1,.86))])
        for p,q in zip(R,R[1:]): [bm.faces.new((p[i],p[(i+1)%8],q[(i+1)%8],q[i])) for i in range(8)]
        bmob(bm,mal('#5c1512',.6,kabart=.2,olcek=80),yum=False)
        L=(0,-.285,cz+.135); ax=(pi/2,0,0)
        donel(PI,*L,[(0,0),(.085,0),(.085,.02),(.062,.025),(.062,.09),(.072,.095),(.072,.13),(.064,.132),(.058,.10)],ax); c=donel(mal('#0a0d14',.02,kat=1),*L,[(0,.108),(.03,.104),(.057,.09)],ax); halka(PI,0,-.35,cz+.135,.063,.005,ax)
        # siyah örtü
        bm=bmesh.new(); bmesh.ops.create_grid(bm,x_segments=70,y_segments=70,size=.5)
        for v in bm.verts:
            u,w=v.co.x*2,v.co.y*2; x=u*.40; y=.22+(w+1)*.22; ust=cz+.445; x_=max(-.225,min(.225,x)); dx=abs(x)-.225; z=ust-max(0,dx)*1.9-max(0,(y-.42))*2.2; x=x_*1+math.copysign(max(0,dx)*.28,x) if dx>0 else x
            y=min(y,.43+.03*sin(u*7)) ; v.co=Vector((x+.012*sin(w*9+u*3)*max(0,dx*6),y+.02*sin(u*11)*max(0,(ust-z)*2),z+.006*sin(u*8+w*5)))
        bmob(bm,mal('#101011',.95,sheen=.6,kabart=.2,olcek=40))
    grup(kamera,(-2.02,.86,1.0),(-.76,.66,.70),-24,-20)
    # agrandizör, dolabın üstünde
    def agr():
        kutu(mal('#d8d5cd',.45,kat=.2,oyna=.04),0,0,.06,.78,.62,.68,.008); kutu(SI,0,0,0,.72,.56,.06,.002); kutu(CE,0,-.01,.74,.84,.68,.035,.006)
        for i in range(3): kutu(mal('#e3e0d8',.4,kat=.25),0,-.316,.09+i*.216,.72,.016,.2,.005); kutu(ZI,0,-.332,.2+i*.216,.18,.016,.016,.004)
        b=.775; kutu(CE,0,0,b,.52,.5,.028,.005); kutu(KG,0,-.05,b+.028,.34,.27,.004,.001); foto(17,.3,.2,0,.05,b+.036,(-pi/2,0,0),.0)
        for q in(-1,1): boru(ZI,[(q*.045,.2,b+.03),(q*.045,.12,b+1.0)],.014)
        kutu(SI,0,.205,b+.028,.17,.09,.07,.01); kutu(SI,0,.15,b+.62,.15,.10,.15,.012); sil(SI,.095,.15,b+.70,.034,.04,.006,(0,pi/2,0)); kutu(SI,0,.0,b+.655,.09,.3,.05,.008)
        kutu(SI,0,-.12,b+.60,.24,.24,.02,.004)
        bm=bmesh.new(); R=[]
        for i in range(17): t=i/16; c=.095-.035*t-(.01 if i%2 else 0); R.append([bm.verts.new((u*c,-.12+v*c,b+.6-.14*t)) for u,v in((-1,-1),(1,-1),(1,1),(-1,1))])
        for p,q in zip(R,R[1:]): [bm.faces.new((p[i],p[(i+1)%4],q[(i+1)%4],q[i])) for i in range(4)]
        bmob(bm,mal('#17161a',.65),yum=False); donel(ZI,0,-.12,b+.40,[(0,.0),(.034,0),(.036,.02),(.036,.06),(.055,.062),(.055,.07),(0,.07)]); donel(SI,0,-.12,b+.62,pr([(.118,0),(.12,.06),(.118,.16),(.10,.25),(.07,.31),(.045,.33),(.045,.37),(0,.375)]))
        halka(ZI,0,-.12,b+.66,.121,.004); isik('SPOT',0,-.12,b+.39,16,'#ffb090',.02,hedef=(0,-.1,0),aci=44,yumusak=.2)
        # saat
        sil(SI,.31,.12,.775,.0,.0) if 0 else None; kutu(SI,.31,.06,.775,.14,.08,.15,.012); sil(KG,.31,.018,.85,.055,.004,.001,(pi/2,0,0)); kutu(KR,.31,.012,.85,.004,.004,.045,.0005)
    grup(agr,(1.98,1.25,1.0),(.70,1.35,.73),-13,-10)
    # ışıklı masa
    def masa():
        w,d,zt=1.28,.72,.50; kutu(SI,0,0,zt-.09,w,d,.09,.012)
        a=kutu(mal('#fff7ea',.4,em=2.6),0,0,zt-.004,w-.09,d-.09,.008,.001)
        for q in(-1,1):
            for e in(-1,1): boru(SI,[(q*(w/2-.06),e*(d/2-.06),0),(q*(w/2-.09),e*(d/2-.08),zt-.09)],.018)
        for i,(x,y,r) in enumerate(((-.22,.2,2),(.12,.06,-3),(-.18,-.09,1),(.16,-.22,-2))):
            m=bpy.data.materials.new('s'); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']; t=nt.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(DK+f'yatay{i+1}.png',check_existing=True); nt.links.new(t.outputs[0],b.inputs['Base Color']); nt.links.new(t.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=1.5; b.inputs['Roughness'].default_value=.2
            L,E=.78,.1167; bm=bmesh.new(); uv=bm.loops.layers.uv.new(); V=[[(bm.verts.new((L*(k/24-.5),E*(v-.5),.008+.03*max(0,abs(k/12-1)-.5)**2*4)),(k/24,v)) for v in(0,1)] for k in range(25)]
            for p,q in zip(V,V[1:]):
                f=bm.faces.new([a_[0] for a_ in(p[0],q[0],q[1],p[1])]); [setattr(l[uv],'uv',a_[1]) for l,a_ in zip(f.loops,(p[0],q[0],q[1],p[1]))]
            bmob(bm,m,(x,y,zt+.004),(0,0,rd(r)))
        donel(SI,.42,.12,zt+.006,[(.062,0),(.07,.004),(.07,.05),(.062,.06),(.05,.058),(.05,.0)]); boru(KR,[(-.5,-.24,zt+.018),(-.3,-.27,zt+.018)],.009)
        isik('AREA',0,0,zt+.06,9,'#fff3e0',w*.9,d*.9,hedef=(0,0,3))
    grup(masa,(.62,.72,1.0),(.12,.46,.62),4,4)
    # film kutuları ve kasetler
    ET=bpy.data.materials.new('e'); ET.use_nodes=True; _n=ET.node_tree; _t=_n.nodes.new('ShaderNodeTexImage'); _t.image=bpy.data.images.load(DK+'etiket.png'); _c=_n.nodes.new('ShaderNodeTexCoord'); _n.links.new(_c.outputs['Generated'],_t.inputs[0]); _n.links.new(_t.outputs[0],_n.nodes['Principled BSDF'].inputs['Base Color'])
    def kutular():
        R=[SI,KR,KG]
        for i,(x,y,z,r,c) in enumerate(((0,0,0,5,0),(.27,.03,0,-8,1),(.52,-.02,0,3,2),(.12,.0,.19,-4,2),(.40,.01,.19,7,0),(.26,.0,.38,-3,1))):
            kutu(R[c],x,y,z,.25,.17,.185,.004,rd(r)); kutu(KG if c!=2 else SI,x-.0,y,z+.05,.254,.174,.05,.003,rd(r)); kutu(KR if c==2 else SI,x,y,z+.0625,.256,.176,.025,.002,rd(r))
        for x,y in((-.26,-.12),(-.38,.02)): donel(SI,x,y,0,[(0,0),(.058,0),(.06,.006),(.06,.19),(.066,.192),(.066,.225),(0,.227)]); donel(KG,x,y,0,[(.061,.05),(.0615,.052),(.0615,.14),(.061,.142)])
    grup(kutular,(-1.02,.92,1.0),(-.30,.86,.62),6)
    # banyo küvetleri
    def kuvet():
        for i,(c,x) in enumerate((('#e9e7e1',0),('#b3191b',.0),('#e9e7e1',.0))):
            pass
        for c,x,y,r in((mal('#b3191b',.35,kat=.4),0,0,-7),(mal('#ecebe6',.35,kat=.4),.02,.36,-4)):
            w,d=.62,.46
            kutu(c,x,y,0,w,d,.012,.004,rd(r)); a=rd(r)
            for ox,oy,ww,dd in((0,-d/2,w,.014),(0,d/2,w,.014),(-w/2,0,.014,d),(w/2,0,.014,d)): kutu(c,x+ox*cos(a)-oy*sin(a),y+ox*sin(a)+oy*cos(a),0,ww+.014,dd+(.0 if ww>dd else .014),.085,.005,a)
            su=kutu(mal('#1b1712' if y else '#241d18',.03,kat=1),x,y,.012,w-.02,d-.02,.04,.001,a)
            foto(10 if y==0 else 28,.40,.27,x+.02,y+.13,.056,(-pi/2,0,a+.12),0)
    grup(kuvet,(-.62,.42,.0001) if 0 else (-1.2,.33,.92),None,0)
    # kahverengi ilaç şişeleri
    def sise():
        for x,y,o in((0,0,1),(.2,.1,.8)):
            donel(mal('#4a1f08',.06,kat=1,oyna=.2),x,y,0,[(a*o,b_*o) for a,b_ in pr([(0,0),(.085,0),(.095,.015),(.095,.21),(.08,.27),(.04,.31),(.036,.34),(.036,.36)])]); sil(SI,x,y,.355*o,.042*o,.045*o,.004); donel(KG,x,y,0,[(a*o,b_*o) for a,b_ in((.0955,.06),(.0965,.062),(.0965,.17),(.0955,.172))])
    grup(sise,(1.36,1.75,1.0),None)
    # kırmızı güvenlik ışığı
    kx,ky,kz=K((A-.02,.95,2.98),(A-.02,.9,3.05)); 
    def guvenlik(q):
        kutu(SI,q*(A-.02),ky,kz-.09,.04,.16,.18,.008); boru(SI,[(q*(A-.03),ky,kz),(q*(A-.16),ky,kz+.03),(q*(A-.2),ky,kz-.03)],.013,'BEZ'); donel(SI,q*(A-.2),ky,kz-.12,[(0,.1),(.05,.1),(.1,.04),(.115,0),(.108,0)]); yumak(mal('#ff1a10',.3,em=9),q*(A-.2),ky,kz-.12,.085,1,1,.75); isik('POINT',q*(A-.24),ky-.03,kz-.2,K(60,26),'#ff2410',.09)
    guvenlik(1)
    if not DIK: pass
    # loş ama okunur ışık: soldan soğukça tepe, siteden ve masadan gelen ışık
    anahtar(K(150,140),'#ffeedd',dolgu=K(78,70),drenk='#e9eef5',aci=50); isik('AREA',0,1.5,H-.03,K(16,10),'#fff2e2',W*.8,.9,hedef=(0,1.5,0)); return .55
