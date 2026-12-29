cd /root/oda
for a in $1; do ~/bpy-ortam/bin/python odalar.py $a 1800 48 ~/oda/s/$a >s/$a.log 2>&1; DIK=1 ~/bpy-ortam/bin/python odalar.py $a 1080 48 ~/oda/s/$a-d >s/$a-d.log 2>&1; echo $a $(date +%T) >> s/log; done
