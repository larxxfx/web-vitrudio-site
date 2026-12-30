"""python katman.py iş... ; g-K-TUR[-k] gövde (alfa) | m-K[-k], c-K[-k] üst katman (alfa) | r-K-UST[-k] gölge oranları | b-K boş zemin
Çıktı: r/kat/*.exr (doğrusal, alfa çarpılmış). Birleştirme: birlestir.py"""
import os,sys,time; sys.path.insert(0,'/root/yeni/pasta')
import sahne3d as S, pasta3d
from sahne3d import *
PX=int(os.environ.get('PX',900)); ORN=int(os.environ.get('ORN',44)); CIK=os.environ.get('CIK','/root/yeni/pasta/r/kat'); os.makedirs(CIK,exist_ok=True); S.PX,S.ORN=PX,ORN
S.FON['notr']=('#cfc8c0','#d8cfc4')
def yaz_(ad,px=None,orn=None):
    sc=bpy.context.scene; r=sc.render; px=px or PX; r.resolution_x,r.resolution_y=2*px,px; sc.cycles.samples=orn or ORN; r.film_transparent=True; i=r.image_settings; i.file_format='OPEN_EXR'; i.color_mode='RGBA'; i.color_depth='16'; i.exr_codec='DWAA'; r.filepath=f'{CIK}/{ad}.exr'; t=time.time(); bpy.ops.render.render(write_still=True); print(f'@@ {ad} {time.time()-t:.0f}s',flush=True)
def kur(k,tur,ust,kes,fonad):
    random.seed(4); pasta3d._M.clear(); ac(); ayar(); C=bpy.context.scene.collection.objects; o0=set(C); fon(fonad); bg=set(C)-o0; isiklar(); kamera(k); o1=set(C)
    if tur: pasta(k,tur,ust,kes)
    yeni=[o for o in C if o not in o1 and o.type=='MESH']; top=[o for o in yeni if 'k' in o.data or (o.data.materials and o.data.materials[0] and o.data.materials[0].name.startswith('AKIT'))]
    return bg,[o for o in yeni if o not in top],top
def cam(L,v):
    for o in L: o.visible_camera=v
def is_(isim):
    p=isim.split('-'); kes=p[-1]=='k'; k=int(p[1])
    if p[0]=='g': bg,go,to=kur(k,p[2],'sade',kes,p[2]); cam(bg,False); yaz_(isim)
    elif p[0] in 'mc':
        bg,go,to=kur(k,'vanilya',{'m':'meyve','c':'cikolata'}[p[0]],kes,'notr'); cam(bg,False)
        for o in go: o.is_holdout=True
        yaz_(isim)
    elif p[0]=='b': bg,_,_=kur(k,None,None,False,'notr'); gri(); yaz_(isim,PX//2,64)
    elif p[0]=='r':
        bg,go,to=kur(k,'vanilya',p[2],kes,'notr'); gri(); cam(to,False); cam(bg,False); yaz_(isim+'_g',None,32); cam(bg,True); cam(go,False); yaz_(isim+'_b',PX//2,64)
def gri():
    m=mal('#bbbbbb',1); m.node_tree.nodes['Principled BSDF'].inputs['Specular IOR Level'].default_value=0; bpy.context.view_layer.material_override=m
t=time.time(); sure=float(os.environ.get('SURE',300))
for i in sys.argv[1:]:
    if time.time()-t>sure: print('@@ sure doldu',i); break
    if os.environ.get('ATLA') and os.path.exists(f'{CIK}/{i}{"_b" if i[0]=="r" else ""}.exr'): continue
    is_(i)
