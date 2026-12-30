import importlib.util as _iu
def berber():
    import sys; sys.path.insert(0,'/root/yeni/berber')
    import mekan as M, natur as N, koltuk as Q
    lib.CZ=1.95; hdri('interior',.35,40)
    BE=mal('#eef0ef',.6); KR=Q.krom_mal(); LA=mal('#16284a',.28,kat=.6); KI=mal('#8e2c22',.3,kat=.6); EM=Q.emaye_mal()
    oda(mal('#a9b0b4',.9),M.zemin_mal(),tavan=mal('#f3f4f2',.85))
    # duvarlar: beyaz karo, altta lacivert sıra, üstte tuğla sırası
    t=K(.2042,.2); nx=round(W/t); t=W/nx; nz=int(H/t)+1
    def yuz(w_,y,rot,x):
        n=math.ceil(w_/t); once=set(bpy.context.scene.collection.objects)
        M.karolar(M.karo_mal('#e6eaeb'),M.karo_mal('#16284a'),-w_/2,n,nz,0,T=t,supur=2,seed=int(9+rot))
        for o in [o for o in bpy.context.scene.collection.objects if o not in once]: o.location=(x,y,0); o.rotation_euler=(0,0,rd(rot))
    yuz(W,D-.008,0,0); yuz(D+.2,D/2-.1,90,-A+.008); yuz(D+.2,D/2-.1,-90,A-.008)
    site('berber',genis=3.62,z=.83,cer=KR,kal=.045)
    # berber koltuğu
    grup(lambda:Q.koltuk('#6d1c10'),(-1.76,.72,1.24),(-.52,.5,.9),36,30)
    # havlu dolabı: lacivert gövde, camlı kapak, içinde rulolar, üstünde kavanoz
    HM=N.havlu_mal(); SE=mal('#27457f',.95); CAM=mal('#ffffff',.02,gec=1,ior=1.1)
    def dolap():
        w,d,h,k=.66,.46,1.02,.026
        for x in(-1,1): kutu(LA,x*(w/2-k/2),0,.1,k,d,h,.006)
        kutu(LA,0,0,.1,w,d,k,.006); kutu(LA,0,0,.1+h-k,w,d,k,.006); kutu(BE,0,d/2-.01,.1,w-.02,.01,h,.002)
        for sx in(-1,1):
            for sy in(-1,1): sil(KR,sx*(w/2-.05),sy*(d/2-.05),0,.018,.1,.003)
        for z in(.42,.74): kutu(KR,0,.01,z,w-2*k,d-.06,.012,.003)
        for r_,z in enumerate((.126,.432,.752)):
            for i in range(4): N.havlu(HM,-.219+i*.146,.0,z+.069,.068,.36,0,r_*5+i,SE)
            for i in range(3): N.havlu(HM,-.146+i*.146,.004,z+.069+.122,.066,.36,0,r_*5+i+20,SE)
        y=-d/2-.008
        for x in(-1,1): kutu(KR,x*(w/2-.014),y,.1,.028,.018,h,.006)
        for z in(.1,.1+h-.028): kutu(KR,0,y,z,w,.018,.028,.006)
        kutu(CAM,0,y,.12,w-.05,.004,h-.05,0); boru(KR,[(-.27,y-.01,.55),(-.27,y-.045,.57),(-.27,y-.045,.75),(-.27,y-.01,.77)],.008,'BEZ')
        isik('AREA',0,-.05,1.08,2.2,'#eaf2ff',.5,.3,hedef=(0,-.05,0))
        N.kavanoz(-.17,-.04,.1+h,ol=1.75)
        for i,(x,z) in enumerate(((.06,.052),(.17,.052),(.115,.142))): N.havlu(HM,x,-.02,.1+h+z,.05,.26,0,40+i,mal('#8e2c22',.95))
    grup(dolap,(1.93,1.25,.94),(.73,1.2,.76),-9,-10)
    # dönen berber direği
    def direk():
        L,R=.78,.088; m=mal('#f2f2ee',.3); nt=m.node_tree; b=nt.nodes['Principled BSDF']; nn=nt.nodes.new; tc=nn('ShaderNodeTexCoord'); se=nn('ShaderNodeSeparateXYZ'); nt.links.new(tc.outputs['Object'],se.inputs[0])
        at=nn('ShaderNodeMath'); at.operation='ARCTAN2'; nt.links.new(se.outputs[1],at.inputs[0]); nt.links.new(se.outputs[0],at.inputs[1]); a1=nn('ShaderNodeMath'); a1.operation='MULTIPLY_ADD'; a1.inputs[1].default_value=1/(2*pi); nt.links.new(at.outputs[0],a1.inputs[0]); zz=nn('ShaderNodeMath'); zz.operation='MULTIPLY'; zz.inputs[1].default_value=2.7; nt.links.new(se.outputs[2],zz.inputs[0]); nt.links.new(zz.outputs[0],a1.inputs[2])
        fr=nn('ShaderNodeMath'); fr.operation='FRACT'; nt.links.new(a1.outputs[0],fr.inputs[0]); cr=nn('ShaderNodeValToRGB'); cr.color_ramp.interpolation='CONSTANT'; e=cr.color_ramp.elements; e[0].color=lin('#a82d22'); e[0].position=0; e[1].position=.25; e[1].color=lin('#f4f4f0'); q=e.new(.5); q.color=lin('#1d3c78'); q=e.new(.75); q.color=lin('#f4f4f0'); nt.links.new(fr.outputs[0],cr.inputs[0]); nt.links.new(cr.outputs[0],b.inputs['Base Color']); nt.links.new(cr.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=.55
        donel(m,0,0,0,[(0,.16),(R-.012,.16),(R-.012,.16+L),(0,.16+L)]); donel(CAM,0,0,0,[(R,.16),(R,.16+L),(R-.004,.16+L),(R-.004,.16)],seg=128)
        for s_,z in((1,.16),(-1,.16+L)): donel(KR,0,0,z,[(0,s_*.012),(R+.012,s_*.012),(R+.02,0),(R+.02,-s_*.03),(R+.006,-s_*.045),(R-.012,-s_*.07),(R-.04,-s_*.1),(.02,-s_*.115),(.016,-s_*.13),(0,-s_*.15)],seg=128)
        yumak(KR,0,0,.16+L+.155,.03); yumak(KR,0,0,.0,.022)
        for z in(.115,.16+L+.045): boru(KR,[(0,.06,z),(0,.3,z)],.013); sil(KR,0,.285,z,.035,.02,.004,(-pi/2,0,0))
    grup(direk,(2.14,D-.33,1.12,1.42),(.8,D-.3,.6,.0) if 0 else None)
    if DIK:
        def ayak(): direk(); sil(KR,0,0,-.055,.13,.03,.008); boru(KR,[(0,0,-.03),(0,0,.05)],.014)
        grup(ayak,(0,0,1),(.13,1.55,.62,.035))
    # duvar saati: 10.12
    def duvarsaat():
        LK=mal('#16284a',.4); AL=mal('#a82d22',.35); R=.17
        sil(KR,0,.0,0,R+.012,.05,.01,(pi/2,0,0)); sil(mal('#f6f7f5',.45),0,-.047,0,R-.006,.006,.001,(pi/2,0,0)); halka(KR,0,-.05,0,R+.001,.012,(pi/2,0,0))
        def kol(m,a,r0,r1,en,y): a=rd(a); q=(r0+r1)/2; kutu(m,q*sin(a),y,q*cos(a)-(r1-r0)/2,en,.0025,r1-r0,.0006,0,0,a)
        for i in range(60): kol(LK,i*6,R-(.045 if i%5==0 else .024),R-.014,.011 if i%5==0 else .003,-.056)
        kol(LK,306,-.022,.088,.014,-.060); kol(LK,72,-.028,.132,.010,-.064); kol(AL,204,-.034,.128,.0032,-.068); sil(AL,0,-.066,0,.009,.006,.001,(pi/2,0,0))
    grup(duvarsaat,(-2.13,D-.03,1.12,2.3),None)
    # tavanda iki düz ışık
    TU=mal('#ffffff',.3,em=5)
    for x in K((-1.1,1.1),(0,)): kutu(KR,x,1.1,H-.05,K(1.5,1.2),.13,.05,.012); kutu(TU,x,1.1,H-.062,K(1.44,1.14),.085,.02,.008); isik('AREA',x,1.1,H-.08,26,'#f2f6ff',1.4,.1,hedef=(x,1.1,0))
    anahtar(150,'#fff8ee',dolgu=95,drenk='#eef4ff'); return -.02
