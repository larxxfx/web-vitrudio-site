#!/bin/sh
# Dolabın bütün çizimleri (Blender'ın Python'u: pip install bpy). Dört çekirdekte yaklaşık 15 dakika. Sonra: python3 web.py
P=${PY:-python3}; cd "$(dirname "$0")"; mkdir -p cikti
$P cizim.py YATAY kapali 3360 40 cikti/y-kapali.png; $P cizim.py YATAY bos 3360 24 cikti/y-bos.png
$P cizim.py TABLET kapali 1400 26 cikti/t-kapali.png; $P cizim.py TABLET bos 800 14 cikti/t-bos.png
$P cizim.py DIKEY kapali 1080 26 cikti/d-kapali.png; $P cizim.py DIKEY bos 600 14 cikti/d-bos.png
$P cizim.py YATAY ust 900 30 cikti/ust.png; $P cizim.py YATAY yan 600 20 cikti/yan.png
