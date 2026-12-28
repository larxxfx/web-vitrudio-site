"""Satış sitesinin Hizmetler sayfası. uret.py çağırır.
Fiyat ve teslim süresi ana sayfadaki paket kartlarından okunur; burada ayrıca yazılmaz. Görseller kendi projelerimizin gerçek ekranlarıdır."""
import os, re
from html import escape as k
from kabuk import KOK, SITE, sayfa
import __main__ as U

SATIS_CSS = '\n<link rel="stylesheet" href="/satis.css?v=11">'  # 3B sahnelerin görünümü; değişince sayıyı uret.py ve index.html ile birlikte artırın

def paketler():
    ana = open(os.path.join(KOK, "index.html"), encoding="utf-8").read()
    return {a: (f, t) for a, f, t in re.findall(r'class="pack[^>]*data-ad="([^"]+)" data-fiyat="([^"]+)".*?<dt>Teslim</dt><dd>([^<]+)</dd>', ana, re.S)}

HIZMETLER = [
    {"id": "web-tasarim", "soz": "Dükkânınız internette de açık.", "kisa": "Menü, saatler, konum ve WhatsApp düğmesi tek sayfada.", "gorsel": ("sise2", "Gün ışığında ceviz bir masada KAROLIVIA zeytinyağı şişesi, yanında aynı şişeyi gösteren KAROLIVIA sitesi açık bir dizüstü bilgisayar"),
     "ad": "Web tasarım", "ozet": "İşletmenizi tek adreste anlatan, telefonda hızlı açılan site.",
     "yazi": "Müşteri menünüzü ya da hizmet listenizi, çalışma saatlerinizi ve yerinizi ilk bakışta bulur, tek dokunuşla size yazar. Her site işletmenize göre sıfırdan tasarlanır.",
     "liste": ["Hizmet ya da menü listesi, fiyatlarla", "Çalışma saatleri, harita konumu ve fotoğraf galerisi", "WhatsApp, arama ve Instagram düğmeleri", "Alan adını bağlama ve yayına alma"],
     "paket": ["Vitrin", "Marka"], "ornek": ("karolivia", "KAROLIVIA", "Zeytinyağı markamızın tanıtım ve sipariş sayfası")},
    {"id": "e-ticaret", "soz": "Ürünleriniz tek vitrinde.", "kisa": "Müşteri beğenir, Shopier ya da Instagram sayfanızdan alır.", "gorsel": ("kutu2", "Açık bir kargo kutusunda, bordo kâğıt kırpıklarının üstünde iki deri kılıf, yanında aynı kılıfları gösteren CASE DE LUEVRA sitesi açık bir telefon"),
     "ad": "E-ticaret çözümleri", "ozet": "Shopier ve Instagram satıcıları için markanıza yakışan bir vitrin.",
     "yazi": "Ürünleriniz koleksiyon sayfalarında düzenli durur, müşteri beğendiği ürünün satış sayfasına geçer. Ödeme ve kargo kullandığınız satış sitesinde kalır; ayrı bir ödeme sistemi kurmanız gerekmez.",
     "liste": ["100 ürüne kadar koleksiyon sayfaları", "Her ürün Shopier ya da Instagram sayfasına bağlanır", "Kargo duyurusu ve sipariş adımları", "Ödeme, teslimat, iade ve KVKK sayfaları (metinler işletmeden)"],
     "paket": ["Katalog", "Marka"], "ornek": ("luevra", "CASE DE LUEVRA", "Shopier'den satış yapan kılıf markası")},
    {"id": "ozel-yazilim", "soz": "Randevu defteriniz telefonda.", "kisa": "Randevu, sipariş ya da takip: sizin işinize göre yazılır.", "gorsel": ("berber2", "Kapalı bordo bir randevu defterinin üstünde ROVETA uygulaması açık bir telefon, yanında berber makası ve tarak"),
     "ad": "Özel yazılım geliştirme", "ozet": "Hazır programın yetmediği yerde, sizin işinize göre yazılan uygulama.",
     "yazi": "Randevu, takip ya da yönetim ekranı: önce işinizin nasıl yürüdüğünü konuşur, sonra yalnızca ihtiyaç duyduğunuz ekranları kurarız. Telefonda ve bilgisayarda tarayıcıdan açılır, mağazadan indirmek gerekmez.",
     "liste": ["Randevu ve rezervasyon ekranları", "Müşteri, sipariş ya da çalışma takibi", "Yetkiye göre açılan yönetim paneli", "Kapsam, tarih ve fiyat işe başlamadan yazılı"],
     "ornek": ("roveta", "ROVETA", "Müşterinin randevusunu kendisi aldığı berber platformumuz")},
    {"id": "yapay-zeka", "soz": "Tekrarlayan işi o yapsın, siz onaylayın.", "kisa": "Son karar her zaman sizde.", "gorsel": ("muhur2", "Bordo keten üstünde sıraya dizilmiş, mumla mühürlenmiş mektuplar; en öndeki henüz mühürsüz, yanında pirinç bir mühür"),
     "ad": "Yapay zekâ ve otomasyon", "ozet": "Tekrarlayan işi yazılım yapar, son karar sizde kalır.",
     "yazi": "Yapay zekâyı bir gösteri olarak değil, belli bir işi hafifletmek için bağlarız. Modelin cevabını kod denetler, önemli adımlar sizin onayınızı bekler.",
     "liste": ["Uygulamanıza bağlanan yapay zekâ özellikleri", "Tekrarlayan işler için otomatik adımlar", "Onay bekleyen işleri toplayan tek ekran", "Neyi yapabildiği ve nerede yanıldığı ölçülmüş olarak"],
     "ornek": ("cizhocam", "ÇİZ HOCAM", "Sorunun üstüne çizerek anlatan eğitim uygulamamız"), "ek": ("/experiments/291-soru", "291 soruluk denememizin sonuçları")},
]

def fiyat(h, P):
    """Görünen satır: ilk paketin fiyatı ve süresi. Öteki paket ve kapsam açılır bölümde."""
    if not h.get("paket"): return '<p class="hz3-fiyat">Fiyat işin kapsamına göre<span>Yazılı teklif, ilk görüşme ücretsiz</span></p>'
    a = h["paket"][0]; return f'<p class="hz3-fiyat">{k(P[a][0])}<span>{k(a)} paketi, {k(P[a][1])}</span></p>'

def ayrinti(h, P):
    ek = "".join(f"<li>{k(a)} paketi: {k(P[a][0])}, {k(P[a][1])}</li>" for a in h.get("paket", [])[1:])
    s, ad, tarif = h["ornek"]
    return f'''<details class="hz3-ic"><summary>Neler var?</summary><ul>{"".join(f"<li>{k(x)}</li>" for x in h["liste"])}{ek}</ul>
    <p>Gerçek örnek: <a class="hz-alt" href="/projects/{s}">{k(ad)}</a></p></details>'''

def uret():
    P = paketler()
    blok = ""
    for i, h in enumerate(HIZMETLER):
        g, alt = h["gorsel"]
        blok += f'''
 <section class="hz3" id="{h["id"]}">
  <figure><img src="/img/h2/{g}.webp" srcset="/img/h2/{g}-k.webp 800w, /img/h2/{g}.webp 1600w, /img/h2/{g}-b.webp 2400w" sizes="(max-width:899px) 100vw, 60vw" width="1600" height="1200" alt="{k(alt)}" {'fetchpriority="high"' if i == 0 else 'loading="lazy"'} decoding="async"></figure>
  <div class="hz3-yazi"><h2><span>{k(h["ad"])}</span>{k(h["soz"])}</h2><p>{k(h["kisa"])}</p>
   {fiyat(h, P)}
   <a class="pill" href="/contact" aria-label="Projenizi Başlatın: {k(h["ad"])}">Projenizi Başlatın</a>
   {ayrinti(h, P)}</div>
 </section>'''
    govde = f'''<main id="ana" class="ev">
 <div class="in hz3-giris"><h1>Hizmetler</h1><p>İşletmenizin internette ihtiyacı olan dört iş.</p></div>{blok}
 <section class="in hz-kucuk"><h2>Daha küçük işler de var.</h2>
  <a class="link" href="/#kucuk-paketler">Küçük paketleri görün</a></section>
 <section class="nt"><picture><source media="(max-width:899.98px)" srcset="/img/h2/not2-d.webp 900w, /img/h2/not2-d-1400.webp 1400w" sizes="100vw" width="1400" height="1400"><img src="/img/h2/not2-1200.webp" srcset="/img/h2/not2-1200.webp 1200w, /img/h2/not2-2000.webp 2000w, /img/h2/not2-2880.webp 2880w, /img/h2/not2-3840.webp 3840w" sizes="100vw" width="3840" height="1728" loading="lazy" decoding="async" alt="Gün ışığında keten örtüde açık bir defter, dolma kalem ve köpüklü Türk kahvesi. Sol sayfada bir kafe sitesinin çizimi, sağ sayfada el yazısıyla: Merhaba, küçük bir kafem var. Menü, fotoğraflar ve yol tarifi olan bir site istiyorum."></picture>
  <div class="nt-yazi"><h2>Aklınızdakini birkaç cümleyle yazın.</h2><p>15 dakika konuşalım, ücretsiz.</p>
  <div class="cta"><a class="pill" href="/contact">Projenizi Başlatın</a><a class="link" data-wa href="/#iletisim">WhatsApp'tan yazın</a></div></div></section>
</main>'''
    y = "/hizmetler"
    v = {"@context": "https://schema.org", "@graph": [
        {"@type": "CollectionPage", "@id": SITE + y, "url": SITE + y, "name": "Hizmetler", "inLanguage": "tr", "publisher": U.STUDYO,
         "mainEntity": {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": n + 1, "item": {"@type": "Service", "name": h["ad"], "description": h["ozet"], "url": f"{SITE}{y}#{h['id']}", "provider": U.STUDYO}} for n, h in enumerate(HIZMETLER)]}},
        U.kirinti(("Ana sayfa", "/"), ("Hizmetler", y))]}
    U.yaz(y, sayfa(y, "Web tasarım, e-ticaret, özel yazılım ve yapay zekâ hizmetleri | VİTRUDİO",
        f"İşletmeler için web sitesi, e-ticaret vitrini, özel yazılım ve yapay zekâ otomasyonu. Web siteleri {P['Vitrin'][0]}'den başlar, her hizmetin gerçek bir örneği var.",
        govde, "hizmetler", "/img/paylasim.jpg", "VİTRUDİO logosu", sinif="kagit", veri=v, gece=False, ek_bas=SATIS_CSS))
