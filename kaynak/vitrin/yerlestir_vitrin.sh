#!/bin/sh
# yerlestir_vitrin.sh DEPO ESER_KLASORU : vitrini academy/kampus3b içine derler (kampüs sahnesiyle aynı three parçasını paylaşır), kaynakları kaynak/vitrin içine koyar
set -e; K=$(cd "$(dirname "$0")" && pwd); D=$1; E=$2; H=$D/academy/kampus3b; Q=/mnt/project-files/3b-kampus/kaynak/web; T=$(mktemp -d /tmp/web/vitderle.XXXX); mkdir -p $T $D/kaynak/vitrin
rm -f $H/parca-*.js; NODE_PATH=/tmp/paket/node_modules /tmp/paket/node_modules/.bin/esbuild kampus3b=$Q/kampus3b.js vitrin3b=$K/vitrin3b.js kitap3b=$K/../kitap3b.js salon3b=$K/../salon3b.js --bundle --splitting --minify --format=esm --target=safari16 --legal-comments=inline --chunk-names=parca-[hash] --outdir=$T --log-level=warning
cp $T/*.js $H/; for a in usturlap cepsaati yerkure baslik kubbe; do cp $E/$a.bin $H/; done; [ -f $H/dunya-bordo.webp ] || python3 $K/dunya_web.py $H; cp $K/vitrin.css $H/
python3 - "$K" "$H" "$E" "$Q" <<'P'
import sys, os, json, hashlib
from PIL import Image
k, h, e, q = sys.argv[1:]; A = json.load(open(k + "/eserler.json", encoding="utf-8")); B = json.load(open(e + "/bilgi.json"))
for a in A: A[a].update(ucgen=B[a]["ucgen"], kb=B[a]["kb"])
ad = [f"{a}.bin" for a in A] + ["vitrin3b.js"] + sorted(f for f in os.listdir(h) if f.startswith(("parca-", "dunya-"))); s = hashlib.sha1(b"".join(open(f"{h}/{f}", "rb").read() for f in ad)).hexdigest()[:8]
open(h + "/vitrin.js", "w", encoding="utf-8").write(open(k + "/vitrin.js", encoding="utf-8").read().replace("/*ESERLER*/{}", json.dumps(A, ensure_ascii=False, separators=(",", ":"))).replace("/*SURUM*/", s)); print("surum", s)
for a in A: i = Image.open(f"{e}/afis/{a}.png"); i = i.resize((220, 220), Image.LANCZOS); i.save(f"{h}/eser-{a}.webp", quality=82, method=6)
i = Image.open(f"{e}/afis/afis.png"); i.save(f"{h}/vitrin-afis.webp", quality=80, method=6); print("afis", os.path.getsize(f"{h}/vitrin-afis.webp") // 1024, "KB")
# kampüs sahnesinin sürümü de değişir
dos = [f for f in sorted(os.listdir(h)) if f in ("agac-k.webp", "agac.webp", "desen.webp", "ince.bin", "isik-k.webp", "isik.webp", "kampus.bin", "kampus-k.bin", "logo.webp", "zemin-k.webp", "zemin.webp")]; v = hashlib.sha1(b"".join(open(f"{h}/{f}", "rb").read() for f in dos + ["kampus3b.js", "yerler.json"])).hexdigest()[:8]
open(h + "/acilis.js", "w", encoding="utf-8").write(open(q + "/acilis.js", encoding="utf-8").read().replace("/*BOYUT*/{}", json.dumps({f: os.path.getsize(f"{h}/{f}") for f in dos}, separators=(",", ":"))).replace("/*SURUM*/", v)); print("kampus surum", v)
P
cp $K/vitrin3b.js $K/vitrin.js $K/vitrin.css $K/eserler.json $K/dunya_web.py $K/yerlestir_vitrin.sh $K/sayfa.py $K/../../eser.py $K/../../afis.py $D/kaynak/vitrin/; ls -la $H/*.js $H/*.bin | awk '{print int($5/1024)" KB",$9}' | sed "s#$H/##"
