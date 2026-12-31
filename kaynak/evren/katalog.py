"""Tasarım kataloğu: /katalog listesi ve her örneğin /katalog/<slug> sayfası. uret.py çağırır.
İçerik veri/katalog.json'da, örneklerin kendisi ornek/katalog/<slug>/ klasöründe, ekran görüntüleri ve videolar img/katalog'dadır."""
import json, os
from html import escape as k
from urllib.parse import quote
from kabuk import KOK, SITE, sayfa
import __main__ as U

S = 12  # katalog.css, katalog.js ve img/katalog sürümü
EK = f'\n<link rel="stylesheet" href="/katalog.css?v={S}">\n<script src="/katalog.js?v={S}" defer></script>'
WA = "https://wa.me/905010683308?text="

def isaret(o): return f'<button type="button" class="kt-isaret" data-isaret="{o["slug"]}" data-ad="{k(o["ad"])}" aria-pressed="false" aria-label="{k(o["ad"])} tasarımını listemde tut"><i aria-hidden="true"></i><span>Listeme ekle</span></button>'

BIR, ON = "sıfır,bir,iki,üç,dört,beş,altı,yedi,sekiz,dokuz".split(","), ",on,yirmi,otuz,kırk,elli,altmış,yetmiş,seksen,doksan".split(",")
sayi = lambda n: BIR[n] if n < 10 else (ON[n // 10] + (" " + BIR[n % 10] if n % 10 else ""))
sayfa_no = lambda i: 4 + 2 * i  # 2 ve 3 içindekiler; her örnek karşılıklı iki sayfa

def mesaj(o): return WA + quote(f'Merhaba, katalogdaki "{o["ad"]}" tasarımını beğendim (vitrudio.com/katalog/{o["slug"]}). İşletmem için benzerini konuşmak istiyorum.')

SERIT = f'''<aside class="kt-serit" aria-label="İşaretlediğiniz tasarımlar" hidden><p aria-live="polite"> <span></span></p><button type="button" data-temizle>Temizle</button><a class="pill" data-gonder target="_blank" rel="noopener" href="{WA}"><span class="g">WhatsApp'tan gönder</span><span class="d">Listeyi gönder</span></a></aside>'''
FIKIR = WA + quote("Merhaba, kataloğa baktım. Aklımda farklı bir tasarım var: ")
OK = lambda yon: f'<svg viewBox="0 0 18 12" aria-hidden="true"><path d="{"M7 1L2 6l5 5M2 6h15" if yon < 0 else "M11 1l5 5-5 5M16 6H1"}"/></svg>'

# --- masa ve kitap: görsel ile ışık kaynak/katalog/kitap/masa.py'den; sayfalar gerçek yazı ve görüntüdür
def kitap(sayfalar, alt=""):
    return f'''<div class="kp-kitap"><picture><source media="(max-width:700px)" srcset="/img/katalog/kitap-dar.webp?v={S}"><img class="kp-masa" src="/img/katalog/kitap.webp?v={S}" width="2350" height="1300" alt="" fetchpriority="high"></picture>
   <div class="kp-sayfalar">{sayfalar}<img class="kp-golge" src="/img/katalog/kitap-golge.webp?v={S}" width="1200" height="750" alt=""></div>{alt}</div>'''

def sec(ad, tur, bos, secenek, L):
    return f'<label class="kp-sec"><span>{ad}</span><select data-sec="{tur}"><option value="">{bos}</option>' + "".join(f'<option value="{s}">{k(a)}</option>' for s, a in secenek.items() if any(s in o[tur] for o in L)) + "</select></label>"

def liste(D):
    O, G = D["ornekler"], D["gercek"]; n = len(O); y = (n + 1) // 2
    gercek = "".join(f'''<li class="kt-kart"{" data-luevra" if o["slug"] == "luevra" else ""}><a class="kt-ekran" href="/projects/{o["slug"]}"><img src="{o["gorsel"]}-o.webp" srcset="{o["gorsel"]}-o.webp 1000w, {o["gorsel"]}.webp 1600w" sizes="(max-width:760px) 94vw, 32vw" width="1600" height="1120" alt="{k(o["alt"])}" loading="lazy" decoding="async"></a><div class="kt-yazi"><h3><a href="/projects/{o["slug"]}">{k(o["ad"])}</a></h3><p>{k(o["is"])}</p></div></li>''' for o in G)
    satir = lambda i, o: f'<li><a href="/katalog/{o["slug"]}" data-git="{o["slug"]}"><span>{k(o["is"])}</span><i>{k(o["ad"])}</i><b>{sayfa_no(i)}</b></a></li>'
    sutun = lambda a, b: "".join(satir(i, O[i]) for i in range(a, b))
    icerik = f'''<div class="kp-s kp-ic" data-ic><div class="kp-y sol"><h2>İçindekiler</h2><ol>{sutun(0, y)}</ol></div><div class="kp-y sag"><p class="kp-not">Bir satıra dokunun, o sayfa açılsın.</p><ol start="{y + 1}">{sutun(y, n)}</ol></div></div><div class="kp-s kp-son" data-son hidden><div class="kp-y sol buyuk"><h2>Son sayfa boş, çünkü sizin.</h2></div><div class="kp-y sag buyuk"><p>İşinizi birkaç cümleyle yazın. Beğendiğiniz bir siteyi ya da fotoğrafı da ekleyebilirsiniz.</p><a href="{FIKIR}" target="_blank" rel="noopener">Fikrinizi anlatın</a></div></div>'''
    cevir = f'''
   <div class="kp-cevir"><button type="button" data-yon="-1" aria-label="Önceki sayfa" disabled>{OK(-1)}<span>Önceki</span></button><p data-say role="status">Sayfa 2 – 3</p><button type="button" data-yon="1" aria-label="Sonraki sayfa"><span>Sonraki</span>{OK(1)}</button></div>
   <canvas aria-hidden="true"></canvas>'''
    veri = json.dumps([{"s": o["slug"], "a": o["ad"], "i": o["is"], "c": o["cumle"], "alt": o["alt"], "k": o["sektor"], "t": o["tarz"], "n": sayfa_no(i)} for i, o in enumerate(O)], ensure_ascii=False).replace("</", "<\\/")
    ilk = O[0]
    govde = f'''<main id="ana" class="kt" data-katalog data-surum="{S}">
 <section class="kp">
  <div class="kp-yazi">
   <div data-giris><h1>Tasarım Kataloğu</h1><p>Sitenizin neye benzeyeceğini konuşmadan önce görün. {sayi(n).capitalize()} iş için hazırladığımız örnekler bu kitapta: sayfayı çevirin, beğendiğinizi açıp gezin.</p>
    <div class="kp-suz">{sec("İşiniz", "sektor", "Bütün işler", D["sektorler"], O)}{sec("Tarzınız", "tarz", "Bütün tarzlar", D["tarzlar"], O)}</div>
    <p class="kp-sonuc" role="status" data-sonuc></p><button type="button" class="kp-dugme" data-ac>İlk örneği açın</button></div>
   <div data-ornek hidden><p data-is></p><h2></h2><p data-cumle></p>
    <div class="kp-is"><a class="kp-dugme" data-gir href="/ornek/katalog/{ilk["slug"]}/">Siteyi gezin</a><a class="kp-dugme cizgili" data-iste href="{WA}" target="_blank" rel="noopener">Bunu istiyorum</a><button type="button" class="kt-isaret" data-isaret="{ilk["slug"]}" data-ad="{k(ilk["ad"])}" aria-pressed="false"><i aria-hidden="true"></i><span>Listeme ekle</span></button></div>
    <p class="kp-alt"><button type="button" class="kp-link" data-basa>İçindekiler</button><a class="kp-link" data-ayrinti href="/katalog/{ilk["slug"]}">Ayrıntılar</a></p></div>
  </div>
  {kitap(icerik, cevir)}
 </section>
 <p class="kt-not">Bu {sayi(n)} tasarımı katalog için biz yaptık. İşletme adları, fiyatlar ve adresler uydurmadır.</p>
 <section class="kt-gercek"><h2>Yayında olan işlerimiz</h2><ul>{gercek}</ul></section>
 <section class="kt-son"><h2>Aklınızdaki burada yok mu?</h2><p>Beğendiğiniz bir siteyi ya da bir fotoğrafı gönderin, işinize göre sıfırdan çizelim. <a href="/#paketler">Paketler ve fiyatlar</a></p><a class="pill" href="{FIKIR}" target="_blank" rel="noopener">Fikrinizi anlatın</a></section>
 {SERIT}
 <script type="application/json" data-veri>{veri}</script>
</main>'''
    v = {"@context": "https://schema.org", "@graph": [
        {"@type": "CollectionPage", "@id": f"{SITE}/katalog", "url": f"{SITE}/katalog", "name": "Tasarım Kataloğu", "inLanguage": "tr", "publisher": U.STUDYO,
         "mainEntity": {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": f'{o["ad"]}, {o["is"]}', "url": f'{SITE}/katalog/{o["slug"]}'} for i, o in enumerate(O)]}},
        U.kirinti(("Ana sayfa", "/"), ("Tasarım Kataloğu", "/katalog"))]}
    U.yaz("/katalog", sayfa("/katalog", "Web sitesi örnekleri: tasarım kataloğu | VİTRUDİO", "Kafe, otel, veteriner, gözlükçü, konut projesi ve daha fazlası için çalışan web sitesi örnekleri. İşinize ve tarzınıza göre seçin, açıp gezin.",
        govde, "katalog", "/img/katalog/paylas.jpg", "Keten masada açık duran bordo ciltli katalog, sayfalarında örnek bir web sitesi", sinif="kagit", veri=v, gece=False, ek_bas=EK))

def yakin(o, O):
    p = lambda b: 3 * len(set(o["sektor"]) & set(b["sektor"])) + 2 * len(set(o["tarz"]) & set(b["tarz"]))
    n = O.index(o); sira = sorted((b for b in O if b is not o), key=lambda b: (-p(b), (O.index(b) - n) % len(O)))
    return sira[:3]

def kart(b): return f'''<li class="kt-kart"><a class="kt-ekran" href="/katalog/{b["slug"]}"><img src="/img/katalog/{b["slug"]}-k.webp?v={S}" width="800" height="500" alt="" loading="lazy" decoding="async"></a><div class="kt-yazi"><h3><a href="/katalog/{b["slug"]}">{k(b["is"])}</a></h3><p>{k(b["ad"])}. {k(b["cumle"])}</p></div></li>'''

def tek(o, D):
    O, s = D["ornekler"], o["slug"]
    tel = "".join(f'<li><img src="/img/katalog/{s}-t{i}.webp?v={S}" width="585" height="1266" loading="lazy" decoding="async" alt="{k(o["ad"])} telefonda, {i}. ekran"></li>' for i in (1, 2, 3) if os.path.exists(os.path.join(KOK, f"img/katalog/{s}-t{i}.webp")))
    etiket = ", ".join([D["sektorler"][x] for x in o["sektor"]] + [D["tarzlar"][x].lower() for x in o["tarz"]])
    acik = f'''<div class="kp-s"><a href="/ornek/katalog/{s}/" data-gir aria-label="{k(o["ad"])} sitesini gezin"><picture><source media="(max-width:700px)" srcset="/img/katalog/{s}-d.webp?v={S}"><img src="/img/katalog/{s}.webp?v={S}" alt="{k(o["alt"])}" fetchpriority="high"></picture></a></div>'''
    govde = f'''<main id="ana" class="kt kt-tek" data-katalog data-slug="{s}" data-surum="{S}">
 <section class="kp acik">
  <div class="kp-yazi"><a class="kp-link" href="/katalog#{s}">Kataloğa dön</a><p data-is>{k(o["is"])}</p><h1>{k(o["ad"])}</h1><p>{k(o["cumle"])}</p>
   <div class="kp-is"><a class="kp-dugme" data-gir href="/ornek/katalog/{s}/">Siteyi gezin</a><a class="kp-dugme cizgili" href="{mesaj(o)}" target="_blank" rel="noopener">Bunu istiyorum</a><button type="button" class="kt-isaret" data-isaret="{s}" data-ad="{k(o["ad"])}" aria-pressed="false" aria-label="{k(o["ad"])} tasarımını listemde tut"><i aria-hidden="true"></i><span>Listeme ekle</span></button></div></div>
  {kitap(acik)}
 </section>
 <section class="tk-yazi"><p class="tk-buyuk">{k(o["yazi"])}</p>
  <div><h2>Kime yakışır</h2><p>{k(o["kime"])}</p><p class="kt-kucuk">Rengi, yazısı ve bölümleri işinize göre değişir, siteniz baştan çizilir. <a href="/#paketler">Paketler ve fiyatlar</a></p></div>
  <div><h2>İçinde ne var</h2><ul>{"".join(f"<li>{k(x)}</li>" for x in o["icinde"])}</ul></div></section>
 {f'<section class="kt-tel"><h2>Telefonda</h2><ul>{tel}</ul></section>' if tel else ""}
 <section class="kt-yakin"><h2>Buna yakın sayfalar</h2><ul>{"".join(kart(b) for b in yakin(o, O))}</ul></section>
 <p class="kt-not">Bu tasarımı katalog için biz yaptık. İşletme adı, fiyatlar ve adresler uydurmadır.</p>
 {SERIT}
</main>'''
    v = {"@context": "https://schema.org", "@graph": [
        {"@type": "CreativeWork", "@id": f"{SITE}/katalog/{s}", "url": f"{SITE}/katalog/{s}", "name": f'{o["ad"]}, {o["is"]} için örnek web sitesi', "inLanguage": "tr", "creator": U.STUDYO, "image": f"{SITE}/img/katalog/{s}.webp", "keywords": etiket},
        U.kirinti(("Ana sayfa", "/"), ("Tasarım Kataloğu", "/katalog"), (o["ad"], f"/katalog/{s}"))]}
    U.yaz(f"/katalog/{s}", sayfa(f"/katalog/{s}", f'{o["is"]} web sitesi örneği: {o["ad"]} | VİTRUDİO', f'{o["is"]} için örnek web sitesi tasarımı. {o["cumle"]} Açıp gezin, telefonda ve bilgisayarda deneyin.',
        govde, "katalog", f"/img/katalog/{s}-p.jpg", o["alt"], sinif="kagit", veri=v, gece=False, ek_bas=EK))

def uret():
    D = U.veri("katalog"); liste(D)
    for o in D["ornekler"]: tek(o, D)
    klasor = os.path.join(KOK, "katalog"); acik = {o["slug"] + ".html" for o in D["ornekler"]}
    for f in os.listdir(klasor):
        if f.endswith(".html") and f not in acik: os.remove(os.path.join(klasor, f))
