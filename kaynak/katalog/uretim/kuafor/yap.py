import json,html
D='/home/claude/web-vitrudio-site/ornek/katalog/kuafor/'
R=[('siyah','1.0','Siyah',1),('kestane','3.0','Koyu kestane',3),('kahve','5.3','Sıcak kahve',5),('kizil','5.66','Kızıl',5),('bakir','6.4','Bakır',6),('bal','8.3','Bal',8),('kullu','8.1','Küllü sarı',8),('platin','10.1','Platin',10)]
B=[('ense','Ense',22),('omuz','Omuz',36),('gogus','Göğüs',52),('bel','Bel',67)]
I=[# s, ad, küçük ad, fiyat aralıkları, dakika aralıkları, açıklama
 ('kesim','Kesim','kesim',[(1100,1300),(1200,1400),(1400,1700),(1600,1900)],[(45,60),(60,60),(60,75),(75,90)],'Yıkama ve fön dahil.'),
 ('fon','Fön','fön',[(450,550),(550,700),(700,850),(850,1050)],[(30,30),(40,45),(50,60),(60,75)],'Düz ya da dalgalı, yıkama dahil.'),
 ('dip','Dip boya','dip boya',[(1700,2000),(1900,2300),(2100,2500),(2300,2800)],[(90,90),(90,120),(105,120),(120,150)],'Üç santime kadar uzamış dip için.'),
 ('boya','Bütün boya','bütün boya',[(2200,2700),(2900,3500),(3800,4600),(4800,5800)],[(120,150),(150,180),(180,210),(210,240)],'Tek renk, kökten uca. Fön dahil.'),
 ('balyaj','Röfle, balyaj','balyaj',[(3000,3700),(3800,4600),(5200,6400),(6800,8400)],[(150,180),(180,210),(240,270),(300,330)],'Açma, tonlama ve fön dahil.'),
 ('bakim','Bakım','bakım',[(900,1100),(1200,1500),(1500,1900),(1900,2400)],[(40,45),(45,60),(60,75),(75,90)],'Protein ya da nem bakımı, fön dahil.')]
tl=lambda n:f'{n:,}'.replace(',','.')
def sa(d):
    s,k=divmod(d,60)
    if d<60: return f'{d} dk'
    return f'{s}{"," if k else ""}{ {0:"",15:"25",30:"5",45:"75"}[k]} saat' if k in(0,30) else f'{s} sa {k} dk'
def sure(a,b):
    if a==b: return sa(a)
    if b<=60 or a<60: return f'{a} ile {b} dk' if b<=60 else f'{a} ile {b} dk'
    if a%30 or b%30: return f'{a} ile {b} dk'
    f=lambda d:str(d//60)+(',5' if d%60 else ''); return f'{f(a)} ile {f(b)} saat'
S=1;BS=2
islem=''.join(f'<li><label><input type="radio" name="islem" value="{s}"{" checked" if s=="balyaj" else ""}><span>{a}</span><em>{tl(f[BS][0])}</em></label></li>' for s,a,_,f,_,_ in I)
renk=''.join(f'<li><label><input type="radio" name="renk" value="{s}"{" checked" if s=="bakir" else ""}><i><img src="cip-{s}.webp" width="168" height="126" alt=""></i><span><b>{k}</b> {a}</span></label></li>' for s,k,a,_ in R)
bas=''.join(f'<th scope="col"><button type="button" data-boy="{c}" data-b="{i}" aria-pressed="{"true" if i==BS else "false"}">{a}<small>{ ["26 cm’ye kadar","27–42 cm","43–59 cm","60 cm ve üstü"][i]}</small></button></th>' for i,(s,a,c) in enumerate(B))
satir=''.join(f'<tr data-islem="{s}"><th scope="row">{a}<small>{ac}</small></th>'+''.join(f'<td data-b="{i}"{" class=sec" if i==BS else ""}><b>{tl(f[i][0])} ile {tl(f[i][1])}</b><small>{sure(*d[i])}</small></td>' for i in range(4))+'</tr>' for s,a,_,f,d,ac in I)
veri=json.dumps({'islem':{s:{'a':a,'k':k,'f':f,'d':d} for s,a,k,f,d,_ in I},'renk':{s:{'k':k,'a':a,'t':t} for s,k,a,t in R}},ensure_ascii=False,separators=(',',':'))
rakam=''.join(f'<li>{n}</li>' for n in range(10,71,10))
H=f'''<!DOCTYPE html>
<html lang="tr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Tutam · Örnek tasarım | VİTRUDİO</title>
<meta name="robots" content="noindex">
<meta name="description" content="Kadın kuaförü için örnek tasarım: saç boyunuzu çekerek seçin, renge dokunun, süre ve fiyat aralığı aynı anda çıksın.">
<meta name="theme-color" content="#bcd3d6">
<link rel="icon" href="/favicon.png" type="image/png">
<link rel="preload" href="/ornek/katalog/yazi/imbue.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/ornek/katalog/yazi/afacad.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/ornek/katalog/ortak.css?v=1">
<link rel="stylesheet" href="/ornek/katalog/kuafor/kuafor.css?v=1">
<script src="/ornek/katalog/ortak.js?v=2" defer></script>
<script src="/ornek/katalog/kuafor/kuafor.js?v=1" defer></script>
</head>
<body data-ornek="kuafor" data-ad="Tutam" data-renk="bakir">
<a class="gizli" href="#fiyat">Fiyat çizelgesine geç</a>
<main>
<section class="ilk" aria-label="Saç boyu, renk ve işlem seçimi">
 <header class="ad"><h1>Tutam</h1><p>Moda’da kadın kuaförü. Çizgiyi kendi saç boyunuza çekin, süresi ve fiyatı yanında yazsın.</p></header>
 <fieldset class="islem"><legend class="gizle">İşlem</legend><ul>{islem}</ul><p class="not">Bu boyda başlayan fiyat, TL</p></fieldset>
 <div class="sahne">
  <div class="golge kutu"><div class="ters"><img src="golge.webp" width="220" height="473" alt=""></div></div>
  <div class="dusen" hidden><div class="ust"><div class="kutu"><div class="ters"></div></div></div></div>
  <div class="tel kutu"><div class="ters"><img class="on" src="sac-bakir.webp" srcset="sac-bakir-k.webp 480w, sac-bakir.webp 720w" sizes="(max-width:560px) 280px, 46svh" width="720" height="1548" alt="Çelik askıya tutturulmuş, hafif dalgalı uzun saç tutamı" fetchpriority="high"></div></div>
  <ol class="cetvel" aria-hidden="true">{rakam}</ol>
  <div class="cizgi"><div class="tut" role="slider" tabindex="0" aria-orientation="vertical" aria-label="Saç boyunuz" aria-valuemin="15" aria-valuemax="68" aria-valuenow="50" aria-valuetext="50 santim, göğüs boyu"><b>50</b> cm<svg viewBox="0 0 12 22" width="12" height="22" aria-hidden="true"><path d="M1.5 7 6 2l4.5 5M1.5 15 6 20l4.5-5" fill="none" stroke="currentColor" stroke-width="1.6"/></svg></div></div>
 </div>
 <div class="sonuc"><p class="ne">Göğüs boyu, bakır balyaj</p><p class="fiyat"><span>5.200 ile</span> <span>6.400 TL</span></p><p class="sure">4 ile 4,5 saat</p></div>
 <fieldset class="renkler"><legend class="gizle">Renk</legend><ul>{renk}</ul></fieldset>
 <div class="detay"><p class="simdi">Şu an saçım <span class="sar"><select name="simdi" aria-label="Şimdiki saç renginiz"><option value="3">koyu kahve</option><option value="5">kumral</option><option value="8">sarı</option><option value="0">siyah boyalı</option></select></span> ve <span class="sar"><select name="gur" aria-label="Saçınızın gürlüğü"><option value="0">ince telli</option><option value="1" selected>orta gür</option><option value="2">çok gür</option></select></span></p><p class="renk-is">Bakır için üç ton açılır, aynı gün tonlanır. Tek seans yeter. Bakır çabuk solar, beş haftada bir cila ister.</p><button type="button" class="d" data-mesaj="Merhaba, göğüs boyu (50 cm), orta gür saçım var, şu an koyu kahve. Bakır (6.4) balyaj düşünüyorum. Sitede 4 ile 4,5 saat, 5.200 ile 6.400 TL yazıyor. Bana ne zaman yer verebilirsiniz?">Randevu mesajını hazırla</button><p class="baslangic">Bu iş için günün son başlangıcı 15.00.</p></div>
 <p class="gizle" aria-live="polite" data-duyur></p>
</section>

<section class="cizelge" id="fiyat"><h2>Bütün fiyatlar, dört boyda</h2>
 <table><caption class="gizle">İşlemlere ve saç boyuna göre fiyat aralığı ve süre</caption><thead><tr><td></td>{bas}</tr></thead><tbody>{satir}</tbody></table>
 <div class="dip"><p>Fiyatlar TL’dir, KDV dahildir ve orta gür saç içindir. İnce telli saçta yüzde 10 kadar az, çok gür saçta yüzde 15 kadar fazla tutar.</p><p>Kesin rakamı saçınıza bakınca, işe başlamadan söyleriz. İşin ortasında değişmez.</p><p>Beğenmediğiniz ton ya da kesim için on gün içinde gelin, ücretsiz düzeltelim.</p></div>
</section>

<section class="once"><div class="masa"><picture><source media="(max-width:700px)" srcset="masa-k.webp"><img src="masa.webp" width="1600" height="1152" loading="lazy" alt="Boya masası: içinde bakır renkli krem boya olan beyaz kase, yassı boya fırçası, folyo üstünde bakır saç tutamı ve tarak"></picture></div>
 <div class="yazi"><h2>Gelmeden önce</h2><dl>
 <div><dt>48 saat önce</dt><dd>Boya ya da balyaj olacaksanız alerji testine uğrayın. Kolun iç yüzüne bir damla sürülür, beş dakika sürer, ücreti yoktur. Test olmadan boya yapmayız.</dd></div>
 <div><dt>Bir gün önce</dt><dd>Saçınızı akşamdan yıkayın, krem ve yağ sürmeyin. Boya, bir günlük saçta deriyi daha az yakar.</dd></div>
 <div><dt>O gün</dt><dd>Kesim ve föne yıkamadan gelebilirsiniz, burada yıkarız. Son iki yılda evde boya ya da kına yaptıysanız baştan söyleyin, açma sonucu değişir.</dd></div>
 <div><dt>Sonraki 72 saat</dt><dd>Boyalı saçı yıkamayın, havuza girmeyin. Bakım tarifini kâğıda yazıp veririz.</dd></div>
 </dl></div></section>

<section class="ekip"><h2>Kim yapıyor?</h2><ul>
 <li data-gun="2345"><h3>Nesrin</h3><p>Renk açma, platin, renk düzeltme</p><p class="gun">Salı, çarşamba, perşembe, cuma</p></li>
 <li data-gun="23456"><h3>Defne</h3><p>Balyaj, bakır ve kızıl tonlar</p><p class="gun">Salıdan cumartesiye</p></li>
 <li data-gun="34560"><h3>Hale</h3><p>Kesim, kısa saç, kâkül</p><p class="gun">Çarşambadan pazara</p></li>
 <li data-gun="24560"><h3>Umut</h3><p>Kıvırcık saç, fön, bakım</p><p class="gun">Salı, perşembe, cuma, cumartesi, pazar</p></li></ul></section>

<section class="malzeme"><picture class="makro"><source media="(max-width:700px)" srcset="makro-k.webp"><img src="makro.webp" width="1600" height="900" loading="lazy" alt="Koyu kestane saç tellerinin yakından görünüşü"></picture>
 <div class="ic"><h2>Kasenin içinde ne var?</h2><div class="iki"><p>Boyayı önünüzde, gramla tartıp karıştırırız. Tüpün markasını ve oranını kartınıza yazarız; başka şehirde de aynı tonu tutturabilirsiniz.</p><p>Amonyaksız boyamız var. Beyaz kapatır ve koyulaştırır, saç açmaz. Açma gereken işte bunu baştan söyleriz.</p><p>Tarak ve fırçalar her müşteriden sonra yıkanır, on dakika dezenfektanda bekler. Havlu ve boyun bandı tek kullanımlıktır.</p><p>Kesilen saçı isterseniz bağlayıp size veririz. 30 santimden uzunsa atmadan önce mutlaka sorarız.</p></div></div></section>
</main>
<footer><div><p class="durum" data-durum>Salıdan pazara 10.00 ile 19.30 arası açığız.</p></div>
 <address><p>Moda, giriş kat<br>Kadıköy, İstanbul</p><p>Tramvay durağına yürüyerek 3 dakika. Sokakta park yeri zor bulunur, iki sokak ötede otopark var.</p></address>
 <dl class="saat"><div><dt>Salı, cuma arası</dt><dd>10.00 – 19.30</dd></div><div><dt>Cumartesi</dt><dd>09.00 – 20.00</dd></div><div><dt>Pazar</dt><dd>11.00 – 18.00</dd></div><div><dt>Pazartesi</dt><dd>Kapalı</dd></div></dl>
 <div class="bag"><button type="button" class="d" data-son data-mesaj="Merhaba, randevu almak istiyorum.">Randevu mesajını hazırla</button><button type="button" class="d bos" data-ara="0216 000 00 00">Salonu ara</button></div></footer>
<script type="application/json" data-veri>{veri}</script>
</body>
</html>'''
H=H.replace('class=sec','class="sec"'); open(D+'index.html','w').write(H); print(len(H))
