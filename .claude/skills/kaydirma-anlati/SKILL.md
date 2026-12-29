---
name: kaydirma-anlati
description: Kaydırdıkça ilerleyen tek hikâyeli 3B site bölümü kurar; Blender'da çekilen kareler tuvalde oynar, WebGL ve kütüphane gerekmez. Kaydırmalı 3B anlatı, scroll hikâyesi, parçaları yerine oturan ürün ya da sahne sahne ilerleyen açılış istendiğinde kullan.
---

# Kaydırmalı 3B anlatı

Çalışan örnek vitrudio.com ana sayfasındaki "Her site bir mesajla başlar" bölümü. Dosyaları `web-vitrudio-site` deposunda: `anlati.js`, `anlati.css`, `index.html` içindeki `#nasil` bölümü, `kaynak/anlati3b/` ve `img/anlati/`. Yeni iş bunlardan başlar; sahne, metin ve renk her müşteride baştan kurulur, zeytinli sahne başka müşteriye taşınmaz.

## Ne zaman uygun
Anlatılacak şeyin bir sırası varsa: siparişten teslimata, malzemeden ürüne, taslaktan bitmiş işe. Sıra yoksa kaydırma ziyaretçiyi oyalar; o zaman tek iyi kare daha doğru. Ziyaretçinin döndürmesi ya da seçmesi gerekiyorsa gerçek zamanlı 3B kullan (`threejs-*`). Bir mekâna girilecekse `walk-in`.

## 1. Hikâye
- Dört ile altı durak. Her durakta tek cümlelik başlık, bir iki cümle metin, sahnede tek değişiklik.
- Bir nesne baştan sona sahnede kalır, hikâyeyi o taşır. Örnekte bordo çizgi: mesajdan plana, plandan siteye, siteden siparişe.
- Son durak ilk durağa döner ve tek bir düğmeyle biter.
- Ekranlarda gerçek iş görünür. Yazışma gibi örnek içerik varsa sayfada örnek olduğu yazar. Müşteri, sayı ve yorum uydurulmaz.

## 2. Kare düzeni
- Geniş kare 3:2, sahne solda, yazının duracağı sağ üçte bir boş. iPad yatayda kırpılmaz, bilgisayarda üstten ve alttan kırpılır.
- Dik kare 1:2, yazı üstte, sahne ortada ve altta. Geniş kareyi kırparak dik kare üretme; kamerayı ayrı kur.
- Önce her durağı 600 piksel ve 10 örnekle çek, yazı alanını üstüne çizip bak. Uzun çekim bundan sonra başlar.
- Kâğıt ve zemin rengi sayfanın zemin rengiyle ölçülerek eşlenir; yoksa bölümün kenarı görünür.

## 3. Çekim
Blender `blender-studyo` becerisindeki gibi bulutta bpy ile çalışır. Betik var olan kareyi atlamalı, böylece yarım kalan çekim sürer. Kareleri seyrekten sıkıya çek (`--sira 0/4`, `2/4`, `1/2`): çekim yarıda kalsa bile elde bütün hikâye olur. Hareketli geçişte 0,03, duraklarda 0,06 aralık yeterli. Bir yön için 90 ile 100 kare, 2 ile 4 MB eder.

## 4. Sayfa
- `[data-anlati]` bölümü altı görselli düz bir sayfa olarak yazılır. Betik çalışırsa `.canli` gelir ve sahneye döner. Betik yoksa, hareket azaltılmışsa, veri tasarrufu açıksa ya da paket inmezse düz hâli kalır.
- Paket sayfa yüklenip bölüm yaklaşınca iner. Duraklar ve seyrek kareler önce geldiği için anlatı dosya bitmeden çalışır.
- Bellekte yalnız çevredeki 14 kare açık tutulur. Bütün kareleri açmak iPad'de sekmeyi yeniden yükletir.
- Durulunca üstüne keskin durak görseli gelir; hareketteki kare küçük kalabilir.
- Kaydırma çalınmaz, sayfa kendi hızında akar. Anlatıyı geçme bağlantısı bulunur, klavyeyle gelinen bağlantı sahneyi kendi durağına getirir.
- İmleçle açılan bir ayrıntı varsa dokunmatik karşılığı da olur: örnekte plan bir kez kendiliğinden açılır, sonra parmakla gezilir.

## 5. Bakılacaklar
390x844, 820x1180, 1180x820 ve 1440x900 boyutlarında her durak ve durak araları; yazının altına giren nesne; `/#bolum` bağlantılarının doğru yere inmesi; azaltılmış hareket; betiksiz hâl. Gerçek iPad ve iPhone'da akıcılık ancak cihazda görülür, denenmediyse öyle söylenir.
