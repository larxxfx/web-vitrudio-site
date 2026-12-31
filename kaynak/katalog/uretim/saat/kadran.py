"""Kadran (eski/temiz) ve cam çizik dokuları"""
import numpy as np, random
from math import *
from PIL import Image,ImageDraw,ImageFont,ImageFilter
F='/root/yeni/saat/f/'; N=2600; R=15.65; S=N/2/R
rng=np.random.default_rng(7)
def gur(o,k=5,tohum=0):
    r=np.random.default_rng(tohum); a=np.zeros((N,N)); g=1; t=0
    for i in range(k): n=max(2,int(o*2**i)); a+=g*np.asarray(Image.fromarray((r.random((n,n))*255).astype('uint8')).resize((N,N),Image.BICUBIC),float)/255; t+=g; g*=.55
    return a/t
def P(r,a): return (N/2+r*S*sin(a),N/2-r*S*cos(a))
def yazi(d,t,x,y,boy,f,renk,ara=0):
    ft=ImageFont.truetype(F+f,int(boy*S)); w=sum(ft.getlength(c) for c in t)+ara*S*(len(t)-1); px=N/2+x*S-w/2
    for c in t: d.text((px,N/2-y*S),c,font=ft,fill=renk,anchor='ls'); px+=ft.getlength(c)+ara*S
def baski(M):
    d=ImageDraw.Draw(M); K=255
    for i in range(60):
        a=2*pi*i/60; d.line([P(14.05 if i%5 else 13.75,a),P(14.75,a)],fill=K,width=int(.085*S) if i%5 else int(.26*S))
    for r in(14.05,14.75): d.ellipse([N/2-r*S,N/2-r*S,N/2+r*S,N/2+r*S],outline=K,width=int(.06*S))
    for h in range(1,13):
        if h==6: continue
        a=2*pi*h/12; x,y=P(11.75,a); d.text((x,y+.12*S),str(h),font=ImageFont.truetype(F+'rakam.ttf',int(3.35*S)),fill=K,anchor='mm')
    # küçük saniye
    cx,cy=N/2,N/2+6.5*S
    for r,w in((3.75,.05),(3.35,.04)): d.ellipse([cx-r*S,cy-r*S,cx+r*S,cy+r*S],outline=K,width=int(w*S))
    for i in range(60):
        a=2*pi*i/60; r0=3.35-(.42 if i%5==0 else 0); q=lambda r:(cx+r*S*sin(a),cy-r*S*cos(a)); d.line([q(r0),q(3.75)],fill=K,width=max(2,int((.07 if i%5==0 else .035)*S)))
    for t,a in(('60',0),('15',pi/2),('30',pi),('45',3*pi/2)): d.text((cx+2.35*S*sin(a),cy-2.35*S*cos(a)),t,font=ImageFont.truetype(F+'rakam.ttf',int(.95*S)),fill=K,anchor='mm')
    yazi(d,'Yelkovan',0,5.2,1.75,'ince.ttf',K,.05); yazi(d,'17 TAŞ',0,3.75,.72,'yazi.ttf',K,.14)
    return M
if __name__=='__main__':
    yy,xx=np.mgrid[0:N,0:N]; r=np.hypot(xx-N/2,yy-N/2)/S; sub=np.hypot(xx-N/2,yy-N/2-6.5*S)/S
    b=np.asarray(baski(Image.new('L',(N,N),0)).filter(ImageFilter.GaussianBlur(.6)),float)/255
    for ad,yas in(('temiz',.42),('eski',1.)):
        n1,n2,n3=gur(5,6,1),gur(26,4,2),gur(150,3,3)
        tab=np.ones((N,N,3))*np.array([226,221,206])/255; a=np.arctan2(yy-N/2,xx-N/2); 
        kenar=np.clip((r-9.5+(n1-.5)*9)/6.5,0,1)**1.6*yas; kahve=np.array([176,142,94])/255; tab=tab*(1-.62*kenar[...,None])+kahve*.62*kenar[...,None]
        lek=np.clip((n2-.60)/.09,0,1)*np.clip((n1-.44)/.15,0,1)*(yas**2.6); tab=tab*(1-.5*lek[...,None])+np.array([120,88,52])/255*.5*lek[...,None]
        nok=np.clip((n3-.71)/.05,0,1)*np.clip((n1-.4)/.2,0,1)*(yas**2.2); tab=tab*(1-.72*nok[...,None])+np.array([70,52,36])/255*.72*nok[...,None]
        # nem halkası
        su=np.exp(-((np.hypot(xx-N*.70,yy-N*.33)/S-(4.4+(n1-.5)*3))/.16)**2)*(yas**4); tab*=1-.16*su[...,None]
        tab*=(1-.05*(sub<3.75))[...,None]; tab*=(1+.02*(n1-.5))[...,None]
        ink=b*(1-(.55*np.clip((n3-.56)/.08,0,1)*np.clip((n1-.42)/.2,0,1) if yas>.9 else .14*np.clip((n3-.6)/.08,0,1))); mur=np.array([32,33,38])/255; tab=tab*(1-ink[...,None]*.93)+mur*ink[...,None]*.93
        Image.fromarray((np.clip(tab,0,1)*255).astype('uint8')).save(f'/root/yeni/saat/f/kadran-{ad}.png')
    # cam çizikleri: ince kılcal + birkaç derin + buğulu ovma
    M=Image.new('L',(N,N),0); d=ImageDraw.Draw(M); q=random.Random(5)
    for i in range(420):
        x,y=q.random()*N,q.random()*N; L=q.uniform(20,380); a=q.gauss(.6,.8); k=q.uniform(-.0012,.0012); pt=[]
        for s in range(14): t=s/13*L; pt.append((x+t*cos(a+k*t),y+t*sin(a+k*t)))
        d.line(pt,fill=int(q.uniform(30,130)),width=q.choice((1,1,2)))
    for i in range(11):
        x,y=q.gauss(N/2,N*.22),q.gauss(N/2,N*.22); L=q.uniform(250,900); a=q.gauss(.5,.5); k=q.uniform(-.0006,.0006); d.line([(x+t*cos(a+k*t),y+t*sin(a+k*t)) for t in np.linspace(0,L,30)],fill=255,width=q.choice((3,4,5)))
    m=np.asarray(M.filter(ImageFilter.GaussianBlur(.8)),float)/255; ov=np.clip((gur(7,5,9)-.52)/.2,0,1)*np.clip((gur(90,3,10)-.45)/.3,0,1); m=np.clip(m+.16*ov,0,1); Image.fromarray((m*255).astype('uint8')).save('/root/yeni/saat/f/cizik.png')
    a=Image.open('/root/yeni/saat/f/kadran-eski.png').resize((700,700)); c=Image.open('/root/yeni/saat/f/kadran-temiz.png').resize((700,700)); e=Image.open('/root/yeni/saat/f/cizik.png').convert('RGB').resize((700,700)); s=Image.new('RGB',(2100,700)); [s.paste(i,(k*700,0)) for k,i in enumerate((a,c,e))]; s.save('/tmp/sa/kadran.png')
