"""Satış sayfaları: proje planlayıcı (/contact) ve berber ile kuaför sayfası (/berber-kuafor). uret.py çağırır.
Fiyat burada yazılmaz, index.html'deki paket kartlarından okunur. Seçeneklerin id'leri panel/veri.js ile aynı olmalı; kontrol.py karşılaştırır."""
import json, os, re
from html import escape as k
from kabuk import KOK, SITE, sayfa

SURUM = "1"  # satis.css ya da planla.js değişince artırın
# Gerçek müşteri yorumu gelince buraya ("yorum", "ad, işletme", "varsa bağlantı") eklenir ve bölüm kendiliğinden açılır. Uydurma yorum yazılmaz.
YORUMLAR = []

def sozluk(ad):
    """panel/veri.js içindeki id -> yazı sözlüğü."""
    s = open(os.path.join(KOK, "panel", "veri.js"), encoding="utf-8").read()
    g = re.search(rf"export const {ad} = \{{(.*?)\}};", s, re.S)[1]
    return {a or b: y for a, b, y in re.findall(r'(?:"([^"]+)"|(\w+)):\s*"((?:[^"\\]|\\.)*)"', g)}

def paketler():
    s = open(os.path.join(KOK, "index.html"), encoding="utf-8").read()
    return {ad: {"fiyat": f, "sure": re.search(r"<dt>Teslim</dt><dd>(.*?)</dd>", g)[1]} for ad, f, g in re.findall(r'class="pack[^>]*data-ad="([^"]+)" data-fiyat="([^"]+)">(.*?)</article>', s, re.S)}

def planlayici(U):
    H, B, Z, S = (sozluk(x) for x in ("HIZMETLER", "BUTCELER", "ZAMANLAR", "SEKTORLER"))
    KAN = {a: y for a, y in sozluk("KANALLAR").items() if a in ("google", "instagram", "youtube", "tiktok", "yapayzeka", "tavsiye", "diger")}
    dugme = lambda ad, o, tur: f'<div class="ev-secim">{"".join(f"""<label><input type="{tur}" name="{ad}" value="{i}"><span>{k(y)}</span></label>""" for i, y in o.items())}</div>'
    secenek = lambda o: '<option value="">Seçin</option>' + "".join(f'<option value="{i}">{k(y)}</option>' for i, y in o.items())
    alan = lambda i, y, ek, zor="": f'<div><label class="ad" for="p-{i}">{y}{zor}</label><input class="ev-alan" id="p-{i}" name="{i}" {ek}></div>'
    govde = f'''<main id="ana" class="ev">
 <div class="in ev-iletisim">
  <div>
   <h1>Projenizi planlayın</h1>
   <p class="on">Üç kısa adımda ne istediğinizi yazın. Başvurunuzu okuyup sizinle 15 dakikalık ücretsiz bir görüşme yaparız.</p>
   <noscript><p class="pl-uyari">Form için JavaScript gerekiyor. Dilerseniz doğrudan <a href="https://wa.me/905010683308">WhatsApp'tan</a> ya da <a href="mailto:vitrudio@gmail.com">e-postayla</a> yazın.</p></noscript>
   <form class="planla" id="planla" novalidate hidden data-paketler="{k(json.dumps(paketler(), ensure_ascii=False))}">
    <p class="pl-sira" id="pl-sira" aria-live="polite">Adım 1 / 3</p>
    <fieldset data-adim>
     <legend tabindex="-1">Neye ihtiyacınız var?</legend>
     <p class="ev-not">Birden fazla seçebilirsiniz.</p>
     {dugme("hizmetler", H, "checkbox")}
     <p class="pl-hata" data-hata="hizmetler" hidden></p>
     <label class="ad" for="p-sektor">Sektörünüz</label>
     <select class="ev-alan" id="p-sektor" name="sektor">{secenek(S)}</select>
    </fieldset>
    <fieldset data-adim hidden>
     <legend tabindex="-1">Projeniz</legend>
     <label class="ad" for="p-aciklama">Kısaca anlatın</label>
     <textarea class="ev-alan" id="p-aciklama" name="aciklama" maxlength="2000" aria-describedby="h-aciklama" placeholder="Örneğin: İki koltuklu berber dükkânım için fiyat listesi, fotoğraflar ve WhatsApp düğmesi olan bir site istiyorum."></textarea>
     <p class="pl-hata" id="h-aciklama" data-hata="aciklama" hidden></p>
     <p class="ad pl-baslik" id="b-butce">Yaklaşık bütçeniz</p>
     <div role="radiogroup" aria-labelledby="b-butce">{dugme("butce", B, "radio")}</div>
     <p class="pl-hata" data-hata="butce" hidden></p>
     <p class="ad pl-baslik" id="b-zaman">Ne zaman başlamak istersiniz?</p>
     <div role="radiogroup" aria-labelledby="b-zaman">{dugme("zaman", Z, "radio")}</div>
    </fieldset>
    <fieldset data-adim hidden>
     <legend tabindex="-1">Size nasıl ulaşalım?</legend>
     <div class="pl-iki">
      {alan("ad", "Adınız", 'type="text" autocomplete="name" maxlength="80" aria-describedby="h-ad"')}
      {alan("isletme", "İşletmenizin adı", 'type="text" autocomplete="organization" maxlength="120"')}
      {alan("telefon", "Telefon", 'type="tel" autocomplete="tel" maxlength="30" aria-describedby="h-telefon"')}
      {alan("eposta", "E-posta", 'type="email" autocomplete="email" maxlength="120" aria-describedby="h-eposta"')}
      {alan("il", "Şehir", 'type="text" autocomplete="address-level1" maxlength="40"')}
      {alan("ilce", "İlçe", 'type="text" autocomplete="address-level2" maxlength="40"')}
     </div>
     <p class="ev-not">Telefon ya da e-postadan biri yeterli.</p>
     <p class="pl-hata" id="h-ad" data-hata="ad" hidden></p><p class="pl-hata" id="h-telefon" data-hata="telefon" hidden></p><p class="pl-hata" id="h-eposta" data-hata="eposta" hidden></p>
     <label class="ad" for="p-kanal">Bizi nereden buldunuz?</label>
     <select class="ev-alan" id="p-kanal" name="kanal">{secenek(KAN)}</select>
     <div class="pl-tuzak" aria-hidden="true"><label>Bu alanı boş bırakın<input name="site_adresi" tabindex="-1" autocomplete="off"></label></div>
     <label class="pl-izin"><input type="checkbox" name="ileti_onayi"><span>Yeni hizmet ve kampanyalar için de bana yazabilirsiniz. İsteğe bağlı, başvurunuzu etkilemez.</span></label>
     <p class="ev-not">Bilgilerinizi yalnızca başvurunuza dönmek için kullanırız. Ayrıntısı <a class="pl-bag" href="/gizlilik" target="_blank" rel="noopener">aydınlatma metninde</a>.</p>
    </fieldset>
    <p class="pl-hata" data-hata="genel" role="alert" hidden></p>
    <div class="ev-gonder">
     <button class="pill acik" type="button" data-ileri>Devam</button>
     <button class="pill acik" type="submit" hidden>Başvuruyu gönder</button>
     <button class="pl-geri" type="button" data-geri hidden>Geri dön</button>
    </div>
   </form>
   <div class="pl-bitti" id="pl-bitti" tabindex="-1" hidden>
    <h2>Başvurunuz bize ulaştı.</h2>
    <p id="pl-no"></p>
    <p>Yazdıklarınızı okuyup verdiğiniz iletişim bilgisinden size döneceğiz. Beklemek istemezseniz aynı bilgilerle WhatsApp'tan da yazabilirsiniz.</p>
    <div class="ev-gonder"><a class="pill acik" data-pl-wa href="https://wa.me/905010683308" target="_blank" rel="noopener">WhatsApp'ta aç</a><a class="link" href="/projects">İşlerimize bakın</a></div>
   </div>
  </div>
  <div class="ev-kanallar">
   <aside class="pl-ozet" id="pl-ozet" aria-label="Planınızın özeti" hidden><h2>Planınız</h2><dl></dl><p class="ev-not">Fiyat, kapsam yazılı olarak netleşince kesinleşir.</p></aside>
   <figure id="pl-gorsel">{U.resim("/img/evren/iletisim.webp", 1500, 1200, "Boş bir kâğıdın üstünde duran dolma kalem", False, boy="(max-width:560px) 62vw, (max-width:820px) 95vw, 462px")}</figure>
   <h2 class="pl-dogrudan">Doğrudan yazın</h2>
   <dl>
    <div><dt>WhatsApp</dt><dd><a data-wa href="https://wa.me/905010683308" data-k="whatsapp"></a></dd></div>
    <div><dt>E-posta</dt><dd><a data-ep href="mailto:vitrudio@gmail.com" data-k="eposta"></a></dd></div>
    <div><dt>Instagram</dt><dd><a data-ig href="https://www.instagram.com/vitrudio/" target="_blank" rel="noopener me" data-k="instagram"></a></dd></div>
    <div><dt>YouTube</dt><dd><a data-yt href="https://youtube.com/@vitrudio" target="_blank" rel="noopener me" data-k="youtube"></a></dd></div>
   </dl>
   <p class="ev-not">Fiyatları mı merak ediyorsunuz? <a class="link" href="/#paketler">Paketlere bakın</a></p>
  </div>
 </div>
</main>'''
    v = {"@context": "https://schema.org", "@graph": [
        {"@type": "ContactPage", "@id": f"{SITE}/contact", "url": f"{SITE}/contact", "name": "Proje planlayıcı ve iletişim", "inLanguage": "tr", "about": U.STUDYO},
        U.kirinti(("Ana sayfa", "/"), ("İletişim", "/contact"))]}
    U.yaz("/contact", sayfa("/contact", "Projenizi planlayın: başvuru ve iletişim | VİTRUDİO", "Hizmetinizi seçin, projenizi ve bütçenizi yazın, başvurunuz VİTRUDİO'ya ulaşsın. Dilerseniz WhatsApp, e-posta ya da Instagram'dan yazın.",
        govde, "contact", "/img/evren/paylas-contact.jpg", "Kâğıt ve dolma kalem", veri=v,
        ek_bas=f'\n<link rel="stylesheet" href="/satis.css?v={SURUM}">\n<script src="/planla.js?v={SURUM}" defer></script>'))

def berber(U):
    P = {p["slug"]: p for p in U.acik_projeler()}; v = paketler()["Vitrin"]; rov, kar = P["roveta"], P["karolivia"]
    fiyat = f'<span data-paket-fiyat="Vitrin">{v["fiyat"]}</span>'
    ekran = lambda p, c, g, boy: U.resim(p["tablo"][c]["dosya"], p["tablo"][c]["g"], p["tablo"][c]["y"], p["tablo"][c]["alt"], g, boy=boy)
    sorun = [("Fiyat sormak için arıyorlar", "Tıraş sürerken telefon çalıyor. Soru çoğu zaman aynı: ne kadar, kaça kadar açıksınız, nerdesiniz?"),
             ("Çalışmalarınız akışta kayboluyor", "En iyi kesiminiz üç hafta önceki gönderide kaldı. Yeni müşteri onu aşağı kaydırıp aramıyor."),
             ("Randevu mesajların arasında", "Biri WhatsApp'tan, biri Instagram'dan yazıyor. Saat iki kişiye birden verilebiliyor.")]
    icinde = [("Hizmet ve fiyat listesi", "Saç, sakal, boya, bakım. Her hizmet süresi ve fiyatıyla."), ("Çalışma saatleri ve yol tarifi", "Haritada konumunuz ve o gün kaça kadar açık olduğunuz."),
              ("Çalışmalarınızdan galeri", "Seçtiğiniz 8 fotoğrafa kadar, telefonda büyüyen görseller."), ("Tek dokunuşla WhatsApp ve arama", "Müşterinin seçtiği hizmet mesajına hazır yazılır."),
              ("Kendi alan adınız", "Adres sizin adınıza alınır, bakımı bıraksanız da sizde kalır.")]
    randevu = [("WhatsApp'tan randevu", "Müşteri hizmeti seçer, mesajı hazır açılır, saati siz onaylarsınız. Vitrin paketine dahildir."),
               ("Kullandığınız randevu uygulaması", "Zaten bir uygulamanız varsa sitedeki düğme doğrudan oraya götürür."),
               ("Online randevu", "Müşteri boş saati kendisi seçer. Kendi randevu platformumuz Roveta ya da size özel bir kurulumla olur; hangisinin uygun olduğuna görüşmede birlikte karar veririz, fiyatı ayrıca yazılır.")]
    adim = [("Başvuru", "Üç adımlık formu doldurursunuz."), ("Görüşme", "15 dakika, ücretsiz. Ne gerektiğini ve gerekmediğini konuşuruz."), ("Teklif", "Kapsam, fiyat ve tarih yazıya geçer, yarısı ödenir."), ("Tasarım", "Telefondaki ilk görünüm size gelir, 2 tur düzeltirsiniz."), ("Yayın", "Kalan ödeme alınır, alan adınız bağlanır, site açılır.")]
    sss = [("Instagram hesabım var, siteye gerek var mı?", "Instagram müşterinin sizi tanıdığı yer olarak kalır. Site, fiyatı, saati ve konumu arayan kişiye tek bakışta cevap verir ve hesabınızın bağlantısında durur."),
           ("Fiyatlarım değişince ne olacak?", "Bakım aldıysanız bize yazarsınız, biz değiştiririz. Almadıysanız değişiklik tek tek fiyatlandırılır."),
           ("Profesyonel fotoğrafım yok.", "Instagram'daki fotoğraflarınızla başlayabiliriz. Yeni çekim pakete dahil değildir."),
           ("Google'da birinci çıkar mıyım?", "Bunu kimse garanti edemez. Sitenizi arama motorlarının okuyabileceği biçimde kurar, işletme kaydınızla aynı bilgileri kullanırız."),
           ("Site kimin olur?", "Alan adı ve içerik sizin adınıza kalır.")]
    li = lambda L: "".join(f"<li><b>{k(a)}</b><span>{k(b)}</span></li>" for a, b in L)
    yorum = "" if not YORUMLAR else f'<section class="sb"><div class="in"><h2>Müşterilerimiz ne diyor?</h2>{"".join(f"<blockquote><p>{k(y)}</p><cite>{k(a)}</cite></blockquote>" for y, a, _ in YORUMLAR)}</div></section>'
    git = '/contact?hizmet=web&amp;sektor=berber'
    govde = f'''<main id="ana" class="ev satis">
 <section class="sb-acilis"><div class="in">
  <div>
   <h1>Berber ve kuaförler için web sitesi</h1>
   <p>Hizmetleriniz, fiyatlarınız, saatleriniz ve yeriniz tek adreste. Müşteri randevu için tek dokunuşla size yazar.</p>
   <p class="sb-fiyat">Vitrin paketi {fiyat}, {k(v["sure"])} içinde teslim.</p>
   <div class="ev-gonder"><a class="pill acik" href="{git}">Projenizi planlayın</a><a class="link" data-wa data-paket="Berber ve kuaför sitesi" href="https://wa.me/905010683308">WhatsApp'tan sorun</a></div>
  </div>
  <figure class="sb-ekran pr-roveta">{ekran(rov, "pc", False, "(max-width:560px) 66vw, (max-width:820px) 92vw, 640px")}{ekran(rov, "tel", False, "(max-width:820px) 26vw, 180px")}
   <figcaption>Roveta, kendi geliştirdiğimiz berber randevu platformu</figcaption></figure>
 </div></section>
 <section class="sb"><div class="in"><h2>Dükkânda tanıdık gelen üç şey</h2><ul class="sb-uc">{li(sorun)}</ul></div></section>
 <section class="sb kagitli"><div class="in sb-iki"><div><h2>Siteniz bunlarla gelir</h2><p>Hepsi Vitrin paketinin içinde. Önce telefon için tasarlanır, çünkü müşteriniz sizi oradan arar.</p></div><ul class="sb-liste">{li(icinde)}</ul></div></section>
 <section class="sb"><div class="in sb-iki"><div><h2>Randevuyu nasıl alacaksınız?</h2><p>Üç yol var. Küçük bir dükkân için çoğu zaman ilki yeter.</p></div><ol class="sb-liste sayili">{li(randevu)}</ol></div></section>
 <section class="sb kagitli"><div class="in"><h2>Gerçek işlerimizden iki örnek</h2>
  <div class="sb-vaka">
   <article><h3>Roveta</h3><p class="sb-tur">Kendi projemiz, berber randevu platformu</p>
    <dl><div><dt>Sorun</dt><dd>Müşteri hangi saatin boş olduğunu ancak sorarak öğreniyor.</dd></div><div><dt>Yaptığımız</dt><dd>Hizmet, süre ve fiyat randevudan önce görünüyor. Saatler işletmenin takviminden hesaplanıyor, dolu saat hiç listelenmiyor.</dd></div><div><dt>Durum</dt><dd>{k(rov["durum"])}.</dd></div></dl>
    <p><a class="link" href="/projects/roveta">Projeyi inceleyin</a></p></article>
   <article><h3>KAROLIVIA</h3><p class="sb-tur">Kendi projemiz, zeytinyağı markası</p>
    <dl><div><dt>Sorun</dt><dd>Aile işletmesinin ürünü ve siparişi tek yerde anlatılmıyordu.</dd></div><div><dt>Yaptığımız</dt><dd>Tek sayfada ürün, üretim hikâyesi ve sipariş. Seçilen boy WhatsApp mesajına kendiliğinden yazılıyor. Berber sitesindeki hizmet seçimi de aynı düzenle çalışır.</dd></div><div><dt>Durum</dt><dd>{k(kar["durum"])}.</dd></div></dl>
    <p><a class="link" href="/projects/karolivia">Projeyi inceleyin</a></p></article>
  </div></div></section>{yorum}
 <section class="sb"><div class="in"><h2>Başvurudan yayına</h2><ol class="sb-adim">{li(adim)}</ol></div></section>
 <section class="sb kagitli"><div class="in sb-iki"><h2>Sık sorulanlar</h2><div class="sb-sss">{"".join(f"<details><summary>{k(a)}</summary><p>{k(b)}</p></details>" for a, b in sss)}</div></div></section>
 <section class="sb sb-son"><div class="in"><h2>Dükkânınızı anlatın, gerisini birlikte planlayalım.</h2><div class="ev-gonder"><a class="pill acik" href="{git}">Projenizi planlayın</a><a class="link" data-wa data-paket="Berber ve kuaför sitesi" href="https://wa.me/905010683308">WhatsApp'tan sorun</a></div></div></section>
</main>'''
    veri = {"@context": "https://schema.org", "@graph": [
        {"@type": "Service", "@id": f"{SITE}/berber-kuafor", "name": "Berber ve kuaför web sitesi", "serviceType": "Web tasarım", "provider": U.STUDYO, "url": f"{SITE}/berber-kuafor", "audience": {"@type": "BusinessAudience", "name": "Berber ve kuaförler"},
         "areaServed": {"@type": "City", "name": "İstanbul"}, "offers": {"@type": "Offer", "name": "Vitrin", "price": re.sub(r"\D", "", v["fiyat"]), "priceCurrency": "TRY", "url": f"{SITE}/#paketler"}},
        U.kirinti(("Ana sayfa", "/"), ("Berber ve kuaför", "/berber-kuafor"))]}
    U.yaz("/berber-kuafor", sayfa("/berber-kuafor", "Berber ve kuaför web sitesi, İstanbul | VİTRUDİO", f"İstanbul'daki berber ve kuaförler için web sitesi: hizmet ve fiyat listesi, saatler, konum, galeri ve WhatsApp'tan randevu. {v['fiyat']}, {v['sure']} içinde teslim.",
        govde, "berber-kuafor", "/img/evren/paylas-roveta.jpg", "Roveta berber randevu platformu", veri=veri, ek_bas=f'\n<link rel="stylesheet" href="/satis.css?v={SURUM}">'))

def uret(U): planlayici(U); berber(U)
