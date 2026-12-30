from piksel import *
R0=random.Random(7)
U,V=74,150
def ekran():
    t=T(U,V,'k'); t.r(3,5,U-6,V-10,'m'); 
    # duvar kâğıdı: titrek geçiş ve güneş
    t.dit(3,5,U-6,V-10,'b',(0,.55)); t.dit(3,110,U-6,35,'n',(.0,1)); t.o(20,56,34,34,'t')
    for y,h in((72,1),(76,2),(80,3),(85,4)): t.r(18,y,38,h,'m')
    
    a=np.array(t.i)
    # güneşin dışına taşan titreme onarımı yok, sadece daire içi
    t.i=Image.fromarray(a); t.d=ImageDraw.Draw(t.i)
    # saat 9:41 değil: 17.40, 3x5 rakam
    D={'1':'010110010010111','7':'111001010010010','4':'101101111001001','0':'111101101101111','.':'000000000000010'}
    x=15
    for ch in '17.40':
        for i,q in enumerate(D[ch]):
            if q=='1': t.r(x+(i%3)*3,24+(i//3)*3,3,3,'s')
        x+=11 if ch!='.' else 5
        if ch=='.': pass
    t.r(8,9,9,2,'s').r(58,9,3,2,'s').r(62,8,3,3,'s'); t.r(31,8,12,3,'k')
    t.r(26,138,22,2,'s')
    # çatlak: vuruş noktası sağ üst, kollar ve halkalar
    cx,cy=54,46
    kol=[]
    for i,(a0,L) in enumerate(((.25,24),(.95,38),(1.6,74),(2.1,62),(2.65,50),(3.3,54),(3.9,44),(4.6,42),(5.3,34),(5.9,20))):
        pts=[(cx,cy)]; r=0; a1=a0
        while r<L: r+=R0.uniform(6,11); a1+=R0.uniform(-.16,.16); pts.append((round(cx+math.cos(a1)*r),round(cy+math.sin(a1)*r)))
        kol.append(pts)
    for pts in kol: t.l(pts,'s')
    for n in(1,2,4):
        for a,b in zip(kol,kol[1:]+kol[:1]):
            if len(a)>n and len(b)>n and R0.random()<.78: t.l([a[n],b[n]],'s')
    t.r(cx-2,cy-2,5,5,'s'); t.p(cx,cy,'k').p(cx-1,cy+1,'k')
    # camın kopan köşesi
    for j in range(13):
        t.r(U-1-(12-j),0+j if False else j,13-j,1,None) if False else None
    a=np.array(t.i); 
    # maskeyi yalnız ekran alanında tut (taşan çizgiyi çerçeve örter)
    t.i=Image.fromarray(a); t.d=ImageDraw.Draw(t.i)
    t.r(0,0,U,5,'k').r(0,V-5,U,5,'k').r(0,0,3,V,'k').r(U-3,0,3,V,'k'); t.r(30,2,14,1,'b')
    return t.kose(9)
def kasa():
    t=T(U,V,'b'); t.r(3,3,U-6,V-6,'s'); t.r(5,5,U-10,V-10,None)
    t.r(5,60,U-10,3,'s').r(5,63,U-10,1,'b'); t.r(5,V-26,U-10,4,'s').r(5,V-22,U-10,1,'b')
    for x,y in((8,8),(U-12,8),(8,V-12),(U-12,V-12),(8,59),(U-12,59)): t.r(x-1,y-1,6,6,'s').o(x,y,4,4,'m').p(x+1,y+1,'b')
    t.r(0,40,1,14,'m').r(U-3,34,3,10,'t').r(U-3,48,3,18,'m')
    return t.kose(9)
def batarya():
    w,h=34,82; t=T(w,h,'k'); t.r(1,5,w-2,h-6,'t'); t.r(1,5,w-2,4,'k'); t.dit(1,h-24,w-2,23,'k',(0,.3)); t.r(4,14,w-8,26,'s')
    # şimşek
    for i,(a,b) in enumerate(((17,6),(16,6),(15,6),(14,6),(13,6),(12,10),(11,10),(15,5),(14,5),(13,5),(12,5),(11,4),(10,3))): t.r(a+1,16+i*2 if i<11 else 16+i*2,b,2,'m') if 16+i*2<39 else None
    t.r(5,45,w-10,2,'k').r(5,49,w-16,1,'k').r(5,52,w-13,1,'k').r(5,55,w-18,1,'k')
    t.r(9,0,16,6,'k').r(11,1,3,3,'s').r(15,1,3,3,'s').r(19,1,3,3,'s')
    return t
def anakart():
    w,h=30,118; t=T(w,h,'n'); t.r(0,56,12,62,None) ; t.r(0,0,w,h,None,None) if False else None
    t.r(0,0,w,1,'s').r(12,h-1,18,1,'m')
    # yollar
    for y in range(4,54,5): t.l([(2,y),(9,y),(12,y+3),(27,y+3)],'m')
    for x in(15,18,21,24,27): t.l([(x,58),(x,112)],'m')
    for x,y,a,b,k in((4,6,14,14,1),(20,8,8,9,0),(5,25,18,18,1),(16,60,11,14,1),(16,78,8,8,0),(17,90,10,16,0)):
        t.r(x,y,a,b,'k'); t.r(x+1,y+1,a-2,1,'b') 
        if k: t.r(x+3,y+4,a-6,1,'s').r(x+3,y+6,a-8,1,'s')
    for x,y in((25,20),(26,24),(3,47),(8,47),(13,47),(18,47),(23,47),(26,78),(26,82),(14,108),(20,108),(26,108)): t.r(x,y,2,3,'s').r(x,y+1,2,1,'t')
    # su lekesi
    for x,y,r in((9,49,7),(17,53,5),(4,55,4)): t.o(x-r//2,y-r//2,r,r,'b','m')
    return t
def soket():
    w,h=40,16; t=T(w,h,'n'); t.r(0,0,w,1,'s'); t.r(12,3,16,13,'b','k').r(14,7,12,5,'k').r(15,9,10,1,'t'); t.r(2,4,7,7,'k').r(3,5,5,1,'b').r(31,3,6,4,'k').r(31,9,6,4,'s','k'); 
    for x in range(13,28,3): t.p(x,1,'m').p(x,2,'m')
    return t
def hop():
    w,h=30,13; t=T(w,h,'k'); t.r(1,1,w-2,1,'b'); 
    for x in range(4,w-4,3):
        for y in(4,7,10): t.r(x,y,2,1,'s')
    return t.kose(3)
def kamera():
    w,h=34,34; t=T(w,h,'m'); t.dit(0,0,w,h,'k',(0,.35)); t.r(0,0,w,1,'b')
    for x,y in((2,2),(17,2),(9,17)):
        t.o(x,y,15,15,'k','s').o(x+3,y+3,9,9,'m','b').r(x+5,y+5,3,2,'s').r(x+8,y+8,2,2,'n')
    t.o(26,20,6,6,'s','t'); t.r(3,24,4,4,'k'); return t.kose(6)
def arkacam():
    t=T(U,V,'n'); t.dit(0,70,U,V-70,'m',(0,.55)); t.dit(0,0,U,30,'s',(.6,0)); 
    t.r(5,7,38,38,'m','k'); t.r(8,10,14,14,None).r(25,10,14,14,None).r(16,27,14,14,None); 
    for x,y in((8,10),(25,10),(16,27)): t.o(x-1,y-1,16,16,None,'s')
    # yansıma
    for i in range(3): t.l([(U-8-i,56),(U-34-i,V-14)],'s')
    t.l([(U-16,56),(U-40,V-20)],'s')
    # kırık alt köşe
    c=(16,V-22)
    for a,L in((.4,34),(1.1,20),(2,18),(3.1,16),(4.2,30),(5.2,40)):
        p=[c]; r=0; a1=a
        while r<L: r+=R0.uniform(5,9); a1+=R0.uniform(-.2,.2); p.append((round(c[0]+math.cos(a1)*r),round(c[1]+math.sin(a1)*r)))
        t.l(p,'s')
    return t.kose(9)
# --------------------------------------------------- dizüstü
LU,LV=122,76
def lekran():
    t=T(LU,LV,'k'); t.r(3,3,LU-6,LV-10,'m'); t.dit(3,30,LU-6,LV-37,'n',(0,.95)); t.r(LU//2-1,1,2,1,'n')
    # ekranda: bozuk dikey çizgiler
    for x,c in((70,'t'),(71,'t'),(74,'s'),(83,'s'),(84,'t'),(88,'s'),(96,'t'),(97,'t'),(98,'s'),(107,'s')): t.r(x,3,1,LV-10,c)
    # pencere
    t.r(12,14,44,30,'s','k').r(12,14,44,6,'t','k').r(17,25,30,2,'m').r(17,30,24,2,'m').r(17,35,28,2,'m')
    t.r(LU//2-8,LV-5,16,2,'b'); return t.kose(3)
def klavye():
    t=T(LU,LV,'b'); t.r(0,0,LU,1,'s').r(0,0,1,LV,'s'); t.r(7,6,LU-14,42,'m')
    for s in range(6):
        n=[14,14,14,13,12,9][s]; x=9; ge=[7]*14
        if s==2: ge=[10]+[7]*12+[10]
        if s==3: ge=[12]+[7]*11+[15]
        if s==4: ge=[16]+[7]*10+[18]
        if s==5: ge=[8,8,8,36,8,8,8,8,8]
        top=sum(ge[:n])+(n-1); 
        for i in range(n):
            w=ge[i]; 
            if x+w>LU-9 or i==n-1: w=LU-9-x
            if w>1: t.r(x,8+s*6+(s>0)*1,w-1,5 if s else 4,'s'); t.r(x,8+s*6+(s>0)*1+(4 if s else 3),w-1,1,'b')
            x+=w
    for x,y in((37,21),(65,21),(93,27)): t.r(x+1,y+1,3,1,'t')
    t.r(9,8,6,4,'t')
    t.r(40,52,42,20,'s','m'); t.dit(41,64,40,7,'b',.4)
    for x in(10,LU-30):
        for i in range(7):
            for j in range(3): t.p(x+i*3,58+j*3,'m')
    return t.kose(4)
def lbat():
    t=T(84,28,'k')
    for i in range(3): t.r(2+i*27,2,26,24,'t').r(2+i*27,2,26,1,'s'); t.dit(2+i*27,14,26,12,'k',(0,.3))
    t.r(34,7,18,12,'s').r(37,10,12,1,'m').r(37,13,9,1,'m').r(38,0,10,2,'n'); return t
def fan():
    t=T(62,30,None); t.r(28,8,34,5,'t').r(28,8,34,1,'s').r(28,12,34,1,'k'); t.r(44,2,18,18,'t','k').dit(45,3,16,16,'s',.3); t.r(47,8,12,1,'k').r(47,13,12,1,'k')
    t.o(0,0,30,30,'k'); t.o(2,2,26,26,'b'); 
    for i in range(9):
        a=i*2*math.pi/9; t.l([(14.5+math.cos(a)*5,14.5+math.sin(a)*5),(14.5+math.cos(a+.5)*12,14.5+math.sin(a+.5)*12)],'k',2)
    t.o(9,9,12,12,'m','k').r(12,12,3,3,'s'); return t
def disk():
    t=T(46,13,'n'); t.r(0,0,46,1,'s'); t.r(5,2,12,9,'k').r(19,2,12,9,'k').r(33,3,7,7,'k').r(7,4,7,1,'b').r(21,4,7,1,'b')
    for y in range(1,12,2): t.r(43,y,3,1,'t')
    return t
def lsok():
    t=T(20,18,'n'); t.r(0,0,20,1,'s'); t.r(2,3,11,12,'k').r(4,5,7,3,'b').r(13,6,7,7,'b','k').o(14,7,5,5,'t'); return t
def lalt():
    t=T(LU,LV,'m'); t.r(0,0,LU,1,'b').r(0,0,1,LV,'b'); t.r(4,4,LU-8,LV-8,'k').r(5,5,LU-10,LV-10,'m'); t.dit(5,5,LU-10,LV-10,'k',.25)
    for x,y in((6,6),(LU-10,6),(6,LV-10),(LU-10,LV-10),(LU//2-2,6),(LU//2-2,LV-10)): t.r(x-1,y-1,6,6,'m').o(x,y,4,4,'b').p(x+1,y+1,'k')
    for i in range(12): t.r(12+i*4,16,2,12,'k')
    return t.kose(4)
def lkart():
    t=T(52,34,'n'); t.r(0,0,52,1,'s'); 
    for y in range(4,32,4): t.l([(2,y),(16,y),(20,y+3),(50,y+3)],'m')
    t.r(18,8,16,16,'k').r(20,10,12,12,'b','s').r(23,13,6,1,'k').r(23,16,6,1,'k'); t.r(3,3,10,8,'k').r(3,14,10,8,'k').r(38,4,11,5,'k').r(38,12,11,5,'k').r(38,20,11,5,'k')
    for x in range(4,50,6): t.r(x,29,3,2,'s').r(x+1,29,1,2,'t')
    return t
if __name__=='__main__':
    S=Image.new('RGB',(1500,900),'#fff'); x=y=10; mh=0
    for f in(ekran,kasa,batarya,anakart,soket,hop,kamera,arkacam,lekran,klavye,lbat,fan,disk,lsok,lalt,lkart):
        i=f().i; i=i.resize((i.width*3,i.height*3),0)
        if x+i.width>1490: x=10; y+=mh+10; mh=0
        S.paste(i,(x,y),i); x+=i.width+10; mh=max(mh,i.height)
    S.save('/tmp/tp.png')
