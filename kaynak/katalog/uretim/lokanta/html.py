"""index.html'i tek veri kaynağından yazar: python3 html.py"""
import json
K='/home/claude/web-vitrudio-site/ornek/katalog/lokanta/'
# slug: ad, fiyat, az var mı, bitiş saati (dakika) ya da 0, sıcak mı, not
Y={
'kuru':('Kuru fasulye',220,1,14*60+20,1,'Etsiz, tereyağlı. Fasulye akşamdan ıslanır.'),
'nohut':('Nohut',210,1,14*60+20,1,'Etsiz, salçalı.'),
'kofte':('İzmir köfte',320,1,13*60+40,1,'Dana kıyma, fırında patates.'),
'bezelye':('Etli bezelye',290,1,14*60,1,'Dana kuşbaşı, havuç, patates.'),
'taze':('Taze fasulye',190,1,14*60+30,0,'Zeytinyağlı, soğuk. Etsiz.'),
'dolma':('Biber dolması',240,0,14*60,1,'İki adet. Kıymalı, pirinçli.'),
'sarma':('Yaprak sarma',220,1,14*60+15,0,'Zeytinyağlı, sekiz adet. Etsiz.'),
'pilav':('Pirinç pilavı',110,1,0,1,'Tereyağlı, şehriyeli, nohutlu. Gluten içerir.'),
'bulgur':('Bulgur pilavı',95,1,0,1,'Biberli, domatesli, nohutlu. Gluten içerir.'),
'mercimek':('Mercimek çorbası',110,0,0,1,'Un kavurması var, gluten içerir. Etsiz.'),
'yayla':('Yayla çorbası',115,0,0,1,'Yoğurtlu, naneli. Süt ve yumurta içerir.'),
'cacik':('Cacık',90,0,0,0,'Süzme yoğurttan. Süt içerir.'),
'sutlac':('Fırın sütlaç',130,0,15*60,0,'Toprak kapta, bir porsiyon. Süt içerir.')}
G=[('pzt','Pazartesi','kuru pilav kofte taze mercimek dolma cacik sutlac'),
('sal','Salı','bezelye pilav yayla sarma kofte bulgur cacik sutlac'),
('car','Çarşamba','nohut pilav dolma mercimek kofte taze cacik sutlac'),
('per','Perşembe','kuru pilav bezelye sarma yayla dolma cacik sutlac'),
('cum','Cuma','nohut bulgur kofte taze mercimek pilav cacik sutlac'),
('cmt','Cumartesi','kuru pilav dolma taze yayla bezelye cacik sutlac')]
az=lambda f:int(5*round(f*.6/5))
veri={'y':{k:{'a':v[0],'f':v[1],'z':az(v[1]) if v[2] else 0,'b':v[3],'s':v[4]} for k,v in Y.items()},'g':[{'k':k,'a':a,'m':m.split()} for k,a,m in G]}
ALT={'kuru':'Çelik küvette salçalı kuru fasulye, üstünde kurutulmuş biber','pilav':'Çelik küvette şehriyeli, nohutlu pirinç pilavı'}
gunler=''.join(f'<li><button type="button" data-gun="{k}"><b>{a}</b><span></span></button></li>' for k,a,_ in G)
hafta=''.join(f'<section data-hafta="{k}"><h3>{a}</h3><ul>'+''.join(f'<li>{Y[y][0]}</li>' for y in m.split())+f'</ul><button type="button" data-ac="{k}">{a} tezgâhını aç</button></section>' for k,a,m in G)
fiyat=''.join(f'<tr><th scope="row">{v[0]}<span>{v[5]}</span></th><td>{v[1]} TL</td><td>{str(az(v[1]))+" TL" if v[2] else "<i>tek boy</i>"}</td></tr>' for k,v in Y.items())
yok=''.join(f'<li><img src="{y}-s.webp" width="400" height="478" alt=""><p><b>{Y[y][0]}</b> {Y[y][1]} TL</p></li>' for y in G[0][2].split())
html=f'''<!DOCTYPE html>
<html lang="tr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Öğlene Kalmaz · Örnek tasarım | VİTRUDİO</title>
<meta name="robots" content="noindex">
<meta name="description" content="Esnaf lokantası için örnek tasarım: tezgâhtaki yemeğe dokunun, tepsiye konsun, saatini söyleyip ayırtın.">
<meta name="theme-color" content="#fbfbf8">
<link rel="icon" href="/favicon.png" type="image/png">
<link rel="preload" href="/ornek/katalog/yazi/calistoga.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/ornek/katalog/ortak.css?v=1">
<link rel="stylesheet" href="/ornek/katalog/lokanta/lokanta.css?v=1">
<script src="/ornek/katalog/ortak.js?v=2" defer></script>
<script src="/ornek/katalog/lokanta/lokanta.js?v=1" defer></script>
</head>
<body data-ornek="lokanta" data-ad="Öğlene Kalmaz">
<a class="gizli" href="#hafta">Haftanın menüsüne geç</a>
<header class="tabela"><h1>Öğlene Kalmaz</h1><div class="durum"><p data-saat>Esnaf lokantası</p><p data-hal>Pazartesiden cumartesiye 11.30 ile 15.30 arası açık</p></div></header>
<main>
<section class="dukkan" aria-label="Bugünün tezgâhı">
<div class="cubuk"><ul class="gunler" aria-label="Gün seçin">{gunler}</ul><div class="porsiyon" role="group" aria-label="Porsiyon"><button type="button" data-boy="tam" aria-pressed="true">Tam porsiyon</button><button type="button" data-boy="az" aria-pressed="false">Az</button></div></div>
<div class="sahne"><ul class="tezgah" data-tezgah><li class="bekle"></li><li class="bekle"></li><li class="bekle"></li><li class="bekle"></li><li class="bekle"></li><li class="bekle"></li><li class="bekle"></li><li class="bekle"></li></ul>
<noscript><ul class="tezgah yalin">{yok}</ul></noscript>
<aside class="tepsi" aria-label="Tepsiniz"><div class="celik"><ul data-tabaklar></ul><p class="bosken" data-bosken>Yemeğe dokunun, tepsiye koyalım.</p></div>
<div class="hesap"><p class="tutar"><span data-adet>Tepsi boş</span><b data-tutar>0 TL</b></p><label class="kacta"><span>Kaçta gelirsiniz?</span><select data-kacta></select></label><button type="button" class="ayirt" data-ayirt data-mesaj="Merhaba, bugün öğle yemeğine geleceğim. Tezgâhta neler var?">Tepsiyi ayırt</button></div></aside></div>
<p class="gizli" aria-live="polite" data-ses></p>
</section>
<section class="hafta" id="hafta"><h2>Haftanın menüsü</h2><p>Her gün sekiz küvet. Pazar kapalıyız. Güne dokunun, o günün tezgâhı yukarıda açılsın.</p><div class="gunluk">{hafta}</div></section>
<section class="gunduz" id="nasil"><figure><picture><source media="(max-width:700px)" srcset="yakin-k.webp"><img src="yakin.webp" width="1500" height="1000" loading="lazy" alt="Kuru fasulyenin yakın görünüşü: salçalı sosun içinde parlayan taneler"></picture></figure>
<div><h2>Biten yemek yarına kalmaz</h2><dl><div><dt>06.00</dt><dd>Ocak yanar. Fasulye, nohut akşamdan ıslanmıştır, etler sabah gelir.</dd></div><div><dt>11.30</dt><dd>Tezgâh açılır. Sekiz küvet de doludur.</dd></div><div><dt>13.40</dt><dd>Çoğu gün ilk biten köfte olur. Küvet boşalınca bu sayfada da boş görünür, ikinci tencere pişmez.</dd></div><div><dt>15.30</dt><dd>Kapatırız. Kalan yemek ertesi gün tezgâha çıkmaz.</dd></div></dl></div></section>
<section class="bilgi"><div class="liste"><h2>Fiyat listesi</h2><table><thead><tr><th scope="col">Yemek</th><th scope="col">Tam</th><th scope="col">Az</th></tr></thead><tbody>{fiyat}</tbody></table><p>Ödeyeceğiniz bu listedeki tutardır, ekmek ve su bizden. Basılı liste kapıda asılı durur.</p></div>
<div class="sorular"><h2>Sık sorulan</h2><dl><div><dt>Ayırttığım tepsi ne kadar bekler?</dt><dd>Söylediğiniz saatten sonra yirmi dakika. Gecikecekseniz yazın, biraz daha tutarız.</dd></div><div><dt>Paket oluyor mu?</dt><dd>Oluyor. Sulu yemek kapaklı kaba, pilav ayrı kaba konur. Kendi sefer tasınızı getirirseniz onu doldururuz, fiyat aynıdır.</dd></div><div><dt>“Az” ne kadar?</dt><dd>Tam porsiyonun yarısından biraz fazlası. Az kuru, az pilav deyip iki çeşit yiyebilirsiniz.</dd></div><div><dt>Etsiz ne var?</dt><dd>Kuru fasulye, nohut, zeytinyağlılar ve çorbalar etsiz pişer. Et suyu da koymayız.</dd></div><div><dt>Kart geçiyor mu?</dt><dd>Kredi kartı ve yemek kartı geçer.</dd></div></dl></div></section>
<section class="toplu" id="toplu"><div><h2>İşyerine öğle yemeği</h2><p>On kişi ve üstüne tencereyle getiririz. Bir gün önce saat 16.00'ya kadar haber verin, 12.00'de masada olsun.</p><p class="kucuk">Çarşı içine kendimiz taşırız. Tabak, çatal ve servis kepçesi bizden, boşları öğleden sonra toplarız.</p></div>
<form class="hesapla"><fieldset><legend>Kaç çeşit?</legend><label><input type="radio" name="cesit" value="3" checked><span>Üç çeşit<small>Çorba, ana yemek, pilav</small></span></label><label><input type="radio" name="cesit" value="4"><span>Dört çeşit<small>Yanına cacık ya da sütlaç</small></span></label></fieldset>
<div class="kisi"><span id="kisi-ad">Kaç kişi?</span><div><button type="button" data-kisi="-1" aria-label="Bir kişi azalt">−</button><output data-kisi-sayi aria-labelledby="kisi-ad">15</output><button type="button" data-kisi="1" aria-label="Bir kişi artır">+</button></div></div>
<p class="sonuc" aria-live="polite"><b data-toplu-tutar>6.750 TL</b><span data-toplu-gun>Kişi başı 450 TL</span></p><button type="button" class="ayirt" data-toplu data-mesaj="Merhaba, işyerimize 15 kişilik öğle yemeği istiyoruz.">Yemeği iste</button></form></section>
</main>
<footer class="adres"><div><h2>Saathane Meydanı, Samsun</h2><p>Saat kulesini arkanıza alın, bakırcıların sokağına girin. Yeşil duvarlı dükkân.</p></div><div><p><b>Pazartesiden cumartesiye</b><br>11.30 ile 15.30 arası</p><p><b>Pazar ve resmî tatiller</b><br>Kapalı</p></div><p class="dugme"><button type="button" data-ara="0362 000 00 30">0362 000 00 30</button><button type="button" data-mesaj="Merhaba, dükkânın konumunu gönderebilir misiniz?">Konum iste</button></p></footer>
<script type="application/json" data-veri>{json.dumps(veri,ensure_ascii=False,separators=(',',':'))}</script>
</body>
</html>
'''
open(K+'index.html','w').write(html); print(len(html))
