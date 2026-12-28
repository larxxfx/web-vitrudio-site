"""çizilen kareleri site dosyalarına çevirir: paketle.py [yatay tablet dikey]. c/ klasöründeki PNG'ler -> academy/img/dolap/cekmece/{düzen}.bin ve {düzen}-{no}.webp"""
import sys,os,io,struct,math
import numpy as np
from PIL import Image, ImageChops, ImageEnhance
B=os.path.dirname(os.path.abspath(__file__)); C=B+"/c/"; H=next(p for p in(B+"/../../academy/img/dolap/","/home/claude/web-vitrudio-site/academy/img/dolap/") if os.path.isdir(p))+"cekmece/"; os.makedirs(H,exist_ok=True)
def kenar(i,sag,alt): # gölge çerçevenin kenarında kesilmesin
    g,h=i.size; m=Image.new("L",(g,h),255); a=Image.new("L",(g,1)); a.putdata([round(255*max(0,min(1,min(x/(g*.02),(g-1-x)/(g*sag))))) for x in range(g)]); b=Image.new("L",(1,h)); b.putdata([round(255*max(0,min(1,min(y/(h*.02),(h-1-y)/(h*alt))))) for y in range(h)])
    m=ImageChops.multiply(a.resize((g,h)),b.resize((g,h))); r,gg,bb,al=i.split(); return Image.merge("RGBA",(r,gg,bb,ImageChops.multiply(al,m)))
_g=np.exp(-np.arange(-7,8)**2/(2*2.6**2)); _g/=_g.sum()
def _bl(x):
    x=np.pad(x,7,mode="edge"); x=sum(k*x[i:x.shape[0]-14+i] for i,k in enumerate(_g)); return sum(k*x[:,i:x.shape[1]-14+i] for i,k in enumerate(_g))
def puruz(i): # gölgenin saydamlığındaki çizim kumunu yumuşatır: hem şeritsiz durur hem küçük olur
    a=np.asarray(i).astype(np.float32); al=a[...,3]; m=(a[...,:3].max(2)<14)&(al<250)
    w=_bl(m*1.0); v=_bl(np.where(m,al,0)); a=a.copy(); a[...,3]=np.where(m&(w>.2),v/np.maximum(w,.01),al); return Image.fromarray(a.round().astype("uint8"),"RGBA")
def alt(i,d,n): # dolap yerde biter: ahşabın alt kenarı koyuya yumuşakça erir, altı tek renk kalır. Kenarın yeri cekmece.py kamerasından hesaplanır
    sut,sat,z1,ch,cw,k,q={"yatay":(6,3,.765,.20833,.26333,1,1),"tablet":(3,6,1.135,.17667,.30133,1,1),"dikey":(2,9,2.62,.27222,.462,2.1,1.5332)}[d]
    Y=z1-(n//sut+.5)*ch+.2; z=.0165*k; yat=d=="yatay"; ac=math.radians(-34 if yat else -30); ca,sa=math.cos(ac),math.sin(ac); br=(.235 if yat else 1)/cw; pp=(1.15 if yat else 3.1)/br
    D=.292*q; ty=-.06/br if yat else .72/br/(pp/(pp-D*ca))+D*sa; f0,f1=(-.39,.39) if yat else (-2.0,1.24)
    y=(ty+ca*Y-sa*z)*pp/(pp-(sa*Y+ca*z))*br; a=np.asarray(i).astype(np.float32); h=len(a); y=(y-f0)/(f1-f0)*h
    b=(.17 if yat else .11)*h; t=np.clip((np.arange(h)-(y-b))/b,0,1); t=(t*t*(3-2*t))[:,None,None]; return Image.fromarray((a*(1-t)+np.array([11,4,5])*t).round().astype("uint8"),"RGB")
KUCUK={"yatay":1600,"tablet":1000,"dikey":860}  # küçük ekranlara inen fon; büyüğü -b ile biter
isik=lambda i:ImageEnhance.Brightness(i).enhance(1.06)
def web(i,q,aq=75):
    if i.mode=="RGBA": al=i.getchannel("A"); i=isik(i.convert("RGB")); i.putalpha(al)
    else: i=isik(i)
    f=io.BytesIO(); i.save(f,"WEBP",quality=q,alpha_quality=aq,method=6); return f.getvalue()
for d in sys.argv[1:] or ("yatay","tablet","dikey"):
    sa,al=(.20,.12) if d=="yatay" else (.05,.05); P=[]
    for n in list(range(59))+["58b"]:
        i=Image.open(f"{C}{d}-kare-{n}.png").convert("RGBA"); P.append(web(kenar(puruz(i),sa,al),*((70,100) if n=="58b" else (56,75))))
    open(H+d+".bin","wb").write(struct.pack("<I",len(P))+struct.pack(f"<{len(P)}I",*map(len,P))+b"".join(P)); t=t2=0
    for n in range(17):
        y=f"{C}{d}-fon-{n}.png"
        if os.path.exists(y): f=alt(Image.open(y).convert("RGB"),d,n); v=web(f,66); open(f"{H}{d}-{n}-b.webp","wb").write(v); t+=len(v); e=KUCUK[d]; w_=web(f.resize((e,round(f.height*e/f.width)),Image.LANCZOS),70); open(f"{H}{d}-{n}.webp","wb").write(w_); t2+=len(w_)
    print(d,"paket",os.path.getsize(H+d+".bin")//1024,"KB, büyük",len(P[-1])//1024,"KB, 17 büyük fon",t//1024,"KB, 17 küçük",t2//1024,"KB")
