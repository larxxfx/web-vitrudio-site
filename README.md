# Vitrudio tanıtım sitesi

Küçük işletmelere web sitesi hizmetinin tanıtım sitesi. Saf HTML, CSS ve JavaScript. Yalnızca açılıştaki üç boyutlu vitrin (`vitrin3b.js`) önceden derlenir; kaynağı ve komutu `kaynak/` klasöründe.

## Düzenleme
- Ad, WhatsApp, Instagram, e-posta, il, vergi bilgisi ve alan adı yalnızca `ayarlar.js` dosyasında. Boş alanlar sayfada kesikli kutu görünür; canlıya almadan önce hepsini doldur.
- CASE DE LUEVRA örneğini gizlemek için `ayarlar.js` içinde `luevraGoster: false`.
- Fiyatlar ve paket içerikleri `index.html` içindeki `#paketler` bölümünde. Fiyat değişince karttaki yazı, `data-fiyat`, sayfa açıklaması, açılış cümlesi ve dosyanın başındaki arama verisi birlikte değişir; `kontrol.py` farkı söyler.

## 2.0 sayfaları, menü ve alt bilgi
Kaynak `kaynak/evren/` klasöründe, yalnızca Python 3 ister. Üretilen HTML depoya eklenir; sitede derleme adımı yok.
- Menü ve alt bilgi tek yerde: `bolumler.json`. Düzenledikten sonra `python3 kaynak/evren/menu.py` bütün sayfaları ve site haritasını yeniler. Dosyası olmayan bölüm menüde görünmez.
- Yeni bir sayfa ortak menüyü almak için `<!--menu:bolum-->`, `<!--/menu-->`, `<!--alt-->` ve `<!--/alt-->` satırlarını koyar.
- Projeler `veri/projeler.json` içinde. Düzenledikten sonra `python3 kaynak/evren/uret.py`. `projects.html`, `projects/` ve `contact.html` elle düzenlenmez. `"gizli": true` yazılan proje sitede görünmez, bilgisi kayıtta kalır (NØVEX ve Z-Form şimdi böyle; eski adresleri `_redirects` ile /projects sayfasına gider).
- Deneyler `veri/deneyler.json`, araçlar `veri/araclar.json`, dergi yazıları `veri/dergi.json` içinde; sayfaları `bolumler_ek.py` kurar. Dosyaların başındaki açıklama alanları anlatır. Deney yalnızca kaydı duran gerçek ölçümse yazılır, araç ve yazıda kaynak ile okunduğu gün belirtilir.
- Ana sayfadaki bölüm listesi `<!--bolumler-->` işaretinin arasında, menüyle birlikte yenilenir.
- Görsel kuralı ve kaynak listesi `gorsel-kaynaklari.md`.

## Yayın (Cloudflare Pages, ücretsiz)
1. Bu depoyu Cloudflare Pages'e bağla: derleme komutu yok, çıktı klasörü `/`.
2. Alan adını Cloudflare'de "Custom domains" bölümünden bağla.
3. `_headers` güvenlik başlıklarını, `404.html` bulunamayan sayfaları yönetir.

## Kontrol
`python3 kontrol.py` boş alan, kırık yerel bağlantı ve eksik görseli listeler.

## Satış sistemi
Başvuru formu, CRM paneli ve berber sayfası: `sunucu/README.md`.
