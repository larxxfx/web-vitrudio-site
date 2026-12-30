"""Renderları site görsellerine çevirir. python varlik.py renk=dosya ... [uc=kesik.png,tam.png]"""
import sys,numpy as np; from PIL import Image,ImageFilter
D='/home/claude/web-vitrudio-site/ornek/katalog/kuafor/'
def kutub(z,k,e):
    for _ in(0,1): p=np.concatenate([np.repeat(np.take(z,[0],e),k+1,e),z,np.repeat(np.take(z,[-1],e),k,e)],e); c=np.cumsum(p,e); n=z.shape[e]; z=(np.take(c,range(2*k+1,2*k+1+n),e)-np.take(c,range(0,n),e))/(2*k+1)
    return z
def kay(i,ad,w,q,a=80): i=i.resize((w,round(w*i.height/i.width)),Image.LANCZOS) if i.width!=w else i; i.save(D+ad+'.webp',quality=q,alpha_quality=a,method=6); import os; print(ad,os.path.getsize(D+ad+'.webp')//1024,'KB')
for p in sys.argv[1:]:
    r,f=p.split('=')
    if r=='uc':
        k,t=f.split(','); a=np.asarray(Image.open(k))[:,:,3]/255.; print(a.shape)
        H,W=a.shape; cm=H*.0116279; y0=H*.116279+cm*10*float(k.split('@')[1].split('.png')[0]) # kesim çizgisi
        ust,alt=int(y0-1.6*cm),int(y0+.5*cm); s=a[ust:alt]; # ortadaki dolu bölüm
        dolu=s[:int(.3*cm)].mean(0); X=np.where(dolu>.985)[0]; x0,x1=X[0]+int(.4*cm),X[-1]-int(.4*cm); print('bant',x0,x1,alt-ust); m=s[:,x0:x1]
        m=np.clip(m,0,1); g=np.linspace(1,0,m.shape[0])[:,None]; m=np.maximum(m,np.clip((g-.86)/.1,0,1)); ge=m.shape[1]; o=int(.8*cm); # yan yana dikişsiz
        w=np.linspace(0,1,o)[None]; m2=m[:,:ge-o].copy(); m2[:,:o]=m[:,:o]*w+m[:,ge-o:]*(1-w); im=np.zeros((*m2.shape,4),np.uint8); im[:,:,3]=(m2*255).astype(np.uint8); Image.fromarray(im).save(D+'uc.webp',quality=70,alpha_quality=90,method=6); print('uc',m2.shape,'cm:',m2.shape[0]/cm,m2.shape[1]/cm); continue
    i=Image.open(f).convert('RGBA'); n=np.asarray(i).copy(); al=n[:,:,3]
    # saydam yerlere yakın saç rengini yay (kenarda hale olmasın)
    c=n[:,:,:3].astype(float); wt=(al>200).astype(float); bl=lambda z:np.asarray(Image.fromarray(z.astype(np.float32)).filter(ImageFilter.GaussianBlur(9)) if 0 else z)
    gf=lambda z,k: kutub(kutub(z,k,0),k,1)
    ww=gf(wt,14)+1e-4; av=np.stack([gf(c[:,:,q]*wt,14)/ww for q in range(3)],-1); n[:,:,:3]=np.where((al<8)[:,:,None],av,c).clip(0,255).astype(np.uint8); i=Image.fromarray(n)
    kay(i,'sac-'+r,720,78); kay(i,'sac-'+r+'-k',480,70)
    W,H=i.size; q=i.crop((int(W*.34),int(H*.455),int(W*.34)+int(W*.36),int(H*.455)+int(W*.27))).convert('RGB'); kay(q,'cip-'+r,168,78)
    if r=='bakir' or len(sys.argv)==2:
        g=Image.new('RGBA',(300,645)); a=i.getchannel('A').resize((220,473),Image.LANCZOS); g=Image.new('L',(220,473)); g.paste(a); a=g.filter(ImageFilter.GaussianBlur(5)); o=Image.new('RGBA',(220,473),(20,28,34,0)); o.putalpha(a); kay(o,'golge',220,40,60)
