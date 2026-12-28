"""Yayın öncesi kontrol: boş ayar, kırık yerel bağlantı, eksik dosya, yinelenen kimlik ve eksik alt metni."""
import json, os, re, sys
kok = os.path.dirname(os.path.abspath(__file__))
hata = []
ayar = open(os.path.join(kok, "ayarlar.js"), encoding="utf-8").read()
for ad, deger in re.findall(r'^\s*(\w+):\s*"([^"]*)"', ayar, re.M):
    if not deger:
        hata.append(f"ayarlar.js: '{ad}' boş")
sys.path.insert(0, os.path.join(kok, "kaynak", "evren"))
from kabuk import KOKLER, ADRES, site_bul
import menu
def var_mi(yol, site):  # Cloudflare gibi: /projects -> projects.html, /gallery -> gallery/index.html
    y = os.path.join(KOKLER[site], yol)
    return os.path.isfile(y) or os.path.isfile(y + ".html") or os.path.isfile(os.path.join(y, "index.html"))
for site, k in KOKLER.items():  # satış sitesi kökte, Academy academy/ klasöründe
    oteki = "satis" if site == "akademi" else "akademi"
    sayfalar = []
    for d, alt, f in os.walk(k):
        alt[:] = [a for a in alt if not a.startswith(".") and a not in ("kaynak", "node_modules") and os.path.join(d, a) != KOKLER["akademi"]]
        sayfalar += [os.path.relpath(os.path.join(d, a), k) for a in f if a.endswith(".html")]
    for dosya in sorted(sayfalar):
        html = open(os.path.join(k, dosya), encoding="utf-8").read(); etiket = f"{site}/{dosya}"
        srcset = [p.split()[0] for s in re.findall(r'srcset="([^"]+)"', html) for p in s.split(", ")]
        for yol in re.findall(r'(?:src|href|data-buyuk|data-orta)="([^"#:]+)(?:#[^"]*)?"', html) + srcset:
            ham = yol.split("?")[0]
            if ham == "/": continue
            yol = ham.lstrip("/") if ham.startswith("/") else os.path.normpath(os.path.join(os.path.dirname(dosya), ham))
            if yol and not var_mi(yol, site): hata.append(f"{etiket}: '{ham}' bulunamadı")
        # Öbür siteye giden bağlantının sayfası orada gerçekten olmalı; çapa varsa o da.
        for yol, capa in re.findall(rf'href="{re.escape(ADRES[oteki])}/?([^"#?]*)(?:\?[^"#]*)?(?:#([^"]*))?"', html):
            h = os.path.join(KOKLER[oteki], (yol or "index") + ".html")
            if not os.path.isfile(h): hata.append(f"{etiket}: {ADRES[oteki]}/{yol} bulunamadı")
            elif capa and f'id="{capa}"' not in open(h, encoding="utf-8").read(): hata.append(f"{etiket}: {ADRES[oteki]}/{yol}#{capa} yok")
        m = re.search(r'rel="canonical" href="([^"]+)"', html)
        beklenen = ADRES[site] + "/" + re.sub(r"(^|/)index$", "", dosya[:-5])
        if m and m[1] != beklenen: hata.append(f"{etiket}: canonical {m[1]}, olması gereken {beklenen}")
        for a, yol in re.findall(r'property="og:image" content="(https://[^/"]+)/([^"]+)"', html):
            if a != ADRES[site] or not var_mi(yol, site): hata.append(f"{etiket}: paylaşım görseli '{a}/{yol}' bulunamadı")
        kimlik = re.findall(r'\sid="([^"]+)"', html)
        for x in {x for x in kimlik if kimlik.count(x) > 1}: hata.append(f"{etiket}: '{x}' kimliği iki kez var")
        if re.search(r'<img(?![^>]*\salt=)', html): hata.append(f"{etiket}: alt metni olmayan görsel var")
        if "\u2014" in re.sub(r"<!--.*?-->", "", html, flags=re.S): hata.append(f"{etiket}: metinde uzun tire var")
        for v in re.findall(r'<script type="application/ld\+json">(.*?)</script>', html, re.S): json.loads(v)
# Academy'deki ortak dosyalar köktekilerle aynı olmalı.
for f in menu.ortak_dosyalar():
    b = os.path.join(KOKLER["akademi"], f)
    if not os.path.exists(b) or open(b, "rb").read() != open(os.path.join(kok, f), "rb").read(): hata.append(f"academy/{f}: köktekiyle aynı değil. python3 kaynak/evren/menu.py çalıştırın")
# Yönlendirmeler güncel olmalı; hiçbir Academy yolu satış sitesinde kalmamalı.
if menu.yonlendirmeler() not in open(os.path.join(kok, "_redirects"), encoding="utf-8").read(): hata.append("_redirects: eski. python3 kaynak/evren/menu.py çalıştırın")
# Arama motorlarına verilen fiyatlar sayfadakiyle aynı olmalı.
ana = open(os.path.join(kok, "index.html"), encoding="utf-8").read()
veri = json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', ana, re.S).group(1))
sayfa = {a: f.replace(".", "") for a, f in re.findall(r'class="pack[^>]*data-ad="([^"]+)" data-fiyat="([\d.]+) TL"', ana)}
arama = {t["itemOffered"]["name"]: t["price"] for t in veri["@graph"][0]["hasOfferCatalog"]["itemListElement"]}
if sayfa != arama:
    hata.append(f"index.html: arama verisindeki fiyatlar sayfadakiyle aynı değil: {arama} / {sayfa}")
# Her pakette kartın üstündeki fiyat, WhatsApp mesajına giden fiyatla aynı olmalı; sayfa açıklaması en düşük fiyatı söylemeli.
for ad, fiyat, kampanyali, govde in re.findall(r'data-ad="([^"]+)" data-fiyat="([^"]+)"(?: data-kampanyali="([^"]+)")?>(.*?)</article>', ana, re.S):
    yazan = re.sub(r"<[^>]+>", "", re.search(r'<p class="(?:mini-fiyat|price)">(.*?)</p>', govde, re.S)[1])
    beklenen = f"Önceki fiyat: {fiyat} Kampanya fiyatı: {re.sub("'den$", "'den başlar", kampanyali)}" if kampanyali else fiyat
    if yazan != beklenen:
        hata.append(f"index.html: '{ad}' kartında '{yazan}' yazıyor, olması gereken '{beklenen}'")
    sayi = lambda f: int(re.match(r"[\d.]+", f)[0].replace(".", ""))
    if kampanyali and sayi(kampanyali) >= sayi(fiyat):
        hata.append(f"index.html: '{ad}' kampanya fiyatı normal fiyattan düşük değil")
# Konu sayfaları (kaynak/evren/konular.py) fiyatı ana sayfadan alır; kampanya açılıp kapanınca ya da fiyat değişince yeniden üretilmeli.
import konular
for sayfa_adi, ad in (("dijital-buket", "Dijital buket ve mektup"), ("surpriz-sayfa", "Sürpriz sayfa"), ("davet-sitesi", "Düğün ve davet sitesi")):
    if konular.fiyat_kucuk(ad) not in open(os.path.join(kok, sayfa_adi + ".html"), encoding="utf-8").read(): hata.append(f"{sayfa_adi}.html: fiyatı eski. python3 kaynak/evren/uret.py çalıştırın")
for a, q in konular.paketler().items():
    if q["fiyat"] not in open(os.path.join(kok, "web-sitesi-fiyatlari.html"), encoding="utf-8").read(): hata.append(f"web-sitesi-fiyatlari.html: {a} fiyatı eski. python3 kaynak/evren/uret.py çalıştırın")
if not re.search(r'id="kucuk-paketler" data-kampanya="(?:acik|kapali)"', ana):
    hata.append('index.html: data-kampanya yalnız "acik" ya da "kapali" olabilir')
if "Vitrin" in sayfa:
    yazi = f"{int(sayfa['Vitrin']):,}".replace(",", ".") + " TL"
    for yer in re.findall(r'<meta (?:name|property)="(?:og:)?description" content="([^"]+)"', ana) + re.findall(r'class="hero-fiyat"[^>]*>(.*?)</p>', ana):
        if yazi not in yer:
            hata.append(f"index.html: Vitrin fiyatı ({yazi}) şu cümlede yok: {yer[:60]}…")
print("\n".join(hata) if hata else "Her şey yerinde.")
sys.exit(1 if hata else 0)
