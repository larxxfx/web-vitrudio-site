"""Not defteri sahnesinin dokuları (28 Aralık): keten örgü, mürekkep yazı, çizim, kahve köpüğü. Hepsi kendi üretimimiz."""
import numpy as np, sys, math
from scipy import ndimage as nd
from PIL import Image, ImageDraw, ImageFont
R=np.random.default_rng(7); C="/home/claude/is/n2/"
def gur(h,w,s,tohum=None,q=1):
    """s piksel dalga boyunda yumuşak gürültü, ort 0 std 1"""
    r=np.random.default_rng(tohum if tohum is not None else R.integers(1e9)); k=max(1,s/3); a=r.standard_normal((int(h/k)+8,int(w/k)+8)).astype(np.float32); a=nd.gaussian_filter(a,1.3); z=nd.zoom(a,(h/(a.shape[0]-6),w/(a.shape[1]-6)),order=3)[:h,:w]; return (z-z.mean())/z.std()
def lin(c): c=np.asarray(c,np.float32); return np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4)
def srgb(c): c=np.clip(c,0,1); return np.where(c<=.0031308,c*12.92,1.055*c**(1/2.4)-.055)
def hexl(h): return lin([int(h[i:i+2],16)/255 for i in (1,3,5)])
def kaydet(a,ad,k=8):
    if k==16: Image.fromarray((np.clip(a,0,1)*65535).astype(np.uint16)).save(C+ad)
    else: Image.fromarray((np.clip(a,0,1)*255+.5).astype(np.uint8)).save(C+ad)
def keten(W=9216,H=6912,mm=1100.):
    px=W/mm; p=.80*px; yy=np.arange(H,dtype=np.float32)[:,None]; xx=np.arange(W,dtype=np.float32)[None,:]
    # iplikler dümdüz değil: her iplik kendi yolunda hafif gezer
    dx=gur(H,W,60*px,1)*1.3*px+gur(H,W,9*px,2)*.16*px; dy=gur(H,W,60*px,3)*1.3*px+gur(H,W,9*px,4)*.16*px
    u=(xx+dx)/p; v=(yy+dy)/p; iu=np.floor(u).astype(np.int32); iv=np.floor(v).astype(np.int32); fu=u-iu-.5; fv=v-iv-.5; del u,v
    n=4000; r=np.random.default_rng(5); ka=r.normal(1,.17,n).astype(np.float32); kb=r.normal(1,.17,n).astype(np.float32); ta=r.normal(0,1,n).astype(np.float32); tb=r.normal(0,1,n).astype(np.float32)
    # budak: iplik boyunca yer yer kalınlaşma
    ba=gur(H,W,3.2*px,8); 
    wa=.43*ka[iu%n]*(1+.10*ba); wb=.43*kb[iv%n]*(1-.10*ba)
    sg=np.where((iu+iv)%2==0,1.,-1.).astype(np.float32)
    ha=np.sqrt(np.clip(1-(fu/wa)**2,0,1))*(.62+.38*sg*np.cos(np.pi*fv)); hb=np.sqrt(np.clip(1-(fv/wb)**2,0,1))*(.62-.38*sg*np.cos(np.pi*fu))
    h=np.maximum(ha,hb); ust=ha>hb; ton=np.where(ust,ta[iu%n],tb[iv%n]); lif=gur(H,W,2.2,9)
    h=nd.gaussian_filter(h,.55)
    kaydet(h,"keten-h.png")
    a=.80+.20*np.clip(h,0,1)**.8; a*=1+.035*ton+.022*lif+.018*gur(H,W,70*px,10)
    renk=hexl("#EDE3D2")[None,None,:]; sicak=(1+np.stack([.012*ton,0*ton,-.022*ton],-1)); kaydet(srgb(a[...,None]*renk*sicak),"keten-r.png"); print("keten",px)
MM=28; W,H=148*MM,210*MM
YF="/home/claude/is/yaziaday/ttf/%s.ttf"
def murekkep(m,tohum=1,koyu=1.0,kal=.05,renk=(2.75,2.25,1.30)):
    """m: 0..1 kaba yazı maskesi. Döner: kağıt çarpanı (H,W,3), mürekkep yoğunluğu"""
    h,w=m.shape; ex=gur(h,w,7*MM,tohum)*.26*MM+gur(h,w,2.2*MM,tohum+1)*.055*MM; ey=gur(h,w,7*MM,tohum+2)*.30*MM+gur(h,w,2.2*MM,tohum+3)*.055*MM
    yy,xx=np.mgrid[0:h,0:w].astype(np.float32); m=nd.map_coordinates(m,[yy+ey,xx+ex],order=1); b=m>.5
    d=nd.distance_transform_edt(b)-nd.distance_transform_edt(~b)
    bas=gur(h,w,5*MM,tohum+5)*.034*MM+gur(h,w,.16*MM,tohum+6)*.016*MM; d=d+bas+kal*MM
    a=np.clip(d/(.05*MM)+.5,0,1); ic=np.clip(d/(.24*MM),0,1.4); kn=np.exp(-((d-.045*MM)/(.04*MM))**2)
    y=a*(.62+.42*ic+.22*kn+.13*gur(h,w,4*MM,tohum+7)+.05*gur(h,w,.3*MM,tohum+8)); y=np.clip(y,0,1.9)
    sac=np.clip(d/(.30*MM)+.62,0,1)**3*.05*(d<0)  # liflere sızan ince hale
    y=y*koyu+sac; em=np.array(renk,np.float32)*1.15; return np.exp(-y[...,None]*em),np.clip(y,0,1)
def zemin(tohum,ust=1.):
    r=1-.010*np.abs(gur(H,W,26*MM,tohum))[...,None]*np.array([.6,1,1.8],np.float32); r=r*(1+.010*gur(H,W,.35*MM,tohum+1)[...,None]); k=hexl("#F3ECDD")*r
    im=Image.new("L",(W,H),255); q=ImageDraw.Draw(im); 
    for y in range(12,205,5):
        for x in range(9,145,5): q.ellipse((x*MM-3.4,y*MM-3.4,x*MM+3.4,y*MM+3.4),fill=150)
    n=np.asarray(im.resize((W,H)),np.float32)/255; n=1-(1-nd.gaussian_filter(n,1.2))*(.8+.35*gur(H,W,1.5*MM,tohum+2)); return k*n[...,None]
def yazi(font="la-belle-aurore",em=14.2,sat=17.2,x0=13,y0=33,satirlar=("Merhaba,","küçük bir kafem var.","Menü, fotoğraflar","ve yol tarifi olan","bir site istiyorum."),tohum=11):
    F0=ImageFont.truetype(YF%font,int(em*MM)); xh=lambda f:-f.getbbox("n",anchor="ls")[1]; Fr=ImageFont.truetype(YF%"nothing-you-could-do",500); Fr=ImageFont.truetype(YF%"nothing-you-could-do",int(500*xh(F0)/xh(Fr))); r=np.random.default_rng(tohum); m=np.zeros((H,W),np.float32); yol={}
    for i,s in enumerate(satirlar):
        x=(x0+r.normal(0,1.0)+(3 if i==0 else 0))*MM; eg=r.normal(-.012,.006); y=(y0+i*sat+r.normal(0,.35))*MM; xs=x
        for j,ch in enumerate(s):
            tc="g" if ch=="ğ" else ch; F=Fr if ch=="r" else F0; ol=1+r.normal(0,.028); aci=r.normal(0,1.1); g=Image.new("L",(int(em*MM*2.4),int(em*MM*2.4)),0); q=ImageDraw.Draw(g); o=int(em*MM*.7); tb=int(em*MM*1.5); q.text((o,tb),tc,font=F,fill=255,anchor="ls")
            if ch=="ğ":
                bb=F.getbbox("g",anchor="ls"); cx=o+(bb[0]+bb[2])/2+.12*em*MM; cy=tb-.40*em*MM; pts=[(cx+(t-.5)*.21*em*MM,cy+.075*em*MM*(1-abs(2*t-1)**2.6)-.025*em*MM*t) for t in np.linspace(0,1,40)]; [q.ellipse((a-.02*em*MM,b-.02*em*MM,a+.02*em*MM,b+.02*em*MM),fill=255) for a,b in pts]
            g=g.rotate(aci,center=(o,tb),resample=Image.BICUBIC,expand=False); 
            if abs(ol-1)>.002: g=g.transform(g.size,Image.AFFINE,(1/ol,0,o-o/ol,0,1/ol,tb-tb/ol),Image.BICUBIC)
            a=np.asarray(g,np.float32)/255; X=int(x-o); Y=int(y+eg*(x-xs)+r.normal(0,.10)*MM-tb-(.24*em*MM if ch=="²" else 0)); 
            ya,xa=max(0,Y),max(0,X); yb,xb=min(H,Y+a.shape[0]),min(W,X+a.shape[1]); m[ya:yb,xa:xb]=np.maximum(m[ya:yb,xa:xb],a[ya-Y:yb-Y,xa-X:xb-X])
            nx=s[j+1] if j+1<len(s) else ""; adv=F.getlength(tc)*(.88 if ch=="r" else 1); x+=adv*ol+(r.normal(0,.22)*MM if ch!=" " else r.normal(-.3,.6)*MM)
        yol[i]=x/MM
    print("satır sonu mm",yol); return m
class El:
    def __init__(s,tohum): s.r=np.random.default_rng(tohum); s.im=Image.new("L",(W,H),0); s.q=ImageDraw.Draw(s.im)
    def cz(s,p,k=.42,tit=.16,kapali=False):
        """mm noktalar; el titremesi ve basınç"""
        p=np.array(p,float); 
        if len(p)==2: p=np.array([p[0]+(p[1]-p[0])*t for t in np.linspace(0,1,4)]); 
        p=p+s.r.normal(0,tit,p.shape); n=len(p); t=np.linspace(0,n-1,max(30,int(np.abs(np.diff(p,axis=0)).sum()*6)))
        from scipy.interpolate import make_interp_spline
        f=make_interp_spline(np.arange(n),p,k=min(3,n-1)); a=f(t); w=k*(1+.16*np.sin(t*1.7+s.r.uniform(0,6))); u=np.linspace(0,1,len(t)); w=w*np.clip(.55+3*u,0,1)*np.clip(.45+4*(1-u),0,1)
        for (x,y),e in zip(a,w): s.q.ellipse(((x-e/2)*MM,(y-e/2)*MM,(x+e/2)*MM,(y+e/2)*MM),fill=255)
    def dik(s,x0,y0,x1,y1,k=.42):
        o=lambda: s.r.normal(0,.55)
        for a,b in (((x0-.8,y0+o()),(x1+1,y0+o())),((x1+o(),y0-.9),(x1+o(),y1+.8)),((x1+.8,y1+o()),(x0-1,y1+o())),((x0+o(),y1+.7),(x0+o(),y0-.8))): s.cz([a,b],k)
def cizim(tohum=4):
    e=El(tohum); X0,Y0,X1,Y1=26,44,126,150
    e.dik(X0,Y0,X1,Y1,.5); e.cz([(X0,Y0+9),(X1,Y0+8.6)])
    for i in range(3): c=(X0+5+i*4,Y0+4.4); e.cz([(c[0]+1.1*math.cos(t),c[1]+1.1*math.sin(t)) for t in np.linspace(.2,6.7,9)],.36,.05)
    for i,(a,b) in enumerate(((86,95),(99,108),(112,121))): e.cz([(a+(b-a)*t,Y0+4.6+.5*math.sin(t*14)) for t in np.linspace(0,1,9)],.36,.08)
    # büyük fotoğraf: fincan
    e.dik(X0+6,Y0+15,X0+58,Y0+58); cx,cy=X0+31,Y0+41
    e.cz([(cx+11*math.cos(t),cy-8+2.6*math.sin(t)) for t in np.linspace(.1,6.6,14)],.42,.10); e.cz([(cx-11,cy-7.6),(cx-9.6,cy-1),(cx-6,cy+4.4),(cx,cy+5.6),(cx+6,cy+4.2),(cx+9.6,cy-1),(cx+11,cy-7.8)],.46,.10)
    e.cz([(cx+10.6,cy-5),(cx+15.4,cy-6),(cx+15.6,cy-1),(cx+9.2,cy+1.0)],.42,.08); e.cz([(cx+17*math.cos(t),cy+6.4+3.1*math.sin(t)) for t in np.linspace(-.35,3.5,12)],.42,.10)
    for k in (-4,1,6): e.cz([(cx+k,cy-13),(cx+k+1.6,cy-15.4),(cx+k-.8,cy-18),(cx+k+1,cy-20.6)],.34,.10)
    # menü satırları
    for i in range(5):
        y=Y0+19+i*8.4; b=X0+66; L=[17,14,19,12,16][i]; e.cz([(b+L*t,y+.75*math.sin(t*L*1.5+i)) for t in np.linspace(0,1,int(L*.9))],.38,.14); e.cz([(X1-9+t*4.6,y+.6*math.sin(t*9+i)) for t in np.linspace(0,1,6)],.38,.10)
    # alt: harita ve iğne
    e.dik(X0+6,Y0+65,X0+58,Y1-7); e.cz([(X0+6,Y0+86),(X0+20,Y0+80),(X0+36,Y0+84),(X0+58,Y0+76)]); e.cz([(X0+24,Y0+65),(X0+27,Y0+80),(X0+23,Y1-7)]); e.cz([(X0+45,Y0+65),(X0+43,Y0+78),(X0+49,Y1-7)])
    px,py=X0+36,Y0+79; e.cz([(px,py),(px-3.6,py-6),(px-3.4,py-9.6),(px,py-11.6),(px+3.4,py-9.6),(px+3.6,py-6),(px+.1,py+.2)],.5,.06); e.cz([(px+1.2*math.cos(t),py-7.8+1.2*math.sin(t)) for t in np.linspace(0,6.6,9)],.42,.04)
    e.dik(X0+66,Y0+68,X1-10,Y0+78); 
    for i in range(3): e.cz([(X0+66+(24-i*5)*t,Y0+85+i*5+.5*math.sin(t*20+i)) for t in np.linspace(0,1,18)],.36,.12)
    # sayfadan yazıya ok
    e.cz([(112,166),(121,171),(131,169),(137,162)],.42,.12); e.cz([(133.4,162.6),(137.2,161.6),(138.2,165.6)],.42,.06)
    return np.asarray(e.im,np.float32)/255
def odev():
    """Çiz Hocam masası: kareli kâğıtta çözülmüş soru. x² - 4x + 3 = 0, kökler 1 ve 3, tepe (2, -1)"""
    k=hexl("#F6F2E8")*(1-.010*np.abs(gur(H,W,26*MM,31))[...,None]*np.array([.6,1,1.8],np.float32))*(1+.010*gur(H,W,.35*MM,32)[...,None]); n=np.ones((H,W),np.float32)
    for x in range(4,148,5): n[:,int(x*MM)-2:int(x*MM)+2]*=.80
    for y in range(5,210,5): n[int(y*MM)-2:int(y*MM)+2,:]*=.80
    n=nd.gaussian_filter(n,1.0); k=k*(1-(1-n)[...,None]*np.array([.85,.55,.35],np.float32))
    m=yazi("la-belle-aurore",13.5,15.0,17,34,("x² - 4x + 3 = 0","(x - 1)(x - 3) = 0","x = 1,  x = 3"),21); e=El(8); ox,oy,b=44,150,17
    e.cz([(ox-22,oy),(ox+20,oy+.3),(ox+76,oy-.2)],.36,.10); e.cz([(ox,oy+27),(ox+.2,oy-20),(ox-.1,oy-58)],.36,.10); e.cz([(ox+72.5,oy-2.4),(ox+76.4,oy-.2),(ox+72.8,oy+2.2)],.34,.05); e.cz([(ox-2.3,oy-54.4),(ox-.1,oy-58.4),(ox+2.2,oy-54.6)],.34,.05)
    e.cz([(ox+t*b,oy-(t*t-4*t+3)*b*.92) for t in np.linspace(-.02,4.02,16)],.46,.07)
    for t in (1,2,3): e.cz([(ox+t*b,oy-1.6),(ox+t*b+.1,oy+1.7)],.36,.05)
    for t in (1,3): e.cz([(ox+t*b+2.9*math.cos(a),oy+2.7*math.sin(a)) for a in np.linspace(.3,6.9,12)],.42,.08)
    e.cz([(17,71.2),(48,72.6),(76,71.0)],.42,.16)
    F=ImageFont.truetype(YF%"la-belle-aurore",int(9*MM)); q=e.q
    for t,s_ in ((1,"1"),(3,"3")): q.text(((ox+t*b+(-9 if t==1 else 3.2))*MM,(oy+10)*MM),s_,font=F,fill=255,anchor="ls")
    q.text(((ox+4*b+9)*MM,(oy+8.6)*MM),"x",font=F,fill=255,anchor="ls"); q.text(((ox-9)*MM,(oy-52)*MM),"y",font=F,fill=255,anchor="ls")
    m=np.maximum(m,np.asarray(e.im,np.float32)/255); kl,y=murekkep(m,70,.86,.05,(1.75,1.72,1.62)); kaydet(srgb(k*kl),"odev.png"); kaydet(y,"murekkep-odev.png"); print("ödev")
def sayfalar(font):
    for ad,m,t in (("sag",yazi(font),20),("sol",cizim(),60)):
        k,y=murekkep(m,t,1.15,.055 if ad=='sag' else .13); z=zemin(t+30); kaydet(srgb(z*k),f"sayfa-{ad}.png"); kaydet(y,f"murekkep-{ad}.png"); print(ad)
    kaydet(srgb(zemin(99)),"sayfa-bos.png")
def kopuk(n=2048):
    """Türk kahvesi köpüğü: açık-koyu ebru + kabarcıklar. Daire içi."""
    yy,xx=np.mgrid[0:n,0:n].astype(np.float32); x=(xx/n-.5)*2; y=(yy/n-.5)*2; r=np.hypot(x,y)
    wx=gur(n,n,520,1)*70+gur(n,n,190,2)*26; wy=gur(n,n,520,3)*70+gur(n,n,190,4)*26; a=gur(n,n,330,5)*.8+gur(n,n,120,6)*.45+gur(n,n,40,7)*.22; e=nd.map_coordinates(a,[yy+wy,xx+wx],order=1,mode="reflect")
    f=1/(1+np.exp(-(e*.62+.62+1.6*np.clip((r-.84)/.14,0,1)))) # açık köpük payı
    h=.35*f; rg=np.random.default_rng(12); im=np.zeros((n,n),np.float32); ic=np.zeros((n,n),np.float32); doluluk=np.zeros((n,n),bool)
    for R0,R1,k in ((14,24,26),(8,14,380),(4,8,6500),(2.0,4.0,42000)):
        for _ in range(k):
            q=rg.uniform(R0,R1); th=rg.uniform(0,2*math.pi); rr=.995*math.sqrt(rg.uniform(0,1)) if rg.uniform()<.55 else .995-abs(rg.normal(0,.085)); cx=(rr*math.cos(th)/2+.5)*n; cy=(rr*math.sin(th)/2+.5)*n
            i0,i1,j0,j1=int(cy-q-1),int(cy+q+2),int(cx-q-1),int(cx+q+2)
            if i0<0 or j0<0 or i1>n or j1>n: continue
            if f[int(cy),int(cx)]<.35 and rg.uniform()<.8: continue
            sy,sx=np.ogrid[i0:i1,j0:j1]; d=np.hypot(sx-cx,sy-cy)/q; ko=d<1
            if (doluluk[i0:i1,j0:j1]&ko).any(): continue
            doluluk[i0:i1,j0:j1]|=ko; im[i0:i1,j0:j1]=np.maximum(im[i0:i1,j0:j1],np.sqrt(np.clip(1-d*d,0,1))*q/30); ic[i0:i1,j0:j1]=np.maximum(ic[i0:i1,j0:j1],ko*np.clip(1-d,0,1)**.6)
    h=h*.4+im; kaydet(h/h.max(),"kopuk-h.png")
    ko=hexl("#2C160C"); ac=hexl("#8A6040"); or_=hexl("#54301A"); g=f[...,None]; c=np.where(g<.5,ko+(or_-ko)*g*2,or_+(ac-or_)*(g*2-1)); c=c*(1+.10*gur(n,n,14,20)[...,None]); c=c*(1-.55*(ic[...,None]>0)*np.clip(ic[...,None],0,.8)); kn=nd.gaussian_filter(im,1.0)-nd.gaussian_filter(im,3); hl=np.clip(nd.sobel(im,1)+nd.sobel(im,0),0,None); c=c*(1+1.1*np.clip(hl*1.4,0,.8)[...,None]); kaydet(srgb(c),"kopuk-r.png"); print("köpük")
if __name__=="__main__":
    for a in sys.argv[1:]:
        if a=="keten": keten()
        elif a=="kopuk": kopuk()
        elif a=="odev": odev()
        else: sayfalar(a)
