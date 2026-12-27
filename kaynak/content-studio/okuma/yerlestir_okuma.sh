#!/bin/sh
# yerlestir_okuma.sh DEPO KITAP_KLASORU : açık kitap görsellerini masaya eritip webp yapar, sayfa ölçülerini okuma.js'e yazar, yazı sayfalarını üretir
set -e; K=$(cd "$(dirname "$0")" && pwd); D=$1; S=$2; H=$D/academy/content-studio/okuma; mkdir -p $H $D/kaynak/content-studio/okuma
for r in bordo yesil taba koyu krem; do for t in genis tek; do g=$S/$t-$r.png; [ -f $g ] || g=$S/$t-bordo.png; e=2200:80; [ $t = tek ] && e=1000:80; [ $H/$t-$r.webp -nt $g ] || python3 $K/karart.py $g $H/$t-$r $t $e; done; done
[ -f $S/masa.png ] && python3 $K/karart.py $S/masa.png $H/masa masa 900:78 || true
[ -f $H/gravur.webp ] || python3 -c "from PIL import Image; import sys; i=Image.open(sys.argv[1]); i.resize((460, 460*i.height//i.width), Image.LANCZOS).save(sys.argv[2], quality=60, alpha_quality=50, method=6)" $K/../../gravur.png $H/gravur.webp
python3 - $S $K $H <<'P'
import sys, json
s, k, h = sys.argv[1:]; Y = {t: {a: b if a == "oran" else [round(v, 2) for v in b] for a, b in json.load(open(f"{s}/{t}-bordo.json")).items()} for t in ("genis", "tek")}
open(h + "/okuma.js", "w", encoding="utf-8").write(open(k + "/okuma.js", encoding="utf-8").read().replace("/*YERLER*/{}", json.dumps(Y, separators=(",", ":"))))
P
cp $K/okuma.css $K/okuma-bas.js $H/; cp $K/okuma.js $K/okuma.css $K/okuma-bas.js $K/karart.py $K/README.md $K/yerlestir_okuma.sh $K/../../acik_kitap.py $D/kaynak/content-studio/okuma/
cd $D && python3 kaynak/content-studio/uret.py | head -c 200000 | tail -3; ls -la $H | awk '{print $5,$9}'
