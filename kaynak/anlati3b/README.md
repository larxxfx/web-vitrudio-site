# Bir mesajdan vitrine: ana sayfanın kaydırmalı anlatısı
29 Aralık 2026. Blender 5.3 (bpy, Cycles, işlemci) ile çekildi. Dışarıdan model, doku ya da fotoğraf yok: masa, telefon, zeytin ve yapraklar kendi çizimimiz; ekrandaki site `img/v3/karolivia-pc.webp` içindeki gerçek KAROLIVIA görüntüsünün parçaları. Telefondaki yazışmalar örnektir, sayfada da böyle yazar. Yazı tipleri depodaki EB Garamond ve Inter (SIL OFL).

Altı durak: mesaj (0), plan (1), yerine oturan sayfa (2), gece vitrini (3), sipariş (4), sabah (5).

| Dosya | Ne yapar |
|---|---|
| `doku.py <depo> <çıktı>` | ekran görüntüsünü parçalara ayırır, planı bordo mürekkeple çizer (her noktanın çizilme anıyla), telefon ekranlarını hazırlar |
| `sahne.py <depo> <doku> <çıktı> <genis\|dik> <en> <örnek> <T listesi>` | sahneyi kurar, istenen anları çeker. Var olan kareyi atlar, yarım kalan çekim aynı komutla sürer. `--sira 0/4` işi böler, `--acik` planın altındaki bitmiş sayfayı çeker |
| `T-genis.json`, `T-dik.json` | çekilen anlar; hareketli yerlerde sık, duraklarda seyrek |
| `paketle.py <kareler> <T klasörü> <depo>` | kareleri `img/anlati` içine paketler |

Çekim (4 çekirdekte yaklaşık bir buçuk saat):
```
python3 -m pip install bpy pillow numpy opencv-python-headless fonttools brotli   # ayrıca sistemde Inter: apt install fonts-inter
D=/tmp/anlati; R=$PWD; mkdir -p $D/k; cp kaynak/anlati3b/T-*.json $D
python3 kaynak/anlati3b/doku.py $R $D/d
python3 kaynak/anlati3b/sahne.py $R $D/d $D/k/genis genis 1350 16 $D/T-genis.json
python3 kaynak/anlati3b/sahne.py $R $D/d $D/k/dik dik 720 16 $D/T-dik.json
python3 kaynak/anlati3b/sahne.py $R $D/d $D/k/durak-genis genis 2160 28 0,1,2,3,4,5
python3 kaynak/anlati3b/sahne.py $R $D/d $D/k/durak-dik dik 1080 32 0,1,2,3,4,5
python3 kaynak/anlati3b/sahne.py $R $D/d $D/k/acik genis 1500 20 1 --acik
python3 kaynak/anlati3b/sahne.py $R $D/d $D/k/acik-dik dik 900 20 1 --acik
python3 kaynak/anlati3b/paketle.py $D/k $D $R
```
Sonra `index.html` içindeki `data-surum` artırılır. Tek bir anı görmek için küçük ve az örnekli çekin: `... genis 600 10 3`.

Sayfadaki davranış `anlati.js`, görünüm `anlati.css`. Geniş kare 3:2'dir: iPad yatayda kırpılmaz, bilgisayarda alttan üstten kırpılır. Yazı sağ üçte birde durur, sahnede o alan boş bırakılır. Betik yoksa, hareket azaltılmışsa ya da veri tasarrufu açıksa altı görselli düz sayfa görünür ve paket inmez.
