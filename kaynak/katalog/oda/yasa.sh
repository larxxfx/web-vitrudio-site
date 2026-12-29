P=/root/bpy-ortam/bin/python; cd /root/oda
for a in gunduz aksam gece; do for g in "1800 48 12" "1300 48 8"; do $P cati.py cati $g $a cati; $P cati.py cati $g $a camasir; done; done
for t in bulut1 bulut2 gunes kepenk ay0 ay1 ay2 ay3 ay4 ay5 ay6 ay7; do $P gok.py $t 64; done
echo YASA >> s/log
$P odalar.py boks 1800 48 s/boks; DIK=1 $P odalar.py boks 1080 48 s/boks-d; echo boks2 >> s/log
