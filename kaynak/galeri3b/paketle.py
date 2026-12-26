"""Işık haritalarını ve cisimleri siteye konacak küçük dosyalara çevirir."""
import numpy as np, sys, json, struct
from PIL import Image
from scipy import ndimage as nd
P, C, JS = sys.argv[-3:]
encok = {}
def yaz(ad, a, q=90):
    m = float(np.percentile(a, 99.93)); encok[ad] = round(m, 4)
    b = np.sqrt(np.clip(a / m, 0, 1))[::-1] * 255
    b = b + np.random.default_rng(1).uniform(-.5, .5, b.shape)       # 8 bitte basamak oluşmasın
    Image.fromarray(np.clip(b + .5, 0, 255).astype("uint8")).save(f"{C}/isik-{ad}.webp", quality=q, method=6)
def yum(a, s): return np.dstack([nd.gaussian_filter(a[..., i], s, mode="nearest") for i in range(3)])
D = [np.load(f"{P}/d_{t}.npy") for t in ("yatay", "genis", "dikey", "bos")]
D = [yum((d + d[:, ::-1]) / 2, .8) for d in D]                        # panel aynalı: iki yarının ortalaması gürültüyü azaltır
h, w = D[0].shape[:2]
yaz("duvar", np.vstack([np.hstack([D[0], D[1]]), np.hstack([D[2], D[3]])]), 92)
for ad in ("zemin", "tavan", "kubbe", "kaide"): yaz(ad, yum(np.load(f"{P}/{ad}.npy"), {"zemin": 1.3, "tavan": 3.2, "kubbe": 5, "kaide": .9}[ad]), 88)
for ad in ("s_zemin", "s_tavan", "s_havuz"):                            # kare salon: sağ sol aynalı
    a = np.load(f"{P}/{ad}.npy")[..., :3]; a = (a + a[:, ::-1]) / 2
    if ad == "s_tavan": m = nd.gaussian_filter((a.sum(2) > 1e-4).astype(float), 5)[..., None]; a = a / np.maximum(m, .05)     # ortadaki havuz boş: kenarı karartmasın
    yaz(ad.replace("_", ""), yum(a, {"s_zemin": 1.4, "s_tavan": 5, "s_havuz": 2}[ad]), 88)
# cisim.bin: [parça sayısı] sonra her parça: köşe, üçgen sayısı, sınır kutusu, konum u16, ışık u8, dizin u16
o = open(f"{C}/cisim.bin", "wb"); o.write(struct.pack("<I", 2))
for ad in ("ortu", "heykel"):
    z = np.load(f"{P}/{ad}.npz"); p = z["p"]; p = np.stack([p[:, 0], p[:, 2], -p[:, 1]], 1); q = z["f"].astype(int); t = np.vstack([q[:, [0, 1, 2]], q[:, [0, 2, 3]]])
    a, b = p.min(0), p.max(0); k = np.round((p - a) / (b - a) * 65535).astype("<u2")
    if ad == "ortu":
        e = np.load(f"{P}/ortu_isik.npy"); m = float(np.percentile(e, 99.8)); encok["ortu"] = round(m, 4); e = np.sqrt(np.clip(e / m, 0, 1))
    else: e = np.ones_like(p)
    o.write(struct.pack("<II6f", len(p), len(t), *a, *b)); o.write(k.tobytes()); r = np.round(e * 255).astype("u1").tobytes(); o.write(r + b"\0" * (-(len(r) + k.nbytes) % 4)); r = t.astype("<u2").tobytes(); o.write(r + b"\0" * (-len(r) % 4))
o.close()
open(JS, "w").write("// paketle.py yazar: haritaların doğrusal üst sınırı\nexport const ENCOK = " + json.dumps(encok) + ";\n"); print(encok)
