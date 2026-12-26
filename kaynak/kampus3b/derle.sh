#!/bin/sh
# derle.sh SITE_KLASORU : sahne kodunu küçültür, sayfayı ve boyut listesini yazar. three@0.170.0, gsap ve esbuild /tmp/paket içinde.
K=$(cd "$(dirname "$0")" && pwd); C=$1
NODE_PATH=/tmp/paket/node_modules /tmp/paket/node_modules/.bin/esbuild $K/kampus3b.js --bundle --minify --format=esm --target=safari16 --legal-comments=inline --outfile=$C/kampus3b.js --log-level=warning
cp $K/index.html $K/kampus.css $C/; cp /home/claude/web-vitrudio-site/academy/font/eb-garamond-*-400-*.woff2 $C/
python3 - "$K" "$C" <<'P'
import sys,os,json
k,c=sys.argv[1:]; b={f:os.path.getsize(f"{c}/{f}") for f in os.listdir(c) if f.endswith((".bin",".webp")) and not f.startswith("kampus-")}
open(f"{c}/sayfa.js","w").write(open(f"{k}/sayfa.js").read().replace("/*BOYUT*/{}",json.dumps(b,separators=(",",":"))))
P
