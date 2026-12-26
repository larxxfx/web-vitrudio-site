#!/bin/sh
# yerlestir.sh DEPO : sahneyi derler, ana sayfanın kullandığı dosyaları DEPO/academy/kampus3b içine, kaynakları DEPO/kaynak/kampus3b içine koyar.
set -e; K=$(cd "$(dirname "$0")" && pwd); D=$1; S=/tmp/web/site; H=$D/academy/kampus3b; mkdir -p $H $D/kaynak/kampus3b
sh $K/derle.sh $S; cp $S/kampus3b.js $S/kampus.bin $S/ince.bin $S/isik.webp $S/isik-k.webp $S/zemin.webp $S/zemin-k.webp $S/agac.webp $S/agac-k.webp $S/desen.webp $S/logo.webp $S/yerler.json $K/acilis.css $H/
cp $S/kampus-1672.webp $H/acilis-1672.webp; cp $S/kampus-900.webp $H/acilis-900.webp; cp /tmp/web/acilis-dar.webp $H/
python3 - "$K" "$H" <<'P'
import sys,os,json,hashlib
k,c=sys.argv[1:]; ad=[f for f in sorted(os.listdir(c)) if f.endswith((".bin",".webp")) and not f.startswith("acilis")]
h=hashlib.sha1(b"".join(open(f"{c}/{f}","rb").read() for f in ad+["kampus3b.js","yerler.json"])).hexdigest()[:8]
open(f"{c}/acilis.js","w").write(open(f"{k}/acilis.js").read().replace("/*BOYUT*/{}",json.dumps({f:os.path.getsize(f"{c}/{f}") for f in ad},separators=(",",":"))).replace("/*SURUM*/",h)); print("surum",h)
P
cp $K/kampus3b.js $K/acilis.js $K/acilis.css $K/derle.sh $K/yerlestir.sh $K/paketle.py $K/bina.py $K/zemin.py $K/agac.py $K/dene.py $K/lut.py $K/../orgu.py $K/../yapilar.py $K/../malzeme.py $K/../bitki_gercek.py $K/../kampus.py $K/../birlestir.py $D/kaynak/kampus3b/
