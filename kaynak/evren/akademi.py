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
    """Academy'nin bölümleri: (kod, ad, yol, birim, içerikler). Gizlenen Deneyler bölümü burada yer almaz."""
    D, Y, A = U.veri("deneyler"), U.veri("dergi"), U.veri("araclar")
    al = lambda V, l, yer: [{"yol": f"/{yer}/{x['slug']}", "ad": x["ad"], "ozet": x["ozet"], "kat": V["kategoriler"][x["kategori"]]} for x in V[l]]
    R = [("rehber", "İçerik Stüdyosu", "/content-studio", "rehber", rehberler())]
    if not B.deney_gizli(): R.append(("deney", "Deneyler", "/experiments", "deney", al(D, "deneyler", "experiments")))
    return R + [("yazi", "Dergi", "/journal", "yazı", al(Y, "yazilar", "journal")), ("arac", "Araç Kutusu", "/toolbox", "araç", al(A, "araclar", "toolbox"))]

# Bölüm kartlarının görseli ve tek cümlelik tarifi. Görseller Academy'nin kendi klasöründen.
KART = {"rehber": ("/img/cs/bilgi-o.webp", 800, 1000, "Bir duvarı baştan başa kaplayan açık kitap sayfaları", "Yapay zekâ, tasarım ve üretim üstüne adım adım rehberler."),
        "deney": ("/img/evren/ofice-sohbet.webp", 1360, 860, "", "Kendi projelerimizde yaptığımız deneyler ve sonuçları."),
        "yazi": ("/img/evren/dergi-onay.webp", 1500, 1000, "Avucunda kahve çekirdekleri tutan bir el", "Teknoloji ve yapay zekâ üstüne kaynaklı yazılar."),
        "arac": ("/img/evren/arac-duvar.webp", 2000, 760, "Ahşap duvarda asılı eşyalar", "Hangi iş için hangi araç, nerede zorlandığıyla birlikte.")}
TUR = {"rehber": "Rehber", "deney": "Deney", "yazi": "Dergi yazısı", "arac": "Araç notu"}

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
    hepsi = [(id_, x) for id_, _, _, _, L in R for x in L]
    katlar = f'<button type="button" data-kat="" aria-pressed="true"><span>Tümü</span><i>{len(hepsi)}</i></button>' + "".join(
        f'<button type="button" data-kat="{id_}" aria-pressed="false"><span>{k(ad)}</span><i>{len(L)}</i></button>' for id_, ad, _, _, L in R)
    sonuclar = "".join(f'<li data-ara="{B.ara(x["ad"], x["ozet"], x["kat"], TUR[id_])}" data-kategori="{id_}"><a href="{x["yol"]}"><span class="kt-tur">{TUR[id_]}</span><b>{k(x["ad"])}</b><span>{k(x["ozet"])}</span></a></li>' for id_, x in hepsi)
    bolumler = ""
    for i, (id_, ad, yol, birim, L) in enumerate(R):
        g, w, h, alt, tarif = KART[id_]
        bolumler += f'''
   <article class="kt-bolum {id_}">
    <figure>{U.resim(g, w, h, alt, boy="(max-width:820px) 88vw, 400px")}</figure>
    <div class="kt-bolum-yazi">
     <p class="kt-bolum-ust"><span>{i + 1:02d}</span>{len(L)} {birim}</p>
     <h2><a href="{yol}">{k(ad)}</a></h2>
     <p>{tarif}</p>
     <ul>{"".join(f"<li>{k(x['ad'])}</li>" for x in L[:3])}</ul>
     <span class="kt-bolum-git" aria-hidden="true">Bölümü açın</span>
    </div>
   </article>'''
    yollar = ""
    for j, y in enumerate(U.veri("yollar")["yollar"]):
        adim = [(a, *U.baslik_bul(a)) for a in y["adimlar"] if U.var(a)]
        if not adim: continue
        yollar += f'<li><p class="kt-yol-no">Soru {j + 1}</p><h3>{k(y["soru"])}</h3><ol>{"".join(f"<li><a href=\"{a}\"><b>{k(b.rstrip(chr(46)))}</b><span>{k(t)}</span></a></li>" for a, b, t in adim)}</ol></li>'
    ozet = ", ".join(f"{len(L)} {birim}" for _, _, _, birim, L in R[:-1]) + f" ve {len(R[-1][4])} {R[-1][3]} notu"
    govde = f'''<main id="ana" class="ev kt kt2">
 <section class="kt-giris" data-suz aria-label="Academy'de ara ve keşfedin">
  <div class="in kt-ust">
   <p class="kt-kicker">VİTRUDİO Academy</p>
   <h1>Denedik, ölçtük, <em>yazdık.</em></h1>
   <p class="kt-on">Yapay zekâ, tasarım ve yazılım üstüne {ozet}. Yanlış çıkanları da yazıyoruz. Hepsi ücretsiz, üyelik yok.</p>
   <div class="kt-arama">
    <label class="ev-ara kt-ara"><span class="gizli">Bütün içeriklerde ara</span><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6.5"/><path d="m15.5 15.5 5 5"/></svg><input type="search" placeholder="Ne öğrenmek istiyorsunuz? Örneğin: hangi yapay zekâ aracı" autocomplete="off" enterkeyhint="search"></label>
    <div class="ev-katlar" role="group" aria-label="Bölüm">{katlar}</div>
    <p class="ev-sayac" data-sayac role="status"></p>
   </div>
   <ul class="kt-sonuclar">{sonuclar}</ul>
   {B.BOS}
  </div>
 </section>

 <section class="in kt-bolumler" aria-label="Bölümler">{bolumler}
 </section>

 <section class="kt-yollar"><div class="in">
  <div class="kt-cift"><h2>Bir soruyla <em>başlayın.</em></h2><p>Okuma sırasını biz seçtik: her soru, ilgili rehber ve yazılara sırayla götürür.</p></div>
  <ul>{yollar}</ul>
 </div></section>

 <a class="kt-muze" href="/gallery"><img src="/galeri3b/muze-poster.webp" {B_boy("galeri3b/muze-poster.webp")} loading="lazy" decoding="async" alt="Bordo kadife duvarlı yuvarlak müze salonu, duvarlarda çerçeveli eserler">
  <span class="in"><i class="kt-kicker">3B Dijital Galeri</i><b>Yedi salonlu müzede yürüyün.</b><i class="kt-git">Galeriyi açın</i></span></a>

 <section class="in kt-studyo">
  <h2>Bunları işinizde de <em>kurabiliriz.</em></h2>
  <p>Academy, VİTRUDİO stüdyosunun not defteri. Web sitesi, e-ticaret, özel yazılım ve otomasyon işlerini stüdyoda yapıyoruz.</p>
  <div class="cta"><a class="pill acik" href="/contact">Projenizi Başlatın</a><a class="link" href="/hizmetler">Hizmetlerimizi inceleyin</a></div>
 </section>
</main>'''
    v = {"@context": "https://schema.org", "@graph": [
        {"@type": "WebSite", "@id": f"{AKADEMI}/#site", "url": f"{AKADEMI}/", "name": "VİTRUDİO Academy", "inLanguage": "tr", "publisher": {**U.STUDYO, "url": f"{SITE}/"}},
        {"@type": "CollectionPage", "@id": f"{AKADEMI}/#sayfa", "url": f"{AKADEMI}/", "name": "VİTRUDİO Academy", "inLanguage": "tr", "isPartOf": {"@id": f"{AKADEMI}/#site"}}]}
    h = sayfa("/", "VİTRUDİO Academy: yapay zekâ, tasarım ve yazılım rehberleri", "Yapay zekâ, tasarım ve yazılım üstüne ücretsiz rehberler, araç notları, dergi yazıları ve içinde gezilen 3B müze.",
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
    """Satış sitesinin ana sayfasındaki "Eğitim alın" kartı: <!--egitim--> işaretinin arası. Sayılar gerçek içeriklerden gelir."""
    R = raflar()
    ozet = ", ".join(f"{len(L)} {birim}" for _, _, _, birim, L in R[:-1]) + f" ve {len(R[-1][4])} {R[-1][3]} notu"
    gorsel = {"rehber": ("rehber", "Rehberler"), "deney": ("rehber", "Deneyler"), "yazi": ("dergi", "Dergi"), "arac": ("arac", "Araç Kutusu")}
    kapak = "".join(f'<span class="eg-kapak k{i}"><img src="/img/egitim/{gorsel[id_][0]}.webp" width="520" height="650" loading="lazy" decoding="async" alt=""><b>{gorsel[id_][1]}</b><i>{len(L)} {birim}</i></span>' for i, (id_, _, _, birim, L) in enumerate(R))
    kapak += '<span class="eg-kapak k9"><img src="/img/egitim/muze.webp" width="520" height="650" loading="lazy" decoding="async" alt=""><b>3B Galeri</b><i>7 salon</i></span>'
    h = f'''<section class="sec egitim" id="egitim">
 <a class="in eg-kart" href="{AKADEMI}/" data-r>
  <span class="eg-yazi"><span class="eg-ust">VİTRUDİO Academy</span><b>Eğitim <em>alın.</em></b>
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
