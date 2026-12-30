# Kareler ve duraklar; var olanı atlar, yarım kalınca yeniden çalıştır: nohup bash cek.sh > cek.log 2>&1 &
cd /root/yeni/saat; P=~/bpy-ortam/bin/python
for b in genis dik; do flock /tmp/blender.lock $P sahne3d.py $b durak 0,1,2 2>&1 | grep --line-buffered -E "@@|rror:"; flock /tmp/blender.lock $P sahne3d.py $b durak 2>&1 | grep --line-buffered -E "@@|rror:"; done
for i in 1 2 3 4 5 6 7 8 9 10 11 12; do for b in genis dik; do flock /tmp/blender.lock $P sahne3d.py $b kare 330 2>&1 | grep --line-buffered -E "@@|rror:"; done; done; echo BITTI
