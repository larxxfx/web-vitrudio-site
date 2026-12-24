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
        if yol and not os.path.exists(os.path.join(kok, yol)):
            hata.append(f"{dosya}: '{yol}' bulunamadı")
# Arama motorlarına verilen fiyatlar sayfadakiyle aynı olmalı.
ana = open(os.path.join(kok, "index.html"), encoding="utf-8").read()
veri = json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', ana, re.S).group(1))
sayfa = {a: f.replace(".", "") for a, f in re.findall(r'class="pack[^>]*data-ad="([^"]+)" data-fiyat="([\d.]+) TL"', ana)}
arama = {t["itemOffered"]["name"]: t["price"] for t in veri["@graph"][0]["hasOfferCatalog"]["itemListElement"]}
if sayfa != arama:
    hata.append(f"index.html: arama verisindeki fiyatlar sayfadakiyle aynı değil: {arama} / {sayfa}")
print("\n".join(hata) if hata else "Her şey yerinde.")
sys.exit(1 if hata else 0)
