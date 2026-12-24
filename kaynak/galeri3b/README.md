# 3B sergi salonu

Site tarafı `/galeri3b/` klasöründedir: `galeri3b.js` (arayüz, 5 KB), `sahne3b.js` (Three.js dahil sahne, yalnız galeri görününce yüklenir), `doku/` (hesaplanmış ışık ve malzeme), `foto/` (eserler), `KAYNAKLAR.md` (fotoğraf lisansları).

## Fotoğraf değiştirmek
1. Fotoğrafı üç boyda WebP olarak `galeri3b/foto/` içine koyun: `ad-k.webp` (640), `ad-o.webp` (1280), `ad-b.webp` (2000, uzun kenar).
2. `eserler.json` içinde ilgili sayfanın listesine adı, başlığı ve açıklamayı yazın. `"butun": true` fotoğrafı kırpmadan asar. Fotoğraf sizinse `"kunye"` yazın.
3. `python3 kaynak/galeri3b/sayfa.py` listeleri sayfalara işler. Başka komut gerekmez.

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

Işık, tarayıcıda değil Blender'da (pip `bpy`) gerçek lambalardan hesaplanır: `heykel.py`, `ortu.py` (kumaş benzetimi), `isik.py`, `doku.py`, sonra `paketle.py`. Yalnız salonun biçimi ya da lambaları değişirse yeniden çalıştırın.
