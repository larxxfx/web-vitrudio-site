"""çizilen kareleri site dosyalarına çevirir: paketle.py [yatay tablet dikey]. c/ klasöründeki PNG'ler -> academy/img/dolap/cekmece/{düzen}.bin ve {düzen}-{no}.webp"""
import sys,os,io,struct
from PIL import Image, ImageChops, ImageEnhance
B=os.path.dirname(os.path.abspath(__file__)); C=B+"/c/"; H=next(p for p in(B+"/../../academy/img/dolap/","/home/claude/web-vitrudio-site/academy/img/dolap/") if os.path.isdir(p))+"cekmece/"; os.makedirs(H,exist_ok=True)
def kenar(i,sag,alt): # gölge çerçevenin kenarında kesilmesin
    g,h=i.size; m=Image.new("L",(g,h),255); a=Image.new("L",(g,1)); a.putdata([round(255*max(0,min(1,min(x/(g*.02),(g-1-x)/(g*sag))))) for x in range(g)]); b=Image.new("L",(1,h)); b.putdata([round(255*max(0,min(1,min(y/(h*.02),(h-1-y)/(h*alt))))) for y in range(h)])
    m=ImageChops.multiply(a.resize((g,h)),b.resize((g,h))); r,gg,bb,al=i.split(); return Image.merge("RGBA",(r,gg,bb,ImageChops.multiply(al,m)))
isik=lambda i:ImageEnhance.Brightness(i).enhance(1.06)
def web(i,q):
    if i.mode=="RGBA": al=i.getchannel("A"); i=isik(i.convert("RGB")); i.putalpha(al)
    else: i=isik(i)
    f=io.BytesIO(); i.save(f,"WEBP",quality=q,alpha_quality=92,method=6); return f.getvalue()
for d in sys.argv[1:] or ("yatay","tablet","dikey"):
    sa,al=(.20,.12) if d=="yatay" else (.05,.05); P=[]
    for n in list(range(59))+["58b"]:
        i=Image.open(f"{C}{d}-kare-{n}.png").convert("RGBA"); P.append(web(kenar(i,sa,al),70 if n=="58b" else 56))
    open(H+d+".bin","wb").write(struct.pack("<I",len(P))+struct.pack(f"<{len(P)}I",*map(len,P))+b"".join(P)); t=0
    for n in range(17):
        y=f"{C}{d}-fon-{n}.png"
        if os.path.exists(y): v=web(Image.open(y).convert("RGB"),64); open(f"{H}{d}-{n}.webp","wb").write(v); t+=len(v)
    print(d,"paket",os.path.getsize(H+d+".bin")//1024,"KB, büyük",len(P[-1])//1024,"KB, 17 fon",t//1024,"KB")
