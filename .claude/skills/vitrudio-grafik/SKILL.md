---
name: vitrudio-grafik
description: Grafik tasarım işleri; Instagram gönderisi ve hikâyesi, afiş, el ilanı, kartvizit, menü, fiyat listesi, davetiye, kapak ve kampanya görseli tasarlar, tam ölçüde PNG ya da baskı PDF'i verir. Kullanıcı "görsel", "afiş", "post", "kapak", "broşür", "kartvizit" ya da "grafik" dediğinde kullan. Web sayfası için vitrudio-tasarim, logo için logo-design.
license: Proje içi, VİTRUDİO
---

# VİTRUDİO grafik

Bir grafik tek bakışlık iştir. Tek fikir, tek odak, az kelime. HTML ve SVG ile tam ölçüde çizilir, görüntüye çevrilir ve bakılır.

Marka zevki ve değişmez kurallar `../vitrudio-tasarim/SKILL.md` içinde; önce oradaki "VİTRUDİO kuralları" okunur. Ölçüler `olculer.md`, Türkçe dizgi `turkce-yazi.md`.

## Akış

1. **Üç satır yaz.** Kim, nerede, kaç saniye bakacak? Baktıktan sonra ne yapacak? Akılda kalacak tek şey ne?
2. **Beş fikir, bir seçim.** Her fikir tek cümle ve gözle görülen bir şey olsun: iki biçimin kesişimi, bir harfin nesneye dönmesi, ölçek oyunu, boşlukta saklı biçim. "Şık bir düzen" fikir değildir. En kolay çizileni değil, en çabuk anlaşılanı seç.
3. **Araçları kıs.** Bir yazı ailesi, en çok iki. İki ya da üç düz renk. Bir büyük biçim ya da bir gerçek fotoğraf.
4. **Önce küçük.** 270 piksel genişlikte bak: fikir ve başlık okunuyor mu? Telefonda insanlar bunu görür. Okunmuyorsa ayrıntıya geçme.
5. **Tam ölçü.** Görüntüyü al, aç, bak. En zayıf yeri düzelt, bir daha al. En az iki tur.
6. **İkinci göz.** `tasarim-denetci` ajanına görseli ve isteği ver.

## Düzen

- En büyük yazı ile en küçük yazı arasında en az 5 kat fark. Ortada kalan ölçüleri at.
- Her şeyi ortalama. Bir kenara yasla, ağırlığı bir köşeye ver, kalan boşluğu bilerek bırak.
- Boşluk en az üçte bir.
- Kenar payı tek ölçü: kısa kenarın yüzde 6 ile 8'i. Logo, adres ve metin aynı çizgilerde durur.
- Derinlik gölgeyle değil, üst üste binen düz renkle (`mix-blend-mode: multiply`) ya da gerçek fotoğrafla.
- Doku ancak malzemesi varsa: kâğıt, baskı. Her işe kumlanma atma.

## Uzak dur

Renk geçişli zemin, parıltı, ışık lekesi, köşelere serpilmiş süs, altın ince çerçeve, simetrik kemer, telefon maketi (ekran gerçekten gerekmiyorsa), her satıra ikon, emoji. VİTRUDİO'nun Aralık 2026 gönderilerinde kemer ve telefon kullanıldı; yenisinde tekrar etme.

Yazıyı görsel üreten yapay zekâya yazdırma. Yazı her zaman gerçek yazı tipiyle dizilir.

## Doğruluk

Fiyat, tarih, telefon ve adres güncel kaynaktan okunur, bellekten yazılmaz. İçerik iddiası (doğal, birinci, yüzde şu kadar) markanın kendi metninde yoksa yazılmaz. Örnek işin üstünde ya da adında "örnek" geçer.

## Görüntü alma

```bash
mkdir -p ~/calisma && cd ~/calisma && npm init -y && npm i playwright-core @sparticuz/chromium
cp <beceri>/scripts/cek.mjs . 
node cek.mjs /tam/yol/afis.html cikti.png 1080 1350        # ekran, PNG
node cek.mjs /tam/yol/afis.html cikti.png 1080 1350 2      # iki kat keskin
node cek.mjs /tam/yol/afis.html baski.pdf 1123 1587 1 pdf   # @page ölçüsünde PDF
```

Teslim görselini iki kat al, sonra yarıya küçült: bulut tarayıcısı tek katta düz renkte tek piksellik beyaz noktalar bırakabiliyor.

Çıktıda yüklenen yazı tipleri, eksik dosya ve taşma yazar. Listede seçtiğin yazı tipi yoksa görüntü başka yazıyla çıkmıştır; düzeltmeden devam etme. Yazı tipleri `npm i @fontsource/<ad>` ile iner, hepsi açık lisanslıdır (OFL).

## Baskı

- Sayfa = kesim ölçüsü + her kenarda 3 mm taşma payı. Zemin taşmaya kadar gider, yazı kesimden en az 5 mm içeride.
- Tarayıcıdan çıkan PDF **RGB'dir**. Matbaaya göndermeden önce CMYK'ya çevrilmesi gerektiğini söyle; "baskıya hazır" deme. Ayrıntı `../printdesign/references/04-farbe-druckvorstufe.md`.
- Parlak yeşil, turuncu ve mavi baskıda söner. Uyar.

## Teslim

PNG (sosyal medya), PDF (baskı) ve kaynak HTML. Bir gönderi istendiyse yanına aynı fikrin hikâye ölçüsünü de öner, ama istenmeden yapma.
