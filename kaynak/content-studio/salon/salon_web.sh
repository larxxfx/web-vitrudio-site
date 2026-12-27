#!/bin/sh
# salon_web.sh KLASOR : kubbeli salonun web katmanları (genis: bilgisayar ve tablet, dar: telefon)
P=${PY:-$HOME/bpy/ortam/bin/python}; K=$(cd "$(dirname "$0")" && pwd)/salon.py; C=$1; mkdir -p $C
c() { [ -f "$C/$2.$6" ] || MOD=$1 $P $K $C/$2.png $3 $4 $5 >> $C/gunluk.txt 2>&1; echo $2 $(date +%T); }
c orgu orgu genis 1600 4 bin; c orgu orgu-dar dar 1000 4 bin
c arka arka genis 2080 36 png
c yakin2 yakin2 genis 1500 30 png; c yakin1 yakin1 genis 1500 30 png; c yakin3 yakin3 genis 1500 30 png; c yakin0 yakin0 genis 1500 30 png; c yakin4 yakin4 genis 1500 30 png
c pay pay genis 700 40 npy; c payarka payarka genis 700 40 npy
c arka arka-dar dar 940 34 png; c pay pay-dar dar 380 40 npy; c payarka payarka-dar dar 380 40 npy; echo TAMAM
