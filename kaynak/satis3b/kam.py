import bpy, math
from mathutils import Vector
import studyo as s
def kur(sc, fstop=11, odak=None):
    cd = bpy.data.cameras.new("Kamera"); cam = bpy.data.objects.new("Kamera", cd); sc.collection.objects.link(cam); sc.camera = cam
    cd.sensor_fit = "HORIZONTAL"; cd.sensor_width = 36; cd.lens = 62; cam.location = (0, -1.30, .300); s._bak(cam, (0, 0, .112))
    cd.shift_x = -.168; cd.shift_y = .018; cd.clip_start = .05
    cd.dof.use_dof = True; cd.dof.focus_distance = odak or 1.33; cd.dof.aperture_fstop = fstop; cd.dof.aperture_blades = 0
    return cam
