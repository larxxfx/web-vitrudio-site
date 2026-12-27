// VİTRUDİO Dergi: sayfadaki düz yazıyı kâğıt sayfalara dizer ve çevirir. Kütüphane yok.
// Akış: yazılar toplanır (öteki yazılar kendi adreslerinden okunur) -> sayfalara bölünür -> iki sayfa yan yana (geniş ekran) ya da tek sayfa (telefon).
// "?duz" ile ya da bir şey ters giderse sayfa olduğu gibi, düz yazı olarak kalır.
(function () {
  "use strict";
  var KOK = "/larxxfx/web-vitrudio-site/claude/dergi-deneme/d17", UZ = ".html"; // yalnız deneme kopyasında dolar (kaynak/evren/deneme.py): sitenin alt klasörde durduğu hâl
  function adresi(y) { return KOK + y + UZ; }
  function yol(p) { if (KOK && p.indexOf(KOK) === 0) p = p.slice(KOK.length); return p.replace(/\.html$/, ""); }
  var kok = document.querySelector("[data-dergi]"), H = document.documentElement;
  if (!kok || !window.CSS || !CSS.supports("container-type", "size") || !window.fetch) return;
  var soru = new URLSearchParams(location.search);
  if (soru.has("duz")) return;
  var az = matchMedia("(prefers-reduced-motion: reduce)");
  var benim = kok.getAttribute("data-yazi") || "";
  var katlar = (kok.getAttribute("data-katlar") || "").split("|").map(function (x) { var i = x.indexOf(":"); return { id: x.slice(0, i), ad: x.slice(i + 1) }; });

  function el(ad, sinif, ic) { var e = document.createElement(ad); if (sinif) e.className = sinif; if (ic != null) e.innerHTML = ic; return e; }
  function kacis(s) { return s.replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
  function sade(s) { return s.toLocaleLowerCase("tr").replace(/[çğıöşüâîû]/g, function (c) { return { "ç": "c", "ğ": "g", "ı": "i", "ö": "o", "ş": "s", "ü": "u", "â": "a", "î": "i", "û": "u" }[c]; }); }

  // ---------------------------------------------------------------- Heceleme: Türkçede kural düz, sözlük gerekmez
  var UN = /[aeıioöuüâîûAEIİOÖUÜÂÎÛ]/;
  function hecele(s) {
    return s.replace(/[A-Za-zÇĞİÖŞÜçğıöşüâîû]{8,}/g, function (w) {
      var kes = [];
      for (var i = 1; i < w.length; i++) if (UN.test(w[i])) {
        var j = UN.test(w[i - 1]) ? i : i - 1;
        if (j > 2 && w.length - j > 2 && UN.test(w.slice(0, j))) kes.push(j);
      }
      var c = "", o = 0;
      kes.forEach(function (j) { c += w.slice(o, j) + "\u00AD"; o = j; });
      return c + w.slice(o);
    });
  }
  function heceler(e) {
    var g = document.createTreeWalker(e, NodeFilter.SHOW_TEXT), n;
    while ((n = g.nextNode())) if (!n.parentNode.closest("h2,h3,code,.gizli")) n.data = hecele(n.data);
  }

  // ---------------------------------------------------------------- Yazıları topla
  function ayikla(belge) {
    var m = belge.querySelector("[data-dergi]"); if (!m) return null;
    return { yazi: m.querySelector(".dg-yazi"), kapak: m.querySelector(".dg-kapak"), liste: [].slice.call(m.querySelectorAll(".dg-liste > li")) };
  }
  function getir(y) {
    return fetch(adresi(y), { credentials: "same-origin" }).then(function (c) { if (!c.ok) throw new Error(y); return c.text(); })
      .then(function (t) { return ayikla(new DOMParser().parseFromString(t, "text/html")); });
  }
  var burasi = ayikla(document), kapakEl, sira, yazilar = {};
  var ana = benim ? getir("/journal") : Promise.resolve(burasi);
  ana.then(function (a) {
    kapakEl = a.kapak; sira = a.liste.map(function (l) { return l.getAttribute("data-slug"); });
    return Promise.all(sira.map(function (s) { return s === benim ? burasi : getir("/journal/" + s); }));
  }).then(function (l) {
    l.forEach(function (x, i) {
      var y = x.yazi;
      yazilar[sira[i]] = { slug: sira[i], el: y, ad: y.getAttribute("data-ad"), kat: y.getAttribute("data-kat"), katad: y.getAttribute("data-katad"), metin: "" };
    });
    return document.fonts && document.fonts.ready;
  }).then(kur).catch(function (h) { if (window.console) console.warn("Dergi açılamadı, düz sayfa gösteriliyor.", h); H.classList.remove("dg-acik"); });

  // ---------------------------------------------------------------- Sahne
  var sahne, alan, kitap, canli, sayfalar = [], cift = false, w = 0, h = 0, s = 0, N = 9, sonS = 0;
  var golge, desteSol, desteSag, kenarSol, kenarSag, sayac, geriD, ileriD;

  function kur() {
    sahne = el("div", "dg-sahne"); sahne.tabIndex = -1;
    sahne.setAttribute("role", "region"); sahne.setAttribute("aria-label", "VİTRUDİO Dergi, sayfa sayfa okunan dergi");
    alan = el("div", "dg-alan"); kitap = el("div", "dg-kitap"); alan.appendChild(kitap); sahne.appendChild(alan);
    canli = el("p", "gizli"); canli.setAttribute("aria-live", "polite"); sahne.appendChild(canli);
    cubukKur(); kok.appendChild(sahne);
    H.classList.add("dg-acik");
    diz(); 
    var hedef = benim ? yer(benim) : 0;
    s = hedef; goster(); olaylar();
    if (soru.get("ara") || soru.get("kategori")) { araAc(soru.get("ara") || "", soru.get("kategori") || ""); }
  }

  function olc() {
    var W = sahne.clientWidth, Y = sahne.clientHeight, cub = parseFloat(getComputedStyle(sahne).getPropertyValue("--cubuk")) || 52;
    var hh = Math.min(Y - cub - 12, (W - 44) / 1.6);
    cift = W >= 900 && W / Y > 1.15 && hh >= 540;
    N = cift ? 9 : 7;
    if (cift) { w = Math.floor(hh * .8 / N) * N; h = Math.round(w * 1.25); }
    else { w = W; h = Math.round(Y - cub); }
    sahne.classList.toggle("cift", cift); sahne.classList.toggle("tek", !cift);
    var asili = cift || w >= 700 && h >= 600; sahne.classList.toggle('basik', !cift && h < 460); sahne.classList.toggle("asili", asili);
    sahne.style.setProperty("--sw", w + "px"); sahne.style.setProperty("--sh", h + "px");
    sahne.style.setProperty("--y", cift ? Math.max(15.5, w * .0305).toFixed(2) + "px" : asili ? "1.42rem" : "1.2rem");
  }

  // ---------------------------------------------------------------- Dizgi
  function yeniSayfa(tur, slug) {
    var e = el("section", "dg-s"); e.hidden = false; kitap.appendChild(e);
    var p = { el: e, tur: tur, slug: slug || "" }; return p;
  }
  function taraf(p, sag) { if (cift) { p.el.classList.add(sag ? "sag" : "sol"); } }

  function kelimeler(p) {
    var g = document.createTreeWalker(p, NodeFilter.SHOW_TEXT), n, r = [];
    while ((n = g.nextNode())) { var m, x = /\s+/g; while ((m = x.exec(n.data))) if (m.index > 0) r.push([n, m.index]); }
    return r;
  }
  function parca(p, yerler, k, bastan) {
    var a = document.createRange(), c = p.cloneNode(false);
    if (bastan) { a.setStart(p, 0); a.setEnd(yerler[k][0], yerler[k][1]); }
    else { a.setStart(yerler[k][0], yerler[k][1]); a.setEnd(p, p.childNodes.length); }
    c.appendChild(a.cloneContents());
    if (!bastan) { c.classList.remove("ilk"); c.classList.add("devam"); var t = document.createTreeWalker(c, NodeFilter.SHOW_TEXT).nextNode(); if (t) t.data = t.data.replace(/^\s+/, ""); }
    return c;
  }
  function akit(bloklar, slug, sagMi) {
    var sonuc = [], kutu;
    function ac() {
      var p = yeniSayfa("yazi", slug); taraf(p, sagMi(sonuc.length));
      kutu = el("div", "dg-kutu"); var ys = el("div", "dg-ys"); ys.appendChild(kutu); p.el.appendChild(ys); sonuc.push(p);
    }
    function tasti() { return kutu.scrollHeight > kutu.clientHeight + 1; }
    function baslikTasi() { var b = kutu.lastElementChild; return b && b.tagName === "H2" && kutu.children.length > 1 ? kutu.removeChild(b) : null; }
    ac();
    bloklar.forEach(function (b) {
      kutu.appendChild(b); if (!tasti()) return;
      kutu.removeChild(b);
      if (b.tagName === "P") {
        while (b) {
          var y = kelimeler(b), a = 0, z = y.length - 1, en = -1, satir = parseFloat(getComputedStyle(kutu).lineHeight);
          while (a <= z) {
            var o = (a + z) >> 1, d = parca(b, y, o, true); kutu.appendChild(d);
            if (tasti()) z = o - 1; else { en = o; a = o + 1; }
            kutu.removeChild(d);
          }
          var taze = !kutu.children.length || kutu.children.length === 1 && kutu.firstElementChild.tagName === "H2"; // boş sayfada ne sığıyorsa konur, yoksa döngü bitmez
          var ilk = en >= 0 ? parca(b, y, en, true) : null, kalan = en >= 0 ? parca(b, y, en, false) : null;
          if (ilk) { kutu.appendChild(ilk); if (!taze && (ilk.offsetHeight < satir * 1.6 || kalan.textContent.length < 40)) { kutu.removeChild(ilk); ilk = null; } }
          var bas = ilk ? null : baslikTasi();
          ac(); if (bas) kutu.appendChild(bas);
          if (ilk) b = kalan;
          kutu.appendChild(b); if (!tasti()) break; kutu.removeChild(b);
          if (!ilk && (en < 0 || taze)) { kutu.appendChild(b); break; }
        }
      } else if (b.tagName === "UL") {
        var li = [].slice.call(b.children), u = b.cloneNode(false); kutu.appendChild(u);
        li.forEach(function (x) {
          u.appendChild(x); if (!tasti()) return;
          u.removeChild(x); var bos = !u.children.length; if (bos) kutu.removeChild(u);
          var bas = bos ? baslikTasi() : null; ac(); if (bas) kutu.appendChild(bas);
          u = b.cloneNode(false); kutu.appendChild(u); u.appendChild(x);
        });
      } else { var bs = baslikTasi(); ac(); if (bs) kutu.appendChild(bs); kutu.appendChild(b); }
    });
    // Son sayfada yalnız künye notu kaldıysa bir öncekine sıkıştırılır
    var sl = sonuc[sonuc.length - 1], se = sl.el.querySelector(".dg-kutu");
    if (sonuc.length > 1 && se.children.length === 1 && se.firstElementChild.classList.contains("dg-dip")) {
      var n0 = se.firstElementChild; kutu = sonuc[sonuc.length - 2].el.querySelector(".dg-kutu"); kutu.appendChild(n0);
      [1, .97, .94, .91].some(function (o) { kutu.style.fontSize = o < 1 ? "calc(var(--y)*" + o + ")" : ""; return !tasti(); });
      if (tasti()) { kutu.style.fontSize = ""; se.appendChild(n0); } else { sl.el.remove(); sonuc.pop(); }
    }
    // Sayfanın sonunda tek kalan ara başlık sonrakine geçer
    sonuc.forEach(function (p, i) { var k = p.el.querySelector(".dg-kutu"), b = k.lastElementChild; if (b && b.tagName === "H2" && sonuc[i + 1]) { k.removeChild(b); sonuc[i + 1].el.querySelector(".dg-kutu").prepend(b); } });
    return sonuc;
  }

  function hazir(img) { img.querySelectorAll("img").forEach(function (i) { i.loading = "eager"; i.removeAttribute("fetchpriority"); }); return img; }
  function kopya(e) { var c = e.cloneNode(true); c.removeAttribute("id"); c.querySelectorAll("[id]").forEach(function (x) { x.removeAttribute("id"); }); return c; }
  function h1h2(e) { e.querySelectorAll("h1").forEach(function (x) { var y = el("h2", x.className, x.innerHTML); x.replaceWith(y); }); return e; }

  function yaziDiz(y) {
    var c = kopya(y.el), l = [], ac = h1h2(c.querySelector(".dg-acilis"));
    var a = yeniSayfa("acilis", y.slug); taraf(a, false); a.el.appendChild(ac); l.push(a);
    if (cift) { var b = yeniSayfa("acilis", y.slug); taraf(b, true); var k2 = ac.cloneNode(true); if (/a-kagit|a-hiz|a-gece|a-etiket|a-salon/.test(ac.className)) { ac.querySelector(".dg-baslik").setAttribute("aria-hidden", "true"); ac.querySelectorAll("h2").forEach(function (x) { x.replaceWith(el("p", "h2", x.innerHTML)); }); } else k2.querySelector(".dg-baslik").setAttribute("aria-hidden", "true"); k2.querySelectorAll("img").forEach(function (i) { i.alt = ""; }); b.el.appendChild(k2); l.push(b); }
    var metin = [], tam = [], yedek = null;
    [].slice.call(c.querySelector(".dg-metin").children).forEach(function (x) { if (x.hasAttribute("data-yedek")) yedek = x; else if (x.hasAttribute("data-tam")) tam.push(x); else metin.push(x); });
    [].slice.call(c.querySelector(".dg-son").children).forEach(function (x) { metin.push(x); });
    metin.forEach(heceler);
    var ilkP = metin.filter(function (x) { return x.tagName === "P"; })[0]; if (ilkP) ilkP.classList.add("ilk");
    // Önce metin akar, sonra tam sayfalar arasına girer: sol yazı, sağ görsel.
    var ys = akit(metin, y.slug, function () { return false; });
    var oz = tam.map(function (t) { var p = yeniSayfa("tam", y.slug); p.el.appendChild(t); return p; });
    var ic = [], i = 0, j = 0;
    while (i < ys.length || j < oz.length) { if (i < ys.length) ic.push(ys[i++]); if (j < oz.length) ic.push(oz[j++]); }
    if (cift && ic.length % 2 && yedek) { var q = yeniSayfa("tam", y.slug); q.el.appendChild(yedek); ic.length > 2 ? ic.splice(ic.length - 1, 0, q) : ic.push(q); }
    if (cift && ic.length % 2) ic.push(yeniSayfa("bos", y.slug));
    if (cift) ic.forEach(function (p, n) { p.el.classList.remove("sol", "sag"); p.el.classList.add(n % 2 ? "sag" : "sol"); });
    return l.concat(ic);
  }

  function diz() {
    olc(); kitap.textContent = ""; sayfalar = [];
    golge = el("div", "dg-golge"); desteSol = el("div", "dg-deste sol"); desteSag = el("div", "dg-deste sag"); kitap.append(golge, desteSol, desteSag);
    var k = yeniSayfa("kapak"); if (cift) k.el.classList.add("sag", "kapali"); k.el.appendChild(kopya(kapakEl)); sayfalar.push(k);
    var ic1 = yeniSayfa("icindekiler"); taraf(ic1, false); sayfalar.push(ic1);
    var ic2 = null; if (cift) { ic2 = yeniSayfa("icindekiler"); taraf(ic2, true); sayfalar.push(ic2); }
    sira.forEach(function (x) {
      var l = yaziDiz(yazilar[x]); yazilar[x].ilk = sayfalar.length; sayfalar = sayfalar.concat(l);
      yazilar[x].metin = l.map(function (p) { return p.el.textContent; }).join(" ");
    });
    var son = yeniSayfa("arka"); if (cift) son.el.classList.add("sol");
    son.el.appendChild(el("div", "dg-arka", '<h2>VİTRUDİO<br>Dergi</h2><ul><li><button type="button" data-git="0">Kapağa dön</button></li><li><a href="/">Academy ana sayfası</a></li><li><a href="/toolbox">Yapay zekâ araçları</a></li><li><a href="https://vitrudio.com/contact">Projenizi başlatın</a></li></ul>'));
    sayfalar.push(son);
    // İçindekiler sayfa numaralarıyla
    ic1.el.appendChild(el("div", "dg-icler", "<h2>İçindekiler</h2><ol>" + sira.map(function (x) { var y = yazilar[x]; return '<li><a href="' + adresi("/journal/" + x) + '"><i>' + (y.ilk + 1) + "</i><b>" + kacis(y.ad) + "</b><span>" + kacis(y.katad) + "</span></a></li>"; }).join("") + "</ol>"));
    if (ic2) {
      var v = el("div", "dg-vitrin");
      ["bordo-ustunde-okunur-yazi", "yapay-zeka-icerigini-etiketlemek", "tanitim-sitesinde-guvenlik"].concat(sira).filter(function (x, i, d) { return yazilar[x] && d.indexOf(x) === i; }).slice(0, 3).forEach(function (x) {
        var y = yazilar[x], im = y.el.querySelector(".dg-acilis img").cloneNode(true); im.alt = ""; im.loading = "lazy"; im.sizes = "50vw";
        var a = el("a"); a.href = adresi("/journal/" + x); a.append(im, el("i", "", String(y.ilk + 1)), el("b", "", kacis(y.ad))); v.appendChild(a);
      });
      ic2.el.appendChild(v);
    }
    sayfalar.forEach(function (p, i) {
      p.no = i + 1; p.el.hidden = true; p.el.setAttribute("aria-label", "Sayfa " + p.no);
      if (p.tur === "yazi" || p.tur === "icindekiler" && p.el.querySelector(".dg-icler")) p.el.appendChild(el("p", "dg-no", "<b>" + p.no + "</b><span>" + (p.slug ? kacis(yazilar[p.slug].ad) : "VİTRUDİO Dergi, " + kacis(kok.getAttribute("data-sayi"))) + "</span>"));
    });
    kenarSol = el("button", "dg-kenar sol"); kenarSag = el("button", "dg-kenar sag");
    kenarSol.type = kenarSag.type = "button"; kenarSol.tabIndex = kenarSag.tabIndex = -1; kenarSol.setAttribute("aria-hidden", "true"); kenarSag.setAttribute("aria-hidden", "true");
    kitap.append(kenarSol, kenarSag);
    sonS = cift ? sayfalar.length / 2 : sayfalar.length - 1;
  }

  // Bir "açıklık": geniş ekranda sol ve sağ sayfa, telefonda tek sayfa
  function ac(i) { return cift ? [sayfalar[2 * i - 1] || null, sayfalar[2 * i] || null] : [null, sayfalar[i] || null]; }
  function yer(slug) { var y = yazilar[slug]; return y ? (cift ? Math.ceil(y.ilk / 2) : y.ilk) : 0; }
  function sayfaYeri(p) { return cift ? Math.ceil(p / 2) : p; }

  function kay(i) { return !cift ? 0 : i <= 0 ? -w / 2 : i >= sonS ? w / 2 : 0; }
  function olcek(i) { return cift && (i <= 0 || i >= sonS) ? kapaliOlcek : 1; }
  var kapaliOlcek = .9, kapaliY = 0;
  function yerles(i0, i1, t) {
    if (!cift) { kitap.style.transform = ""; return; }
    var a = 1 - t, y = (olcek(i0) < 1 ? kapaliY * a : 0) + (olcek(i1) < 1 ? kapaliY * t : 0);
    kitap.style.transform = "translate3d(" + (kay(i0) * a + kay(i1) * t).toFixed(2) + "px," + y.toFixed(2) + "px,0) scale(" + (olcek(i0) * a + olcek(i1) * t).toFixed(4) + ")";
  }
  function desteler(i) {
    var o = sonS ? i / sonS : 0;
    desteSol.style.setProperty("--k", Math.round(2 + 7 * o) + "px"); desteSag.style.setProperty("--k", Math.round(2 + 7 * (1 - o)) + "px");
    desteSol.hidden = i <= 0; desteSag.hidden = i >= sonS;
    golge.className = "dg-golge" + (i <= 0 ? " yari-sag" : i >= sonS ? " yari-sol" : "");
  }
  function goster() {
    var g = ac(s); sayfalar.forEach(function (p) { p.el.hidden = g.indexOf(p) < 0; });
    var bar = document.querySelector(".bar"), bh = bar ? bar.offsetHeight : 60;
    var Y = alan.clientHeight, bos = Y - bh - 26; kapaliOlcek = Math.min(.96, bos / h); kapaliY = (bh + 8) / 2;
    yerles(s, s, 0); desteler(s);
    kenarSol.hidden = s <= 0; kenarSag.hidden = s >= sonS; geriD.disabled = s <= 0; ileriD.disabled = s >= sonS;
    var p = g.filter(Boolean), no = p.map(function (x) { return x.no; });
    sayac.textContent = no.join("–") + " / " + sayfalar.length;
    var y = p[p.length - 1], slug = (p[0] && p[0].slug) || y.slug;
    H.classList.toggle("dg-okur", !(cift && s <= 0));
    if (duzA) duzA.href = adresi(slug ? "/journal/" + slug : "/journal") + "?duz";
    onyukle(s + 1); onyukle(s - 1);
    return { slug: slug, no: no };
  }
  function onyukle(i) { if (i < 0 || i > sonS) return; ac(i).forEach(function (p) { if (p) hazir(p.el).querySelectorAll("img").forEach(function (m) { if (m.decode) m.decode().catch(function () {}); }); }); }
  var ilkBaslik = document.title;
  function adres(slug, ekle) {
    var y = slug ? "/journal/" + slug : "/journal";
    document.title = slug ? yazilar[slug].ad + " | VİTRUDİO Dergi" : (benim ? "VİTRUDİO Dergi" : ilkBaslik);
    if (yol(location.pathname) !== y || location.search) history[ekle ? "pushState" : "replaceState"]({ s: s, cift: cift }, "", adresi(y));
  }

  // ---------------------------------------------------------------- Yaprak çevirme
  var yap = null, kare = 0;
  function egri(t) { return t * t * (3 - 2 * t); }
  function yuzKur(p, i, sw, arka) {
    var y = el("div", "dg-yuz" + (arka ? " arka" : ""));
    if (p) { var c = p.el.cloneNode(true); c.hidden = false; c.style.left = (arka ? -(w - (i + 1) * sw) : -i * sw) + "px"; y.appendChild(c); }
    var g = el("i"), v = el("u"); y.append(g, v); y.golge = g; y.isik = v; return y;
  }
  function yaprakKur(i0, i1) { // küçük numaradan büyüğe çevrilen yaprak; ters yönde t 1'den 0'a gider
    var a = Math.min(i0, i1), b = Math.max(i0, i1), on = ac(a)[1], arka = cift ? ac(b)[0] : null, sw = w / N;
    var y = { a: a, b: b, kok: el("div", "dg-yaprak"), serit: [], on: on, arka: arka, t: i1 > i0 ? 0 : 1 };
    y.kok.setAttribute("aria-hidden", "true"); y.kok.inert = true; y.kok.style.width = w + "px";
    var ust = y.kok;
    for (var i = 0; i < N; i++) {
      var r = el("div", "dg-serit"); r.style.width = sw + (i < N - 1 ? .7 : 0) + "px"; r.style.left = i ? sw + "px" : "0";
      var f = yuzKur(on, i, sw, false), k = yuzKur(arka, i, sw, true);
      r.append(f, k); ust.appendChild(r); ust = r; y.serit.push({ el: r, f: f, k: k });
    }
    y.dSag = el("div", "dg-dusen sag"); y.dSol = cift ? el("div", "dg-dusen sol") : null;
    // altta görünenler: solda eski sol sayfa, sağda yeni sağ sayfa
    var alt = [ac(a)[0], ac(b)[1]].filter(Boolean);
    sayfalar.forEach(function (p) { p.el.hidden = alt.indexOf(p) < 0; });
    kitap.append(y.dSag); if (y.dSol) kitap.append(y.dSol); kitap.append(y.kok);
    return y;
  }
  function yaprakCiz(y, t) {
    y.t = t; var e = t, sn = Math.sin(Math.PI * e);
    var kokA = -180 * Math.pow(e, 1.55), ucA = -180 * (1 - Math.pow(1 - e, 1.55)), adim = (ucA - kokA) / (N - 1), top = 0;
    for (var i = 0; i < N; i++) {
      var d = i ? adim : kokA; top += d; var c = y.serit[i], r = top * Math.PI / 180, cs = Math.cos(r);
      c.el.style.transform = "rotateY(" + d.toFixed(3) + "deg)";
      c.f.golge.style.opacity = (.62 * Math.pow(1 - Math.max(0, cs), 1.4)).toFixed(3);
      c.f.isik.style.opacity = (.16 * sn * Math.max(0, Math.sin(-r) - .2) * (cs > 0 ? 1 : 0)).toFixed(3);
      c.k.golge.style.opacity = (.55 * Math.pow(1 - Math.max(0, -cs), 1.3)).toFixed(3);
      c.k.isik.style.opacity = "0";
    }
    y.dSag.style.opacity = (e < .5 ? .75 * Math.min(1, e * 5) : .75 * Math.max(0, 1 - (e - .5) * 2.4)).toFixed(3);
    if (y.dSol) y.dSol.style.opacity = (e > .5 ? .6 * Math.min(1, (1 - e) * 4) : 0).toFixed(3);
    yerles(y.a, y.b, egri(e)); 
  }
  function yaprakBitir(y, hedef, ekle, sessiz) {
    cancelAnimationFrame(kare); kare = 0; yap = null;
    y.kok.remove(); y.dSag.remove(); if (y.dSol) y.dSol.remove();
    s = hedef; var b = goster();
    if (!sessiz) { adres(b.slug, ekle); duyur(b); }
  }
  function duyur(b) { canli.textContent = "Sayfa " + b.no.join(" ve ") + (b.slug ? ", " + yazilar[b.slug].ad : ""); }
  function oynat(y, hedefT, sure, bitince) {
    var t0 = y.t, z0 = performance.now(), fark = Math.abs(hedefT - t0); sure = Math.max(180, sure * Math.sqrt(fark));
    cancelAnimationFrame(kare);
    (function don(z) {
      var k = Math.min(1, Math.max(0, (z - z0) / sure)), e = fark > .98 ? (k < .5 ? 2 * k * k : 1 - Math.pow(-2 * k + 2, 2) / 2) * .6 + egri(k) * .4 : 1 - Math.pow(1 - k, 2.4);
      yaprakCiz(y, t0 + (hedefT - t0) * e);
      if (k < 1) kare = requestAnimationFrame(don); else bitince();
    })(z0);
  }
  function git(i, ekle) {
    i = Math.max(0, Math.min(sonS, i));
    if (yap) { var y0 = yap; yaprakBitir(y0, y0.hedef, false, true); }
    if (i === s) return;
    var odak = kitap.contains(document.activeElement);
    menuKapat();
    if (az.matches || document.hidden) { s = i; var b = goster(); adres(b.slug, ekle); duyur(b); if (odak) sahne.focus({ preventScroll: true }); return; }
    onyukle(i);
    var y = yap = yaprakKur(s, i); y.hedef = i; desteler(i > 0 && i < sonS ? i : s > 0 && s < sonS ? s : i);
    if (y.a <= 0 && cift) { desteSol.hidden = true; golge.className = "dg-golge yari-sag"; }
    H.classList.toggle("dg-okur", !(cift && i <= 0));
    oynat(y, i > s ? 1 : 0, cift ? 1050 : 720, function () { yaprakBitir(y, i, ekle); if (odak) sahne.focus({ preventScroll: true }); });
  }

  // ---------------------------------------------------------------- Parmak, fare, tekerlek, klavye
  function olaylar() {
    var b = null;
    sahne.addEventListener("pointerdown", function (e) {
      if (e.button || b || e.target.closest(".dg-cubuk,dialog,input,pre")) return;
      if (e.pointerType === "mouse" && !e.target.closest(".dg-kenar,.dg-kapak")) return;
      b = { x: e.clientX, y: e.clientY, id: e.pointerId, z: performance.now(), yon: 0, hedef: e.target };
    });
    addEventListener("pointermove", function (e) {
      if (!b || e.pointerId !== b.id) return;
      var dx = e.clientX - b.x, dy = e.clientY - b.y;
      if (!b.yon) {
        if (Math.abs(dy) > 12 && Math.abs(dy) > Math.abs(dx)) { b = null; return; }
        if (Math.abs(dx) < 10) return;
        b.yon = dx < 0 ? 1 : -1; var h2 = s + b.yon;
        if (h2 < 0 || h2 > sonS || az.matches) { b.bos = true; return; }
        if (yap) yaprakBitir(yap, yap.hedef, false, true);
        h2 = s + b.yon; if (h2 < 0 || h2 > sonS) { b.bos = true; return; }
        menuKapat(); b.y0 = yap = yaprakKur(s, h2); yap.hedef = s; b.git = h2;
        if (yap.a <= 0 && cift) { desteSol.hidden = true; golge.className = "dg-golge yari-sag"; }
      }
      if (b.y0) { var g = w * (cift ? 1.7 : 1), t = Math.min(1, Math.max(0, (Math.abs(dx) - 10) / g * (b.yon * dx < 0 ? 1 : 0))); yaprakCiz(b.y0, b.yon > 0 ? t : 1 - t); b.t = t; }
    });
    function birak(e) {
      if (!b || e.pointerId !== b.id) return;
      var x = b, dx = e.clientX - x.x, hiz = Math.abs(dx) / Math.max(1, performance.now() - x.z); b = null;
      if (x.y0) {
        var gec = e.type !== "pointercancel" && (x.t > .34 || (hiz > .35 && x.t > .03)), y = x.y0; y.hedef = gec ? x.git : s;
        oynat(y, (gec ? x.git : s) > (gec ? s : x.git) ? 1 : 0, cift ? 850 : 520, function () { yaprakBitir(y, y.hedef, false, !gec); });
        tikYut = performance.now(); return;
      }
      if (x.bos && az.matches && Math.abs(dx) > 40) { git(s + x.yon); tikYut = performance.now(); }
    }
    var tikYut = 0;
    addEventListener("pointerup", birak); addEventListener("pointercancel", birak);
    sahne.addEventListener("click", function (e) {
      if (performance.now() - tikYut < 350) { e.preventDefault(); e.stopPropagation(); return; }
      var a = e.target.closest("a[href]"), g = e.target.closest("[data-git]");
      if (g) { git(+g.getAttribute("data-git"), true); return; }
      if (a && !e.metaKey && !e.ctrlKey && !e.shiftKey) {
        var m = a.origin === location.origin && !a.search && yol(a.pathname).match(/^\/journal(?:\/([\w-]+))?$/);
        if (m && (!m[1] || yazilar[m[1]])) { e.preventDefault(); git(m[1] ? yer(m[1]) : 0, true); }
        return;
      }
      if (a) return;
      if (e.target.closest(".dg-kenar.sag") || e.target.closest(".dg-kapak")) git(s + 1); else if (e.target.closest(".dg-kenar.sol")) git(s - 1);
    }, true);
    // köşe: imleç kenara gelince yaprak hafifçe kalkar
    if (matchMedia("(hover:hover)").matches) sahne.addEventListener("pointerover", function (e) {
      var k = e.target.closest && e.target.closest(".dg-kenar"); if (!k || yap || az.matches || b || !cift) return;
      var yon = k.classList.contains("sag") ? 1 : -1, y = yap = yaprakKur(s, s + yon); y.hedef = s; y.kipir = true;
      if (y.a <= 0) { desteSol.hidden = true; }
      oynat(y, yon > 0 ? .07 : .93, 700, function () {});
      k.addEventListener("pointerleave", function () { if (yap === y) oynat(y, yon > 0 ? 0 : 1, 700, function () { if (yap === y) yaprakBitir(y, s, false, true); }); }, { once: true });
    });
    var birik = 0, kilit = 0, sonT = 0;
    sahne.addEventListener("wheel", function (e) {
      if (e.ctrlKey || e.target.closest("dialog")) return;
      var d = Math.abs(e.deltaX) > Math.abs(e.deltaY) ? e.deltaX : e.deltaY, z = performance.now();
      if (d > 0 && s >= sonS || d < 0 && s <= 0 || scrollY > 4) return; // sonda alt bilgiye, başta yukarı kayar
      e.preventDefault(); if (z - sonT > 180) birik = 0; sonT = z;
      if (z < kilit) return; birik += d * (e.deltaMode ? 30 : 1);
      if (Math.abs(birik) > 60) { kilit = z + (Math.abs(d) >= 80 ? 450 : 950); git(s + (birik > 0 ? 1 : -1)); birik = 0; }
    }, { passive: false });
    addEventListener("keydown", function (e) {
      if (e.altKey || e.ctrlKey || e.metaKey || e.target.closest("dialog,input,textarea,pre,.bar")) return;
      var k = e.key, i = k === "ArrowRight" || k === "PageDown" ? s + 1 : k === "ArrowLeft" || k === "PageUp" ? s - 1 : k === "Home" ? 0 : k === "End" ? sonS : null;
      if (k === " " && !e.target.closest("button,a")) i = s + (e.shiftKey ? -1 : 1);
      if (i !== null) { e.preventDefault(); git(yap ? yap.hedef + (i - s) : i); }
      if (k === "Escape") menuKapat();
      if (k === "/") { e.preventDefault(); araAc("", ""); }
    });
    addEventListener("popstate", function () {
      var m = yol(location.pathname).match(/^\/journal(?:\/([\w-]+))?$/); if (!m) return;
      var i = m[1] ? yer(m[1]) : 0; if (yap) yaprakBitir(yap, yap.hedef, false, true);
      if (history.state && history.state.cift === cift && history.state.s <= sonS) i = history.state.s;
      s = i; duyur(goster()); document.title = m[1] && yazilar[m[1]] ? yazilar[m[1]].ad + " | VİTRUDİO Dergi" : "VİTRUDİO Dergi";
    });
    var bek = 0, eg = innerWidth, ey = sahne.clientHeight;
    addEventListener("resize", function () {
      clearTimeout(bek); bek = setTimeout(function () {
        if (innerWidth === eg && Math.abs(sahne.clientHeight - ey) < 90) return;
        eg = innerWidth; ey = sahne.clientHeight;
        if (yap) yaprakBitir(yap, yap.hedef, false, true);
        var p = ac(s).filter(Boolean)[0], slug = p.slug, ilk = slug ? p.no - 1 - yazilar[slug].ilk : 0, tur = p.tur, eski = slug ? yazSay(slug) : 1;
        diz(); s = slug ? sayfaYeri(yazilar[slug].ilk + Math.round(ilk / eski * yazSay(slug))) : tur === "icindekiler" ? 1 : tur === "arka" ? sonS : 0; goster();
      }, 200);
    });
  }
  function yazSay(slug) { return sayfalar.filter(function (p) { return p.slug === slug; }).length || 1; }

  // ---------------------------------------------------------------- Alt çubuk
  var duzA;
  function cubukKur() {
    var c = el("div", "dg-cubuk"); c.setAttribute("role", "toolbar"); c.setAttribute("aria-label", "Dergi");
    c.innerHTML = '<div><button type="button" data-is="ic">İçindekiler</button><a class="dg-genis" data-is="duz" href="/journal?duz">Düz oku</a></div>'
      + '<div><button type="button" data-is="geri" aria-label="Önceki sayfa"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="m14.5 5-7 7 7 7"/></svg></button><output></output><button type="button" data-is="ileri" aria-label="Sonraki sayfa"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="m9.5 5 7 7-7 7"/></svg></button></div>'
      + '<div><button type="button" data-is="ara">Ara</button>' + (document.fullscreenEnabled || document.webkitFullscreenEnabled ? '<button type="button" class="dg-genis" data-is="tam">Tam ekran</button>' : "") + '<button type="button" data-is="menu" aria-expanded="false">Menü</button></div>';
    sahne.appendChild(c); sayac = c.querySelector("output"); geriD = c.querySelector("[data-is=geri]"); ileriD = c.querySelector("[data-is=ileri]"); duzA = c.querySelector("[data-is=duz]");
    c.addEventListener("click", function (e) {
      var b = e.target.closest("[data-is]"); if (!b) return;
      var k = b.getAttribute("data-is");
      if (k === "geri") git(yap ? yap.hedef - 1 : s - 1); else if (k === "ileri") git(yap ? yap.hedef + 1 : s + 1);
      else if (k === "ic") git(1, true); else if (k === "ara") araAc("", "");
      else if (k === "tam") { var d = document, t = d.fullscreenElement || d.webkitFullscreenElement; t ? (d.exitFullscreen || d.webkitExitFullscreen).call(d) : (H.requestFullscreen || H.webkitRequestFullscreen).call(H); }
      else if (k === "menu") { var ac_ = H.classList.toggle("dg-menu"), m = document.querySelector(".menu-dugme"); b.setAttribute("aria-expanded", ac_ ? "true" : "false");
        if (m && m.offsetParent !== null && (m.getAttribute("aria-expanded") === "true") !== ac_) m.click(); }
    });
  }
  function menuKapat() {
    if (!H.classList.contains("dg-menu")) return; H.classList.remove("dg-menu");
    var m = document.querySelector(".menu-dugme"); if (m && m.getAttribute("aria-expanded") === "true") m.click();
    var b = sahne.querySelector("[data-is=menu]"); if (b) b.setAttribute("aria-expanded", "false");
  }

  // ---------------------------------------------------------------- Arama ve kategoriler
  var ara, araKat = "";
  function araAc(q, kat) {
    if (!ara) {
      ara = el("dialog", "dg-ara"); ara.setAttribute("aria-label", "Dergide ara");
      ara.innerHTML = '<form method="dialog"><label><span class="gizli">Dergide ara</span><input type="search" placeholder="Konu, araç ya da soru" autocomplete="off" enterkeyhint="search"></label><div class="dg-katlar" role="group" aria-label="Kategori"><button type="button" data-kat="">Tümü</button>'
        + katlar.map(function (k) { return '<button type="button" data-kat="' + k.id + '">' + kacis(k.ad) + "</button>"; }).join("") + '</div></form><ul></ul><p class="yok" hidden>Bu sayıda buna uyan bir şey yok.</p>';
      document.body.appendChild(ara);
      ara.addEventListener("input", suz);
      ara.querySelector("form").addEventListener("submit", function (e) { e.preventDefault(); var i = ara.querySelector("li button"); if (i) i.click(); });
      ara.addEventListener("click", function (e) {
        if (e.target === ara) { ara.close(); return; }
        var k = e.target.closest("[data-kat]"), p = e.target.closest("[data-sayfa]");
        if (k) { araKat = k.getAttribute("data-kat"); suz(); }
        if (p) { ara.close(); git(sayfaYeri(+p.getAttribute("data-sayfa")), true); }
      });
    }
    araKat = katlar.some(function (k) { return k.id === kat; }) ? kat : ""; ara.querySelector("input").value = q; suz();
    if (!ara.open) ara.showModal();
  }
  function suz() {
    var q = sade(ara.querySelector("input").value.trim()), par = q.split(/\s+/).filter(Boolean), s_ = [];
    ara.querySelectorAll("[data-kat]").forEach(function (b) { b.setAttribute("aria-pressed", b.getAttribute("data-kat") === araKat ? "true" : "false"); });
    sira.forEach(function (x) {
      var y = yazilar[x]; if (araKat && y.kat !== araKat) return;
      if (!par.length) { s_.push({ y: y, p: y.ilk, a: kacis(y.katad) }); return; }
      if (!par.every(function (k) { return sade(y.ad + " " + y.katad + " " + y.metin).replace(/\u00AD/g, "").indexOf(k) > -1; })) return;
      var bulundu = null;
      sayfalar.some(function (p, i) {
        if (p.slug !== x || p.tur === "acilis" && !cift && false) return false;
        var kutu = p.el.querySelector(".dg-kutu,.dg-tam,.dg-ozet"); if (!kutu) return false;
        var m = kutu.innerText !== undefined && !p.el.hidden ? kutu.textContent : kutu.textContent; m = m.replace(/\u00AD/g, "").replace(/\s+/g, " ");
        var j = sade(m).indexOf(par[0]); if (j < 0) return false;
        var bas = Math.max(0, m.lastIndexOf(" ", Math.max(0, j - 44))), son = Math.min(m.length, j + 90);
        bulundu = { y: y, p: i, a: (bas ? "… " : "") + kacis(m.slice(bas, j)) + "<mark>" + kacis(m.slice(j, j + par[0].length)) + "</mark>" + kacis(m.slice(j + par[0].length, son)) + (son < m.length ? " …" : "") }; return true;
      });
      s_.push(bulundu || { y: y, p: y.ilk, a: kacis(y.katad) });
    });
    ara.querySelector("ul").innerHTML = s_.map(function (r) { return '<li><button type="button" data-sayfa="' + r.p + '"><b>' + kacis(r.y.ad) + "</b><i>" + (r.p + 1) + "</i><span>" + r.a + "</span></button></li>"; }).join("");
    ara.querySelector(".yok").hidden = s_.length > 0;
  }
})();
