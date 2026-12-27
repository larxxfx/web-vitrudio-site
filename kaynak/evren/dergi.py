"""VİTRUDİO Dergi: tam ekran kâğıt dergi. uret.py -> bolumler_ek.uret() çağırır.
Yazılar veri/dergi.json, dizgi veri/dergi-sayi.json içindedir. HTML'de yazı düz ve eksiksiz durur (arama motoru, ekran okuyucu, yazıcı,
JavaScript'siz tarayıcı); academy/dergi/dergi.js onu sayfalara böler ve çevirir. Görünüm academy/dergi/dergi.css.
Eski liste düzeni bolumler_ek.py içindeki dergi() ve yazi() işlevlerinde durur; dönmek için uret() orada onları çağırır."""
import os
from html import escape as k
from kabuk import SITE, AKOK, sayfa
import bolumler_ek as B
import __main__ as U

S = "2"  # dergi.css ya da dergi.js değişince artırın
EK = f'\n<link rel="preload" href="/font/instrument-serif-latin-normal.woff2" as="font" type="font/woff2" crossorigin>\n<link rel="stylesheet" href="/dergi/dergi.css?v={S}">\n<script src="/dergi/dergi.js?v={S}" defer></script>'
G = "/img/dergi/"

def olcu(ad):
    from PIL import Image
    return Image.open(os.path.join(AKOK, "img", "dergi", ad)).size

def res(ad, alt="", boy="100vw", tembel=True, dik=None, sinif=""):
    """ad.webp + ad-k.webp; dik: telefonda (dik ekranda) kullanılan ayrı kadraj."""
    b, y = olcu(ad + ".webp"); kb, _ = olcu(ad + "-k.webp")
    i = (f'<img{f" class={chr(34)}{sinif}{chr(34)}" if sinif else ""} src="{G}{ad}-k.webp" srcset="{G}{ad}-k.webp {kb}w, {G}{ad}.webp {b}w" sizes="{boy}" width="{b}" height="{y}" alt="{k(alt)}"'
         + (' loading="lazy"' if tembel else ' fetchpriority="high"') + ' decoding="async">')
    return f'<picture><source media="(orientation:portrait)" srcset="{G}{dik}.webp">{i}</picture>' if dik else i

# ---------------------------------------------------------------- yazının içindeki tam sayfalar
def t_lcp():
    D = [("Aydınlatma metni", 4.4, 1.1, "4,4", "1,1"), ("Yönetim girişi", 4.3, .9, "4,3", "0,9"), ("Ana sayfa", 4.4, 4.4, "4,4", "4,4")]
    c = lambda v, s: f'<svg class="{s}" viewBox="0 0 100 10" preserveAspectRatio="none" aria-hidden="true"><rect width="{v / 4.4 * 100:.1f}" height="10"/></svg>'
    s = "".join(f'<li><h3>{a}</h3><p class="once"><b>{xs}</b>{c(x, "")}<span>saniye, önce</span></p><p class="sonra"><b>{ys}</b>{c(y, "")}<span>saniye, sonra</span></p></li>' for a, x, y, xs, ys in D)
    return f'<figure class="dg-tam dg-lcp" data-tam><ul>{s}</ul><figcaption>En büyük parçanın görünme süresi. Google\'ın eşiği 2,5 saniye.</figcaption></figure>'

def t_karsitlik():
    D = [("Fildişi", "koyu bordo", "19,1", "a", 1), ("Şampanya altını", "koyu bordo", "10,2", "b", 1), ("Koyu altın", "koyu bordo", "6,9", "c", 1),
         ("Bordo", "krem", "11,7", "d", 1), ("Koyu altın", "krem", "2,6", "e", 0), ("Bordo", "koyu bordo", "1,5", "f", 0)]
    s = "".join(f'<li class="r-{c}"><b aria-hidden="true">Aa</b><p><strong>{o}:1</strong> {"okunur" if t else "yetersiz"}<br>{y}, {z} üstünde</p></li>' for y, z, o, c, t in D)
    return f'<figure class="dg-tam dg-renkler" data-tam><ul>{s}</ul><figcaption>Harfler kendi renginde. Normal yazı için sınır 4,5:1.</figcaption></figure>'

GRAFIK = {"lcp": t_lcp, "karsitlik": t_karsitlik}

def blok(b, slug):
    t, c = b
    if t == "g" and c in GRAFIK: return GRAFIK[c]()
    if t == "a": return f'<aside class="dg-tam dg-alinti" data-tam><p>{B.satirici(c)}</p></aside>'
    if t == "l": return f'<ul class="dg-l">{"".join(f"<li>{B.satirici(x)}</li>" for x in c)}</ul>'
    if t == "k": return f'<figure class="dg-tam dg-kod" data-tam><pre tabindex="0" aria-label="Kod örneği"><code>{k(c)}</code></pre><figcaption>Bu sitenin güvenlik politikası, kısaca.</figcaption></figure>'
    if t == "t" and len(c["baslik"]) == 2:  # iki sütunlu tablo: her satır bir kâğıt etiket
        s = "".join(f'<li><h3>{k(r[0])}</h3><p>{k(r[1])}</p></li>' for r in c["satir"])
        return f'<figure class="dg-tam dg-etiketler" data-tam><ul>{s}</ul></figure>'
    if t == "t": return B.blok(b).replace("ev-tasma", "dg-tablo").replace("ev-not", "dg-dip")
    return B.blok(b)

def ozel(o, d, y):
    if o["tur"] == "rakam":
        return f'<aside class="dg-tam dg-rakam" data-tam aria-label="Yazıdan rakamlar"><p class="r"><s>{k(o["once"])}</s><b>{k(o["sonra"])}</b></p><p>{k(o["yazi"])}</p></aside>'
    if o["tur"] == "gorsel-alinti":
        return f'<aside class="dg-tam dg-alinti gorselli" data-tam aria-label="Yazıdan bir cümle">{res(d["gorsel"] + "-detay", "", "(orientation:portrait) 100vw, 50vw")}<p>{k(o["yazi"])}</p></aside>'
    raise ValueError(o["tur"])

def baglar(y):
    s = [(a, *U.baslik_bul(a)) for a in y["ilgili"] if U.var(a)]
    return f'<h2>İlgili</h2><ul class="dg-ilgili">{"".join(f"<li><a href={chr(34)}{a}{chr(34)}>{k(b)}</a></li>" for a, b, _ in s)}</ul>' if s else ""

def makale(y, D, K):
    d = D["yazilar"].get(y["slug"], {})
    g, duzen = d.get("gorsel"), d.get("acilis", "kagit") if d.get("gorsel") else "duz"
    boy = "(orientation:portrait) 100vw, 50vw" if duzen == "kagit" else "(orientation:portrait) 100vw, 160vh"
    resim = res(g + "-acilis", y["gorselAlt"], boy, False, g + "-dik") if g else U.resim(f"/img/evren/{y['gorsel']}.webp", 1500, 1000, y["gorselAlt"], False)
    kay = "".join("<li>" + (f'<a href="{c["adres"]}" target="_blank" rel="noopener">{k(c["ad"])}<span class="gizli"> (yeni sekmede açılır)</span></a>, {B.tarih(c["bakildi"])} tarihinde okundu' if c.get("adres") else k(c["ad"])) + "</li>" for c in y["kaynaklar"])
    # tek cümlelik "a" bloğu varsa ve aynı cümle görselli sayfada geçiyorsa iki kez yazılmaz
    gorselli = {o["yazi"] for o in d.get("ozel", []) if o["tur"] == "gorsel-alinti"}
    govde = "".join(blok(b, y["slug"]) for b in y["govde"] if not (b[0] == "a" and b[1] in gorselli))
    ek = "".join(ozel(o, d, y) for o in d.get("ozel", []))
    detay = f'<figure class="dg-tam dg-detay" data-tam data-yedek>{res(g + "-detay", d.get("detayAlt", ""), "(orientation:portrait) 100vw, 50vw")}</figure>' if g else ""
    return f'''<article class="dg-yazi" data-slug="{y["slug"]}" data-ad="{k(y["ad"])}" data-kat="{y["kategori"]}" data-katad="{k(K[y["kategori"]])}">
  <header class="dg-acilis a-{duzen}">
   {resim}
   <div class="dg-baslik"><p class="dg-kat">{k(K[y["kategori"]])}</p>
   <h1>{k(y["ad"])}</h1>
   <p class="dg-ozet">{k(y["ozet"])}</p>
   <p class="dg-kunye">{B.zaman(y["tarih"])}, {B.sure(y)} dakikalık okuma</p></div>
  </header>
  <div class="dg-metin">{govde}{ek}{detay}</div>
  <footer class="dg-son"><h2>Kaynaklar</h2><ul class="dg-kaynak">{kay}</ul>
   {baglar(y)}
   <p class="dg-dip">Yazan: VİTRUDİO. Yapay zekâ desteğiyle hazırlandı, bilgiler yukarıdaki kaynaklarla karşılaştırıldı. Hata görürseniz <a href="/contact">bize yazın</a>, düzeltelim.</p></footer>
 </article>'''

def liste(Y, D, K, haric=None):
    s = ""
    for y in Y:
        if y["slug"] == haric: continue
        g = D["yazilar"].get(y["slug"], {}).get("gorsel")
        im = res(g + "-detay", "", "(orientation:portrait) 40vw, 20vw") if g else U.resim(f"/img/evren/{y['gorsel']}.webp", 1500, 1000, "", True)
        s += f'<li data-slug="{y["slug"]}" data-kat="{y["kategori"]}"><a href="/journal/{y["slug"]}">{im}<span class="dg-kat">{k(K[y["kategori"]])}</span><b>{k(y["ad"])}</b><span class="dg-lo">{k(y["ozet"])}</span></a></li>'
    return f'<ol class="dg-liste">{s}</ol>'

def kapak(D, Y):
    ad = {y["slug"]: y for y in Y}
    s = "".join(f'<li><a href="/journal/{x}">{k(ad[x]["ad"])}</a></li>' for x in D["kapak"] if x in ad)
    return f'''<section class="dg-kapak" aria-label="Kapak">
  <picture><source media="(orientation:portrait)" srcset="{G}kapak-dik.webp"><img class="zemin" src="{G}kapak-k.webp" srcset="{G}kapak-k.webp 760w, {G}kapak.webp 1300w" sizes="(orientation:portrait) 100vw, 80vh" width="1300" height="1625" alt="VİTRUDİO Academy kampüsünün kubbeli ana binası, akşam ışığında" fetchpriority="high" decoding="async"></picture>
  <h1><span class="ad">VİTRUDİO</span> <span class="tur">Dergi</span></h1>
  <picture aria-hidden="true"><source media="(orientation:portrait)" srcset="{G}kapak-dik-on.webp"><img class="on" src="{G}kapak-on.webp" width="1300" height="1625" alt="" decoding="async"></picture>
  <p class="sayi">{k(D["sayi"])}</p>
  <ul class="satir">{s}</ul>
 </section>'''

def dergi():
    V = U.veri("dergi"); K = V["kategoriler"]; Y = V["yazilar"]; D = U.veri("dergi-sayi")
    kat = " ".join(f"{i}:{a}" for i, a in K.items())
    veri = f'data-dergi data-sayi="{k(D["sayi"])}" data-katlar="{k("|".join(f"{i}:{a}" for i, a in K.items() if any(y["kategori"] == i for y in Y)))}"'
    govde = f'''<main id="ana" class="dg" {veri}>
 {kapak(D, Y)}
 <section class="dg-ic" id="icindekiler"><h2>İçindekiler</h2>{liste(Y, D, K)}</section>
</main>'''
    v = {"@context": "https://schema.org", "@graph": [
        {"@type": "Blog", "@id": f"{SITE}/journal", "url": f"{SITE}/journal", "name": "VİTRUDİO Dergi", "inLanguage": "tr", "publisher": U.STUDYO,
         "blogPost": [{"@type": "BlogPosting", "headline": y["ad"], "url": f"{SITE}/journal/{y['slug']}", "datePublished": y["tarih"]} for y in Y]},
        U.kirinti(("Ana sayfa", "/"), ("VİTRUDİO Dergi", "/journal"))]}
    U.yaz("/journal", sayfa("/journal", "VİTRUDİO Dergi: teknoloji, tasarım ve yapay zekâ yazıları", "Sektör haberleri, teknoloji incelemeleri, rehberler ve yapay zekâ iş akışları. Sayfaları çevrilen, kaynaklı bir dergi.",
        govde, "journal", G + "kapak-paylas.jpg", "VİTRUDİO Dergi kapağı: akşam ışığında kubbeli kampüs binası", sinif="kagit dergi", veri=v, gece=False, ek_bas=EK))
    for y in Y:
        yol = f"/journal/{y['slug']}"
        govde = f'''<main id="ana" class="dg" {veri} data-yazi="{y["slug"]}">
 {makale(y, D, K)}
 <nav class="dg-ic" aria-labelledby="oteki"><h2 id="oteki">Bu sayıda</h2>{liste(Y, D, K, y["slug"])}</nav>
</main>'''
        v = {"@context": "https://schema.org", "@graph": [
            {"@type": "BlogPosting", "@id": SITE + yol, "url": SITE + yol, "mainEntityOfPage": SITE + yol, "headline": y["ad"], "description": y["ozet"], "datePublished": y["tarih"], "dateModified": y.get("guncel", y["tarih"]), "inLanguage": "tr", "articleSection": K[y["kategori"]],
             "image": f"{SITE}/img/evren/{y['gorsel']}-paylas.jpg", "author": U.STUDYO, "publisher": B.yayinci(), "citation": [c["adres"] for c in y["kaynaklar"] if c.get("adres")]},
            U.kirinti(("Ana sayfa", "/"), ("VİTRUDİO Dergi", "/journal"), (y["ad"], yol))]}
        U.yaz(yol, sayfa(yol, f"{y['ad']} | VİTRUDİO Dergi", y["ozet"], govde, "journal", f"/img/evren/{y['gorsel']}-paylas.jpg", y["gorselAlt"], sinif="kagit dergi", veri=v, tur="article", gece=False, ek_bas=EK))
