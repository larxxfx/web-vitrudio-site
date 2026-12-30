import json,html
T="09.10 09.22 09.40 09.55 10.15 10.17 10.40 11.05 11.50 12.30 12.31 12.33 13.20 13.28 13.45 13.46 13.47 13.48 14.30 14.50 15.05 15.20 15.30 16.10 17.10 17.25 17.26 17.50 18.15 18.50 19.40 20.15 21.00 22.10 22.50 23.40".split()
C="""Kapıyı çaldık. Günün ilk karesi hep duvar saatidir.|Duvarda yuvarlak bir saat, onu on geçiyor değil, dokuzu on geçiyor
Mutfakta kahve demleniyor. İlk yarım saat makineyi pek kaldırmayız, herkes bize alışsın.|Cam sürahiye kahve süzülüyor, ince ağızlı demlikten su akıyor
Ceket askıda, kravat kayıp. Aramaya biz de katıldık.|Ahşap duvarda askıda koyu renk bir ceket
Kahvaltı hazır ama kimse oturamıyor.|Tabakta pudra şekerli krepler
Buket geldi. Önce pencere kenarına aldık.|Emaye sürahide şakayık ve karanfil buketi
Aynı buket, iki adım yakından.|Şakayıkların yakın çekimi
Masa kartlarının sonuncusu yazılıyor.|Kâğıdın üstünde kapağı açık bir dolma kalem
Yaka çiçeği, takılmadan hemen önce.|Siyah zeminde tek beyaz gül
Köpek de davetli. Ona iki dakika ayırdık.|Çimde oturan uzun kulaklı bir köpek
Rüzgâr çıktı. Duvağı tutmadık, bekledik.|Bulutların önünde, duvağı rüzgârda uçan bir gelin
Herkes yüze bakarken biz ellere yaklaştık.|Gelinin ellerinde gül buketi
Bir dakika sessizlik oldu. Biz de konuşmadık.|Gözlerini indirmiş gelin, arkada uçuşan duvak
Gelin arabası kapıya geldi. Önce içine baktık.|Eski bir otomobilin direksiyonu ve ön paneli
Arabanın önüne geçtik. Yolun ortasında üç saniyemiz vardı.|Ağaçlı yolda önden görünen eski, yuvarlak hatlı bir otomobil
Araba dururken camdan baktık.|Eski otomobilin aralık camından görünen gelin
Netliği ele verdik, gerisi camda kaldı.|Gelinin belini saran bir el, camın ardında
Küpeye yaklaştık. Aile yadigârlarını sabahtan sorar, not alırız.|Damla küpe, saçta beyaz çiçek
Dantel, çiçek, araba camı. Üst üste üç kat.|Küçük camdan görünen dantel gelinlik ve çiçekler
Salona nikâhtan yarım saat önce girdik, ışık nereden geliyor diye baktık.|Büyük pencereli, işlemeli bir tavan
Avize açıldı. Flaşı çantada bıraktık.|Karanlıkta yanan kristal avize
Yüzükler takıldı.|Siyah zeminde yüzüklü iki el
Masalara çiçekler dağıldı. Salon boşken dolaştık.|Koyu zeminde papatya demeti
Gelin masasının çiçeği. Arkadaki perdeyi bilerek karanlık bıraktık.|Siyah zeminde yarı saydam yapraklı beyaz bir çiçek
Bahçedeki tahta zemin. Akşam burası pist olacak.|Üstüne kuru yaprak dökülmüş ahşap zemin
Dış çekim için limandaki kemere indik.|Kemerin içinden görünen deniz ve gemi
Beş dakika mola. Biri taş topluyor.|Kumsalda çakıl taşları
Cebe üç çakıl girdi. Bu kareyi kimse planlamadı.|Avuçta üç küçük taş, parmakta bir yüzük
Yürüyün dedik, gerisine karışmadık.|Kır çiçeklerine değen bir el
Uzaktan çektik. Bazen doğrusu yaklaşmamak.|Geniş bir kumsalda uzakta yürüyen iki kişi
Güneş battı batacak. On iki dakikamız vardı.|Akşam göğünün önünde koyu ağaç dalları
Bahçede ampuller yandı.|Karanlıkta yanan yuvarlak telli ampul
Mumlar da yandı. Buradan sonrası hep bu ışıkla.|Karanlıkta yanan onlarca küçük mum
İlk danstan önce piyanistin yanına oturduk.|Piyano çalan iki el
Müzik değişti, pist doldu.|Plak çaların üstünde bir el
Sandalyeye çıktık, kalabalığı arkadan çektik.|Sahne ışığına dönük kalabalık
Son dans. Maytaplar sönmeden bastık, sonra makineyi çantaya koyduk.|Gece ışıklarının önünde yanan bir maytap""".split('\n')
C[0]=C[0].split('|')[0]+'|Duvarda yuvarlak bir saat, dokuzu on geçiyor'
K=[dict(t=t,c=c.split('|')[0],a=c.split('|')[1]) for t,c in zip(T,C)]; assert len(K)==36
J=json.dumps(K,ensure_ascii=False)
liste=''.join(f'<li><b>{k["t"]}</b> {k["c"]}</li>' for k in K)
SORU=[("Yağmur yağarsa?","Şemsiye bizde, kapalı bir yer de önceden bellidir. Dış çekim o gün hiç olmazsa başka bir güne ücretsiz alırız."),
("Dış çekim için izin gerekir mi?","Müze, ören yeri ve saray bahçelerinde gerekir. Başvuruyu biz yaparız, kurumun aldığı ücreti fişiyle size yazarız. Sahil ve sokakta çoğu zaman gerekmez."),
("Albüm fiyata dahil mi?","Değil. İstemeyen parasını ödemesin diye ayrı yazdık. Sonradan da isteyebilirsiniz, dosyalarınız bizde durur."),
("Dijital dosyaları alıyor muyuz?","Hepsini, tam boy ve logosuz. İndirme bağlantısı bir yıl açık kalır."),
("Fotoğraflarımızı ne kadar saklarsınız?","Beş yıl, iki ayrı diskte. Silmeden önce haber veririz."),
("Hastalanırsanız?","O gün boşta olan iki meslektaşımızın adı sözleşmede yazar. Siz tanışmadan kimse gelmez."),
("Fotoğrafımız sitenizde çıkar mı?","Yazılı izniniz yoksa hayır. İzin vermemek fiyatı değiştirmez."),
("Tarih değişirse?","Kapora 10.000 TL. Düğüne 90 gün kalana kadar geri öderiz, yeni tarihte boşsak olduğu gibi oraya taşırız.")]
sor=''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a,b in SORU)
SAAT=[("4","Dört saat","son dansa kadar",26000,200),("6","Altı saat","",34000,300),("8","Sekiz saat","",42000,400),("10","On saat","",49000,500),("14","Bütün gün","",62000,700)]
sa=''.join(f'<label><input type="radio" name="saat" value="{v}" data-f="{f}" data-k="{k}"{" checked" if v=="8" else ""}><b>{"Tüm gün" if v=="14" else v+" saat"}</b><span>{f:,} TL</span></label>'.replace(',','.') for v,_,_,f,k in SAAT)
EK=[("ikinci","İkinci fotoğrafçı","Biri gelinin evinde, biri damadın",15000),("album","Albüm, 48 poz","30 x 30 cm, düz açılan 24 sayfa, keten kapak",14500),("aile","Aile albümleri, iki adet","20 x 20 cm, aynı 48 poz",9000),("baski","Çerçeveli kontak baskı","50 x 60 cm, bütün gün tek kâğıtta",6000),("gun","Başka günde dış çekim","İki saat, bir mekân",11000)]
ek=''.join(f'<label><input type="checkbox" name="ek" value="{v}" data-ad="{a}" data-f="{f}"{" checked" if v=="album" else ""}><i></i><b>{a}</b><small>{d}</small><span>{f:,} TL</span></label>'.replace(f'{f:,}',f'{f:,}'.replace(',','.')) for v,a,d,f in EK)
TES=[("1. gün","On kare","Ertesi akşam telefonunuzda. Teyzeler bekletilmez."),("10. gün","Kontak baskı","Bütün gün, bu sayfadaki gibi. Kırmızı kalem sizde."),("30. gün","Bütün kareler","Tam boy, renkli ve siyah beyaz iki ayrı klasör."),("75. gün","Albüm","Taslağı önce siz görürsünüz, sonra baskıya gider.")]
tes=''.join(f'<li><b>{a}</b><h3>{b}</h3><p>{c}</p></li>' for a,b,c in TES)
H=f'''<!DOCTYPE html>
<html lang="tr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Kırk Sekiz Poz · Örnek tasarım | VİTRUDİO</title>
<meta name="robots" content="noindex">
<meta name="description" content="Düğün fotoğrafçısı için örnek tasarım: ışıklı masada bir düğün günü, büyüteç, kırmızı kalem, tarih sorma ve saatlik fiyat.">
<meta name="theme-color" content="#0d0b0a">
<link rel="icon" href="/favicon.png" type="image/png">
<link rel="preload" href="/ornek/katalog/yazi/stint.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/ornek/katalog/ortak.css?v=1">
<link rel="stylesheet" href="/ornek/katalog/dugun/dugun.css?v=1">
<script src="/ornek/katalog/ortak.js?v=2" defer></script>
<script src="/ornek/katalog/dugun/dugun.js?v=1" defer></script>
</head>
<body data-ornek="dugun" data-ad="Kırk Sekiz Poz">
<a class="gizli" href="#tarih">Masayı geç, tarihe git</a>
<main>
<section class="masa" aria-label="Işıklı masada bir düğün günü">
 <div class="yan">
  <header><p>Düğün fotoğrafı<span>, Bursa</span></p><nav aria-label="Sayfa"><a href="#tarih">Tarih</a><a href="#fiyat">Fiyat</a></nav></header>
  <h1>Kırk <span>Sekiz</span> <span>Poz</span></h1>
  <p class="giris">700 kare çekeriz, albüme 48’i girer. Siz seçersiniz.</p>
  <button type="button" class="kalem-d" aria-pressed="false">Kalemi alın</button>
  <p class="ipucu"><span class="fare">Büyüteci gezdirin, büyük görmek için tıklayın.</span><span class="parmak">Basılı tutup gezdirin, büyüteç gelir.</span></p>
 </div>
 <div class="kap"><div class="sahne">
  <picture><source media="(max-width:640px)" srcset="masa-d.webp" width="1200" height="2518"><source media="(max-width:1400px) and (max-resolution:1.4dppx)" srcset="masa-k.webp" width="1800" height="900"><img class="zemin" src="masa.webp" width="2800" height="1400" alt="Karanlık masada duran ışıklı cam, üstünde altı şerit siyah beyaz film: hazırlıktan son dansa bir düğün günü" fetchpriority="high"></picture>
  <img class="kasetler" src="kaset.webp" width="500" height="786" alt="">
  <div class="kareler" role="group" aria-label="Filmdeki 36 kare. Ok tuşlarıyla gezin, Enter ile açın."></div>
  <svg class="cizgiler" aria-hidden="true"><defs><filter id="yag" x="-10%" y="-10%" width="120%" height="120%"><feTurbulence type="fractalNoise" baseFrequency=".55" numOctaves="2" seed="4" result="g"/><feDisplacementMap in="SourceGraphic" in2="g" scale="2.4" result="d"/><feColorMatrix in="g" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 -7 4.6" result="m"/><feComposite in="d" in2="m" operator="in"/></filter></defs></svg>
  <div class="lup" aria-hidden="true"><canvas></canvas><img src="lup.webp" width="600" height="600" alt=""></div>
  <button type="button" class="kalem" aria-pressed="false"><img src="kalem.webp" width="1200" height="145" alt=""><span class="gizli">Kırmızı kalemi alın</span></button>
 </div></div>
 <div class="an"><p class="saat">13.47</p><p class="cumle">Küpeye yaklaştık. Aile yadigârlarını sabahtan sorar, not alırız.</p></div>
</section>
<noscript><section class="duz"><ol>{liste}</ol></section></noscript>
<section class="album" id="album">
 <div class="ust"><h2>Albüme girecekler</h2><p class="sayi"><b data-sayi>4</b> / 48</p></div>
 <div class="defter"><img src="album.webp" width="2000" height="1083" loading="lazy" alt="Açık duran, sayfaları boş bir albüm"><div class="sayfa sol"></div><div class="sayfa sag"></div><p class="bosluk" hidden>Albüm boş. Kırmızı kalemi alın, masadan kare seçin.</p></div>
 <div class="alt"><p>Düğünden on gün sonra size bu masanın bağlantısını yollarız. İşaretledikleriniz albüme girer, sırasını biz kurarız, baskıdan önce bir kez daha sorarız.</p>
 <div class="cevir"><button type="button" data-cevir="-1" aria-label="Önceki sayfa">Geri</button><span data-yaprak aria-live="polite">1 / 1</span><button type="button" data-cevir="1" aria-label="Sonraki sayfa">İleri</button></div>
 <button type="button" class="d" data-secim data-mesaj="">Seçtiklerimi yolla</button></div>
</section>
<section class="tarih" id="tarih">
 <h2>Tarihiniz boş mu?</h2>
 <div class="takvim"><div class="aylar" role="group" aria-label="Ay seçin"></div>
 <div class="ay"><div class="ay-ust"><h3 aria-live="polite">Takvim</h3><p class="anahtar"><span class="b">Boş</span><span class="x">Dolu</span></p></div><table><thead><tr><th scope="col"><abbr title="Pazartesi">Pzt</abbr></th><th scope="col"><abbr title="Salı">Sal</abbr></th><th scope="col"><abbr title="Çarşamba">Çar</abbr></th><th scope="col"><abbr title="Perşembe">Per</abbr></th><th scope="col"><abbr title="Cuma">Cum</abbr></th><th scope="col"><abbr title="Cumartesi">Cmt</abbr></th><th scope="col"><abbr title="Pazar">Paz</abbr></th></tr></thead><tbody></tbody></table></div>
 <div class="sonuc"><p aria-live="polite" data-sonuc>Bir gün seçin. Güneşin o gün kaçta battığını da söyleyelim, dış çekim ona göre.</p><button type="button" class="d" data-tarih data-mesaj="Merhaba, düğün tarihimiz için boş musunuz?">Tarihi sorun</button><small>Örnek takvimdir, dolu günler uydurma. Gerçek sitede işletmenin kendi takvimine bağlanır.</small></div></div>
</section>
<section class="fiyat" id="fiyat">
 <h2>Kaç saat kalalım?</h2>
 <div class="gun" aria-hidden="true"></div>
 <p class="kapsam" aria-live="polite" data-kapsam>Sekiz saat kalırsak 15.40’ta geliriz.</p>
 <form class="hesap"><fieldset class="saatler"><legend>Süre</legend>{sa}</fieldset><fieldset class="ekler"><legend>Ekler</legend>{ek}</fieldset>
 <div class="toplam"><p aria-live="polite"><span>Toplam</span><b data-toplam>56.500 TL</b></p><p class="not" data-kare></p><button type="button" class="d" data-teklif data-mesaj="">Bu hesabı yolla</button></div></form>
</section>
<section class="teslim"><h2>Düğünden sonra</h2><ol>{tes}</ol></section>
<section class="sorular"><h2>Sormadan söyleyelim</h2><dl>{sor}</dl>
 <div class="huy"><div><h3>Çekeriz</h3><p>Anneannenin ayakkabısını çıkardığı anı. Uyuyan çocuğu kucağında taşıyan babayı. Yemekten önceki boş masayı. Kimsenin poz vermediği aile fotoğrafını.</p></div><div><h3>Çekmeyiz</h3><p>Avuç içinde duran küçük damadı. Havaya fırlatılan ceketi. Elle yapılan kalbi. İsterseniz yaparız ama yüzümüzden anlarsınız.</p></div></div>
</section>
<section class="iletisim" id="iletisim"><h2>Gelin, albümlere dokunun.</h2>
 <div><address>Kırk Sekiz Poz<br>Setbaşı, İpekçilik Caddesi 48, kat 2<br>Osmangazi, Bursa</address>
 <p class="acik"><b data-acik>Salıdan perşembeye 11.00 ile 19.00 arası</b><span>Salı, çarşamba, perşembe 11.00 ile 19.00 arası stüdyodayız. Hafta sonu düğündeyiz, telefona gece bakarız.</span></p>
 <p class="dugme"><button type="button" class="d" data-mesaj="Merhaba, stüdyoya uğrayıp albümlere bakmak istiyoruz. Hangi gün uygun?">Stüdyoya gelmek istiyoruz</button><button type="button" class="a" data-ara="0224 000 00 48">0224 000 00 48</button></p></div>
 <small>Fotoğraflar telifsiz arşivden, bu örnek için dizildi. Karelerdeki kişiler işletmenin müşterisi değildir.</small></section>
</main>
<dialog class="buyuk" aria-label="Kare"><button type="button" class="kapat">Kapat</button>
 <figure><div class="foto"><img alt="" width="1280" height="853"><i></i><svg aria-hidden="true" viewBox="0 0 1500 1000" preserveAspectRatio="none"></svg></div><figcaption><p class="saat"></p><p class="cumle"></p></figcaption></figure>
 <div class="kol"><button type="button" data-git="-1">Önceki</button><button type="button" data-git="1">Sonraki</button><button type="button" data-renk aria-pressed="false">Renkli</button><button type="button" class="d" data-isaret aria-pressed="false">Albüme al</button></div></dialog>
<script type="application/json" data-kareler>{J}</script>
</body>
</html>
'''
open('/home/claude/web-vitrudio-site/ornek/katalog/dugun/index.html','w').write(H)
