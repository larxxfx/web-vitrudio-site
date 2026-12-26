# Content Studio

> Bu bölümün sayfaları ve görselleri VİTRUDİO Academy sitesinde, `academy/` klasöründedir. Aşağıdaki yollar o klasöre göredir.

Adres: `/content-studio`. Bütün içerik tek dosyada durur: **`icerik.json`**. Sayfalar bu dosyadan üretilir, elle değiştirilmez.

```
python3 kaynak/content-studio/uret.py            # sayfaları ve site haritasını yazar
python3 kaynak/content-studio/uret.py --kontrol  # güncel mi, bağlantı ve görseller yerinde mi
```

Yalnız Python gerekir, paket kurulmaz. Bu klasör yayınlanmaz (`.assetsignore`).

## Yeni içerik eklemek
1. `icerik.json` içindeki `icerikler` listesine bir kayıt ekleyin; en kolayı bir öncekini kopyalamak. Sıra, sayfadaki sıradır.
2. Kapak görselini iki boyda `img/cs/` içine koyun: `ad.webp` (1200x960) ve `ad-k.webp` (720x576). `gorsel` alanına yalnız `ad` yazılır. Kategori görselleri diktir: 1080x1350 ve 540x675.
3. Paylaşım önizlemesi: `img/cs/og-<slug>.jpg` (1200x630).
4. `uret.py`, sonra `uret.py --kontrol`.

| Alan | Ne |
|---|---|
| `slug` | Adres: `/content-studio/<slug>`. Yayından sonra değiştirmeyin. |
| `kategori` | `ai-knowledge`, `before-after`, `ai-workflow`, `digital-future`, `project-showcase` |
| `durum` | `DRAFT`, `IN_PROGRESS`, `IN_REVIEW`, `APPROVED`, `SCHEDULED`, `PUBLISHED`, `REJECTED`, `ARCHIVED`. Instagram paylaşımının gerçek durumu. |
| `tarih` | Gerçek yayın günü, `2027-01-04` gibi. Boşsa kartta serinin yayın günü yazar. |
| `instagram` | Gönderinin adresi. **Boş olduğu sürece kart DEMO görünür** ve düğme profile gider. |
| `sayfalar` | Paylaşımın kapaktan sonraki sayfaları: `b` başlık, `m` metin ya da `l` liste. |
| `govde` | Yazı: `h` ara başlık, `p` paragraf, `ul`/`ol` liste, `not` alıntı, `tablo`, `kod` istem örneği, `karsilastir` önce/sonra sürgüsü. `**kalın**` yazılabilir. |
| `medya` | Yazının görsel ve videoları. |

Gönderi yayınlanınca: `durum` → `PUBLISHED`, `tarih` ve `instagram` doldurulur, `uret.py` çalıştırılır. DEMO işareti kendiliğinden kalkar.

Ana sayfadaki 3B sergi `galeri3b/` modülünü kullanır; eserleri `uret.py` seri fotoğraflarından ve yazı kapaklarından kendisi dizer.

Haftalık plan `takvim` listesindedir. `content-studio/studio.css` ya da `studio.js` değişince `icerik.json` başındaki `surum` sayısını artırın.

## Görsel kuralı
Kapaklarda yalnız gerçek fotoğraf ve kendi projelerimizin gerçek ekranları kullanılır. Yapay zekâyla üretilmiş görsel, cihaz maketi, fotoğraf üstüne parıltı, bulanıklık ya da karartma yok; fotoğraflar yalnız kırpılır ve küçültülür. Başlık fotoğrafın üstüne değil altındaki düz alana yazılır. Aynı fotoğraf iki yazıda kullanılmaz.

## Görseller ve lisans
Fotoğraflar Unsplash'in Creative Commons Zero (CC0) döneminden: ticari kullanım serbest, izin ve isim şartı yok. Kaynak: `github.com/cslr/cc0pictures`, lisans metni oradaki `unplash.com/LICENSE.txt`.

| Görsel | Nerede | Unsplash dosyası | Lisans |
|---|---|---|---|
| `bilgi` | AI Knowledge | photo-1457369804613-52c61a468e7d | CC0 |
| `donusum` | Before / After | photo-1477414348463-c0eb7f1359b6 | CC0 |
| `akis` | AI Workflow | photo-1477579266593-ccd7841e4f02 | CC0 |
| `gelecek` | Digital Future | photo-1453282716202-de94e528067c | CC0 |
| `piyano` | Yapay zekâ tek başına yetmez | photo-1460626399219-57a00a2361cb | CC0 |
| `roket` | Fikirden yayına beş adım | photo-1457365050282-c53d772ef8b2 | CC0 |
| `masa` | Hangi iş için hangi yapay zekâ aracı? | photo-1452421822248-d4c2b47f0c81 | CC0 |
| `sutunlar` | Yapay zekâ hangi işleri değiştiriyor? | photo-1460643724600-11954f4f63dd | CC0 |
| `dolmakalem` | İyi bir istem nasıl yazılır? | photo-1473186505569-9c61870c11f9 | CC0 |
| `celik` | Yapay zekâyla kod yazarken altı basamak | photo-1469614369149-4f0c1468c331 | CC0 |
| `kutuphane` | Sitenizi artık yapay zekâ da okuyor | photo-1470764074407-a4e9f30ed26f | CC0 |
| `demo-once`, `demo-sonra`, `bolunmus-kafe` | Kurgusal "Köşe Kahve" için hazırladığımız iki sayfa (`ornek-sayfa/`); kahve fotoğrafı photo-1442512595331-e89e73853f31 | | VİTRUDİO, fotoğraf CC0 |

| Görsel | Kaynak | Lisans |
|---|---|---|
| `proje`, `luevra`, `karolivia`, `roveta` | Kendi projelerimizin ekran görüntüleri (`img/v2`, `img/v3`) | VİTRUDİO |
| `site-once`, `site-sonra`, `bolunmus-site` | vitrudio.com'un ilk sürümü (commit 9a4e649) ve 24 Aralık 2026 hali (commit 1bd1b0c) | VİTRUDİO |
| `acilis*`, `isik-*` | Yalnız sayfanın açılışı. Bu proje için Blender 5.3 (Cycles) ile elle kurulan 3B sahne; kodu `sahne/` içinde, hazır model ya da doku yok. | VİTRUDİO |
| Yazı tipi | Instrument Serif, Google Fonts | SIL Open Font License |

Başka şirketlerin logosu kullanılmaz, araç adları yalnız yazıyla geçer.

Açılış sahnesini yeniden çizmek: `pip install bpy==5.3.1 pillow numpy`, sonra `sahne/` içinde `mkdir r`, `python3 kumas.py perde 3`, `python3 kumas.py yer 5`, `python3 hero.py --w 1920 --h 1280 --s 90 --isik sol,orta,sag,arka --o acilis`. Tarayıcı dört ayrı ışığın görüntüsünü toplayarak ışığı gezdirir.
