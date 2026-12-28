"""Keten örtü: gerçek kumaş hesabı. Kumaş biraz bol, masaya kendi ağırlığıyla oturur; kırışıklar kendiliğinden çıkar."""
import bpy, numpy as np, time, math
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; t=time.time()
nx,ny=170,124; EN,BOY=1.7,1.24
bpy.ops.mesh.primitive_grid_add(x_subdivisions=nx,y_subdivisions=ny,size=1); o=bpy.context.object; o.scale=(EN,BOY,1); bpy.ops.object.transform_apply(scale=True); o.location.z=.012; bpy.ops.object.transform_apply(location=True)
me=o.data; v=np.empty(len(me.vertices)*3,np.float32); me.vertices.foreach_get("co",v); v=v.reshape(-1,3); r=np.random.default_rng(3)
# başlangıç: hafif eğri büğrü bırakılmış
x,y=v[:,0],v[:,1]; z=.012+.004*np.sin(x*9+y*6)+.003*np.sin(x*17-y*13+1)+.002*np.sin(y*31+x*7)+r.normal(0,.0004,len(x)); v[:,2]=z; me.vertices.foreach_set("co",v.ravel())
g=o.vertex_groups.new(name="bol")
# solda (yazının arkasında) kumaş neredeyse düz, sağ ve üstte bol
w=np.clip((x+.30)/.35,0,1)*.75+np.clip((y-.05)/.3,0,1)*.35; w=np.clip(w,.10,1)
for i,a in enumerate(w): g.add([i],float(a),"REPLACE")
m=o.modifiers.new("c","CLOTH"); s=m.settings; s.quality=5; s.mass=.25; s.tension_stiffness=40; s.compression_stiffness=40; s.shear_stiffness=8; s.bending_stiffness=.35; s.tension_damping=s.compression_damping=10; s.air_damping=2; s.vertex_group_shrink="bol"; s.shrink_min=0; s.shrink_max=-.022
m.collision_settings.distance_min=.001; m.collision_settings.use_self_collision=False; m.collision_settings.collision_quality=3
bpy.ops.mesh.primitive_plane_add(size=4); p=bpy.context.object; c=p.modifiers.new("k","COLLISION"); p.collision.thickness_outer=.001; p.collision.cloth_friction=12
m.point_cache.frame_end=40
for f in range(1,41): sc.frame_set(f)
d=bpy.context.evaluated_depsgraph_get(); e=o.evaluated_get(d).to_mesh(); q=np.empty(len(e.vertices)*3,np.float32); e.vertices.foreach_get("co",q); q=q.reshape(-1,3)
np.savez("ortu.npz",q=q,nx=nx,ny=ny,en=EN,boy=BOY); print("sure",round(time.time()-t),"z",q[:,2].min(),q[:,2].max(),q[:,2].std(), q.shape)
