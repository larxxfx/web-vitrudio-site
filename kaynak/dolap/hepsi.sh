#!/bin/sh
# mkdir -p c; ebg.ttf: EB Garamond 500 (latin + tr birleşik, fonttools ile). açılışın bütün kareleri ve 17 fon; biten atlanır. hepsi.sh > gunluk.txt
P=~/bpy/ortam/bin/python; cd "$(dirname "$0")"
is(){ [ -s c/$1-$2-$3$6.png ] || { $P cekmece.py $1 $2 $3 $4 $5 $PWD/c/$1-$2-$3$6.png >/tmp/son.txt 2>&1 && echo "$1 $2 $3 $(date +%T)"; }; }
for d in yatay dikey tablet; do
 for i in $(seq 0 58); do is $d kare $i 640 24; done
 is $d kare 58 1280 56 b
 case $d in yatay) e=1600;; tablet) e=1100;; dikey) e=760;; esac
 for i in $(seq 0 16); do is $d fon $i $e 20; done
done; echo BITTI
