# 5 cm altıgen mozaik: açık gri-mavi, seyrek lacivert çiçek. Döşenebilir doku + yükseklik
import numpy as np
from PIL import Image
R=2048; w=1/20 # 20 sütun = 1.0 m
import math
sat=2*round(1/(w*math.sqrt(3)/2)/2); # satır sayısı çift
h=1/sat
rng=np.random.default_rng(3)
y,x=np.mgrid[0:R,0:R]/R
best=np.full((R,R),9.); ikinci=np.full((R,R),9.); kim=np.zeros((R,R),int)
asp=(w*math.sqrt(3)/2)/h
for r in range(-1,sat+1):
    m=np.abs(y/h-r-.0)<1.6
    for c in range(-1,21):
        cx=(c+.5*(r%2))*w; cy=r*h
        dx=np.abs(x-cx); 
        ys,xs=np.where((dx<w*1.2)&m) if False else (None,None)
        a=slice(max(0,int((cy-h*1.5)*R)),min(R,int((cy+h*1.5)*R)+1)); b=slice(max(0,int((cx-w)*R)),min(R,int((cx+w)*R)+1))
        if a.start>=a.stop or b.start>=b.stop: continue
        X=np.abs(x[a,b]-cx)/w; Y=np.abs(y[a,b]-cy)*asp/w
        d=np.maximum(X,X*.5+Y*math.sqrt(3)/2)
        k=(r%sat)*20+(c%20); g=d<best[a,b]; best[a,b]=np.where(g,d,best[a,b]); kim[a,b]=np.where(g,k,kim[a,b])
r_,c_=kim//20,kim%20
lac=((r_%6==0)&(c_%5==0))|((r_%6==3)&((c_+3)%5==0))
ton=rng.normal(0,.022,(sat*20,))[kim]
acik=np.array([.86,.875,.885]); koyu=np.array([.13,.19,.33])
t=np.where(lac[...,None],koyu,acik)*(1+ton[...,None]*(1+lac[...,None]))
der=np.clip((.5-best)/.035,0,1); tas=np.clip((.5-best-.028)/.018,0,1)
gr=np.array([.62,.64,.655]); t=gr*(1-tas[...,None])+t*tas[...,None]
Image.fromarray((np.clip(t,0,1)*255).astype('uint8')).save('zemin.png')
Image.fromarray((np.clip(tas**.6,0,1)*255).astype('uint8')).save('zemin-h.png'); print(sat)
