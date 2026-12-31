"""36 kareyi nötr gri + saydam webp yapıp <model>.bin olarak paketler; önce seyrek, sonra aralar. Ayrıca ilk.webp (boyalı)."""
import sys,json,struct,io,os; sys.path.insert(0,'/root/yeni/kuyum'); import numpy as np; from PIL import Image; from renk import boya
O='/home/claude/web-vitrudio-site/ornek/katalog/kuyum/'; K='/root/yeni/kuyum/k/tam/'
for m in('alyans','cekic','sovalye'):
    B=[]
    for i in sorted(range(36),key=lambda i:(0 if i%4==0 else 1 if i%2==0 else 2,i)):
        p=f'{K}{m}-{i:02d}.png'
        if not os.path.exists(p): continue
        a=np.asarray(Image.open(p).convert('RGBA')).astype(float); g=(a[...,:3]@np.array((.3,.59,.11))*1.04).clip(0,255); im=Image.fromarray(np.dstack([g,g,g,a[...,3]]).astype('uint8')); b=io.BytesIO(); im.save(b,'WEBP',quality=82,method=6,alpha_quality=90); B.append((i,b.getvalue()))
    if not B: continue
    h=json.dumps([[i,len(b)] for i,b in B],separators=(',',':')).encode(); open(O+m+'.bin','wb').write(struct.pack('<I',len(h))+h+b''.join(b for _,b in B)); print(m,len(B),os.path.getsize(O+m+'.bin')//1024,'KB')
p=K+'alyans-05.png'
if os.path.exists(p): boya(p,(250,206,122)).save(O+'ilk.webp',quality=86,method=6)
