# Tasarım kataloğu: kaynaklar

`/katalog` sayfası ve `/katalog/<slug>` sayfaları `kaynak/evren/katalog.py` ile kurulur, içerikleri `kaynak/evren/veri/katalog.json` dosyasındadır.
Örneklerin kendisi `ornek/katalog/<slug>/` klasöründe, elle düzenlenen üç dosyadır: `index.html`, `<slug>.css`, `<slug>.js`. Ortak alt şerit ve mesaj balonu `ornek/katalog/ortak.css` ve `ortak.js`'te.

## Yeni örnek eklemek

1. `ornek/katalog/<slug>/` klasörünü kurun. `index.html` içinde `noindex` kalsın, `body` etiketine `data-ornek` ve `data-ad` yazın, ortak dosyaları bağlayın.
2. Kart videosunu ve kareleri çekin (aşağıda). `img/katalog/` içinde şunlar olmalı: `<slug>.mp4`, `<slug>.webp`, `<slug>-k.webp`, `<slug>-p.jpg`, `<slug>-t1..t3.webp`.
3. `veri/katalog.json` içindeki `ornekler` listesine kayıt ekleyin. Yeni sektör ya da tarz gerekiyorsa üstteki iki listeye yazın.
4. `python3 kaynak/evren/uret.py && python3 kontrol.py`

Bir örnek değişince görselleri yeniden çekin ve `katalog.py` içindeki `S` sayısını artırın.

## Araçlar

- `cekim.mjs <slug>`: örneği duran saatle kare kare gezip 7 saniyelik sessiz videoya çevirir. `kare.mjs <slug>` ve `kare.py <slug>`: kart görseli, paylaşım görseli ve telefon kareleri. Site `http://localhost:8080` adresinde açık olmalı; `playwright-core`, `@sparticuz/chromium`, `ffmpeg` ve Pillow ister.
- `maket.py`, `pikap.py`, `top.py`: Blender (bpy 5.3, Cycles) sahneleri. Yamaç'ın ev katları, Kırkbeşlik'in pikabı ve Üç Top'un topları buradan çıkar. Hazır model ya da doku kullanılmadı.
- `seramik.js`: Çark Atölye'nin kaynağı. Derlemek: `npx esbuild kaynak/katalog/seramik.js --bundle --minify --format=iife --target=es2019 --legal-comments=eof --outfile=ornek/katalog/seramik/seramik.js` (three gerekir, MIT).

`_headers` dosyasındaki `/ornek/katalog/*` kuralı, örneklerin yalnızca kendi sayfamızdaki canlı önizleme çerçevesinde açılmasına izin verir.
