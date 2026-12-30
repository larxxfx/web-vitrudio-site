"""Film şeritleri: geçirgenlik dokusu (siyah taban, delikler, kare numarası, kenar yazısı). Ölçüler mm."""
import sys,random; from PIL import Image,ImageDraw,ImageFont; import numpy as np
D='/root/yeni/dugun/doku/'; PX=16; F='/root/yeni/dugun/stint.ttf'
import glob; B=[f for f in glob.glob('/usr/share/fonts/**/*.ttf',recursive=True) if 'DejaVuSans-Bold.' in f or 'LiberationSans-Bold.' in f]; B=B[0] if B else F
def hol(d,x,y,w,h,r): d.rounded_rectangle([x*PX,y*PX,(x+w)*PX,(y+h)*PX],r*PX,fill=255)
def yatay(s): # s: 0..5
    L=234; im=Image.new('L',(L*PX,35*PX),9); m=Image.new('L',im.size,0); d=ImageDraw.Draw(im); q=ImageDraw.Draw(m); f=ImageFont.truetype(B,int(1.45*PX))
    for i in range(6):
        x=4+38*i; n=s*6+i+1; k=Image.open(D+f'{n:02d}.png').resize((36*PX,24*PX),Image.LANCZOS); im.paste(k.point(lambda v:int(6+v*.965)),(int((x)*PX),int(5.5*PX)))
        for a,t in((x+3,'KSP 400'),(x+16,str(n)),(x+33,f'{n}A')): d.text((a*PX,.28*PX),t,font=f,fill=225)
        d.text(((x+17)*PX,33.05*PX),str(n),font=f,fill=225); d.polygon([((x+15)*PX,33.4*PX),((x+15)*PX,34.6*PX),((x+16.1)*PX,34*PX)],fill=225); d.text(((x+35)*PX,33.05*PX),f'{n}A',font=f,fill=225)
        for b in range(14):
            if (n*7+b*b*3+b)%3: d.rectangle([(x+21+b*.55)*PX,33.5*PX,(x+21+b*.55+.3)*PX,34.6*PX],fill=215)
    for j in range(50):
        x=.9+4.75*j
        if x+1.98>L: break
        for y in(2.0,30.2): hol(q,x,y,1.98,2.8,.5)
    im.paste(255,mask=m); im.save(D+f'yatay{s}.png'); m.save(D+f'yatay{s}-m.png')
def dikey(s): # 12 kare, sinema düzeni
    L=236; im=Image.new('L',(35*PX,L*PX),9); m=Image.new('L',im.size,0); d=ImageDraw.Draw(im); q=ImageDraw.Draw(m); f=ImageFont.truetype(B,int(1.45*PX))
    for i in range(12):
        y=5.5+19*i; n=s*12+i+1; im.paste(Image.open(D+f'{n:02d}.png').resize((24*PX,16*PX),Image.LANCZOS).point(lambda v:int(6+v*.965)),(int(5.5*PX),int(y*PX)))
        for xx,t in((.25,f'{n}'),(33.0,'KSP 400' if i%2 else f'{n}A')):
            w=Image.new('L',(8*PX,int(1.7*PX)),9); ImageDraw.Draw(w).text((0,0),t,font=f,fill=225); w=w.rotate(-90,expand=True); im.paste(w,(int(xx*PX),int((y+4)*PX)))
    for j in range(60):
        y=1.4+4.75*j
        if y+1.98>L: break
        for x in(2.0,30.2): hol(q,x,y,2.8,1.98,.5)
    im.paste(255,mask=m); im.save(D+f'dikey{s}.png'); m.save(D+f'dikey{s}-m.png')
[yatay(s) for s in range(6)]; [dikey(s) for s in range(3)]
# kaset etiketi
im=Image.new('RGB',(1600,900),(18,18,19)); d=ImageDraw.Draw(im); d.rectangle([0,560,1600,760],fill=(226,226,222)); f=ImageFont.truetype(F,300); g=ImageFont.truetype(B,90)
for x in(120,920): d.text((x,190),'KSP 400',font=f,fill=(230,230,226)); d.text((x,605),'36 POZ  ·  135',font=g,fill=(18,18,19))
im.save(D+'etiket.png')
