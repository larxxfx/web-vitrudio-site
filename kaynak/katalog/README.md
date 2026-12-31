# Tasarım kataloğu: kaynaklar

`/katalog` sayfası ve `/katalog/<slug>` sayfaları `kaynak/evren/katalog.py` ile kurulur, içerikleri `kaynak/evren/veri/katalog.json` dosyasındadır.
Örneklerin kendisi `ornek/katalog/<slug>/` klasöründe, elle düzenlenen üç dosyadır: `index.html`, `<slug>.css`, `<slug>.js`. Ortak alt şerit ve mesaj balonu `ornek/katalog/ortak.css` ve `ortak.js`'te.

## Sayfa nasıl kurulu

Katalog, keten masada açık duran bordo ciltli bir kitap.

- Masa ve kitap tek bir Blender çizimi (`kitap/masa.py`, tepeden bakış). Sayfalar boş çizilir; üstlerindeki yazı gerçek yazı, siteler gerçek görüntü ve videodur. Işık ve yaprak gölgesi `kitap-golge.webp` ile onların üstüne düşer. `kitap/paket.py` bütün dosyaları üretir.
- Açık sayfa 16:10 oranında, yani örneğin bilgisayar görüntüsüyle aynı. Telefonda yalnız sağ sayfa görünür (4:5) ve `<slug>-d` dosyalarının üst kısmı basılır.
- Sayfa çevirme `katalog.js` içinde, kütüphanesiz WebGL2: yaprak kıvrılır, ön ve arka yüzüne iki sayfa basılır, altına gölge düşer. Parmakla sürüklenir, düğmeyle ya da ok tuşuyla da çevrilir. WebGL yoksa sayfalar yumuşakça değişir, hareket azaltılmışsa hemen değişir ve video oynamaz.
- İçindekiler sayfası `katalog.json` sırasından kurulur. Süzgeç uymayan satırları soldurur, kitap yalnız uyanları çevirir. JavaScript kapalıysa her satır örneğin ayrıntı sayfasına gider.
- İçindekiler 26 örneğe kadar iki sayfaya sığar; fazlasında `.kp-y li a` yüksekliği küçültülmeli ya da ikinci bir yaprak eklenmeli.

## Yeni örnek eklemek

1. `ornek/katalog/<slug>/` klasörünü kurun. `index.html` içinde `noindex` kalsın, `body` etiketine `data-ornek` ve `data-ad` yazın, ortak dosyaları bağlayın.
2. Kart videosunu ve kareleri çekin (aşağıda). `img/katalog/` içinde şunlar olmalı: `<slug>.mp4`, `<slug>.webp`, `<slug>-k.webp`, `<slug>-p.jpg`, `<slug>-t1..t3.webp`, telefon için `<slug>-d.mp4`, `<slug>-d.webp`.
3. `veri/katalog.json` içindeki `ornekler` listesine kayıt ekleyin. Yeni sektör ya da tarz gerekiyorsa üstteki iki listeye yazın.
4. `python3 kaynak/evren/uret.py && python3 kontrol.py`. Ana sayfadaki örnek sayısı `index.html` içinde elle yazılır.

Bir örnek değişince görselleri yeniden çekin ve `katalog.py` içindeki `S` sayısını artırın.

## Kaydırdıkça ilerleyen 3B hikâye

`ornek/katalog/film.js` ve `film.css` ortak motordur: kareler Blender'da çizilir, tek pakette iner, tuvalde oynar. Paket ancak o örneğe girilince yüklenir; betik yoksa, hareket azaltılmışsa ya da veri tasarrufu açıksa bölüm görselli düz sayfa kalır. Kullanımı `film.js`'in başında yazar. Kareler `film-paket.py` ile paketlenir (bir yön en çok 3,5 MB).

## Örneklerin kaynağı

`uretim/<slug>/` içinde: sayfadaki görsellerin Blender betikleri, katalog çekiminin senaryosu (`sahne.mjs`) ve kaydı (`kayit.json`). `cekim.mjs`, `cekim-d.mjs` ve `kare.mjs` bu klasörü `/root/yeni/<slug>/` yolunda arar.

`dugun` ve `tekdal` fotoğrafları Unsplash'ın CC0 döneminden, `cslr/cc0pictures` arşivinden alındı.

## Araçlar

- `cekim.mjs <slug>`: örneği duran saatle kare kare gezip 7 saniyelik sessiz videoya çevirir, `cekim-d.mjs` aynısını telefon boyunda yapar. `kare.mjs <slug>` ve `kare.py <slug>`: kart görseli, paylaşım görseli ve telefon kareleri. Site `http://localhost:8080` adresinde açık olmalı (`sun.mjs`, `_headers` kurallarını da uygular); `playwright-core`, `@sparticuz/chromium`, `ffmpeg` ve Pillow ister.
- `yeni4.py`, `bas.py`: Tek Dal, Tak Tak Usta, Köşe Boks ve Virgül'ün ilk hâlini yazan betik.
- `maket.py`, `pikap.py`, `top.py`: Blender (bpy 5.3, Cycles) sahneleri. Yamaç'ın ev katları, Kırkbeşlik'in pikabı ve Üç Top'un topları buradan çıkar. Hazır model ya da doku kullanılmadı.
- `seramik.js`: Çark Atölye'nin kaynağı. Derlemek: `npx esbuild kaynak/katalog/seramik.js --bundle --minify --format=iife --target=es2019 --legal-comments=eof --outfile=ornek/katalog/seramik/seramik.js` (three gerekir, MIT).

`_headers` dosyasındaki `/ornek/katalog/*` kuralı, örneklerin yalnızca kendi sayfamızdaki canlı önizleme çerçevesinde açılmasına izin verir.
