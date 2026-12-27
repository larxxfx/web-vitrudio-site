#!/bin/sh
# yerlestir_arsiv.sh DEPO SALON_KLASORU : salon görsellerini webp yapar, tabelaların yerini yazar, sayfaları üretir
set -e; K=$(cd "$(dirname "$0")" && pwd); D=$1; S=$2; H=$D/academy/content-studio/arsiv; mkdir -p $H $D/kaynak/content-studio/salon; cp $K/arsiv.css $K/arsiv.js $H/; cp $S/salon.json $K/../../salon.py $K/yerlestir_arsiv.sh $D/kaynak/content-studio/salon/
python3 - $S $H <<'P'
import sys, json, os
from PIL import Image
s, h = sys.argv[1:]
def y(im, ad, en, q): im = im.resize((en, round(im.height * en / im.width)), Image.LANCZOS); im.save(f"{h}/{ad}.webp", quality=q, method=6); print(ad, im.size, os.path.getsize(f"{h}/{ad}.webp") // 1024, "KB")
g = Image.open(s + "/salon.png").convert("RGB"); y(g, "salon", 2080, 76); y(g, "salon-k", 1280, 74); y(Image.open(s + "/dar.png").convert("RGB"), "salon-dar", 900, 74)
J = json.load(open(s + "/salon.json"))["kemer"]; open(h + "/arsiv-yer.css", "w").write("/* salon.py ölçülerinden üretildi */\n" + "".join(f".ra-tab .k{k}{{left:{a[0] + a[2] / 2:.2f}%;top:{a[1] + a[3] * .52:.2f}%}}\n" for k, a in J.items()))
P
cd $D && python3 kaynak/content-studio/uret.py
