#!/bin/sh
# yerlestir_salon.sh DEPO KATMAN_KLASORU : salon_web.sh çıktısını siteye koyar. Önce vitrin/yerlestir_vitrin.sh (salon3b.js oradan derlenir).
set -e; K=$(cd "$(dirname "$0")" && pwd); D=$1; C=$2; H=$D/academy/content-studio/arsiv; mkdir -p $H/salon3b; cp $K/pus.webp $H/salon3b/
cp $K/salon.css $H/; cp $K/salon.js $K/salon.css $K/yerlestir_salon.sh $K/bordo_duvar.py $K/../salon3b.js $K/../../salon.py $K/../../salon_web.py $K/../../salon_web.sh $D/kaynak/content-studio/salon/
~/bpy/ortam/bin/python - "$C" <<'P'
import sys, numpy as np, glob
c = sys.argv[1]
def yum(a, n):                                                                # paylar yumuşak: gürültü ve kenar izi kalmasın
    for e in (0, 1):
        k = np.pad(a, [(n, n) if i == e else (0, 0) for i in range(3)], mode="edge"); s = np.cumsum(np.insert(k, 0, 0, axis=e), axis=e); a = (np.take(s, range(2 * n + 1, s.shape[e]), axis=e) - np.take(s, range(0, s.shape[e] - 2 * n - 1), axis=e)) / (2 * n + 1)
    return a
for y in glob.glob(c + "/pay*.npy"): a = np.load(y); a = yum(np.minimum(a, 4), 2); a = a / np.maximum(a.sum(2, keepdims=True), 1e-4); np.save(y.replace("pay", "x_pay"), (np.clip(a, 0, 1) * 254 + 1).astype("u1"))
P
python3 - "$C" "$H" "$K" "$D" <<'P'
import sys, os, gzip, glob, hashlib, ast, struct
from PIL import Image
c, h, k, d = sys.argv[1:]; w = h + "/salon3b"
sys.path.insert(0, k + "/../../gercek"); from paket import isle; sys.path.insert(0, k); from bordo_duvar import bordo_duvar
T = {}
def hz(a): bordo_duvar(Image.open(f"{c}/{a}.png")).save(f"/tmp/_{a}.png"); return f"/tmp/_{a}.png"
isle(hz("salon"), h + "/salon", ["3000:-b", "2080:", "1280:-k"], 80); isle(hz("salon-dar"), h + "/salon-dar", ["1300:"], 78)
isle(hz("arka"), w + "/arka", ["3000:-b", "2080:"], 78); isle(hz("arka-dar"), w + "/arka-dar", ["1300:"], 76); [isle(hz(f"yakin{i}"), f"{w}/yakin{i}", ["2200:-b", "1500:"], 78) for i in range(5)]
for y in glob.glob(c + "/x_pay*.npy"):
    b = open(y, "rb").read(); n = struct.unpack("<H", b[8:10])[0]; s = ast.literal_eval(b[10:10 + n].decode())["shape"]; Image.frombytes("RGBA", (s[1], s[0]), b[10 + n:]).save(f"{w}/{os.path.basename(y)[2:-4]}.webp", quality=88, alpha_quality=88, method=6, exact=True)
[open(f"{w}/{a}.bin", "wb").write(gzip.compress(open(f"{c}/{a}.bin", "rb").read(), 9, mtime=0)) for a in ("orgu", "orgu-dar")]   # telefonda yerküre ve masa başka yerde: kendi ağı
for a in ("orgu", "orgu-dar"): open(f"{w}/{a}.json", "w").write(open(f"{c}/{a}.json").read().replace(" ", ""))
for i in range(5): open(f"{w}/yakin{i}.json", "w").write(open(f"{c}/yakin{i}.json").read().replace(" ", ""))
s = hashlib.sha1(b"".join(open(y, "rb").read() for y in sorted(glob.glob(w + "/*")) + [d + "/academy/kampus3b/salon3b.js"])).hexdigest()[:8]
open(h + "/salon.js", "w", encoding="utf-8").write(open(k + "/salon.js", encoding="utf-8").read().replace("/*SURUM*/", s)); print("salon surum", s, {os.path.basename(y): os.path.getsize(y) // 1024 for y in glob.glob(w + "/*")})
P
