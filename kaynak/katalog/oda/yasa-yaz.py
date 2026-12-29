"""Yaşayan bina görselleri: çatı (gündüz, akşam, gece), çamaşırlar, bulut, güneş, ay evreleri, yıldız, kepenk. Çamaşır ve ışık yerlerini basar."""
from PIL import Image,ImageDraw
import numpy as np,random,os
S='/root/oda/s/'; C='/home/claude/web-vitrudio-site/img/katalog/'
def kay(im,ad,q=80): im.save(f'{C}{ad}.webp',quality=q,method=6,alpha_quality=90); print(ad,im.size,os.path.getsize(f'{C}{ad}.webp')//1024,'KB')
for g,w,h,ad in((12,1800,227,'cati'),(8,1300,246,'cati-dar')):
    for a in('gunduz','aksam','gece'):
        for k,ek in(('cati',''),('camasir','-bez')):
            i=Image.open(f'{S}cati-{g}-{a}-{k}.png').convert('RGBA'); kir=i.height-h; i=i.crop((0,kir,w,i.height))
            if k=='cati': x=np.array(i)[h-10:h-3,w//3:w//2,:3].reshape(-1,3).mean(0); print(ad,a,'beton','#%02x%02x%02x'%tuple(int(v) for v in x))
            elif a=='gunduz':
                A=np.array(i)[...,3]>40; c=A.any(0); r=[]; b=None
                for n,v in enumerate(c):
                    if v and b is None: b=n
                    if not v and b is not None: r.append((b,n)) if n-b>6 else 0; b=None
                print(ad,'bez',[(round(100*p/w,2),round(100*(1-q/w),2),round(100*np.argmax(A[:,p:q].any(1))/h,1)) for p,q in r])
            kay(i,f'{ad}-{a}{ek}',80 if k=='cati' else 74)
for n in('bulut1','bulut2'):
    i=Image.open(S+n+'.png').convert('RGBA'); kay(i.crop(i.getbbox()),n,70)
i=Image.open(S+'gunes.png').convert('RGBA'); kay(i.crop(i.getbbox()).resize((180,180),Image.LANCZOS),'gunes',80)
M=Image.new('RGBA',(1280,160))
for e in range(8):
    i=Image.open(f'{S}ay{e}.png').convert('RGBA'); i=i.crop(i.getbbox()).resize((156,156),Image.LANCZOS); M.paste(i,(e*160+2,2),i)
kay(M,'ay',78)
kay(Image.open(S+'kepenk.png').convert('RGB'),'kepenk',72)
q=random.Random(8)
for n in(1,2):
    i=Image.new('RGBA',(1400,900)); d=ImageDraw.Draw(i)
    for _ in range(80):
        x,y,r=q.uniform(3,1397),900*q.random()**1.3,q.choice([.8,.8,1.1,1.1,1.7]); d.ellipse((x-r,y-r,x+r,y+r),fill=q.choice([(255,255,255),(255,240,205),(205,220,255)])+(int(q.uniform(110,240)),))
    kay(i,f'yildiz{n}',60)
