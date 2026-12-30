"""Tasarım kataloğu: /katalog listesi ve her örneğin /katalog/<slug> sayfası. uret.py çağırır.
İçerik veri/katalog.json'da, örneklerin kendisi ornek/katalog/<slug>/ klasöründe, dükkân görselleri ve videolar img/katalog'dadır."""
import json, os
from html import escape as k
from urllib.parse import quote
from kabuk import KOK, SITE, sayfa
import __main__ as U

S = 11  # katalog.css, katalog.js ve img/katalog sürümü
EK = f'\n<link rel="stylesheet" href="/katalog.css?v={S}">\n<link rel="stylesheet" href="/katalog-oda.css?v={S}">\n<script src="/katalog.js?v={S}" defer></script>'
SAAT = f'\n<script src="/katalog-saat.js?v={S}"></script>'
WA = "https://wa.me/905010683308?text="

def isaret(o): return f'<button type="button" class="kt-isaret" data-isaret="{o["slug"]}" data-ad="{k(o["ad"])}" aria-pressed="false" aria-label="{k(o["ad"])} tasarımını listemde tut"><i aria-hidden="true"></i><span>Listeme ekle</span></button>'

# --- bina: her örneğin Blender'da çizilmiş bir dükkânı var. Dükkânın duvarı görselde deliktir, altından sitenin kendisi görünür.
# veri/katalog-oda.json: deliğin yeri (yüzde), önce yatay sonra dik görsel. Kaynak: kaynak/katalog/oda/
BIR, ON = "sıfır,bir,iki,üç,dört,beş,altı,yedi,sekiz,dokuz".split(","), ",on,yirmi,otuz,kırk,elli,altmış,yetmiş,seksen,doksan".split(",")
sayi = lambda n: BIR[n] if n < 10 else (ON[n // 10] + (" " + BIR[n % 10] if n % 10 else ""))
GENIS = {2: [[33, 27]], 3: [[23, 16, 21], [17, 24, 19], [20, 22, 18]], 4: [[17, 13, 17, 13], [13, 18, 14, 15], [16, 14, 13, 17], [14, 16, 17, 13]], 5: [[13, 11, 13, 10, 13], [11, 13, 10, 14, 12]]}
CIFT = [[33, 27], [26, 34], [31, 29], [28, 32]]

def katlar(n):
    """Dükkân sayısını katlara böler; dolu katlar altta kalır. Bina 15 dükkâna kadar üç kat, sonrası dörderli katlarla yükselir."""
    kat = 3 if n <= 15 else -(-n // 4); return [n // kat + (i >= kat - n % kat) for i in range(kat)]

def olcu(n):
    Y = [g for i, a in enumerate(katlar(n)) for g in GENIS[a][i % len(GENIS[a])]]
    D = [g for i in range((n + 1) // 2) for g in CIFT[i % 4]][:n]
    if n % 2: D[-1] = 60
    return list(zip(Y, D))

def oda_css(O, od):
    """Satır içi stil güvenlik kuralına takılır; dükkânların genişliği ve duvardaki deliğin yeri bu dosyaya yazılır."""
    ol = olcu(len(O) + 1); ad = ("x", "y", "w", "h", "dx", "dy", "dw", "dh")
    s = ["/* katalog.py üretir, elle değiştirmeyin */"] + [f'[data-bina] .bn-d:nth-child({i + 1}){{--g:{g};--d:{d}}}' for i, (g, d) in enumerate(ol)]
    s += [f'[data-oda={o["slug"]}]{{' + ";".join(f"--{a}:{x}" for a, x in zip(ad, od[o["slug"]])) + "}" for o in O]
    open(os.path.join(KOK, "katalog-oda.css"), "w", encoding="utf-8").write("\n".join(s) + "\n")

def dukkan(o, tembel=False):  # tembel: ilk ekranda görünmeyen katlar kaydırılınca iner
    s, t = o["slug"], ' loading="lazy"' if tembel else ""
    return f'''<li class="bn-d" data-slug="{s}" data-sektor="{" ".join(o["sektor"])}" data-tarz="{" ".join(o["tarz"])}"><a href="/katalog/{s}" aria-label="{k(o["is"])}: {k(o["ad"])}"><span class="bn-oda"><span class="bn-ic" data-oda="{s}"><img class="bn-site" src="/img/katalog/{s}-k.webp?v={S}" width="800" height="500" alt=""{t} decoding="async"><img class="bn-duvar" src="/img/katalog/{s}-odak.webp?v={S}" width="640" height="438" alt=""{t} decoding="async"></span></span><span class="bn-ad">{k(o["is"])}</span></a></li>'''

def sahne(o, canli=""):
    """Dükkânın içi, tam boy. Yatayda bilgisayar, dikeyde telefon görünümü."""
    s = o["slug"]
    return f'''<div class="dkn-kutu"><div class="dkn-ic" data-oda="{s}"{canli}><picture class="dkn-site"><source media="(max-aspect-ratio:3/4)" srcset="/img/katalog/{s}-d.webp?v={S}"><img src="/img/katalog/{s}.webp?v={S}" alt="{k(o["alt"])}" fetchpriority="high"></picture><picture class="dkn-duvar"><source media="(max-aspect-ratio:3/4)" srcset="/img/katalog/{s}-odad.webp?v={S}"><img src="/img/katalog/{s}-oda.webp?v={S}" alt=""></picture></div></div>'''

def mesaj(o): return WA + quote(f'Merhaba, katalogdaki "{o["ad"]}" tasarımını beğendim (vitrudio.com/katalog/{o["slug"]}). İşletmem için benzerini konuşmak istiyorum.')

def alt(o, etiket="h2", ayrinti=True):
    s = o["slug"]
    return f'''<div class="dkn-alt"><div class="dkn-ad"><{etiket}>{k(o["ad"])}</{etiket}><p>{k(o["is"])}. {k(o["cumle"])}</p></div><div class="dkn-is"><a class="kt-ana-dugme" data-gir href="/ornek/katalog/{s}/">Siteyi gezin</a><a class="kt-ac" href="{mesaj(o)}" target="_blank" rel="noopener">Bunu istiyorum</a>{isaret(o)}{f'<a class="dkn-ayrinti" href="/katalog/{s}">Ayrıntılar</a>' if ayrinti else ""}</div></div>'''

def sec(ad, tur, secenek, L):
    say = {s: sum(s in o[tur] for o in L) for s in secenek}
    return f'<div class="kt-sira"><p id="kt-{tur}">{ad}</p><div role="group" aria-labelledby="kt-{tur}"><button type="button" data-{tur}-sec="" aria-pressed="true">Hepsi</button>' + "".join(f'<button type="button" data-{tur}-sec="{s}" aria-pressed="false">{k(a)}</button>' for s, a in secenek.items() if say[s]) + "</div></div>"

SERIT = f'''<aside class="kt-serit" aria-label="İşaretlediğiniz tasarımlar" hidden><p aria-live="polite"> <span></span></p><button type="button" data-temizle>Temizle</button><a class="pill" data-gonder target="_blank" rel="noopener" href="{WA}"><span class="g">WhatsApp'tan gönder</span><span class="d">Listeyi gönder</span></a></aside>'''
FIKIR = WA + quote("Merhaba, kataloğa baktım. Aklımda farklı bir tasarım var: ")

def liste(D):
    O, G = D["ornekler"], D["gercek"]; n = len(O)
    gercek = "".join(f'''<li class="kt-kart"{" data-luevra" if o["slug"] == "luevra" else ""} data-sektor="{" ".join(o["sektor"])}" data-tarz="{" ".join(o["tarz"])}"><a class="kt-ekran" href="/projects/{o["slug"]}"><img src="{o["gorsel"]}-o.webp" srcset="{o["gorsel"]}-o.webp 1000w, {o["gorsel"]}.webp 1600w" sizes="(max-width:760px) 94vw, 32vw" width="1600" height="1120" alt="{k(o["alt"])}" loading="lazy" decoding="async"></a><div class="kt-yazi"><h3><a href="/projects/{o["slug"]}">{k(o["ad"])}</a></h3><p>{k(o["is"])}</p></div></li>''' for o in G)
    bos = f'''<li class="bn-d bn-bos"><a href="{FIKIR}" target="_blank" rel="noopener"><span class="bn-oda"><span class="bn-ic"><img class="bn-duvar" src="/img/katalog/bos-odak.webp?v={S}" width="640" height="438" alt="" decoding="async"></span><b>Burası sizin</b></span><span class="bn-ad">Boş dükkân</span></a></li>'''
    veri = json.dumps([{"s": o["slug"], "h": f'<section class="dkn-oda" aria-label="{k(o["ad"])}">' + sahne(o) + alt(o) + "</section>", "m": "/img/katalog/" + o["slug"], "a": o["ad"]} for o in O], ensure_ascii=False).replace("</", "<\\/")
    govde = f'''<main id="ana" class="kt" data-katalog data-surum="{S}">
 <section class="bn{" bn-yuksek" if n + 1 > 15 else ""}"><div class="bn-gok" aria-hidden="true"><i class="g-sabah"></i><i class="g-gunduz"></i><i class="g-aksam"></i><i class="g-gece"></i><b></b><b></b><b></b></div>
  <header class="bn-yan"><h1>Tasarım Kataloğu</h1><p>{sayi(n).capitalize()} dükkân, {sayi(n)} ayrı site. Birine girin, sitesi duvarda oynasın. Beğendiğinizi bize gösterin.</p>
   <p class="bn-saat"><span data-an>Bina sizin saatinizle yaşar.</span> <button type="button" data-gunu hidden></button></p>
   <div class="kt-suz">{sec("İşiniz", "sektor", D["sektorler"], O + G)}{sec("Tarz", "tarz", D["tarzlar"], O + G)}</div>
   <p class="kt-sayac" role="status" data-sayac></p>
  </header>
  <div class="bn-bina" data-bina>
   <div class="bn-yildiz" aria-hidden="true"><u></u><u></u></div>
   <button type="button" class="bn-gunes" role="slider" aria-label="Günün saati" aria-valuemin="0" aria-valuemax="24"><i></i><i></i></button>
   <div class="bn-cati" aria-hidden="true"><i class="c-gunduz"></i><i class="c-aksam"></i><i class="c-gece"></i><u></u><u></u><u></u><u></u><u></u><s></s><b></b></div>
   <ul class="bn-kat{" yuksek" if n + 1 > 15 else ""}">{"".join(dukkan(o, i >= 10) for i, o in enumerate(O))}{bos}</ul>
   <div class="bn-far" aria-hidden="true"><i></i></div>
  </div>
 </section>
 <p class="kt-not">Bu {sayi(n)} tasarımı katalog için biz yaptık. İşletme adları, fiyatlar ve adresler uydurmadır.</p>
 <section class="kt-gercek" data-gercek><h2>Yayında olan işlerimiz</h2><ul>{gercek}</ul></section>
 <section class="kt-son"><h2>Aklınızdaki burada yok mu?</h2><p>Beğendiğiniz bir siteyi ya da bir fotoğrafı gönderin, işinize göre sıfırdan çizelim. <a href="/#paketler">Paketler ve fiyatlar</a></p><a class="pill" href="{FIKIR}" target="_blank" rel="noopener">Fikrinizi anlatın</a></section>
 {SERIT}
 <script type="application/json" data-odalar>{veri}</script>
</main>'''
    v = {"@context": "https://schema.org", "@graph": [
        {"@type": "CollectionPage", "@id": f"{SITE}/katalog", "url": f"{SITE}/katalog", "name": "Tasarım Kataloğu", "inLanguage": "tr", "publisher": U.STUDYO,
         "mainEntity": {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": f'{o["ad"]}, {o["is"]}', "url": f'{SITE}/katalog/{o["slug"]}'} for i, o in enumerate(O)]}},
        U.kirinti(("Ana sayfa", "/"), ("Tasarım Kataloğu", "/katalog"))]}
    U.yaz("/katalog", sayfa("/katalog", "Web sitesi örnekleri: tasarım kataloğu | VİTRUDİO", "Kafe, otel, veteriner, gözlükçü, konut projesi ve daha fazlası için çalışan web sitesi örnekleri. İşinize ve tarzınıza göre seçin, açıp gezin.",
        govde, "katalog", "/img/katalog/paylas.jpg", "Önü açık bir binada her biri ayrı bir site gösteren dükkânlar", sinif="kagit", veri=v, gece=False, ek_bas=EK + SAAT))

def yakin(o, O):
    p = lambda b: 3 * len(set(o["sektor"]) & set(b["sektor"])) + 2 * len(set(o["tarz"]) & set(b["tarz"]))
    n = O.index(o); sira = sorted((b for b in O if b is not o), key=lambda b: (-p(b), (O.index(b) - n) % len(O)))
    return sira[:3]

def tek(o, D):
    O, s = D["ornekler"], o["slug"]
    tel = "".join(f'<li><img src="/img/katalog/{s}-t{i}.webp?v={S}" width="585" height="1266" loading="lazy" decoding="async" alt="{k(o["ad"])} telefonda, {i}. ekran"></li>' for i in (1, 2, 3) if os.path.exists(os.path.join(KOK, f"img/katalog/{s}-t{i}.webp")))
    etiket = ", ".join([D["sektorler"][x] for x in o["sektor"]] + [D["tarzlar"][x].lower() for x in o["tarz"]])
    canli = f' data-canli="/ornek/katalog/{s}/" data-ad="{k(o["ad"])}"'
    govde = f'''<main id="ana" class="kt kt-tek" data-katalog data-slug="{s}" data-surum="{S}">
 <section class="dkn-oda tk-oda" data-m="/img/katalog/{s}">{sahne(o, canli)}<a class="dkn-don kt-geri" href="/katalog">Binaya dön</a>{alt(o, "h1", False)}</section>
 <section class="tk-yazi"><p class="tk-buyuk">{k(o["yazi"])}</p>
  <div><h2>Kime yakışır</h2><p>{k(o["kime"])}</p><p class="kt-kucuk">Rengi, yazısı ve bölümleri işinize göre değişir, siteniz baştan çizilir. <a href="/#paketler">Paketler ve fiyatlar</a></p></div>
  <div><h2>İçinde ne var</h2><ul>{"".join(f"<li>{k(x)}</li>" for x in o["icinde"])}</ul></div></section>
 {f'<section class="kt-tel"><h2>Telefonda</h2><ul>{tel}</ul></section>' if tel else ""}
 <section class="kt-yakin"><h2>Yan dükkânlar</h2><ul class="bn-kat bn-yakin">{"".join(dukkan(b, True) for b in yakin(o, O))}</ul></section>
 <p class="kt-not">Bu tasarımı katalog için biz yaptık. İşletme adı, fiyatlar ve adresler uydurmadır.</p>
 {SERIT}
</main>'''
    v = {"@context": "https://schema.org", "@graph": [
        {"@type": "CreativeWork", "@id": f"{SITE}/katalog/{s}", "url": f"{SITE}/katalog/{s}", "name": f'{o["ad"]}, {o["is"]} için örnek web sitesi', "inLanguage": "tr", "creator": U.STUDYO, "image": f"{SITE}/img/katalog/{s}.webp", "keywords": etiket},
        U.kirinti(("Ana sayfa", "/"), ("Tasarım Kataloğu", "/katalog"), (o["ad"], f"/katalog/{s}"))]}
    U.yaz(f"/katalog/{s}", sayfa(f"/katalog/{s}", f'{o["is"]} web sitesi örneği: {o["ad"]} | VİTRUDİO', f'{o["is"]} için örnek web sitesi tasarımı. {o["cumle"]} Açıp gezin, telefonda ve bilgisayarda deneyin.',
        govde, "katalog", f"/img/katalog/{s}-p.jpg", o["alt"], sinif="kagit", veri=v, gece=False, ek_bas=EK))

def uret():
    D = U.veri("katalog"); oda_css(D["ornekler"], U.veri("katalog-oda")); liste(D)
    for o in D["ornekler"]: tek(o, D)
    klasor = os.path.join(KOK, "katalog"); acik = {o["slug"] + ".html" for o in D["ornekler"]}
    for f in os.listdir(klasor):
        if f.endswith(".html") and f not in acik: os.remove(os.path.join(klasor, f))
