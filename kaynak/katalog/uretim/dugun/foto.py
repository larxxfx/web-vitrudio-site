"""36 kare: kırpma, film renk dili, siyah beyaz dönüşüm. Çıktı: site k/ b/, doku/ (Blender)"""
import glob,sys,json; from PIL import Image,ImageFont,ImageFilter,ImageEnhance,ImageOps,ImageDraw; import numpy as np
F=sorted(glob.glob('/home/claude/cslr/cc0pictures/unplash.com/jpg/*.jpg')); S='/home/claude/web-vitrudio-site/ornek/katalog/dugun/'; D='/root/yeni/dugun/doku/'
# (no, foto, merkez x, merkez y, genişlik oranı, kanal (r,g,b), gama, kontrast)
K=[(305,.5,.5,.62),(46,.5,.45,.86),(43,.45,.31,.46),(292,.5,.72,1),(86,.6,.45,.8),(86,.70,.33,.46),
(265,.60,.42,.62),(209,.50,.5,.66),(357,.52,.52,.78),(288,.5,.5,1),(288,.50,.66,.46),(288,.36,.30,.62),
(97,.52,.55,.86),(213,.5,.50,.86),(95,.5,.5,1),(95,.27,.78,.50),(95,.23,.25,.44),(95,.60,.62,.62),
(161,.62,.5,.76),(293,.5,.55,.86),(153,.50,.42,.46),(361,.66,.60,.68),(322,.64,.45,.80),(282,.5,.5,.9),
(121,.5,.5,1),(311,.5,.5,.8),(341,.52,.48,.92),(307,.5,.37,1),(303,.5,.52,.66),(268,.55,.5,.9),
(377,.42,.45,.82),(296,.5,.5,1),(144,.5,.80,.80),(242,.5,.5,1),(243,.42,.52,.8),(402,.66,.5,.72)]
KAN={95:(.45,.4,.15),213:(.2,.4,.4),361:(.6,.35,.05),307:(.3,.55,.15),12:(.5,.3,.2),268:(.5,.35,.15),377:(.75,.25,0),296:(.6,.35,.05),243:(.7,.3,0),402:(.6,.4,0),242:(.55,.05,.4),282:(.5,.35,.15),86:(.35,.45,.2),357:(.4,.45,.15)}
GAM={35:1.25,293:1.35,257:1.3,242:1.25,97:1.15,213:1.2,322:1.05,282:1.25,402:1.1,296:1.05,153:1.1,161:1.12,288:.96,307:.97,303:.85,292:.8,86:.85,341:.85,311:.92}
KON={288:1.0,265:.95,303:1.15,307:1.0,341:1.1,243:1.25,175:1.2,292:1.08,86:1.02}
BUL=[]
rng=np.random.default_rng(48)
def gren(h,w,a):
    g=Image.fromarray((rng.normal(0,1,(h,w))*40+128).clip(0,255).astype('uint8')).filter(ImageFilter.GaussianBlur(.75)); g=(np.asarray(g).astype(float)-128)/18; return g*a
sec=[int(x) for x in sys.argv[1].split(',')] if len(sys.argv)>1 else range(1,37)
for i,(n,cx,cy,g) in enumerate(K,1):
    if i not in sec: continue
    im=Image.open(F[n]); W,H=im.size; im.draft('RGB',(3200,3200)); im=ImageOps.exif_transpose(im).convert('RGB'); W,H=im.size
    w=W*g; h=w/1.5
    if h>H: h=H; w=h*1.5
    x=min(max(0,cx*W-w/2),W-w); y=min(max(0,cy*H-h/2),H-h); im=im.crop((round(x),round(y),round(x+w),round(y+h))).resize((1440,960),Image.LANCZOS)
    if n==213: # plaka yerine düğün levhası
        P=Image.new('RGB',(480,200),(226,228,230)); d=ImageDraw.Draw(P); d.text((240,100),'EVLENİYORUZ',font=ImageFont.truetype('/root/yeni/dugun/stint.ttf',132),fill=(150,28,26),anchor='mm'); im.paste(P.resize((116,48),Image.LANCZOS).filter(ImageFilter.GaussianBlur(.6)),(666,698))
    a=np.asarray(im).astype(float)/255
    lo,hi=np.percentile(a,.4),np.percentile(a,99.7); a=((a-lo)/max(.2,hi-lo)).clip(0,1)
    # siyah beyaz
    kr,kg,kb=KAN.get(n,(.34,.5,.16)); l=(a[...,0]*kr+a[...,1]*kg+a[...,2]*kb); l=(l-np.percentile(l,.5))/(np.percentile(l,99.6)-np.percentile(l,.5)); l=l.clip(0,1)**(1/GAM.get(n,1.0)); k=KON.get(n,1.06); l=(.5+(l-.5)*k).clip(0,1); l=l*l*(3-2*l)*.45+l*.55
    sb=(l*.95+.018+gren(960,1440,.035)*(1-abs(l-.45))).clip(0,1); Image.fromarray((sb*255).astype('uint8')).save(D+f'{i:02d}.png')
    # renkli: hafif film tonu
    c=a**(1/(GAM.get(n,1.0)**.6)); m=c.mean(2,keepdims=True); c=m+(c-m)*.94; c=c*c*(3-2*c)*.25+c*.75; c=c*np.array([.985,.97,.95])+np.array([.015,.016,.024]); c=Image.fromarray((c.clip(0,1)*255).astype('uint8'))
    c.resize((600,400),Image.LANCZOS).save(S+f'k/{i:02d}.webp',quality=64,method=6); c.resize((1280,853),Image.LANCZOS).save(S+f'b/{i:02d}.webp',quality=70,method=6)
C=Image.new('RGB',(6*300,6*200*2))
for i in range(1,37):
    C.paste(Image.open(D+f'{i:02d}.png').convert('RGB').resize((300,200),Image.LANCZOS),((i-1)%6*300,(i-1)//6*200)); C.paste(Image.open(S+f'k/{i:02d}.webp').convert('RGB').resize((300,200)),((i-1)%6*300,1200+(i-1)//6*200))
C.save('/tmp/dg/kontak.jpg',quality=88)
