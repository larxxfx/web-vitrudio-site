"""Yapay Zekâ Deney Atölyesi, Yapay Zekâ Araç Kutusu ve Dergi sayfaları. uret.py çağırır; içerik veri/deneyler.json, araclar.json ve dergi.json içindedir.
Grafikler satır içi SVG'dir: renk ve kalınlık evren.css'ten, sayılar aşağıdaki işlevlerden gelir."""
import re
from html import escape as k
from kabuk import SITE, sayfa
import __main__ as U  # uret.py doğrudan çalıştırılır; ortak yardımcılar oradan gelir

AY = "Ocak Şubat Mart Nisan Mayıs Haziran Temmuz Ağustos Eylül Ekim Kasım Aralık".split()
def tarih(t): y, a, g = t.split("-"); return f"{int(g)} {AY[int(a) - 1]} {y}"
def zaman(t): return f'<time datetime="{t}">{tarih(t)}</time>'
def ara(*s): return k(" ".join(s))
def yayinci(): return {**U.STUDYO, "logo": {"@type": "ImageObject", "url": f"{SITE}/apple-touch-icon.png"}}

def deney_gizli():
    """Deneyler bölümü gizliyse sayfaları üretilmez, eski çıktılar silinir; içerik veri/deneyler.json'da durur."""
    return bool(U.veri("deneyler").get("gizli"))

def dizin(ad):
    for d in ([] if deney_gizli() else U.veri("deneyler")["deneyler"]): ad[f"/experiments/{d['slug']}"] = (d["ad"], "Deney Atölyesi")
    A = U.veri("araclar")
    for a in A["araclar"]: ad[f"/toolbox/{a['slug']}"] = (a["ad"], "Yapay Zekâ Araç Kutusu")
    for y in U.veri("dergi")["yazilar"]: ad[f"/journal/{y['slug']}"] = (y["ad"], "Dergi")

def suzgec(kat, kullanilan, etiket, yer):
    """Arama kutusu ve kategori düğmeleri. kullanilan: her içeriğin kategori kodu (liste); sayılar buradan gelir, boş kategori görünmez."""
    say = {i: list(kullanilan).count(i) for i in kat}
    d = f'<button type="button" data-kat="" aria-pressed="true"><span>Tümü</span><i>{len(list(kullanilan))}</i></button>'
    d += "".join(f'<button type="button" data-kat="{i}" aria-pressed="false"><span>{k(a)}</span><i>{say[i]}</i></button>' for i, a in kat.items() if say[i])
    return f'''<div class="ev-suzgec">
  <label class="ev-ara"><span class="gizli">{etiket}</span><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6.5"/><path d="m15.5 15.5 5 5"/></svg><input type="search" placeholder="{yer}" autocomplete="off" enterkeyhint="search"></label>
  <div class="ev-katlar" role="group" aria-label="Kategori">{d}</div>
  <p class="ev-sayac" data-sayac role="status"></p>
 </div>'''

BOS = '<p class="ev-bos" data-bos hidden>Buna uyan bir şey yok. <button type="button" data-temizle>Aramayı temizle</button></p>'

# ---------------------------------------------------------------- Çizimler
def noktalar(dizi, sutun, etiket="", sinif=""):
    """dizi: her karakter bir nokta. o dolu, x halka (yanlış/şüpheli), - sönük."""
    r = (len(dizi) + sutun - 1) // sutun
    yer = {c: "" for c in "ox-"}
    for i, c in enumerate(dizi): yer[c] += f"M{i % sutun * 10 + 5} {i // sutun * 10 + 5}h0"
    halka = "".join(f'<circle cx="{i % sutun * 10 + 5}" cy="{i // sutun * 10 + 5}" r="3.1"/>' for i, c in enumerate(dizi) if c == "x")
    return (f'<svg class="nk {sinif}" viewBox="0 0 {sutun * 10} {r * 10}" ' + (f'role="img" aria-label="{k(etiket)}"' if etiket else 'aria-hidden="true"') + ">"
            + (f'<path class="o" d="{yer["o"]}"/>' if yer["o"] else "") + (f'<path class="s" d="{yer["-"]}"/>' if yer["-"] else "") + halka + "</svg>")

def aciklama(*s):  # (işaret, yazı)
    return '<ul class="nk-acik">' + "".join(f"<li>{noktalar(i, 1)}{k(y)}</li>" for i, y in s) + "</ul>"

def cubuk(deger, en, sinif=""):
    return f'<svg class="cb {sinif}" viewBox="0 0 100 10" preserveAspectRatio="none" aria-hidden="true"><rect width="{deger / en * 100:.2f}" height="10"/></svg>'

YANLIS = {14, 35, 146, 256, 261, 263}  # 291 sorunun kitapçık sırasındaki yeri (AYT, sonra TYT)
ALAN = "".join("x" if i in YANLIS else "o" for i in range(291))

# ---------------------------------------------------------------- Etkileşimli grafikler
# Sayılar kayıttaki gibidir; yalnızca gösterim değişti. Satıra dokununca ayrıntı açılır (evren.js), ekrana girince dolar (evren.css).
def yuzde(a, b, basamak=1):
    v = a / b * 100
    return "%" + (str(round(v)) if abs(v - round(v)) < 1e-9 else f"{v:.{basamak}f}".replace(".", ","))

def yigin(parcalar, toplam):
    """parcalar: (değer, sınıf). Yan yana dolan yatay çubuk."""
    x, r = 0, []
    for n, (v, c) in enumerate(parcalar):
        if v: r.append(f'<rect class="{c} dol d{n}" x="{x / toplam * 100:.3f}" width="{v / toplam * 100:.3f}" height="10"/>')
        x += v
    return f'<svg class="gr-cubuk" viewBox="0 0 100 10" preserveAspectRatio="none" aria-hidden="true"><rect class="iz" width="100" height="10"/>{"".join(r)}</svg>'

_say = [0]
def satir(ad, parcalar, toplam, sag, ayrinti, kucuk=""):
    _say[0] += 1; i = f"gr{_say[0]}"
    return (f'<li class="gr-satir"><button type="button" aria-expanded="false" aria-controls="{i}">'
            f'<span class="gr-ad">{k(ad)}</span>{yigin(parcalar, toplam)}<span class="gr-say">{sag}</span>'
            + (f'<span class="gr-kucuk">{kucuk}</span>' if kucuk else "") +
            f'<i class="gr-ok" aria-hidden="true"></i></button><p class="gr-ayr" id="{i}" hidden>{ayrinti}</p></li>')

def lejant(*s):
    return '<ul class="gr-lejant">' + "".join(f'<li><i class="{c}"></i>{k(y)}</li>' for c, y in s) + "</ul>"

def halka(a, b, ust, alt):
    C = 2 * 3.14159265 * 52
    return (f'<div class="gr-halka"><svg viewBox="0 0 120 120" aria-hidden="true"><circle class="iz" cx="60" cy="60" r="52"/>'
            f'<circle class="deger dol" cx="60" cy="60" r="52" stroke-dasharray="{C:.2f}" stroke-dashoffset="{C * (1 - a / b):.2f}"/></svg>'
            f'<p><b>{ust}</b><span>{alt}</span></p></div>')

def kitapcik(dizi, sutun=30):
    """Her soru bir kare, kitapçık sırasıyla; yanlışlar ayrı renkte."""
    o = "".join(f"M{i % sutun * 4} {i // sutun * 4}h3v3h-3z" for i, c in enumerate(dizi) if c == "o")
    x = "".join(f'<rect class="y" x="{i % sutun * 4}" y="{i // sutun * 4}" width="3" height="3"/>' for i, c in enumerate(dizi) if c == "x")
    r = (len(dizi) + sutun - 1) // sutun
    return f'<svg class="gr-kitap" viewBox="-1 -1 {sutun * 4 + 1} {r * 4 + 1}" role="img" aria-label="291 soru kitapçık sırasıyla; 6 yanlış işaretli"><path class="d" d="{o}"/>{x}</svg>'

def g_sorular(d=None):
    # (ders, soru, yanlış)
    D = [("Matematik", 61, 0), ("Geometri", 19, 0), ("Fizik", 21, 0), ("Kimya", 20, 1), ("Biyoloji", 19, 1), ("Türkçe ve edebiyat", 64, 4), ("Tarih ve coğrafya", 48, 0), ("Felsefe ve din", 39, 0)]
    top = sum(n for _, n, _ in D); yan = sum(y for _, _, y in D)
    en = max(n for _, n, _ in D)
    s = "".join(satir(a, [(n - y, "d"), (y, "y")], en, f"<b>{n - y}</b>/{n}",
                      (f"{n} sorunun hepsi doğru." if not y else f"{n} sorudan {n - y} doğru, {y} yanlış."), yuzde(n - y, n))
                for a, n, y in D)
    return f'''<figure class="ev-sekil gr">
 <div class="gr-ozet">{halka(top - yan, top, f"{top - yan}/{top}", f"doğru, {yuzde(top - yan, top)}")}
  <div class="gr-ozet-yazi"><p class="gr-baslik">{yan} yanlışın 4'ü Türkçe ve edebiyatta.</p><p>Matematik, geometri, fizik, tarih ve coğrafya, felsefe ve din hatasız. Bir derse dokunun, ayrıntısı açılsın.</p>
  <div class="gr-kitap-kutu"><p class="gr-kucukbaslik">Kitapçık sırasıyla 291 soru</p>{kitapcik(ALAN)}</div></div>
 </div>
 <ul class="gr-liste" aria-label="Derslere göre doğru cevap sayısı">{s}</ul>
 <figcaption>Çubuğun boyu dersteki soru sayısı. {lejant(("d", "Doğru"), ("y", "Yanlış"))}</figcaption></figure>'''

def g_okuma(d=None):
    S = [("İyi", 30, 0, 0), ("Orta", 22, 8, 0), ("Kötü", 2, 14, 14), ("Çok kötü", 0, 0, 30)]
    def ay(g, b, r):
        return ", ".join(f"{n} {y}" for n, y in ((g, "geçti"), (b, "boşuna geri döndü"), (r, "haklı olarak geri döndü")) if n) + "."
    s = "".join(satir(f"{a} fotoğraf", [(g, "d"), (b, "y"), (r, "s")], 30, f"<b>{g}</b>/30 geçti", ay(g, b, r)) for a, g, b, r in S)
    return f'''<figure class="ev-sekil gr">
 <p class="gr-baslik ayri">Fotoğraf kötüleştikçe ikinci okuma daha çok devreye giriyor.</p>
 <ul class="gr-liste" aria-label="Fotoğraf kalitesine göre okuma sonuçları">{s}</ul>
 <figcaption>Fotoğraf kalitesine göre 30'ar fotoğraf. Bir satıra dokunun, sayılar açılsın. {lejant(("d", "Geçti, hatasız"), ("y", "Doğru okundu ama yeniden çekim istendi"), ("s", "Okunamadı, yeniden çekim istendi"))}</figcaption></figure>'''

def g_kapi(d=None):
    D = [("Bütün fotoğraflar", 40, 15), ("İyi fotoğraf", 8, 1), ("Orta fotoğraf", 17, 1)]
    s = "".join(f'''<li class="gr-ikili"><p class="gr-ad">{a}</p>
  <div class="gr-cift"><span class="gr-eski">{x}</span><svg class="gr-cubuk" viewBox="0 0 100 10" preserveAspectRatio="none" aria-hidden="true"><rect class="iz" width="100" height="10"/><rect class="e dol" width="{x / 40 * 100:.2f}" height="10"/><rect class="d dol d1" width="{y / 40 * 100:.2f}" height="10"/></svg><b>{y}</b></div>
  <p class="gr-fark">{x} fotoğraftan {y} fotoğrafa, {yuzde(x - y, x)} daha az</p></li>''' for a, x, y in D)
    return f'''<figure class="ev-sekil gr">
 <p class="gr-baslik ayri">Yeni kapı, doğru okunan fotoğrafı çok daha az geri çeviriyor.</p>
 <ul class="gr-ikililer">{s}</ul>
 <figcaption>Doğru okunduğu hâlde yeniden çekilmesi istenen fotoğraf sayısı. {lejant(("e", "Eski kapı"), ("d", "Yeni kapı"))}</figcaption></figure>'''

def g_eminim(d=None):
    S = [("Güçlü modeller", 60, 1, 0, "61 soruda 1 yanlış", ""),
         ("Hafif model, tek başına", 69, 20, 0, "89 soruda 20 yanlış, hepsinde \"eminim\" dedi", "20 yanlışın hiçbiri yakalanmadı"),
         ("Kuraldan sonra", 42, 0, 7, "49 soruda 7 yanlış, yedisi de \"şüpheli\" diye ayrıldı", "7 yanlışın 7'si yakalandı")]
    s = "".join(f'''<li class="gr-kart{" iyi" if s_ else (" kotu" if y > 1 else "")}">
  <p class="gr-ad">{a}</p><p class="gr-buyuk">{yuzde(g, g + y + s_)}<span>doğru</span></p>
  {yigin([(g, "d"), (y, "y"), (s_, "s")], g + y + s_)}
  <p class="gr-alt">{k(t)}</p>{f'<p class="gr-rozet">{k(r)}</p>' if r else ""}
  {noktalar("o" * g + "x" * y + "-" * s_, 15, "", "gr-nokta")}</li>''' for a, g, y, s_, t, r in S)
    return f'''<figure class="ev-sekil gr">
 <p class="gr-baslik ayri">Hafif model emin olduğunu söylediğinde bile yanılıyordu. Kural, yanlışların hepsini ayırdı.</p>
 <ul class="gr-kartlar">{s}</ul>
 <figcaption>Her nokta bir soru. {lejant(("d", "Doğru"), ("y", "Yanlış"), ("s", "Yanlış, şüpheli olarak ayrıldı"))}</figcaption></figure>'''

def ciftler(D, en, birim, once, sonra, esik=None):
    s = "".join(f'<tr><th scope="row">{a}</th><td class="ciz">{cubuk(x, en, "eski")}{cubuk(y, en)}{f"<i></i>" if esik else ""}</td><td class="say"><span>{xs}{birim}</span><b>{ys}{birim}</b></td></tr>'
                for a, x, y, xs, ys in D)
    return f'<table class="cb-tablo{" esikli" if esik else ""}"><thead class="gizli"><tr><th>Ölçü</th><th>Çizim</th><th>{once}, sonra {sonra}</th></tr></thead><tbody>{s}</tbody></table>'

def akis(adimlar):
    """adimlar: (numara, başlık, yazı, sınıf). Soldan sağa akan, telefonda alt alta dizilen adımlar."""
    return '<ol class="ak">' + "".join(
        f'<li class="ak-adim {c}"><span class="ak-no">{n}</span><p class="ak-bas">{k(b)}</p><p class="ak-yazi">{y}</p></li>'
        for n, b, y, c in adimlar) + "</ol>"

def isaret_dogrusu():
    """(n−3)(n−8) < 0 örneğinin işaret doğrusu: sıfırlar 3 ve 8, aralıklar +, −, +."""
    return '''<div class="ak-dogru" role="img" aria-label="(n eksi 3)(n eksi 8) ifadesinin işareti: 3'ten küçükte artı, 3 ile 8 arasında eksi, 8'den büyükte artı. Çözüm aralığı 3 ile 8 arası, uçlar dahil değil.">
  <div class="ak-cizgi"><span class="ak-ar arti">+</span><b class="ak-sifir">3</b><span class="ak-ar eksi cozum">−</span><b class="ak-sifir">8</b><span class="ak-ar arti">+</span></div>
  <p class="ak-dogru-alt"><span>n &lt; 3</span><span>3 &lt; n &lt; 8</span><span>n &gt; 8</span></p>
 </div>'''

def g_ekran(d=None):
    alt = "ÇİZ HOCAM'da bir türev sorusu: altta kodun kurduğu değişim tablosu, artı ve eksiler, yerel maksimum 10, yerel minimum eksi 22"
    adim = akis([
        ("01", "Model ifadeyi söyler", "Yalnızca tek satır: <code>(n−3)(n−8) &lt; 0</code>. Tablo yazmaz.", ""),
        ("02", "Kod hesaplar", "Kesin kesirlerle sıfır noktalarını bulur, her aralığı ayrıca sınar.", "vurgu"),
        ("03", "Tablo kurulur", "Her işaret bir hesabın sonucu. Kod emin değilse tablo hiç gösterilmez.", ""),
    ])
    return f'''<figure class="ev-sekil gr ak-sekil">
 <p class="gr-baslik ayri">Tabloyu artık model tahmin etmiyor, kod hesaplıyor.</p>
 {adim}
 <div class="ak-ornek"><p class="gr-kucukbaslik">Sayfadaki örnek: (n−3)(n−8) &lt; 0</p>{isaret_dogrusu()}
  <p class="ak-not">Çözüm 3 ile 8 arası; uçlar dahil değil, yani (3, 8). Açık ve kapalı aralık farkını şıklarda da aynı kod denetliyor.</p></div>
 <div class="ak-karsi"><div class="ak-kutu eski"><p class="gr-kucukbaslik">Önce</p><p>Model tabloyu hesaplamıyor, benzerini yazıyordu. Bir AYT diziler sorusunda tablo yanlış kuruldu.</p></div>
  <div class="ak-kutu yeni"><p class="gr-kucukbaslik">Şimdi</p><p>Modelin kendi uydurduğu tablo satırları atılıyor. Türev sorularındaki artan, azalan aralıklar ve uç değerler de aynı yoldan geliyor.</p></div></div>
 <button type="button" class="ak-resim" data-buyuk="/img/evren/cizhocam-tablo.webp" aria-label="Büyüt: {alt}">{U.resim("/img/evren/cizhocam-tablo.webp", 1291, 930, alt, False)}</button>
 <figcaption>Uygulamadaki örnek çözüm, 24 Aralık 2026. Görsele dokununca büyür.</figcaption></figure>'''

def g_mudur(d=None):
    alt = "OFICE örnek görünümü: Genel Müdür sohbeti"
    yollar = '''<div class="ak-yol" data-akis>
  <div class="ak-secim" role="group" aria-label="Mesaj türü"><button type="button" aria-pressed="true" data-yol="sohbet">Selam ya da soru</button><button type="button" aria-pressed="false" data-yol="is">Açık bir iş isteği</button></div>
  <ol class="ak ak-dal">
   <li class="ak-adim"><span class="ak-no">01</span><p class="ak-bas">Mesaj gelir</p><p class="ak-yazi" data-yol-yazi="sohbet">Örneğin bir "merhaba".</p><p class="ak-yazi" data-yol-yazi="is" hidden>Bir işin yapılmasını açıkça isteyen bir cümle.</p></li>
   <li class="ak-adim"><span class="ak-no">02</span><p class="ak-bas">Model cevap yazar</p><p class="ak-yazi">Projeleri, ekibi ve açık görevleri görerek cevaplar; görev de önerebilir.</p></li>
   <li class="ak-adim vurgu"><span class="ak-no">03</span><p class="ak-bas">Kod süzer</p><p class="ak-yazi" data-yol-yazi="sohbet">Mesajda iş isteği yok: model önerse bile görev açılmaz.</p><p class="ak-yazi" data-yol-yazi="is" hidden>İş isteği var: bir mesaj en fazla üç görev açabilir.</p></li>
   <li class="ak-adim son"><span class="ak-no">04</span><p class="ak-bas" data-yol-yazi="sohbet">Sohbet olarak kalır</p><p class="ak-bas" data-yol-yazi="is" hidden>Görev sıraya girer</p><p class="ak-yazi" data-yol-yazi="sohbet">Hiçbir şey kayda görev olarak düşmez.</p><p class="ak-yazi" data-yol-yazi="is" hidden>Önerilen kişiyle ekranda görünür; kimin neyi neden yaptığı kayıtta kalır.</p></li>
  </ol></div>'''
    return f'''<figure class="ev-sekil gr ak-sekil">
 <p class="gr-baslik ayri">Model önerir, karar kodda. İki mesaj türünü seçip yolu izleyin.</p>
 {yollar}
 <ul class="ak-kurallar"><li><b>3</b><span>bir mesajda açılabilecek en fazla görev</span></li><li><b>0</b><span>iş isteği olmayan mesajda açılan görev</span></li><li><b>Sınırlı</b><span>günlük cevap sayısı</span></li></ul>
 <button type="button" class="ak-resim" data-buyuk="/img/evren/ofice-sohbet.webp" aria-label="Büyüt: {alt}">{U.resim("/img/evren/ofice-sohbet.webp", *boyut("ofice-sohbet.webp"), alt, False)}</button>
 <figcaption>OFICE'in herkese açık örnek görünümü. İçindeki mesajlar ve durumlar örnektir.</figcaption></figure>'''

def boyut(ad):
    from kabuk import kaynak_dosya
    b = open(kaynak_dosya("img/evren/" + ad, "satis"), "rb").read(64)
    if b[12:16] == b"VP8X": return int.from_bytes(b[24:27], "little") + 1, int.from_bytes(b[27:30], "little") + 1
    if b[12:16] == b"VP8 ": return int.from_bytes(b[26:28], "little") & 0x3FFF, int.from_bytes(b[28:30], "little") & 0x3FFF
    n = int.from_bytes(b[21:25], "little"); return (n & 0x3FFF) + 1, (n >> 14 & 0x3FFF) + 1

def g_lcp():
    D = [("Aydınlatma metni", 4.4, 1.1, "4,4", "1,1"), ("Yönetim girişi", 4.3, .9, "4,3", "0,9"), ("Ana sayfa", 4.4, 4.4, "4,4", "4,4")]
    return f'''<figure class="ev-cizim">{ciftler(D, 5, " sn", "Önce", "önceden hazırlanınca", 2.5)}
 <figcaption>En büyük parçanın görünme süresi. Dikey çizgi Google'ın 2,5 saniyelik eşiği. <ul class="nk-acik"><li><i class="ks eski"></i>Önce</li><li><i class="ks"></i>Sonra</li></ul></figcaption></figure>'''

def g_karsitlik():
    D = [("Fildişi", "Koyu bordo", "19,1", "a", 1), ("Şampanya altını", "Koyu bordo", "10,2", "b", 1), ("Koyu altın", "Koyu bordo", "6,9", "c", 1),
         ("Bordo", "Krem", "11,7", "d", 1), ("Koyu altın", "Krem", "2,6", "e", 0), ("Bordo", "Koyu bordo", "1,5", "f", 0)]
    s = "".join(f'<li class="kr-{c}"><b>{o}</b><span>{y} / {z}</span><em>{o}:1, {"okunur" if t else "yetersiz"}</em></li>' for y, z, o, c, t in D)
    return f'<figure class="ev-cizim"><ul class="kr">{s}</ul><figcaption>Her kutu kendi yazı ve zemin rengiyle yazıldı. Normal yazı için sınır 4,5:1. Son kutudaki yazı, 1,5:1 karşıtlığı göstermek için bilerek okunmaz bırakıldı.</figcaption></figure>'

GRAFIK = {"sorular": g_sorular, "okuma": g_okuma, "kapi": g_kapi, "eminim": g_eminim, "ekran": g_ekran, "mudur": g_mudur}
YAZI = {"lcp": g_lcp, "karsitlik": g_karsitlik}

# ---------------------------------------------------------------- Deney Atölyesi
def deneyler():
    V = U.veri("deneyler"); K = V["kategoriler"]; D = V["deneyler"]
    satir = "".join(f'''
   <li data-ara="{ara(d["ad"], d["ozet"], K[d["kategori"]], *d["araclar"])}" data-kategori="{d["kategori"]}"><a href="/experiments/{d["slug"]}">
    <p class="sayi"><b>{k(d["sayi"])}</b><span>{k(d["sayiAlt"])}</span></p>
    <div><h2>{k(d["ad"])}</h2><p>{k(d["ozet"])}</p></div>
    <p class="ust">{K[d["kategori"]]}<br>{zaman(d["tarih"])}</p></a></li>''' for d in D)
    govde = f'''<main id="ana" class="ev">
 <div class="in ev-giris ev-iki"><h1>Yapay Zekâ Deney Atölyesi</h1><p>Yapay zekâyı kendi projelerimizde deniyor, ne çıktıysa onu yazıyoruz. Yanlışlar da burada.</p></div>
 <figure class="in ev-alan-cizim"><a href="/experiments/291-soru" aria-label="291 soruluk deneyi aç">{noktalar(ALAN, 33, "291 noktalık alan: 285 dolu nokta doğru cevap, 6 halka yanlış cevap", "acilis")}</a>
  <figcaption>Her nokta bir sınav sorusu, halkalar yapay zekânın yanlış yaptıkları. 291 soruda 6 yanlış.</figcaption></figure>
 <section class="in ev-deneyler" data-suz aria-label="Deneyler">
 {suzgec(K, [d["kategori"] for d in D], "Deneylerde ara", "Deneylerde ara")}
  <ol class="ev-deney-liste">{satir}
  </ol>
  {BOS}
 </section>
</main>'''
    v = {"@context": "https://schema.org", "@graph": [
        {"@type": "CollectionPage", "@id": f"{SITE}/experiments", "url": f"{SITE}/experiments", "name": "Yapay Zekâ Deney Atölyesi", "inLanguage": "tr", "publisher": U.STUDYO,
         "mainEntity": {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": d["ad"], "url": f"{SITE}/experiments/{d['slug']}"} for i, d in enumerate(D)]}},
        U.kirinti(("Ana sayfa", "/"), ("Yapay Zekâ Deney Atölyesi", "/experiments"))]}
    U.yaz("/experiments", sayfa("/experiments", "Yapay Zekâ Deney Atölyesi: yapay zekâ deneyleri ve sonuçları | VİTRUDİO", "VİTRUDİO'nun kendi projelerinde yaptığı yapay zekâ deneyleri: amaç, yöntem, sonuç ve sınırlar. Hepsi kaydı duran gerçek ölçümler.",
        govde, "experiments", "/img/evren/paylas-experiments.jpg", "291 noktadan oluşan deney grafiği", veri=v))
    for d in D: deney(d, K)

def deney(d, K):
    y = f"/experiments/{d['slug']}"; b = d.get("baglanti")
    proje = U.baslik_bul(d["proje"])[0]
    kunye = [("Kategori", K[d["kategori"]]), ("Tarih", zaman(d["tarih"])), ("Araçlar", k(", ".join(d["araclar"]))), ("Girdi", k(d["girdi"])), ("Çıktı", k(d["cikti"])), ("Proje", f'<a href="{d["proje"]}">{k(proje)}</a>')]
    par = lambda l: "".join(f"<p>{k(x)}</p>" for x in l)
    govde = f'''<main id="ana" class="ev">
 <div class="in ev-pbas">
  <p class="ev-yol"><a href="/experiments">Yapay Zekâ Deney Atölyesi</a></p>
  <div class="ev-iki ev-uzunbas"><h1>{k(d["ad"])}</h1><p class="ev-ozet">{k(d["ozet"])}</p></div>
 </div>
 {GRAFIK[d["grafik"]]()}
 <div class="in ev-govde">
  <div><dl class="ev-kunye">{"".join(f"<div><dt>{a}</dt><dd>{c}</dd></div>" for a, c in kunye)}</dl>
   {f'<div><a class="pill acik" href="{b["adres"]}" target="_blank" rel="noopener">{k(b["ad"])}<span class="gizli"> (yeni sekmede açılır)</span></a></div>' if b else ""}</div>
  <div class="ev-hikaye"><h2>Amaç</h2>{par(d["amac"])}<h2>Nasıl yaptık</h2>{par(d["yontem"])}<h2>Ne çıktı</h2>{par(d["sonuc"])}<h2>Sınırları</h2><ul class="ev-liste">{"".join(f"<li>{k(x)}</li>" for x in d["sinirlar"])}</ul></div>
 </div>
 {U.ilgili(d["ilgili"])}
</main>'''
    v = {"@context": "https://schema.org", "@graph": [
        {"@type": "Article", "@id": SITE + y, "url": SITE + y, "headline": d["ad"], "description": d["ozet"], "datePublished": d["tarih"], "inLanguage": "tr", "articleSection": K[d["kategori"]], "author": U.STUDYO, "publisher": yayinci(), "image": f"{SITE}/img/evren/paylas-experiments.jpg"},
        U.kirinti(("Ana sayfa", "/"), ("Yapay Zekâ Deney Atölyesi", "/experiments"), (d["ad"], y))]}
    U.yaz(y, sayfa(y, f"{d['ad']} | VİTRUDİO", d["ozet"], govde, "experiments", "/img/evren/paylas-experiments.jpg", "291 noktadan oluşan deney grafiği", veri=v, tur="article"))

# ---------------------------------------------------------------- Toolbox
def araclar():
    V = U.veri("araclar"); K = V["kategoriler"]; A = V["araclar"]
    gruplar = ""
    for i, ad in K.items():
        g = [a for a in A if a["kategori"] == i]
        if not g: continue
        gruplar += f'''
  <section class="ev-grup" data-grup><h2 id="{i}">{k(ad)}<span>{len(g)} araç</span></h2><ul>{"".join(f'<li data-ara="{ara(a["ad"], a["uretici"], a["ozet"], ad, *a["kullanim"])}" data-kategori="{i}"><a href="/toolbox/{a["slug"]}"><small lang="en">{k(a["uretici"])}</small><b>{k(a["ad"])}</b><span>{k(a["ozet"])}</span>{"<em>Projelerimizde kullanıyoruz</em>" if a.get("bizde") else ""}</a></li>' for a in g)}</ul></section>'''
    govde = f'''<main id="ana" class="ev">
 <div class="in ev-giris ev-iki"><h1>Yapay Zekâ Araç Kutusu</h1><p>Hangi iş için hangi araç? {len(A)} aracın ne işe yaradığını, nerede zorlandığını ve nasıl kullanıldığını yazdık. Bilgiler araçların kendi sayfalarından.</p></div>
 <figure class="ev-serit">{U.resim("/img/evren/arac-duvar.webp", 2000, 760, "Ahşap duvarda asılı bir kürek, çerçeveler ve rafta duran çantalar", False)}</figure>
 <div class="in ev-araclar" data-suz>
 {suzgec(K, [a["kategori"] for a in A], "Araçlarda ara", "Araç adı ya da yapmak istediğiniz iş")}{gruplar}
  {BOS}
  <p class="ev-not">Bu sayfada reklam ya da ortaklık bağlantısı yok. Fiyatlar sık değiştiği için yazmıyoruz, güncel bilgi aracın kendi sayfasında.</p>
 </div>
</main>'''
    v = {"@context": "https://schema.org", "@graph": [
        {"@type": "CollectionPage", "@id": f"{SITE}/toolbox", "url": f"{SITE}/toolbox", "name": "Yapay Zekâ Araç Kutusu", "inLanguage": "tr", "publisher": U.STUDYO,
         "mainEntity": {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": a["ad"], "url": f"{SITE}/toolbox/{a['slug']}"} for i, a in enumerate(A)]}},
        U.kirinti(("Ana sayfa", "/"), ("Yapay Zekâ Araç Kutusu", "/toolbox"))]}
    U.yaz("/toolbox", sayfa("/toolbox", "Yapay Zekâ Araç Kutusu: yapay zekâ araçları rehberi | VİTRUDİO", "Yapay zekâ araçları rehberi: asistanlar, görsel, video, kod, otomasyon, ses, tasarım ve araştırma. Güçlü yanları, sınırları ve örnek kullanımlarıyla.",
        govde, "toolbox", "/img/evren/paylas-toolbox.jpg", "Ahşap duvarda asılı eşyalar", sinif="kagit", veri=v, gece=False))
    for a in A: arac(a, K)

def arac(a, K):
    y = f"/toolbox/{a['slug']}"
    li = lambda l: "".join(f"<li>{k(x)}</li>" for x in l)
    bizde = f'<h2>Bizde nasıl kullanılıyor</h2><p>{k(a["bizde"])}</p>' + (f'<p><a href="{a["bizdeYol"]}">{k(U.baslik_bul(a["bizdeYol"])[0])}</a></p>' if U.var(a["bizdeYol"]) else "") if a.get("bizde") else ""
    kunye = [("Kategori", K[a["kategori"]]), ("Yapan", k(a["uretici"])), ("Ücretsiz kullanım", k(a["ucretsiz"])), ("Kaynak sayfaların tarihi", zaman(a["tarih"]))]
    govde = f'''<main id="ana" class="ev">
 <div class="in ev-pbas">
  <p class="ev-yol"><a href="/toolbox">Yapay Zekâ Araç Kutusu</a></p>
  <div class="ev-iki"><h1>{k(a["ad"])}</h1><p class="ev-ozet">{k(a["ozet"])}</p></div>
 </div>
 <div class="in ev-govde ev-cizgili">
  <div><dl class="ev-kunye">{"".join(f"<div><dt>{x}</dt><dd>{c}</dd></div>" for x, c in kunye)}</dl>
   <div><a class="pill" href="{a["adres"]}" target="_blank" rel="noopener">Resmî siteyi aç<span class="gizli">: {k(a["ad"])} (yeni sekmede açılır)</span></a></div></div>
  <div class="ev-hikaye">
   <p class="ilk">{k(a["aciklama"])}</p>
   <h2>Ne için kullanılır</h2><ul class="ev-liste">{li(a["kullanim"])}</ul>
   <div class="ev-yan"><div><h2>Güçlü yanları</h2><ul class="ev-liste">{li(a["guclu"])}</ul></div><div><h2>Sınırları</h2><ul class="ev-liste">{li(a["sinirlar"])}</ul></div></div>
   <h2>Örnek: {k(a["ornek"]["baslik"][0].lower() if a["ornek"]["baslik"][0] not in "Iİ" else "i")}{k(a["ornek"]["baslik"][1:])}</h2>
   <div class="ev-kod"><pre tabindex="0" aria-label="Örnek metin"><code>{k(a["ornek"]["metin"])}</code></pre><button type="button" data-kopya hidden>Kopyala</button></div>
   {bizde}
   <h2 class="kucuk">Kaynaklar</h2><ul class="ev-kaynak">{"".join(f'<li><a href="{u}" target="_blank" rel="noopener">{k(x)}<span class="gizli"> (yeni sekmede açılır)</span></a></li>' for x, u in a["kaynaklar"])}</ul>
  </div>
 </div>
 {U.ilgili(a["ilgili"])}
</main>'''
    v = {"@context": "https://schema.org", "@graph": [
        {"@type": "Article", "@id": SITE + y, "url": SITE + y, "headline": f"{a['ad']} nedir, ne için kullanılır?", "description": a["ozet"], "dateModified": a["tarih"], "inLanguage": "tr", "author": U.STUDYO, "publisher": yayinci(),
         "about": {"@type": "SoftwareApplication", "name": a["ad"], "url": a["adres"], "applicationCategory": K[a["kategori"]]}},
        U.kirinti(("Ana sayfa", "/"), ("Yapay Zekâ Araç Kutusu", "/toolbox"), (a["ad"], y))]}
    U.yaz(y, sayfa(y, f"{a['ad']}: ne işe yarar, sınırları neler? | VİTRUDİO", f"{a['ozet']} Kullanım alanları, güçlü yanları, sınırları ve hazır bir örnek.", govde, "toolbox", "/img/evren/paylas-toolbox.jpg", "Ahşap duvarda asılı eşyalar", sinif="kagit", veri=v, tur="article", gece=False))

# ---------------------------------------------------------------- Dergi
def satirici(s):
    # Yayında olmayan bir bölüme giden bağlantı düz yazıya döner (ör. gizlenen Deneyler)
    return re.sub(r"\[([^\]]+)\]\((/[^)\s]+|https://[^)\s]+)\)", lambda m: m[1] if m[2].startswith("/experiments") and deney_gizli() else f'<a href="{m[2]}">{m[1]}</a>', k(s))

def blok(b):
    t, c = b
    if t == "h": return f"<h2>{satirici(c)}</h2>"
    if t == "p": return f"<p>{satirici(c)}</p>"
    if t == "l": return f'<ul class="ev-liste">{"".join(f"<li>{satirici(x)}</li>" for x in c)}</ul>'
    if t == "a": return f'<p class="ev-one">{satirici(c)}</p>'
    if t == "k": return f'<div class="ev-kod"><pre tabindex="0" aria-label="Kod örneği"><code>{k(c)}</code></pre></div>'
    if t == "g": return YAZI[c]()
    if t == "t":
        n = len(c["baslik"])
        return (f'<div class="ev-tasma"><table class="ev-cetvel s{n}"><thead><tr>{"".join(f"<th scope=\"col\">{k(x)}</th>" for x in c["baslik"])}</tr></thead><tbody>'
                + "".join(f'<tr><th scope="row">{k(r[0])}</th>{"".join(f"<td data-b=\"{k(h)}\">{k(x)}</td>" for h, x in zip(c["baslik"][1:], r[1:]))}</tr>' for r in c["satir"]) + "</tbody></table></div>"
                + (f'<p class="ev-not">{k(c["not"])}</p>' if c.get("not") else ""))
    raise ValueError(t)

def sure(y):
    s = " ".join(x if isinstance(x, str) else " ".join(x) if isinstance(x, list) else "" for _, x in y["govde"])
    return max(2, round(len(s.split()) / 190))

def dergi():
    V = U.veri("dergi"); K = V["kategoriler"]; Y = V["yazilar"]
    def kunye(y): return f'<p class="ust">{K[y["kategori"]]}, {sure(y)} dakikalık okuma</p>'
    def kart(y, i):
        a = f'data-ara="{ara(y["ad"], y["ozet"], K[y["kategori"]])}" data-kategori="{y["kategori"]}"'
        g = U.resim(f'/img/evren/{y["gorsel"]}.webp', 1500, 1000, "", i > 0, boy="(max-width:560px) 62vw, (max-width:820px) 95vw, 650px" if i == 0 else "(max-width:560px) 62vw, 330px")
        return f'<li class="{"bas" if i == 0 else ""}" {a}><a href="/journal/{y["slug"]}"><figure>{g}</figure><div>{kunye(y)}<h2>{k(y["ad"])}</h2><p>{k(y["ozet"])}</p></div></a></li>'
    govde = f'''<main id="ana" class="ev">
 <div class="in ev-giris ev-iki"><h1>VİTRUDİO Dergi</h1><p>Teknoloji, tasarım ve yapay zekâ üstüne yazılar. Her iddianın kaynağı ve ne zaman okunduğu yazının altında.</p></div>
 <div class="in ev-dergi" data-suz>
 {suzgec(K, [y["kategori"] for y in Y], "Yazılarda ara", "Konu, araç ya da soru yazın")}
  <ul class="ev-yazilar">{"".join(kart(y, i) for i, y in enumerate(Y))}</ul>
  {BOS}
 </div>
</main>'''
    v = {"@context": "https://schema.org", "@graph": [
        {"@type": "Blog", "@id": f"{SITE}/journal", "url": f"{SITE}/journal", "name": "VİTRUDİO Dergi", "inLanguage": "tr", "publisher": U.STUDYO,
         "blogPost": [{"@type": "BlogPosting", "headline": y["ad"], "url": f"{SITE}/journal/{y['slug']}", "datePublished": y["tarih"]} for y in Y]},
        U.kirinti(("Ana sayfa", "/"), ("VİTRUDİO Dergi", "/journal"))]}
    U.yaz("/journal", sayfa("/journal", "VİTRUDİO Dergi: teknoloji, tasarım ve yapay zekâ yazıları", "Sektör haberleri, teknoloji incelemeleri, rehberler ve yapay zekâ iş akışları. Kaynaklı, kısa ve uygulanabilir yazılar.",
        govde, "journal", f"/img/evren/{Y[0]['gorsel']}-paylas.jpg", Y[0]["gorselAlt"], sinif="kagit", veri=v, gece=False))
    for y in Y: yazi(y, K)

def yazi(y, K):
    yol = f"/journal/{y['slug']}"
    kay = "".join("<li>" + (f'<a href="{c["adres"]}" target="_blank" rel="noopener">{k(c["ad"])}<span class="gizli"> (yeni sekmede açılır)</span></a>, {tarih(c["bakildi"])} tarihinde okundu' if c.get("adres") else k(c["ad"])) + "</li>" for c in y["kaynaklar"])
    govde = f'''<main id="ana" class="ev">
 <article>
 <header class="in ev-ybas">
  <p class="ev-yol"><a href="/journal">VİTRUDİO Dergi</a></p>
  <h1>{k(y["ad"])}</h1>
  <p class="ev-ozet">{k(y["ozet"])}</p>
  <p class="ust">{K[y["kategori"]]}, {zaman(y["tarih"])}, {sure(y)} dakikalık okuma. Yazan: VİTRUDİO</p>
 </header>
 <figure class="ev-yfoto">{U.resim(f"/img/evren/{y['gorsel']}.webp", 1500, 1000, y["gorselAlt"], False)}</figure>
 <div class="in ev-metin">{"".join(blok(b) for b in y["govde"])}
  <footer><h2 class="kucuk">Kaynaklar</h2><ul class="ev-kaynak">{kay}</ul>
  <p class="ev-not">Bu yazı yapay zekâ desteğiyle hazırlandı. Bilgiler yukarıdaki kaynaklarla karşılaştırıldı. Hata görürseniz <a href="/contact">bize yazın</a>, düzeltelim.</p></footer>
 </div>
 </article>
 {U.ilgili(y["ilgili"])}
</main>'''
    v = {"@context": "https://schema.org", "@graph": [
        {"@type": "BlogPosting", "@id": SITE + yol, "url": SITE + yol, "mainEntityOfPage": SITE + yol, "headline": y["ad"], "description": y["ozet"], "datePublished": y["tarih"], "dateModified": y.get("guncel", y["tarih"]), "inLanguage": "tr", "articleSection": K[y["kategori"]],
         "image": f"{SITE}/img/evren/{y['gorsel']}-paylas.jpg", "author": U.STUDYO, "publisher": yayinci(), "citation": [c["adres"] for c in y["kaynaklar"] if c.get("adres")]},
        U.kirinti(("Ana sayfa", "/"), ("VİTRUDİO Dergi", "/journal"), (y["ad"], yol))]}
    U.yaz(yol, sayfa(yol, f"{y['ad']} | VİTRUDİO Dergi", y["ozet"], govde, "journal", f"/img/evren/{y['gorsel']}-paylas.jpg", y["gorselAlt"], sinif="kagit", veri=v, tur="article", gece=False))

def uret():
    if deney_gizli():
        import glob, os
        from kabuk import AKOK
        for f in [os.path.join(AKOK, "experiments.html")] + glob.glob(os.path.join(AKOK, "experiments", "*.html")):
            if os.path.exists(f): os.remove(f)
    else: deneyler()
    import dergi as D  # kâğıt dergi; eski liste düzeni yukarıdaki dergi() ve yazi() içinde durur
    import dolap as L  # çekmeceli araç dolabı; eski liste düzeni yukarıdaki araclar() ve arac() içinde durur
    L.dolaplar(); D.dergi()
