"""İki sitede de üst çubuğu, alt bilgiyi, site haritasını, yönlendirmeleri ve Academy'nin ortak dosyalarını yeniler.
Sayfada <!--menu:bolum--> … <!--/menu--> ve <!--alt--> … <!--/alt--> işaretleri arasını değiştirir; gerisine dokunmaz.
Koyu sayfada body sınıfı "gece" olur ya da işarete ":gece" eklenir: <!--menu:gallery:gece-->."""
import filecmp, glob, os, re, shutil, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kabuk import KOK, AKOK, KOKLER, ADRES, AKADEMI, AKADEMI_YOLLARI, menu, alt

# Kökteki tek kaynaktan Academy'ye aynen kopyalanan dosyalar. Kopyayı değil, köktekini düzenleyin.
ORTAK = ["stil.css", "evren.css", "evren.js", "site.js", "ayarlar.js", "favicon.png", "apple-touch-icon.png", "font/*",
         "img/logo.webp", "img/v2/logo-isaret.webp", "img/v3/logo-altin.webp", "img/v3/kadife.webp", "img/evren/ofice-sohbet*.webp",
         "galeri3b/galeri3b.js", "galeri3b/galeri3b.css", "galeri3b/sahne3b.js", "galeri3b/poster.webp", "galeri3b/KAYNAKLAR.md", "galeri3b/doku/*"]

def ortak_dosyalar():
    return sorted(os.path.relpath(f, KOK) for d in ORTAK for f in glob.glob(os.path.join(KOK, d)) if os.path.isfile(f))

def ortak():
    n = 0
    for f in ortak_dosyalar():
        a, b = os.path.join(KOK, f), os.path.join(AKOK, f)
        if os.path.exists(b) and filecmp.cmp(a, b, shallow=False): continue
        os.makedirs(os.path.dirname(b), exist_ok=True); shutil.copyfile(a, b); n += 1
    return n

def sayfalar(site):
    kok = KOKLER[site]
    for d, alt_d, f in os.walk(kok):
        alt_d[:] = [a for a in alt_d if not a.startswith(".") and a not in ("kaynak", "node_modules", "ornek", "img", "font", "panel", "sunucu") and not (site == "satis" and d == kok and a == os.path.basename(AKOK))]
        for a in f:
            if a.endswith(".html"): yield os.path.join(d, a)

def isaretli(yol, bas, son, icerik):
    """Dosyada iki işaret satırının arasını yeniler."""
    s = open(yol, encoding="utf-8").read()
    y = re.sub(rf"({re.escape(bas)}\n).*?({re.escape(son)})", lambda m: m[1] + icerik + m[2], s, flags=re.S)
    if y != s: open(yol, "w", encoding="utf-8").write(y)

def yonlendirmeler():
    """Taşınan sayfaların eski adresleri. Yol aynı kaldığı için bölüm başına üç satır yeter."""
    s = []
    for a in AKADEMI_YOLLARI:
        s += [f"/{a} {AKADEMI}/{a} 301", f"/{a}.html {AKADEMI}/{a} 301", f"/{a}/* {AKADEMI}/{a}/:splat 301"]
    # Daha önce paylaşılmış bağlantıların önizleme görselleri
    s += [f"/galeri3b/muze-paylasim.jpg {AKADEMI}/galeri3b/muze-paylasim.jpg 301", f"/img/cs/* {AKADEMI}/img/cs/:splat 301"]
    s += [f"/{y} {AKADEMI}/{y} 301" for y in sorted(os.path.relpath(f, AKOK) for f in glob.glob(os.path.join(AKOK, "img/evren/*paylas*.jpg")))]
    return "\n".join(s) + "\n"

def yenile():
    k = ortak(); isaretli(os.path.join(KOK, "_redirects"), "# akademi", "# /akademi", yonlendirmeler())
    for site, kok in KOKLER.items():
        n = 0; harita = []
        for y in sorted(sayfalar(site)):
            s = open(y, encoding="utf-8").read(); e = s
            gece = bool(re.search(r'<body[^>]*class="[^"]*\bgece\b', s))
            s = re.sub(r"(<!--menu:?([\w-]*)(:gece)?-->\n).*?(\n<!--/menu-->)", lambda m: m[1] + menu(m[2], gece or bool(m[3]), site) + m[4], s, flags=re.S)
            s = re.sub(r"(<!--alt(:gece)?-->\n).*?(\n<!--/alt-->)", lambda m: m[1] + alt(gece or bool(m[2]), site) + m[3], s, flags=re.S)
            if s != e: open(y, "w", encoding="utf-8").write(s); n += 1
            yol = re.sub(r"/?index$", "/", "/" + os.path.relpath(y, kok).replace(os.sep, "/")[:-5])
            if 'content="noindex' in s or yol == "/404": continue
            harita.append(yol)
        x = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
        x += [f"  <url><loc>{ADRES[site]}{y}</loc></url>" for y in harita] + ["</urlset>", ""]
        open(os.path.join(kok, "sitemap.xml"), "w", encoding="utf-8").write("\n".join(x))
        open(os.path.join(kok, "robots.txt"), "w", encoding="utf-8").write(f"User-agent: *\nAllow: /\n\nSitemap: {ADRES[site]}/sitemap.xml\n")
        print(f"{ADRES[site]}: {n} sayfa yenilendi, site haritasında {len(harita)} adres" + (f", {k} ortak dosya kopyalandı" if site == "akademi" and k else ""))

if __name__ == "__main__": yenile()
