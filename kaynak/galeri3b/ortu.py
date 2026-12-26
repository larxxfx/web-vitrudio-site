"""Kaidenin üstüne düşen kadife örtü: Blender kumaş benzetimi. Çıktı: ortu.npz (ızgara köşeleri)."""
import bpy, numpy as np, sys, math
CIK = sys.argv[-1]
bpy.ops.wm.read_factory_settings(use_empty=True)
s = bpy.context.scene
def cisim(ob, surt=8):
    bpy.context.view_layer.objects.active = ob
    m = ob.modifiers.new("c", "COLLISION"); ob.collision.thickness_outer = .012; ob.collision.cloth_friction = surt
bpy.ops.mesh.primitive_cylinder_add(vertices=96, radius=1.55, depth=.42, location=(0, 0, .21)); p = bpy.context.object
b = p.modifiers.new("b", "BEVEL"); b.width = .02; b.segments = 3; cisim(p, 60)
bpy.ops.mesh.primitive_plane_add(size=14, location=(0, 0, 0)); cisim(bpy.context.object, 60)
N, M = 72, 62
bpy.ops.mesh.primitive_grid_add(x_subdivisions=N, y_subdivisions=M, size=1, location=(.93, -.76, .66), rotation=(0, 0, -2.25)); k = bpy.context.object
k.scale = (2.7, 2.2, 1); bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
me = k.data; rng = np.random.default_rng(4)
for v in me.vertices:   # örtü bir uçtan toplanıp bırakılmış: kıvrımlar kaide üstünde sık, dışarıda açık
    u, w = v.co.x / 2.7, v.co.y / 2.2
    a = .50 + .42 * (w + .5); yk = (1.12 - a) * .30
    v.co.x = u * 2.7 * a + .05 * math.sin(5 * w + 1)
    v.co.z = yk * math.sin(2 * math.pi * 4.6 * u + 1.5 * math.sin(2.6 * w + .4)) * (.75 + .35 * math.sin(7 * u + 2)) + .03 * math.sin(11 * u + 6 * w) + rng.normal(0, .002)
c = k.modifiers.new("k", "CLOTH"); st = c.settings
st.quality = 5; st.mass = .55; st.tension_stiffness = 25; st.compression_stiffness = 25; st.shear_stiffness = 8; st.bending_stiffness = 1.2; st.air_damping = 2
c.collision_settings.distance_min = .012; c.collision_settings.friction = 40; c.collision_settings.use_self_collision = True; c.collision_settings.self_distance_min = .012; c.collision_settings.collision_quality = 3
s.frame_end = 80; c.point_cache.frame_end = 80
for f in range(1, 81): s.frame_set(f)
d = bpy.context.evaluated_depsgraph_get(); e = k.evaluated_get(d).to_mesh()
P = np.array([k.matrix_world @ v.co for v in e.vertices]); T = np.array([list(q.vertices) for q in e.polygons])
print(P.min(0), P.max(0), P.shape, T.shape)
np.savez(CIK, p=P, f=T)
