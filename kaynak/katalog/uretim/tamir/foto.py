import sys; sys.path.insert(0,'/root/yeni/tamir')
from esya import *
px=int(sys.argv[1]); orn=int(sys.argv[2]); yol=sys.argv[3]
s=ac(); hdri('interior',.26,40)
D_=mal('#6fcfae',.8,kabart=.12,olcek=90,oyna=.05); kutu(D_,0,.42,-1,4,.1,3.4,0); kutu(D_,-1.35,-.6,-1,.1,2.2,3.4,0)
AH=dugum('#d8a868','#a97440','ahsap',6,.42,.25); kutu(AH,0,0,-.05,2.6,.8,.05,.005)
grup(lambda:monitor(em=1.25),(-.40,.12,1),(0,0,1),14); grup(klavye,(-.36,-.21,1),(0,0,1),8); grup(telefon,(.13,-.17,1.32),(0,0,1),-4); grup(lambda:buyutec(1,8),(.37,.25,.92),(0,0,1)); grup(havya,(.50,-.02,1.05),(0,0,1),-14); grup(vidakutusu,(.13,.16,1.05),(0,0,1),5)
def pn():
    ka,kg,ek=pano(1.25,.62); kg(-.22,.36,'#1f2fd2'); kg(-.08,.36,'#ff8426',.042,.12); kg(.46,.36,'#17161d',.045,.13); ek(.56,.36,2)
grup(pn,(.12,.37,1,.12),(0,0,1))
isik('AREA',-1.0,-1.1,1.7,15,'#ffe6c2',.5,.5,hedef=(0,0,.1)); isik('AREA',1.3,-.9,1.1,5,'#dfe9ff',.8,.8,hedef=(.2,0,.1)); isik('POINT',-.44,-.14,.28,2.6,'#3a55ff',.12)
c=bpy.data.cameras.new('k'); o=bpy.data.objects.new('k',c); s.collection.objects.link(o); s.camera=o; o.location=(.14,-1.52,.66); o.rotation_euler=(Vector((.05,.02,.155))-o.location).to_track_quat('-Z','Y').to_euler(); c.lens=43; c.dof.use_dof=True; c.dof.focus_distance=1.44; c.dof.aperture_fstop=5.6
r=s.render; r.resolution_x=px; r.resolution_y=px*10//16; r.filepath=yol; r.image_settings.file_format='PNG'; s.cycles.samples=orn; s.cycles.use_adaptive_sampling=True; s.cycles.adaptive_threshold=.015; s.cycles.use_denoising=True; s.cycles.denoiser='OPENIMAGEDENOISE'; s.cycles.max_bounces=8; s.cycles.sample_clamp_indirect=6; s.view_settings.view_transform='AgX'; s.view_settings.look='AgX - Medium High Contrast'; s.view_settings.exposure=.12
bpy.ops.render.render(write_still=True)
