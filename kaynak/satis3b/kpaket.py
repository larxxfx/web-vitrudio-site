"""python kpaket.py durgun|film : k3s çıktısını img/kitap3'e koyar"""
import sys,os
from PIL import Image,ImageFilter
K='/home/claude/is/cikti/k3s/'; H='/home/claude/p2/img/kitap3/'; os.makedirs(H,exist_ok=True)
import numpy as np
def ton(im):
    # kırmızı kapak ve kurdele bordoya, turuncu ahşap biraz daha doğal cevize; bütün karelere aynı işlem
    a=np.asarray(im.convert('RGB')).astype(np.float32)/255; r,g,b=a[...,0],a[...,1],a[...,2]
    mx=a.max(-1); d=mx-a.min(-1); st=d/np.maximum(mx,1e-4)
    h=(g-b)/np.maximum(d,1e-4)                    # kırmızı bölgede renk açısı (0 kırmızı, 1 sarı)
    kir=np.clip((st-.6)/.2,0,1)*np.clip((.22-h)/.12,0,1)*np.clip((h+.03)/.05,0,1)*(r>=mx-1e-6)*np.clip(d/.1,0,1)
    ah=np.clip((st-.55)/.25,0,1)*np.clip((h-.2)/.12,0,1)*(r>=mx-1e-6)
    a[...,2]+=kir*r*.12; a[...,0]*=1-.17*kir
    L=(.3*r+.59*g+.11*b)[...,None]; k=(.16*ah)[...,None]; a=a*(1-k)+L*k
    return Image.fromarray((np.clip(a,0,1)*255+.5).astype('uint8'))
def yaz(im,ad,q):
    im.save(H+ad+'.webp',quality=q,method=6); print(ad,im.size,os.path.getsize(H+ad+'.webp')//1024,'KB')
if sys.argv[1]=='durgun':
    if os.path.exists(K+'k100.png'):
        k=ton(Image.open(K+'k100.png')); yaz(k,'son-3840',80); yaz(k.resize((2000,1125),3).filter(ImageFilter.UnsharpMask(.8,40,2)),'son-2000',82); yaz(k.resize((1200,675),3).filter(ImageFilter.UnsharpMask(.6,40,2)),'son-1200',82)
    if os.path.exists(K+'d100.png'):
        d=ton(Image.open(K+'d100.png')); yaz(d,'son-d-b',82); yaz(d.resize((1000,860),3),'son-d',82)
else:
    for i in range(22): yaz(ton(Image.open(f'{K}film/{i:02d}.png')),f'k-{i:02d}',76)
