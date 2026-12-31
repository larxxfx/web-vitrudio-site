"""python birlestir.py [K-TUR-UST[-k] ...] : katmanları tek kareye toplar -> kare/*.webp (1800 ve m- 1100)
ortam: KAT klasörü, SON klasörü, POZ, LOOK"""
import bpy,sys,os,numpy as np
from PIL import Image
KAT=os.environ.get('KAT','/root/yeni/pasta/r/kat'); SON=os.environ.get('SON','/home/claude/web-vitrudio-site/ornek/katalog/pasta/kare'); os.makedirs(SON,exist_ok=True)
FLAT={'vanilya':('#1d4bd0','#f2583a'),'fistik':('#f2583a','#f0cf2a'),'mersin':('#eadb2a','#f2632f'),'cikolata':('#62bfe0','#eadb2a')}
POZ={'vanilya':.95,'fistik':.5,'mersin':.55,'cikolata':.55}
LOOK=os.environ.get('LOOK','AgX - Punchy'); EK=float(os.environ.get('POZ',0))
_b={}
def ac(ad):
    if ad in _b: return _b[ad]
    im=bpy.data.images.load(f'{KAT}/{ad}.exr'); w,h=im.size; a=np.empty(w*h*4,np.float32); im.pixels.foreach_get(a); bpy.data.images.remove(im); a=a.reshape(h,w,4)[::-1].copy()
    if len(_b)>30: _b.clear()
    _b[ad]=a; return a
def kapla(a,poz):
    """doğrusal çarpılmış RGBA -> ekran RGBA (düz alfa)"""
    h,w,_=a.shape; im=bpy.data.images.new('t',w,h,alpha=True,float_buffer=True); im.alpha_mode='PREMUL'; im.pixels.foreach_set(a[::-1].astype(np.float32).ravel()); im.update(); s=bpy.context.scene; v=s.view_settings; v.view_transform='AgX'; v.look=LOOK; v.exposure=poz+EK; r=s.render.image_settings; r.file_format='PNG'; r.color_depth='16'; r.color_mode='RGBA'; f=f'/tmp/pas/_{os.getpid()}.png'; im.save_render(f); bpy.data.images.remove(im)
    j=bpy.data.images.load(f); j.colorspace_settings.name='Non-Color'; j.alpha_mode='CHANNEL_PACKED'; o=np.empty(w*h*4,np.float32); j.pixels.foreach_get(o); bpy.data.images.remove(j); os.remove(f); return o.reshape(h,w,4)[::-1].copy()
lin=lambda c:np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4); srgb=lambda c:np.where(c<=.0031308,c*12.92,1.055*np.clip(c,1e-9,None)**(1/2.4)-.055)
hx=lambda h:np.array([int(h[i:i+2],16)/255 for i in(1,3,5)])
def buyut(a,w,h): return np.stack([np.asarray(Image.fromarray(a[...,i]).resize((w,h),Image.BICUBIC)) for i in range(a.shape[2])],-1)
def bul(a,s=1.0):
    from PIL import ImageFilter
    return np.stack([np.asarray(Image.fromarray(a[...,i].astype(np.float32)).resize((a.shape[1]//2,a.shape[0]//2),Image.BOX).resize((a.shape[1],a.shape[0]),Image.BICUBIC)) for i in range(a.shape[2])],-1)
def oran(k,ust,ek):
    """(gövdeye düşen üst gölgesi, zemindeki gölge)"""
    B=ac(f'r-{k}-{ust}{ek}_b')[...,:3]/np.maximum(ac(f'b-{k}')[...,:3],1e-4)
    if ust=='sade': return None,B
    a,b=ac(f'r-{k}-{ust}{ek}_g'),ac(f'r-{k}-sade{ek}_g'); g=np.where(a[...,3:]>.5,(a[...,:3]+.002)/(b[...,:3]+.002),1); return np.clip(bul(g),0,1.15),B
def kare(isim,yalniz=None):
    p=isim.split('-'); k,t,u=p[:3]; ek='-k' if len(p)>3 else ''; g=ac(f'g-{k}-{t}{ek}').copy(); G,B=oran(k,u,ek); h,w=g.shape[:2]
    if u!='sade':
        g[...,:3]*=G; T=ac(f'{u[0]}-{k}{ek}'); T=T.copy(); T[...,:3]*=(.60 if u=='meyve' else .85)*2**(.8-POZ[t]-EK); g=T+g*(1-T[...,3:])
    o=kapla(g,POZ[t]); a=np.clip(o[...,3:],0,1); B=np.clip(buyut(B,w,h),0,1.0); L=B@np.array([.3,.5,.2],np.float32); s=np.clip(L,0,1)[...,None]; s=np.where(s>.985,1,s/.985)
    y=np.arange(h)[:,None,None]/h; d,m=(lin(hx(x)) for x in FLAT[t]); z=np.where(y<.68,d,m); golge=np.array([.86,.92,1.12]); f=z*(s+(1-s)*(.05+.05*golge)); z=srgb(f); q=o[...,:3]; gr=(q@np.array([.3,.59,.11],np.float32))[...,None]; q=np.clip(gr+(q-gr)*(1.0 if t=='fistik' else 1.14),0,1)*np.array([1,.995,.955] if t=='vanilya' else [1,1,1],np.float32); return np.clip(q*a+z*(1-a),0,1)
if __name__=='__main__':
    for i in sys.argv[1:]:
        c=kare(i); im=Image.fromarray((c*255+.5).astype(np.uint8))
        if os.environ.get('PNG'): im.save(f'{SON}/{i}.png'); continue
        im.save(f'{SON}/{i}.webp',quality=84,method=6); im.resize((1100,550),Image.LANCZOS).save(f'{SON}/m-{i}.webp',quality=78,method=6); print(i,os.path.getsize(f'{SON}/{i}.webp')//1024,os.path.getsize(f'{SON}/m-{i}.webp')//1024,flush=True)
