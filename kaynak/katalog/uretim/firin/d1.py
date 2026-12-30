from somun import *; import time
s=ac(); hdri('interior',.5,40)
S=Somun(700,2048)
kutu(dugum('#8a5f3a','#5c3a20','ahsap',2.2,.55),0,0,-.4,14,9,.4,.02)
isik('AREA',-4.5,2.2,3.6,460,'#fff0da',1.3,1.3,(0,0,.4))
c=bpy.data.cameras.new('k'); o=bpy.data.objects.new('k',c); s.collection.objects.link(o); s.camera=o
r=s.render; r.resolution_x,r.resolution_y=660,480; s.cycles.samples=20; s.cycles.use_denoising=True; s.view_settings.view_transform='AgX'; s.view_settings.look='AgX - Medium High Contrast'
def kam(yer,hed,mm): o.location=yer; o.rotation_euler=(Vector(hed)-Vector(yer)).to_track_quat('-Z','Y').to_euler(); c.lens=mm
G=((0,-6,3.7),(0,0,.42),78); Y=((-.6,-3.0,2.5),(-.1,-.1,.85),85)
I=[('pis',2.6,1,1,1,.80,1,G),('pis',2.6,1,1,1,.80,1,Y),('ara',1.6,1,.55,1,.45,1,G),('kab',.02,0,0,1,0,1,G),('kab',.55,1,0,1,0,1,Y),('top',.02,0,0,0,0,0,G,.0)]
A=sys.argv[1:] and [int(x) for x in sys.argv[1].split(',')] or range(6)
for i in A:
    h,w,k,a,g,b,ha,K=I[i][:8]; pu=I[i][8] if len(I[i])>8 else 1; S.sekil(HAL[h] if h!='ara' else kar(HAL['kab'],HAL['pis'],.8),w,k,a,g,1.0,pu); S.dokula(b,ha); kam(*K); r.filepath=f'/root/yeni/firin/r/s{i}.png'; bpy.ops.render.render(write_still=True)
from PIL import Image
M=Image.new('RGB',(1320,480*((len(A)+1)//2)))
for n,i in enumerate(A): M.paste(Image.open(f'r/s{i}.png').convert('RGB'),(n%2*660,n//2*480))
M.save('r/sayfa.jpg',quality=90)
