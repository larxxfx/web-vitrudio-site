"""İçerik Stüdyosu sayfalarını icerik.json dosyasından üretir.

  python3 kaynak/content-studio/uret.py            sayfaları yazar
  python3 kaynak/content-studio/uret.py --kontrol  sayfalar güncel mi, bağlantı ve görseller yerinde mi bakar

Yalnız Python'un kendi kütüphanesi kullanılır. Üretilen sayfaları elle değiştirmeyin; bir sonraki çalıştırmada silinir.
"""
import html, json, os, re, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "evren"))
import kabuk, menu  # ortak menü, alt bilgi ve site haritası

BURASI = os.path.dirname(os.path.abspath(__file__))
KOK = kabuk.AKOK  # sayfalar Academy sitesindedir
ALAN = kabuk.AKADEMI
V = json.load(open(os.path.join(BURASI, "icerik.json"), encoding="utf-8"))
KAT = {k["kod"]: k for k in V["kategoriler"]}
YAZI = {i["slug"]: i for i in V["icerikler"]}
IG = V["instagram"]
SURUM = kabuk.SURUM  # ortak dosyaların sürümü
CS = str(V.get("surum", 1))  # İçerik Stüdyosu'nun kendi dosyalarının sürümü
G3 = re.search(r"galeri3b\.js\?v=(\d+)", open(os.path.join(KOK, "gallery.html"), encoding="utf-8").read()).group(1)  # 3B galerinin sürümü
AY = ["Ocak", "Şubat", "Mart", "Nisan", "Mayıs", "Haziran", "Temmuz", "Ağustos", "Eylül", "Ekim", "Kasım", "Aralık"]
e = html.escape


def bicim(s):
    s = e(s, quote=False)
    return re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)


def gunler(kod):
    return [t["gun"] for t in V["takvim"] if t["kategori"] == kod]


def ve(l):
    return l[0] if len(l) == 1 else ", ".join(l[:-1]) + " ve " + l[-1]


def tarih(i):
    """Gerçek tarih varsa onu, yoksa serinin yayın gününü yazar; uydurma tarih gösterilmez."""
    if i["tarih"]:
        y, a, g = i["tarih"].split("-")
        return f'<time datetime="{i["tarih"]}">{int(g)} {AY[int(a) - 1]} {y}</time>'
    return "Yayın günü: " + ve(gunler(i["kategori"]))


DURUM = {"DRAFT": "Taslak", "IN_PROGRESS": "Hazırlanıyor", "IN_REVIEW": "İncelemede", "APPROVED": "Onaylandı", "SCHEDULED": "Planlandı",
         "PUBLISHED": "Yayında", "REJECTED": "Geri döndü", "ARCHIVED": "Arşivde"}


def demo(i):
    return i["durum"] != "PUBLISHED"


KATG = {k["gorsel"] for k in V["kategoriler"]}


def gorsel(ad, alt, sinif="", boy="(max-width:640px) 92vw, 540px", once=False):
    w, h, k = (1080, 1350, 540) if ad in KATG else (1200, 960, 720)  # kategori görselleri dik, yazı görselleri yatay
    yukle = 'fetchpriority="high"' if once else 'loading="lazy" decoding="async"'
    c = f' class="{sinif}"' if sinif else ""
    ara = f"/img/cs/{ad}-o.webp 800w, " if ad in KATG else ""  # telefon için ara boy (kaynak/kucult.py)
    return (f'<img{c} src="/img/cs/{ad}.webp" srcset="/img/cs/{ad}-k.webp {k}w, {ara}/img/cs/{ad}.webp {w}w" sizes="{boy}" '
            f'width="{w}" height="{h}" {yukle} alt="{e(alt)}">')


IMZA = '<span class="cs-imza" aria-hidden="true">VİTRUDİO</span>'
ACIK = {"before-after", "project-showcase"}  # kapağının yazı alanı krem olan seriler
IGSVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3.5" y="3.5" width="17" height="17" rx="5"/><circle cx="12" cy="12" r="4"/><circle class="dolu" cx="17.2" cy="6.8" r="1"/></svg>'


def kapak(i, boy, once=False):
    return (f'<div class="cs-kapak{" krem" if i["kategori"] in ACIK else ""}">{gorsel(i["gorsel"], "", "", boy, once)}'
            f'<div class="cs-kapak-yazi"><p class="cs-kapak-ad">{e(i["baslik"])}</p>{IMZA}</div></div>')


def sayfalar(i, boy):
    s = [f'<li class="cs-sayfa" aria-label="1. sayfa: kapak">{kapak(i, boy)}</li>']
    n = len(i["sayfalar"]) + 1
    for k, p in enumerate(i["sayfalar"], 2):
        ic = f'<p>{bicim(p["m"])}</p>' if "m" in p else "<ul>" + "".join(f"<li>{bicim(x)}</li>" for x in p["l"]) + "</ul>"
        s.append(f'<li class="cs-sayfa cs-metin-sayfa" aria-label="{k}. sayfa"><div><h3>{bicim(p["b"])}</h3>{ic}</div><span class="cs-sayac" aria-hidden="true">{k}/{n}</span>{IMZA}</li>')
    return "".join(s)


def aranan(i):
    return " ".join([i["baslik"], i["ozet"], KAT[i["kategori"]]["ad"]] + i["araclar"] + [p["b"] for p in i["sayfalar"]] + [b["h"] for b in i["govde"] if "h" in b])


def kart(i, boy="(max-width:640px) 46vw, (max-width:1200px) 31vw, 360px", bas="h3", acilir=True):
    k = KAT[i["kategori"]]
    rozet = '<span class="cs-demo">ÖRNEK</span>' if demo(i) else ""
    sablon = (f'<template class="cs-sablon" data-ozet="{e(i["ozet"])}" data-kategori="{e(k["ad"])}" data-tarih="{e(re.sub("<[^>]+>", "", tarih(i)))}" data-durum="{DURUM[i["durum"]]}" '
              f'data-ig="{e(i["instagram"])}" data-demo="{int(demo(i))}">{sayfalar(i, "(max-width:900px) 92vw, 520px")}</template>') if acilir else ""
    ac = " data-ac" if acilir else ""
    ara = f' data-kat="{i["kategori"]}" data-ara="{e(aranan(i))}"' if acilir else ""
    return (f'<article class="cs-kart"{ara}><a href="/content-studio/{i["slug"]}"{ac}>{rozet}'
            f'<div class="cs-kapak{" krem" if i["kategori"] in ACIK else ""}">{gorsel(i["gorsel"], "", "", boy)}<div class="cs-kapak-yazi"><{bas} class="cs-kapak-ad">{e(i["baslik"])}</{bas}>{IMZA}</div></div>'
            f'<p class="cs-kunye"><span>{e(k["ad"])}</span><span>{DURUM[i["durum"]]}</span><span class="tam">{tarih(i)}</span></p></a>{sablon}</article>')


def blok(b):
    if "h" in b: return f'<h2>{bicim(b["h"])}</h2>'
    if "p" in b: return f'<p>{bicim(b["p"])}</p>'
    if "ul" in b: return "<ul>" + "".join(f"<li>{bicim(x)}</li>" for x in b["ul"]) + "</ul>"
    if "ol" in b: return "<ol>" + "".join(f"<li>{bicim(x)}</li>" for x in b["ol"]) + "</ol>"
    if "not" in b: return f'<p class="cs-not">{bicim(b["not"])}</p>'
    if "kod" in b: return f'<figure class="cs-istem"><figcaption>{e(b["etiket"])}</figcaption><pre tabindex="0">{e(b["kod"])}</pre></figure>'
    if "tablo" in b:
        t = b["tablo"]
        sat = "".join("<tr>" + "".join(f'<th scope="row">{bicim(h)}</th>' if n == 0 else f'<td data-ad="{e(t["bas"][n])}">{bicim(h)}</td>' for n, h in enumerate(s)) + "</tr>" for s in t["satir"])
        return '<div class="cs-tablo"><table><thead><tr>' + "".join(f'<th scope="col">{bicim(x)}</th>' for x in t["bas"]) + f"</tr></thead><tbody>{sat}</tbody></table></div>"
    if "karsilastir" in b:
        k = b["karsilastir"]
        def g(ad, alt, s): return f'<img class="{s}" src="/img/cs/{ad}.webp" width="1200" height="1611" loading="lazy" decoding="async" alt="{e(alt)}">'
        return (f'<figure class="cs-karsi"><div class="cs-karsi-alan" data-karsi>{g(k["sonra"], k["sonraAlt"], "sonra")}{g(k["once"], k["onceAlt"], "once")}'
                f'<span class="cs-karsi-et sol" aria-hidden="true">Önce</span><span class="cs-karsi-et sag" aria-hidden="true">Sonra</span>'
                f'<i class="cs-karsi-cizgi" aria-hidden="true"></i><input type="range" min="0" max="100" value="50" step="1" aria-label="Önce ve sonra arasında kaydırın"></div>'
                f'<figcaption>{e(k["etiket"])}</figcaption></figure>')
    raise ValueError(b)


def sayfa(yol, baslik, aciklama, govde, sinif="", og="paylasim", ogalt="", veri=None, tur="website"):
    url = ALAN + yol
    arsiv = f'\n<link rel="stylesheet" href="/content-studio/arsiv/arsiv.css?v={AS}">\n<link rel="stylesheet" href="/content-studio/arsiv/arsiv-yer.css?v={AS}">\n<script src="/content-studio/arsiv/arsiv.js?v={AS}" defer></script>' if "ra-raf" in govde else ""
    # açık zeminli bölümün iki yanına yumuşak renk geçişi (studio.css, .gecis)
    govde = re.sub(r'(<section class="(?:cs-bicim|cs-takvim)".*?</section>)', r'<div class="gecis" aria-hidden="true"></div>\n\1\n<div class="gecis ters" aria-hidden="true"></div>', govde, flags=re.S)
    if "ra-salon" in govde: arsiv += f'\n<link rel="stylesheet" href="/content-studio/arsiv/salon.css?v={AS}">\n<script src="/content-studio/arsiv/salon.js?v={AS}" defer></script>'
    okuma = f'\n<link rel="stylesheet" href="/content-studio/okuma/okuma.css?v={OK}">\n<script src="/content-studio/okuma/okuma-bas.js?v={OK}"></script>\n<script src="/content-studio/okuma/okuma.js?v={OK}" defer></script>' if "data-kitap" in govde else ""
    galeri = f'\n<link rel="stylesheet" href="/galeri3b/galeri3b.css?v={G3}">\n<script type="module" src="/galeri3b/galeri3b.js?v={G3}"></script>' if "data-g3b" in govde else ""
    baslik = re.sub(r"\| VİTRUDİO$", "| VİTRUDİO Academy", baslik)
    ld = f'\n<script type="application/ld+json">{json.dumps(veri, ensure_ascii=False)}</script>' if veri else ""
    h = f"""<!DOCTYPE html>
<html lang="tr">
<!-- Bu sayfa kaynak/content-studio/icerik.json dosyasından üretildi. Elle değiştirmeyin; bkz. kaynak/content-studio/README.md -->
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(baslik)}</title>
<meta name="description" content="{e(aciklama)}">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta name="theme-color" content="#1C060C">
<link rel="canonical" href="{url}">
<meta property="og:type" content="{tur}">
<meta property="og:locale" content="tr_TR">
<meta property="og:site_name" content="VİTRUDİO Academy">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{e(baslik)}">
<meta property="og:description" content="{e(aciklama)}">
<meta property="og:image" content="{ALAN}/img/cs/og-{og}.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{e(ogalt)}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.png" type="image/png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preload" href="/font/eb-garamond-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/stil.css?v={SURUM}">
<link rel="stylesheet" href="/academy.css?v={SURUM}">
<link rel="stylesheet" href="/content-studio/studio.css?v={CS}">{galeri}{arsiv}{okuma}
<script src="/site.js?v={SURUM}" defer></script>
<script src="/content-studio/studio.js?v={CS}" defer></script>{ld}
</head>
<body class="cs {sinif}">
<a class="atla" href="#ana">İçeriğe geç</a>

<!--menu:content-studio:gece-->
{kabuk.menu("content-studio", True, "akademi")}
<!--/menu-->

<main id="ana">
{govde}
</main>

<!--alt:gece-->
{kabuk.alt(True, "akademi")}
<!--/alt-->

<script src="/ayarlar.js?v={SURUM}"></script>
</body>
</html>
"""
    return kabuk.uyarla(h, "akademi")


def kirinti(*p):
    li = "".join(f'<li><a href="{u}"{l}>{e(a)}</a></li>' if u else f'<li aria-current="page">{e(a)}</li>' for a, u, l in p)
    return f'<nav class="cs-kirinti" aria-label="Sayfa yolu"><ol>{li}</ol></nav>'


def kirinti_veri(*p):
    return {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": n, "name": a, "item": ALAN + u} for n, (a, u) in enumerate(p, 1)]}


def kapanis():
    return f"""<section class="cs-kapanis">
 <div class="in">
  <h2>Bir sonraki sayfa sizin işiniz için olabilir.</h2>
  <p>Paylaşımları Instagram'da takip edin ya da aklınızdaki işi bize yazın.</p>
  <div class="cta"><a class="pill acik" data-ig href="{IG}" target="_blank" rel="noopener">Instagram'da takip edin</a><a class="link acik-link" data-wa href="/#iletisim">WhatsApp'tan yazın</a></div>
 </div>
</section>"""


def takvim():
    kisalt = {"Pazartesi": "Pzt", "Salı": "Sal", "Çarşamba": "Çar", "Perşembe": "Per", "Cuma": "Cum", "Cumartesi": "Cmt", "Pazar": "Paz"}
    bas = "".join(f'<th scope="col"><button type="button" data-gun="{n}" aria-pressed="false" aria-controls="gun-{n}"><span class="uzun">{t["gun"]}</span><span class="kisa" aria-hidden="true">{kisalt[t["gun"]]}</span><b data-tarih="{n}"></b></button></th>' for n, t in enumerate(V["takvim"]))
    sat = ""
    for k in V["kategoriler"]:
        h = "".join(f'<td data-gun="{n}"{" class=dolu" if t["kategori"] == k["kod"] else ""}>' + ('<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 1l2.6 8.4L23 12l-8.4 2.6L12 23l-2.6-8.4L1 12l8.4-2.6z"/></svg><span class="gizli">Yayın var</span>' if t["kategori"] == k["kod"] else "") + "</td>" for n, t in enumerate(V["takvim"]))
        sat += f'<tr><th scope="row"><a href="/content-studio/{k["kod"]}">{e(k["ad"])}</a><span>haftada {len(gunler(k["kod"]))}</span></th>{h}</tr>'
    pan = ""
    for n, t in enumerate(V["takvim"]):
        k = KAT[t["kategori"]]
        tas = "".join(f'<li><a href="/content-studio/{i["slug"]}">{e(i["baslik"])}</a></li>' for i in V["icerikler"] if i["kategori"] == k["kod"])
        pan += (f'<article class="cs-gun" id="gun-{n}" data-panel="{n}">{gorsel(k["gorsel"], "", "", "(max-width:900px) 40vw, 200px")}<div><p class="cs-gun-ad">{t["gun"]}</p>'
                f'<h3>{e(k["ad"])}</h3><p>{e(k["kisa"])}</p><p class="cs-gun-tas">Hazır taslaklar</p><ul>{tas}</ul></div></article>')
    return f"""<section class="cs-takvim" id="takvim">
 <div class="in cs-genis">
  <div class="cs-bas"><h2>Yayın takvimi</h2><p>Her günün bir konusu var. Güne dokunun, o serinin hazır taslaklarını görün.</p></div>
  <div class="cs-pano">
   <div class="cs-cizelge">
    <table>
     <caption class="gizli">Haftalık yayın planı: hangi gün hangi kategori yayınlanır</caption>
     <thead><tr><td class="cs-hafta" data-hafta>Haftalık plan</td>{bas}</tr></thead>
     <tbody>{sat}</tbody>
    </table>
   </div>
   <div class="cs-gunler" data-gunler>{pan}</div>
  </div>
 </div>
</section>"""


def salon():
    """3B galerinin (galeri3b/) bu sayfadaki sergisi: serilerin fotoğrafları ve yazı kapakları. WebGL yoksa aynı liste düz galeri kalır."""
    def eser(g, kat, ad, metin, alt, yol, bag, kendi):
        w, h, k = (1080, 1350, 540) if g in KATG else (1200, 960, 720)
        kunye = "Kendi projemizin ekranı" if kendi else "Fotoğraf: Unsplash arşivi, CC0 lisansı"
        return (f'<li data-kategori="{e(kat)}" data-kunye="{kunye}" data-orta="/img/cs/{g}.webp"{" data-butun" if kendi else ""}><a href="/img/cs/{g}.webp"><img src="/img/cs/{g}-k.webp" width="{k}" height="{h * k // w}" loading="lazy" decoding="async" alt="{e(alt)}"></a>'
                f'<h3>{e(ad)}</h3><p>{e(metin)}</p><a class="g3b-bag" href="{yol}">{bag}</a></li>')
    seri = [eser(k["gorsel"], "Seri", k["ad"], k["kisa"], k["alt"], f'/content-studio/{k["kod"]}', "Seriyi açın", False) for k in V["kategoriler"] if k["kod"] != "project-showcase"]
    yazi = [eser(i["gorsel"], KAT[i["kategori"]]["ad"], i["baslik"], i["ozet"], i["alt"], f'/content-studio/{i["slug"]}', "Yazıyı okuyun", i["kategori"] in ACIK) for i in V["icerikler"] if not i["gorsel"].startswith("bolunmus")]
    # dik seri fotoğrafları yazıların arasına dağılır
    sira = []
    for n, y in enumerate(yazi):
        sira.append(y)
        if n % 3 == 1 and seri: sira.append(seri.pop(0))
    liste = "\n   ".join(sira + seri)
    return f"""<section class="cs-salon" id="salon">
 <div class="in cs-genis">
  <div class="cs-bas"><h2>Yazıların arasında yürüyün</h2><p>Serilerin fotoğrafları ve projelerimizin ekranları aynı salonda asılı. Bir esere dokunun, oradan yazısını açın.</p></div>
 </div>
 <div class="g3b" data-g3b data-ust="İçerik Stüdyosu" data-baslik="Sergi salonuna girin" role="region" aria-label="İçerik Stüdyosu sergisi">
  <ol class="g3b-liste">
   {liste}
  </ol>
 </div>
 <div class="in cs-genis"><p class="cs-salon-not"><a href="/gallery">Büyük galeriyi gezin</a></p></div>
</section>"""


def ana_sayfa():
    diz = "".join(f"""
   <li class="cs-dizi-oge{' acik' if n == 0 else ''}"><a href="/content-studio/{k['kod']}">
    {gorsel(k['gorsel'], k['alt'], '', '(max-width:560px) 62vw, (max-width:640px) 90vw, min(37vw, 500px)')}
    <div class="cs-dizi-yazi"><span class="no">{k['no']}</span><h3>{e(k['ad'])}</h3><div class="cs-dizi-ac"><p>{e(k['kisa'])}</p><span class="cs-git">Kategoriyi aç</span></div></div></a></li>""" for n, k in enumerate(V["kategoriler"]))
    kartlar = "\n   ".join(kart(i) for i in V["icerikler"])
    suz = '<button type="button" data-kat="" aria-pressed="true">Tümü</button>' + "".join(f'<button type="button" data-kat="{k["kod"]}" aria-pressed="false">{e(k["ad"])}</button>' for k in V["kategoriler"])
    hepsi_demo = all(demo(i) for i in V["icerikler"])
    aciklama = ("Paylaşımlar henüz yayınlanmadı, kartlar bu yüzden ÖRNEK işaretli. Yazıların tamamı ise şimdiden okunabilir."
                if hepsi_demo else "ÖRNEK işaretli kartlar henüz yayınlanmadı. Diğerleri Instagram'daki gerçek gönderilere gider.")
    govde = f"""<section class="cs-acilis" data-isik>
 <picture>
  <source media="(max-aspect-ratio:4/5)" srcset="/img/cs/acilis-dik.webp" width="900" height="1600">
  <img class="cs-acilis-gorsel" src="/img/cs/acilis.webp" width="1920" height="1280" fetchpriority="high" alt="Bordo kadifenin önünde dağınık altın teller, mermer kaidenin üstünde düzenli bir altın sarmala dönüşüyor">
 </picture>
 <canvas aria-hidden="true"></canvas>
 <div class="in cs-acilis-yazi">
  <h1>İçerik <em>Stüdyosu</em></h1>
  <div class="cs-acilis-alt">
   <p class="cs-slogan">Fikir. Zekâ. Üretim.</p>
   <p class="cs-tanim">Yapay zekâ, tasarım ve dijital üretimi bir araya getirerek fikirleri etkileyici içeriklere dönüştürüyoruz.</p>
   <div class="cta"><a class="pill acik" data-ig href="{IG}" target="_blank" rel="noopener">Instagram'da takip edin</a><a class="link acik-link" href="#akis">İçeriklere bakın</a></div>
  </div>
 </div>
 <p class="cs-ipucu" aria-hidden="true">Işığı siz gezdirin</p>
</section>

<section class="cs-diziler" id="kategoriler">
 <div class="in cs-genis">
  <div class="cs-bas"><h2>Beş dizi, tek bakış.</h2><p>Bildiğimizi, nasıl yaptığımızı ve yaptığımız işi aynı masaya koyuyoruz.</p></div>
  <ol class="cs-dizi">{diz}
  </ol>
 </div>
</section>

<section class="cs-akis" id="akis">
 <div class="in cs-genis">
  <div class="cs-bas"><h2>Stüdyomuzdan akışınıza</h2><p>{aciklama} <a href="{IG}" data-ig target="_blank" rel="noopener">Instagram profilimiz</a></p></div>
  <div class="cs-suz" role="search" aria-label="İçeriklerde ara" hidden>
   <div class="cs-suz-kat" role="group" aria-label="Kategori">{suz}</div>
   <label class="cs-ara"><span class="gizli">İçeriklerde ara</span><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6.5"/><path d="M15.5 15.5L21 21"/></svg><input type="search" placeholder="Yazılarda ara" autocomplete="off" enterkeyhint="search"></label>
  </div>
  <p class="gizli" role="status" data-sonuc></p>
  <div class="cs-izgara">
   {kartlar}
  </div>
  <div class="cs-bos" hidden><p>Bu aramaya uyan yazı yok.</p><button class="pill acik" type="button">Bütün yazıları gösterin</button></div>
 </div>
</section>

{salon()}

{takvim()}

{kapanis()}

<dialog class="cs-pencere" aria-labelledby="cs-pencere-ad">
 <div class="cs-pencere-ic">
  <button class="cs-kapat" type="button" aria-label="Kapat"></button>
  <div class="cs-gezgin" data-gezgin><ol class="cs-serit" tabindex="0" aria-label="Paylaşım sayfaları; ok tuşlarıyla ya da parmakla gezin"></ol>
   <button class="cs-ok geri" type="button" aria-label="Önceki sayfa"></button><button class="cs-ok ileri" type="button" aria-label="Sonraki sayfa"></button></div>
  <div class="cs-pencere-yazi">
   <p class="cs-kunye"><span data-kategori></span><span data-durum></span><span data-tarih></span></p>
   <h2 id="cs-pencere-ad"></h2><p data-ozet></p>
   <p class="cs-sira" aria-live="polite"></p>
   <a class="pill acik" data-oku href="#">Yazının tamamını okuyun</a>
   <a class="link acik-link" data-insta href="{IG}" target="_blank" rel="noopener">Instagram profilimiz</a>
   <p class="cs-pencere-not" data-demo-not>Bu bir örnek kart. Instagram'da henüz yayınlanmadı.</p>
  </div>
 </div>
</dialog>"""
    veri = {"@context": "https://schema.org", "@graph": [
        {"@type": "CollectionPage", "@id": ALAN + "/content-studio#sayfa", "url": ALAN + "/content-studio", "name": "İçerik Stüdyosu | VİTRUDİO", "inLanguage": "tr",
         "isPartOf": {"@id": ALAN + "/#site"}, "publisher": {"@id": kabuk.SITE + "/#studyo"},
         "mainEntity": {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": n, "url": f"{ALAN}/content-studio/{i['slug']}", "name": i["baslik"]} for n, i in enumerate(V["icerikler"], 1)]}},
        kirinti_veri(("VİTRUDİO Academy", "/"), ("İçerik Stüdyosu", "/content-studio"))]}
    return sayfa("/content-studio", "İçerik Stüdyosu: yapay zekâ, tasarım ve üretim yazıları | VİTRUDİO",
                 "VİTRUDİO'nun içerik merkezi: yapay zekâ rehberleri, tasarım dönüşümleri, üretim süreçleri ve kendi projelerimiz. Haftalık yayın takvimiyle.",
                 govde, "cs-ana", "content-studio", "Bordo kadifenin önünde altın sarmal ve İçerik Stüdyosu yazısı", veri)


# ---------------------------------------------------------------- Arşiv (27 Aralık 2026): kubbeli salon ve deri ciltler. Eski ana_sayfa() ve takvim() duruyor, kullanılmıyor.
OK = "1"  # content-studio/okuma sürümü (açık kitap)
AS = "5"  # arsiv.css ve arsiv.js sürümü
KAPAK = {"ai-knowledge": "bordo", "before-after": "krem", "ai-workflow": "yesil", "digital-future": "koyu", "project-showcase": "taba"}
KEMER = json.load(open(os.path.join(BURASI, "salon", "salon.json"), encoding="utf-8"))["kemer"]
AYRAC = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 3.5h12v17l-6-4.6-6 4.6z"/></svg>'


def dakika(i):
    metin = " ".join(str(x) for b in i["govde"] for x in (b.get("p"), b.get("h"), b.get("not"), " ".join(b.get("ul", []) + b.get("ol", []))) if x)
    return max(2, round(len(metin.split()) / 180))


def cilt(i, bas="h2"):
    k = KAT[i["kategori"]]
    return (f'<article class="ra-k {KAPAK[i["kategori"]]}" data-slug="{i["slug"]}" data-kat="{i["kategori"]}" data-ilgili="{" ".join(i["ilgili"])}" data-ara="{e(aranan(i) + " " + k["ad"])}"><a href="/content-studio/{i["slug"]}">'
            f'<span class="ra-cilt"><i><h2>{e(i["baslik"].rstrip("."))}</h2></i><span class="ra-iz"></span><span class="ra-yol" hidden></span></span></a>'
            f'<div class="ra-alt"><span data-dk="{dakika(i)} dakika">{dakika(i)} dakika</span><button type="button" aria-pressed="false" aria-label="{e(i["baslik"])}: kaydedin">{AYRAC}</button></div></article>').replace("h2>", bas + ">")


def arsiv_sayfa():
    say = {k["kod"]: sum(i["kategori"] == k["kod"] for i in V["icerikler"]) for k in V["kategoriler"]}; n = len(V["icerikler"])
    tab = "".join(f'<li class="k{x}"><a href="/content-studio/{k["kod"]}" data-konu="{k["kod"]}">{e(k["ad"])}<small>{say[k["kod"]]} rehber</small></a></li>' for x, k in enumerate(V["kategoriler"]))
    konu = '<button type="button" data-konu="" aria-pressed="true">Tümü</button>' + "".join(f'<button type="button" data-konu="{k["kod"]}" aria-pressed="false">{e(k["ad"])}</button>' for k in V["kategoriler"]) + '<button type="button" data-konu="saklanan" aria-pressed="false" hidden>Kaydettiklerim</button>'
    govde = f"""<section class="ra-salon" aria-labelledby="ra-ad">
 <picture><source media="(max-width:760px)" srcset="/content-studio/arsiv/salon-dar.webp?v=2" width="1300" height="1612"><img src="/content-studio/arsiv/salon.webp?v=2" srcset="/content-studio/arsiv/salon-k.webp?v=2 1280w, /content-studio/arsiv/salon.webp?v=2 2080w, /content-studio/arsiv/salon-b.webp?v=2 3000w" sizes="100vw" width="2080" height="1040" fetchpriority="high" alt="Kubbeli arşiv salonu: iki katlı kitaplıklar, mermer sütunlar, ortada lambalı okuma masası ve büyük bir yerküre"></picture>
 <div class="ra-bas"><h1 id="ra-ad">İçerik Stüdyosu</h1><p>{n} rehber, {len(V["kategoriler"])} konu. Hepsi ücretsiz.</p></div>
 <ul class="ra-tab" aria-label="Konular">{tab}</ul>
</section>

<section class="ra" id="akis" aria-label="Rehberler">
 <div class="ra-ic">
  <div class="ra-ust"><label class="ra-ara"><span class="gizli">Rehberlerde ara</span><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6.5"/><path d="M15.5 15.5L21 21"/></svg><input type="search" placeholder="Rehberlerde arayın" autocomplete="off" enterkeyhint="search"></label>
   <div class="ra-konu" role="group" aria-label="Konu">{konu}</div></div>
  <p class="gizli" role="status" data-sayac></p>
  <a class="ra-devam" href="#" hidden><span>Kaldığınız yer</span><b></b><span data-oran></span><span>Devam edin</span></a>
  <div class="ra-raf">{"".join(cilt(i) for i in V["icerikler"])}</div>
  <p class="ra-bos" hidden>Buna uyan rehber yok. <button type="button">Hepsini gösterin</button></p>
 </div>
</section>

{kapanis()}"""
    veri = {"@context": "https://schema.org", "@graph": [
        {"@type": "CollectionPage", "@id": ALAN + "/content-studio#sayfa", "url": ALAN + "/content-studio", "name": "İçerik Stüdyosu | VİTRUDİO", "inLanguage": "tr",
         "isPartOf": {"@id": ALAN + "/#site"}, "publisher": {"@id": kabuk.SITE + "/#studyo"},
         "mainEntity": {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": x, "url": f"{ALAN}/content-studio/{i['slug']}", "name": i["baslik"]} for x, i in enumerate(V["icerikler"], 1)]}},
        kirinti_veri(("VİTRUDİO Academy", "/"), ("İçerik Stüdyosu", "/content-studio"))]}
    return sayfa("/content-studio", "İçerik Stüdyosu: yapay zekâ, tasarım ve üretim yazıları | VİTRUDİO",
                 "VİTRUDİO'nun içerik merkezi: yapay zekâ rehberleri, tasarım dönüşümleri, üretim süreçleri ve kendi projelerimiz. Arayın, kaydedin, kaldığınız yerden devam edin.",
                 govde, "cs-ana", "content-studio", "Bordo kadifenin önünde altın sarmal ve İçerik Stüdyosu yazısı", veri)


def kategori_sayfa(k):
    n = V["kategoriler"].index(k)
    son = V["kategoriler"][(n + 1) % 5]
    bic = "".join(f"<div><dt>{e(a)}</dt><dd>{e(b)}</dd></div>" for a, b in k["bicimler"])
    benim = [i for i in V["icerikler"] if i["kategori"] == k["kod"]]
    proje = ""
    if k["kod"] == "project-showcase":
        sat = ""
        for p in V["projeler"]:
            if p.get("gizli"): continue  # adı sitede gösterilmeyen proje
            ad = f'<a href="/content-studio/{p["yazi"]}">{e(p["ad"])}</a>' if p["yazi"] else e(p["ad"])
            site = f'<a class="cs-dis" href="{p["url"]}" target="_blank" rel="noopener" aria-label="Siteyi açın: {e(p["ad"])} (yeni sekmede)">Siteyi açın</a>' if p["url"] else ""
            sat += f'<li><h3>{ad}</h3><p>{e(p["ne"])}</p><p class="durum">{e(p["durum"])}</p>{site}</li>'
        proje = f'<section class="cs-projeler"><div class="in cs-genis"><h2>Projelerimiz</h2><ul>{sat}</ul></div></section>'
    govde = f"""<section class="cs-giris">
 <div class="in cs-genis">
  <div class="cs-giris-yazi">
   {kirinti(("İçerik Stüdyosu", "/content-studio", ''), (k["ad"], "", ""))}
   <h1>{e(k['ad'])}</h1>
   <p class="cs-giris-metin">{e(k['giris'])}</p>
   <p class="cs-giris-gun">Yayın günü: {ve(gunler(k['kod']))}</p>
  </div>
  <figure>{gorsel(k['gorsel'], k['alt'], '', '(max-width:820px) 92vw, 560px', True)}</figure>
 </div>
</section>
{proje}
<section class="cs-akis cs-kat-akis">
 <div class="in cs-genis">
  <h2>Bu serideki yazılar</h2>
  <div class="cs-izgara">{"".join(kart(i, bas="h3", acilir=False) for i in benim)}</div>
 </div>
</section>
<section class="cs-bicim">
 <div class="in cs-genis">
  <h2>Bu seride neler var?</h2>
  <dl>{bic}</dl>
  <p class="cs-olcut">{e(k['olcut'])}</p>
  <a class="cs-sonraki" href="/content-studio/{son['kod']}"><span>Sıradaki dizi</span><b>{e(son['ad'])}</b></a>
 </div>
</section>"""
    veri = {"@context": "https://schema.org", "@graph": [
        {"@type": "CollectionPage", "url": f"{ALAN}/content-studio/{k['kod']}", "name": k["ad"], "description": k["kisa"], "inLanguage": "tr", "isPartOf": {"@id": ALAN + "/content-studio#sayfa"}},
        kirinti_veri(("VİTRUDİO Academy", "/"), ("İçerik Stüdyosu", "/content-studio"), (k["ad"], "/content-studio/" + k["kod"]))]}
    return sayfa("/content-studio/" + k["kod"], f"{k['ad']} | VİTRUDİO İçerik Stüdyosu", k["kisa"], govde, "cs-kategori", k["kod"], k["alt"], veri)


def medya(i):
    if not i["medya"]: return ""
    o = ""
    for m in i["medya"]:
        if "video" in m:
            ic = f'<video controls playsinline preload="none" poster="/img/cs/{m["video"]}.webp" width="1280" height="854" aria-label="{e(m["alt"])}"><source src="/img/cs/{m["video"]}.mp4" type="video/mp4"></video>'
        else:
            ic = f'<a href="{m["gorsel"]}" aria-label="{e(m["yazi"])}: görseli büyük açın"><img src="{m["gorsel"]}" width="{m["en"]}" height="{m["boy"]}" loading="lazy" decoding="async" alt="{e(m["alt"])}"></a>'
        o += f'<figure class="{"dik" if m.get("boy", 0) > m.get("en", 1) else "yatay"}">{ic}<figcaption>{e(m["yazi"])}</figcaption></figure>'
    return f'<section class="cs-medya"><div class="in cs-genis"><h2>{"Görseller" if all("gorsel" in m for m in i["medya"]) else "Video"}</h2><div>{o}</div></div></section>'


def yazi_sayfa(i):
    k = KAT[i["kategori"]]
    arac = "".join(f"<li>{e(a)}</li>" for a in i["araclar"])
    kay = ('<section class="cs-kaynak"><h2>Kaynaklar</h2><ul>' + "".join(f'<li><a href="{u}" target="_blank" rel="noopener">{e(a)}</a></li>' for a, u in i["kaynaklar"]) + "</ul></section>") if i["kaynaklar"] else ""
    bag = f'<p class="cs-bag"><a class="pill" href="{i["bag"][1]}" target="_blank" rel="noopener">{e(i["bag"][0])}</a></p>' if i.get("bag") else ""
    ig_ad, ig_url = ("Gönderiyi Instagram'da açın", i["instagram"]) if i["instagram"] else ("Instagram profilimiz", IG)
    demo_not = "<p class=\"cs-demo-not\"><span class=\"cs-demo\">ÖRNEK</span> Bu paylaşım Instagram'da henüz yayınlanmadı.</p>" if demo(i) else ""
    yt = f'<p><a href="{i["youtube"]}" target="_blank" rel="noopener">Videoyu YouTube\'da açın</a></p>' if i["youtube"] else ""
    metin = " ".join(str(x) for b in i["govde"] for x in (b.get("p"), b.get("h"), b.get("not"), " ".join(b.get("ul", []) + b.get("ol", []))) if x)
    dk = max(2, round(len(metin.split()) / 180))
    govde = f"""<div class="ra-cizgi" aria-hidden="true"></div>
<article data-yazi="{i['slug']}">
<div class="ok" data-kitap="{KAPAK[i['kategori']]}">
<div class="ok-akis">
<header class="cs-giris cs-yazi-giris">
 <div class="in cs-genis">
  <figure>{gorsel(i['gorsel'], i['alt'], '', '(max-width:820px) 92vw, 560px', True)}</figure>
  <div class="cs-giris-yazi">
   {kirinti(("İçerik Stüdyosu", "/content-studio", ''), (k["ad"], "/content-studio/" + k["kod"], ''))}
   <h1>{e(i['baslik'])}</h1>
   <p class="cs-giris-metin">{e(i['ozet'])}</p>
   <p class="cs-giris-gun">{tarih(i) if i["tarih"] else ""}<span>{dk} dakikalık okuma</span></p>
   <button class="ra-sakla" type="button" aria-pressed="false" hidden>{AYRAC}<span>Kaydedin</span></button>
  </div>
 </div>
</header>
<div class="cs-oku">
 <div class="in cs-genis">
  <div class="cs-govde">
{chr(10).join('   ' + blok(b) for b in i['govde'])}
   {bag}
   {kay}
  </div>
  <aside class="cs-yan">
   <h2>Kullanılan araçlar</h2><ul>{arac}</ul>
   <h2>Kategori</h2><p><a href="/content-studio/{k['kod']}">{e(k['ad'])}</a></p>
   <h2>Bağlantılar</h2><p><a {'data-ig ' if demo(i) else ''}href="{ig_url}" target="_blank" rel="noopener">{ig_ad}</a></p>{yt}
   <p><button class="cs-paylas" type="button" data-paylas hidden>Bu yazıyı paylaşın</button></p>
  </aside>
 </div>
</div>
{medya(i)}
</div>
</div>
<section class="cs-paylasim" aria-labelledby="paylasim-ad">
 <div class="in cs-genis">
  <div class="cs-bas"><h2 id="paylasim-ad">Bu yazının paylaşım hali</h2>{demo_not}</div>
  <div class="cs-gezgin cs-gezgin-genis" data-gezgin><ol class="cs-serit" tabindex="0" aria-label="Paylaşım sayfaları; ok tuşlarıyla ya da parmakla gezin">{sayfalar(i, "(max-width:640px) 78vw, 340px")}</ol>
   <button class="cs-ok geri" type="button" aria-label="Önceki sayfa"></button><button class="cs-ok ileri" type="button" aria-label="Sonraki sayfa"></button></div>
 </div>
</section>
</article>
<section class="ra-ilgili">
 <div class="ra-ic"><h2>Buradan sonra</h2>
  <div class="ra-raf">{"".join(cilt(YAZI[s], "h3") for s in i["ilgili"])}</div>
 </div>
</section>"""
    makale = {"@type": "Article", "headline": i["baslik"], "description": i["ozet"], "inLanguage": "tr", "image": f"{ALAN}/img/cs/{i['gorsel']}.webp",
              "mainEntityOfPage": f"{ALAN}/content-studio/{i['slug']}", "articleSection": k["ad"], "author": {"@id": kabuk.SITE + "/#studyo"}, "publisher": {"@id": kabuk.SITE + "/#studyo"}}
    veri = {"@context": "https://schema.org", "@graph": [makale, {"@type": "Organization", "@id": kabuk.SITE + "/#studyo", "name": "VİTRUDİO", "url": kabuk.SITE + "/"},
            kirinti_veri(("VİTRUDİO Academy", "/"), ("İçerik Stüdyosu", "/content-studio"), (k["ad"], "/content-studio/" + k["kod"]), (i["baslik"], "/content-studio/" + i["slug"]))]}
    return sayfa("/content-studio/" + i["slug"], f"{i['baslik'].rstrip('.')} | VİTRUDİO", i["ozet"], govde, "cs-yazi", i["slug"], i["alt"], veri, "article")


cikti = {"content-studio.html": arsiv_sayfa()}
for k in V["kategoriler"]: cikti[f"content-studio/{k['kod']}.html"] = kategori_sayfa(k)
for i in V["icerikler"]: cikti[f"content-studio/{i['slug']}.html"] = yazi_sayfa(i)

if "--kontrol" in sys.argv:
    hata = []
    for ad, ic in cikti.items():
        y = os.path.join(KOK, ad)
        if not os.path.exists(y) or open(y, encoding="utf-8").read() != ic: hata.append(f"{ad}: güncel değil, uret.py çalıştırın")
        idler = set(re.findall(r'id="([^"]+)"', ic))
        for u in set(re.findall(r'(?:src|href|poster)="([^"]+)"', ic)) | {p.split()[0] for s in re.findall(r'srcset="([^"]+)"', ic) for p in s.split(", ")}:
            if u.startswith("#"):
                if len(u) > 1 and u[1:] not in idler: hata.append(f"{ad}: {u} yok")
                continue
            if not u.startswith("/"): continue
            t = u.split("?")[0].split("#")[0].lstrip("/")
            if t and not any(os.path.exists(os.path.join(KOK, t + s)) for s in ("", ".html")): hata.append(f"{ad}: {u} bulunamadı")
    for i in V["icerikler"]:
        if i["durum"] not in DURUM: hata.append(f"{i['slug']}: durum geçersiz")
        if (i["durum"] == "PUBLISHED") != bool(i["instagram"] or i["youtube"]): hata.append(f"{i['slug']}: PUBLISHED yalnız gönderi bağlantısıyla birlikte kullanılır")
        if i["kategori"] not in KAT: hata.append(f"{i['slug']}: kategori yok")
        if not os.path.exists(os.path.join(KOK, f"img/cs/og-{i['slug']}.jpg")): hata.append(f"og-{i['slug']}.jpg yok")
    print("\n".join(sorted(set(hata))) if hata else f"İçerik Stüdyosu: {len(cikti)} sayfa güncel, bağlantılar yerinde.")
    sys.exit(1 if hata else 0)

os.makedirs(os.path.join(KOK, "content-studio"), exist_ok=True)
for ad, ic in cikti.items(): open(os.path.join(KOK, ad), "w", encoding="utf-8").write(ic)
print(f"{len(cikti)} sayfa yazıldı.")
menu.yenile()  # site haritası
