"""Tezgâh fotoğrafı: 6 renge titreterek indir + tam renkli hâli"""
import numpy as np,sys; from PIL import Image,ImageEnhance
from piksel import RGB
H='/home/claude/web-vitrudio-site/ornek/katalog/tamir/'
a=Image.open(sys.argv[1]).convert('RGB'); a.resize((1280,800),Image.LANCZOS).save(H+'tezgah-renkli.webp',quality=80,method=6)
k=a.resize((320,200),Image.LANCZOS).point(lambda v:min(255,int(255*(v/255)**.78*1.04))); k=ImageEnhance.Color(ImageEnhance.Contrast(k).enhance(1.25)).enhance(1.45)
P=np.array(list(RGB.values()),float); x=np.asarray(k,float)
B=np.array([[0,32,8,40,2,34,10,42],[48,16,56,24,50,18,58,26],[12,44,4,36,14,46,6,38],[60,28,52,20,62,30,54,22],[3,35,11,43,1,33,9,41],[51,19,59,27,49,17,57,25],[15,47,7,39,13,45,5,37],[63,31,55,23,61,29,53,21]])/64
# iki renkli sıralı titreme: her piksel için en iyi (renk çifti, oran)
w=np.array([.30,.45,.25])*3; X=x.reshape(-1,3); en=np.full(len(X),1e18); C=np.zeros((len(X),3)); b=np.tile(B,(25,40)).reshape(-1)
for i in range(6):
    for j in range(i,6):
        d=P[j]-P[i]; dd=(w*d*d).sum(); t=np.clip(((X-P[i])*d*w).sum(1)/dd,0,1) if dd else np.zeros(len(X)); t=np.round(t*16)/16
        e=(w*(X-(P[i]+t[:,None]*d))**2).sum(1)+ .055*dd*t*(1-t)*4*.25*4
        m=e<en; en[m]=e[m]; C[m]=np.where((b[m]<t[m])[:,None],P[j],P[i])
o=Image.fromarray(C.reshape(200,320,3).astype(np.uint8)); o.save(H+'tezgah.webp',lossless=True,quality=100,method=6); o.resize((1280,800),0).save('/tmp/foto-6.png')
import os; print([os.path.getsize(H+f)//1024 for f in('tezgah.webp','tezgah-renkli.webp')])
