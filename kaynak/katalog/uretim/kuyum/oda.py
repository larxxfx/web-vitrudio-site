# 585 atölyesi: gri mor sıva, yarım ay kesikli kuyumcu tezgâhı, deri kucak, terazi, eğe takımı, camlı lamba, sarı altın yüzük heykeli
def kuyum():
    hdri('interior',.36,200)
    DU=mal('#b9b6cb',.9,kabart=.25,olcek=30,oyna=.03); TA=mal('#e8e6ee',.9); ZE=dugum('#77728a','#625d74','karo',.42,.35,.2,kalinlik=.012); CE=dugum('#7a4b2a','#4e2d18','ahsap',2.0,.42,.25); CA=dugum('#8d5a34','#5f3a20','ahsap',2.6,.5,.15)
    PI=mal('#d9a441',.2,1); CEL=mal('#c9ccd2',.22,1); SI=mal('#17161c',.45,kat=.2); DE=mal('#8a4a26',.6,kabart=.5,olcek=70,oyna=.1); AL=mal('#ffc65a',.1,1); KG=mal('#f5f3f8',.85); CM=mal('#ffffff',.02,gec=1)
    oda(DU,ZE,tavan=TA,pervaz=SI); site('' if os.environ.get('BOS') else 'kuyum',cer=SI)
    # tezgâh: kalın tabla, önde yarım ay kesik, altında deri kucak
    def tezgah():
        import numpy as np
        bm=bmesh.new(); W_,D_=.86,.34; P=[(-W_,D_),(W_,D_),(W_,-D_)]+[(.30*cos(t),-D_+.30*sin(t)*.95) for t in np.linspace(0,pi,40)]+[(-W_,-D_)]
        A=[bm.verts.new((x,y,.86)) for x,y in P]; B=[bm.verts.new((x,y,.93)) for x,y in P]; n=len(P)
        bm.faces.new(A[::-1]); bm.faces.new(B)
        for i in range(n): bm.faces.new((A[i],A[(i+1)%n],B[(i+1)%n],B[i]))
        bmob(bm,CE,pah=.008)
        for x in(-.78,.78):
            for y in(-.27,.27): kutu(CE,x,y,0,.075,.075,.86,.006)
        kutu(CE,0,.27,.16,1.5,.05,.07,.005); kutu(CE,.56,-.02,.62,.40,.5,.24,.005)
        for z in(.64,.755): kutu(CA,.56,-.285,z,.36,.02,.10,.004); yumak(PI,.56,-.305,z+.05,.014)
        # deri kucak
        bm=bmesh.new(); R=[]
        for i in range(25):
            u=i/24; L=[]
            for j in range(13): v=j/12; x=-.31+.62*u; y=-.36+.34*v; L.append(bm.verts.new((x,y,.84-.20*sin(pi*u)*(1-.55*abs(2*v-1)**2)-.02*sin(u*9))))
            R.append(L)
        for i in range(24):
            for j in range(12): bm.faces.new((R[i][j],R[i+1][j],R[i+1][j+1],R[i][j+1]))
        o=bmob(bm,DE); q=o.modifiers.new('s','SOLIDIFY'); q.thickness=.006
        kutu(CA,0,-.10,.90,.07,.20,.032,.004)  # eğe takozu
        # eğeler
        kutu(CA,-.62,.20,.93,.34,.08,.06,.005)
        for i in range(6): x=-.76+i*.056; boru(CEL,[(x,.20,.98),(x+.004,.20,1.17)],.006); sil([mal('#d9482f',.4),CA,mal('#2d5fa8',.4)][i%3],x+.004,.20,1.15,.013,.085,.004)
        # terazi
        def te():
            kutu(CE,0,0,0,.30,.15,.035,.006); sil(PI,0,0,.035,.03,.012,.004); boru(PI,[(0,0,.04),(0,0,.31)],.0075); yumak(PI,0,0,.318,.014); boru(PI,[(-.15,0,.275),(0,0,.30),(.15,0,.262)],.005,'BEZIER')
            for s_,z in((-.15,.275),(.15,.262)):
                for a in range(3): t=a*2*pi/3+.5; boru(PI,[(s_,0,z),(s_+.052*cos(t),.052*sin(t),z-.155)],.0011)
                donel(PI,s_,0,z-.168,[(0,0),(.03,.001),(.05,.008),(.057,.018),(.0555,.018),(.048,.0095),(.03,.0035),(0,.003)])
            halka(AL,-.15,0,.115,.011,.0025); sil(PI,.15,0,.098,.012,.018,.003)
        k=grup(te,(.12,.16,1.0,.93),(.12,.16,1.0,.93),0)
        # yüzük malafası
        donel(CEL,.70,-.12,.945,[(0,0),(.013,0),(.0085,.30),(0,.302)],(rd(90),0,rd(35))); halka(AL,.63,-.225,.95,.0135,.0028,(rd(90),0,rd(35)))
        # siyah tepside yüzükler
        kutu(SI,.52,.12,.93,.24,.18,.022,.005)
        for i in range(4):
            for j in range(3): halka([AL,CEL,mal('#f3b592',.12,1)][(i+j)%3],.44+i*.055,.06+j*.055,.966,.0125,.0026,(rd(78),0,rd(12*i-20)))
    grup(tezgah,(-1.34,1.62,.90),(-.30,1.62,.80),8)
    # kollu lamba
    def lamba():
        sil(SI,0,0,0,.075,.02,.006); boru(SI,[(0,0,.02),(-.05,0,.30),(.16,-.06,.56)],.0085); yumak(SI,-.05,0,.30,.016); yumak(SI,.16,-.06,.56,.016)
        donel(SI,.20,-.08,.455,[(.082,0),(.08,.012),(.035,.085),(.022,.115),(0,.115)],(0,rd(-10),0)); sil(mal('#fff0cf',.5,em=5),.20,-.08,.462,.07,.003,.001)
    grup(lamba,(-1.98,1.80,.92,.838),(-.80,1.80,.82,.745),0)
    # yükseltide dev alyans ve mühür yüzük
    def kaide():
        kutu(SI,0,0,0,.52,.44,.46,.008)
        import numpy as np
        ic,N,M=.36,240,40; bm=bmesh.new(); R=[]
        for i in range(N):
            a=2*pi*i/N; L=[]
            for j in range(M):
                t=2*pi*j/M; c,s_=cos(t),sin(t); x=np.sign(c)*abs(c)**.4; y=np.sign(s_)*abs(s_)**.4; r=ic+.03*(x+1)+.016*max(0,x)*(1-y*y); L.append(bm.verts.new((r*sin(a),y*.085,r*cos(a))))
            R.append(L)
        for i in range(N):
            for j in range(M): bm.faces.new((R[i][j],R[i][(j+1)%M],R[(i+1)%N][(j+1)%M],R[(i+1)%N][j]))
        bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bmob(bm,AL,(0,0,.46+.435),(0,0,rd(32)))
    grup(kaide,(1.95,1.0,.86),(.62,.98,.76),-6)
    # tabure
    def tabure():
        sil(DE,0,0,.52,.17,.05,.02); sil(SI,0,0,.50,.05,.03,.005); boru(SI,[(0,0,.08),(0,0,.52)],.016)
        for a in range(5): t=a*2*pi/5+.3; boru(SI,[(0,0,.10),(.2*cos(t),.2*sin(t),.035)],.013); yumak(SI,.2*cos(t),.2*sin(t),.025,.024)
    grup(tabure,(-.66,.78,.92),(-.40,.70,.76),0)
    anahtar(270,'#fff1df'); return .38
