"""eserler.json'daki listeleri sayfalardaki <!--eserler--> işaretlerinin arasına yazar."""
import json, os, re, struct, sys
from html import escape
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "evren"))
import kabuk
KOK = kabuk.AKOK  # müze Academy sitesindedir
def boy(yol):
    b = open(yol, "rb").read(40)
    if b[12:16] == b"VP8 ": return tuple(x & 0x3fff for x in struct.unpack("<HH", b[26:30]))
    if b[12:16] == b"VP8L": n = struct.unpack("<I", b[21:25])[0]; return (n & 0x3fff) + 1, ((n >> 14) & 0x3fff) + 1
    return 1 + int.from_bytes(b[24:27], "little"), 1 + int.from_bytes(b[27:30], "little")
veri = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "eserler.json"), encoding="utf-8"))
for sayfa, liste in veri.items():
    yol = os.path.join(KOK, sayfa)
    if sayfa == "_" or not os.path.exists(yol): continue
    s = []
    no = 0
    for e in liste:
        if "salon" in e: no += 1; s.append(f'  <li class="g3b-salon" id="salon-{no}"><h2><span>{no:02d}</span> {escape(e["salon"])}</h2><p>{escape(e["yazi"])}</p></li>'); continue
        f = "/galeri3b/foto/" + e["dosya"]; w, h = boy(KOK + f + "-k.webp"); k = e.get("kunye", "Fotoğraf: Unsplash arşivi, CC0 lisansı")
        oz = "".join(f' data-{a}="{escape(str(e[a]))}"' for a in ("kategori", "tarih") if e.get(a)) + (" data-butun" if e.get("butun") else "")
        bag = f'<a class="g3b-bag" href="{escape(e["bag"][0])}">{escape(e["bag"][1])}</a>' if e.get("bag") else ""
        s.append(f'  <li{oz} data-kunye="{escape(k)}" data-orta="{f}-o.webp"><a href="{f}-b.webp"><img src="{f}-k.webp" width="{w}" height="{h}" loading="lazy" decoding="async" alt="{escape(e["alt"])}"></a><h3>{escape(e["ad"])}</h3><p>{escape(e["yazi"])}</p>{bag}</li>')
    t = open(yol, encoding="utf-8").read(); y = re.sub(r"(<!--eserler-->).*?(<!--/eserler-->)", lambda m: m[1] + "\n" + "\n".join(s) + "\n " + m[2], t, flags=re.S); y = kabuk.uyarla(y, "akademi")
    if y != t: open(yol, "w", encoding="utf-8").write(y); print(sayfa, len(s) - no, "eser,", no, "salon yazıldı")
