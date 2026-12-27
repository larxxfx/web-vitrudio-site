# Academy ana sayfası: çalışma masası ve kitaplık

Görseller Blender'da kuruldu (pip `bpy`, Cycles). Yazılar görselin içinde değildir: kitap sırtlarındaki ve çekmecelerdeki adlar sayfanın gerçek bağlantılarıdır, `kaynak/evren/atlas.py` içindeki `masa()` ve `raf()` yazar. Yeni yazı ya da rehber eklenince ciltler kendiliğinden değişir (en yeni beş yazı, altı rehber).

- `oda.py` malzemeler ve kitap; `raf.py`, `masa.py`, `kapak.py` sahneler. Örnek: `python raf.py raf.png 2840 72`, `python masa.py masa.png genis 2240 48`, `python masa.py dar.png dar 940 48`, `python kapak.py KLASOR 620 40`
- `dunya.py` yerkürenin haritasını çizer (Natural Earth, kamu malı, npm `world-atlas`); `gravur.png` kendi kampüs görselimizden yapıldı.
- `uret_oda.py` görselleri webp yapar ve ciltlerin yerini `academy/oda/oda-yer.css` içine yazar.

Eski düzene dönmek için: `atlas.py` içinde `govde()`deki `masa(L)` yerine `one(L)`, `raf(...)` yerine `arsiv(...)` yazın ve `python3 kaynak/evren/uret.py` çalıştırın. Eski işlevler ve görseller duruyor.
