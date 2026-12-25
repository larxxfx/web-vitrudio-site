"""VİTRUDİO Academy'nin ana sayfası ve bulunamadı sayfası. uret.py çağırır.
Raftaki sırtlar içerik dosyalarından gelir: yeni rehber, deney, yazı ya da araç eklenince raf kendiliğinden büyür."""
import json, os, re
from html import escape as k
from kabuk import BURASI, KOK, SITE, AKADEMI, AKOK, sayfa
import __main__ as U
import bolumler_ek as B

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

def raf(R):
    s = ""
    for id_, ad, yol, birim, L in R:
        sirt = "".join(f'<li data-ara="{B.ara(x["ad"], x["ozet"], x["kat"], ad)}" data-kategori="{id_}" class="b{int(boy(x["ad"], n) // 5 * 5)} r{n % 4}"><a href="{x["yol"]}" title="{k(x["ozet"])}"><span>{k(x["ad"])}</span></a></li>' for n, x in enumerate(L))
        s += f'\n   <section class="kt-raf {id_}" data-grup aria-label="{k(ad)}"><ul>{sirt}</ul><p><a href="{yol}"><b>{k(ad)}</b><span>{len(L)} {birim}</span></a></p></section>'
    return s

def ana():
    R = raflar(); n = {r[0]: len(r[4]) for r in R}
    yollar = ""
    for y in U.veri("yollar")["yollar"]:
        adim = [(a, *U.baslik_bul(a)) for a in y["adimlar"] if U.var(a)]
        yollar += f'<li><h3>{k(y["soru"])}</h3><ol>{"".join(f"<li><a href=\"{a}\"><b>{k(b.rstrip(chr(46)))}</b><span>{k(t)}</span></a></li>" for a, b, t in adim)}</ol></li>'
    A = U.veri("araclar")
    araclar = "".join(f'<li><a href="/toolbox?kategori={i}">{k(ad)}</a><span>{k(", ".join(a["ad"] for a in A["araclar"] if a["kategori"] == i))}</span></li>' for i, ad in A["kategoriler"].items() if any(a["kategori"] == i for a in A["araclar"]))
    Y = U.veri("dergi"); dergi = "".join(f'<li><a href="/journal/{y["slug"]}"><figure>{U.resim("/img/evren/" + y["gorsel"] + ".webp", 1500, 1000, "", boy="(max-width:560px) 62vw, 380px")}</figure><p class="ust">{Y["kategoriler"][y["kategori"]]}</p><h3>{k(y["ad"])}</h3></a></li>' for y in Y["yazilar"][:3])
    govde = f'''<main id="ana" class="ev kt">
 <section class="kt-giris" data-suz aria-label="Academy'de ara ve keşfedin">
  <div class="in kt-bas">
   <h1>Denedik, ölçtük, yazdık.</h1>
   <p>Yapay zekâ, tasarım ve yazılım üstüne rehberler, deneyler ve araç notları. Yanlış çıkanlar da rafta. Hepsi ücretsiz, üyelik yok.</p>
   <label class="ev-ara"><span class="gizli">Bütün içeriklerde ara</span><input type="search" placeholder="Ne öğrenmek istiyorsunuz?" autocomplete="off" enterkeyhint="search"></label>
   <p class="ev-sayac" data-sayac role="status"></p>
  </div>
  <div class="kt-kitaplik" tabindex="0" role="region" aria-label="Kitaplık; yana kaydırılabilir">{raf(R)}
  </div>
  <div class="in">{B.BOS}</div>
 </section>

 <section class="in kt-yollar">
  <h2>Bir soruyla başlayın.</h2>
  <ul>{yollar}</ul>
 </section>

 <section class="kt-deney"><div class="in">
  <a class="kt-alan" href="/experiments/291-soru" aria-label="291 soruluk deneyi aç">{B.noktalar(B.ALAN, 33, "291 noktalık alan: 285 dolu nokta doğru cevap, 6 halka yanlış cevap")}</a>
  <div><h2>291 soruda 6 yanlış.</h2><p>Her nokta, yapay zekâya çözdürdüğümüz bir sınav sorusu. Halkalar yanıldığı yerler. Nasıl yaptığımız, sınırları ve öbür {n["deney"] - 1} deney atölyede.</p>
   <a class="link" href="/experiments">Deney Atölyesi'ne girin</a></div>
 </div></section>

 <section class="kt-kagit"><div class="in">
  <div class="kt-cift"><h2>Hangi iş için hangi araç?</h2><p>{n["arac"]} aracın ne işe yaradığını ve nerede zorlandığını yazdık. Reklam ya da ortaklık bağlantısı yok.</p></div>
  <ul class="kt-araclar">{araclar}</ul>
  <div class="kt-cift dergi"><h2>Dergiden</h2><p><a class="link" href="/journal">Bütün yazılar</a></p></div>
  <ul class="kt-dergi">{dergi}</ul>
 </div></section>

 <a class="kt-muze" href="/gallery"><img src="/galeri3b/muze-poster.webp" {B_boy("galeri3b/muze-poster.webp")} loading="lazy" decoding="async" alt="Bordo kadife duvarlı yuvarlak müze salonu, duvarlarda çerçeveli eserler">
  <span class="in"><b>Yedi salonlu müzede yürüyün.</b><i>3B Dijital Galeri'yi açın</i></span></a>

 <section class="in kt-studyo">
  <h2>Bunları işinizde de kurabiliriz.</h2>
  <p>Academy, VİTRUDİO stüdyosunun not defteri. Web sitesi, e-ticaret, özel yazılım ve otomasyon işlerini stüdyoda yapıyoruz.</p>
  <div class="cta"><a class="pill acik" href="/contact">Projenizi Başlatın</a><a class="link" href="/hizmetler">Hizmetlerimizi inceleyin</a></div>
 </section>
</main>'''
    v = {"@context": "https://schema.org", "@graph": [
        {"@type": "WebSite", "@id": f"{AKADEMI}/#site", "url": f"{AKADEMI}/", "name": "VİTRUDİO Academy", "inLanguage": "tr", "publisher": {**U.STUDYO, "url": f"{SITE}/"}},
        {"@type": "CollectionPage", "@id": f"{AKADEMI}/#sayfa", "url": f"{AKADEMI}/", "name": "VİTRUDİO Academy", "inLanguage": "tr", "isPartOf": {"@id": f"{AKADEMI}/#site"}}]}
    h = sayfa("/", "VİTRUDİO Academy: yapay zekâ, tasarım ve yazılım rehberleri", "Yapay zekâ, tasarım ve yazılım üstüne ücretsiz rehberler, kaydı duran deneyler, araç notları, dergi yazıları ve içinde gezilen 3B müze.",
        govde, "akademi", "/galeri3b/muze-paylasim.jpg", "Bordo kadife duvarlı üç boyutlu müze salonu", veri=v,
        ek_bas=f'\n<meta name="google-site-verification" content="{GOOGLE}">')
    open(os.path.join(AKOK, "index.html"), "w", encoding="utf-8").write(h)

def B_boy(yol):
    b = open(os.path.join(AKOK, yol), "rb").read(64)
    if b[12:16] == b"VP8X": w, h = int.from_bytes(b[24:27], "little") + 1, int.from_bytes(b[27:30], "little") + 1
    elif b[12:16] == b"VP8 ": w, h = int.from_bytes(b[26:28], "little") & 0x3FFF, int.from_bytes(b[28:30], "little") & 0x3FFF
    else: n = int.from_bytes(b[21:25], "little"); w, h = (n & 0x3FFF) + 1, (n >> 14 & 0x3FFF) + 1
    return f'width="{w}" height="{h}"'

def yok():
    govde = '''<main id="ana" class="ev kt"><section class="in kt-studyo">
  <h1>Bu sayfa rafta yok.</h1>
  <p>Taşınmış ya da adresi yanlış yazılmış olabilir. Kitaplıktan arayabilirsiniz.</p>
  <div class="cta"><a class="pill acik" href="/">Kitaplığı açın</a></div>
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
