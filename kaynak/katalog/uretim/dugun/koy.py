from PIL import Image,ImageFilter; import numpy as np,os
D='/root/yeni/dugun/doku/'; S='/home/claude/web-vitrudio-site/ornek/katalog/dugun/'
def k(i,ad,w,q,**a):
    if i.width!=w: i=i.resize((w,round(i.height*w/i.width)),Image.LANCZOS)
    i.save(S+ad+'.webp',quality=q,method=6,**a); print(ad,i.size,os.path.getsize(S+ad+'.webp')//1024)
g=Image.new('L',(1800,300))
for i in range(36): g.paste(Image.open(D+f'{i+1:02d}.png').resize((150,100),Image.LANCZOS),(i%12*150,i//12*100))
k(g.convert('RGB'),'gun',1800,66)
r=np.random.default_rng(4); a=r.normal(0,1,(200,200)); im=Image.fromarray((128+a*46).clip(0,255).astype('uint8')).filter(ImageFilter.GaussianBlur(.6)); im.quantize(16).save(S+'gren.png',optimize=True); print('gren',os.path.getsize(S+'gren.png')//1024)
def var(n): return os.path.exists(D+n)
if var('s-yatay.png'): i=Image.open(D+'s-yatay.png').convert('RGB'); k(i,'masa',2800,82); k(i,'masa-k',1800,82)
if var('s-dikey.png'): k(Image.open(D+'s-dikey.png').convert('RGB'),'masa-d',1200,80)
if var('s-kaset.png'): k(Image.open(D+'s-kaset.png'),'kaset',500,82,alpha_quality=80)
if var('s-lup.png'): k(Image.open(D+'s-lup.png'),'lup',600,84,alpha_quality=85)
if var('s-kalem.png'): k(Image.open(D+'s-kalem.png'),'kalem',1200,84,alpha_quality=85)
if var('s-album.png'): k(Image.open(D+'s-album.png'),'album',2000,82,alpha_quality=70)
