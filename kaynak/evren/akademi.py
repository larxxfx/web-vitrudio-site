"""VİTRUDİO Academy'nin ana sayfası (Bilgi Atlası, bkz. atlas.py), bulunamadı sayfası ve satış sitesindeki "Eğitim alın" kartı. uret.py çağırır."""
import json, os, re
from html import escape as k
from kabuk import BURASI, KOK, SITE, AKADEMI, AKOK, sayfa
import __main__ as U
import bolumler_ek as B
import atlas

ATLAS = "6"  # atlas.css, atlas.js ya da img/atlas değişince artırın

# Search Console sahiplik etiketi. Silinirse Google doğrulamayı düşürür.
GOOGLE = "VfJsTfKw3FREH5LICER1l07hSob4RuN4_Srxy1q43GM"

def rehberler():
    v = json.load(open(os.path.join(os.path.dirname(BURASI), "content-studio", "icerik.json"), encoding="utf-8"))
    kat = {c["kod"]: c["ad"] for c in v["kategoriler"]}
    return [{"yol": f"/content-studio/{i['slug']}", "ad": i["baslik"].rstrip("."), "ozet": i["ozet"], "kat": kat[i["kategori"]]} for i in v["icerikler"]]

def raflar():
    """Academy'nin bölümleri: (kod, ad, yol, birim, içerikler). Gizlenen Deneyler bölümü burada yer almaz."""
    D, Y, A = U.veri("deneyler"), U.veri("dergi"), U.veri("araclar")
    al = lambda V, l, yer: [{"yol": f"/{yer}/{x['slug']}", "ad": x["ad"], "ozet": x["ozet"], "kat": V["kategoriler"][x["kategori"]]} for x in V[l]]
    R = [("rehber", "İçerik Stüdyosu", "/content-studio", "rehber", rehberler())]
    if not B.deney_gizli(): R.append(("deney", "Deneyler", "/experiments", "deney", al(D, "deneyler", "experiments")))
    return R + [("yazi", "Dergi", "/journal", "yazı", al(Y, "yazilar", "journal")), ("arac", "Araç Kutusu", "/toolbox", "araç", al(A, "araclar", "toolbox"))]

def ana():
    """Bilgi Atlası. Sayfanın bölümleri atlas.py içindedir."""
    govde, L = atlas.govde()
    v = {"@context": "https://schema.org", "@graph": [
        {"@type": "WebSite", "@id": f"{AKADEMI}/#site", "url": f"{AKADEMI}/", "name": "VİTRUDİO Academy", "inLanguage": "tr", "publisher": {**U.STUDYO, "url": f"{SITE}/"}},
        {"@type": "CollectionPage", "@id": f"{AKADEMI}/#sayfa", "url": f"{AKADEMI}/", "name": "VİTRUDİO Academy", "inLanguage": "tr", "isPartOf": {"@id": f"{AKADEMI}/#site"},
         "mainEntity": {"@type": "ItemList", "numberOfItems": len(L), "itemListElement": [{"@type": "ListItem", "position": n + 1, "name": i["ad"], "url": AKADEMI + i["yol"]} for n, i in enumerate(L)]}}]}
    h = sayfa("/", "Yapay zekâ, tasarım ve yazılım rehberleri | VİTRUDİO Academy", f"Yapay zekâ, tasarım ve yazılım üstüne ücretsiz rehberler, {'' if B.deney_gizli() else 'kaydı duran deneyler, '}araç notları, dergi yazıları ve içinde gezilen 3B müze.",
        govde, "akademi", "/galeri3b/muze-paylasim.jpg", "Bordo kadife duvarlı üç boyutlu müze salonu", sinif="gece atlas", veri=v,
        ek_bas=f'\n<link rel="stylesheet" href="/atlas.css?v={ATLAS}">\n<link rel="stylesheet" href="/dizin.css?v={ATLAS}">\n<link rel="stylesheet" href="/kampus.css?v={ATLAS}">\n<link rel="stylesheet" href="/kampus3b/acilis.css?v=3">\n<link rel="preload" as="image" media="(max-width:640px)" href="/kampus3b/acilis-dar.webp">\n<link rel="preload" as="image" media="(min-width:640.02px)" href="/kampus3b/acilis-1672.webp" imagesrcset="/kampus3b/acilis-900.webp 900w, /kampus3b/acilis-1672.webp 1672w" imagesizes="(max-width:1672px) 100vw, 1672px">\n<script src="/kampus3b/acilis.js?v=5" type="module"></script>\n<link rel="stylesheet" href="/oda/oda.css?v=5">\n<link rel="stylesheet" href="/oda/oda-yer.css?v=3">\n<script src="/oda/oda.js?v=4" defer></script>\n<link rel="stylesheet" href="/kampus3b/vitrin.css?v=7">\n<script src="/kampus3b/vitrin.js?v=3" type="module"></script>\n<script src="/dizin.js?v={ATLAS}" defer></script>\n<meta name="google-site-verification" content="{GOOGLE}">')
    h = h.replace('<meta name="theme-color" content="#1C060C">', '<meta name="theme-color" content="#21080D">')
    open(os.path.join(AKOK, "index.html"), "w", encoding="utf-8").write(h)

def B_boy(yol):
    b = open(os.path.join(AKOK, yol), "rb").read(64)
    if b[12:16] == b"VP8X": w, h = int.from_bytes(b[24:27], "little") + 1, int.from_bytes(b[27:30], "little") + 1
    elif b[12:16] == b"VP8 ": w, h = int.from_bytes(b[26:28], "little") & 0x3FFF, int.from_bytes(b[28:30], "little") & 0x3FFF
    else: n = int.from_bytes(b[21:25], "little"); w, h = (n & 0x3FFF) + 1, (n >> 14 & 0x3FFF) + 1
    return f'width="{w}" height="{h}"'

def yok():
    govde = '''<main id="ana" class="ev kt"><section class="in kt-studyo">
  <h1>Bu sayfa burada yok.</h1>
  <p>Taşınmış ya da adresi yanlış yazılmış olabilir. Academy'nin ana sayfasında arayabilirsiniz.</p>
  <div class="cta"><a class="link" href="/">Academy'ye dönün</a></div>
 </section></main>'''
    h = sayfa("/", "Sayfa bulunamadı | VİTRUDİO Academy", "Aradığınız sayfa bulunamadı.", govde, "akademi", "/galeri3b/muze-paylasim.jpg", "Bordo kadife duvarlı üç boyutlu müze salonu", noindex=True)
    h = h.replace(f'<link rel="canonical" href="{AKADEMI}/">\n', "").replace('aria-current="page"', "")
    open(os.path.join(AKOK, "404.html"), "w", encoding="utf-8").write(h)

def kart():
    """Satış sitesinin ana sayfasındaki "Eğitim alın" kartı: <!--egitim--> işaretinin arası. Sayılar gerçek içeriklerden gelir."""
    # 27 Aralık 2026: kapakların yerinde açık kitaptan yükselen kampüs var (satis.js, kaynak/satis3b/kitap3.py). Eski kart: kaynak/satis3b/eski-bolumler.html
    h = f'''<section class="kt" id="egitim" data-sahne="kitap" data-kare="22" data-surum="1">
 <a class="kt-kart" href="{AKADEMI}/">
  <picture><source media="(max-width:999.98px)" srcset="/img/kitap3/son-d.webp 1000w, /img/kitap3/son-d-b.webp 1500w" sizes="100vw" width="1500" height="1290"><img src="/img/kitap3/son-1200.webp" srcset="/img/kitap3/son-1200.webp 1200w, /img/kitap3/son-2000.webp 2000w, /img/kitap3/son-3840.webp 3840w" sizes="100vw" width="3840" height="2160" loading="lazy" decoding="async" alt="Açık bir kitabın sayfalarından yükselen VİTRUDİO Academy kampüsü: ortada kubbeli bina, çevresinde bordo ağaçlar"></picture>
  <canvas aria-hidden="true"></canvas>
  <span class="kt-yazi"><b>Eğitim <em>alın.</em></b><span>Hepsi ücretsiz, üyelik istemez.</span><em class="kt-git">Academy'yi açın</em></span>
 </a>
</section>
'''
    y = os.path.join(KOK, "index.html"); s = open(y, encoding="utf-8").read()
    s = re.sub(r"(<!--egitim-->\n).*?(<!--/egitim-->)", lambda m: m[1] + h + m[2], s, flags=re.S)
    open(y, "w", encoding="utf-8").write(s)

def uret(): ana(); yok(); kart()
