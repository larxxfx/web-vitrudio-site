import numpy as np,os,sys
from PIL import Image,ImageFilter
R='/root/yeni/berber/'; O='/home/claude/web-vitrudio-site/ornek/katalog/berber/'
def oku16(p):
    return np.asarray(Image.open(p)).astype(float)/65535
def golge(a):
    b=oku16(R+'g/bos.png'); g=oku16(R+f'g/{a:02d}.png'); q=np.clip(g/np.maximum(b,1e-4),0,1); al=1-q**.62
    al=np.clip((al-.012)*1.03,0,.86); H,W=al.shape # kenarda erit
    x=np.minimum(np.arange(W),W-1-np.arange(W))/ (W*.09); y=np.minimum(np.arange(H),H-1-np.arange(H))/(H*.12); return al*np.clip(x,0,1)[None]*np.clip(y,0,1)[:,None]
def birles(p,a):
    k=Image.open(p).convert('RGBA'); W,H=k.size; h=round(W/3); s=Image.fromarray((golge(a)*255).astype('uint8')).resize((W,h),Image.BICUBIC); t=Image.new('RGBA',(W,H),(38,46,62,0)); m=Image.new('L',(W,H),0); m.paste(s,(0,H-h)); t.putalpha(m); t.alpha_composite(k); return t
if __name__=='__main__':
    if 'kare' in sys.argv:
        for d in('b','k'): os.makedirs(O+d,exist_ok=True)
        T=[0,0]
        for a in range(36):
            p=R+f'k/{a:02d}.png'
            if not os.path.exists(p): continue
            t=birles(p,a); 
            for i,(d,w,q) in enumerate((('b',760,70),('k',480,70))):
                f=O+f'{d}/{a:02d}.webp'; t.resize((w,round(w*t.height/t.width)),Image.LANCZOS).save(f,quality=q,method=6,alpha_quality=80); T[i]+=os.path.getsize(f)
        print([x//1024 for x in T])
        if os.path.exists(R+'ilk.png'): t=birles(R+'ilk.png',4)
        else: t=birles(R+'k/04.png',4)
        t.save(O+'koltuk.webp',quality=84,method=6,alpha_quality=88); print('ilk',t.size,os.path.getsize(O+'koltuk.webp')//1024)
    if 'duvar' in sys.argv:
        W=Image.new('RGB',(2880,1280)); [W.paste(Image.open(R+f'duvar{i}.png').convert('RGB'),(i*480,0)) for i in range(6)]
        W.save(O+'duvar.webp',quality=76,method=6); W.crop((0,0,17*80,1280)).resize((1105,1040),Image.LANCZOS).save(O+'duvar-dar.webp',quality=76,method=6); print([os.path.getsize(O+f)//1024 for f in('duvar.webp','duvar-dar.webp')])
    for ad,b,k in(('natur',1500,800),('tahta',1400,700)):
        if ad in sys.argv:
            i=Image.open(R+ad+'.png'); i=i.convert('RGB') if ad=='natur' else i
            for n,w in((ad,b),(ad+'-k',k)): i.resize((w,round(w*i.height/i.width)),Image.LANCZOS).save(O+n+'.webp',quality=78,method=6); print(n,os.path.getsize(O+n+'.webp')//1024)
