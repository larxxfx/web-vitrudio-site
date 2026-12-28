cd /home/claude/is
r(){ [ -f cikti/h3/$1-son.png ] || ~/bpy-ortam/bin/python b/hizmet3.py $1 cikti/h3/$1-son.png $2 $3 $4 > cikti/h3/$1.log 2>&1; }
r mektup 2300 3000 64
r muhur 2400 1800 64
r berber 2400 1800 64
r kutu 2400 1800 64
r sise 2400 1800 64
r muhur 2400 1800 64
r kutu 2400 1800 64
r sise 2400 1800 64
r muhur 2400 1800 64
r mektup 2300 3000 64
for p in karolivia luevra roveta kats cizhocam ofice; do r p-$p 1680 1980 56; done
v(){ [ -f cikti/v3s/$2$3-ekran.json ] || ~/bpy-ortam/bin/python b/vitrin3.py cikti/v3s $4 $5 44 --dukkan $1 $6 > cikti/v3s/$2$3.log 2>&1; }
v 0 luevra "" 2400 1680; v 1 karolivia "" 2400 1680; v 2 kats "" 2400 1680; v 3 roveta "" 2400 1680; v 4 cizhocam "" 2400 1680
v 0 luevra -d 1350 1688 --dikey; v 1 karolivia -d 1350 1688 --dikey; v 2 kats -d 1350 1688 --dikey; v 3 roveta -d 1350 1688 --dikey; v 4 cizhocam -d 1350 1688 --dikey
P=~/bpy-ortam/bin/python; mkdir -p cikti/k3s
[ -f cikti/k3s/k100.png ] || $P b/kitap3.py cikti/k3s 3840 2160 56 > cikti/k3s/k.log 2>&1
[ -f cikti/k3s/d100.png ] || $P b/kitap3.py cikti/k3s 1500 1290 56 --dikey > cikti/k3s/d.log 2>&1
$P b/kitap3.py cikti/k3s/film 1200 675 40 --film 22 > cikti/k3s/f.log 2>&1
