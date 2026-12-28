#!/bin/sh
# ebg.ttf: EB Garamond 500 (latin + tr birleşik, fonttools ile); önce yap.py. açılışın bütün kareleri ve 17 fon; biten atlanır. hepsi.sh > gunluk.txt
mkdir -p "$(dirname "$0")/c"; P=~/bpy/ortam/bin/python; cd "$(dirname "$0")"
is(){ [ -s c/$1-$2-$3$6.png ] || { $P cekmece.py $1 $2 $3 $4 $5 $PWD/c/$1-$2-$3$6.png >/tmp/son.txt 2>&1 && echo "$1 $2 $3 $(date +%T)"; }; }
for d in dikey tablet yatay; do
 for i in $(seq 0 58); do is $d kare $i 800 16; done
 is $d kare 58 1920 32 b
 case $d in yatay) e=2880;; tablet) e=1500;; dikey) e=1100;; esac
 for i in $(seq 0 16); do is $d fon $i $e 8; done
done; echo BITTI
