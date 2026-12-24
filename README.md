# Vitrudio tanıtım sitesi

Küçük işletmelere web sitesi hizmetinin tanıtım sitesi. Saf HTML, CSS ve JavaScript. Yalnızca açılıştaki üç boyutlu vitrin (`vitrin3b.js`) önceden derlenir; kaynağı ve komutu `kaynak/` klasöründe.

## Düzenleme
- Ad, WhatsApp, Instagram, e-posta, il, vergi bilgisi ve alan adı yalnızca `ayarlar.js` dosyasında. Boş alanlar sayfada kesikli kutu görünür; canlıya almadan önce hepsini doldur.
- CASE DE LUEVRA örneğini gizlemek için `ayarlar.js` içinde `luevraGoster: false`.
- Fiyatlar ve paket içerikleri `index.html` içindeki `#paketler` bölümünde. Fiyat değişince karttaki yazı, `data-fiyat`, sayfa açıklaması, açılış cümlesi ve dosyanın başındaki arama verisi birlikte değişir; `kontrol.py` farkı söyler.

## Yayın (Cloudflare Pages, ücretsiz)
1. Bu depoyu Cloudflare Pages'e bağla: derleme komutu yok, çıktı klasörü `/`.
2. Alan adını Cloudflare'de "Custom domains" bölümünden bağla.
3. `_headers` güvenlik başlıklarını, `404.html` bulunamayan sayfaları yönetir.

## Kontrol
`python3 kontrol.py` boş alan, kırık yerel bağlantı ve eksik görseli listeler.
