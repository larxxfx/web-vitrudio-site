"""Araçlar: ahşap kart kataloğu dolabı. uret.py -> bolumler_ek.uret() çağırır.
Her araç bir çekmecedir. Çekmeceye basınca aracın kartı yerinde açılır (academy/dolap/dolap.js); kartın yazısı aracın kendi sayfasındadır,
JavaScript'siz tarayıcı ve arama motoru onu düz sayfa olarak görür. İçerik veri/araclar.json, görünüm academy/dolap/dolap.css.
Dolabın çizimi Blender'da: DOLAP.md. Eski liste düzeni bolumler_ek.py içindeki araclar() ve arac() işlevlerinde durur."""
from html import escape as k
from kabuk import SITE, sayfa
import bolumler_ek as B
import __main__ as U

CV = "?v=5"  # dolabın sayfa görüntüsü yeniden çizilince artırın
S = "5"  # dolap.css ya da dolap.js değişince artırın
EK = f'\n<link rel="preload" href="/font/instrument-serif-latin-normal.woff2" as="font" type="font/woff2" crossorigin>\n<link rel="stylesheet" href="/dolap/dolap.css?v={S}">\n<script src="/dolap/dolap.js?v={S}" defer></script>'
G = "/img/dolap/"
KISA = {"asistan": "Asistan", "gorsel": "Görsel", "video": "Video", "kod": "Kod", "otomasyon": "Otomasyon", "ses": "Ses", "tasarim": "Tasarım", "arastirma": "Araştırma"}
KOD = ("github-copilot", "workers-ai", "whisper", "blender")  # örneği kod olan araçlar
YENI = '<span class="gizli"> (yeni sekmede açılır)</span>'

def dolap(V, h1=True):
    K = V["kategoriler"]; sira = list(K); A = sorted(V["araclar"], key=lambda a: sira.index(a["kategori"]))
    g = "".join(f'<li data-ara="{B.ara(a["ad"], a["uretici"], a["ozet"], K[a["kategori"]], *a["kullanim"])}" data-kategori="{a["kategori"]}"><a href="/toolbox/{a["slug"]}"><span lang="en" translate="no">{k(a["ad"])}</span></a></li>' for a in A)
    dugme = '<button type="button" data-kat="" aria-pressed="true">Tümü</button>' + "".join(f'<button type="button" data-kat="{i}" aria-pressed="false">{KISA[i]}</button>' for i in K if any(a["kategori"] == i for a in A))
    b = "h1" if h1 else "p"
    return f'''<section class="dl-sahne" aria-label="Araç dolabı">
  <div class="dl-dolap">
   <picture><source media="(min-width:1000px) and (min-aspect-ratio:5/4)" srcset="{G}yatay-k.webp{CV} 2000w, {G}yatay.webp{CV} 3360w, {G}yatay-b.webp{CV} 5400w" sizes="max(141vw,200vh)"><source media="(min-width:560px)" srcset="{G}tablet.webp{CV} 1400w, {G}tablet-b.webp{CV} 2200w" sizes="100vw"><img src="{G}dikey.webp{CV}" width="1320" height="4514" alt="" fetchpriority="high"></picture>
   <div class="dl-friz"><{b} class="dl-ad">Araçlar</{b}>
    <div class="dl-suz" hidden><label class="dl-ara"><span class="gizli">Araçlarda ara</span><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6.5"/><path d="m15.5 15.5 5 5"/></svg><input type="search" placeholder="Ne yapacaksınız?" autocomplete="off" enterkeyhint="search"></label>
    <div class="dl-katlar" role="group" aria-label="Kategori">{dugme}</div></div>
    <p class="gizli" role="status" data-sayac></p><p class="dl-bos" hidden>Buna uyan araç yok. <button type="button" data-temizle>Temizle</button></p></div>
   <ul class="dl-gozler">{g}<li class="dl-son"><button type="button" data-karsilastir hidden>Karşılaştır</button></li></ul>
  </div>
 </section>
 <p class="dl-not">Reklam ve ortaklık bağlantısı yok. Bilgiler araçların kendi sayfalarından.</p>'''

def kart(a, V):
    K = V["kategoriler"]; li = lambda l: "".join(f"<li>{k(x)}</li>" for x in l); f = a.get("fiyat")
    yapan = f'<p class="dl-yapan" lang="en">{k(a["uretici"])}</p>' if a["uretici"] != a["ad"] else ""
    ucretli = f'<a href="{k(f["kaynak"])}" target="_blank" rel="noopener">{k(f["metin"])}{YENI}</a><small>{B.zaman(f["bakildi"])} tarihinde okundu. Ülkeye göre değişebilir.</small>' if f else ("Yok" if a["slug"] in ("blender", "whisper") else "Güncel fiyat kendi sayfasında")
    bizde = f'<h3>Bizde</h3><p>{k(a["bizde"])}' + (f' <a href="{a["bizdeYol"]}">{k(U.baslik_bul(a["bizdeYol"])[0])}</a>' if U.var(a["bizdeYol"]) else "") + "</p>" if a.get("bizde") else ""
    ilgili = "".join(f'<li><a href="{y}">{k(U.baslik_bul(y)[0])}</a></li>' for y in a["ilgili"] if U.var(y))
    return f'''<article class="dl-kart" data-slug="{a["slug"]}">
  <header><p class="dl-kat">{k(K[a["kategori"]])}</p><h1 lang="en" translate="no">{k(a["ad"])}</h1>{yapan}</header>
  <section data-yuz="Ne yapar"><p class="dl-ozet">{k(a["ozet"])}</p><ul class="dl-is" data-b="is">{li(a["kullanim"])}</ul>
   <dl class="dl-para"><div><dt>Ücretsiz</dt><dd data-b="ucretsiz">{k(a["ucretsiz"])}</dd></div><div><dt>Ücretli</dt><dd data-b="ucretli">{ucretli}</dd></div></dl></section>
  <section data-yuz="Artı, eksi"><div class="dl-iki"><div><h2>Güçlü yanı</h2><ul data-b="guclu">{li(a["guclu"])}</ul></div><div><h2>Sınırı</h2><ul data-b="sinir">{li(a["sinirlar"])}</ul></div></div></section>
  <section data-yuz="Örnek"><h2>{k(a["ornek"]["baslik"])}</h2><blockquote class="dl-ornek{" dl-kod" if a["slug"] in KOD else ""}" data-kopya>{k(a["ornek"]["metin"])}</blockquote></section>
  <section data-yuz="Kaynak"><p>{k(a["aciklama"])}</p>{bizde}<h3>Kaynaklar</h3><ul>{"".join(f'<li><a href="{k(u)}" target="_blank" rel="noopener">{k(x)}{YENI}</a></li>' for x, u in a["kaynaklar"])}</ul>{f"<h3>İlgili</h3><ul>{ilgili}</ul>" if ilgili else ""}<p class="dl-tarih">Kaynaklar {B.zaman(a["tarih"])} tarihinde okundu.</p></section>
  <footer><a class="dl-site" href="{k(a["adres"])}" target="_blank" rel="noopener">Resmî siteyi aç{YENI}</a></footer>
 </article>'''

def dolaplar():
    V = U.veri("araclar"); K = V["kategoriler"]; A = V["araclar"]
    v = {"@context": "https://schema.org", "@graph": [
        {"@type": "CollectionPage", "@id": f"{SITE}/toolbox", "url": f"{SITE}/toolbox", "name": "Yapay Zekâ Araç Kutusu", "inLanguage": "tr", "publisher": U.STUDYO,
         "mainEntity": {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": a["ad"], "url": f"{SITE}/toolbox/{a['slug']}"} for i, a in enumerate(A)]}},
        U.kirinti(("Ana sayfa", "/"), ("Yapay Zekâ Araç Kutusu", "/toolbox"))]}
    P = ("/img/dolap/paylas.jpg", "Ahşap kart kataloğu dolabı, her çekmecede bir yapay zekâ aracının adı")
    U.yaz("/toolbox", sayfa("/toolbox", "Yapay Zekâ Araç Kutusu: yapay zekâ araçları rehberi | VİTRUDİO", "Yapay zekâ araçları rehberi: asistanlar, görsel, video, kod, otomasyon, ses, tasarım ve araştırma. Güçlü yanları, sınırları ve örnek kullanımlarıyla.",
        f'<main id="ana" class="dl">\n {dolap(V)}\n</main>', "toolbox", *P, sinif="gece dl-govde", veri=v, ek_bas=EK))
    for a in A:
        y = f"/toolbox/{a['slug']}"
        v = {"@context": "https://schema.org", "@graph": [
            {"@type": "Article", "@id": SITE + y, "url": SITE + y, "headline": f"{a['ad']} nedir, ne için kullanılır?", "description": a["ozet"], "dateModified": a["tarih"], "inLanguage": "tr", "author": U.STUDYO, "publisher": B.yayinci(),
             "about": {"@type": "SoftwareApplication", "name": a["ad"], "url": a["adres"], "applicationCategory": K[a["kategori"]]}},
            U.kirinti(("Ana sayfa", "/"), ("Yapay Zekâ Araç Kutusu", "/toolbox"), (a["ad"], y))]}
        U.yaz(y, sayfa(y, f"{a['ad']}: ne işe yarar, sınırları neler? | VİTRUDİO", f"{a['ozet']} Kullanım alanları, güçlü yanları, sınırları ve hazır bir örnek.",
            f'<main id="ana" class="dl">\n {kart(a, V)}\n {dolap(V, False)}\n</main>', "toolbox", *P, sinif="gece dl-govde", veri=v, tur="article", ek_bas=EK))
