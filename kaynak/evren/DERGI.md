# VİTRUDİO Dergi (kâğıt dergi)

`/journal` ve altı yazının sayfası aynı dergidir. HTML'de yazı düz ve eksiksiz durur; `academy/dergi/dergi.js` onu sayfalara böler, çevirir ve adres çubuğunu okunan yazıya göre değiştirir. JavaScript yoksa, yazdırırken ya da `?duz` ile düz yazı görünür.

- **Yeni yazı:** `veri/dergi.json` içine kayıt eklenir. Dizgisi (`veri/dergi-sayi.json`) yazılmazsa düz açılışla kendiliğinden dizilir. Fotoğraflı açılış için `academy/img/dergi/AD-acilis.webp` (2200×1375, tek sayfalık açılışta 1300×1625), `AD-acilis-k.webp`, `AD-dik.webp` (900×1667, telefon), `AD-detay.webp` ve `AD-detay-k.webp` (4:5) gerekir.
- **Üretmek:** `python3 kaynak/evren/uret.py`. `dergi.css` ya da `dergi.js` değişince `dergi.py` içindeki `S` artırılır.
- **Kapak:** 3B kampüsün Blender sahnesinden çekildi; başlığın önüne geçen kubbe ayrı katmandır (`kapak-on`, `kapak-dik-on`). Fotoğraflar `gorsel-kaynaklari.md` içindeki CC0 asıllarından kırpıldı.
- **Eski düzene dönmek:** `bolumler_ek.py` içindeki `uret()` işlevinde `D.dergi()` yerine `dergi()` yazıp yeniden üretin; eski görseller `academy/img/evren/dergi-*` olarak duruyor.
- `deneme.py`: sayfaları alt klasörde açılabilen bir deneme kopyasına çevirir; yayına girmez.
