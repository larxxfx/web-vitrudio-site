"""sorular.py ve masa.py çizimlerini site dosyalarına çevirir: python3 paket.py KLASÖR (acilis, detay, dik, genis, masa .png). Olmayan atlanır."""
import sys,os; B=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,B+"/../satis3b")
import numpy as np; from PIL import Image, ImageFilter
import importlib.util as iu; _s=iu.spec_from_file_location("sp",B+"/../satis3b/paket.py"); _m=iu.module_from_spec(_s); _s.loader.exec_module(_m); tane=_m.tane
C=sys.argv[1].rstrip("/")+"/"; I=B+"/../../academy/img/"
def bordo(i): # derinin kahveye çalan yerini bordoya çeker, kâğıt ve pirince dokunmaz
    a=np.asarray(i.convert("RGB"),np.float32).copy(); r,g,b=a[...,0],a[...,1],a[...,2]; s=(r-np.minimum(g,b))/np.maximum(r,1); m=np.clip((s-.38)/.2,0,1)*np.clip((150-r)/50,0,1); a[...,1]=g*(1-.17*m); a[...,2]=b*(1+.02*m); return Image.fromarray(a.clip(0,255).astype(np.uint8))
def yaz(i,ad,w,q=82,g=1.2):
    o=i.resize((w,round(i.height*w/i.width)),Image.LANCZOS) if w!=i.width else i; o=tane(o.filter(ImageFilter.UnsharpMask(.8,40,1)),g); ad=I+ad
    o.save(ad,quality=q,**({"method":6} if ad.endswith("webp") else {})); print(os.path.basename(ad),o.size,os.path.getsize(ad)//1024,"KB")
def ac(ad): return bordo(Image.open(C+ad+".png")) if os.path.exists(C+ad+".png") else None
if a:=ac("acilis"): yaz(a,"dergi/sorular-acilis.webp",1760); yaz(a,"dergi/sorular-acilis-k.webp",760)
if a:=ac("detay"): yaz(a,"dergi/sorular-detay.webp",1500); yaz(a,"dergi/sorular-detay-k.webp",640)
if a:=ac("dik"): # telefonda başlık resmin alt yarısında durur: orası hafifçe koyulur
    x=np.asarray(a,np.float32); t=np.clip((np.arange(len(x))/len(x)-.34)/.20,0,1); t=t*t*(3-2*t); yaz(Image.fromarray((x*(1-.45*t)[:,None,None]).astype(np.uint8)),"dergi/sorular-dik.webp",1000)
if a:=ac("genis"):
    w,h=a.size; yaz(a,"evren/dergi-sorular.webp",1500); yaz(a,"evren/dergi-sorular-k.webp",750); k=round(w*630/1200); yaz(a.crop((0,(h-k)//2-round(h*.02),w,(h-k)//2-round(h*.02)+k)),"evren/dergi-sorular-paylas.jpg",1200,86)
if os.path.exists(C+"masa.png"): m=Image.open(C+"masa.png").convert("RGB"); yaz(m,"dergi/masa-b.webp",3840,70,.8); yaz(m,"dergi/masa.webp",2000,74,.8)
