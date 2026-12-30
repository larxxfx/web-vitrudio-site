# nohup bash cek.sh > cek.log 2>&1 & : duraklar ve kareler, var olanı atlar
cd /root/yeni/firin; P=~/bpy-ortam/bin/python; T=$(cut -d, -f1-68 anlar.txt); c(){ SURE=420 flock /tmp/blender.lock $P film.py "$@" 2>&1 | grep --line-buffered -E "@@|rror:|HEPSI"; }
while pgrep -f sahne3d.py >/dev/null || [ $(ls ../saat/k/genis ../saat/k/dik | grep -c png) -lt 202 ]; do sleep 5; done
for i in $(seq 1 14); do c genis k/genis 1200 13 $T; c dik k/dik 640 15 $T; done
for i in 1 2 3 4; do c genis k/durak-genis-t 1920 30 0,1,2,3,4,5; c dik k/durak-dik-t 1080 32 0,1,2,3,4,5; done; echo BITTI
