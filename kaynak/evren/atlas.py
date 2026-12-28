"""Academy ana sayfası: Bilgi Atlası. akademi.py çağırır.
Bölümler: harita, dizin, öne çıkan araştırma, son yayınlar, Creative Lab. Hepsi atlas_veri.py'deki gerçek içerikten kurulur.
Haritanın kendisi kaynak/atlas/kabartma.py ile hesaplanır; görünüm academy/atlas.css, etkileşim academy/atlas.js içindedir."""
import os, re, sys
from html import escape as k
import __main__ as U
import atlas_veri as V
import bolumler_ek as B

TEKIL = {"rehber": "Rehber", "deney": "Deney", "arac": "AI aracı", "yazi": "Dergi"}
KAPALI = "Bu bölüm şu an yayında değil."
AC = {"rehber": "Rehberleri açın", "deney": "Deneyleri açın", "arac": "Araç kutusunu açın", "yazi": "Dergiyi açın", "lab": "3B galeriyi açın"}

def dakika(i):
    """Dergi kendi sayfasındaki süreyi kullanır; ötekiler sayfadaki kelime sayısından, dakikada 190 kelime (rehberler kendi sayfalarındaki gibi en az 2)."""
    return B.sure(i["ham"]) if i["bolge"] == "yazi" else max(2 if i["bolge"] == "rehber" else 1, round(i["kelime"] / 190))

def meta(i):
    return (B.zaman(i["tarih"]) if i["tarih"] else "") + f"<span>{dakika(i)} dk okuma</span>"

def surum():
    from akademi import ATLAS
    return ATLAS

def foto(i, boy, tembel=True):
    if i.get("gorsel"):
        g, y, kg = i["boy"]
        return f'<img src="{i["gorsel"]}.webp" srcset="{i["gorsel"]}-k.webp {kg}w, {i["gorsel"]}.webp {g}w" sizes="{boy}" width="{g}" height="{y}" alt=""{" loading=\"lazy\"" if tembel else ""} decoding="async">'
    return f'<span class="dz-yer" aria-hidden="true">{k(i["ad"])}</span>'   # fotoğrafı olmayan içerik: adı, düz zeminde (harita paftaları kullanılmıyor)

def galeri(ad, alt, boy, tembel=True):
    from kabuk import kaynak_dosya
    from akademi import B_boy
    s = B_boy(f"galeri3b/foto/{ad}-b.webp"); w = re.search(r'width="(\d+)"', s)[1]
    return f'<img src="/galeri3b/foto/{ad}-o.webp" srcset="/galeri3b/foto/{ad}-k.webp 640w, /galeri3b/foto/{ad}-o.webp 1280w, /galeri3b/foto/{ad}-b.webp {w}w" sizes="{boy}" {s} alt="{k(alt)}"{" loading=\"lazy\"" if tembel else ""} decoding="async">'

# ---------------------------------------------------------------- 1. Harita
def harita(BL, L, H):
    say = {b["id"]: sum(i["bolge"] == b["id"] for i in L) for b in BL}
    yer = {b["id"]: b for b in BL}
    eksik = [i["yol"] for i in L if i["yol"] not in H["tepeler"]]
    if eksik: print("atlas: haritada olmayan içerik var, python3 kaynak/atlas/kabartma.py çalıştırın:", ", ".join(eksik), file=sys.stderr)
    yk = "".join(f'<g class="yk {b}"><path class="i" d="{c["i"]}"/><path class="a" d="{c["a"]}"/></g>' for b, c in H["yukselti"].items())
    tepe = ""
    for i in L:
        t = H["tepeler"].get(i["yol"])
        if not t: continue
        ad = f'<text x="{t["yazi"][0]}" y="{t["yazi"][1]}"{"" if t["yazi"][2] == "start" else f" text-anchor=\"{t["yazi"][2]}\""}>{k(i["harita"])}</text>' if "yazi" in t else ""
        ek = f'{i["eser"]} eser' if i["bolge"] == "lab" else f"{dakika(i)} dk okuma"
        tepe += f'<a class="tp {i["bolge"]}" href="{i["yol"]}" tabindex="-1" data-b="{i["bolge"]}" data-ad="{k(i["ad"])}{"" if i["ad"][-1] in "?!" else ","} {ek}"><circle cx="{t["x"]}" cy="{t["y"]}" r="30"/><path d="M{t["x"]} {t["y"] - 14}l11 20h-22z"/>{ad}</a>'
    harf = "".join(f'<text x="{n * 200 + 100}" y="1788">{h}</text>' for n, h in enumerate("ABCDEFGHIJKLMNOP") if n > 5) + "".join(f'<text x="3184" y="{n * 200 + 108}">{n + 1}</text>' for n in range(9))
    pusula = '<g class="pusula" transform="translate(3010 196)"><circle r="62"/><path d="M0-92 11-11 92 0 11 11 0 92-11 11-92 0-11-11z"/><path class="d" d="M0-92 11-11 0 0zM92 0 11 11 0 0zM0 92-11 11 0 0zM-92 0-11-11 0 0z"/><text y="-104">K</text><text y="128">G</text><text x="114" y="10">D</text><text x="-114" y="10">B</text></g>'
    ks = V.kapali()
    etiket = "".join(f'''
    <li class="{b["id"]} kapali"><span class="yer" data-b="{b["id"]}"><span class="no">{b["no"]} <i lang="en">{b["ad"]}</i></span><b>{k(b["tr"])}</b><span class="say">Şimdilik kapalı</span></span></li>''' if b["id"] in ks else f'''
    <li class="{b["id"]}"><a href="{b["yol"]}" data-b="{b["id"]}" aria-describedby="b-{b["id"]}"><span class="no">{b["no"]} <i lang="en">{b["ad"]}</i></span><b>{k(b["tr"])}</b><span class="say">{say[b["id"]]} {b["birim"]}</span></a></li>''' for b in BL)
    bilgi = ""
    for b in BL:
        if b["id"] in ks:
            bilgi += f'''
    <div class="bilgi" data-bilgi="{b["id"]}"><h2><span>{b["no"]}</span>{k(b["tr"])}</h2><p>{KAPALI}</p></div>'''; continue
        U_ = [i for i in L if i["bolge"] == b["id"]]; en = max(U_, key=lambda i: i["kelime"])
        sat = f"En yüksek tepe: {en['ad']}{'' if en['ad'][-1] in '?!' else ','} {dakika(en)} dk okuma" if b["id"] != "lab" else f"{sum(i['eser'] for i in U_)} eser, {len(U_)} salon"
        bilgi += f'''
    <div class="bilgi" data-bilgi="{b["id"]}"><h2><span>{b["no"]}</span>{k(b["tr"])}</h2><p id="b-{b["id"]}">{k(b["yazi"])}</p><p class="tepe" data-tepe>{k(sat)}</p><a class="link" href="{b["yol"]}" tabindex="-1">{AC[b["id"]]}</a></div>'''
    n = sum(v for b, v in say.items() if b != "lab")
    return f'''<section class="hr" data-atlas aria-labelledby="hr-bas">
  <div class="hr-yazi">
   <h1 id="hr-bas">Bilginin haritasını keşfedin.</h1>
   <p class="hr-ozet">Yapay zekâ, tasarım ve yazılım üstüne {n} içerik ve içinde gezilen bir müze. {"Yanlış çıkanları da yazıyoruz." if "deney" in ks else "Yanlış çıkan deneyler de burada."} Hepsi ücretsiz, üyelik yok.</p>
   <div class="hr-ara"><label class="gizli" for="hr-q">Bütün içeriklerde ara</label><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6.5"/><path d="m15.5 15.5 5 5"/></svg><input id="hr-q" type="search" placeholder="Ne öğrenmek istiyorsunuz?" autocomplete="off" enterkeyhint="search"><button type="button" data-git aria-label="Sonuçları göster"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14m-6-6 6 6-6 6"/></svg></button></div>
   <p class="hr-sayac" data-hr-sayac role="status"></p>
   <div class="hr-panel">
    <div class="bilgi lejant acik" data-bilgi=""><ul aria-label="Harita işaretleri">
     <li><svg viewBox="0 0 40 20" aria-hidden="true"><path class="dolu" d="M20 2l7 13H13z"/></svg>Her tepe bir içerik, yükseldikçe yazı uzar</li>
     <li><svg viewBox="0 0 40 20" aria-hidden="true"><path class="kesik" d="M2 14q18-14 36-4"/></svg>Bir soruyla başlayan okuma rotaları</li>
     <li><svg viewBox="0 0 40 20" aria-hidden="true"><path class="duz" d="M2 12l8-4 9 5 8-6 11 3"/></svg>Bölge sınırı; bölgeye dokununca arşivi açılır</li></ul></div>{bilgi}
   </div>
  </div>
  <div class="hr-harita">
   <div class="at-sahne">
    <img class="kbr" src="/img/atlas/kabartma.webp?v={surum()}" srcset="/img/atlas/kabartma-k.webp?v={surum()} 1200w, /img/atlas/kabartma.webp?v={surum()} 2400w" sizes="(max-width:700px) 92vw, (max-width:999px) 160vw, min(108vw, 1620px)" width="2400" height="1350" alt="" fetchpriority="high" decoding="async">
    <img class="kbr dogu" data-isik="kabartma-dogu" data-v="{surum()}" width="2400" height="1350" alt="" hidden>
    <svg class="kt" viewBox="0 0 3200 1800" aria-hidden="true">
     <g class="dn">{"".join(f'<path d="{d}"/>' for d in H["derin"])}</g>
     {yk}
     <g class="yz">{"".join(f'<path class="{b}{" kapali" if b in ks else ""}" data-b="{b}" d="{d}"/>' for b, d in H["yuzey"].items())}</g>
     <path class="sn alt" d="{H["sinir"]}"/><path class="sn" pathLength="1" d="{H["sinir"]}"/><path class="ky" pathLength="1" d="{H["kiyi"]}"/>
     <g class="rt">{"".join(f'<path d="{d}"/>' for d, y in zip(H["rota"], V.rotalar()) if all(U.var(a) for a in y))}</g>
     <g class="kareler">{harf}</g>{pusula}
    </svg>
    <svg class="tepeler" viewBox="0 0 3200 1800" aria-hidden="true">{tepe}</svg>
    <nav aria-label="Bilgi bölgeleri"><ul class="bolgeler">{etiket}
    </ul></nav>
   </div>
  </div>
 </section>'''

# ---------------------------------------------------------------- 1b. Dizin açılışı (26 Aralık 2026, Emir'in seçtiği "Index" tasarımı; harita() kullanılmıyor ama silinmedi)
DZ_FOTO = (  # (galeri fotoğrafı, bölge, sınıf): sahnede ince çizgilerle bağlanan parçalar
    ("sayfalar", "rehber", "f1"), ("tavan", "", "f2"), ("kule", "arac", "f3"), ("konsept-4", "lab", "f4"), ("okuma", "yazi", "f5"))
DZ_SATIR = {"rehber": "öğrenip uygulayın", "arac": "karşılaştırıp seçin", "yazi": "kaynaklı yazılar", "lab": "içinde yürüyün"}

def acilis(BL, L):
    ks = V.kapali(); acik = [b for b in BL if b["id"] not in ks]
    say = {b["id"]: sum(i["bolge"] == b["id"] for i in L) for b in acik}
    yol = {b["id"]: b["yol"] for b in acik}
    es = {e["dosya"]: e for e in __import__("json").load(open(V.KOK + "/kaynak/galeri3b/eserler.json", encoding="utf-8"))["gallery.html"] if "dosya" in e}
    foto_ = "".join(f'<a class="dz-f {c}" href="{yol.get(b, "/gallery")}" tabindex="-1" aria-hidden="true">{galeri(x, "", "(max-width:760px) 46vw, 24vw", tembel=False)}</a>' for x, b, c in DZ_FOTO)
    ad = "".join(f'<li class="dz-a {b["id"]}"><a href="{b["yol"]}"><b>{k(b["tr"])}</b><span>{say[b["id"]]} {b["birim"]}, {DZ_SATIR.get(b["id"], "")}</span></a></li>' for b in acik)
    n = sum(v for b, v in say.items() if b != "lab")
    cizgi = ('<path class="iz" d="M0 250H1000M0 520H1000M330 0V720M700 0V720"/>'
             '<path class="kes" d="M60 640C260 520 380 700 560 560S840 300 980 380"/><path class="kes" d="M40 120C220 60 420 160 520 60"/>'
             '<path class="bag" d="M150 92 175 150M840 92 800 214M148 610 240 560M784 470 760 500"/>')
    return f'''<section class="dz" aria-labelledby="dz-bas">
  <div class="dz-yazi in">
   <h1 id="dz-bas">Bilginin haritasını keşfedin.</h1>
   <p class="dz-ozet">Yapay zekâ, tasarım ve yazılım üstüne {n} içerik ve içinde gezilen bir müze. Yanlış çıkanları da yazıyoruz. Hepsi ücretsiz, üyelik yok.</p>
   <div class="dz-ara"><label class="gizli" for="dz-q">Bütün içeriklerde ara</label><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6.5"/><path d="m15.5 15.5 5 5"/></svg><input id="dz-q" type="search" placeholder="İçerik, konu ya da araç arayın" autocomplete="off" enterkeyhint="search"><button type="button" data-git aria-label="Sonuçları göster"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 12h15m-5-5 5 5-5 5"/></svg></button></div>
   <p class="dz-sayac" data-dz-sayac role="status"></p>
  </div>
  <div class="dz-sahne">
   <svg class="dz-cizgi" viewBox="0 0 1000 720" preserveAspectRatio="none" aria-hidden="true">{cizgi}</svg>
   {foto_}
   <nav aria-label="Academy bölümleri"><ul>{ad}</ul></nav>
  </div>
 </section>'''

# ---------------------------------------------------------------- 1c. Kampüs açılışı (26 Aralık 2026, Emir'in seçtiği "Campus" tasarımı ve gönderdiği görsel; acilis() kullanılmıyor ama silinmedi)
# Her bölüm görseldeki bir binada. Sitenin güvenlik başlığı satır içi stile izin vermez; bu yüzden yerler kampus.css'te de yazılı, birini değiştirirseniz ötekini de değiştirin.
# Değerler görselin yüzdesi: bina alanı (x, y, en, boy), tabelanın yeri (x, y, hiza) ve çizginin bittiği nokta.
KP_BINA = {
    "rehber": {"alan": (46, 20, 14, 34), "tabela": (53, 6, "ust"), "uc": (53, 21), "tel": (53, 12), "satir": "kubbeli ana bina"},
    "arac":   {"alan": (77.5, 26, 15, 14), "tabela": (85, 11, "ust"), "uc": (85, 27), "tel": (77, 21), "satir": "arka sağdaki kütüphane"},
    "lab":    {"alan": (12, 52, 14, 19), "tabela": (13, 88, "alt"), "uc": (17, 66), "tel": (19, 47), "satir": "camlı salon"},
    "yazi":   {"alan": (69, 58, 22.5, 25), "tabela": (81, 96, "alt"), "uc": (81, 80), "tel": (80, 54), "satir": "sağ öndeki bina"},
}
KP_TABELA = 9.4  # tabelanın boyu, görsel yüksekliğinin yüzdesi (kampus.css'teki cqw ölçüleriyle aynı kalmalı)
KP_ALT = {"rehber": "öğrenip uygulayın", "arac": "karşılaştırıp seçin", "yazi": "kaynaklı yazılar", "lab": "içinde yürüyün"}

def kampus(BL, L):
    ks = V.kapali(); acik = [b for b in BL if b["id"] not in ks and b["id"] in KP_BINA]
    say = {b["id"]: sum(i["bolge"] == b["id"] for i in L) for b in acik}
    n = sum(v for b, v in say.items() if b != "lab")
    bina = cizgi = tabela = ""
    for b in acik:
        d = KP_BINA[b["id"]]; x, y, w, h = d["alan"]; tx, ty, hz = d["tabela"]; ux, uy = d["uc"]; px, py = d["tel"]
        bina += f'<a class="kp-bina {b["id"]}" href="{b["yol"]}" tabindex="-1" aria-hidden="true"></a>'
        cizgi += f'<line class="{b["id"]}" x1="{tx}" y1="{round(ty + (KP_TABELA if hz == "ust" else -KP_TABELA), 1)}" x2="{ux}" y2="{uy}"/><line class="uc {b["id"]}" x1="{ux}" y1="{uy}" x2="{ux + .01}" y2="{uy}"/>'
        tabela += (f'<li class="kp-t {b["id"]} {hz}"><a href="{b["yol"]}">'
                   f'<b>{k(b["tr"])}</b><span>{say[b["id"]]} {b["birim"]}, {KP_ALT[b["id"]]}</span></a></li>')
    return f'''<section class="kp kp-3b" aria-labelledby="dz-bas">
  <div class="kp-ust">
   <div class="dz-yazi">
    <h1 id="dz-bas">Bilginin haritasını keşfedin.</h1>
    <p class="dz-ozet">Yapay zekâ, tasarım ve yazılım üstüne {n} içerik ve içinde gezilen bir müze. Yanlış çıkanları da yazıyoruz. Hepsi ücretsiz, üyelik yok.</p>
   </div>
   <div class="kp-arama">
    <div class="dz-ara"><label class="gizli" for="dz-q">Bütün içeriklerde ara</label><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6.5"/><path d="m15.5 15.5 5 5"/></svg><input id="dz-q" type="search" placeholder="İçerik, konu ya da araç arayın" autocomplete="off" enterkeyhint="search"><button type="button" data-git aria-label="Sonuçları göster"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 12h15m-5-5 5 5-5 5"/></svg></button></div>
    <p class="dz-sayac" data-dz-sayac role="status"></p>
   </div>
  </div>
  <div class="kp-sahne">
   <picture><source media="(max-width:640px)" srcset="/kampus3b/acilis-dar.webp" width="1170" height="900"><img class="kp-gorsel" src="/kampus3b/acilis-1672.webp" srcset="/kampus3b/acilis-900.webp 900w, /kampus3b/acilis-1672.webp 1672w" sizes="(max-width:1672px) 100vw, 1672px" width="1672" height="941" alt="Kuş bakışı VİTRUDİO Academy kampüsü: ortada kubbeli ana bina, solda camlı salon, sağda uzun kütüphane ve dergi evi, aralarında selviler ve bordo yapraklı ağaçlar." fetchpriority="high" decoding="async"></picture>
   {bina}
   <svg class="kp-cizgi" viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true">{cizgi}</svg>
   <nav aria-label="Academy bölümleri"><ul class="kp-tabelalar">{tabela}</ul></nav>
  </div>
 </section>'''

V_BORDO = "bordo"; ROTA_KAPAK = {"ai-knowledge": V_BORDO, "before-after": "krem", "ai-workflow": "yesil", "digital-future": "koyu", "project-showcase": "taba"}  # Rehberler arşiviyle aynı renkler

def rota():
    J = __import__("json").load(open(V.KOK + "/kaynak/content-studio/icerik.json", encoding="utf-8")); r = ""
    renk = {"/content-studio/" + i["slug"]: ROTA_KAPAK[i["kategori"]] for i in J["icerikler"]}  # dergi yazıları bordo
    for y in U.veri("yollar")["yollar"]:
        adim = [(a, *U.baslik_bul(a)) for a in y["adimlar"] if U.var(a)]
        if len(adim) < 2: continue
        r += f'<li><h3>{k(y["soru"])}</h3><ol>{"".join(f"<li><a href=\"{a}\"><span class=\"rt-on {renk.get(a, V_BORDO)}\"><b>{k(t.rstrip(chr(46)))}</b></span></a></li>" for a, t, s in adim)}</ol></li>'
    return f'''<section class="dz-rota in" aria-labelledby="dz-rota-bas"><h2 id="dz-rota-bas">Bir soruyla <em>başlayın.</em></h2><ul class="rt">{r}</ul></section>'''

# ---------------------------------------------------------------- 2. Dizin
def dizin(BL, L, H):
    b = {x["id"]: x for x in BL}; say = {x["id"]: sum(i["bolge"] == x["id"] for i in L) for x in BL}
    def bas(id_): return f'<h3><a href="{b[id_]["yol"]}"><span class="no">{b[id_]["no"]}</span>{k(b[id_]["tr"])}<i lang="en">{b[id_]["ad"]}</i></a></h3><p class="ix-yazi">{k(b[id_]["yazi"])}</p>'
    kare = lambda id_: "ABCDEFGHIJKLMNOP"[b[id_]["etiket"][0] // 200] + str(b[id_]["etiket"][1] // 200 + 1)
    seri = {}
    for i in L:
        if i["bolge"] == "rehber": seri.setdefault((i["seri"], i["kat"]), []).append(i)
    seriler = "".join(f'<li><a href="/content-studio/{s}">{k(ad)}</a><span>{len(v)} rehber</span></li>' for (s, ad), v in seri.items())
    deney = "".join(f'<li><a href="{i["yol"]}"><b>{k(i["ham"]["sayi"])}</b><span>{k(i["ad"])}<small>{k(i["ham"]["sayiAlt"])}</small></span></a></li>' for i in L if i["bolge"] == "deney")
    A = V.oku("araclar"); arac = "".join(f'<li><a href="/toolbox?kategori={i}">{k(ad)}</a><span>{k(", ".join(a["ad"] for a in A["araclar"] if a["kategori"] == i))}</span></li>' for i, ad in A["kategoriler"].items() if any(a["kategori"] == i for a in A["araclar"]))
    yazi = "".join(f'<li><a href="{i["yol"]}">{k(i["ad"])}</a></li>' for i in L if i["bolge"] == "yazi")
    rota = ""; rn = 0
    for y in U.veri("yollar")["yollar"]:
        adim = [(a, *U.baslik_bul(a)) for a in y["adimlar"] if U.var(a)]
        if len(adim) < 2: continue   # tek adım rota değildir; haritada da çizilmez
        rn += 1; rota += f'<li><h4>{k(y["soru"])}</h4><ol>{"".join(f"<li><a href=\"{a}\"><b>{k(t.rstrip(chr(46)))}</b><span>{k(s)}</span></a></li>" for a, t, s in adim)}</ol></li>'
    return f'''<section class="ix in" aria-labelledby="ix-bas">
  <header><h2 id="ix-bas">Bilgi dizini</h2><p>Haritadaki beş bölgenin içindekiler.<span class="kare-not"> Yanlarındaki harf ve rakam, bölgenin haritadaki karesidir.</span></p></header>
  <article class="ix-rehber" data-kare="{kare("rehber")}"><a class="ix-foto" href="/content-studio" tabindex="-1" aria-hidden="true"><img src="/img/cs/kutuphane.webp" srcset="/img/cs/kutuphane-k.webp 720w, /img/cs/kutuphane.webp 1200w" sizes="(max-width:760px) 92vw, 680px" width="1200" height="960" alt="" loading="lazy" decoding="async"></a>
   <div>{bas("rehber")}<ul class="ix-liste">{seriler}</ul></div></article>
  {f'<article class="ix-deney kapali" data-kare="{kare("deney")}"><h3><span class="no">{b["deney"]["no"]}</span>{k(b["deney"]["tr"])}<i lang="en">{b["deney"]["ad"]}</i></h3><p class="ix-yazi">{KAPALI}</p></article>' if "deney" in V.kapali() else f'<article class="ix-deney" data-kare="{kare("deney")}"><div>{bas("deney")}<ul class="ix-sayilar">{deney}</ul></div></article>'}
  <article class="ix-arac" data-kare="{kare("arac")}"><div>{bas("arac")}<ul class="ix-liste cift">{arac}</ul></div></article>
  <article class="ix-dergi" data-kare="{kare("yazi")}"><a class="ix-foto" href="/journal" tabindex="-1" aria-hidden="true"><img src="/img/evren/dergi-etiket.webp" srcset="/img/evren/dergi-etiket-k.webp 750w, /img/evren/dergi-etiket.webp 1500w" sizes="(max-width:760px) 70vw, 460px" width="1500" height="1000" alt="" loading="lazy" decoding="async"></a>
   <div>{bas("yazi")}<ul class="ix-adlar">{yazi}</ul></div></article>
  <article class="ix-lab" data-kare="{kare("lab")}"><a class="ix-foto" href="#creative-lab" tabindex="-1" aria-hidden="true">{galeri("tavan", "", "(max-width:760px) 92vw, 460px")}</a>
   <div>{bas("lab")}</div></article>
  <div class="ix-rota"><h3>Bir soruyla başlayın.</h3><ul class="r{rn}">{rota}</ul></div>
 </section>'''

# ---------------------------------------------------------------- 3. Öne çıkan araştırma
def one_sec(L):
    A = V.oku("atlas"); o = A["one"]; i = next((x for x in L if x["yol"] == o["yol"]), None)
    if not i: o = A["oneYedek"]; i = next(x for x in L if x["yol"] == o["yol"])   # öne çıkan içerik kapalı bölgedeyse
    return o, i

def one(L):
    o, i = one_sec(L)
    g = o["gorsel"].split("/")[-1]
    return f'''<section class="on" aria-labelledby="on-bas">
  <a class="on-foto" href="{i["yol"]}" tabindex="-1" aria-hidden="true">{galeri(g, "", "(max-width:900px) 100vw, 62vw") if "galeri3b" in o["gorsel"] else foto(i, "(max-width:900px) 100vw, 62vw")}</a>
  <div class="on-yazi"><p class="on-et">Öne çıkan yazı</p>
   <h2 id="on-bas"><a href="{i["yol"]}">{k(i["ad"])}</a></h2><p class="on-ozet">{k(i["ozet"])}</p>
   {B.noktalar(B.ALAN, 33, "291 noktalık alan: 285 dolu nokta doğru cevap, 6 halka yanlış cevap") if i["yol"].endswith("291-soru") else ""}
   <dl><div><dt>Kategori</dt><dd>{TEKIL[i["bolge"]]}, {k(i["kat"].lower())}</dd></div><div><dt>Yayın</dt><dd>{B.zaman(i["tarih"])}</dd></div><div><dt>Okuma</dt><dd>{dakika(i)} dakika</dd></div></dl>
   <a class="dz-git" href="{i["yol"]}">Yazıyı okuyun</a></div>
 </section>'''

# ---------------------------------------------------------------- 4. Son yayınlar
def arsiv(BL, L, H):
    D = [i for i in L if i["bolge"] != "lab"]; sira = {}
    for i in D: i["n"] = sira.setdefault((i["tarih"], i["bolge"]), 0); sira[(i["tarih"], i["bolge"])] += 1
    oncelik = {"yazi": 0, "rehber": 1, "deney": 2, "arac": 3}
    D.sort(key=lambda i: (i["n"], oncelik[i["bolge"]])); D.sort(key=lambda i: i["tarih"], reverse=True)   # aynı gün çıkanlar türlere göre karışık durur
    bos = [i["yol"] for i in D if not i["tarih"]]
    if bos: print("atlas: yayın günü yok, veri/atlas.json içindeki yayin listesine ekleyin:", ", ".join(bos), file=sys.stderr)
    kart = ""; onde = one_sec(L)[1]["yol"]
    for i in D:
        sayi = f'<b class="ar-sayi">{k(i["ham"]["sayi"])}</b>' if i["bolge"] == "deney" else ""
        t = H["tepeler"].get(i["yol"], {}).get("kare", "")
        kart += f'''
   <li{" class=\"one-tekrar\"" if i["yol"] == onde else ""} data-ara="{B.ara(i["ad"], i["ozet"], i["kat"], TEKIL[i["bolge"]], *(i.get("ham", {}).get("kullanim", [])))}" data-kategori="{i["bolge"]}"><a href="{i["yol"]}"><figure>{foto(i, "(max-width:560px) 92vw, (max-width:999px) 46vw, 390px")}{sayi}<figcaption>{TEKIL[i["bolge"]]}</figcaption></figure><h3>{k(i["ad"])}</h3><p class="ar-ozet">{k(i["ozet"])}</p><p class="ar-meta">{meta(i)}{f'<span class="kare" title="Haritadaki kare">{t}</span>' if t else ""}</p></a></li>'''
    adlar = {b["id"]: b["tr"] for b in BL}
    d = '<button type="button" data-kat="" aria-pressed="true">Tümü</button>' + "".join(f'<button type="button" data-kat="{x}" aria-pressed="false">{k(adlar[x])}</button>' for x in ("rehber", "deney", "arac", "yazi") if x not in V.kapali())
    return f'''<section class="ar in" id="son-yayinlar" data-suz aria-labelledby="ar-bas">
  <header><h2 id="ar-bas" tabindex="-1">Son yayınlar</h2>
   <div class="ar-suz"><div class="ar-kat" role="group" aria-label="Kategori">{d}</div>
    <div class="hr-ara"><label class="gizli" for="ar-q">Yayınlarda ara</label><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6.5"/><path d="m15.5 15.5 5 5"/></svg><input id="ar-q" type="search" placeholder="Başlık, konu ya da araç" autocomplete="off" enterkeyhint="search"></div></div>
   <p class="ar-sayac" data-sayac role="status"></p></header>
  <ul class="ar-liste">{kart}
  </ul>
  {B.BOS.replace("ev-bos", "ar-bos")}
  <button class="ar-dahasi" type="button" data-dahasi hidden>Bütün yayınları göster ({len(D)})</button>
 </section>'''

# ---------------------------------------------------------------- 3b. Çalışma masası ve kitaplık (27 Aralık 2026, Arif'in notu: "bunlar kötü, kalabalığı azalt"). one() ve arsiv() kullanılmıyor ama silinmedi.
# Görseller Blender'dan: academy/oda/. Yazılar görselin üstünde duran gerçek bağlantılardır; yeni içerik eklenince ciltler kendiliğinden değişir.
ODA_DERGI, ODA_REHBER = ("d1", "d2", "d3", "d4", "d5"), (("r1", "taba"), ("r2", "krem"), ("r3", "yesil"), ("r4", "taba"), ("r5", "koyu"), ("r6", "krem"))
def tek(s): return s if len(s) <= 118 else s.split(". ")[0].rstrip(".") + ("" if s.split(". ")[0][-1] in "?!" else ".")   # kısa özet olduğu gibi, uzunsa ilk cümlesi

def masa(L):
    o, i = one_sec(L)
    return f'''<section class="od" aria-labelledby="on-bas">
  <div class="od-masa">
   <picture><source media="(max-width:760px)" srcset="/oda/masa-dar.webp?v=2 1100w, /oda/masa-dar-b.webp?v=2 1800w" sizes="100vw" width="1100" height="1760"><img src="/oda/masa.webp?v=2" srcset="/oda/masa-k.webp?v=2 1280w, /oda/masa.webp?v=2 2000w, /oda/masa-b.webp?v=2 2880w, /oda/masa-g.webp?v=2 3840w" sizes="100vw" width="2000" height="1070" alt="" loading="lazy" decoding="async"></picture>
   <a class="od-sayfa" href="{i["yol"]}"><span class="od-et">Öne çıkan yazı</span><h2 id="on-bas"{' class="uz"' if len(i["ad"]) > 30 else ""}>{k(i["ad"])}</h2><p>{k(tek(i["ozet"]))}</p><span class="od-git">Okuyun</span></a>
  </div>
 </section>'''

def raf(BL, L, H):
    onde = one_sec(L)[1]["yol"]; sira = {}
    D = [i for i in L if i["bolge"] in ("yazi", "rehber") and i["yol"] != onde]; D.sort(key=lambda i: i["tarih"], reverse=True)
    y, r = [i for i in D if i["bolge"] == "yazi"], [i for i in D if i["bolge"] == "rehber"]
    cilt = "".join(f'<a class="rf-k {s}" href="{i["yol"]}" data-kapak="{c}" data-tur="{TEKIL[i["bolge"]]}" data-oz="{k(tek(i["ozet"]))}"><span>{k(i["ad"].split(": ")[0])}</span></a>' for (s, c), i in [*zip([(d, "bordo") for d in ODA_DERGI], y), *zip(ODA_REHBER, r)])
    A = V.oku("araclar"); tur = [(i, ad) for i, ad in A["kategoriler"].items() if any(a["kategori"] == i for a in A["araclar"])][:8]
    cek = "".join(f'<a class="rf-c c{n}" href="/toolbox?kategori={i}" data-araclar="{k(__import__("json").dumps([[a["slug"], a["ad"]] for a in A["araclar"] if a["kategori"] == i][:4], ensure_ascii=False))}" aria-label="AI araçları: {k(ad)}"><span>{k(ad)}</span></a>' for n, (i, ad) in enumerate(tur))
    eski = arsiv(BL, L, H); ic = eski[eski.index('   <div class="ar-suz">'):eski.index("</header>")]; liste = eski[eski.index("  <ul class=\"ar-liste\">"):eski.index(" </section>")]
    import re
    liste = re.sub(r"<figure>.*?</figure>", "", liste, flags=re.S); liste = re.sub(r'<p class="ar-ozet">.*?</p><p class="ar-meta">.*?</p>', "", liste, flags=re.S)
    liste = re.sub(r'(data-kategori="(\w+)">.*?</h3>)', lambda m: m[1] + f"<i>{TEKIL[m[2]]}</i>", liste, flags=re.S).replace("Bütün yayınları göster (", "Bütün yayınlar (")
    return f'''<section class="rf" id="son-yayinlar" data-suz aria-labelledby="ar-bas">
  <header><h2 id="ar-bas" tabindex="-1">Son yayınlar</h2><p class="rf-ipucu">Bir cildi ya da çekmeceyi çekin</p></header>
  <div class="rf-kay"><div class="rf-raf"><img src="/oda/raf.webp?v=3" srcset="/oda/raf-k.webp?v=3 1700w, /oda/raf.webp?v=3 2400w, /oda/raf-g.webp?v=3 3840w" sizes="(max-width:1250px) 1250px, (max-width:1760px) 100vw, 1760px" width="2400" height="1200" alt="Ceviz kitaplık: deri ciltler, yerküre, kum saati ve altta etiketli çekmeceler" loading="lazy" decoding="async">{cilt}{cek}</div></div>
{ic}{liste} </section>'''

# ---------------------------------------------------------------- 5. Creative Lab
def lab(L):
    S = [i for i in L if i["bolge"] == "lab"]; n = sum(i["eser"] for i in S)
    from akademi import B_boy
    salon = "".join(f'<li><b>{k(i["ad"])}</b><span>{i["eser"]} eser</span></li>' for i in S)
    es = {e["dosya"]: e for e in __import__("json").load(open(V.KOK + "/kaynak/galeri3b/eserler.json", encoding="utf-8"))["gallery.html"] if "dosya" in e}
    kare = "".join(f'<figure class="lb-{x}">{galeri(x, es[x]["alt"], boy)}<figcaption><b>{k(es[x]["ad"])}</b><span>{k(es[x]["kategori"]) if es[x].get("kategori") else ""}</span></figcaption></figure>' for x, boy in (("metal-cephe", "(max-width:760px) 92vw, 52vw"), ("kule", "(max-width:760px) 60vw, 30vw"), ("haritalar", "(max-width:760px) 60vw, 30vw")))
    return f'''<section class="lb" id="creative-lab" aria-labelledby="lb-bas">
  <a class="lb-muze" href="/gallery" tabindex="-1" aria-hidden="true"><img src="/galeri3b/muze-poster.webp" {B_boy("galeri3b/muze-poster.webp")} alt="" loading="lazy" decoding="async"></a>
  <div class="in lb-ic">
   <header><h2 id="lb-bas">3B Galeri</h2><p>Yedi salonlu, içinde yürünen bir müze. {n} eser asılı: fotoğraflar, dijital tasarım ve deneysel işler. Tarayıcıda açılır, kurulum istemez.</p><a class="dz-git" href="/gallery">Galeriyi açın</a></header>
   <div class="lb-kareler">{kare}</div>
   <div class="lb-alt"><ul class="lb-salon" aria-label="Müzenin salonları">{salon}</ul>
    <p>Yaratıcı işlerin nasıl yapıldığını yazılarda anlatıyoruz: <a href="/content-studio/project-showcase">Proje Vitrini</a> ve <a href="/content-studio/before-after">Önce / Sonra</a>.</p></div>
  </div>
 </section>'''

# ---------------------------------------------------------------- 5b. 3B Galeri vitrini (27 Aralık 2026, Arif'in notu: "çok basit, şaşırt beni"). lab() kullanılmıyor ama silinmedi.
ESER = (("usturlap", "Usturlap"), ("cepsaati", "Cep saati"), ("yerkure", "Yerküre"), ("baslik", "İyon başlığı"), ("kubbe", "Academy maketi"))
def eser_raf(): return "".join(f'<li><button type="button" data-eser="{a}" aria-pressed="{"true" if not n else "false"}"><img src="/kampus3b/eser-{a}.webp" width="220" height="220" alt="" loading="lazy" decoding="async">{ad}</button></li>' for n, (a, ad) in enumerate(ESER))

def vitrin(L):
    from akademi import B_boy
    S = [i for i in L if i["bolge"] == "lab"]; n = sum(i["eser"] for i in S); e = __import__("json").load(open(V.KOK + "/kaynak/vitrin/eserler.json", encoding="utf-8"))["usturlap"]
    return f'''<section class="vt" id="creative-lab" data-vitrin="ev" aria-labelledby="lb-bas">
  <div class="vt-sahne">
   <img class="vt-afis" src="/kampus3b/vitrin-afis.webp" width="900" height="1100" alt="Pirinç bir usturlap: dereceli halka, delikli gökyüzü levhası ve askı halkası" loading="lazy" decoding="async">
   <div class="vt-kap"></div>
   <div class="vt-yazi"><h2 id="lb-bas">3B Galeri</h2><p>Sürükleyip çevirin, arkasına da bakın.</p>
    <div class="vt-bilgi" aria-live="polite"><h3>{e["ad"]}</h3><p>{k(e["oz"])}</p>
     <div class="vt-dene" hidden></div>
     <div class="vt-mal"><span aria-hidden="true">Malzeme</span><div class="vt-gor" role="group" aria-label="Malzeme"></div></div>
     <div class="vt-dug"><button class="vt-b vt-ayir" type="button"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3.5 20 7.5 12 11.5 4 7.5z M4 12l8 4 8-4 M4 16.5l8 4 8-4"/></svg><span>Parçalarına ayırın</span></button><a class="vt-b" data-tam href="/gallery/modeller"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 9V4h5M20 9V4h-5M4 15v5h5M20 15v5h-5"/></svg><span>Tam ekran inceleyin</span></a></div></div></div>
   <ul class="vt-raf" aria-label="Eserler">{eser_raf()}</ul>
  </div>
  <a class="vt-muze" href="/gallery"><img src="/galeri3b/muze-poster.webp?v=2" srcset="/galeri3b/muze-poster.webp?v=2 1600w, /galeri3b/muze-poster-b.webp?v=2 2400w, /galeri3b/muze-poster-g.webp?v=2 3840w" sizes="100vw" {B_boy("galeri3b/muze-poster.webp")} alt="" loading="lazy" decoding="async"><span>İçinde yürünen müze<small>{len(S)} salon, {n} eser</small></span></a>
 </section>'''

def govde():
    BL, L, H = V.bolgeler(), V.icerikler(), V.oku("atlas-harita")
    g = f'''<main id="ana" class="at dz-sayfa">
 {kampus(BL, L)}

 {masa(L)}

 {raf(BL, L, {"tepeler": {}})}

 {rota()}

 {vitrin(L)}

 <section class="in at-studyo">
  <h2>Bunları işinizde de kurabiliriz.</h2>
  <div><p>Academy, VİTRUDİO stüdyosunun not defteri. Web sitesi, e-ticaret, özel yazılım ve otomasyon işlerini stüdyoda yapıyoruz.</p>
  <div class="cta"><a class="pill acik" href="/contact">Projenizi Başlatın</a><a class="link" href="/hizmetler">Hizmetlerimizi inceleyin</a></div></div>
 </section>
</main>'''
    return g, [i for i in L if i["bolge"] != "lab"]
