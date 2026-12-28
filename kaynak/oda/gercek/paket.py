"""python paket.py KAYNAK.png HEDEF_KÖK en:ek ... [q=86] : film tanesi, hafif keskinlik, webp"""
import sys, numpy as np, os
from PIL import Image, ImageFilter
def tane(im, g=1.6):
    a=np.asarray(im.convert("RGB"),np.float32); r=np.random.default_rng(3).standard_normal(a.shape[:2]).astype(np.float32); l=a.mean(2)/255
    return Image.fromarray((a+(r*g*(.5+1.0*np.sqrt(l)*(1-l)))[...,None]+.5).clip(0,255).astype(np.uint8))
def isle(k,hedef,isler,q=86,kes=None):
    im=Image.open(k).convert("RGB"); im=im.crop(kes) if kes else im
    for e in isler:
        w,ek=e.split(":"); w=int(w); o=im if w==im.width else im.resize((w,round(im.height*w/im.width)),Image.LANCZOS); o=o.filter(ImageFilter.UnsharpMask(.8,45,1)); o=tane(o); o.save(f"{hedef}{ek}.webp",quality=q,method=6); print(hedef+ek,o.size,os.path.getsize(f"{hedef}{ek}.webp")//1024,"KB")
if __name__=="__main__":
    q=next((int(a[2:]) for a in sys.argv if a.startswith("q=")),86); isle(sys.argv[1],sys.argv[2],[a for a in sys.argv[3:] if ":" in a],q)
