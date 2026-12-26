"""Bilgi Atlası'nın içerik listesi: beş bölge ve altındaki gerçek sayfalar. Yalnız Python 3 ister.
Hem harita (kaynak/atlas/kabartma.py) hem ana sayfa (akademi.py) buradan okur."""
import json, os, re
from kabuk import AKOK, BURASI, KOK

def oku(ad): return json.load(open(os.path.join(BURASI, "veri", ad + ".json"), encoding="utf-8"))
def bolgeler(): return oku("atlas")["bolgeler"]
def rotalar(): return [y["adimlar"] for y in oku("yollar")["yollar"]]

def kelime(yol):
    """Sayfanın ana metnindeki kelime sayısı; menü, ilgili bağlantılar ve gizli metin sayılmaz."""
    d = os.path.join(AKOK, yol.strip("/") + ".html")
    if not os.path.exists(d): return 0
    s = re.search(r"<main.*?</main>", open(d, encoding="utf-8").read(), re.S)[0]
    s = re.sub(r'<(script|style|svg|nav|template|button)\b.*?</\1>|<section class="(?:ev-ilgili|cs-kapanis|cs-ilgili)[^>]*>.*?</section>', " ", s, flags=re.S)
    return len(re.sub(r"<[^>]+>", " ", s).split())

def kapali():
    """Yayında olmayan bölgeler. Haritada yerleri durur, içerikleri listelenmez, bağlantıları olmaz."""
    return {"deney"} if oku("deneyler").get("gizli") else set()

def icerikler(hepsi=False):
    """hepsi=True yalnız harita hesabı içindir: kapalı bölgenin tepeleri arazide kalır, bölge geri açılınca harita yeniden çizilmez."""
    A = oku("atlas"); ad = A["adlar"]; tarih = A["yayin"]
    cs = json.load(open(os.path.join(KOK, "kaynak", "content-studio", "icerik.json"), encoding="utf-8")); kat = {c["kod"]: c["ad"] for c in cs["kategoriler"]}
    L = [{"bolge": "rehber", "yol": f"/content-studio/{i['slug']}", "ad": i["baslik"].rstrip("."), "ozet": i["ozet"], "kat": kat[i["kategori"]], "tarih": i["tarih"] or tarih.get(i["slug"], ""), "seri": i["kategori"],
          "gorsel": f"/img/cs/{i['gorsel']}", "boy": (1200, 960, 720), "alt": i["alt"]} for i in cs["icerikler"]]
    for bolge, dosya, liste, yer in (("deney", "deneyler", "deneyler", "experiments"), ("arac", "araclar", "araclar", "toolbox"), ("yazi", "dergi", "yazilar", "journal")):
        v = oku(dosya)
        for i in v[liste]:
            x = {"bolge": bolge, "yol": f"/{yer}/{i['slug']}", "ad": i["ad"], "ozet": i["ozet"], "kat": v["kategoriler"][i["kategori"]], "tarih": (tarih.get(i["slug"]) or i["tarih"]) if bolge == "arac" else i["tarih"], "ham": i}
            if i.get("gorsel"): x.update(gorsel=f"/img/evren/{i['gorsel']}", boy=(1500, 1000, 750), alt=i["gorselAlt"])
            L.append(x)
    salon = ["Ana salon"]; eser = [0]
    for e in json.load(open(os.path.join(KOK, "kaynak", "galeri3b", "eserler.json"), encoding="utf-8"))["gallery.html"]:
        if "salon" in e: salon.append(e["salon"]); eser.append(0)
        else: eser[-1] += 1
    L += [{"bolge": "lab", "yol": "/gallery" + (f"#salon-{n}" if n else ""), "ad": s, "ozet": f"{eser[n]} eser", "kat": "3B Dijital Galeri", "tarih": "", "eser": eser[n]} for n, s in enumerate(salon)]
    for i in L: i["kelime"] = 0 if i["bolge"] == "lab" else kelime(i["yol"]); i["harita"] = ad.get(i["yol"], i["ad"])
    en = max(i["kelime"] for i in L); az = min(i["kelime"] for i in L if i["kelime"])
    for i in L: i["agirlik"] = .5 if i["bolge"] == "lab" or not i["kelime"] else (i["kelime"] - az) / (en - az)
    return L if hepsi else [i for i in L if i["bolge"] not in kapali()]
