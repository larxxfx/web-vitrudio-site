# Satış sistemi

Başvuru formu, CRM paneli ve çerezsiz sayaç. Aynı Cloudflare Worker içinde çalışır; yalnızca `/api/*` ve `/panel*` sunucudan geçer, sitenin geri kalanı eskisi gibi dosyadır. Paket kurulumu ve derleme adımı yok.

| Yer | İş |
|---|---|
| `sunucu/index.js` | Yönlendirme, oturum kapısı, her sabah 09.00 işi |
| `sunucu/sema.js` | Veritabanı şeması. İlk istekte kendisi kurulur; değişiklik sona yeni sürüm eklenerek yapılır |
| `sunucu/basvuru.js` | Form kaydı: doğrulama, spam ve hız sınırı |
| `sunucu/giris.js` | Geçiş anahtarı (WebAuthn), davet, oturum |
| `sunucu/panel.js` | CRM API'si |
| `sunucu/sayac.js`, `bildirim.js` | Toplam sayaç, telefona bildirim |
| `panel/` | Panel ekranları. `veri.js` aşama, hizmet, eksik, puan ve mesaj metinlerinin tek kaynağı |
| `planla.js`, `satis.css`, `kaynak/evren/satis.py` | /contact ve /berber-kuafor |

## Canlıya alma
Sıra önemli: veritabanı ve anahtar olmadan ayar değişirse yayın başarısız olur, eski site canlıda kalır.
1. Cloudflare panelinde **D1 SQL Database > Create Database**. Ad `vitrudio-satis`, **Data location > Specify jurisdiction > eu**. Bölge sonradan değişmez.
2. Çıkan Database ID, `wrangler.satis.jsonc` içindeki `KURULUNCA_YAZILACAK` yerine yazılır; dosya kökteki `wrangler.jsonc` yerine geçer. Gizli bilgi değildir.
3. PR birleşir, Cloudflare yayına alır.
4. `vitrudio-web` Worker'ında **Settings > Variables and Secrets** içine **Secret** türünde `KURULUM_ANAHTARI` eklenir: en az 20 karakter, rastgele.
5. `vitrudio.com/panel/giris#kurulum` açılır, ad ve anahtar yazılır. İlk yönetici kurulunca bu yol kendiliğinden kapanır; anahtar Cloudflare'den silinir.

**Geri dönüş:** `wrangler.jsonc` eski hâline alınır. Site yalnızca dosya sunar, veritabanı ve kayıtlar durur, form WhatsApp'a yönlendirir.

**Bütün cihazlar kaybolursa:** D1 konsolunda `DELETE FROM anahtarlar;` çalıştırılır, 4. ve 5. adım yinelenir. Müşteri kayıtları etkilenmez.

**Yedek:** D1'in "Time Travel" özelliği yakın geçmişe döner. Ayrıca ayda bir CSV indirin.

## Kurallar
- Müşteri verisi, davet bağlantısı ve anahtar depoya girmez. `.dev.vars` ve `.wrangler/` dışarıda tutulur.
- `panel/veri.js` içindeki id'ler veritabanında durur; yalnızca yazıları değiştirin. Hizmet, bütçe ya da zaman değişince `python3 kaynak/evren/uret.py`, sonra `python3 kontrol.py`.
- Gizlilik metni değişince `basvuru.js` içindeki `METIN_SURUMU` artar; her başvuru hangi metinle alındığını saklar.
- Panel hiçbir mesajı kendisi göndermez. Onaylanmamış taslak "gönderildi" yapılamaz, bunu sunucu da engeller.

## Deneme
Yerelde, sahte verilerle. Site deposunun dışında bir klasöre `wrangler@4` ve `playwright-core` kurun.
```
wrangler dev -c wrangler.satis.jsonc --port 8787 --persist-to /tmp/d1 --var ALAN:localhost --var KURULUM_ANAHTARI:deneme-kurulum-anahtari-123456
CHROMIUM=/tarayici/yolu EKRAN=/tmp/ekran node deneme.mjs
```
Her denemeden önce `/tmp/d1` boş olmalı.

## OFICE bağlantısı (ileride)
Bugün bağlantı yok, bilerek kurulmadı. `notlar`, `teklifler` ve `taslaklar` tablolarında `hazirlayan` alanı `insan` ya da `ajan` olabilir. Bağlanırken yapılacak: OFICE için ayrı, yalnızca aday okuyan ve taslak bırakan bir anahtar; ajanın bıraktığı her şey `taslak` durumunda doğar, onay ve gönderim insanda kalır. Silme, dışa aktarma ve aşama kapatma ajana açılmaz.
