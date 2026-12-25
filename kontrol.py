"""Yayın öncesi kontrol: boş ayar, kırık yerel bağlantı, eksik dosya, yinelenen kimlik ve eksik alt metni."""
import json, os, re, sys
kok = os.path.dirname(os.path.abspath(__file__))
hata = []
ayar = open(os.path.join(kok, "ayarlar.js"), encoding="utf-8").read()
for ad, deger in re.findall(r'^\s*(\w+):\s*"([^"]*)"', ayar, re.M):
    if not deger:
        hata.append(f"ayarlar.js: '{ad}' boş")
def var_mi(yol):  # Cloudflare gibi: /projects -> projects.html, /gallery -> gallery/index.html
    y = os.path.join(kok, yol)
    return os.path.isfile(y) or os.path.isfile(y + ".html") or os.path.isfile(os.path.join(y, "index.html"))
sayfalar = []
for d, alt, f in os.walk(kok):
    alt[:] = [a for a in alt if not a.startswith(".") and a not in ("kaynak", "node_modules", "academy")]
    sayfalar += [os.path.relpath(os.path.join(d, a), kok) for a in f if a.endswith(".html")]
for dosya in sorted(sayfalar):
    html = open(os.path.join(kok, dosya), encoding="utf-8").read()
    for yol in re.findall(r'(?:src|href|data-buyuk)="([^"#:]+)(?:#[^"]*)?"', html):
        ham = yol.split("?")[0]
        if ham == "/": continue
        yol = ham.lstrip("/") if ham.startswith("/") else os.path.normpath(os.path.join(os.path.dirname(dosya), ham))
        if yol and not var_mi(yol):
            hata.append(f"{dosya}: '{ham}' bulunamadı")
    for yol in re.findall(r'property="og:image" content="https://vitrudio\.com/([^"]+)"', html):
        if not var_mi(yol): hata.append(f"{dosya}: paylaşım görseli '{yol}' bulunamadı")
    kimlik = re.findall(r'\sid="([^"]+)"', html)
    for x in {x for x in kimlik if kimlik.count(x) > 1}: hata.append(f"{dosya}: '{x}' kimliği iki kez var")
    if re.search(r'<img(?![^>]*\salt=)', html): hata.append(f"{dosya}: alt metni olmayan görsel var")
    if "\u2014" in re.sub(r"<!--.*?-->", "", html, flags=re.S): hata.append(f"{dosya}: metinde uzun tire var")
# Arama motorlarına verilen fiyatlar sayfadakiyle aynı olmalı.
ana = open(os.path.join(kok, "index.html"), encoding="utf-8").read()
veri = json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', ana, re.S).group(1))
sayfa = {a: f.replace(".", "") for a, f in re.findall(r'class="pack[^>]*data-ad="([^"]+)" data-fiyat="([\d.]+) TL"', ana)}
arama = {t["itemOffered"]["name"]: t["price"] for t in veri["@graph"][0]["hasOfferCatalog"]["itemListElement"]}
if sayfa != arama:
    hata.append(f"index.html: arama verisindeki fiyatlar sayfadakiyle aynı değil: {arama} / {sayfa}")
# Her pakette kartın üstündeki fiyat, WhatsApp mesajına giden fiyatla aynı olmalı; sayfa açıklaması en düşük fiyatı söylemeli.
for ad, fiyat, govde in re.findall(r'data-ad="([^"]+)" data-fiyat="([^"]+)">(.*?)</article>', ana, re.S):
    if f">{fiyat}</p>" not in govde:
        hata.append(f"index.html: '{ad}' kartındaki fiyat data-fiyat ile aynı değil")
if "Vitrin" in sayfa:
    yazi = f"{int(sayfa['Vitrin']):,}".replace(",", ".") + " TL"
    for yer in re.findall(r'<meta (?:name|property)="(?:og:)?description" content="([^"]+)"', ana) + re.findall(r'class="hero-fiyat"[^>]*>(.*?)</p>', ana):
        if yazi not in yer:
            hata.append(f"index.html: Vitrin fiyatı ({yazi}) şu cümlede yok: {yer[:60]}…")
print("\n".join(hata) if hata else "Her şey yerinde.")
sys.exit(1 if hata else 0)
