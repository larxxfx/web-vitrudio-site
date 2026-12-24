"""Yayın öncesi kontrol: boş ayar, kırık yerel bağlantı ve eksik dosya."""
import json, os, re, sys
kok = os.path.dirname(os.path.abspath(__file__))
hata = []
ayar = open(os.path.join(kok, "ayarlar.js"), encoding="utf-8").read()
for ad, deger in re.findall(r'^\s*(\w+):\s*"([^"]*)"', ayar, re.M):
    if not deger:
        hata.append(f"ayarlar.js: '{ad}' boş")
for dosya in [f for f in os.listdir(kok) if f.endswith(".html")]:
    html = open(os.path.join(kok, dosya), encoding="utf-8").read()
    for yol in re.findall(r'(?:src|href)="([^"#:]+)"', html):
        yol = yol.split("?")[0].lstrip("/")
        if yol and not any(os.path.exists(os.path.join(kok, yol + ek)) for ek in ("", ".html")):  # /content-studio gibi uzantısız adresler
            hata.append(f"{dosya}: '{yol}' bulunamadı")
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
