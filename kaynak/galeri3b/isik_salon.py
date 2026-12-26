"""Kapıların arkasındaki kare sergi salonunun zemin ve tavan ışığı. Duvarlar yuvarlak salonun panel haritasını kullanır."""
import sys, os, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ortak import *
s = baslat(int(sys.argv[-1]), sys.argv[-2])
SICAK = (1.0, .74, .47); AMBER = (1.0, .62, .32)
KADIFE = mal("kadife", (.20, .018, .036)); ALTIN = mal("altin", (.62, .44, .25)); MERMER = mal("mermer", (.42, .33, .27))
TAVAN = mal("tavan", (.45, .34, .25)); KUBBE = mal("kubbe", (.36, .25, .19)); FOTO = mal("foto", (.14, .11, .10))
LED = mal("led", None, AMBER, 9); LEDK = mal("ledk", None, SICAK, 16)

P, H, MZ = 4.19, 5.0, 2.12; G = 2 * P                       # iki panel eninde, iki panel derinliğinde
def panel(x, y, a):                                             # duvar panelinin orta noktası ve salona bakan yönü
    M = Matrix.Rotation(a, 4, "Z"); M.translation = Vector((x, y, 0)); return M     # yerel +y salona bakar
def duvar(M, W=P, x=0): return izgara("duvar", lambda u, v: tuple(M @ Vector((x + (u - .5) * W, 0, v * H))), 2, 2, KADIFE, True)
paneller = [panel(-P, -P / 2, -math.pi / 2), panel(-P, P / 2, -math.pi / 2), panel(P, -P / 2, math.pi / 2), panel(P, P / 2, math.pi / 2), panel(-P / 2, P, math.pi), panel(P / 2, P, math.pi)]
for M in paneller:
    duvar(M); W, Y = 2.55, 1.70; ust = MZ + Y / 2
    kutu("cerceve", W + .2, Y + .2, .09, M @ Matrix.Translation((0, .055, MZ)), ALTIN); kutu("foto", W, Y, .01, M @ Matrix.Translation((0, .104, MZ)), FOTO)
    lz, ly = ust + .34, .40; kutu("lamba", 1.16, .035, .05, M @ Matrix.Translation((0, ly, lz + .03)), ALTIN)
    L = isikla("cubuk", "AREA", M @ Vector((0, ly, lz)), None, 15, SICAK, shape="RECTANGLE", size=1.1, size_y=.04)
    R3 = M.to_3x3(); yon = (R3 @ Vector((0, -.62, -1))).normalized(); x = (R3 @ Vector((1, 0, 0))).normalized(); z = -yon; y = z.cross(x)
    L.matrix_world = Matrix.Translation(M @ Vector((0, ly, lz))) @ Matrix((x, y, z)).transposed().to_4x4()
    isikla("spot", "SPOT", M @ Vector((0, 1.35, H - .28)), M @ Vector((0, 0, 2.25)), 420, SICAK, spot_size=math.radians(50), spot_blend=.8, shadow_soft_size=.05)
    isikla("yalayan", "SPOT", M @ Vector((0, .62, H - .05)), M @ Vector((0, .1, 0)), 300, AMBER, spot_size=math.radians(62), spot_blend=.75, shadow_soft_size=.04)
g = panel(0, -P, 0)
for x in (-1, 1): duvar(g, P - 1.18, x * (1.18 + (P - 1.18) / 2))
izgara("lento", lambda u, v: tuple(g @ Vector(((u - .5) * 2.36, 0, 3.3 + v * (H - 3.3)))), 1, 1, KADIFE, True)
def cerceve_led(yarim, z0, z1, m, ters):                        # kare çevreyi dolanan ince şerit
    K = [(-yarim, -yarim), (yarim, -yarim), (yarim, yarim), (-yarim, yarim)]
    for i in range(4):
        a, b = K[i], K[(i + 1) % 4]; izgara("serit", lambda u, v: (a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u, z0 + (z1 - z0) * v), 1, 1, m, ters)
cerceve_led(P - .05, .03, .22, ALTIN, False); cerceve_led(P - .06, .012, .03, LED, False)
T = 2.55                                                         # tavan havuzunun yarı kenarı
cerceve_led(T, H, H + .42, ALTIN, False); cerceve_led(T + .12, H + .26, H + .30, LEDK, False)
zemin = izgara("zemin", lambda u, v: ((u - .5) * G, (v - .5) * G, 0), 1, 1, MERMER)
tavan = izgara("tavan", lambda u, v: ((u - .5) * G, (v - .5) * G, H), 32, 32, TAVAN, True)
import bmesh
bm = bmesh.new(); bm.from_mesh(tavan.data); bmesh.ops.delete(bm, geom=[f for f in bm.faces if abs(f.calc_center_median().x) < T and abs(f.calc_center_median().y) < T], context="FACES"); bm.to_mesh(tavan.data); bm.free()
havuz = izgara("havuz", lambda u, v: ((u - .5) * 2 * (T + .3), (v - .5) * 2 * (T + .3), H + .42), 1, 1, TAVAN, True)
def silindir(r, z0, z1, m): izgara("puf", lambda u, v: (r * math.cos(u * 2 * math.pi), r * math.sin(u * 2 * math.pi), z0 + (z1 - z0) * v), 48, 1, m); izgara("puf", lambda u, v: (r * v * math.cos(u * 2 * math.pi), r * v * math.sin(u * 2 * math.pi), z1), 48, 1, m, True)
silindir(.82, .06, .46, KADIFE)
pisir(zemin, "s_zemin", 512, 512); pisir(tavan, "s_tavan", 512, 512); pisir(havuz, "s_havuz", 128, 128)
