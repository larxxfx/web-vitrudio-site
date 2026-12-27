"""VİTRUDİO Academy'nin ana sayfası (Bilgi Atlası, bkz. atlas.py), bulunamadı sayfası ve satış sitesindeki "Eğitim alın" kartı. uret.py çağırır."""
import json, os, re
from html import escape as k
from kabuk import BURASI, KOK, SITE, AKADEMI, AKOK, sayfa
import __main__ as U
import bolumler_ek as B
import atlas

ATLAS = "5"  # atlas.css, atlas.js ya da img/atlas değişince artırın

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
    h = sayfa("/", "VİTRUDİO Academy: yapay zekâ, tasarım ve yazılım rehberleri", f"Yapay zekâ, tasarım ve yazılım üstüne ücretsiz rehberler, {'' if B.deney_gizli() else 'kaydı duran deneyler, '}araç notları, dergi yazıları ve içinde gezilen 3B müze.",
        govde, "akademi", "/galeri3b/muze-paylasim.jpg", "Bordo kadife duvarlı üç boyutlu müze salonu", sinif="gece atlas", veri=v,
<<<<<<< HEAD
        ek_bas=f'\n<link rel="stylesheet" href="/atlas.css?v={ATLAS}">\n<link rel="stylesheet" href="/dizin.css?v={ATLAS}">\n<link rel="stylesheet" href="/kampus.css?v={ATLAS}">\n<link rel="stylesheet" href="/kampus3b/acilis.css?v=3">\n<link rel="preload" as="image" media="(max-width:640px)" href="/kampus3b/acilis-dar.webp">\n<link rel="preload" as="image" media="(min-width:640.02px)" href="/kampus3b/acilis-1672.webp" imagesrcset="/kampus3b/acilis-900.webp 900w, /kampus3b/acilis-1672.webp 1672w" imagesizes="(max-width:1672px) 100vw, 1672px">\n<script src="/kampus3b/acilis.js?v=2" type="module"></script>\n<link rel="stylesheet" href="/oda/oda.css?v=2">\n<link rel="stylesheet" href="/oda/oda-yer.css?v=1">\n<script src="/oda/oda.js?v=1" defer></script>\n<script src="/dizin.js?v={ATLAS}" defer></script>\n<meta name="google-site-verification" content="{GOOGLE}">')
=======
        ek_bas=f'\n<link rel="stylesheet" href="/atlas.css?v={ATLAS}">\n<link rel="stylesheet" href="/dizin.css?v={ATLAS}">\n<link rel="stylesheet" href="/kampus.css?v={ATLAS}">\n<link rel="stylesheet" href="/kampus3b/acilis.css?v=3">\n<link rel="preload" as="image" media="(max-width:640px)" href="/kampus3b/acilis-dar.webp">\n<link rel="preload" as="image" media="(min-width:640.02px)" href="/kampus3b/acilis-1672.webp" imagesrcset="/kampus3b/acilis-900.webp 900w, /kampus3b/acilis-1672.webp 1672w" imagesizes="(max-width:1672px) 100vw, 1672px">\n<script src="/kampus3b/acilis.js?v=3" type="module"></script>\n<link rel="stylesheet" href="/oda/oda.css?v=2">\n<link rel="stylesheet" href="/oda/oda-yer.css?v=1">\n<script src="/oda/oda.js?v=1" defer></script>\n<link rel="stylesheet" href="/kampus3b/vitrin.css?v=1">\n<script src="/kampus3b/vitrin.js?v=1" type="module"></script>\n<script src="/dizin.js?v={ATLAS}" defer></script>\n<meta name="google-site-verification" content="{GOOGLE}">')
>>>>>>> claude/academy-vitrin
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
    R = raflar()
    ozet = ", ".join(f"{len(L)} {birim}" for _, _, _, birim, L in R[:-1]) + f" ve {len(R[-1][4])} {R[-1][3]} notu"
    gorsel = {"rehber": ("rehber", "Rehberler"), "deney": ("rehber", "Deneyler"), "yazi": ("dergi", "Dergi"), "arac": ("arac", "Araç Kutusu")}
    kapak = "".join(f'<span class="eg-kapak k{i}"><img src="/img/egitim/{gorsel[id_][0]}.webp" width="520" height="650" loading="lazy" decoding="async" alt=""><b>{gorsel[id_][1]}</b><i>{len(L)} {birim}</i></span>' for i, (id_, _, _, birim, L) in enumerate(R))
    kapak += '<span class="eg-kapak k9"><img src="/img/egitim/muze.webp" width="520" height="650" loading="lazy" decoding="async" alt=""><b>3B Galeri</b><i>7 salon</i></span>'
    h = f'''<section class="sec egitim" id="egitim">
 <a class="in eg-kart" href="{AKADEMI}/" data-r>
  <span class="eg-yazi"><b>Eğitim <em>alın.</em></b>
   <span>{ozet}. Hepsi ücretsiz, üyelik istemez.</span>
   <em class="eg-git">Academy'yi açın</em></span>
  <span class="eg-kapaklar" aria-hidden="true">{kapak}</span>
 </a>
</section>
'''
    y = os.path.join(KOK, "index.html"); s = open(y, encoding="utf-8").read()
    s = re.sub(r"(<!--egitim-->\n).*?(<!--/egitim-->)", lambda m: m[1] + h + m[2], s, flags=re.S)
    open(y, "w", encoding="utf-8").write(s)

def uret(): ana(); yok(); kart()
