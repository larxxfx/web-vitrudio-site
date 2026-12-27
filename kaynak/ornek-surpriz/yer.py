"""Anı kutusu açıkken dört fotoğrafın görseldeki yeri (merkez, genişlik, eğim; 0-1)."""
import ani; from ani import *
from bpy_extras.object_utils import world_to_camera_view as W2
import json
s, G = ani.kur(960, 1); ani.poz(G, DON + AC - 1); bpy.context.view_layer.update(); R = {}
for o, i in G['pol']:
    q = [W2(s, G['cam'], o.matrix_world @ Vector(p)) for p in ((-.4, 0, 0), (.4, 0, 0), (.4, .96, 0), (-.4, .96, 0))]; P = [(a.x, 1 - a.y) for a in q]
    R[i] = dict(x=round(sum(p[0] for p in P) / 4, 4), y=round(sum(p[1] for p in P) / 4, 4), w=round(math.dist(P[0], P[1]), 4), r=round(math.degrees(math.atan2(P[1][1] - P[0][1], P[1][0] - P[0][0])), 1))
print('YER', json.dumps(R))
