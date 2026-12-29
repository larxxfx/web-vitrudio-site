"""Satış sitesinin konu sayfaları: fiyatlar, kafe, berber, Shopier satıcısı, dijital buket, davet ve sürpriz sayfa. uret.py çağırır.
Her sayfa tek bir aramaya cevap verir (sayfa başına bir hedef; aynı aramaya ikinci sayfa açmayın). Paket fiyatları, teslim süresi ve kampanya ana sayfadaki kartlardan okunur;
fiyat değişince ya da kampanya kapanınca uret.py yeniden çalıştırılır, kontrol.py eskiyi yakalar. Görünüm konu.css içinde."""
import os, re
from html import escape as k
from kabuk import KOK, SITE, sayfa
import __main__ as U

S = "1"  # konu.css değişince artırın
GUNCEL = ("28 Aralık 2026", "2026-12-28")  # fiyat sayfasındaki piyasa ve alan adı bilgisinin okunduğu gün

def ana(): return open(os.path.join(KOK, "index.html"), encoding="utf-8").read()

def paketler():
    """Ana sayfadaki üç web sitesi paketi: ad -> kime, fiyat, teslim, düzeltme, bakım."""
    P = {}
    for ad, f, g in re.findall(r'class="pack[^>]*data-ad="([^"]+)" data-fiyat="([^"]+)">(.*?)</article>', ana(), re.S):
        d = dict(re.findall(r"<dt>([^<]+)</dt><dd>([^<]+)</dd>", g))
        P[ad] = {"kime": re.sub(r"<[^>]+>", "", re.search(r'class="for">(.*?)</p>', g, re.S)[1]), "fiyat": f, "teslim": d["Teslim"], "duzeltme": d["Düzeltme"], "bakim": next(v for a, v in d.items() if a.startswith("Bakım"))}
    return P

def kucukler():
    """Küçük paketler: ad -> (eski fiyat ya da "", geçerli fiyat). Kampanya kapalıysa eski fiyat boştur."""
    h = ana(); acik = 'data-kampanya="acik"' in h
    return {ad: (f, y) if acik and y else ("", f) for ad, f, y in re.findall(r'class="mini" data-ad="([^"]+)" data-fiyat="([^"]+)"(?: data-kampanyali="([^"]+)")?', h)}

def sayi(f): return int(re.match(r"[\d.]+", f)[0].replace(".", ""))
def tl(n): return f"{n:,}".replace(",", ".") + " TL"

def kampanya_tarihi(): return re.search(r'<p class="kampanya-tarih">(.*?)</p>', ana())[1]

def fiyat_kucuk(ad):
    """Önce üstü çizili eski fiyat, sonra yeni fiyat (Arif'in kampanya kuralı: "X'den Y'ye" gibi okunmasın)."""
    e, y = kucukler()[ad]
    y = re.sub("'den$", "'den başlar", y)
    return (f'<s><span class="gizli">Önceki fiyat: </span>{k(e.split("&")[0].replace("\'den", ""))}</s> <strong><span class="gizli">Kampanya fiyatı: </span>{k(y)}</strong><span>{kampanya_tarihi()}</span>' if e else f"<strong>{k(y)}</strong>")

def bolum(baslik, ic, kimlik=""): return f'<section class="kn-bolum in"{f" id=\"{kimlik}\"" if kimlik else ""}><h2>{baslik}</h2><div>{ic}</div></section>'
def p(*x): return "".join(f"<p>{a}</p>" for a in x)
def liste(*x): return '<ul class="kn-liste">' + "".join(f"<li>{a}</li>" for a in x) + "</ul>"
def adlar(*x): return '<dl class="kn-adlar">' + "".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in x) + "</dl>"
def sorular(*x): return "".join(f"<details><summary>{a}</summary><p>{b}</p></details>" for a, b in x)
def kaynak(*x): return '<p class="kn-kaynak">Kaynak: ' + ", ".join(f'<a href="{b}" target="_blank" rel="noopener">{a}</a>' for a, b in x) + "</p>"
def tablo(bas, satirlar, baslik):
    return (f'<div class="kn-kaydir" tabindex="0" role="region" aria-label="{baslik}"><table class="kn-tablo"><caption class="gizli">{baslik}</caption><thead><tr>' + "".join(f'<th scope="col">{a}</th>' for a in bas) + "</tr></thead><tbody>"
            + "".join("<tr>" + "".join(f'<th scope="row">{h}</th>' if i == 0 else f"<td>{h}</td>" for i, h in enumerate(s)) + "</tr>" for s in satirlar) + "</tbody></table></div>")
def metinler(*x): return '<div class="kn-metinler">' + "".join(f"<figure><figcaption>{a}</figcaption><blockquote>{b}</blockquote></figure>" for a, b in x) + "</div>"

def foto(src, alt, g=1600, y=1200, kucuk=True):
    ek = f' srcset="{src[:-5]}-k.webp 800w, {src} {g}w" sizes="(max-width:899px) 100vw, 55vw"' if kucuk else ""
    return f'<figure class="kn-foto"><img src="{src}"{ek} width="{g}" height="{y}" alt="{k(alt)}" fetchpriority="high" decoding="async"></figure>'

def sayfalar():
    P = paketler(); V, K, M = P["Vitrin"], P["Katalog"], P["Marka"]
    ay = lambda q: sayi(q["bakim"])
    vitrin_fiyat = f'<strong>{V["fiyat"]}</strong><span>Vitrin paketi, {V["teslim"]} içinde teslim</span>'
    ORTAK_SSS = [("Site kimin olur?", "Alan adı ve içerik sizin adınıza kalır. Bakımı bıraksanız da siteniz sizde kalır."),
                 ("Google'da birinci çıkar mıyım?", "Bunu kimse garanti edemez, biz de etmiyoruz. Sitenizi Google'ın okuyabileceği biçimde kurarız: yazılar resim değil metindir, sayfa telefonda hızlı açılır, adres ve saatleriniz açıkça yazar.")]
    return [
    {"yol": "/web-sitesi-fiyatlari", "ad": "Web sitesi fiyatları", "baslik": "Web sitesi fiyatları 2027: küçük işletme ne öder? | VİTRUDİO",
     "tarif": f"Küçük işletme için web sitesi {V['fiyat']}, {K['fiyat']} ve {M['fiyat']}. İlk yıl toplamı, alan adı ve bakım gideri, fiyatı değiştiren şeyler ve teklif alırken sorulacaklar.",
     "h1": "Web sitesi fiyatları", "giris": "Üç paketimizin fiyatı, ilk yıl cebinizden toplam ne çıkacağı ve fiyatı gerçekten neyin değiştirdiği.",
     "fiyat": f'<strong>{V["fiyat"]}</strong><span>Tek sayfalık işletme sitesi, {V["teslim"]} içinde teslim</span>', "paket": "",
     "sag": '<div class="kn-hesap"><h2>İlk yıl toplam ne ödersiniz?</h2>' + tablo(("Paket", "Bakımsız", "Bakımla"), [(a, q["fiyat"], tl(sayi(q["fiyat"]) + 12 * ay(q))) for a, q in P.items()], "İlk yıl toplamı") + "<p>Bakım isteğe bağlıdır; 12 ay üzerinden hesaplandı. Alan adının yıllık ücreti ayrıca, işletmenin adına ödenir.</p></div>",
     "govde": bolum("Paketler yan yana", tablo(("Paket", "Kime uygun", "Fiyat", "Teslim", "Düzeltme", "Aylık bakım"), [(a, q["kime"], *(f'<span class="kn-dar">{x}</span>' for x in (q["fiyat"], q["teslim"], q["duzeltme"], q["bakim"].replace(" / ay", "")))) for a, q in P.items()], "Web sitesi paketleri")
            + p("Yarısı başta, yarısı yayından önce ödenir. İçindekilerin tam listesi <a href=\"/#paketler\">paket kartlarında</a>. Doğum günü, düğün ya da kısa video gibi işler için <a href=\"/#kucuk-paketler\">küçük paketler</a> var."))
        + bolum("Fiyatı ne değiştirir?", adlar(
            ("Sayfa ve ürün sayısı", "Tek sayfalık bir kafe sitesiyle 100 ürünlük bir katalog aynı iş değildir. En büyük fark buradan gelir."),
            ("Özel çizim", "Hazır bir şablonun renginin değişmesi ucuzdur. Markanıza göre çizilen bölüm, dönen vitrin ya da çevrilen katalog zaman ister."),
            ("Metin ve fotoğraf", "Menünüz, fiyatlarınız ve fotoğraflarınız hazırsa iş hızlanır. Yeni çekim bizim paketlere dahil değildir."),
            ("Ödeme alma", "Siteden kartla ödeme almak ayrı bir altyapı, sözleşme ve takip demektir. Shopier gibi bir yerde satıyorsanız site müşteriyi oraya götürür, bu gider oluşmaz."),
            ("Yayından sonrası", "Fiyat listesi sık değişen işletme bakım almalı. Yılda bir iki değişiklik yapan, tek tek ödeyerek de idare eder.")))
        + bolum("Piyasada ne isteniyor?", p(f"{GUNCEL[0]} günü fiyatını sitesinde açıkça yazan üç ajansın sayfasını okuduk. Tek sayfalık site için 8.000 TL ile 45.000 TL, birkaç sayfalık küçük işletme sitesi için 10.000 TL ile 110.000 TL arasında rakamlar gördük.",
            "Aynı isimle satılan iş çok farklı olabiliyor. İki teklifi karşılaştırırken şu altı soruyu ikisine de sorun:")
            + liste("Kaç sayfa ve kaç ürün dahil?", "Tasarım hazır şablon mu, bana özel mi?", "Alan adı kimin adına alınacak?", "Kaç tur düzeltme hakkım var?", "Aylık ya da yıllık zorunlu bir ödeme var mı?", "Bir yıl sonra ayrılmak istersem site bende kalır mı?"))
        + bolum("Site yaptırmanız gerekmeyebilir", p("Şu durumlarda paranız cebinizde kalsın:")
            + liste("Shopier mağazanız ve üç beş ürününüz var, müşteri zaten Instagram'dan geliyor.", "Yalnızca telefon numaranızın ve saatlerinizin görünmesini istiyorsunuz. Bunun için ücretsiz Google İşletme Profili yeter.", "İşi yeni deniyorsunuz ve üç ay sonra aynı adla devam edip etmeyeceğiniz belli değil.")
            + p("Müşteri aynı soruları tekrar tekrar soruyorsa, menünüz ya da ürünleriniz akışta kayboluyorsa ve markanızın ciddiye alınmasını istiyorsanız site işe yaramaya başlar.")),
     "sss": [("Bakım almak zorunda mıyım?", "Hayır. Site çalışmaya devam eder, sonradan istediğiniz değişiklikler tek tek fiyatlandırılır."),
             ("Alan adı yılda ne tutar?", "Satıcıya ve uzantıya göre değişir. İlk yıl kampanyası çok ucuz görünebilir; asıl bakılacak rakam ikinci yılın yenileme ücretidir. Alan adı sizin adınıza alınır.")] + ORTAK_SSS,
     "teklif": [V, K, M], "ilgili": ["/kafe-web-sitesi", "/berber-web-sitesi", "/shopier-web-sitesi"]},

    {"yol": "/kafe-web-sitesi", "ad": "Kafe ve restoran web sitesi", "baslik": f"Kafe ve restoran web sitesi, karekodlu menü: {V['fiyat']} | VİTRUDİO",
     "tarif": f"Kafe ve restoranlar için menüsü, saatleri, yol tarifi ve WhatsApp düğmesi olan site. {V['fiyat']}, {V['teslim']} içinde teslim. Karekodlu menüde uyulması gereken kurallar da burada.",
     "h1": "Kafe ve restoranlar için web sitesi", "giris": "Menünüz, saatleriniz ve yeriniz tek adreste. Masadaki karekod da, Google'dan gelen müşteri de aynı sayfayı açar.",
     "fiyat": vitrin_fiyat, "paket": "Vitrin",
     "sag": '''<div class="kn-menu" role="img" aria-label="Örnek menü sayfası: uydurma bir kafenin telefonda açılan menüsü"><p class="kn-menu-ad">Köşe Kafe</p><p class="kn-menu-saat">Bugün 08.00–23.00 açık</p>
   <ul><li><span>Filtre kahve</span><i></i><b>120</b></li><li><span>Latte</span><i></i><b>150</b></li><li><span>Demli çay</span><i></i><b>40</b></li><li><span>San Sebastian</span><i></i><b>220</b></li><li><span>Mercimek çorbası</span><i></i><b>140</b></li></ul>
   <p class="kn-menu-alt"><span>Yol tarifi</span><span>WhatsApp</span></p></div><p class="kn-ornek">Örnek menü; kafe ve fiyatlar uydurmadır.</p>''',
     "govde": bolum("Sitenizde neler olur?", adlar(
            ("Menü, yazıyla", "PDF ya da fotoğraf değil. Telefonda büyütmeden okunur, Google da içindeki yemeği görür."),
            ("Saatler ve konum", "Açık olduğunuz saatler ve haritada yeriniz. Müşteri tek dokunuşla yol tarifi alır."),
            ("Mekândan 8 fotoğrafa kadar", "Instagram'daki fotoğraflarınızla başlayabiliriz."),
            ("WhatsApp, arama ve Instagram", "Rezervasyon ve paket sipariş soran müşteri size hazır bir mesajla yazar."),
            ("Kendi alan adınız", "Adres sizin adınıza alınır, tabelaya ve kartvizite yazılır.")))
        + bolum("Karekod masada nasıl durur?", p("Menü sayfanızın adresi bir karekoda dönüştürülür ve masaya konur. Fiyat değişince sayfa değişir, karekod aynı kalır; masadaki kartları yeniden bastırmanız gerekmez."))
        + bolum("Karekodlu menüde kurallar", p("Fiyat Etiketi Yönetmeliği Ekim 2025'te değişti. İşletmenizi ilgilendiren kısmı kısaca:")
            + liste("Fiyat listesi giriş kapısının önünde ve masalarda görünür olmalı.", "Masadaki liste karekodla gösterilebilir.", "Müşteri isterse basılı fiyat listesi de verilmek zorunda. Yani birkaç basılı menü hep dursun.", "Satılan her ürün listede yer almalı.", "30 Ocak 2026'daki değişiklikle servis, masa ve kuver ücreti alınamıyor, menüye de yazılamıyor.")
            + p("Bu bir özet, hukuki görüş değil. Emin olmadığınız yerde bağlı olduğunuz odaya sorun.")
            + kaynak(("Resmî Gazete, 11 Ekim 2025", "https://resmigazete.gov.tr/eskiler/2025/10/20251011-6.htm"), ("Ticaret Bakanlığı, 30 Ocak 2026", "https://ticaret.gov.tr/haberler/ticaret-bakanligi-tarafindan-fiyat-etiketi-yonetmeliginde-degisiklik-yapildi"))),
     "sss": [("Fiyatlarım sık değişiyor, her seferinde size mi yazacağım?", f"Bakım aldıysanız ({V['bakim']}) yeni fiyatları WhatsApp'tan yazarsınız, biz değiştiririz. Almadıysanız değişiklik tek tek fiyatlandırılır."),
             ("Siteden sipariş ve ödeme alabilir miyim?", "Vitrin paketi sipariş almaz; müşteriyi WhatsApp'a ya da kullandığınız sipariş uygulamasına götürür. Kendi sipariş ekranınızı istiyorsanız bunu ayrıca konuşur, fiyatını yazılı veririz."),
             ("Instagram hesabım var, siteye gerek var mı?", "Instagram müşterinin sizi tanıdığı yer olarak kalır. Site menüyü, saati ve yeri arayan kişiye tek bakışta cevap verir ve hesabınızın bağlantısında durur.")] + ORTAK_SSS,
     "teklif": [V], "ilgili": ["/web-sitesi-fiyatlari", "/berber-web-sitesi", "/projects/karolivia"]},

    {"yol": "/berber-web-sitesi", "ad": "Berber ve kuaför web sitesi", "baslik": f"Berber ve kuaför web sitesi: {V['fiyat']}, {V['teslim']}de hazır | VİTRUDİO",
     "tarif": f"Berber ve kuaförler için hizmet ve fiyat listesi, galeri, yol tarifi ve WhatsApp'tan randevu düğmesi olan site. {V['fiyat']}, {V['teslim']} içinde teslim.",
     "h1": "Berber ve kuaförler için web sitesi", "giris": "Hizmetleriniz, fiyatlarınız ve saatleriniz tek adreste. Müşteri randevu için tek dokunuşla yazar.",
     "fiyat": vitrin_fiyat, "paket": "Vitrin",
     "sag": foto("/img/h2/berber.webp", "Kapalı bordo bir randevu defterinin üstünde ROVETA uygulaması açık bir telefon, yanında berber makası ve tarak"),
     "govde": bolum("Telefonda en çok sorulan üç şey", p("Tıraş sürerken telefon çalar: Ne kadar? Kaça kadar açıksınız? Neredesiniz? Siteniz bu üçüne siz makası bırakmadan cevap verir.")
            + adlar(("Hizmet ve fiyat listesi", "Saç, sakal, boya, bakım. Her hizmet fiyatıyla."), ("Saatler ve yol tarifi", "Açık olduğunuz günler ve haritada konumunuz."), ("Çalışmalarınız", "En iyi 8 işinize kadar tek yerde. Üç hafta önceki gönderiyi kimse aşağı kaydırıp aramıyor."), ("WhatsApp ve arama düğmesi", "Müşteri numara kopyalamaz; düğmeye basar, mesajı hazır açılır.")))
        + bolum("Randevuyu nasıl alacaksınız?", p("Üç yol var. Tek koltuklu bir dükkân için çoğu zaman ilki yeter.")
            + adlar(("WhatsApp'tan", "Müşteri hazır mesajla yazar, saati siz onaylarsınız. Vitrin paketine dahildir."),
                    ("Kullandığınız uygulamadan", "Zaten bir randevu uygulamanız varsa sitedeki düğme doğrudan oraya götürür."),
                    ("Online randevuyla", 'Müşteri boş saati kendisi seçer. Bunun için kendi platformumuz <a href="/projects/roveta">ROVETA</a> var, yeni açılıyor. Uygun olup olmadığına görüşmede birlikte bakarız, fiyatı ayrıca yazılır.')))
        + bolum("Fiyatları yazmalı mı?", p("Çoğu berber \"fiyatımı rakip görmesin\" diye yazmıyor. Rakibiniz zaten biliyor; bilmeyen, kapıdan girmeye çekinen yeni müşteri. En azından saç, sakal ve ikisi birlikte fiyatını yazın, gerisine \"görünce konuşuruz\" deyin.")),
     "sss": [("Fiyatlarım değişince ne olacak?", f"Bakım aldıysanız ({V['bakim']}) bize yazarsınız, biz değiştiririz. Almadıysanız değişiklik tek tek fiyatlandırılır."),
             ("Profesyonel fotoğrafım yok.", "Instagram'daki fotoğraflarınızla başlayabiliriz. Yeni çekim pakete dahil değildir.")] + ORTAK_SSS,
     "teklif": [V], "ilgili": ["/web-sitesi-fiyatlari", "/projects/roveta", "/kafe-web-sitesi"]},

    {"yol": "/shopier-web-sitesi", "ad": "Shopier satıcısına web sitesi", "baslik": "Shopier ve Instagram satıcısına web sitesi: ödeme Shopier'de kalır | VİTRUDİO",
     "tarif": f"Ürünleriniz kendi alan adınızda, markanıza yakışan bir katalogda durur; müşteri ödemeyi yine Shopier'de yapar. 100 ürüne kadar {K['fiyat']}, {K['teslim']} içinde teslim.",
     "h1": "Shopier'de satıyorsanız, vitrin sizin olsun", "giris": "Ürünler kendi sitenizde sergilenir, ödeme ve kargo Shopier'de kalır. Yeni bir ödeme sistemi kurmazsınız.",
     "fiyat": f'<strong>{K["fiyat"]}</strong><span>Katalog paketi, {K["teslim"]} içinde teslim</span>', "paket": "Katalog",
     "sag": foto("/img/h2/kutu.webp", "Açık bir kargo kutusunda bordo ipek kâğıda sarılı iki deri kılıf, yanında aynı kılıfları gösteren CASE DE LUEVRA sitesi açık bir telefon"),
     "govde": bolum("Müşteri ne yaşar?", adlar(("Sitenizi açar", "Instagram'daki bağlantıdan, Google'dan ya da kartınızdaki adresten."), ("Ürünleri gezer", "Koleksiyonlar düzenli durur, her ürünün fotoğrafı ve açıklaması vardır."), ("Shopier'de öder", "\"Satın al\" düğmesi o ürünün Shopier sayfasını açar. Ödeme ve kargo bugünkü gibi yürür.")))
        + bolum("Shopier mağazası ile kendi siteniz", tablo(("", "Shopier mağazası", "Kendi siteniz"), [
            ("Adres", "shopier.com altında", "Kendi alan adınız"), ("Görünüm", "Shopier'in düzeni", "Markanıza göre çizilir"), ("Ödeme ve kargo", "Shopier'de", "Yine Shopier'de"), ("Hikâyeniz", "Kısa açıklama", "Üretim, malzeme, iade, sık sorulanlar"), ("Google", "Marka adınızla mağazanız çıkar", "Marka adınız ve ürün adlarınızla kendi siteniz çıkabilir")], "Shopier mağazası ile kendi siteniz arasındaki farklar")
            + p("İkisi rakip değil. Mağazanız kasa, siteniz vitrin olur."))
        + bolum("Kendi markamızda böyle kurduk", p('<a href="/projects/luevra">CASE DE LUEVRA</a>, Shopier\'den satış yapan kendi kılıf markamız. Koleksiyon parmakla çevrilen bir vitrinde duruyor, sayfaları dönen bir kataloğu var, her ürün Shopier sayfasına bağlanıyor.'))
        + bolum("Ne zaman erken?", p("Beşten az ürününüz varsa ya da ürünleriniz her hafta tamamen değişiyorsa önce Shopier mağazanızı düzenleyin. Ürün adlarını müşterinin aradığı gibi yazın, her ürüne ölçü ve malzeme ekleyin. Bunlar ücretsiz ve sitenizi kurarken de işe yarar.")),
     "sss": [("Yeni ürün gelince ne yapacağım?", f"Bakım aldıysanız ({K['bakim']}) ayda 20 ürün ekleme ya da değişiklik dahildir. Almadıysanız tek tek fiyatlandırılır."),
             ("100'den fazla ürünüm var.", f"Marka paketinde ürün sayısı sınırı yok: {M['fiyat']}, teslim {M['teslim']}."),
             ("Shopier kullanmıyorum, yalnızca Instagram'dan satıyorum.", "Olur. Ürünler Instagram gönderisine ya da WhatsApp mesajına bağlanır; müşteri hangi ürünü istediğini yazmış olarak gelir."),
             ("Siteden kartla ödeme alabilir miyim?", "Ödeme Shopier gibi kullandığınız satış sitesinde kalır; böylece ayrı bir ödeme sistemi kurmanız gerekmez.")] + ORTAK_SSS[:1],
     "teklif": [K, M], "ilgili": ["/projects/luevra", "/web-sitesi-fiyatlari", "/hizmetler"]},

    {"yol": "/dijital-buket", "ad": "Dijital buket ve mektup", "kucuk": "Dijital buket ve mektup", "ornek": "/ornek/buket", "baslik": "Dijital buket ve mektup: sevdiğine bağlantıyla gönder | VİTRUDİO",
     "tarif": "Açılınca çiçek açan üç boyutlu buket, altında sizin yazdığınız mektup. Bağlantıyı WhatsApp'tan gönderirsiniz. Canlı örnek ve kullanabileceğiniz dört mektup metni burada.",
     "h1": "Dijital buket ve mektup", "giris": "Bağlantıyı açınca buket çiçek açar, parmakla döner. Altında sizin kelimelerinizle bir mektup durur.",
     "sag": foto("/img/konu/buket.webp", "Örnek dijital buket sayfası: koyu bordo zeminde noktalardan çizilmiş pembe güller ve zambaklar", 1200, 900, False),
     "govde": bolum("Nasıl hazırlanır?", adlar(("Bize yazarsınız", "Kime gideceğini, hangi çiçekleri sevdiğini ve mektubunuzu WhatsApp'tan gönderirsiniz."), ("Buketi seçersiniz", "Lale, gül, zambak, papatya ya da karışık."), ("Bağlantıyı gönderirsiniz", "Telefonda tarayıcıdan açılır. İndirmek ya da üye olmak gerekmez.")))
        + bolum("Mektuba ne yazılır?", p("Uzun olması gerekmez. Bir anı, bir teşekkür ve bir cümle yeter. İsterseniz bunlardan birini alıp değiştirin:") + metinler(
            ("Sevgiliye", "Bugün yanında değilim ama aklım sende. Hani yağmurda otobüsü kaçırıp yürümüştük ya, en sevdiğim günlerden biri o. Bu çiçekler solmaz; özleyince aç, ben de aynı anda seni düşünüyorumdur."),
            ("Anneye", "Anne, sana çoğu zaman teşekkür etmeyi unutuyorum. Bugün unutmadım. Bana öğrettiğin her şey için, en çok da sabrın için teşekkür ederim. Ellerinden öperim."),
            ("Arkadaşa", "Zor bir haftaydı, biliyorum. Geçecek demek kolay, o yüzden onu demiyorum. Yanındayım, çay da benden. Bu buket o güne kadar dursun."),
            ("Özür için", "Kırdığım yeri biliyorum ve haklısın. Bunu bir çiçekle kapatmaya çalışmıyorum; konuşmak istediğimi söylemek için gönderiyorum. Hazır olduğunda buradayım.")))
        + bolum("Ücretsiz araçlardan farkı", p("İnternette ücretsiz dijital buket yapan sayfalar var, hızlı bir selam için yeterli olurlar. Bizimkinde buket üç boyutludur ve parmakla döner, sayfa kişinin adıyla ve sizin mektubunuzla hazırlanır.")),
     "sss": [("Karşı taraf uygulama indirecek mi?", "Hayır. Bağlantıya dokunur, sayfa telefonun tarayıcısında açılır."), ("Mektubu siz mi yazıyorsunuz?", "Kendi metninizi kullanırız. Yazmakta zorlanırsanız birkaç cümleyle anlatın, düzenlemesine yardım ederiz.")],
     "ilgili": ["/surpriz-sayfa", "/davet-sitesi"]},

    {"yol": "/davet-sitesi", "ad": "Düğün ve davet sitesi", "kucuk": "Düğün ve davet sitesi", "ornek": "/ornek/davet", "baslik": "Düğün davet sitesi: mühürlü zarf, geri sayım, katılım bildirimi | VİTRUDİO",
     "tarif": "Düğün, nişan ve kına için WhatsApp'tan gönderilen davet sitesi: açılan zarf, geri sayım, program, yol tarifi ve katılım bildirimi. Canlı örnek ve davet metinleri burada.",
     "h1": "Düğün ve davet sitesi", "giris": "Davetli mühre dokunur, zarf açılır. Tarih, yer, program ve katılım bildirimi tek bağlantıda.",
     "sag": foto("/img/konu/davet.webp", "Örnek davet sayfası: keten üstünde, üzerinde D ve A harfleri olan bordo mühürlü krem bir zarf", 1200, 900, False),
     "govde": bolum("Davetli ne görür?", adlar(("Mühürlü zarf", "Baş harflerinizle. Dokununca açılır."), ("Geri sayım ve program", "Karşılama, nikâh, yemek, ilk dans; saatleriyle."), ("Yol tarifi ve takvim", "Mekân haritada açılır, tarih telefonun takvimine eklenir."), ("Katılım bildirimi", "Davetli adını ve kaç kişi geleceğini seçer, cevabı WhatsApp'ınıza hazır mesaj olarak düşer.")))
        + bolum("Davet sitesine yazılacaklar", p("Bize göndermeden önce bu listeyi doldurun, iş bir seferde biter:") + liste("Gelin ve damadın adı, istenirse ailelerin adları", "Tarih, gün ve başlangıç saati", "Mekânın tam adı ve adresi", "Programın saatleri", "Katılım için son gün ve cevapların gideceği numara", "Servis, otopark ya da konaklama bilgisi", "Çocuklu davetliler için not, varsa kıyafet rengi"))
        + bolum("Davet metni örnekleri", metinler(
            ("Sade", "Hayatımızı birleştiriyoruz. Bu mutlu günde sizi de aramızda görmek isteriz."),
            ("Ailelerden", "Çocuklarımızın düğününde sevincimizi paylaşmanızdan onur duyarız."),
            ("Samimi", "Yıllardır \"ne zaman?\" diye soruyordunuz. İşte cevabı. Oynamaya uygun ayakkabıyla bekliyoruz."),
            ("Kına ve nişan", "Büyük günden önce bir akşam bizim. Kınamızı yakarken yanımızda olun.")))
        + bolum("Basılı davetiye de olsun mu?", p("Büyükler elinde kâğıt ister, bu iyi bir gelenek. Çoğu çift az sayıda basılı davetiye bastırıp üstüne sitenin karekodunu koyabilir; geri kalan davetliye bağlantı gider. Yer ya da saat değişirse sitede düzeltilir, basılı olanı yeniden dağıtmak gerekmez.")),
     "sss": [("Nişan, kına, sünnet ya da doğum günü için de olur mu?", "Olur. Program, metin ve süs o güne göre değişir."), ("Cevaplar nerede toplanıyor?", "Doğrudan sizin WhatsApp'ınızda. Sitede davetli bilgisi saklanmaz.")],
     "ilgili": ["/surpriz-sayfa", "/dijital-buket"]},

    {"yol": "/surpriz-sayfa", "ad": "Kişiye özel sürpriz sayfa", "kucuk": "Sürpriz sayfa", "ornek": "/ornek/surpriz", "baslik": "Sevgiliye ve arkadaşa sürpriz web sitesi, doğum günü sayfası | VİTRUDİO",
     "tarif": "Doğum günü, yıl dönümü ya da teşekkür için kişiye özel sürpriz web sayfası: parmakla çevrilen hediye kutusu, fotoğraflar ve mesajınız. Canlı örnek ve hazır mesajlar burada.",
     "h1": "Kişiye özel sürpriz sayfa", "giris": "Adını görür, kutuyu parmağıyla çevirir ve açar. İçinden fotoğraflarınız ve mesajınız çıkar.",
     "sag": foto("/img/konu/surpriz.webp", "Örnek sürpriz sayfa: Ece, iyi ki doğdun yazısının yanında krem kurdeleli bordo kadife hediye kutusu", 1200, 900, False),
     "govde": bolum("Kutunun içinde ne var?", adlar(("Üç hediyeden biri", "Kadife kutu, mühürlü mektup ya da anı kutusu. Hangisi ona yakışıyorsa."), ("Fotoğraflarınız", "Kutu açılınca birlikte çekilmiş kareler çıkar."), ("Mesajınız", "Sizin kelimelerinizle, onun adıyla.")))
        + bolum("Ne zaman gönderilir?", liste("Doğum gününde, gece yarısından bir dakika sonra", "Yıl dönümünde, ilk buluşmanın saatinde", "Mezuniyette ya da yeni işin ilk sabahında", "Uzaktaki birine, sebepsiz bir salı günü"))
        + bolum("Mesaj örnekleri", metinler(
            ("Doğum günü", "Bir yaş daha büyüdün, ama gülüşün aynı. İyi ki doğdun, iyi ki bizimlesin. Bu kutuyu her açtığında yanında olduğumuzu hatırla."),
            ("Yıl dönümü", "Bir yıl önce bugün, geç kaldığın için kızmıştım. Şimdi o gecikmeye bile teşekkür ediyorum. Daha çok yılımız olsun."),
            ("Teşekkür", "O gün aramasaydın bugün burada olmazdım. Sana bunu hiç düzgün söyleyemedim: Teşekkür ederim."))),
     "sss": [("Sayfayı başkası görür mü?", "Bağlantıyı bilen açabilir. Bu yüzden sayfaya adres, telefon gibi özel bilgileri yazmamanızı öneririz."), ("Kaç fotoğraf olur?", "Seçtiğiniz hediyeye göre değişir, sipariş verirken birlikte seçeriz. Daha çok fotoğraf için <a href=\"/#kucuk-paketler\">3B fotoğraf galerisi</a> var: 12 fotoğrafa kadar.")],
     "ilgili": ["/dijital-buket", "/davet-sitesi"]},
    ]

def uret():
    H = sayfalar()
    for h in H: U.ad_dizini[h["yol"]] = (h["ad"], "Fiyat" if "fiyatlari" in h["yol"] else "Küçük paket" if h.get("kucuk") else "Web sitesi")
    for h in H:
        y = h["yol"]; kucuk = h.get("kucuk")
        if kucuk:
            e, f = kucukler()[kucuk]
            fiyat = f'<p class="kn-fiyat">{fiyat_kucuk(kucuk)}</p>'
            kap = f' data-fiyat="{k(e or f)}"' + (f' data-kampanyali="{k(f)}"' if e else "")
            dis = ' data-kampanya="acik"' if e else ""
            dugme = f'<a class="pill" data-wa data-paket="{k(kucuk)}" href="/#iletisim">Sipariş ver</a><a class="link" href="{h["ornek"]}">Canlı örneği aç</a>'
        else:
            fiyat = f'<p class="kn-fiyat">{h["fiyat"]}</p>'; dis = ""
            kap = f' data-fiyat="{k(paketler()[h["paket"]]["fiyat"])}"' if h["paket"] else ""
            dugme = f'<a class="pill" data-wa{f" data-paket=\"{h["paket"]}\"" if h["paket"] else ""} href="/#iletisim">WhatsApp\'tan sor</a><a class="link" href="/#paketler">Paketlere bakın</a>'
        govde = f'''<main id="ana" class="ev kn">
 <header class="kn-acilis"{dis}><div class="kn-yazi"{kap}>
  <h1>{h["h1"]}</h1><p class="kn-giris">{h["giris"]}</p>
  {fiyat}
  <div class="cta">{dugme}</div></div>
  <div class="kn-sag">{h["sag"]}</div></header>
 {h["govde"]}
 {bolum("Sık sorulanlar", sorular(*h["sss"]))}
 <section class="kn-son"><div class="in"><h2>{"Kime hazırlayalım?" if kucuk else "İşletmenizi iki cümleyle yazın."}</h2><p>{"Adını ve günü yazın, gerisini birlikte seçelim." if kucuk else "15 dakika konuşalım, ücretsiz. Site gerekmiyorsa onu da söyleriz."}</p>
  <a class="pill acik" href="/contact">Projenizi Başlatın</a></div></section>
 {U.ilgili(h["ilgili"], "Buradan devam edin")}
</main>'''
        teklif = [{"@type": "Offer", "name": next(a for a, q in paketler().items() if q == t), "price": str(sayi(t["fiyat"])), "priceCurrency": "TRY", "url": SITE + y} for t in h.get("teklif", [])]
        if kucuk: teklif = [{"@type": "Offer", "name": kucuk, "price": str(sayi(kucukler()[kucuk][1])), "priceCurrency": "TRY", "url": SITE + y}]
        v = {"@context": "https://schema.org", "@graph": [
            {"@type": "Service", "@id": f"{SITE}{y}#hizmet", "name": h["ad"], "description": h["tarif"], "url": SITE + y, "serviceType": "Dijital davet ve hediye sayfası" if kucuk else "Web tasarım", "areaServed": {"@type": "Country", "name": "Türkiye"}, "provider": U.STUDYO, "offers": teklif},
            {"@type": "WebPage", "@id": SITE + y, "url": SITE + y, "name": h["h1"], "inLanguage": "tr", "dateModified": GUNCEL[1], "isPartOf": {"@id": f"{SITE}/#site"}, "about": {"@id": f"{SITE}{y}#hizmet"}},
            U.kirinti(("Ana sayfa", "/"), (h["ad"], y))]}
        U.yaz(y, sayfa(y, h["baslik"], h["tarif"], govde, "konu", "/img/paylasim.jpg" if not kucuk else f"/img/konu/{h['ornek'].split('/')[-1]}-paylas.jpg", h["ad"], sinif="kagit", veri=v, gece=False,
            ek_bas=f'\n<link rel="stylesheet" href="/konu.css?v={S}">'))
