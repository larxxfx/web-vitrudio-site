#!/bin/sh
# Dolabın bütün sayfa çizimleri (Blender'ın Python'u: pip install bpy). Önce doku: python3 yap.py. Dört çekirdekte ~30 dakika. Sonra: python3 web.py. Biten atlanır
P=${PY:-python3}; cd "$(dirname "$0")"; mkdir -p cikti
c(){ [ -s cikti/$5.png ] || $P cizim.py $1 $2 $3 $4 $PWD/cikti/$5.png; }
c YATAY kapali 5400 28 y-kapali; c TABLET kapali 2200 28 t-kapali; c DIKEY kapali 1320 28 d-kapali
c YATAY bos 3360 16 y-bos; c TABLET bos 900 14 t-bos; c DIKEY bos 700 14 d-bos; c YATAY ust 900 30 ust; c YATAY yan 600 20 yan
