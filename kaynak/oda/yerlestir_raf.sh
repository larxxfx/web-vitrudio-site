#!/bin/sh
# yerlestir_raf.sh DEPO CEKMECE_KLASORU [RAF_BOS.png] : kitaplığın kitabını ve çekmecesini siteye koyar. Önce vitrin/yerlestir_vitrin.sh (kitap3b.js oradan derlenir).
set -e; K=$(cd "$(dirname "$0")" && pwd); D=$1; C=$2; B=$3; H=$D/academy/oda; mkdir -p $H/cekmece $D/kaynak/oda
cp $K/oda.css $H/; cp $K/oda.css $K/oda.js $K/oda-duz.js $K/oda-duz.css $K/kitap3b.js $K/yerlestir_raf.sh $K/../cekmece.py $K/../raf.py $D/kaynak/oda/
python3 - "$K" "$H" "$C" "$B" "$D" <<'P'
import sys, os, glob, hashlib
from PIL import Image
k, h, c, b, d = sys.argv[1:]
for i in range(28):
    y = f"{c}/{i:02d}.png"
    if not os.path.exists(y): y = min(glob.glob(c + "/[0-9]*.png"), key=lambda q: abs(int(os.path.basename(q)[:2]) - i)); print("eksik", i)
    g = Image.open(y).convert("RGB"); g.save(f"{h}/cekmece/b{i:02d}.webp", quality=72, method=6); g.resize((680, round(680 * g.height / g.width)), Image.LANCZOS).save(f"{h}/cekmece/k{i:02d}.webp", quality=68, method=6)
open(f"{h}/cekmece/yer.json", "w").write(open(c + "/yer.json").read().replace(" ", ""))
if b:                                                                         # raf.webp ile aynı ton ve tane
    u = open(k + "/uret_oda.py", encoding="utf-8").read(); exec(u[u.index("def bordo"):u.index("sys.path.insert")]); sys.path.insert(0, k + "/../gercek"); from paket import isle
    bordo(Image.open(b).convert("RGB")).save("/tmp/_bos.png"); isle("/tmp/_bos.png", h + "/raf-bos", ["2400:"], 78)
say = hashlib.sha1(b"".join(open(y, "rb").read() for y in sorted(glob.glob(f"{h}/cekmece/*")) + [d + "/academy/kampus3b/kitap3b.js"])).hexdigest()[:8]
open(h + "/oda.js", "w", encoding="utf-8").write(open(k + "/oda.js", encoding="utf-8").read().replace("/*SURUM*/", say)); print("surum", say, sum(os.path.getsize(y) for y in glob.glob(h + "/cekmece/b*")) // 1024, "KB buyuk,", sum(os.path.getsize(y) for y in glob.glob(h + "/cekmece/k*")) // 1024, "KB kucuk")
P
