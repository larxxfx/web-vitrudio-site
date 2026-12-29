"""İki sitenin ortak kabuğu: üst çubuk, alt bilgi ve sayfa başlığı. Tek kaynak burasıdır.
Satış sitesi (vitrudio.com) depo kökünde, VİTRUDİO Academy `academy/` klasöründedir; ikisi ayrı ayrı yayınlanır.
Menüyü ya da Academy'nin adresini değiştirmek için bolumler.json'u düzenleyip `python3 kaynak/evren/menu.py` çalıştırın."""
import json, os, re
from html import escape as k
BURASI = os.path.dirname(os.path.abspath(__file__))
KOK = os.path.dirname(os.path.dirname(BURASI))
EVREN = "48"  # yalnızca evren.css ya da evren.js değişince artırın
SURUM = "52"  # stil.css, evren.css, evren.js, site.js ya da ayarlar.js değişince artırın
_b = json.load(open(os.path.join(BURASI, "bolumler.json"), encoding="utf-8"))
SITE, AKADEMI = _b["satis"]["adres"], _b["akademi"]["adres"]
AKOK = os.path.join(KOK, _b["akademi"]["klasor"])
KOKLER = {"satis": KOK, "akademi": AKOK}
ADRES = {"satis": SITE, "akademi": AKADEMI}
# Yolun ilk parçası bunlardan biriyse sayfa Academy'dedir; geri kalan her yol satış sitesindedir.
AKADEMI_YOLLARI = [b["yol"].strip("/") for b in _b["akademi"]["bolumler"] if b["yol"].startswith("/")]
_AY = "|".join(AKADEMI_YOLLARI)

def site_bul(yol):
    return "akademi" if re.match(rf"/({_AY})(?:[/?#.]|$)", yol) else "satis"

def dosya(yol):
    """/journal/x -> <depo>/academy/journal/x.html"""
    yol = yol.split("#")[0].split("?")[0]
    return os.path.join(KOKLER[site_bul(yol)], (yol.strip("/") or "index") + ".html")

def kaynak_dosya(src, site):
    """Sitenin kendi klasöründeki görsel ya da dosya."""
    return os.path.join(KOKLER[site], src.lstrip("/"))

def coz(yol, site):
    """bolumler.json'daki yolu, o sitede yazılacak bağlantıya çevirir."""
    m = re.match(r"(satis|akademi):(.*)", yol)
    if not m: return yol
    return m[2] if m[1] == site else ADRES[m[1]] + m[2]

def uyarla(html, site):
    """İçerik dosyalarında yollar adressiz yazılır. Öbür siteye giden bağlantıların başına o sitenin adresini koyar;
    Academy sayfasında arama verisi ve paylaşım görseli de Academy adresini gösterir."""
    S = re.escape(SITE)
    if site == "satis":
        return re.sub(rf'href="(/(?:{_AY})(?=["/?#])[^"]*)"', lambda m: f'href="{AKADEMI}{m[1]}"', html)
    html = re.sub(rf"{S}(/(?:{_AY})(?=[\"/?#<])|/img/|/galeri3b/|/apple-touch-icon|/#site)", lambda m: AKADEMI + m[1], html)
    html = re.sub(rf'"name": "Ana sayfa", "item": "{S}/"', f'"name": "VİTRUDİO Academy", "item": "{AKADEMI}/"', html)
    # Academy'de olmayan her sayfa yolu satış sitesine gider: /projects/…, /contact, /gizlilik, /#paketler
    return re.sub(rf'href="(/(?!(?:{_AY})(?:["/?#]))(?:[\w-]+(?:/[\w-]+)*)?(?:#[\w-]+)?)"', lambda m: m[0] if m[1] == "/" else f'href="{SITE}{m[1]}"', html)

def ayar(ad):
    """ayarlar.js içindeki alanın değeri; boşsa boş metin."""
    m = re.search(rf'^\s*{ad}:\s*"([^"]*)"', open(os.path.join(KOK, "ayarlar.js"), encoding="utf-8").read(), re.M)
    return m[1] if m else ""

def var(yol, site="satis"):
    m = re.match(r"(satis|akademi):(.*)", yol)
    if m: site, yol = m[1], m[2]
    y = yol.split("#")[0]
    return os.path.exists(os.path.join(KOKLER[site], (y.strip("/") or "index") + ".html"))

def acik(site="satis"):
    return [b for b in _b[site]["bolumler"] if var(b["yol"], site)]

def marka(site):
    return "VİTRUDİO <em>Academy</em>" if site == "akademi" else "VİTRUDİO"

def menu(aktif="", gece=True, site="satis"):
    s = []
    for b in acik(site):
        if b.get("dugme"): continue
        c = ' aria-current="page"' if b["id"] == aktif else ""
        d = ' class="geri-don"' if b["id"] == "satis" else ' class="yalniz-dar"' if b.get("yan") else ""
        s.append(f'   <a{d} href="{coz(b["yol"], site)}"{c}><span class="kisa">{k(b["kisa"])}</span><span class="uzun">{k(b["ad"])}</span><small>{k(b["tarif"])}</small></a>')
    d = next(b for b in acik(site) if b.get("dugme"))
    c = ' aria-current="page"' if d["id"] == aktif else ""
    y = coz(d["yol"], site)
    s.append(f'   <a class="yalniz-dar" href="{y}"{c}><span class="uzun">{k(d["ad"])}</span><small>{k(d["tarif"])}</small></a>')
    # "yan": geniş ekranda menünün dışında, ana düğmenin yanında çerçeveli durur; telefonda menü satırıdır.
    dugme = "".join(f'<a class="yan-dugme" href="{coz(b["yol"], site)}">{k(b["kisa"])}</a>\n  ' for b in acik(site) if b.get("yan"))
    dugme += f'<a class="pill sm" href="{y}"{c}>{k(d["kisa"])}</a>'
    logo = "#ust" if aktif == "home" else "/"
    ev = "VİTRUDİO Academy ana sayfa" if site == "akademi" else "VİTRUDİO ana sayfa"
    return f'''<header class="bar{" gece" if gece else ""}{" akademi" if site == "akademi" else ""}">
 <nav class="in" aria-label="Ana menü">
  <a class="logo" href="{logo}" aria-label="{ev}"><img src="{"/img/v3/logo-altin.webp" if gece else "/img/v2/logo-isaret.webp"}" width="40" height="38" alt=""><span>{marka(site)}</span></a>
  <div class="links" id="menu">
{chr(10).join(s)}
  </div>
  {dugme}
  <button class="menu-dugme" type="button" aria-controls="menu" aria-expanded="false"><span class="gizli">Menüyü aç</span><i></i><i></i></button>
 </nav>
</header>'''

def alt(gece=True, site="satis"):
    menuler = "\n   ".join(f'<nav class="foot-menu{" ince" if g.get("ince") else ""}" aria-label="{k(g["ad"])}">' + "".join(f'<a href="{coz(b["yol"], site)}">{k(b["ad"])}</a>' for b in g["liste"] if var(b["yol"], site)) + "</nav>" for g in _b[site]["alt"])
    logo = '<img src="/img/v3/logo-altin.webp" width="96" height="91" loading="lazy" alt="VİTRUDİO logosu">' if gece else '<img src="/img/logo.webp" width="760" height="624" loading="lazy" alt="VİTRUDİO logosu">'
    ev = "VİTRUDİO Academy ana sayfa" if site == "akademi" else "VİTRUDİO ana sayfa"
    # Künye satırı ayarlar.js doldurulup menu.py çalıştırılınca kendiliğinden gelir.
    dolu = ", ".join(filter(None, map(ayar, ("sahip", "il", "vergi"))))
    kunye = f'\n  <p data-satir>Hizmet sağlayıcı: <span data-liste="sahip,il,vergi">{k(dolu)}</span></p>' if dolu else ""
    ad = "VİTRUDİO Academy" if site == "akademi" else f'<span data-k="ad">{k(ayar("ad"))}</span>'
    return f'''<footer class="foot{" gece" if gece else ""}">
 <div class="in foot-ust">
  <a href="/" class="foot-logo" aria-label="{ev}">{logo}</a>
  <div class="foot-menuler">
   {menuler}
  </div>
  <div class="sosyal">
   <a data-ig href="https://www.instagram.com/vitrudio/" target="_blank" rel="noopener me" aria-label="VİTRUDİO Instagram hesabı (yeni sekmede açılır)" title="Instagram">
    <svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3.5" y="3.5" width="17" height="17" rx="5"/><circle cx="12" cy="12" r="4"/><circle class="dolu" cx="17.2" cy="6.8" r="1"/></svg>
   </a>
   <a data-yt href="https://www.youtube.com/@vitrudio.studio" target="_blank" rel="noopener me" aria-label="VİTRUDİO YouTube kanalı (yeni sekmede açılır)" title="YouTube">
    <svg viewBox="0 0 24 24" aria-hidden="true"><rect x="2.5" y="5.5" width="19" height="13" rx="4"/><path class="dolu" d="M10 9.2v5.6l4.8-2.8z"/></svg>
   </a>
  </div>
 </div>
 <div class="in foot-alt">
  <p>{ad}, {k(_b[site]["imza"])}</p>{kunye}
  <p><a href="{coz("satis:/kosullar", site)}">Ödeme, iptal ve iade koşulları</a> <a href="{coz("satis:/gizlilik", site)}">Gizlilik ve KVKK aydınlatma metni</a></p>
 </div>
</footer>'''

def sayfa(yol, baslik, tarif, govde, aktif, gorsel="/img/paylasim.jpg", gorsel_alt="VİTRUDİO", sinif="gece", veri=None, tur="website", ek_bas="", gece=True, noindex=False):
    """Tam bir HTML sayfası döndürür. `yol` uzantısız site yoludur, ör. /projects/kats. Hangi sitede olduğu yoldan anlaşılır."""
    site = "akademi" if aktif == "akademi" else site_bul(yol)
    ak = site == "akademi"
    if ak: baslik = re.sub(r"\| VİTRUDİO$", "| VİTRUDİO Academy", baslik)
    ld = f'\n<script type="application/ld+json">\n{json.dumps(veri, ensure_ascii=False)}\n</script>' if veri else ""
    robots = "noindex" if noindex else "index, follow, max-image-preview:large"
    h = f'''<!DOCTYPE html>
<html lang="tr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{k(baslik)}</title>
<meta name="description" content="{k(tarif)}">
<meta name="robots" content="{robots}">
<meta name="theme-color" content="{"#1C060C" if gece else "#F8F4EC"}">
<link rel="canonical" href="{ADRES[site]}{yol}">
<meta property="og:type" content="{tur}">
<meta property="og:locale" content="tr_TR">
<meta property="og:site_name" content="{"VİTRUDİO Academy" if ak else "VİTRUDİO"}">
<meta property="og:url" content="{ADRES[site]}{yol}">
<meta property="og:title" content="{k(baslik)}">
<meta property="og:description" content="{k(tarif)}">
<meta property="og:image" content="{ADRES[site]}{gorsel}">
<meta property="og:image:alt" content="{k(gorsel_alt)}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.png" type="image/png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preload" href="/font/eb-garamond-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/stil.css?v={SURUM}">
<link rel="stylesheet" href="/evren.css?v={EVREN}">{f'{chr(10)}<link rel="stylesheet" href="/academy.css?v={SURUM}">' if ak else ""}
<script src="/site.js?v={SURUM}" defer></script>
<script src="/evren.js?v={SURUM}" defer></script>{ek_bas}{ld}
</head>
<body class="{sinif}">
<a class="atla" href="#ana">İçeriğe geç</a>
<!--menu:{aktif}-->
{menu(aktif, gece, site)}
<!--/menu-->
{govde}
<!--alt-->
{alt(gece, site)}
<!--/alt-->
<script src="/ayarlar.js?v={SURUM}"></script>
</body>
</html>
'''
    return uyarla(h, site)
