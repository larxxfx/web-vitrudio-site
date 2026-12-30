"""Renderları siteye koyar: python3 yaz.py [slug...]"""
import sys,json,os
from PIL import Image,ImageChops
R='/home/claude/web-vitrudio-site'; C=R+'/img/katalog'; J=R+'/kaynak/evren/veri/katalog-oda.json'
import fcntl; _k=open("/tmp/yaz.lock","w"); fcntl.flock(_k,fcntl.LOCK_EX)
D=json.load(open(J)) if os.path.exists(J) else {}
L=sys.argv[1:] or 'dondurma plak dalis maket pati dagevi optik seramik kaplama bos'.split()
def kay(im,ad,w,q): im=im.resize((w,round(w*im.height/im.width)),Image.LANCZOS) if w!=im.width else im; im.save(f'{C}/{ad}.webp',quality=q,method=6,alpha_quality=92)
for s in L:
    v=[]
    for ek in('','-d'):
        y=next(k for k in('/root/oda/s/','/root/oda/c/') if os.path.exists(f'{k}{s}{ek}.png') and (s=='bos' or os.path.exists(f'{k}{s}{ek}.json')))
        im=Image.open(f'{y}{s}{ek}.png').convert('RGB')
        if s!='bos': im.putalpha(ImageChops.invert(Image.open(f'{y}{s}{ek}-m.png').convert('L'))); q=json.load(open(f'{y}{s}{ek}.json')); v+=[round(100*q[a],3) for a in 'xywh']
        if ek: kay(im,s+'-odad',1080 if im.width>=1080 else im.width,80)
        else: kay(im,s+'-oda',1800 if im.width>=1800 else im.width,82); kay(im,s+'-odak',640,82)
    if v: D[s]=v
    p=f'/tmp/dik/{s}-poster.png'
    if os.path.exists(p): Image.open(p).convert('RGB').save(f'{C}/{s}-d.webp',quality=80,method=6); os.system(f'cp /tmp/dik/{s}-d.mp4 {C}/{s}-d.mp4')
    print(s,y,[os.path.getsize(f'{C}/{s}-{e}.webp')//1024 for e in('oda','odak','odad')])
json.dump(D,open(J,'w'),indent=0)
