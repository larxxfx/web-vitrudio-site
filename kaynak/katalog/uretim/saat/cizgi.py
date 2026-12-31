"""Mekanizmanın 2B ölçüleri ve dış çizgileri (mm). Yalnız numpy; Blender gerektirmez. Arkadan bakış, kurma kolu solda."""
import numpy as np
from math import *
# --- eksenler
BA=6.75; aB=radians(124)
KOVAN=(BA*cos(aB),BA*sin(aB)); MERKEZ=(0.,0.); UCUNCU=(-3.80,-4.15); DORT=(0.,-6.5); ESK=(3.68,-5.85); DENGE=(7.8,-1.0)
_d=(DENGE[0]-ESK[0],DENGE[1]-ESK[1]); _u=hypot(*_d); MASA=(ESK[0]+_d[0]/_u*2.66,ESK[1]+_d[1]/_u*2.66); MASA_ACI=atan2(_d[1],_d[0])
KURMA=(KOVAN[0]-sqrt(6.3**2-KOVAN[1]**2),0.); CIT=(-8.15,8.05)
V_KOVAN=[(-11.8,-1.1),(1.4,12.0),(3.5,6.7)]; V_TREN=[(-11.2,-5.1),(-4.3,-11.3),(2.9,-11.5)]; V_DENGE=(8.9,7.7); V_MASA=[(7.0,-7.6),(9.35,-6.3)]
RP=13.6
# --- alan işlevleri (içi eksi)
def g(res=.05,R=15): a=np.arange(-R,R+res,res); return np.meshgrid(a,a)
def daire(X,Y,c,r): return np.hypot(X-c[0],Y-c[1])-r
def smax(a,b,k): h=np.clip(.5-.5*(b-a)/k,0,1); return b*(1-h)+a*h+k*h*(1-h)
def smin(a,b,k): return -smax(-a,-b,k)
def cokgen(X,Y,P):
    d=np.full(X.shape,1e9); ic=np.zeros(X.shape,bool); n=len(P)
    for i in range(n):
        (x0,y0),(x1,y1)=P[i],P[(i+1)%n]; ex,ey=x1-x0,y1-y0; wx,wy=X-x0,Y-y0; t=np.clip((wx*ex+wy*ey)/(ex*ex+ey*ey),0,1); d=np.minimum(d,np.hypot(wx-ex*t,wy-ey*t))
        c=((y0<=Y)&(Y<y1))|((y1<=Y)&(Y<y0)); 
        if abs(ey)>1e-9: ic^=c&(X<x0+(Y-y0)*ex/ey)
    return np.where(ic,-d,d)
def kontur(X,Y,F,adim=.16):
    """F=0 eğrileri, dışlar CCW delikler CW (malzeme solda), eşit aralıklı"""
    xs,ys=X[0],Y[:,0]; S=F<0; seg={}
    ks=np.argwhere((S[:-1,:-1]!=S[1:,:-1])|(S[:-1,:-1]!=S[:-1,1:])|(S[:-1,:-1]!=S[1:,1:]))
    def kes(a,b):
        fa,fb=F[a],F[b]; t=fa/(fa-fb); return (xs[a[1]]+t*(xs[b[1]]-xs[a[1]]),ys[a[0]]+t*(ys[b[0]]-ys[a[0]]))
    nok={}
    for i,j in ks:
        k=[(i,j),(i,j+1),(i+1,j+1),(i+1,j)]; c=[]
        for q in range(4):
            a,b=k[q],k[(q+1)%4]
            if S[a]!=S[b]: e=(min(a,b),max(a,b)); nok.setdefault(e,kes(*e)); c.append((e,S[a]))
        # içten dışa çıkış -> dıştan içe giriş
        cik=[e for e,s in c if s]; gir=[e for e,s in c if not s]
        for q,e in enumerate(cik): seg[e]=gir[q] if len(cik)==1 else gir[(q+0)%len(gir)]
    R=[]
    while seg:
        b=next(iter(seg)); L=[b]; e=seg.pop(b)
        while e!=b and e in seg: L.append(e); e=seg.pop(e)
        P=np.array([nok[q] for q in L]); 
        if len(P)>8: R.append(yeniden(P,adim))
    A=[alan(p) for p in R]; m=max(range(len(R)),key=lambda i:abs(A[i])); isr=1 if A[m]>0 else -1
    R=[p if isr>0 else p[::-1] for p in R]; R=[p for p in R if abs(alan(p))>.02]; return sorted(R,key=lambda p:-abs(alan(p)))
def alan(p): x,y=p[:,0],p[:,1]; return .5*np.sum(x*np.roll(y,-1)-np.roll(x,-1)*y)
def yeniden(P,adim):
    Q=np.vstack([P,P[:1]]); d=np.r_[0,np.cumsum(np.hypot(*np.diff(Q,axis=0).T))]; n=max(8,int(d[-1]/adim)); s=np.linspace(0,d[-1],n,endpoint=False); return np.c_[np.interp(s,d,Q[:,0]),np.interp(s,d,Q[:,1])]
def cember(c,r,n=None,delik=False):
    n=n or max(20,int(2*pi*r/.12)); a=np.linspace(0,2*pi,n,endpoint=False); p=np.c_[c[0]+r*np.cos(a),c[1]+r*np.sin(a)]; return p[::-1] if delik else p
# --- dişliler
def cark(z,m,ogiv=1.25,dol=.49,kok=1.35):
    """Saat dişlisi: düz yanak, sivri kemer tepe"""
    rp=m*z/2; P=[]; w=2*pi/z*dol
    for i in range(z):
        a=2*pi*i/z
        for f,r in((-.5-.04,rp-kok*m),(-.5,rp-.9*m),(-.5,rp),(-.40,rp+.55*m),(-.2,rp+1.02*m),(0,rp+ogiv*m),(.2,rp+1.02*m),(.40,rp+.55*m),(.5,rp),(.5,rp-.9*m),(.54,rp-kok*m)): P.append((r*cos(a+f*w),r*sin(a+f*w)))
    return np.array(P)
def pinyon(z,m,dol=.38):
    rp=m*z/2; P=[]; w=2*pi/z*dol
    for i in range(z):
        a=2*pi*i/z
        for f,r in((-.6,rp-1.5*m),(-.5,rp-.6*m),(-.5,rp+.1*m),(-.38,rp+.5*m),(0,rp+.72*m),(.38,rp+.5*m),(.5,rp+.1*m),(.5,rp-.6*m),(.6,rp-1.5*m)): P.append((r*cos(a+f*w),r*sin(a+f*w)))
    return np.array(P)
def mandal(z,r,h):
    """Kurma dişlisi: kısa, yamuk diş"""
    P=[]
    for i in range(z):
        a=2*pi*i/z; w=2*pi/z
        for f,q in((-.36,-h/2),(-.17,h/2),(.17,h/2),(.36,-h/2)): P.append(((r+q)*cos(a+f*w),(r+q)*sin(a+f*w)))
    return np.array(P)
def esk_carki(z=15,R=2.3):
    """Kulüp dişli maşa çarkı"""
    P=[]
    for i in range(z):
        a=2*pi*i/z; w=2*pi/z
        for f,r in((.0,R*.80),(.30,R*.815),(.40,R*.86),(.43,R*.955),(.50,R),(.70,R*.975),(.71,R*.95),(.62,R*.90),(.60,R*.85),(.72,R*.80)): P.append((r*cos(a+f*w),r*sin(a+f*w)))
    return np.array(P)
def pencere(n,r0,r1,kol,res=.03,k=.25):
    """n kollu çarkın boşlukları"""
    X,Y=g(res,r1+.3); F=smax(np.hypot(X,Y)-r1,r0-np.hypot(X,Y),k); a=np.arctan2(Y,X); h=pi/n
    for s in(-1,1): t=s*h; F=smax(F,(-np.cos(t)*Y+np.sin(t)*X if s<0 else np.cos(t)*Y-np.sin(t)*X)+kol/2,k)
    F=np.where(np.abs(a)<h*1.6,F,1.); p=[q for q in kontur(X,Y,F,.1)][0]
    p=p if alan(p)<0 else p[::-1]; R=[]
    for i in range(n): c,s=cos(2*pi*i/n),sin(2*pi*i/n); R.append(p@np.array([[c,s],[-s,c]]))
    return R
# --- köprüler
def yumusak(P,n=10):
    P=[P[0]]+P+[P[-1]]; R=[]
    for i in range(1,len(P)-2):
        for q in range(n): t=q/n; R.append(tuple(.5*(2*P[i][e]+(P[i+1][e]-P[i-1][e])*t+(2*P[i-1][e]-5*P[i][e]+4*P[i+1][e]-P[i+2][e])*t*t+(3*P[i][e]-P[i-1][e]-3*P[i+1][e]+P[i+2][e])*t**3) for e in(0,1)))
    return R+[P[-1]]
AYR=yumusak([(-14.5,-2.9),(-9,-2.95),(-5.0,-2.95),(-3.1,-2.1),(-2.2,-.2),(-1.0,1.5),(.9,2.35),(3.1,2.6),(5.6,3.2)])  # iki köprünün ayrım çizgisi
def kopru_kovan():
    X,Y=g(); P=AYR+yumusak([(5.0,4.6),(4.9,6.2),(5.5,8.6),(7.4,12.2),(8.8,15)])+[(-15,15)]; F=cokgen(X,Y,P)+.09; F=smax(F,daire(X,Y,(0,0),RP),.35); F=smax(F,-daire(X,Y,DENGE,5.3),.5); return kontur(X,Y,F)[:1]
def kopru_tren():
    X,Y=g(); P=AYR[:-8]+[(4.0,2.2),(6,-6.7)]+yumusak([(5.7,-7.6),(4.9,-9.2),(4.75,-11.5),(5.1,-15)])+[(-15,-15)]; F=cokgen(X,Y,P)+.09; F=smax(F,daire(X,Y,(0,0),RP),.35); F=smax(F,-daire(X,Y,DENGE,5.3),.5); return kontur(X,Y,F)[:1]
def kopru_denge(tam=True):
    X,Y=g(); F=daire(X,Y,DENGE,2.15); F=smin(F,cokgen(X,Y,yumusak([(6.3,-.8),(6.75,2.0),(6.2,5.0),(5.95,7.4),(7.2,10.4),(8.6,13)])+yumusak([(14.2,6.0),(11.6,5.3),(9.9,3.6),(9.1,1.4),(9.3,-.8)])),.9); F=smax(F,daire(X,Y,(0,0),RP),.35); return kontur(X,Y,F)[:1]
def kopru_masa():
    X,Y=g(.04); F=daire(X,Y,MASA,1.15); F=smin(F,cokgen(X,Y,[(MASA[0]-.5,MASA[1]-.7),(6.0,-7.6),(7.0,-8.6),(8.4,-7.9),(10.3,-6.9),(9.9,-5.4),(MASA[0]+.9,MASA[1]+.4)])-.05,.6); return kontur(X,Y,F)[:1]
def oyuk():
    """Alt plakadaki oyuklar"""
    X,Y=g(); F=daire(X,Y,KOVAN,6.35); F=smin(F,daire(X,Y,(0,0),5.3),.05); F=smin(F,daire(X,Y,DENGE,5.1),.05); F=smin(F,daire(X,Y,ESK,2.75),.05); return kontur(X,Y,F)
def direkler():
    X,Y=g(); F=np.full(X.shape,9.)
    for v in V_KOVAN+V_TREN: F=np.minimum(F,daire(X,Y,v,1.75))
    F=smax(F,daire(X,Y,(0,0),RP-.05),.2); 
    for c,r in((KOVAN,6.3),(DENGE,5.2),(UCUNCU,4.25),(DORT,3.8),(ESK,2.7)): F=smax(F,-daire(X,Y,c,r),.15)
    return kontur(X,Y,F)
def direk_denge():
    X,Y=g(); F=smax(cokgen(X,Y,[(5.95,6.2),(5.95,7.4),(8.2,12.5),(14,6.2),(10.2,4.7)]),daire(X,Y,(0,0),RP-.05),.3); return kontur(X,Y,smax(F,-daire(X,Y,DENGE,5.2),.2))
if __name__=='__main__':
    from PIL import Image,ImageDraw
    N=1100; im=Image.new('RGB',(N,N),'#dfe6de'); d=ImageDraw.Draw(im); T=lambda p:[(N/2+x*N/30,N/2-y*N/30) for x,y in p]
    def ciz(L,f=None,o='#222'): 
        for i,p in enumerate(L): d.polygon(T(p),fill=f if alan(p)>0 else '#dfe6de',outline=o)
    ciz([cember((0,0),14)],'#cfcfc6'); ciz(oyuk(),'#bdbdb2'); ciz(direkler(),'#8f8f86'); ciz(direk_denge(),'#8f8f86')
    ot=lambda p,c,a=0: p@np.array([[cos(a),sin(a)],[-sin(a),cos(a)]])+np.array(c)
    ciz([ot(cark(80,.15),KOVAN)],'#e0b86a'); ciz([ot(cark(80,.125),MERKEZ)]+[ot(p,MERKEZ) for p in pencere(5,1.3,4.3,.6)],'#e6c47c'); ciz([ot(cark(80,.085),DORT)],'#e6c47c'); ciz([ot(cark(75,.105),UCUNCU)]+[ot(p,UCUNCU) for p in pencere(4,1.0,3.3,.5)],'#eed193')
    ciz([ot(esk_carki(),ESK)],'#9fb0c0'); ciz([cember(DENGE,4.6)],'#f0dca0')
    for c,z,m in((MERKEZ,10,.15),(UCUNCU,10,.125),(DORT,10,.105),(ESK,8,.085)): ciz([ot(pinyon(z,m),c)],'#667')
    for L,c in((kopru_kovan(),'#3a6'),(kopru_tren(),'#36a'),(kopru_denge(),'#a36'),(kopru_masa(),'#a60')):
        for p in L: d.line(T(np.vstack([p,p[:1]])),fill=c,width=4)
    for c,r in((KOVAN,3.9),(KURMA,2.4),(MASA,.6)): d.line(T(cember(c,r)),fill='#000',width=2)
    for v in V_KOVAN+V_TREN+[V_DENGE]+V_MASA+[CIT]: d.polygon(T(cember(v,.85)),fill='#24a')
    im.save('/tmp/plan.png'); print(KOVAN,KURMA,MASA)
