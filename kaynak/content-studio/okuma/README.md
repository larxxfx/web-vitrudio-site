# Rehber yazısının içi: açık kitap (27 Aralık 2026)

- `acik_kitap.py`: Blender sahnesi (bpy 5.3.1). `genis` iki sayfa, `tek` telefon ve dik tablet, `masa` kitapsız zemin. Kapak kenarı beş renk. Yanındaki json sayfa dikdörtgenlerini verir.
- `karart.py`: masayı sayfanın bordosuna eritir, webp yazar. `yerlestir_okuma.sh DEPO KLASOR` hepsini yerine koyar.
- `okuma.js`: yazının kendisini (HTML) CSS sütunlarıyla sayfalara böler, yaprağı 10-12 şeritle kıvırarak çevirir. Metin görsel değildir; arama motoru ve ekran okuyucu aynı yazıyı okur.
- "Düz okuyun" kitabı kapatır, seçim cihazda kalır. JavaScript yoksa yazı düz akar.
- 3B raftan gelirken `sessionStorage["vitrudio-kitap-acik"] = slug` yazılırsa kapak tekrar açılmaz.
- Eski görünüme dönmek: `uret.py` içindeki `okuma` satırını ve `data-kitap` özniteliğini kaldırıp `uret.py` çalıştırın; sayfa eski düz halidir.
