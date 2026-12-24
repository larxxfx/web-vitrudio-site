# Üç boyutlu vitrinin kaynağı

`vitrin3b.js` açılıştaki dizüstü ve telefonu çizer. Three.js (MIT, ücretsiz) kullanır ve kök dizindeki tek dosyaya derlenir; site dışarıdan dosya çekmez. Bu klasör yayınlanmaz (`.assetsignore`).

```
npm install three@0.170.0 esbuild
npx esbuild kaynak/vitrin3b.js --bundle --minify --format=esm --target=safari15 --legal-comments=inline --outfile=vitrin3b.js
```

`node_modules` depoya eklenmez. Derledikten sonra `index.html` ve `site.js` içindeki `?v=` sayısını artırın.

## Yeni iş eklemek
- `img/v3/ad-pc.webp` 1536x1024, `img/v3/ad-tel.webp` 640x1310 (üstte 74 px durum çubuğu payı)
- `img/v3/yedek-ad.webp` 1600x800, saydam zemin: aynı sahnenin durgun resmi. JavaScript ya da WebGL yoksa ve az hareket ayarında bu görünür.
- `index.html` içindeki `.noktalar` listesine düğme, `#isler` içine sekme ve panel.

`kadife.webp` ve paket görselleri bu proje için hesaplanıp çizildi; hazır görsel ya da lisans gerektiren öğe yoktur. Paket görsellerindeki kafe ve seramik sayfaları temsilidir.
