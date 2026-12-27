"""çizimleri site dosyalarına çevirir: web.py (önce ciz.sh)"""
import sys,os; from PIL import Image, ImageEnhance
B=os.path.dirname(os.path.abspath(__file__)); C=B+'/cikti/'; H=B+'/../../academy/img/dolap/'; os.makedirs(H,exist_ok=True)
def ac(ad,yedek): 
    p=C+ad+'.png'
    return Image.open(p if os.path.exists(p) else yedek).convert('RGB')
def yaz(i,ad,en=None,q=80):
    if en and i.width>en: i=i.resize((en,round(i.height*en/i.width)),Image.LANCZOS)
    i.save(H+ad+'.webp',quality=q,method=6); print(ad,i.size,os.path.getsize(H+ad+'.webp')//1024,'KB')
AC=lambda i,k:ImageEnhance.Contrast(ImageEnhance.Brightness(i).enhance(k)).enhance(1.03)
_ac=ac
def ac(ad,y): return AC(_ac(ad,y),{'y':1.16,'t':1.0,'d':.95}[ad[0]]) if 'kapali' in ad or 'bos' in ad else _ac(ad,y)
y=ac('y-kapali','/tmp/dy.png'); yaz(y,'yatay',None,78); yaz(y,'yatay-k',2000,78)
yaz(ac('t-kapali','/tmp/dt.png'),'tablet',None,76); yaz(ac('d-kapali','/tmp/dd.png'),'dikey',None,72)
yaz(ac('y-bos','/tmp/dyb.png'),'yatay-bos',1600,60); yaz(ac('t-bos','/tmp/dt.png'),'tablet-bos',900,60); yaz(ac('d-bos','/tmp/dd.png'),'dikey-bos',700,58)
u=ac('ust','/tmp/du.png'); u=ImageEnhance.Brightness(u).enhance(1.0); yaz(u,'ust',800,78); yaz(ac('yan','/tmp/dyan.png'),'yan',500,70)
g,h=y.size; a=y.crop((round(g*.17),round(h*.03),round(g*.83),round(h*.03)+round(g*.66*630/1200))); a.resize((1200,630),Image.LANCZOS).save(H+'paylas.jpg',quality=84)
