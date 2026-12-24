# Kadife benzetimi: asılı perde ve yere itilerek kırışan örtü -> npz
import bpy, sys, numpy as np, math, time
mod=sys.argv[1]; t=time.time()
rng=np.random.default_rng(int(sys.argv[2]) if len(sys.argv)>2 else 3)
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene
def grid(nx,ny,w,h):
    xs=np.linspace(-w/2,w/2,nx); ys=np.linspace(0,1,ny)*h
    v=np.array([(x,y) for y in ys for x in xs])
    f=[(j*nx+i,j*nx+i+1,(j+1)*nx+i+1,(j+1)*nx+i) for j in range(ny-1) for i in range(nx-1)]
    return v,f
N=170
F=90
if mod=='perde':
    W,H=13,6.4
    v,f=grid(N,int(N*.6),W,H)
    top=v[:,1]>H-1e-6
    n=sum(math.sin(v[0,0]*k) for k in range(3))
    ph=rng.uniform(0,6.28,8)
    ripple=sum(np.sin(v[:,0]*fr+p)*a for fr,p,a in zip([1.1,2.3,3.7,5.1],ph,[.10,.08,.05,.03]))
    P=np.c_[v[:,0],ripple,v[:,1]+.2]
    # asma: üst kenar daralır, bazı noktalar düşer (fisto)
    tgt=P[top].copy()
    x=tgt[:,0]
    tgt[:,0]=x*.62+.25*np.sin(x*1.3+ph[4])
    tgt[:,1]=.42*np.sin(x*4.2+ph[5])+.18*np.sin(x*2.3+ph[6])
    tgt[:,2]=P[top][:,2]-.9*(np.sin(x*.55+ph[7])**2)-.35*np.sin(x*1.9)**2
else:
    W,H=9,9
    v,f=grid(N,N,W,H)
    ph=rng.uniform(0,6.28,8)
    z=.12+sum(np.sin(v[:,0]*a+v[:,1]*b+p)*.05 for a,b,p in zip([1.3,-.8,2.1,.6],[.9,1.7,-.5,2.6],ph))
    P=np.c_[v[:,0],v[:,1]-H/2,z]
    top=(np.abs(v[:,0])>W/2-1e-6)
    tgt=P[top].copy(); s=np.sign(tgt[:,0])
    tgt[:,0]*=.66
    tgt[:,1]=tgt[:,1]+s*.9
    tgt[:,2]=.05
me=bpy.data.meshes.new('k'); me.from_pydata(P.tolist(),[],f)
ob=bpy.data.objects.new('k',me); sc.collection.objects.link(ob)
ob.shape_key_add(name='B'); k=ob.shape_key_add(name='T'); idx=np.where(top)[0]
for i,q in zip(idx,tgt): k.data[int(i)].co=q
k.value=0; k.keyframe_insert('value',frame=1); k.value=1; k.keyframe_insert('value',frame=int(F*.7))
g=ob.vertex_groups.new(name='pin'); g.add([int(i) for i in idx],1,'REPLACE')
m=ob.modifiers.new('c','CLOTH'); s=m.settings
s.quality=6; s.mass=.45; s.tension_stiffness=22; s.compression_stiffness=22; s.shear_stiffness=8; s.bending_stiffness=1.6
s.tension_damping=8; s.bending_damping=1; s.air_damping=2.5
s.vertex_group_mass='pin'
m.collision_settings.collision_quality=3; m.collision_settings.distance_min=.02
m.collision_settings.use_self_collision=(mod!='perde'); m.collision_settings.self_distance_min=.02
m.point_cache.frame_start=1; m.point_cache.frame_end=F
bpy.ops.mesh.primitive_plane_add(size=40); fl=bpy.context.object; fl.modifiers.new('x','COLLISION'); fl.collision.thickness_outer=.01
sc.frame_end=F
for i in range(1,F+1): sc.frame_set(i)
d=bpy.context.evaluated_depsgraph_get(); em=ob.evaluated_get(d).to_mesh()
co=np.empty(len(em.vertices)*3); em.vertices.foreach_get('co',co)
np.savez_compressed(f'r/{mod}{sys.argv[3] if len(sys.argv)>3 else ""}.npz',v=co.reshape(-1,3),f=np.array(f))
c=co.reshape(-1,3); print(mod,c.min(0),c.max(0),round(time.time()-t))
