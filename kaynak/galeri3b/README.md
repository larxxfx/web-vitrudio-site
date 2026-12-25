# 3B sergi salonu

> Bu bölümün sayfaları ve görselleri VİTRUDİO Academy sitesinde, `academy/` klasöründedir. Aşağıdaki yollar o klasöre göredir.

Site tarafı `/galeri3b/` klasöründedir: `galeri3b.js` (arayüz), `sahne3b.js` (Three.js dahil sahne, yalnız galeri görününce yüklenir), `doku/` (hesaplanmış ışık ve malzeme), `foto/` (eserler), `KAYNAKLAR.md` (fotoğraf lisansları).

## Fotoğraf değiştirmek
1. Fotoğrafı üç boyda WebP olarak `galeri3b/foto/` içine koyun: `ad-k.webp` (640), `ad-o.webp` (1280), `ad-b.webp` (2000, uzun kenar).
2. `eserler.json` içinde `gallery.html` listesine adı, başlığı ve açıklamayı yazın. `"butun": true` fotoğrafı kırpmadan asar. Fotoğraf sizinse `"kunye"` yazın.
3. `python3 kaynak/galeri3b/sayfa.py` listeyi sayfaya işler. Başka komut gerekmez.

`ornek/galeri.html` ve `content-studio.html` listelerini kendi içinde tutar; `sayfa.py` onlara dokunmaz.

## Müzenin salonları
`eserler.json` içindeki `{"salon": "Ad", "yazi": "..."}` satırı yeni bir salon açar, ondan sonraki en çok altı eser o salona asılır. İlk salon satırından önceki en çok altı eser ortadaki yuvarlak salondadır. Salon sayısı 6 olarak denendi. Kapılar, yazılar, yürüyüş yolları ve düz liste başlıkları kendiliğinden gelir.

Yatay, geniş ve dikey fotoğraflar kendi çerçeve ölçüsüne kendiliğinden yerleşir; salon eser sayısına göre büyür.

## Başka sayfada kullanmak
`galeri3b.css` ile `galeri3b.js` dosyalarını (module) ekleyin ve `data-g3b` işaretli bölüme listeyi koyun; örnek `ornek/galeri.html`. WebGL ya da JavaScript yoksa aynı liste düz galeri olarak görünür.

## Sahneyi değiştirmek
```
npm install three@0.170.0 esbuild
npx esbuild kaynak/galeri3b/sahne3b.js --bundle --minify --format=esm --target=safari15 --legal-comments=inline --outfile=galeri3b/sahne3b.js
npx esbuild kaynak/galeri3b/galeri3b.js --minify --format=esm --target=safari15 --outfile=galeri3b/galeri3b.js
```
Değişince `galeri3b.js` içindeki `SURUM` ve sayfalardaki `?v=` sayısını artırın.

Işık, tarayıcıda değil Blender'da (pip `bpy`) gerçek lambalardan hesaplanır: `heykel.py`, `ortu.py` (kumaş benzetimi), `isik.py` (yuvarlak salon), `isik_salon.py` (kare salon), `doku.py`, sonra `paketle.py`. Yalnız salonun biçimi ya da lambaları değişirse yeniden çalıştırın.
