import sys,time; sys.path.insert(0,'/root/yeni/saat')
from makine import *
t=time.time(); s=ac(); M,P=makine(); print('kur',time.time()-t)
M.location=(0,0,2.1)
o=kutu(minder(),0,0,-2,200,200,2,0)
hdri(os.environ.get('H','studio'),float(os.environ.get('HG',.55)),float(os.environ.get('HD',40)))
isik('AREA',-30,55,70,float(os.environ.get('A1',52000)),'#fffaf2',46,30,hedef=(0,0,3)); isik('AREA',60,-20,60,float(os.environ.get('A2',9000)),'#eef4ff',12,40,hedef=(0,0,3))
def kam(h,uz,az,el,en,f,od=None):
    c=bpy.data.cameras.new('k'); o=bpy.data.objects.new('k',c); s.collection.objects.link(o); s.camera=o; a,e=rd(az),rd(el); h=Vector(h); o.location=h+Vector((cos(a)*cos(e),sin(a)*cos(e),sin(e)))*uz; o.rotation_euler=(h-o.location).to_track_quat('-Z','Y').to_euler(); c.sensor_width=36; c.lens=36*uz/en; c.clip_start=1; c.clip_end=2000; c.dof.use_dof=True; c.dof.focus_distance=(Vector(od)-o.location).length if od else uz; c.dof.aperture_fstop=f*c.lens/1000/1.0; return o
# f: açıklık = lens/1000/fstop; burada f doğrudan 1/açıklık(mm)
K={'ust':((0,0,5),160,-90,62,34,.35),'yakin':((4.5,-2.5,4.5),110,-70,38,15,.22),'plan':((0,0,4),200,-90,89,31,.6)}
r=s.render; c=s.cycles; c.samples=int(os.environ.get('N',28)); c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.max_bounces=8; c.sample_clamp_indirect=8; c.caustics_reflective=False; c.caustics_refractive=False; s.view_settings.view_transform='AgX'; s.view_settings.look='AgX - Medium High Contrast'; s.view_settings.exposure=float(os.environ.get('E',0)); r.use_persistent_data=True
if os.environ.get('GIZ'):
    for k in os.environ['GIZ'].split(','): 
        for q in P[k]['e'].children_recursive: q.hide_render=True
for k in sys.argv[1:]:
    kam(*K[k]); r.resolution_x,r.resolution_y=(900,600); r.filepath=f'/tmp/sa/{k}.png'; t=time.time(); bpy.ops.render.render(write_still=True); print('@@',k,round(time.time()-t,1))
