"""Makas kesiminin ucunu, saçın kendi tellerinden 2 boyutlu maske olarak çizer (render yok)."""
import sys; sys.path[:0]=['/root/yeni/kuafor']
import numpy as np, sac; from PIL import Image, ImageDraw
P,r=sac.tutam(dalga=.20,lam=3.0,bukle=130,tel=34,acil=1.42); N,M,_=P.shape; B=4.5; g=np.random.default_rng(5)
buk=np.repeat(np.arange(130),9*34); alt=np.repeat(np.arange(130*9),34)
L=B+.13+g.normal(0,.03,130)[buk]+g.normal(0,.035,1170)[alt]-.30*g.random(N)**(1/3.2)
K=48*2; px=K*10 # 48 px/cm, 2 kat örnekleme; birim 10 cm
UST,ALT=.30,.18; X0,X1=-.72,.72; W,H=int((X1-X0)*px),int((UST+ALT)*px); im=Image.new('L',(W,H),0); d=ImageDraw.Draw(im)
for i in range(N):
    z=-P[i,:,2]; zz=np.linspace(B-UST-.02,L[i],9); x=np.interp(zz,z,P[i,:,0]); q=[((a-X0)*px,(b-(B-UST))*px) for a,b in zip(x,zz)]
    d.line(q[:7],fill=255,width=2); d.line(q[6:],fill=255,width=1)
a=np.asarray(im.resize((W//2,H//2),Image.LANCZOS))/255.; h,w=a.shape; s=np.linspace(0,1,h)[:,None]; a=np.maximum(a,np.clip((.30-s)/.18,0,1))
o=int(1.2*48); m=a[:,:w-o].copy(); t=np.linspace(0,1,o)[None]; m[:,:o]=a[:,:o]*t+a[:,w-o:]*(1-t)
n=np.zeros((*m.shape,4),np.uint8); n[:,:,3]=(m*255).clip(0,255); f='/home/claude/web-vitrudio-site/ornek/katalog/kuafor/uc.webp'; Image.fromarray(n).save(f,quality=50,alpha_quality=80,method=6)
import os; print(m.shape,'uh',m.shape[0]/48,'ug',m.shape[1]/48,os.path.getsize(f)//1024,'KB'); Image.fromarray(n[:,:,3]).save('/tmp/ku/x2.png')
