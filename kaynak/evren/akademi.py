"""VİTRUDİO Academy'nin ana sayfası (Bilgi Atlası, bkz. atlas.py), bulunamadı sayfası ve satış sitesindeki "Eğitim alın" kartı. uret.py çağırır."""
import json, os, re
from html import escape as k
from kabuk import BURASI, KOK, SITE, AKADEMI, AKOK, sayfa
import __main__ as U
import bolumler_ek as B
import atlas

ATLAS = "1"  # academy/atlas.css ya da atlas.js değişince artırın

# Search Console sahiplik etiketi. Silinirse Google doğrulamayı düşürür.
GOOGLE = "VfJsTfKw3FREH5LICER1l07hSob4RuN4_Srxy1q43GM"

def rehberler():
    v = json.load(open(os.path.join(os.path.dirname(BURASI), "content-studio", "icerik.json"), encoding="utf-8"))
    kat = {c["kod"]: c["ad"] for c in v["kategoriler"]}
    return [{"yol": f"/content-studio/{i['slug']}", "ad": i["baslik"].rstrip("."), "ozet": i["ozet"], "kat": kat[i["kategori"]]} for i in v["icerikler"]]

def raflar():
    D, Y, A = U.veri("deneyler"), U.veri("dergi"), U.veri("araclar")
    al = lambda V, l, yer: [{"yol": f"/{yer}/{x['slug']}", "ad": x["ad"], "ozet": x["ozet"], "kat": V["kategoriler"][x["kategori"]]} for x in V[l]]
    return [("rehber", "İçerik Stüdyosu", "/content-studio", "rehber", rehberler()), ("deney", "Deneyler", "/experiments", "deney", al(D, "deneyler", "experiments")),
            ("yazi", "Dergi", "/journal", "yazı", al(Y, "yazilar", "journal")), ("arac", "Araç Kutusu", "/toolbox", "araç", al(A, "araclar", "toolbox"))]

def boy(ad, n):
    """Sırtın yüksekliği başlığın uzunluğundan gelir; komşular aynı boyda durmasın diye küçük bir fark eklenir."""
    return min(100, 58 + len(ad) * .85 + (n * 7) % 9)

def ana():
    """Bilgi Atlası. Sayfanın bölümleri atlas.py içindedir."""
    govde, L = atlas.govde()
    v = {"@context": "https://schema.org", "@graph": [
        {"@type": "WebSite", "@id": f"{AKADEMI}/#site", "url": f"{AKADEMI}/", "name": "VİTRUDİO Academy", "inLanguage": "tr", "publisher": {**U.STUDYO, "url": f"{SITE}/"}},
        {"@type": "CollectionPage", "@id": f"{AKADEMI}/#sayfa", "url": f"{AKADEMI}/", "name": "VİTRUDİO Academy", "inLanguage": "tr", "isPartOf": {"@id": f"{AKADEMI}/#site"},
         "mainEntity": {"@type": "ItemList", "numberOfItems": len(L), "itemListElement": [{"@type": "ListItem", "position": n + 1, "name": i["ad"], "url": AKADEMI + i["yol"]} for n, i in enumerate(L)]}}]}
    h = sayfa("/", "VİTRUDİO Academy: yapay zekâ, tasarım ve yazılım rehberleri", "Yapay zekâ, tasarım ve yazılım üstüne ücretsiz rehberler, kaydı duran deneyler, araç notları, dergi yazıları ve içinde gezilen 3B müze.",
        govde, "akademi", "/galeri3b/muze-paylasim.jpg", "Bordo kadife duvarlı üç boyutlu müze salonu", sinif="gece atlas", veri=v,
        ek_bas=f'\n<link rel="stylesheet" href="/atlas.css?v={ATLAS}">\n<script src="/atlas.js?v={ATLAS}" defer></script>\n<meta name="google-site-verification" content="{GOOGLE}">')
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
  <h1>Bu sayfa haritada yok.</h1>
  <p>Taşınmış ya da adresi yanlış yazılmış olabilir. Atlasta arayabilirsiniz.</p>
  <div class="cta"><a class="pill acik" href="/">Atlası açın</a></div>
 </section></main>'''
    h = sayfa("/", "Sayfa bulunamadı | VİTRUDİO Academy", "Aradığınız sayfa bulunamadı.", govde, "akademi", "/galeri3b/muze-paylasim.jpg", "Bordo kadife duvarlı üç boyutlu müze salonu", noindex=True)
    h = h.replace(f'<link rel="canonical" href="{AKADEMI}/">\n', "").replace('aria-current="page"', "")
    open(os.path.join(AKOK, "404.html"), "w", encoding="utf-8").write(h)

def kart():
    """Satış sitesinin ana sayfasındaki "Eğitim alın" kartı: <!--egitim--> işaretinin arası. Raftaki adlar gerçek içeriklerdir."""
    R = raflar()[:3]; n = [len(r[4]) for r in raflar()]
    sirt = "".join(f'<i class="{id_} r{j % 4}" style-boy="{int(boy(x["ad"], j) // 5 * 5)}">{k(x["ad"])}</i>' for id_, _, _, _, L in R for j, x in enumerate(L))
    sirt = re.sub(r'class="([^"]+)" style-boy="(\d+)"', r'class="\1 b\2"', sirt)
    h = f'''<section class="sec egitim" id="egitim">
 <a class="in eg-kart" href="{AKADEMI}/" data-r>
  <span class="eg-yazi"><b>Eğitim alın.</b>
   <span>{n[0]} rehber, {n[1]} deney, {n[2]} dergi yazısı ve {n[3]} araç notu. Hepsi ücretsiz, üyelik istemez.</span>
   <em>VİTRUDİO Academy'yi açın</em></span>
  <span class="eg-raf" aria-hidden="true"><span class="eg-sira">{sirt}{sirt}</span></span>
 </a>
</section>
'''
    y = os.path.join(KOK, "index.html"); s = open(y, encoding="utf-8").read()
    s = re.sub(r"(<!--egitim-->\n).*?(<!--/egitim-->)", lambda m: m[1] + h + m[2], s, flags=re.S)
    open(y, "w", encoding="utf-8").write(s)

def uret(): ana(); yok(); kart()
