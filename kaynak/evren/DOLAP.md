# Araçlar dolabı

`/toolbox` ve 17 aracın sayfası aynı dolaptır. Her çekmece bir araç; basınca çekmece çıkar, kartı yerinde açılır ve adres o aracın adresine döner. HTML'de her aracın bütün yazısı düz durur, JavaScript yoksa sayfa olarak okunur.

- **Yeni araç:** `veri/araclar.json` içine kayıt eklenir, `python3 kaynak/evren/uret.py` çalıştırılır. Dolapta 18 göz var: 17 araç ve karşılaştırma. On sekizinci araç için `kaynak/dolap/cizim.py` içindeki sütun ya da sıra sayısı artırılıp yeniden çizilir, `dolap.css` başındaki ölçüler (`--sut`, `--sat`, `--cw`, `--ch`) çıktıdaki `.json` dosyasından alınır.
- **Fiyat:** `fiyat` alanı yalnız üreticinin kendi sayfasında okunan en küçük ücretli planı yazar (`metin`, `kaynak`, `bakildi`). Okunamayan sayfa için alan boş kalır. ChatGPT ve Perplexity fiyatı bu yüzden boş.
- **Görünüm:** `academy/dolap/dolap.css` ve `dolap.js`. Değişince `dolap.py` içindeki `S` artırılır. Dolap WebGL kullanmaz: Blender çizimi, tarayıcının kendi üç boyutlu dönüşümleriyle parçalara ayrılır.
- **Çekmecenin açılışı:** Blender'da çizilmiş kareler. `kaynak/dolap/cekmece.py` çekmeceyi, rayları ve 76 fişi kurar; fişler çekmecenin ivmesiyle tek tek sallanır, biri yükselir. `hepsi.sh` üç düzenin (yatay, tablet, dikey) 59 karesini, son büyük kareyi ve her çekmece için arka fonu çizer, `paketle.py` siteye koyar: `academy/img/dolap/cekmece/{düzen}.bin` ve `{düzen}-{no}.webp`. Kamera, ölçü ve hız `dolap.js` içindeki `OL`, `konum()` ve `hedef()` ile aynıdır; birini değiştiren ötekini de değiştirir ve `SUR` numarasını artırır. Araç adı ya da sırası değişirse `cekmece.py` içindeki `ARAC` listesi güncellenip fonlar yeniden çizilir.
- **Eski çekmece açılışına dönmek:** #83 numaralı birleştirmedeki `dolap.js` ve `dolap.css`; onun kullandığı `ust.webp` ve `yan.webp` yerinde duruyor.
- **Adresler:** `?ara=`, `?kategori=`, `#asistan` (eski), `?karsilastir=claude,gemini,n8n`.
- **Eski düzene dönmek:** `bolumler_ek.py` içindeki `uret()` işlevinde `L.dolaplar()` yerine `araclar()` yazıp yeniden üretin.
