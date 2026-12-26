"""Satış sitesinin Hizmetler sayfası. uret.py çağırır.
Fiyat ve teslim süresi ana sayfadaki paket kartlarından okunur; burada ayrıca yazılmaz. Görseller kendi projelerimizin gerçek ekranlarıdır."""
import os, re
from html import escape as k
from kabuk import KOK, SITE, sayfa
import __main__ as U

def paketler():
    ana = open(os.path.join(KOK, "index.html"), encoding="utf-8").read()
    return {a: (f, t) for a, f, t in re.findall(r'class="pack[^>]*data-ad="([^"]+)" data-fiyat="([^"]+)".*?<dt>Teslim</dt><dd>([^<]+)</dd>', ana, re.S)}

HIZMETLER = [
    {"id": "web-tasarim", "ad": "Web tasarım", "ozet": "İşletmenizi tek adreste anlatan, telefonda hızlı açılan site.",
     "yazi": "Müşteri menünüzü ya da hizmet listenizi, çalışma saatlerinizi ve yerinizi ilk bakışta bulur, tek dokunuşla size yazar. Her site işletmenize göre sıfırdan tasarlanır.",
     "liste": ["Hizmet ya da menü listesi, fiyatlarla", "Çalışma saatleri, harita konumu ve fotoğraf galerisi", "WhatsApp, arama ve Instagram düğmeleri", "Alan adını bağlama ve yayına alma"],
     "paket": ["Vitrin", "Marka"], "ornek": ("karolivia", "KAROLIVIA", "Zeytinyağı markamızın tanıtım ve sipariş sayfası")},
    {"id": "e-ticaret", "ad": "E-ticaret çözümleri", "ozet": "Shopier ve Instagram satıcıları için markanıza yakışan bir vitrin.",
     "yazi": "Ürünleriniz koleksiyon sayfalarında düzenli durur, müşteri beğendiği ürünün satış sayfasına geçer. Ödeme ve kargo kullandığınız satış sitesinde kalır; ayrı bir ödeme sistemi kurmanız gerekmez.",
     "liste": ["100 ürüne kadar koleksiyon sayfaları", "Her ürün Shopier ya da Instagram sayfasına bağlanır", "Kargo duyurusu ve sipariş adımları", "Ödeme, teslimat, iade ve KVKK sayfaları (metinler işletmeden)"],
     "paket": ["Katalog", "Marka"], "ornek": ("luevra", "CASE DE LUEVRA", "Shopier'den satış yapan kılıf markası")},
    {"id": "ozel-yazilim", "ad": "Özel yazılım geliştirme", "ozet": "Hazır programın yetmediği yerde, sizin işinize göre yazılan uygulama.",
     "yazi": "Randevu, takip ya da yönetim ekranı: önce işinizin nasıl yürüdüğünü konuşur, sonra yalnızca ihtiyaç duyduğunuz ekranları kurarız. Telefonda ve bilgisayarda tarayıcıdan açılır, mağazadan indirmek gerekmez.",
     "liste": ["Randevu ve rezervasyon ekranları", "Müşteri, sipariş ya da çalışma takibi", "Yetkiye göre açılan yönetim paneli", "Kapsam, tarih ve fiyat işe başlamadan yazılı"],
     "ornek": ("roveta", "ROVETA", "Müşterinin randevusunu kendisi aldığı berber platformumuz")},
    {"id": "yapay-zeka", "ad": "Yapay zekâ ve otomasyon", "ozet": "Tekrarlayan işi yazılım yapar, son karar sizde kalır.",
     "yazi": "Yapay zekâyı bir gösteri olarak değil, belli bir işi hafifletmek için bağlarız. Modelin cevabını kod denetler, önemli adımlar sizin onayınızı bekler.",
     "liste": ["Uygulamanıza bağlanan yapay zekâ özellikleri", "Tekrarlayan işler için otomatik adımlar", "Onay bekleyen işleri toplayan tek ekran", "Neyi yapabildiği ve nerede yanıldığı ölçülmüş olarak"],
     "ornek": ("cizhocam", "ÇİZ HOCAM", "Sorunun üstüne çizerek anlatan eğitim uygulamamız"), "ek": ("/experiments/291-soru", "291 soruluk denememizin sonuçları")},
]

def fiyat(h, P):
    if not h.get("paket"):
        return '<dl class="hz-fiyat"><div><dt>Fiyat</dt><dd>İşin kapsamına göre yazılı teklif</dd></div><div><dt>İlk görüşme</dt><dd>15 dakika, ücretsiz</dd></div></dl>'
    return '<dl class="hz-fiyat">' + "".join(f"<div><dt>{k(a)} paketi</dt><dd>{k(P[a][0])}<span>{k(P[a][1])}</span></dd></div>" for a in h["paket"]) + "</dl>"

def uret():
    P = paketler()
    dizin = "".join(f'<li><a href="#{h["id"]}"><b>{k(h["ad"])}</b><span>{k(h["ozet"])}</span></a></li>' for h in HIZMETLER)
    blok = ""
    for h in HIZMETLER:
        s, ad, tarif = h["ornek"]
        g = U.resim(f"/img/v3/{s}-pc.webp", 1536, 1024, f"{ad} ekranı", boy="(max-width:900px) 92vw, 640px")
        ek = f'<p class="ev-not"><a class="hz-alt" href="{h["ek"][0]}">{k(h["ek"][1])}</a></p>' if h.get("ek") and U.var(h["ek"][0]) else ""
        paket = '<a class="link" href="/#paketler">Paketin içindekiler</a>' if h.get("paket") else ""
        blok += f'''
 <section class="hz" id="{h["id"]}"><div class="in">
  <div class="hz-yazi"><h2>{k(h["ad"])}</h2><p class="hz-on">{k(h["yazi"])}</p>
   <ul class="ev-liste">{"".join(f"<li>{k(x)}</li>" for x in h["liste"])}</ul>
   {fiyat(h, P)}
   <div class="hz-dugme"><a class="pill" href="/contact" aria-label="Projenizi Başlatın: {k(h["ad"])}">Projenizi Başlatın</a>{paket}</div>{ek}</div>
  <figure class="hz-ornek"><a href="/projects/{s}">{g}</a><figcaption><b>{k(ad)}:</b> {k(tarif)}. <a class="hz-alt" href="/projects/{s}">Projeyi inceleyin</a></figcaption></figure>
 </div></section>'''
    govde = f'''<main id="ana" class="ev">
 <div class="in ev-giris ev-iki"><h1>Hizmetler</h1><p>Dört iş yapıyoruz. Her birinin yanında kendi geliştirdiğimiz gerçek bir proje duruyor.</p></div>
 <nav class="in hz-dizin" aria-label="Hizmetler"><ul class="ev-satirlar">{dizin}</ul></nav>{blok}
 <section class="in hz-kucuk"><h2>Daha küçük işler de var.</h2>
  <p>Marka kimliği, kısa video, düğün ve davet sitesi, sürpriz sayfa ve kişisel panel için küçük paketlere bakın.</p>
  <a class="link" href="/#kucuk-paketler">Küçük paketleri görün</a></section>
 <section class="hz-son"><div class="in center"><h2>Aklınızdakini birkaç cümleyle yazın.</h2><p>Kapsamı, fiyatı ve tarihi 15 dakikalık ücretsiz görüşmede netleştirelim.</p>
  <div class="cta"><a class="pill acik" href="/contact">Projenizi Başlatın</a><a class="link acik-link" data-wa href="/#iletisim">WhatsApp'tan yazın</a></div></div></section>
</main>'''
    y = "/hizmetler"
    v = {"@context": "https://schema.org", "@graph": [
        {"@type": "CollectionPage", "@id": SITE + y, "url": SITE + y, "name": "Hizmetler", "inLanguage": "tr", "publisher": U.STUDYO,
         "mainEntity": {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": n + 1, "item": {"@type": "Service", "name": h["ad"], "description": h["ozet"], "url": f"{SITE}{y}#{h['id']}", "provider": U.STUDYO}} for n, h in enumerate(HIZMETLER)]}},
        U.kirinti(("Ana sayfa", "/"), ("Hizmetler", y))]}
    U.yaz(y, sayfa(y, "Web tasarım, e-ticaret, özel yazılım ve yapay zekâ hizmetleri | VİTRUDİO",
        f"İşletmeler için web sitesi, e-ticaret vitrini, özel yazılım ve yapay zekâ otomasyonu. Web siteleri {P['Vitrin'][0]}'den başlar, her hizmetin gerçek bir örneği var.",
        govde, "hizmetler", "/img/paylasim.jpg", "VİTRUDİO logosu", sinif="kagit", veri=v, gece=False))
