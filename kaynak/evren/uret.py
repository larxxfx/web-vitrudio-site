"""Proje Evreni, Deney Atölyesi, Yapay Zekâ Araç Kutusu, Dergi ve İletişim sayfalarını veri dosyalarından üretir.
Kullanım: python3 kaynak/evren/uret.py   (ardından menü, alt bilgi ve site haritası kendiliğinden yenilenir)
Yeni içerik için yalnızca kaynak/evren/veri/*.json düzenlenir; bu dosyaya dokunmak gerekmez."""
import json, os, re, sys, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from html import escape as k
from kabuk import KOK, BURASI, SITE, sayfa, dosya, kaynak_dosya, site_bul
import menu

STUDYO = {"@type": "Organization", "@id": f"{SITE}/#studyo", "name": "VİTRUDİO", "url": f"{SITE}/"}
ad_dizini = {}  # site yolu -> (başlık, tür): ilgili içerik satırları için

def veri(ad):
    y = os.path.join(BURASI, "veri", ad + ".json")
    return json.load(open(y, encoding="utf-8")) if os.path.exists(y) else None

def yaz(yol, html):
    y = dosya(yol)
    os.makedirs(os.path.dirname(y), exist_ok=True)
    open(y, "w", encoding="utf-8").write(html)

def acik_projeler():
    """gizli: true yazılan projeler sitede görünmez; sayfası varsa silinir."""
    P = veri("projeler")["projeler"]
    for p in P:
        y = os.path.join(KOK, "projects", p["slug"] + ".html")
        if p.get("gizli") and os.path.exists(y): os.remove(y)
    return [p for p in P if not p.get("gizli")]

def var(yol):
    """İlgili bağlantı yalnızca sayfası gerçekten varsa gösterilir."""
    return yol in ad_dizini or os.path.exists(dosya(yol))

def baslik_bul(yol):
    if yol in ad_dizini: return ad_dizini[yol]
    s = open(dosya(yol), encoding="utf-8").read()
    h = re.search(r"<h1[^>]*>(.*?)</h1>", s, re.S)
    return (re.sub(r"<[^>]+>", "", h[1]).strip() if h else yol, "İçerik Stüdyosu" if yol.startswith("/content-studio") else "")

def ilgili(liste, baslik="İlgili"):
    s = [(y, *baslik_bul(y)) for y in liste if var(y)]
    if not s: return ""
    return f'''<section class="ev-ilgili"><div class="in">
 <h2>{baslik}</h2>
 <ul class="ev-satirlar">{"".join(f'<li><a href="{y}"><b>{k(a)}</b><span>{k(t)}</span></a></li>' for y, a, t in s)}</ul>
</div></section>'''

def resim(src, g, y, alt="", tembel=True, ek="", boy="(max-width:560px) 70vw, 100vw"):
    """boy: görselin ekranda kapladığı yer. Telefonda bilerek küçük yazılır: üç kat ekranda iki kat görsel yeter, veri yarıya iner. Yanında -k adlı küçüğü varsa (kaynak/kucult.py) telefon onu indirir."""
    kucuk = src[:-5] + "-k.webp"
    y_k = next((y for y in (kaynak_dosya(kucuk, "satis"), kaynak_dosya(kucuk, "akademi")) if os.path.exists(y)), None)
    if y_k:
        from PIL import Image
        buyuk = src[:-5] + "-b.webp"; y_b = next((y for y in (kaynak_dosya(buyuk, "satis"), kaynak_dosya(buyuk, "akademi")) if os.path.exists(y)), None)  # geniş ve keskin ekranlar için
        ek += f' srcset="{kucuk} {Image.open(y_k).width}w, {src} {g}w{f", {buyuk} {Image.open(y_b).width}w" if y_b else ""}" sizes="{boy}"'
    return f'<img src="{src}" width="{g}" height="{y}" alt="{k(alt)}"{" loading=\"lazy\"" if tembel else " fetchpriority=\"high\""} decoding="async"{ek}>'

def kirinti(*adim):
    return {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": a, "item": SITE + y} for i, (a, y) in enumerate(adim)]}

# ---------------------------------------------------------------- Proje Evreni
def paylas(p): return f"/img/evren/paylas-{p['slug']}.jpg"

def tablo(p, bicim, tembel=True):
    """Projenin gerçek ekranları, düz marka rengi üstünde. Görseli olmayan projede yalnızca adı yazar: sahte ekran üretilmez."""
    e = p.get("tablo")
    if not e:
        return f'<div class="ev-tablo {bicim} pr-{p["slug"]} yazi"><b>{k(p["ad"])}</b><span>Görselleri hazırlanıyor</span></div>'
    if bicim == "enli":  # ayrıntı sayfasında ekranlar dokununca büyür
        ic = "".join(f'<button type="button" data-buyuk="{e[c]["dosya"]}" aria-label="Büyüt: {k(e[c]["alt"])}">{resim(e[c]["dosya"], e[c]["g"], e[c]["y"], e[c]["alt"], tembel, boy="(max-width:560px) 62vw, (max-width:820px) 72vw, 882px" if c == "pc" else "(max-width:820px) 24vw, 290px")}</button>' for c in ("pc", "tel"))
        return f'<div class="ev-tablo {bicim} pr-{p["slug"]}">{ic}</div>'
    sahne = f"/img/proje/{p['slug']}2.webp"  # Blender'da çekilen masa sahnesi (kaynak/satis3b/hizmet3.py p-<ad>); ekrandaki site gerçek görüntüdür
    if os.path.exists(kaynak_dosya(sahne, "satis")): return f'<div class="ev-tablo sahne3b">{resim(sahne, 1120, 1320, "", tembel, "", "(max-width:899px) 100vw, 57vw")}</div>'
    ic = resim(e["pc"]["dosya"], e["pc"]["g"], e["pc"]["y"], "", tembel, ' class="pc"', "(max-width:560px) 62vw, (max-width:820px) 96vw, min(56vw, 705px)")
    ic += resim(e["tel"]["dosya"], e["tel"]["g"], e["tel"]["y"], "", tembel, ' class="tel"', "(max-width:560px) 33vw, (max-width:820px) 36vw, 280px")
    return f'<div class="ev-tablo {bicim} pr-{p["slug"]}">{ic}</div>'

def projeler():
    P = acik_projeler()
    dizin = "".join(f'<li><a href="#{p["slug"]}"><b>{k(p["ad"])}</b><span>{k(p["tur"])}</span></a></li>' for p in P)
    bloklar = "".join(f'''
   <article class="ev-blok" id="{p["slug"]}" data-sira="{i}">
    <a class="ev-blok-gorsel" href="/projects/{p["slug"]}" tabindex="-1" aria-hidden="true">{tablo(p, "kucuk")}</a>
    <h2><a href="/projects/{p["slug"]}">{k(p["ad"])}</a></h2>
    <p class="ev-tur">{k(p["tur"])}</p>
    <p class="ev-durum">Durum: <b>{k(p["durum"])}</b></p>
    <a class="pill acik" href="/projects/{p["slug"]}" aria-label="Projeyi aç: {k(p["ad"])}">Projeyi aç</a>
   </article>''' for i, p in enumerate(P))
    sahne = "".join(f'<div class="ev-kare{" ust" if i == 0 else ""}">{tablo(p, "sahnede", tembel=i > 0)}</div>' for i, p in enumerate(P))
    govde = f'''<main id="ana" class="ev">
 <div class="ev-kosu">
  <div class="ev-sol">
   <header class="ev-blok ev-acilis">
    <h1>Proje Evreni</h1>
    <p>Kendi projelerimiz ve markalarımız.</p>
    <ol class="ev-dizin">{dizin}</ol>
    <a class="ev-kaydir" href="#{P[0]["slug"]}">Projeleri tek tek görün<i aria-hidden="true"></i></a>
   </header>{bloklar}
  </div>
  <div class="ev-sag" aria-hidden="true"><div class="ev-sahne">{sahne}</div></div>
 </div>
</main>'''
    v = {"@context": "https://schema.org", "@graph": [
        {"@type": "CollectionPage", "@id": f"{SITE}/projects", "url": f"{SITE}/projects", "name": "Proje Evreni", "inLanguage": "tr", "publisher": STUDYO,
         "mainEntity": {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": p["ad"], "url": f"{SITE}/projects/{p['slug']}"} for i, p in enumerate(P)]}},
        kirinti(("Ana sayfa", "/"), ("Proje Evreni", "/projects"))]}
    yaz("/projects", sayfa("/projects", "Proje Evreni: projelerimiz ve markalarımız | VİTRUDİO",
        f"VİTRUDİO'nun kendi projeleri: {', '.join(p['ad'] for p in P[:-1])} ve {P[-1]['ad']}. Durumları, hikâyeleri ve ekranları.",
        govde, "projects", "/img/evren/paylas-projects.jpg", "VİTRUDİO projelerinin ekranları", veri=v, ek_bas='\n<link rel="stylesheet" href="/satis.css?v=11">'))
    for i, p in enumerate(P): proje(p, P[(i + 1) % len(P)])

def proje(p, sonra):
    y = f"/projects/{p['slug']}"
    b = p.get("baglanti")
    kunye = [("Kategori", k(p["kategori"])), ("Durum", k(p["durum"]))]
    if p["teknoloji"]: kunye.append(("Kullanılan teknolojiler", k(", ".join(p["teknoloji"]))))
    if b: kunye.append(("Adres", f'<a href="{b["adres"]}" target="_blank" rel="noopener">{k(b["ad"])}<span class="gizli"> (yeni sekmede açılır)</span></a>'))
    hikaye = "".join(f"<h2>{k(h)}</h2>" + "".join(f"<p>{k(x)}</p>" for x in ps) for h, ps in p["hikaye"])
    ekran = ""
    if p["ekranlar"]:
        ekran = f'''<section class="ev-ekranlar"><div class="in">
 <h2>Daha yakından</h2>
 <div class="ev-ekran-dizi">{"".join(f'<figure class="ev-ekran {"" if e["bicim"] == "genis" else e["bicim"]}"><button type="button" data-buyuk="{e["dosya"]}" aria-label="Büyüt: {k(e["alt"])}">{resim(e["dosya"], e["g"], e["y"], e["alt"], boy="(max-width:560px) 62vw, (max-width:820px) 95vw, " + ("1194px" if e["bicim"] == "genis" else "590px"))}</button></figure>' for e in p["ekranlar"])}</div>
</div></section>'''
    govde = f'''<main id="ana" class="ev">
 <div class="in ev-pbas">
  <p class="ev-yol"><a href="/projects">Proje Evreni</a></p>
  <div class="ev-iki"><h1>{k(p["ad"])}</h1><p class="ev-ozet">{k(p["ozet"])}</p></div>
 </div>
 <div class="ev-kapak">{tablo(p, "enli", False)}</div>
 {f'<p class="in ev-not">{k(p["ekranNot"])}</p>' if p.get("ekranNot") else ""}
 <div class="in ev-govde">
  <div><dl class="ev-kunye">{"".join(f"<div><dt>{a}</dt><dd>{d}</dd></div>" for a, d in kunye)}</dl>
   {f'<div><a class="pill acik" href="{b["adres"]}" target="_blank" rel="noopener" aria-label="{k(p["ad"])}: {b["dugme"]} (yeni sekmede açılır)">{b["dugme"]}</a></div>' if b else ""}</div>
  <div class="ev-hikaye">{hikaye}</div>
 </div>
 {ekran}
 {ilgili(p["ilgili"])}
 <a class="ev-sonraki" href="/projects/{sonra["slug"]}"><div class="ev-sonraki-ad"><span>Sıradaki proje</span><b>{k(sonra["ad"])}</b></div>{tablo(sonra, "sahnede")}</a>
</main>'''
    v = {"@context": "https://schema.org", "@graph": [
        {"@type": "CreativeWork", "@id": SITE + y, "url": SITE + y, "name": p["ad"], "headline": f"{p['ad']}: {p['tur']}", "description": p["ozet"], "image": SITE + paylas(p), "inLanguage": "tr", "creator": STUDYO, **({"sameAs": b["adres"]} if b else {})},
        kirinti(("Ana sayfa", "/"), ("Proje Evreni", "/projects"), (p["ad"], y))]}
    bos = not p.get("tablo")
    yaz(y, sayfa(y, f"{p['ad']}: {p['tur']} | VİTRUDİO", p["ozet"], govde, "projects", paylas(p), f"{p['ad']} ekranları", veri=v, tur="article", noindex=bos, ek_bas='\n<link rel="stylesheet" href="/satis.css?v=11">'))

# ---------------------------------------------------------------- İletişim
def iletisim():
    turler = ["Web sitesi", "Küçük paket", "Marka kimliği", "İçerik ve video", "Yapay zekâ projesi", "Başka bir konu"]
    deger = {"Web sitesi": "bir web sitesi", "Küçük paket": "küçük paketler", "Marka kimliği": "marka kimliği", "İçerik ve video": "içerik ve video", "Yapay zekâ projesi": "bir yapay zekâ projesi", "Başka bir konu": "bir konu"}
    govde = f'''<main id="ana" class="ev">
 <div class="in il-bas"><h1>İletişim</h1><p>Ne yapmak istediğinizi birkaç cümleyle yazın. İlk görüşme 15 dakika ve ücretsiz.</p></div>
 <div class="in ev-yazici il-form">
  <div class="il-alanlar">
   <fieldset><legend>Konu</legend>
    <div class="il-secim">{"".join(f'<label><input type="radio" name="tur" value="{deger[t]}"{" checked" if i == 0 else ""}><span>{t}</span></label>' for i, t in enumerate(turler))}</div>
   </fieldset>
   <label class="il-ad" for="c-ad">Adınız ya da işletmeniz</label>
   <input class="il-kutu" id="c-ad" name="ad" type="text" autocomplete="organization" maxlength="80">
   <label class="il-ad" for="c-not">Aklınızdaki iş</label>
   <textarea class="il-kutu" id="c-not" name="not" maxlength="900" placeholder="Örneğin: Kafem için menüsü ve WhatsApp düğmesi olan bir site istiyorum."></textarea>
  </div>
  <figure class="il-mektup"><picture><source media="(max-width:899.98px)" srcset="/img/iletisim/mektup2-d.webp 900w, /img/iletisim/mektup2-d-b.webp 1500w" sizes="100vw" width="900" height="760"><img src="/img/iletisim/mektup2.webp" srcset="/img/iletisim/mektup2-k.webp 720w, /img/iletisim/mektup2.webp 1150w, /img/iletisim/mektup2-b.webp 1900w" sizes="(max-width:1240px) 42vw, 520px" width="1150" height="1500" alt="Ceviz masada bordo deri sumenin üstünde mektup kâğıdı, dolma kalem ve mühürlü bir zarf" fetchpriority="high" decoding="async"></picture>
   <div class="il-kagit" aria-hidden="true"><p>Merhaba, bir web sitesi hakkında görüşmek istiyorum.</p></div>
   <figcaption>Mesajınız siz yazdıkça burada oluşur.</figcaption></figure>
  <div class="il-gonder"><div><a class="pill" data-ac="whatsapp" data-wa href="https://wa.me/905010683308" target="_blank" rel="noopener">WhatsApp'ta aç</a><a class="pill il-ikinci" data-ac="eposta" data-ep href="mailto:vitrudio@gmail.com">E-posta olarak aç</a></div>
   <p>Mesaj kendi WhatsApp ya da e-posta uygulamanızda hazır açılır, göndermek size kalır. Bu sayfa yazdıklarınızı kaydetmez.</p></div>
 </div>
 <section class="in il-kanallar" aria-label="Doğrudan ulaşın"><dl>
   <div><dt>WhatsApp</dt><dd><a data-wa href="https://wa.me/905010683308" data-k="whatsapp"></a></dd></div>
   <div><dt>E-posta</dt><dd><a data-ep href="mailto:vitrudio@gmail.com" data-k="eposta"></a></dd></div>
   <div><dt>Instagram</dt><dd><a data-ig href="https://www.instagram.com/vitrudio/" target="_blank" rel="noopener me" data-k="instagram"></a></dd></div>
   <div><dt>YouTube</dt><dd><a data-yt href="https://www.youtube.com/@vitrudio.studio" target="_blank" rel="noopener me" data-k="youtube"></a></dd></div>
  </dl>
  <p>Fiyatları mı merak ediyorsunuz? <a class="link" href="/#paketler">Paketlere bakın</a></p></section>
</main>'''
    v = {"@context": "https://schema.org", "@graph": [
        {"@type": "ContactPage", "@id": f"{SITE}/contact", "url": f"{SITE}/contact", "name": "İletişim", "inLanguage": "tr", "about": STUDYO},
        kirinti(("Ana sayfa", "/"), ("İletişim", "/contact"))]}
    yaz("/contact", sayfa("/contact", "İletişim: proje başvurusu ve iletişim | VİTRUDİO", "VİTRUDİO'ya WhatsApp, e-posta, Instagram ve YouTube'dan ulaşın. Projenizi birkaç cümleyle yazın, mesajınız hazır açılsın.",
        govde, "contact", "/img/evren/paylas-contact.jpg", "Kâğıt ve dolma kalem", sinif="kagit", veri=v, gece=False,
        ek_bas='\n<link rel="stylesheet" href="/satis.css?v=11">\n<script src="/iletisim.js?v=1" defer></script>'))

if __name__ == "__main__":
    for p in acik_projeler(): ad_dizini[f"/projects/{p['slug']}"] = (p["ad"], p["tur"])
    try:
        import bolumler_ek  # Dergi, Toolbox ve Deney Atölyesi üreteçleri
        bolumler_ek.dizin(ad_dizini)
    except ImportError: bolumler_ek = None
    projeler(); iletisim()
    if bolumler_ek: bolumler_ek.uret()
    import hizmetler, konular, akademi, katalog  # satış sitesinin Hizmetler ve konu sayfaları, Academy'nin ana sayfası
    hizmetler.uret(); konular.uret(); akademi.uret(); katalog.uret()
    menu.yenile(); menu.yenile()  # ikincisi: yeni açılan bölümler bütün menülere yansısın
