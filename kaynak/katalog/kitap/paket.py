"""python paket.py <render.png>: masa görselleri ve sayfaların üstüne düşen ışık"""
import sys,numpy as np
from PIL import Image,ImageFilter
R='/home/claude/web-vitrudio-site/img/katalog/'
im=Image.open(sys.argv[1]).convert('RGB'); W,H=im.size; w=W*.40/.94; cx=W*.648936; cy=H/2
im.save(R+'kitap.webp',quality=84,method=6)
# telefon: sağ sayfa ve çevresi
dar=im.crop((round(cx-w*.62),0,round(cx+w*.80),H)); 
d=Image.new('RGB',im.size); k=min(1,1900/W); im.resize((round(W*k),round(H*k)),Image.LANCZOS).save(R+'kitap-dar.webp',quality=80,method=6)
s=im.crop((round(cx-w/2),round(cy-w*.3125),round(cx+w/2),round(cy+w*.3125))).resize((1200,750),Image.LANCZOS)
a=np.asarray(s).astype(float); kag=np.percentile(a.reshape(-1,3),88,axis=0); print('kağıt',kag.round(),'#%02x%02x%02x'%tuple(int(x) for x in kag))
l=(a/kag).mean(2); al=np.clip(1-l,0,1); al=np.asarray(Image.fromarray((al*255).astype('uint8')).filter(ImageFilter.GaussianBlur(1.6))).astype(float)/255
koyu=np.array([46,27,16]); al=np.clip(al*1.12,0,.85)
o=np.dstack([np.tile(koyu,(750,1200,1)).astype('uint8'),(al*255).round().astype('uint8')]); Image.fromarray(o,'RGBA').save(R+'kitap-golge.webp',quality=90,method=6,exact=True)
import os
for f in('kitap','kitap-dar','kitap-golge'): print(f,os.path.getsize(R+f+'.webp')//1024,'KB')
# düz keten dokusu: görselin dışında kalan yerler için döşenir
c=im.crop((round(W*.10),round(H*.08),round(W*.10)+720,round(H*.08)+720)); a=np.asarray(c).astype(float); b=np.asarray(c.filter(ImageFilter.GaussianBlur(40))).astype(float); ort=a.reshape(-1,3).mean(0); d=a-b
n=600; t=d[60:660,60:660].copy(); g=np.linspace(0,1,60)[:,None,None]; t[:60]=t[:60]*g+d[660:720,60:660]*(1-g); g2=g.transpose(1,0,2); t2=t.copy(); t2[:,:60]=t[:,:60]*g2+np.vstack([d[60:660,660:720]])*(1-g2)
Image.fromarray(np.clip(t2+ort,0,255).astype('uint8')).resize((600,600),Image.LANCZOS).save(R+'keten.webp',quality=70,method=6); print('keten #%02x%02x%02x'%tuple(int(x) for x in ort),os.path.getsize(R+'keten.webp')//1024,'KB')
if len(sys.argv)>2: # ana sayfa ve paylaşım görseli
    e=Image.open(sys.argv[2]).convert('RGB'); W,H=e.size; e.save(R+'kitap-ana.webp',quality=82,method=6)
    d=e.crop((round(W*.36),0,W,H)); d=d.resize((1200,round(1200*d.height/d.width)),Image.LANCZOS); d.save(R+'kitap-ana-dar.webp',quality=80,method=6); print('dar',d.size)
    p=e.crop((round(W*.13),0,W,round(W*.87*630/1200))); p.resize((1200,630),Image.LANCZOS).save(R+'paylas.jpg',quality=86,optimize=True); print(os.path.getsize(R+'kitap-ana.webp')//1024,'KB')
