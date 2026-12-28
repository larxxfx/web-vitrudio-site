# Satış sitesinin 3B sahneleri
27 Aralık 2026. Blender 5.3 (bpy, Cycles, işlemci) ile çekildi; dışarıdan model, doku ya da fotoğraf kullanılmadı; berber karesindeki ceviz, kendi formülümüzle Material Maker'da üretildi (`YUZ=ceviz`). İki istisna, ikisi de yalnız ışık ve yansıma içindir, arka plan olarak görünmez: `vitrin.py` Blender'la gelen `city.exr`, `dogal.py` ise `lobby.exr` kullanır (Poly Haven, CC0; `@pmndrs/assets` 1.7.0 paketinden). Cihazlar kendi çizimimizdir, gerçek bir ürünün kopyası değildir. Ekranlardaki siteler `img/v3` içindeki gerçek ekran görüntüleridir.

| Dosya | Ne çeker | Nereye |
|---|---|---|
| `cihaz.py`, `malz.py`, `kam.py` | ortak: dizüstü, telefon, mermer, ahşap, pirinç, kamera | |
| `arka.py` | bulanık dükkân fonu | öbür sahneler kullanır |
| `acilis.py` | açılış: döner tablada cihazlar, 19 kare | `img/sahne` |
| `vitrin.py` | ana sayfadaki vitrinler: her proje için tek dükkân, tam karşıdan (geniş ve dikey kare) | `img/vitrin2` |
| `pasaj.py` | eski proje sokağı, sayfada kullanılmıyor (yedek) | `img/sokak` |
| `kitap.py` | açık kitaptan yükselen Academy kampüsü (kampüs sahnesi: `kaynak/kampus3b`) | `img/kitap` |
| `dogal.py` | gün ışığı stüdyosu: taş, kâğıt, deri, çelik, zeytin dalı, güneş ve pencere gölgesi | `hizmet2.py` kullanır |
| `hizmet2.py` | Hizmetler'deki dört fotoğraf ve not defteri, İletişim'deki mektup | `img/h2`, `img/iletisim` |
| `tezgah.py` | proje sayfasının cihazları (`img/proje`); eski Hizmetler sahneleri yedek (`img/hizmet`) | `img/proje` |
| `ekranlar.py` | çekimden sonra ekran görüntüsünü yerine keskin oturtur | |
| `bindir.py`, `renk.py`, `paketle.py` | ekran görüntüsünü köşelere oturtma, gövde bordosu, webp'ye çevirme | |

| `not2.py` | Hizmetler'in son bölümü: keten örtüde açık defter, dolma kalem, Türk kahvesi (geniş 3840 ve telefon karesi) | `img/h2/not2-*` |
| `gercek.py`, `hizmet3.py` | gerçekçi parçalar; İletişim'in mektubu, Hizmetler'in dört fotoğrafı, Projeler'in altı masası (`p-<ad>`) | `img/iletisim/mektup2*`, `img/h2/*2*`, `img/proje/*2*` |
| `vitrin3.py` | ana sayfadaki dükkân vitrinleri, üçüncü tur | `img/vitrin2/*-3*` |
| `sira.sh`, `hzpaket.py` | çekim sırası ve paketleme | |
| `doku2.py`, `ortu.py`, `ahsap.py` | iplik iplik keten, mürekkepli el yazısı, kahve köpüğü; kumaş hesabı; yıllık halkalı ahşap | dokular |
| `paket.py` | küçültme, film tanesi, webp | |

Önceki tur görsellerinin hepsi eski adlarıyla duruyor (`mektup.webp`, `sise.webp`, `kutu.webp`, `berber.webp`, `muhur.webp` ...); geri almak için `kaynak/evren` içindeki adların sonundaki 2 silinir ve `uret.py` çalıştırılır. Eski not defteri görselleri `img/h2/not-*.webp` olarak duruyor; geri almak için `kaynak/evren/hizmetler.py` içindeki `not2` adları `not` yapılır ve `uret.py` çalıştırılır.

Betiklerin başındaki `KL` yolu çalışma klasörüdür; `studyo.py` depodaki `.claude/skills/blender-studyo/scripts` içindedir. Yazı tipleri Google Fonts'tan (Inter, Caveat, EB Garamond; SIL OFL).

Sayfadaki davranış `satis.js`, görünüm `satis.css`. Kare değişince ilgili bölümdeki `data-surum` artırılır.

**Geri almak:** kaldırılan bölümlerin HTML'i `eski-bolumler.html` içinde; stilleri, betikleri ve görselleri silinmedi.

## Dükkân vitrinleri, üçüncü tur (28 Aralık)
`vitrin3.py` → `img/vitrin2/<ad>-3*.webp`. Önceki kareler (`<ad>.webp`, `-o`, `-d`) klasörde duruyor.
Geri dönmek için index.html'deki `<ad>-3` adlarını `<ad>` yapın.

## Eğitim alın kitabı, üçüncü tur (28 Aralık)
`kitap3.py` çeker, `kpaket.py` küçültüp `img/kitap3` içine koyar (kapağın kırmızısını bordoya, ahşabı doğal cevize çeker). Eski kareler `img/kitap` içinde duruyor.
Geri dönmek için kaynak/evren/akademi.py ve satis.js'deki `kitap3` yolunu `kitap` yapın, satis.js sürüm numarasını artırın, sonra `python3 kaynak/evren/uret.py` çalıştırın.
