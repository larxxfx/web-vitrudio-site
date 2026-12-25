"""Bütün sayfalardaki üst çubuğu, alt bilgiyi ve site haritasını yeniler.
Sayfada <!--menu:bolum--> … <!--/menu--> ve <!--alt--> … <!--/alt--> işaretleri arasını değiştirir; gerisine dokunmaz.
Koyu sayfada body sınıfı "gece" olur ya da işarete ":gece" eklenir: <!--menu:gallery:gece-->."""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kabuk import KOK, SITE, menu, alt, liste

def sayfalar():
    for d, alt_d, f in os.walk(KOK):
        alt_d[:] = [a for a in alt_d if not a.startswith(".") and a not in ("kaynak", "node_modules", "academy", "ornek", "img", "font")]
        for a in f:
            if a.endswith(".html"): yield os.path.join(d, a)

def yenile():
    n = 0; harita = []
    for y in sorted(sayfalar()):
        s = open(y, encoding="utf-8").read(); e = s
        gece = bool(re.search(r'<body[^>]*class="[^"]*\bgece\b', s))
        s = re.sub(r"(<!--menu:?([\w-]*)(:gece)?-->\n).*?(\n<!--/menu-->)", lambda m: m[1] + menu(m[2], gece or bool(m[3])) + m[4], s, flags=re.S)
        s = re.sub(r"(<!--alt(:gece)?-->\n).*?(\n<!--/alt-->)", lambda m: m[1] + alt(gece or bool(m[2])) + m[3], s, flags=re.S)
        s = re.sub(r"(<!--bolumler-->\n).*?(\n *<!--/bolumler-->)", lambda m: m[1] + liste() + m[2], s, flags=re.S)
        if s != e: open(y, "w", encoding="utf-8").write(s); n += 1
        yol = "/" + os.path.relpath(y, KOK).replace(os.sep, "/")[:-5]
        yol = re.sub(r"/?index$", "/", yol)
        if 'content="noindex' in s or yol == "/404": continue
        harita.append(yol)
    x = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    x += [f"  <url><loc>{SITE}{y}</loc></url>" for y in harita] + ["</urlset>", ""]
    open(os.path.join(KOK, "sitemap.xml"), "w", encoding="utf-8").write("\n".join(x))
    print(f"{n} sayfa yenilendi, site haritasında {len(harita)} adres")

if __name__ == "__main__": yenile()
