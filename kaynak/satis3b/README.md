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

Betiklerin başındaki `KL` yolu çalışma klasörüdür; `studyo.py` depodaki `.claude/skills/blender-studyo/scripts` içindedir. Yazı tipleri Google Fonts'tan (Inter, Caveat, EB Garamond; SIL OFL).

Sayfadaki davranış `satis.js`, görünüm `satis.css`. Kare değişince ilgili bölümdeki `data-surum` artırılır.

**Geri almak:** kaldırılan bölümlerin HTML'i `eski-bolumler.html` içinde; stilleri, betikleri ve görselleri silinmedi.
