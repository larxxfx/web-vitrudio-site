---
name: vitrudio-tasarim
description: VİTRUDİO'nun ve müşterilerinin web tasarımında yön, zevk ve kalite kuralları. Yeni sayfa, bölüm, müşteri sitesi, ana sayfa yenileme, renk ya da yazı seçimi, "daha premium olsun", "basit duruyor", "yapay zekâ işi gibi" denince ilk bu okunur; hangi beceriye geçileceğini de bu söyler. Basılı iş, sosyal medya görseli ve afiş için vitrudio-grafik.
license: Proje içi, VİTRUDİO
---

# VİTRUDİO tasarım yönü

Amaç: karşıdaki "bunu bir tasarımcı düşünmüş" desin. Şablon doldurma; her işte tek bir fikir bul ve onu iyi yap.

## VİTRUDİO kuralları

- Basit durmayacak, premium olacak. Ana renk **bordo, kırmızı değil**.
- Gerçek hareket ve gerçek 3B. "AI slop olmasın."
- Yapay zekâ ürünü gibi duran görsel yok. Sıra: gerçek ekran, markanın gerçek fotoğrafı, lisanslı stok (kaynağı yazılır).
- Tekrarlayan kadife ve altın parıltısı yok.
- Ücretli hiçbir araç yok.
- İki ortak birlikte çalışıyor: ötekinin yaptığı korunur, değiştirmeden önce ona sorulur. Site çizgisi: yuvarlak cam kutu yok, dergi düzeni, düz yazı menü.

## Önce ayır: kimin işi?

**VİTRUDİO'nun kendi sayfası.** Renk ve yazı hazır, yenisini uydurma. Güncel değer için depodaki `stil.css` başındaki `:root` okunur; 27 Aralık 2026'da:

| Ad | Değer | Nerede |
|---|---|---|
| bordo / bordo-koyu | `#650D20` / `#490A18` | zemin, başlık |
| krem / fildişi | `#F8F4EC` / `#FFFDF8` | zemin |
| yazı / yumuşak | `#292321` / `#6B5F58` | metin |
| altın | `#B89455` | yalnızca çizgi ve süs; krem üstünde yazı olmaz (2,6:1) |
| açık altın | `#D8B77C` | bordo üstünde küçük yazı (6,7:1) |

Başlık EB Garamond, logo yazısı Instrument Serif, gövde sistem yazısı.

**Müşterinin sayfası.** VİTRUDİO'nun krem, bordo ve serif düzeni taşınmaz. Renk ve yazı o işin dünyasından çıkar: malzemesi, aleti, tabelası, kokusu, saati. Kaynağını tek cümleyle söyleyemiyorsan seçim hazır değildir.

## Akış

1. **Tek cümle fikir.** "Bu sayfa ___ gösterir, çünkü ziyaretçi ___ için gelir." Aynı cümle rakibe de uyuyorsa yeniden yaz.
2. **Eldeki gerçek malzeme.** Fotoğraf, fiyat, ad, adres, ekran. Olmayan şey uydurulmaz: sahte yorum, sayı, müşteri logosu yok. Fotoğraf yoksa yazı ve veri öne çıkar.
3. **Yön.** Zemin, ana renk, vurgu; en çok iki yazı ailesi; yerleşimin tek cümlesi; akılda kalacak tek şey. Kod yazmadan önce bunları yaz.
4. **Ayna sınaması.** Aşağıdaki listeden üç şey birden tutuyorsa yönü değiştir.
5. **Kur ve bak.** 1440, 820 ve 390 piksel genişlikte görüntü al, aç, bak. En az bir tur düzelt.
6. **İkinci göz.** `tasarim-denetci` ajanına yalnızca görselleri ve isteği ver; kendi açıklamanı verme.

## Yapay zekâ işi gibi durduran şeyler

- Krem zemin, ince serif başlık ve toprak tonu üçlüsü (VİTRUDİO'nun kendi kimliği dışında).
- Siyah zemin üstünde tek neon renk; mordan maviye geçiş; bulanık ışık lekeleri; cam kutular.
- Başlığın üstünde aralıklı büyük harfli küçük etiket, her bölümde bir daha.
- Üç eş kart, üç eş sayı, her kartta ikon; her şeyin aynı yuvarlaklıkta olması.
- Başlığın içinde tek kelimeyi italik ya da renkli yapmak.
- Sıra bildirmeyen 01, 02, 03. Yazının ucunda ok, araya nokta konmuş bilgi satırı.
- Hepsi aşağıdan süzülerek gelen bölümler.
- Hiçbir şey söylemeyen cümle: "Hayalinizi gerçeğe dönüştürüyoruz."

Bunlar yasak değil, alışkanlık. Kullanıyorsan nedenini bu işe özgü bir cümleyle yaz.

## Türkçe

- `<html lang="tr">` şart; yoksa büyük harfe çevirirken "i" harfi "I" olur, "İ" olmaz.
- Yazı tipi ğ, ş, ı, İ harflerini taşımalı: `latin` dosyasının yanında `latin-ext` ya da Türkçe alt küme yüklenir. Eksikse o harfler başka yazı tipinden gelir ve hemen belli olur.
- Uzun kelimeler: 390 pikselde en uzun başlık kelimesiyle dene. Satır aralığı 0,95'in altına inerse Ğ ve İ üst satıra değer.
- Fiyat: 4.900 TL. Aralıkta kısa çizgi değil, uzun aralık çizgisi: 09.00–20.00.

## Hareket ve 3B

Sayfada bir tane düzenlenmiş an olsun, ötekiler sakin kalsın. `prefers-reduced-motion` her zaman. 3B yalnızca içeriği taşıyorsa; açılıştan sonra yüklenir, sabit görsel yedeği olur, telefonda ölçülür.

## Hangi beceriye geçilir

| İş | Beceri |
|---|---|
| Yazı ölçüsü, satır, noktalama | `better-typography` |
| Renk basamakları, okunurluk ölçümü | `better-colors` |
| Hizalama, telefon düzeni | `better-layout` |
| Köşe, gölge, ikon ince ayarı | `better-ui` |
| Tek öğenin hareketi / birden çok öğenin sırası | `emil-design-eng` / `choreograph` |
| Logo ve marka işareti | `logo-design` |
| Afiş, sosyal medya, kartvizit, menü | `vitrudio-grafik`, basılıysa ayrıca `printdesign` |
| 3B sahne ve ürün görseli | `blender-studyo` (bu pakette yok) |
| GSAP, three.js, kaydırma sahnesi, genel denetim | `ariforgun/ortak` deposunda: `gsap-*`, `threejs-*`, `scroll-craft`, `impeccable`, `accessibility` |

Hepsini birden açma. Bu dosya ve işin istediği bir iki beceri yeter. Öteki beceriler bu dosyayla çelişirse VİTRUDİO kuralları geçer.

## Bitti demeden

- [ ] Üç genişlikte görüntü alındı ve bakıldı; yatay taşma yok.
- [ ] Bütün yazılar 4,5:1, büyük yazı 3:1; ölçüldü.
- [ ] Klavyeyle gezilebiliyor, odak görünüyor, dokunma alanı en az 44 piksel.
- [ ] Uydurma bilgi yok; örnekse üstünde "örnek" yazıyor.
- [ ] Denenmeyen şey (gerçek iPhone, iPad) açıkça söylendi.
