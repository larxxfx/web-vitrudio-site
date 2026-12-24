"""Bütün sayfaların ortak kabuğu: üst çubuk, alt bilgi ve sayfa başlığı. Tek kaynak burasıdır.
Menüyü değiştirmek için bolumler.json'u düzenleyip `python3 kaynak/evren/menu.py` çalıştırın."""
import json, os, re
from html import escape as k
BURASI = os.path.dirname(os.path.abspath(__file__))
KOK = os.path.dirname(os.path.dirname(BURASI))
EVREN = "35"  # yalnızca evren.css ya da evren.js değişince artırın
SURUM = "34"  # stil.css, evren.css, evren.js, site.js ya da ayarlar.js değişince artırın
SITE = "https://vitrudio.com"
_b = json.load(open(os.path.join(BURASI, "bolumler.json"), encoding="utf-8"))

def ayar(ad):
    """ayarlar.js içindeki alanın değeri; boşsa boş metin."""
    m = re.search(rf'^\s*{ad}:\s*"([^"]*)"', open(os.path.join(KOK, "ayarlar.js"), encoding="utf-8").read(), re.M)
    return m[1] if m else ""

def acik():
    return [b for b in _b["bolumler"] if os.path.exists(os.path.join(KOK, b["dosya"]))]

def menu(aktif="", gece=True):
    s = []
    for b in acik():
        if b.get("dugme"): continue
        c = ' aria-current="page"' if b["id"] == aktif else ""
        s.append(f'   <a href="{b["yol"]}"{c}><span class="kisa">{k(b["kisa"])}</span><span class="uzun">{k(b["ad"])}</span><small>{k(b["tarif"])}</small></a>')
    d = next((b for b in acik() if b.get("dugme")), None)
    if d:
        c = ' aria-current="page"' if d["id"] == aktif else ""
        s.append(f'   <a class="yalniz-dar" href="{d["yol"]}"{c}><span class="uzun">{k(d["ad"])}</span><small>{k(d["tarif"])}</small></a>')
        dugme = f'<a class="pill sm" href="{d["yol"]}"{c}>{k(d["kisa"])}</a>'
    else:
        dugme = '<a class="pill sm" data-wa href="/#iletisim">Teklif al</a>'
    logo = "#ust" if aktif == "home" else "/"
    return f'''<header class="bar{" gece" if gece else ""}">
 <nav class="in" aria-label="Ana menü">
  <a class="logo" href="{logo}" aria-label="VİTRUDİO ana sayfa"><img src="{"/img/v3/logo-altin.webp" if gece else "/img/v2/logo-isaret.webp"}" width="40" height="38" alt=""><span>VİTRUDİO</span></a>
  <div class="links" id="menu">
{chr(10).join(s)}
  </div>
  {dugme}
  <button class="menu-dugme" type="button" aria-controls="menu" aria-expanded="false"><span class="gizli">Menüyü aç</span><i></i><i></i></button>
 </nav>
</header>'''

def liste():
    """Ana sayfadaki bölüm listesi: <!--bolumler--> işaretinin arası."""
    return "\n".join(f'   <li><a href="{b["yol"]}"><b>{k(b["ad"])}</b><span>{k(b["tarif"])}</span></a></li>' for b in acik() if b["id"] not in ("home", "paketler", "contact"))

def alt(gece=True):
    bol = "".join(f'<a href="{b["yol"]}">{k(b["ad"])}</a>' for b in acik() if b["id"] not in ("home", "paketler"))
    stu = "".join(f'<a href="{b["yol"]}">{k(b["ad"])}</a>' for b in _b["studyo"])
    logo = '<img src="/img/v3/logo-altin.webp" width="96" height="91" loading="lazy" alt="VİTRUDİO logosu">' if gece else '<img src="/img/logo.webp" width="760" height="624" loading="lazy" alt="VİTRUDİO logosu">'
    # Künye satırı ayarlar.js doldurulup menu.py çalıştırılınca kendiliğinden gelir.
    dolu = ", ".join(filter(None, map(ayar, ("sahip", "il", "vergi"))))
    kunye = f'\n  <p data-satir>Hizmet sağlayıcı: <span data-liste="sahip,il,vergi">{k(dolu)}</span></p>' if dolu else ""
    return f'''<footer class="foot{" gece" if gece else ""}">
 <div class="in foot-ust">
  <a href="/" class="foot-logo" aria-label="VİTRUDİO ana sayfa">{logo}</a>
  <div class="foot-menuler">
   <nav class="foot-menu" aria-label="Bölümler">{bol}</nav>
   <nav class="foot-menu ince" aria-label="Stüdyo">{stu}</nav>
  </div>
  <div class="sosyal">
   <a data-ig href="https://www.instagram.com/vitrudio/" target="_blank" rel="noopener me" aria-label="VİTRUDİO Instagram hesabı (yeni sekmede açılır)" title="Instagram">
    <svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3.5" y="3.5" width="17" height="17" rx="5"/><circle cx="12" cy="12" r="4"/><circle class="dolu" cx="17.2" cy="6.8" r="1"/></svg>
   </a>
   <a data-yt href="https://youtube.com/@vitrudio" target="_blank" rel="noopener me" aria-label="VİTRUDİO YouTube kanalı (yeni sekmede açılır)" title="YouTube">
    <svg viewBox="0 0 24 24" aria-hidden="true"><rect x="2.5" y="5.5" width="19" height="13" rx="4"/><path class="dolu" d="M10 9.2v5.6l4.8-2.8z"/></svg>
   </a>
  </div>
 </div>
 <div class="in foot-alt">
  <p><span data-k="ad">{k(ayar("ad"))}</span>, yaratıcı teknoloji ve web tasarım stüdyosu.</p>{kunye}
  <p><a href="/gizlilik">Gizlilik ve KVKK aydınlatma metni</a></p>
 </div>
</footer>'''

def sayfa(yol, baslik, tarif, govde, aktif, gorsel="/img/paylasim.jpg", gorsel_alt="VİTRUDİO", sinif="gece", veri=None, tur="website", ek_bas="", gece=True, noindex=False):
    """Tam bir HTML sayfası döndürür. `yol` uzantısız site yoludur, ör. /projects/kats"""
    ld = f'\n<script type="application/ld+json">\n{json.dumps(veri, ensure_ascii=False)}\n</script>' if veri else ""
    robots = "noindex" if noindex else "index, follow, max-image-preview:large"
    return f'''<!DOCTYPE html>
<html lang="tr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{k(baslik)}</title>
<meta name="description" content="{k(tarif)}">
<meta name="robots" content="{robots}">
<meta name="theme-color" content="{"#1C060C" if gece else "#F8F4EC"}">
<link rel="canonical" href="{SITE}{yol}">
<meta property="og:type" content="{tur}">
<meta property="og:locale" content="tr_TR">
<meta property="og:site_name" content="VİTRUDİO">
<meta property="og:url" content="{SITE}{yol}">
<meta property="og:title" content="{k(baslik)}">
<meta property="og:description" content="{k(tarif)}">
<meta property="og:image" content="{SITE}{gorsel}">
<meta property="og:image:alt" content="{k(gorsel_alt)}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.png" type="image/png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preload" href="/font/instrument-serif-latin-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/stil.css?v={SURUM}">
<link rel="stylesheet" href="/evren.css?v={EVREN}">
<script src="/site.js?v={SURUM}" defer></script>
<script src="/evren.js?v={SURUM}" defer></script>{ek_bas}{ld}
</head>
<body class="{sinif}">
<a class="atla" href="#ana">İçeriğe geç</a>
<!--menu:{aktif}-->
{menu(aktif, gece)}
<!--/menu-->
{govde}
<!--alt-->
{alt(gece)}
<!--/alt-->
<script src="/ayarlar.js?v={SURUM}"></script>
</body>
</html>
'''
