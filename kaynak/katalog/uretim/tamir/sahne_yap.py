"""Parçaları izdüşürür, tek şeride dizer, yerleşimi JSON yazar."""
from parca import *
def ekle(L,ad,R,o,taban,pat,pard,sira,et=None,sec=True):
    R=cevre(R); L.append(dict(ad=ad,R=R,x=taban[0]-o[0]-1,y=taban[1]-o[1]-1,e=pat,d=pard,sira=sira,sec=sec,et=et))
def yuz(u,v): return (u,v+u//2)          # ayakta düzlem
def yer(u,v): return (u-v,(u+v)//2)      # yatık düzlem
def telefon():
    L=[]
    def D(k): return (round(62*k),round(-15*k))
    def M(k): return (round(34*k),round(-13*k))
    def ek(ad,t,u,v,k,kal,ust,yan,sec=True,ex=(0,0),mx=None):
        R,o=dik(t,kal,ust,yan); a,b=D(k),M(k); mx=mx or ex; ekle(L,ad,R,o,yuz(u,v),(a[0]+ex[0],a[1]+ex[1]),(b[0]+mx[0],b[1]+mx[1]),k,sec=sec)
    ek('arkacam',arkacam(),0,0,4,3,'s','m')
    ek('kamera',kamera(),7,9,3.36,6,'b','k',ex=(2,-10),mx=(2,-6))
    ek('sivi',anakart(),42,8,2.3,2,'s','m',ex=(0,-4),mx=(4,-2))
    ek('batarya',batarya(),6,28,2.3,4,'s','k',ex=(-14,6),mx=(3,6))
    ek('soket',soket(),18,130,2.3,4,'s','m',ex=(6,20),mx=(10,16))
    ek('hoparlor',hop(),2,122,1.5,4,'b','m',ex=(50,54),mx=(36,52))
    ek('kasa',kasa(),0,0,1,4,'s','m',False)
    ek('ekran',ekran(),0,0,0,3,'b','k')
    return L
def bilgisayar():
    L=[]
    def ek(ad,t,u,v,z,kal,sol,sag,ex=(0,0),mx=None,sec=True,s=0):
        R,o=yat(t,kal,sol,sag); a=yer(u,v); ekle(L,ad,R,o,(a[0],a[1]-z),ex,mx or ex,s,sec=sec)
    R,o=dik(lekran(),3,'b','m'); 
    ek('alt',lalt(),0,0,0,4,'b','k',(0,64),(0,64),False)
    ek('sivi',lkart(),36,6,0,2,'m','k',(70,58),(44,58))
    ek('fan',fan(),56,8,0,5,'m','k',(92,14),(40,30))
    ek('disk',disk(),68,46,0,2,'m','k',(34,66),(16,70))
    ek('batarya',lbat(),18,46,0,6,'k','k',(-26,66),(-10,68))
    ek('girisi',lsok(),4,8,0,5,'m','k',(-62,-6),(-52,-8))
    ek('klavye',klavye(),0,0,3,4,'m','m',(0,10),(0,10))
    ekle(L,'ekran',R,o,(0,-LV),(34,-6),(12,-2),9)
    return L
def kare(L,m='e',s=1.0,bg='s',sec=(),pay=6):
    X0=min(p['x']+p[m][0]*s for p in L); Y0=min(p['y']+p[m][1]*s for p in L); X1=max(p['x']+p[m][0]*s+p['R'].shape[1] for p in L); Y1=max(p['y']+p[m][1]*s+p['R'].shape[0] for p in L)
    im=Image.new('RGBA',(int(X1-X0)+2*pay,int(Y1-Y0)+2*pay),C[bg] if bg else O)
    for p in L:
        i=Image.fromarray(p['R']); im.alpha_composite(i,(round(p['x']+p[m][0]*s-X0)+pay,round(p['y']+p[m][1]*s-Y0)+pay))
    return im
if __name__=='__main__':
    for ad,L in(('tel',telefon()),('biz',bilgisayar())):
        for m in 'ed': i=kare(L,m); print(ad,m,i.size); yaz(f'/tmp/k-{ad}-{m}.png',i,3 if m=='e' else 2)
        yaz(f'/tmp/k-{ad}-0.png',kare(L,'e',0),2)
