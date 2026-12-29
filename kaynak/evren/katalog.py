"""Tasarım kataloğu: /katalog listesi ve her örneğin /katalog/<slug> sayfası. uret.py çağırır.
İçerik veri/katalog.json'da, örneklerin kendisi ornek/katalog/<slug>/ klasöründe, kart görselleri img/katalog'dadır."""
import os
from html import escape as k
from urllib.parse import quote
from kabuk import KOK, SITE, sayfa
import __main__ as U

S = 1  # katalog.css, katalog.js ve img/katalog sürümü
EK = f'\n<link rel="stylesheet" href="/katalog.css?v={S}">\n<script src="/katalog.js?v={S}" defer></script>'
WA = "https://wa.me/905010683308?text="

def video(o, kart=True):
    s = o["slug"]
    return (f'<video muted loop playsinline preload="none" width="960" height="600" poster="/img/katalog/{s}-k.webp?v={S}" data-kaynak="/img/katalog/{s}.mp4?v={S}" aria-hidden="true" tabindex="-1"></video>')

def resim(o, boy, tembel=True):
    s = o["slug"]
    return f'<img src="/img/katalog/{s}-k.webp?v={S}" srcset="/img/katalog/{s}-k.webp?v={S} 800w, /img/katalog/{s}.webp?v={S} 1600w" sizes="{boy}" width="1600" height="1000" alt="{k(o["alt"])}"{" loading=lazy" if tembel else " fetchpriority=high"} decoding="async">'

def isaret(o): return f'<button type="button" class="kt-isaret" data-isaret="{o["slug"]}" data-ad="{k(o["ad"])}" aria-pressed="false" aria-label="{k(o["ad"])} tasarımını listemde tut"><i aria-hidden="true"></i><span>Listeme ekle</span></button>'

def kart(o, i, D, baslik="h2", boy="(max-width:760px) 94vw, 58vw"):
    return f'''<li class="kt-kart" data-sektor="{" ".join(o["sektor"])}" data-tarz="{" ".join(o["tarz"])}">
    <a class="kt-ekran" href="/katalog/{o["slug"]}">{resim(o, boy, i > 0)}{video(o)}</a>
    <div class="kt-yazi"><{baslik}><a href="/katalog/{o["slug"]}">{k(o["ad"])}</a></{baslik}><p>{k(o["is"])}. {k(o["cumle"])}</p></div>{isaret(o)}
   </li>'''

def sec(ad, tur, secenek, L):
    say = {s: sum(s in o[tur] for o in L) for s in secenek}
    return f'<div class="kt-sira"><p id="kt-{tur}">{ad}</p><div role="group" aria-labelledby="kt-{tur}"><button type="button" data-{tur}-sec="" aria-pressed="true">Hepsi</button>' + "".join(f'<button type="button" data-{tur}-sec="{s}" aria-pressed="false">{k(a)}</button>' for s, a in secenek.items() if say[s]) + "</div></div>"

SERIT = f'''<aside class="kt-serit" aria-label="İşaretlediğiniz tasarımlar" hidden><p aria-live="polite"></p><button type="button" data-temizle>Temizle</button><a class="pill" data-gonder target="_blank" rel="noopener" href="{WA}">WhatsApp'tan gönder</a></aside>'''

def liste(D):
    O, G = D["ornekler"], D["gercek"]
    gercek = "".join(f'''<li class="kt-kart"{" data-luevra" if o["slug"] == "luevra" else ""} data-sektor="{" ".join(o["sektor"])}" data-tarz="{" ".join(o["tarz"])}"><a class="kt-ekran" href="/projects/{o["slug"]}"><img src="{o["gorsel"]}-o.webp" srcset="{o["gorsel"]}-o.webp 1000w, {o["gorsel"]}.webp 1600w" sizes="(max-width:760px) 94vw, 32vw" width="1600" height="1120" alt="{k(o["alt"])}" loading="lazy" decoding="async"></a><div class="kt-yazi"><h3><a href="/projects/{o["slug"]}">{k(o["ad"])}</a></h3><p>{k(o["is"])}</p></div></li>''' for o in G)
    govde = f'''<main id="ana" class="kt" data-katalog>
 <header class="kt-bas"><h1>Tasarım Kataloğu</h1><p>Dokuz ayrı iş için dokuz örnek site hazırladık. İşletmeler uydurma, siteler çalışıyor: açın, gezin, size yakın olanı bize gösterin.</p></header>
 <div class="kt-suz">{sec("İşiniz", "sektor", D["sektorler"], O + G)}{sec("Tarz", "tarz", D["tarzlar"], O + G)}</div>
 <p class="kt-sayac" role="status" data-sayac></p>
 <ul class="kt-liste">{"".join(kart(o, i, D) for i, o in enumerate(O))}</ul>
 <div class="kt-bos" data-bos hidden><p>Bu ikisi bir arada henüz yok.</p><button type="button" data-sifirla>Bütün tasarımları göster</button></div>
 <p class="kt-not">Bu dokuz tasarımı katalog için biz yaptık. İşletme adları, fiyatlar ve adresler uydurmadır.</p>
 <section class="kt-gercek" data-gercek><h2>Yayında olan işlerimiz</h2><ul>{gercek}</ul></section>
 <section class="kt-son"><h2>Aklınızdaki burada yok mu?</h2><p>Beğendiğiniz bir siteyi ya da bir fotoğrafı gönderin, işinize göre sıfırdan çizelim. <a href="/#paketler">Paketler ve fiyatlar</a></p><a class="pill" href="{WA}{quote("Merhaba, kataloğa baktım. Aklımda farklı bir tasarım var: ")}" target="_blank" rel="noopener">Fikrinizi anlatın</a></section>
 {SERIT}
</main>'''
    v = {"@context": "https://schema.org", "@graph": [
        {"@type": "CollectionPage", "@id": f"{SITE}/katalog", "url": f"{SITE}/katalog", "name": "Tasarım Kataloğu", "inLanguage": "tr", "publisher": U.STUDYO,
         "mainEntity": {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": f'{o["ad"]}, {o["is"]}', "url": f'{SITE}/katalog/{o["slug"]}'} for i, o in enumerate(O)]}},
        U.kirinti(("Ana sayfa", "/"), ("Tasarım Kataloğu", "/katalog"))]}
    U.yaz("/katalog", sayfa("/katalog", "Web sitesi örnekleri: tasarım kataloğu | VİTRUDİO", "Kafe, otel, veteriner, gözlükçü, konut projesi ve daha fazlası için çalışan web sitesi örnekleri. İşinize ve tarzınıza göre seçin, açıp gezin.",
        govde, "katalog", "/img/katalog/paylas.jpg", "VİTRUDİO tasarım kataloğundan örnek siteler", sinif="kagit", veri=v, gece=False, ek_bas=EK))

def yakin(o, O):
    p = lambda b: 3 * len(set(o["sektor"]) & set(b["sektor"])) + 2 * len(set(o["tarz"]) & set(b["tarz"]))
    n = O.index(o); sira = sorted((b for b in O if b is not o), key=lambda b: (-p(b), (O.index(b) - n) % len(O)))
    return sira[:2]

def tek(o, D):
    O, s = D["ornekler"], o["slug"]
    mesaj = quote(f'Merhaba, katalogdaki "{o["ad"]}" tasarımını beğendim (vitrudio.com/katalog/{s}). İşletmem için benzerini konuşmak istiyorum.')
    tel = "".join(f'<li><img src="/img/katalog/{s}-t{i}.webp?v={S}" width="585" height="1266" loading="lazy" decoding="async" alt="{k(o["ad"])} telefonda, {i}. ekran"></li>' for i in (1, 2, 3) if os.path.exists(os.path.join(KOK, f"img/katalog/{s}-t{i}.webp")))
    etiket = ", ".join([D["sektorler"][x] for x in o["sektor"]] + [D["tarzlar"][x].lower() for x in o["tarz"]])
    govde = f'''<main id="ana" class="kt kt-tek" data-katalog data-slug="{s}">
 <a class="kt-geri" href="/katalog">Bütün tasarımlar</a>
 <div class="kt-iki">
  <div class="kt-sahne">
   <div class="kt-cihaz" role="group" aria-label="Önizleme boyutu"><button type="button" data-cihaz="pc" aria-pressed="true">Bilgisayar</button><button type="button" data-cihaz="tablet" aria-pressed="false">Tablet</button><button type="button" data-cihaz="tel" aria-pressed="false">Telefon</button></div>
   <div class="kt-pano" data-canli="/ornek/katalog/{s}/" data-ad="{k(o["ad"])}">{resim(o, "(max-width:899px) 94vw, 66vw", False)}{video(o)}</div>
   <a class="kt-ac kt-dar" href="/ornek/katalog/{s}/">Örneği aç ve gezin</a>
  </div>
  <div class="kt-bilgi">
   <h1>{k(o["ad"])}</h1><p class="kt-is">{k(o["is"])} için örnek tasarım</p>
   <p>{k(o["yazi"])}</p>
   <h2>Kime yakışır</h2><p>{k(o["kime"])}</p>
   <h2>İçinde ne var</h2><ul>{"".join(f"<li>{k(x)}</li>" for x in o["icinde"])}</ul>
   <div class="kt-dugme"><a class="pill" href="{WA}{mesaj}" target="_blank" rel="noopener">Bu tarzı istiyorum</a><a class="kt-ac" href="/ornek/katalog/{s}/">Tam ekran gezin</a>{isaret(o)}</div>
   <p class="kt-kucuk">Rengi, yazısı ve bölümleri işinize göre değişir, siteniz baştan çizilir. <a href="/#paketler">Paketler ve fiyatlar</a></p>
  </div>
 </div>
 {f'<section class="kt-tel"><h2>Telefonda</h2><ul>{tel}</ul></section>' if tel else ""}
 <section class="kt-yakin"><h2>Buna yakın tasarımlar</h2><ul class="kt-liste">{"".join(kart(b, 1, D, "h3", "(max-width:760px) 94vw, 47vw") for b in yakin(o, O))}</ul></section>
 <p class="kt-not">Bu tasarımı katalog için biz yaptık. İşletme adı, fiyatlar ve adresler uydurmadır.</p>
 {SERIT}
</main>'''
    v = {"@context": "https://schema.org", "@graph": [
        {"@type": "CreativeWork", "@id": f"{SITE}/katalog/{s}", "url": f"{SITE}/katalog/{s}", "name": f'{o["ad"]}, {o["is"]} için örnek web sitesi', "inLanguage": "tr", "creator": U.STUDYO, "image": f"{SITE}/img/katalog/{s}.webp", "keywords": etiket},
        U.kirinti(("Ana sayfa", "/"), ("Tasarım Kataloğu", "/katalog"), (o["ad"], f"/katalog/{s}"))]}
    U.yaz(f"/katalog/{s}", sayfa(f"/katalog/{s}", f'{o["is"]} web sitesi örneği: {o["ad"]} | VİTRUDİO', f'{o["is"]} için örnek web sitesi tasarımı. {o["cumle"]} Açıp gezin, telefonda ve bilgisayarda deneyin.',
        govde, "katalog", f"/img/katalog/{s}-p.jpg", o["alt"], sinif="kagit", veri=v, gece=False, ek_bas=EK))

def uret():
    D = U.veri("katalog"); liste(D)
    for o in D["ornekler"]: tek(o, D)
    klasor = os.path.join(KOK, "katalog"); acik = {o["slug"] + ".html" for o in D["ornekler"]}
    for f in os.listdir(klasor):
        if f.endswith(".html") and f not in acik: os.remove(os.path.join(klasor, f))
