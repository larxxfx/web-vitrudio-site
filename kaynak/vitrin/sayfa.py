"""/gallery/modeller sayfası: kabuğu (menü, altlık) gallery.html'den alır. python3 kaynak/vitrin/sayfa.py, ardından python3 kaynak/evren/uret.py"""
import os, re, sys, json
from html import escape as k
KOK = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path.insert(0, KOK + "/kaynak/evren"); import atlas
s = open(KOK + "/academy/gallery.html", encoding="utf-8").read(); E = json.load(open(KOK + "/kaynak/vitrin/eserler.json", encoding="utf-8")); e = E["usturlap"]
bas, tanim = "3B Modeller: çevirin ve inceleyin | VİTRUDİO Academy", "Usturlap, cep saati, yerküre, İyon başlığı ve Academy maketi. Blender'da kurulan beş modeli çevirin, yaklaşın, malzemesini değiştirin, parçalarına ayırın."
s = re.sub(r"<title>.*?</title>", f"<title>{bas}</title>", s); s = re.sub(r'(<meta name="description" content=")[^"]*', lambda m: m[1] + k(tanim), s); s = re.sub(r'(<meta property="og:title" content=")[^"]*', lambda m: m[1] + bas, s); s = re.sub(r'(<meta property="og:description" content=")[^"]*', lambda m: m[1] + k(tanim), s)
s = s.replace("https://academy.vitrudio.com/gallery\"", "https://academy.vitrudio.com/gallery/modeller\""); s = re.sub(r'<link rel="stylesheet" href="/galeri3b/galeri3b.css[^>]*>\n<link rel="stylesheet" href="/galeri3b/muze.css[^>]*>', '<link rel="stylesheet" href="/kampus3b/vitrin.css?v=7">', s); s = re.sub(r'<script type="module" src="/galeri3b/galeri3b.js[^>]*></script>', '<script src="/kampus3b/vitrin.js?v=3" type="module"></script>', s)
s = re.sub(r'<script type="application/ld\\+json">.*?</script>\n?', "", s, flags=re.S)
ik = lambda d: f'<svg viewBox="0 0 24 24" aria-hidden="true">{d}</svg>'
liste = "".join(f'<li><b>{k(x["ad"])}.</b> {k(x["oz"])} ' + " ".join(f'{k(n["b"])}: {k(n["m"])}' for n in x["notlar"]) + "</li>" for x in E.values())
g = f'''<main id="ana">
<section class="vt vt-tam" data-vitrin="tam" aria-labelledby="vt-bas">
 <div class="vt-sahne">
  <img class="vt-afis" src="/kampus3b/vitrin-afis.webp" width="900" height="1100" alt="" decoding="async">
  <div class="vt-kap"></div>
  <div class="vt-yazi"><h1 id="vt-bas">3B Modeller</h1>
   <div class="vt-bilgi" aria-live="polite"><h3>{k(e["ad"])}</h3><p>{k(e["oz"])}</p>
    <div class="vt-dene" hidden></div>
    <div class="vt-mal"><span aria-hidden="true">Malzeme</span><div class="vt-gor" role="group" aria-label="Malzeme"></div></div>
    <div class="vt-dug"><button class="vt-b vt-ayir" type="button"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3.5 20 7.5 12 11.5 4 7.5z M4 12l8 4 8-4 M4 16.5l8 4 8-4"/></svg><span>Parçalarına ayırın</span></button></div></div></div>
  <div class="vt-arac"><button type="button" data-is="yakin">{ik('<circle cx="10.5" cy="10.5" r="6.5"/><path d="m15.5 15.5 5 5M10.5 7.8v5.4M7.8 10.5h5.4"/>')}Yaklaş</button><button type="button" data-is="uzak">{ik('<circle cx="10.5" cy="10.5" r="6.5"/><path d="m15.5 15.5 5 5M7.8 10.5h5.4"/>')}Uzaklaş</button><button type="button" data-is="ekran">{ik('<path d="M4 9V4h5M20 9V4h-5M4 15v5h5M20 15v5h-5"/>')}Tam ekran</button></div>
  <ul class="vt-raf" aria-label="Eserler">{atlas.eser_raf()}</ul>
 </div>
 <noscript><ul class="in vt-liste">{liste}</ul></noscript>
 <a class="vt-muze" href="/gallery"><img src="/galeri3b/muze-poster.webp?v=2" srcset="/galeri3b/muze-poster.webp?v=2 1600w, /galeri3b/muze-poster-b.webp?v=2 2400w, /galeri3b/muze-poster-g.webp?v=2 3840w" sizes="100vw" width="1600" height="900" alt="" loading="lazy" decoding="async"><span>İçinde yürünen müze<small>Bu modellerden sonra salonlara girin</small></span></a>
</section>
</main>'''
s = s[:s.index('<main id="ana">')] + g + s[s.index("</main>") + 7:]; os.makedirs(KOK + "/academy/gallery", exist_ok=True); open(KOK + "/academy/gallery/modeller.html", "w", encoding="utf-8").write(s); print("academy/gallery/modeller.html", len(s) // 1024, "KB")
