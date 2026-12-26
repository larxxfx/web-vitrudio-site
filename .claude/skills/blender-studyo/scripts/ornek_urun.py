"""Örnek: ürün sahnesi (cam şişe, metal kapak, podyum, kemer). python ornek_urun.py ÇIKTI_KLASÖRÜ [hizli]"""
import json
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import studyo as s

cikti = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else "cikti")
hizli = "hizli" in sys.argv
s.temiz_sahne()

# Ölçüler metre: şişe 18 cm
omuz = [math.pi / 2 * i / 14 for i in range(15)]
dis = [(.0145 + .0225 * math.cos(a), .098 + .036 * math.sin(a)) for a in omuz]
ic = [(.0112 + .0228 * math.cos(a), .098 + .0325 * math.sin(a)) for a in reversed(omuz)]
govde = s.donel("Sise", [(0, 0), (.032, 0), (.0355, .002), (.037, .006), *dis, (.0135, .137), (.0135, .152),
                         (.0105, .152), (.0105, .134), *ic, (.034, .011), (.031, .006), (0, .006)])
s.ata(govde, s.cam("Amber cam", "#F2B25C"))
sivi = s.donel("Sivi", [(0, .0062), (.0308, .0062), (.0338, .0112), (.0338, .086), (0, .086)])
s.ata(sivi, s.cam("Sivi", "#EDA23F", ior=1.36))
kapak = s.donel("Kapak", [(0, .1535), (.0165, .1535), (.0175, .1545), (.0175, .180), (.0165, .1815), (0, .1815)])
s.ata(kapak, s.malzeme("Pirinc", "#D9A955", metal=1, puruz=.24, puruz_oynama=.06, olcek=40))
bilezik = s.donel("Bilezik", [(.0138, .133), (.0165, .133), (.0165, .137), (.0138, .137), (.0138, .133)])
s.ata(bilezik, kapak.data.materials[0])
etiket = s.donel("Etiket", [(.0371, .034), (.0374, .034), (.0374, .078), (.0371, .078), (.0371, .034)])
s.ata(etiket, s.malzeme("Kagit", "#F1E7D6", puruz=.85, kabartma=.03, olcek=400))
serit = s.donel("Serit", [(.0374, .054), (.0377, .054), (.0377, .0555), (.0374, .0555), (.0374, .054)])
s.ata(serit, kapak.data.materials[0])
urun = [govde, sivi, kapak, bilezik, etiket, serit]

bordo = s.malzeme("Bordo siva", "#6E1B2A", puruz=.78, puruz_oynama=.1, kabartma=.22, olcek=60)
acik = s.malzeme("Acik bordo", "#8C2A3A", puruz=.7, puruz_oynama=.1, kabartma=.18, olcek=60)
sahne = [s.silindir("Podyum alt", .125, .028, (0, 0, -.053), pah=.003), s.silindir("Podyum ust", .085, .025, (0, 0, -.025), pah=.003),
         s.kutu("Zemin", (3, 3, .02), (0, .6, -.063)), s.kutu("Duvar", (3, .04, 2), (0, .36, .9))]
kemer = s.donel("Kemer", [(.135, 0), (.165, 0), (.165, .05), (.135, .05), (.135, 0)], konum=(-.055, .30, .10))
kemer.rotation_euler.x = 1.5707963
for o in sahne[2:]:
    s.ata(o, bordo)
for o in (*sahne[:2], kemer):
    s.ata(o, acik)

s.render_ayar(540 if hizli else 1080, 675 if hizli else 1350, 32 if hizli else 96)
s.studyo_isik(urun, guc=2.6, dunya=.35)
s.arka_isik(urun, guc=1.1)
s.kamera(urun, yon=(.18, -1, .16), mercek=85, pay=1.45, netlik=5.6)
rapor = {"render": s.render(os.path.join(cikti, "urun.png")), "denetim": s.denetle(urun),
         "glb": s.glb(urun, os.path.join(cikti, "urun.glb")), "blend": s.kaydet(os.path.join(cikti, "urun.blend"))}
print(json.dumps(rapor, ensure_ascii=False, indent=1))
