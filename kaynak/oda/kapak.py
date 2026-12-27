"""Raftaki ciltlerin ön kapakları, saydam zemin. kapak.py KLASOR EN ORNEK"""
import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from oda import *
for ad, c in dict(bordo="#5E1222", taba="#7F4E2A", krem="#C6AC7E", yesil="#3C3A22", koyu="#3A2117").items():
    w, h = .235, .335; S = basla(int(sys.argv[2]), round(int(sys.argv[2]) * (h + .012) / (w + .012)), int(sys.argv[3]), ("#3A1A20", .4), .35); S.render.film_transparent = True; S.render.image_settings.color_mode = "RGBA"
    o = Orgu("kapak"); L, Y = deri(c, .95), yaldiz(); o.kutu(-w / 2, w / 2, -h / 2, h / 2, -.006, 0, L, .002); o.boru([(-w / 2 + .012, y, -.0022) for y in (-h / 2 + .002, 0, h / 2 - .002)], .0024, deri(c, .3), 10)
    def cer(k, t, sol=.0):
        x0, x1, y0, y1 = -w / 2 + k + sol, w / 2 - k, -h / 2 + k, h / 2 - k
        for a in ((x0, x1, y0, y0 + t), (x0, x1, y1 - t, y1), (x0, x0 + t, y0, y1), (x1 - t, x1, y0, y1)): o.kutu(*a, 0, .0004, Y)
    cer(.013, .0016, .012); cer(.018, .0006, .012); cx = .006
    for sx in (-1, 1):
        for sy in (-1, 1):                                                    # köşe süsü: iki kıvrım ve baklava
            X, T = (w / 2 - .018 - (.012 if sx < 0 else 0)) * sx, (h / 2 - .018) * sy
            for r, q in ((.024, 0), (.016, .001)): o.boru([(X - sx * r * (1 - math.sin(a)), T - sy * r * (1 - math.cos(a)), .0002) for a in [PI / 2 * i / 16 for i in range(17)]], .0005, Y, 6)
            d = .0035; mx, my = X - sx * .009, T - sy * .009; o.yuz([(mx - d, my, .0005), (mx, my - d, .0005), (mx + d, my, .0005), (mx, my + d, .0005)], Y)
    my = -h / 2 + .078                                                        # alt madalyon: kampüsün kubbesi
    for r, t in ((.036, .0008), (.033, .0003)): o.boru([(cx + r * math.cos(a), my + r * math.sin(a), .0002) for a in [2 * PI * i / 72 for i in range(72)]], t, Y, 6, True)
    q = lambda x0, x1, y0, y1: o.kutu(cx + x0, cx + x1, my + y0, my + y1, 0, .0005, Y)
    q(-.022, .022, -.021, -.0195); q(-.020, .020, -.0185, -.0175); [q(x - .0009, x + .0009, -.0165, -.004) for x in [-.018 + .006 * i for i in range(7)]]; q(-.021, .021, -.003, -.0015); [q(x - .0005, x + .0005, -.0005, .005) for x in [-.012 + .003 * i for i in range(9)]]; q(-.0135, .0135, .006, .007)
    for f in (1, .62, .25): o.boru([(cx + .0125 * f * math.cos(a), my + .0075 + .0135 * math.sin(a), .0002) for a in [PI * i / 24 for i in range(25)]], .00045, Y, 6)
    q(-.0008, .0008, .021, .027); o.nesne(False)
    k = kamera((0, 0, 2.5), (0, 0, 0), 36 * 2.5 / (w + .012), 0); k.rotation_euler = (0, 0, 0); k.data.sensor_width = 36; k.data.sensor_fit = "HORIZONTAL"
    isik("a", (-.5, .5, .5), (0, .02, 0), .2, 7, "#FFE2BC"); isik("b", (.6, .1, .8), (0, 0, 0), .5, 3.5, "#FFD2B0"); isik("c", (0, -.5, 1.2), (0, 0, 0), 1, 3, "#EFC4B4"); ciz(f"{sys.argv[1]}/kapak-{ad}.png")
