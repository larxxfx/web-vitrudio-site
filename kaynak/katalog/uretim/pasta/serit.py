"""python serit.py klasör tezgah|dilimler çıktı.png poz"""
import sys,os; sys.argv,A=sys.argv[:1],sys.argv
os.environ['KAT']=A[1]; import birlestir as b; from birlestir import *
ad=A[2]; W_,o_,ren=dict(tezgah=(12.5,.22,('#f2583a','#1a46cc')),dilimler=(11.9,.25,('#62bfe0','#eadb2a')))[ad]; uf=1-(5.2-5.2*17/19+.62)/(W_*o_)
g=ac(ad+'_o'); h,w=g.shape[:2]; o=kapla(g,float(A[4])); a=np.clip(o[...,3:],0,1); B=ac(ad+'_g')[...,:3]/np.maximum(ac(ad+'_z')[...,:3],1e-4); B=np.clip(buyut(B,w,h),0,1); L=(B@np.array([.3,.5,.2],np.float32))[...,None]; s=np.where(L>.985,1,L/.985)
y=(np.arange(h)[:,None,None]+.5)/h; z=np.where(y<uf,lin(hx(ren[0])),lin(hx(ren[1]))); f=z*(s+(1-s)*(.05+.05*np.array([.86,.92,1.12]))); q=o[...,:3]; gr=(q@np.array([.3,.59,.11],np.float32))[...,None]; q=np.clip(gr+(q-gr)*1.12,0,1)
c=np.clip(q*a+srgb(f)*(1-a),0,1); Image.fromarray((c*255+.5).astype(np.uint8)).save(A[3])
