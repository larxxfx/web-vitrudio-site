"""Koyu kestane saçın yakın çekimi. python makro.py <px> <örnek> <çıktı>"""
import sys,os; sys.path[:0]=['/root/oda','/root/yeni/kuafor']
from lib import *; import sac, time
px,orn,cik=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]; s=ac(); hdri('studio',.5,40)
P,_=sac.tutam(boy=8,bukle=230,alt=9,tel=36,kok=1.75,derin=.22,acil=1.12,dalga=.26,lam=3.1,seed=12,daral=0,kacak=.006,nokta=70)
sac.nesne(P,sac.boya('#35190f',puruz=.16,radyal=.28),.0019)
kutu(mal('#0c0605',.9),0,1.1,-9,12,.1,12,0)
g=isik('SUN',0,0,0,11,'#fff0e0'); g.data.angle=math.radians(16); e=math.radians(42); a=math.radians(-20); g.rotation_euler=Vector((-math.sin(a)*math.cos(e),math.cos(a)*math.cos(e),-math.sin(e))).to_track_quat('-Z','Y').to_euler()
isik('AREA',3.4,-2,-6,190,'#dfeaff',1,5,hedef=(0,0,-4))
c=bpy.data.cameras.new('k'); o=bpy.data.objects.new('k',c); s.collection.objects.link(o); s.camera=o; o.location=(1.1,-3.6,-2.6); hd=Vector((0,0,-3.9)); q=(hd-o.location).to_track_quat('-Z','Y'); from mathutils import Quaternion
o.rotation_mode='QUATERNION'; o.rotation_quaternion=q@Quaternion((0,0,1),math.radians(68)); c.lens=44; c.dof.use_dof=True; c.dof.focus_distance=(hd-o.location).length-.25; c.dof.aperture_fstop=.55
r=s.render; r.hair_type='STRIP'; r.resolution_x=px; r.resolution_y=round(px*9/16); r.filepath=cik; r.image_settings.file_format='PNG'; k=s.cycles; k.samples=orn; k.use_adaptive_sampling=True; k.adaptive_threshold=.02; k.use_denoising=True; k.denoiser='OPENIMAGEDENOISE'; k.max_bounces=8; k.sample_clamp_indirect=6
s.view_settings.view_transform='AgX'; s.view_settings.look='AgX - High Contrast'; t=time.time(); bpy.ops.render.render(write_still=True); print('SURE',round(time.time()-t))
