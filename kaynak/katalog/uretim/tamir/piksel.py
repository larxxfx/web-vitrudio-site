"""Mavi Ekran piksel takımı: altı renk, eğik açı izdüşümü, tam sayı piksel."""
import numpy as np, json, math, random
from PIL import Image, ImageDraw
P={'k':'#1b1240','m':'#1f2fd2','b':'#b3c3ff','n':'#86e2bf','t':'#ff8426','s':'#fbfaf1'}
RGB={k:tuple(int(v[i:i+2],16) for i in(1,3,5)) for k,v in P.items()}
C={k:v+(255,) for k,v in RGB.items()}; O=(0,0,0,0)
B4=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])
class T:
    """doku: PIL üstünde küçük yardımcılar (koordinatlar dahil-dahil)"""
    def __init__(s,w,h,z=None): s.w,s.h=w,h; s.i=Image.new('RGBA',(w,h),C[z] if z else O); s.d=ImageDraw.Draw(s.i); s.d.fontmode='1'
    def r(s,x,y,w,h,c,cer=None): s.d.rectangle((x,y,x+w-1,y+h-1),fill=C[c] if c else O,outline=C[cer] if cer else None); return s
    def p(s,x,y,c): s.d.point((x,y),C[c]); return s
    def l(s,pts,c,w=1): s.d.line(pts,C[c],w); return s
    def o(s,x,y,w,h,c,cer=None): s.d.ellipse((x,y,x+w-1,y+h-1),fill=C[c] if c else None,outline=C[cer] if cer else None); return s
    def dit(s,x,y,w,h,c,g,yon='y',ters=False):
        """g: sabit oran ya da (baş,son) geçiş"""
        a,b=g if isinstance(g,tuple) else (g,g)
        for j in range(h):
            for i in range(w):
                q=(j/max(1,h-1)) if yon=='y' else (i/max(1,w-1)); v=a+(b-a)*q
                if B4[(y+j)%4][(x+i)%4]<v*16: s.p(x+i,y+j,c)
        return s
    def kose(s,r):
        a=np.array(s.i); h,w=a.shape[:2]
        for j in range(r):
            n=r-int(round(math.sqrt(max(0,r*r-(r-j-.5)**2))))
            for jj in(j,h-1-j): a[jj,:n]=0; a[jj,w-n:]=0
        s.i=Image.fromarray(a); s.d=ImageDraw.Draw(s.i); return s
def arr(t): return np.array(t.i if isinstance(t,T) else t)
def dik(t,kal=3,ust='s',yan='m'):
    """Ayakta duran levha, yüzü sola bakar. Döner: resim, yüz başlangıcı (ox,oy)"""
    a=arr(t); h,w=a.shape[:2]; W=w+kal; H=h+w//2+kal//2+1; oy=kal//2+1; R=np.zeros((H,W,4),np.uint8)
    al=a[...,3]>0; ustk=al.copy(); ustk[1:]&=~al[:-1]
    for k in range(kal,0,-1):
        for u in range(w):
            for v in np.nonzero(al[:,u])[0]:
                y=v+u//2+oy-(k+1)//2; x=u+k
                R[y,x]=C[ust] if ustk[v,u] else C[yan]
                if ustk[v,u] and k<kal: R[y+1,x]=C[ust]
                elif ustk[v,u] and u<w-1: R[y+1,x]=C[ust]
    for u in range(w):
        for v in np.nonzero(al[:,u])[0]: R[v+u//2+oy,u]=a[v,u]
    return R,(0,oy)
def yat(t,kal=3,sol='m',sag='k'):
    """Yatık levha"""
    a=arr(t); V,U=a.shape[:2]; W=U+V; H=(U+V)//2+kal+1; R=np.zeros((H,W,4),np.uint8); al=a[...,3]>0
    ix=np.full((H,W,2),-1)
    for y in range(H-kal):
        for x in range(W):
            X=x-V; u=math.floor(X/2+y+.01); v=math.floor(y-X/2+.01)
            if 0<=u<U and 0<=v<V and al[v,u]: ix[y,x]=(u,v)
    for k in range(kal,0,-1):
        for y in range(H-kal):
            for x in range(W):
                u,v=ix[y,x]
                if u>=0: 
                    alt=v+1>=V or not al[v+1,u] or v+2>=V or not al[min(V-1,v+2),u]
                    R[y+k,x]=C[sol] if alt else C[sag]
    for y in range(H-kal):
        for x in range(W):
            u,v=ix[y,x]
            if u>=0: R[y,x]=a[v,u]
    return R,(V,0)
def cevre(R,c='k'):
    """bir piksel dış çizgi"""
    q=np.zeros((R.shape[0]+2,R.shape[1]+2,4),np.uint8); q[1:-1,1:-1]=R; al=q[...,3]>0; d=al.copy(); d[1:]|=al[:-1]; d[:-1]|=al[1:]; d[:,1:]|=al[:,:-1]; d[:,:-1]|=al[:,1:]
    q[d&~al]=C[c]; return q
def yaz(ad,R,olc=1):
    im=Image.fromarray(R) if not isinstance(R,Image.Image) else R
    if olc>1: im=im.resize((im.width*olc,im.height*olc),0)
    im.save(ad)
