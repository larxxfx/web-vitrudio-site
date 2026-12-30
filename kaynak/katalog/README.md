# Tasarım kataloğu: kaynaklar

`/katalog` sayfası ve `/katalog/<slug>` sayfaları `kaynak/evren/katalog.py` ile kurulur, içerikleri `kaynak/evren/veri/katalog.json` dosyasındadır.
Örneklerin kendisi `ornek/katalog/<slug>/` klasöründe, elle düzenlenen üç dosyadır: `index.html`, `<slug>.css`, `<slug>.js`. Ortak alt şerit ve mesaj balonu `ornek/katalog/ortak.css` ve `ortak.js`'te.

## Sayfa nasıl kurulu

Katalog önü açık bir bina. Her örneğin Blender'da çizilmiş kendi dükkânı var; dükkân görselinin arka duvarında delik durur, örneğin karesi, videosu ya da canlı sitesi o deliğin altında oynar.

- `/katalog`: bina. Süzgece uymayan dükkân kepenk indirir. Kat düzenini `katalog.py` örnek sayısına göre kendisi hesaplar.
- `/katalog/<slug>`: dükkânın içi. Aynı sayfadan açılınca tam ekran oda olur, yana kaydırınca sıradaki dükkâna geçer. Doğrudan adresle açılınca ayrıntı sayfasıdır.
- `katalog-oda.css`: üretilen dosya, elle düzenlenmez. CSP satır içi stile izin vermediği için dükkân genişlikleri ve duvar delikleri buraya yazılır. Ölçüler `veri/katalog-oda.json` dosyasından gelir.
- Dikey ekranlarda ayrı dikey dükkân (`-odad.webp`) ve sitenin telefon görünümü (`-d.webp`, `-d.mp4`) kullanılır.
- Hareket azaltılmışsa video oynamaz, geçişler kalkar. JavaScript kapalıysa her dükkân kendi ayrıntı sayfasına bağlanır.

## Yaşayan bina

Gök, çatı, beton ve ışık ziyaretçinin kendi saatine göre değişir: sabah, gündüz, akşam, gece. Gün doğumu ve batımı tarihe göre hesaplanır, ay gerçek evresinde çizilir.

- `katalog-saat.js` sayfa çizilmeden önce çalışır, `<html>` etiketine `an-sabah`, `an-gunduz`, `an-aksam` ya da `an-gece` yazar. Renkler `katalog.css` içinde bu adlara bağlıdır.
- Yalnız o saatin çatısı iner. Öteki hâller, ziyaretçi "Gece olsun" düğmesine basınca ya da güneşi sürükleyince yüklenir.
- Denemek için adrese saat eklenir: `/katalog?saat=21`.
- Işık yalnız saati, kepenk yalnız süzgeci anlatır. İkisini karıştırmayın.
- Görseller: `oda/cati.py` (çatı ve çamaşırlar, üç hâl), `oda/gok.py` (bulut, güneş, ay, kepenk), hepsi `oda/yasa.sh` ile çizilir, `oda/yasa-yaz.py` siteye koyar.

## Yeni örnek eklemek

1. `ornek/katalog/<slug>/` klasörünü kurun. `index.html` içinde `noindex` kalsın, `body` etiketine `data-ornek` ve `data-ad` yazın, ortak dosyaları bağlayın.
2. Kart videosunu ve kareleri çekin (aşağıda). `img/katalog/` içinde şunlar olmalı: `<slug>.mp4`, `<slug>.webp`, `<slug>-k.webp`, `<slug>-p.jpg`, `<slug>-t1..t3.webp`, telefon için `<slug>-d.mp4`, `<slug>-d.webp`.
3. `oda/odalar.py` içine dükkânın işlevini yazın, yatay ve dikey çizin, `oda/yaz.py <slug>` ile siteye koyun.
4. `veri/katalog.json` içindeki `ornekler` listesine kayıt ekleyin. Yeni sektör ya da tarz gerekiyorsa üstteki iki listeye yazın.
5. `python3 kaynak/evren/uret.py && python3 kontrol.py`, sonra `bina-cek.mjs` ve `bina-yaz.py` ile ana sayfadaki bina görselini yenileyin.

Bir örnek değişince görselleri yeniden çekin ve `katalog.py` içindeki `S` sayısını artırın.

## Kaydırdıkça ilerleyen 3B hikâye

`ornek/katalog/film.js` ve `film.css` ortak motordur: kareler Blender'da çizilir, tek pakette iner, tuvalde oynar. Paket ancak o örneğe girilince yüklenir; betik yoksa, hareket azaltılmışsa ya da veri tasarrufu açıksa bölüm görselli düz sayfa kalır. Kullanımı `film.js`'in başında yazar. Kareler `film-paket.py` ile paketlenir (bir yön en çok 3,5 MB).

## Örneklerin kaynağı

`uretim/<slug>/` içinde: sayfadaki görsellerin Blender betikleri, dükkânın odası (`oda.py`), katalog çekiminin senaryosu (`sahne.mjs`) ve kaydı (`kayit.json`). `cekim.mjs`, `cekim-d.mjs`, `kare.mjs` ve `odalar.py` bu klasörü `/root/yeni/<slug>/` yolunda arar. Bina on beş dükkânı geçince dörderli katlarla yükselir; süzgeç, içinde uyan dükkân olmayan katı toplar.

`dugun` ve `tekdal` fotoğrafları Unsplash'ın CC0 döneminden, `cslr/cc0pictures` arşivinden alındı.

## Araçlar

- `cekim.mjs <slug>`: örneği duran saatle kare kare gezip 7 saniyelik sessiz videoya çevirir, `cekim-d.mjs` aynısını telefon boyunda yapar. `kare.mjs <slug>` ve `kare.py <slug>`: kart görseli, paylaşım görseli ve telefon kareleri. Site `http://localhost:8080` adresinde açık olmalı (`sun.mjs`, `_headers` kurallarını da uygular); `playwright-core`, `@sparticuz/chromium`, `ffmpeg` ve Pillow ister.
- `oda/`: dükkânların Blender (bpy 5.3, Cycles) kaynağı. `lib.py` ortak ışık, kamera ve malzeme; `odalar.py` her dükkân bir işlev; `cati.py` çatı; `ek.py` kum torbası ve tamir evi; `ev.py` Yamaç'ın masadaki maketi. Betikler `/root/oda` klasöründe çalışacak biçimde yazıldı, başka yerde baştaki yolları değiştirin. `python odalar.py <ad> 1800 48 <çıktı>` yatay, başına `DIK=1` ile dikey çizer. Hazır model ya da doku kullanılmadı.
- `yeni4.py`, `bas.py`: Tek Dal, Tak Tak Usta, Köşe Boks ve Virgül'ün ilk hâlini yazan betik.
- `maket.py`, `pikap.py`, `top.py`: Blender (bpy 5.3, Cycles) sahneleri. Yamaç'ın ev katları, Kırkbeşlik'in pikabı ve Üç Top'un topları buradan çıkar. Hazır model ya da doku kullanılmadı.
- `seramik.js`: Çark Atölye'nin kaynağı. Derlemek: `npx esbuild kaynak/katalog/seramik.js --bundle --minify --format=iife --target=es2019 --legal-comments=eof --outfile=ornek/katalog/seramik/seramik.js` (three gerekir, MIT).

`_headers` dosyasındaki `/ornek/katalog/*` kuralı, örneklerin yalnızca kendi sayfamızdaki canlı önizleme çerçevesinde açılmasına izin verir.
