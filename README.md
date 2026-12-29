# VİTRUDİO: satış sitesi ve Academy

Küçük işletmelere web sitesi hizmetinin tanıtım sitesi. Saf HTML, CSS ve JavaScript. Ana sayfa, Hizmetler ve Projeler'deki sahneler Blender'da önceden çekilmiş karelerdir (`satis.js`, `satis.css`, kaynağı `kaynak/satis3b`). Eski açılıştaki üç boyutlu vitrin (`vitrin3b.js`) önceden derlenir; kaynağı ve komutu `kaynak/` klasöründe.

## İki site, tek depo
| Site | Klasör | Cloudflare projesi | Adres |
|---|---|---|---|
| Satış sitesi | depo kökü | `vitrudio-web` | vitrudio.com |
| VİTRUDİO Academy | `academy/` | `vitrudio-academy`, kök klasörü `academy` | academy.vitrudio.com |

- İki site ayrı ayrı yayınlanır. Satış sitesi `academy/` klasörünü yayınlamaz (`.assetsignore`).
- **Hangi sayfa nerede:** İçerik Stüdyosu, deneyler, araçlar, dergi ve müze Academy'de; geri kalan her şey satış sitesinde. İçerik dosyalarında yollar adressiz yazılır (`/projects/roveta`, `/journal/onay-insanda`); öbür siteye gidenin tam adresini `kaynak/evren/kabuk.py` koyar.
- **Ortak dosyalar** (`stil.css`, `evren.css`, `evren.js`, `site.js`, `ayarlar.js`, yazı tipleri, logolar, 3B salonun kodu) kökte düzenlenir. `menu.py` Academy'ye kopyalar; `academy/` içindeki kopyayı elle değiştirmeyin.
- **Yalnızca Academy'ye özel görünüm** `academy/academy.css` içinde.
- **Academy ana sayfası (Bilgi Atlası)** `kaynak/evren/atlas.py` ile kurulur; görünüm `academy/atlas.css`, etkileşim `academy/atlas.js` (değişince `akademi.py` içindeki `ATLAS` artırılır). Bölge yazıları, tepelerin kısa adları, yayın günleri ve öne çıkan sayfa `veri/atlas.json`, okuma rotaları `veri/yollar.json` içinde. `veri/deneyler.json` içindeki `gizli` haritaya da uygulanır: bölge "Şimdilik kapalı" durur, bağlantısı olmaz.
- **Haritaya yeni içerik eklenince** `python3 kaynak/atlas/kabartma.py` (numpy ve Pillow ister, bir dakika sürer), sonra `evren/uret.py`. Yeni rehberde önce `content-studio/uret.py` çalışır, çünkü okuma süresi üretilen sayfadan sayılır. Yayın günü `veri/atlas.json` içindeki `yayin` listesine yazılır. Yalnız adlar değiştiyse `--ad` yeter. Harita çizilmeden de site çalışır; yeni sayfa listelerde görünür, tepesi haritada olmaz ve `uret.py` bunu söyler.
- **"Eğitim alın"**: üst çubuktaki çerçeveli düğme `bolumler.json` içindeki `yan` alanından, ana sayfadaki kart `<!--egitim-->` işaretinin arasında `akademi.py`'den gelir.
- **Eski adresler** `_redirects` ile 301 olarak Academy'ye gider; liste `menu.py` ile kendiliğinden yazılır. En az bir yıl kaldırmayın.
- **Yeniden üretmek:** `python3 kaynak/evren/uret.py && python3 kaynak/content-studio/uret.py && python3 kaynak/galeri3b/sayfa.py && python3 kontrol.py`
- **İleride** video ders, üyelik ve ilerleme takibi yalnızca Academy projesine (kendi `wrangler.jsonc` dosyasına) sunucu ve veritabanı eklenerek gelir; satış sitesi etkilenmez.

## Düzenleme
- Ad, WhatsApp, Instagram, e-posta, il, vergi bilgisi ve alan adı yalnızca `ayarlar.js` dosyasında. Boş alanlar sayfada kesikli kutu görünür; canlıya almadan önce hepsini doldur.
- CASE DE LUEVRA örneğini gizlemek için `ayarlar.js` içinde `luevraGoster: false`.
- Fiyatlar ve paket içerikleri `index.html` içindeki `#paketler` bölümünde. Fiyat değişince karttaki yazı, `data-fiyat`, sayfa açıklaması, açılış cümlesi ve dosyanın başındaki arama verisi birlikte değişir; `kontrol.py` farkı söyler.
- **Küçük paket kampanyası** tek yerden açılıp kapanır: `index.html` içinde `id="kucuk-paketler"` satırındaki `data-kampanya="acik"` yazısını `"kapali"` yapın. Kartlar ve WhatsApp mesajı normal fiyata döner. Kampanya fiyatı kartın `data-kampanyali` alanında ve kartın yazısında durur. Başlangıç ve bitiş tarihi aynı bölümdeki `kampanya-tarih` satırındadır; tarih geçince kampanya kendiliğinden kapanmaz.

## 2.0 sayfaları, menü ve alt bilgi
Kaynak `kaynak/evren/` klasöründe, yalnızca Python 3 ister. Üretilen HTML depoya eklenir; sitede derleme adımı yok.
- İki sitenin menüsü ve alt bilgisi tek yerde: `bolumler.json`. Düzenledikten sonra `python3 kaynak/evren/menu.py` bütün sayfaları ve site haritasını yeniler. Dosyası olmayan bölüm menüde görünmez.
- Yeni bir sayfa ortak menüyü almak için `<!--menu:bolum-->`, `<!--/menu-->`, `<!--alt-->` ve `<!--/alt-->` satırlarını koyar.
- Projeler `veri/projeler.json` içinde. Düzenledikten sonra `python3 kaynak/evren/uret.py`. `projects.html`, `projects/` ve `contact.html` elle düzenlenmez. `"gizli": true` yazılan proje sitede görünmez, bilgisi kayıtta kalır (NØVEX ve Z-Form şimdi böyle; eski adresleri `_redirects` ile /projects sayfasına gider).
- Tasarım Kataloğu (`/katalog`) `veri/katalog.json` ve `katalog.py` ile kurulur; örneklerin kendisi `ornek/katalog/` içindedir. Yeni örnek ekleme adımları `kaynak/katalog/README.md` dosyasında.
- Deneyler `veri/deneyler.json`, araçlar `veri/araclar.json`, dergi yazıları `veri/dergi.json` içinde; sayfaları `bolumler_ek.py` kurar. Dosyaların başındaki açıklama alanları anlatır. Deney yalnızca kaydı duran gerçek ölçümse yazılır, araç ve yazıda kaynak ile okunduğu gün belirtilir.
- Hizmetler sayfası `hizmetler.py` içinde; fiyat ve teslim süresini ana sayfadaki paketlerden okur.
- Konu sayfaları (`/web-sitesi-fiyatlari`, `/kafe-web-sitesi`, `/berber-web-sitesi`, `/shopier-web-sitesi`, `/dijital-buket`, `/davet-sitesi`, `/surpriz-sayfa`) `konular.py` içinde, görünümü `konu.css`. Fiyatları ana sayfadaki kartlardan okur: **fiyat değişince ya da kampanya açılıp kapanınca `uret.py` çalıştırın**; unutulursa `kontrol.py` söyler.
- `gizlilik.html` ve `kosullar.html` elle düzenlenir; yalnızca menüsü ve alt bilgisi üretilir. Siteye form, sipariş, ödeme, ölçüm ya da dışarıdan yüklenen bir parça eklenirse ikisi de yeniden okunmalı.
- Görsel kuralı ve kaynak listesi `gorsel-kaynaklari.md`.

## Yayın (Cloudflare Pages, ücretsiz)
1. Bu depoyu Cloudflare Pages'e bağla: derleme komutu yok, çıktı klasörü `/`.
2. Alan adını Cloudflare'de "Custom domains" bölümünden bağla.
3. `_headers` güvenlik başlıklarını, `404.html` bulunamayan sayfaları yönetir.

## Kontrol
`python3 kontrol.py` boş alan, kırık yerel bağlantı ve eksik görseli listeler.
