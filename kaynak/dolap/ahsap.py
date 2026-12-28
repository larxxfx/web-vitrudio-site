"""Gerçek ölçekli ahşap: kütüğün yıllık halkaları kesilip tahta olur. python ahsap.py AD tür tohum
Renk + kabartma + pürüz. Yıl halkası 1-4 mm, gözenek .15x5 mm; tahta araları ayrı ayrı kütükten."""
import numpy as np, sys, math
from scipy import ndimage as nd
import os
from PIL import Image
C=os.path.dirname(os.path.abspath(__file__))+"/"
def gur(h,w,s,tohum=None,q=1):
    """s piksel dalga boyunda yumuşak gürültü, ort 0 std 1"""
    r=np.random.default_rng(tohum if tohum is not None else R.integers(1e9)); k=max(1,s/3); a=r.standard_normal((int(h/k)+8,int(w/k)+8)).astype(np.float32); a=nd.gaussian_filter(a,1.3); z=nd.zoom(a,(h/(a.shape[0]-6),w/(a.shape[1]-6)),order=3)[:h,:w]; return (z-z.mean())/z.std()
def lin(c): c=np.asarray(c,np.float32); return np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4)
def srgb(c): c=np.clip(c,0,1); return np.where(c<=.0031308,c*12.92,1.055*c**(1/2.4)-.055)
def hexl(h): return lin([int(h[i:i+2],16)/255 for i in (1,3,5)])
def kaydet(a,ad,k=8):
    if k==16: Image.fromarray((np.clip(a,0,1)*65535).astype(np.uint16)).save(C+ad)
    else: Image.fromarray((np.clip(a,0,1)*255+.5).astype(np.uint8)).save(C+ad)
def uz(h,w,sx,sy,tohum):
    """sx, sy piksel dalga boylu yönlü gürültü"""
    r=np.random.default_rng(tohum); kx,ky=max(1,sx/3),max(1,sy/3); a=r.standard_normal((int(h/ky)+8,int(w/kx)+8)).astype(np.float32); a=nd.gaussian_filter(a,(1.1 if ky>1 else .55,1.1 if kx>1 else .55)); z=nd.zoom(a,(h/(a.shape[0]-6),w/(a.shape[1]-6)),order=1)[:h,:w]; return (z-z.mean())/z.std()
TUR={"ceviz":dict(koyu="#3A2417",orta="#5E3E29",acik="#86603F",halka=.34,gozenek=.55,yogun=1.15,isin=0),
     "mese":dict(koyu="#A98455",orta="#C6A477",acik="#DDC39B",halka=.30,gozenek=.42,yogun=1.0,isin=.10),
     "koyu":dict(koyu="#1D120D",orta="#33211A",acik="#4B3226",halka=.30,gozenek=.45,yogun=1.1,isin=0),
     "disbudak":dict(koyu="#B79A73",orta="#D8C3A0",acik="#EADCC2",halka=.36,gozenek=.40,yogun=1.0,isin=0)}
def ahsap(ad,tur,tohum=1,W=8192,H=6144,mm=1000.,tahta=155.,derz=True):
    P=TUR[tur]; px=W/mm; rg=np.random.default_rng(tohum); C=np.zeros((H,W,3),np.float32); hh=np.zeros((H,W),np.float32); pu=np.zeros((H,W),np.float32); y=0; n=0
    ky,ot,ac=(hexl(P[k]) for k in ("koyu","orta","acik"))
    while y<H:
        b=min(H-y,int(tahta*px)); t=int(rg.integers(1e6)); yy=(np.arange(b,dtype=np.float32)/px)[:,None]; xx=(np.arange(W,dtype=np.float32)/px)[None,:]
        en=b/px; y0=en*rg.uniform(.15,.85); d0=rg.uniform(26,75)*(1 if rg.uniform()<.75 else 3.2); eg=rg.uniform(-.055,.055)
        # özün derinliği boyuna değişir: hareli (katedral) desen bundan doğar
        dz=d0+eg*(xx-mm/2)+7*uz(b,W,520*px,900*px,t)+2.2*uz(b,W,150*px,300*px,t+1); dy=yy-y0+5*uz(b,W,430*px,700*px,t+2)+.9*uz(b,W,60*px,40*px,t+3)+.16*uz(b,W,14*px,5*px,t+4)
        r=np.sqrt(dy*dy+dz*dz); ar=np.cumsum(np.clip(rg.normal(2.6,.85,420),1.0,5.2)).astype(np.float32); ph=np.interp(r,ar,np.arange(420,dtype=np.float32)); no=np.floor(ph).astype(np.int32); f=ph-no
        yaz_=np.clip(f,0,1)**2.6; son=np.clip((1-f)/.05,0,1); hal=yaz_*son; ton=rg.normal(0,1,421).astype(np.float32)[np.clip(no,0,420)]
        bulut=uz(b,W,260*px,30*px,t+5)*.6+uz(b,W,700*px,60*px,t+6)*.7; lif=uz(b,W,34*px,.22*px,t+7); lif2=uz(b,W,90*px,1.1*px,t+8)
        v=.56+.17*bulut-P["halka"]*(hal-.28)+.045*ton+.050*lif2+.050*lif+rg.normal(0,.09)
        # gözenekler: lif boyunca kısa ince yarıklar, ilkbahar odununda sık
        g=uz(b,W,4.2*px,.12*px,t+9); es=1.75-.75*np.exp(-(f/.28)**2)+.18*uz(b,W,40*px,9*px,t+10); goz=np.clip((g-es)/.55,0,1)
        if P["isin"]: v=v+P["isin"]*np.clip((uz(b,W,2.4*px,1.6*px,t+11)-1.5)/.6,0,1)
        v=np.clip(v,0,1)[...,None]; c=np.where(v<.5,ky+(ot-ky)*v*2,ot+(ac-ot)*(v*2-1)); c=c*(1+.05*bulut[...,None]*np.array([-.2,.1,.5],np.float32)); c=c*(1-P["gozenek"]*goz[...,None]); C[y:y+b]=c
        h=1-.75*goz-.05*hal+.02*lif
        if derz and y>0: k=np.arange(min(b,int(1.2*px)))/px; ka=np.clip(k/.8,0,1)**.5; h[:len(k)]*=ka[:,None]; C[y:y+max(2,int(.35*px))]*=.18; C[y:y+len(k)]*=(.55+.45*ka)[:,None,None]
        if derz and y+b<H: k=np.arange(int(1.0*px))/px; ka=np.clip(k/.8,0,1)**.5; h[b-len(k):]*=ka[::-1][:,None]
        hh[y:y+b]=h; pu[y:y+b]=.5+.35*goz+.10*hal+.06*bulut; y+=b; n+=1
    kaydet(srgb(C*P["yogun"]),ad+"-r.png"); kaydet(hh,ad+"-h.png"); kaydet(pu,ad+"-p.png"); print(ad,n,"tahta")
if __name__=="__main__": ahsap(sys.argv[1],sys.argv[2],int(sys.argv[3]))
