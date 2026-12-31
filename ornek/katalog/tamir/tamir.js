// Mavi Ekran: masaüstü, patlatılmış cihaz ve iş fişi. Hiçbir şey göndermez.
(function () {
  "use strict";
  var $ = function (s, k) { return (k || document).querySelector(s); }, $$ = function (s, k) { return Array.prototype.slice.call((k || document).querySelectorAll(s)); };
  var kok = document.documentElement, V = JSON.parse($("[data-veri]").textContent), P = V.parca, S = V.sprite;
  var az = matchMedia("(prefers-reduced-motion: reduce)"), genis = matchMedia("(min-width: 1100px)");
  var tl = function (n) { return String(n).replace(/\B(?=(\d{3})+$)/g, "."); };

  // ---------- açılış
  function gec() { kok.classList.remove("mavi"); }
  if (kok.classList.contains("mavi")) { setTimeout(gec, 1150); addEventListener("pointerdown", gec, { once: true }); addEventListener("keydown", gec, { once: true }); }
  window.maviEkran = function () { kok.classList.add("mavi"); setTimeout(gec, 1150); };

  // ---------- saat: dakika cinsinden açılış ve kapanış
  var GUN = ["pazar", "pazartesi", "salı", "çarşamba", "perşembe", "cuma", "cumartesi"], SAAT = [null, [600, 1170], [600, 1170], [600, 1170], [600, 1170], [600, 1170], [600, 1080]];
  var yaz = function (d) { return Math.floor(d / 60) + "." + ("0" + d % 60).slice(-2); };
  function son(d, tur) { // tur: "da" bulunma, "e" yönelme
    var q = d % 60 || Math.floor(d / 60), b = q % 10, da, e;
    if (b === 0) { da = { 10: "da", 20: "de", 30: "da", 40: "ta", 50: "de", 0: "da" }[q]; e = { 10: "a", 20: "ye", 30: "a", 40: "a", 50: "ye", 0: "a" }[q]; }
    else { da = ["", "de", "de", "te", "te", "te", "da", "de", "de", "da"][b]; e = ["", "e", "ye", "e", "e", "e", "ya", "ye", "e", "a"][b]; }
    return yaz(d) + "'" + (tur === "e" ? e : da);
  }
  function simdi() { var t = new Date(); return { g: t.getDay(), d: t.getHours() * 60 + t.getMinutes() }; }
  function sonraki(g, k) { do { g = (g + 1) % 7; k++; } while (!SAAT[g]); return [g, k]; }
  var gunAdi = function (g, k) { return k === 0 ? "bugün" : k === 1 ? "yarın" : GUN[g]; };
  function teslim(dk, gece) {
    var n = simdi(), g = n.g, k = 0, s = SAAT[g], bas, r = {};
    if (s && n.d < s[1] - 15) { bas = Math.max(s[0], n.d) + 10; r.acik = n.d >= s[0]; r.getir = r.acik ? "Şimdi getirin" : "Bugün " + son(s[0], "da") + " getirin"; }
    else { var q = sonraki(g, k); g = q[0]; k = q[1]; bas = SAAT[g][0]; r.getir = (gunAdi(g, k).replace(/^./, function (c) { return c.toLocaleUpperCase("tr"); })) + " " + son(bas, "da") + " getirin"; bas += 10; }
    var k0 = k;
    if (gece) { var w = sonraki(g, k); g = w[0]; k = w[1]; bas = (SAAT[g][1] >= 1170 ? 1020 : 960); }
    else {
      while (bas + dk > SAAT[g][1]) { dk -= Math.max(0, SAAT[g][1] - bas); var z = sonraki(g, k); g = z[0]; k = z[1]; bas = SAAT[g][0]; }
      bas = Math.ceil((bas + dk) / 10) * 10;
    }
    r.saat = son(bas, "da"); r.gun = k === k0 && !r.acik ? "aynı gün" : gunAdi(g, k); return r;
  }
  function durum() {
    var n = simdi(), s = SAAT[n.g], e = $("[data-durum]"), a = !!s && n.d >= s[0] && n.d < s[1], q;
    if (a) e.textContent = "Açığız, " + son(s[1], "da") + " kapanır";
    else if (s && n.d < s[0]) e.textContent = "Bugün " + son(s[0], "da") + " açılır";
    else { q = sonraki(n.g, 0); e.textContent = "Kapalı, " + gunAdi(q[0], q[1]) + " " + son(SAAT[q[0]][0], "da") + " açılır"; }
    e.classList.toggle("acik-mi", a);
    $$("[data-gun]").forEach(function (r) { r.classList.toggle("bugun", r.getAttribute("data-gun").indexOf(n.g) > -1); });
  }

  // ---------- fiş
  var cihaz = "tel", yas = 1, son_ = "", secili = { tel: {}, biz: {} }; // secili[c][parça] = "e" | "o"
  var bul = function (c, s) { return P[c].filter(function (p) { return p.s === s; })[0]; };
  var CAD = { tel: ["son iki yılın telefonu", "3-5 yıllık telefonum", "5 yıldan eski telefonum"], biz: ["son iki yılın bilgisayarı", "3-5 yıllık bilgisayarım", "5 yıldan eski bilgisayarım"] };
  var sure = function (d) { return d < 60 ? d + " dakika" : d === 60 ? "1 saat" : Math.floor(d / 60) + " saat" + (d % 60 ? " " + d % 60 + " dakika" : ""); };
  function fis() {
    var L = P[cihaz].filter(function (p) { return secili[cihaz][p.s]; }), ul = $(".kalemler"), top = 0, dk = 0, gece = false, eski = document.activeElement && document.activeElement.getAttribute("data-odak");
    if (!secili[cihaz][son_] && L.length) son_ = L[L.length - 1].s;
    ul.innerHTML = L.map(function (p) {
      var t = secili[cihaz][p.s], f = p[t][yas]; top += f; gece = gece || !!p.g;
      if (p.s !== son_ && L.length > 1) return "<li class='dar'><button type='button' class='genislet' data-genis='" + p.s + "' aria-label='" + p.a + " ayrıntısını aç'>" + p.a + "<span>" + tl(f) + " TL" + (p.o ? "<small>" + (t === "o" ? "orijinal" : "eşdeğer") + "</small>" : "") + "</span></button><button type='button' class='sil' data-sil='" + p.s + "' aria-label='" + p.a + " işini fişten çıkar'></button></li>";
      return "<li><b>" + p.a + "</b><button type='button' class='sil' data-sil='" + p.s + "' aria-label='" + p.a + " işini fişten çıkar'></button>" +
        (p.o ? "<div class='tip' role='group' aria-label='" + p.a + " parça türü'>" + [["e", "Eşdeğer"], ["o", "Orijinal"]].map(function (q) { return "<button type='button' data-odak='" + p.s + q[0] + "' data-tip='" + p.s + "," + q[0] + "' aria-pressed='" + (t === q[0]) + "'>" + q[1] + "<b>" + tl(p[q[0]][yas]) + " TL</b></button>"; }).join("") + "</div>" : "<small><strong>" + tl(f) + " TL</strong></small>") +
        "<small>" + (p.g ? "Bir gece dükkânda kalır." : sure(p.d) + (p.o || p.y ? ", 6 ay parça garantisi." : ", parça değişmez.")) + " " + p.n + "</small></li>";
    }).join("");
    L.map(function (p) { return p.d; }).sort(function (a, b) { return b - a; }).forEach(function (d, i) { dk += i ? Math.round(d * .6) : d; });
    if (L.length > 1) top -= 300 * (L.length - 1);
    $(".bos").hidden = L.length > 0; $(".fis .alt").hidden = !L.length;
    $("[data-toplam]").textContent = tl(top) + " TL";
    var b = $(".fis .d"), T = L.length ? teslim(dk, gece) : null;
    $("[data-saat]").textContent = T ? T.getir + ", " + T.gun + " " + T.saat + " hazır." + (L.length > 1 ? " Birlikte açıldığı için " + tl(300 * (L.length - 1)) + " TL düştük." : "") : "";
    b.textContent = L.length ? "Fişi bize yazın" : "Neresi, bilmiyorum";
    b.setAttribute("data-mesaj", L.length ? "Merhaba, " + CAD[cihaz][yas] + " bozuldu.\n" + L.map(function (p) { return p.a + (p.o ? " (" + (secili[cihaz][p.s] === "o" ? "orijinal" : "eşdeğer") + ")" : "") + ": " + tl(p[secili[cihaz][p.s]][yas]) + " TL"; }).join("\n") + "\nToplam " + tl(top) + " TL, " + T.gun + " " + T.saat + " hazır görünüyor.\nModelim: " : "Merhaba, " + (cihaz === "tel" ? "telefonum" : "bilgisayarım") + " bozuldu ama neresi olduğunu bilmiyorum. Getirsem bakar mısınız?");
    $$(".et").forEach(function (e) {
      var c = e.getAttribute("data-c"), p = bul(c, e.getAttribute("data-p")), t = secili[c][p.s];
      e.setAttribute("aria-pressed", !!t); $("em", e).textContent = tl(p[t || "e"][yas]) + " TL" + (t || !p.o ? "" : "'den");
    });
    $(".fis").classList.toggle("dolu", L.length > 0); etiketle();
    if (eski) { var f2 = $("[data-odak='" + eski + "']"); if (f2) f2.focus({ preventScroll: true }); }
  }
  function sec(s) { var q = secili[cihaz]; if (q[s]) delete q[s]; else { q[s] = "e"; son_ = s; } fis(); hareket(); }

  // ---------- tezgâh çizimi: tek canvas, tam sayı piksel
  // sprite: [ad, sx, sy, w, h, x, y, dx, dy, tdx, tdy, seçilir]
  var cv = $(".tezgah canvas"), cx = cv.getContext("2d"), sh = new Image(), hazir = false, olc = 2, LW = 0, LH = 0, X0 = 0, Y0 = 0, ac = az.matches ? 1 : 0, hedefAc = 1, kalk = {}, uz = null, donen = 0, tik = 0, turuncu = {}, titrek = {};
  // etiket yeri (geniş hâl): parça -> [etiketin x,y (sahne pikseli, ortadan), çizginin parçadaki ucu x,y (sprite oranı)]
  var ET = {
    tel: { ekran: [-164, -78, .5, .08], batarya: [-54, -100, .45, .1], sivi: [-24, -134, .6, .06], kamera: [36, -142, .45, .08], arkacam: [106, 78, .6, .93], soket: [66, 112, .8, .7], hoparlor: [-88, 122, .2, .7] },
    biz: { girisi: [-150, -66, .5, .1], ekran: [36, -140, .3, .2], klavye: [-168, 30, .1, .5], fan: [116, 56, .8, .8], sivi: [120, 94, .8, .7], disk: [52, 124, .8, .85], batarya: [-150, 104, .3, .6] }
  };
  var kay = function (p, a) { var i = genis.matches ? 7 : 9; return [p[5] + Math.round(p[i] * a), p[6] + Math.round(p[i + 1] * a)]; };
  function sinir(c, a) { var x0 = 1e9, y0 = 1e9, x1 = -1e9, y1 = -1e9; S[c].forEach(function (p) { var k = kay(p, a); x0 = Math.min(x0, k[0]); y0 = Math.min(y0, k[1]); x1 = Math.max(x1, k[0] + p[3]); y1 = Math.max(y1, k[1] + p[4]); }); return [x0, y0, x1, y1]; }
  function olcu() {
    var t = $(".tezgah"), dpr = Math.max(1, window.devicePixelRatio || 1), w, h, b = sinir(cihaz, 1), sw = b[2] - b[0], shh = b[3] - b[1];
    if (genis.matches) { w = t.clientWidth; h = Math.min(t.clientHeight, Math.max(560, Math.min(820, innerHeight - 224))); olc = Math.max(1, Math.floor(Math.min(w / 330, h / 270) * dpr) / dpr); }
    else { w = t.clientWidth - 8; olc = Math.max(1, Math.floor(Math.min(w / (sw + 2), 2) * dpr) / dpr); w = Math.min(w, (sw + 2) * olc); h = (shh + 18) * olc; }
    LW = Math.floor(w / olc); LH = Math.floor(h / olc);
    cv.width = LW; cv.height = LH; cv.style.width = LW * olc + "px"; cv.style.height = LH * olc + "px";
    X0 = Math.round((LW - sw) / 2 - b[0]); Y0 = Math.round((LH - shh) / 2 - b[1]) + (genis.matches ? 4 : 5);
    etiketle(); ciz();
  }
  function etiketle() {
    if (!LW) return;
    $$(".etiketler").forEach(function (u) { u.hidden = u.getAttribute("data-liste") !== cihaz; });
    $$(".etiketler:not([hidden]) .et").forEach(function (e) {
      var li = e.parentNode; if (!genis.matches) { li.style.transform = ""; return; }
      var q = ET[cihaz][e.getAttribute("data-p")], x = (LW / 2 + q[0]) * olc, y = (LH / 2 + q[1]) * olc, w = li.offsetWidth, h = li.offsetHeight;
      x = Math.max(12, Math.min(LW * olc - w - 12, x)); y = Math.max(12, Math.min(LH * olc - h - 12, y));
      li.style.transform = "translate(" + Math.round(x) + "px," + Math.round(y) + "px)"; e._k = [x / olc, y / olc, w / olc, h / olc];
    });
  }
  function maske(ad, p, renk, seyrek) {
    var c = document.createElement("canvas"), w = p[3], h = p[4]; c.width = w; c.height = h; var g = c.getContext("2d"); g.drawImage(sh, p[1], p[2], w, h, 0, 0, w, h); g.globalCompositeOperation = "source-in"; g.fillStyle = renk; g.fillRect(0, 0, w, h);
    if (seyrek) { g.globalCompositeOperation = "source-over"; var d = g.getImageData(0, 0, w, h); for (var y = 0; y < h; y++) for (var x = 0; x < w; x++) if ((x + y) % 2) d.data[(y * w + x) * 4 + 3] = 0; g.putImageData(d, 0, 0); }
    return c;
  }
  function ciz() {
    if (!hazir) return;
    $(".tezgah").classList.toggle("dagilmadi", ac < 1);
    cx.clearRect(0, 0, LW, LH);
    var L = S[cihaz];
    L.forEach(function (p) { // yerinden kalkan parçanın bıraktığı titrek iz
      if (kalk[p[0]] > 2) { var k = kay(p, ac), a = cihaz + p[0]; titrek[a] = titrek[a] || maske(a, p, "#b3c3ff", true); cx.drawImage(titrek[a], X0 + k[0], Y0 + k[1]); }
    });
    L.forEach(function (p) {
      var k = kay(p, ac), y = Y0 + k[1] - (kalk[p[0]] || 0), x = X0 + k[0], sc = secili[cihaz][p[0]], a = cihaz + p[0];
      if (sc && kalk[p[0]] > 5) y += tik % 8 < 4 ? 0 : 1;
      if (sc || uz === p[0]) { turuncu[a] = turuncu[a] || maske(a, p, "#ff8426"); [[-2, 0], [2, 0], [0, -2], [0, 2], [-1, -1], [1, 1], [-1, 1], [1, -1]].forEach(function (o) { cx.drawImage(turuncu[a], x + o[0], y + o[1]); }); }
      cx.drawImage(sh, p[1], p[2], p[3], p[4], x, y, p[3], p[4]);
    });
    if (ac < 1) return;
    $$(".etiketler:not([hidden]) .et").forEach(function (e, i) {
      var ad = e.getAttribute("data-p"), q = ET[cihaz][ad], p = L.filter(function (z) { return z[0] === ad; })[0], k = kay(p, 1), ux = X0 + k[0] + Math.round(p[3] * q[2]), uy = Y0 + k[1] + Math.round(p[4] * q[3]) - (kalk[ad] || 0);
      if (genis.matches) {
        var b = e._k, bx = Math.round(Math.max(b[0] + 4, Math.min(b[0] + b[2] - 4, ux))), by = uy < b[1] ? b[1] : b[1] + b[3];
        if (uy >= b[1] && uy <= b[1] + b[3]) { by = b[1] + b[3] / 2; bx = ux < b[0] ? b[0] : b[0] + b[2]; }
        by = Math.round(by); bx = Math.round(bx); cx.fillStyle = "#1b1240";
        var dy = Math.sign(uy - by), dx = Math.sign(ux - bx), X = bx, Y = by, n = 0;
        while ((X !== ux || Y !== uy) && n++ < 400) { cx.fillRect(X, Y, 1, 1); if (Y !== uy) Y += dy; else X += dx; }
        cx.fillRect(ux - 2, uy - 2, 5, 5); cx.fillStyle = secili[cihaz][ad] ? "#ff8426" : "#fbfaf1"; cx.fillRect(ux - 1, uy - 1, 3, 3);
      } else {
        cx.fillStyle = "#fbfaf1"; cx.fillRect(ux - 6, uy - 6, 13, 13); cx.fillStyle = secili[cihaz][ad] ? "#ff8426" : "#1b1240"; cx.fillRect(ux - 5, uy - 5, 11, 11); rakam(i + 1, ux - 1, uy - 2, secili[cihaz][ad] ? "#1b1240" : "#fbfaf1");
      }
    });
  }
  var R = ["", "010110010010111", "111001111100111", "111001011001111", "101101111001001", "111100111001111", "111100111101111", "111001010010010"];
  function rakam(n, x, y, c) { cx.fillStyle = c; for (var i = 0; i < 15; i++) if (R[n][i] === "1") cx.fillRect(x + i % 3, y + (i / 3 | 0), 1, 1); }
  // saniyede 20 adım: eski ekran gibi basamaklı
  function adim() {
    var is = false; tik++;
    if (Math.abs(hedefAc - ac) > .001) { ac += (hedefAc - ac) * .24; if (Math.abs(hedefAc - ac) < .012) ac = hedefAc; is = true; if (ac === 0 && hedefAc === 0) { cihaz = adim.yeni; kalk = {}; hedefAc = 1; $$("[data-cihaz]").forEach(function (b) { b.setAttribute("aria-pressed", b.getAttribute("data-cihaz") === cihaz); }); olcu(); fis(); } }
    S[cihaz].forEach(function (p) { var h = secili[cihaz][p[0]] ? 9 : uz === p[0] ? 2 : 0, k = kalk[p[0]] || 0; if (k !== h) { kalk[p[0]] = k + Math.sign(h - k) * Math.min(3, Math.abs(h - k)); is = true; } });
    var sallan = Object.keys(secili[cihaz]).length && gorunur;
    if (is || (sallan && tik % 4 === 0)) ciz();
    if (!is && !sallan) { clearInterval(donen); donen = 0; }
  }
  function hareket() {
    if (az.matches) { ac = 1; S[cihaz].forEach(function (p) { kalk[p[0]] = secili[cihaz][p[0]] ? 5 : 0; }); ciz(); return; }
    if (!donen) donen = setInterval(adim, 50);
  }
  function degistir(c) {
    if (c === cihaz) return; adim.yeni = c;
    if (az.matches) { cihaz = c; kalk = {}; $$("[data-cihaz]").forEach(function (b) { b.setAttribute("aria-pressed", b.getAttribute("data-cihaz") === c); }); olcu(); fis(); hareket(); return; }
    hedefAc = 0; hareket();
  }
  var gorunur = true; if ("IntersectionObserver" in window) new IntersectionObserver(function (g) { gorunur = g[0].isIntersecting; if (gorunur) hareket(); }).observe(cv);
  function vur(e) {
    var r = cv.getBoundingClientRect(), x = Math.floor((e.clientX - r.left) / olc), y = Math.floor((e.clientY - r.top) / olc), L = S[cihaz], pay = e.pointerType === "touch" ? 5 : 0;
    for (var tur = 0; tur <= pay; tur += 5) for (var i = L.length - 1; i >= 0; i--) {
      var p = L[i], k = kay(p, ac), u = x - X0 - k[0], v = y - Y0 - k[1] + (kalk[p[0]] || 0);
      if (tur) { if (p[11] && p[3] * p[4] < 2600 && u > -tur && v > -tur && u < p[3] + tur && v < p[4] + tur) return p[0]; }
      else if (u >= 0 && v >= 0 && u < p[3] && v < p[4] && alfa[(p[2] + v) * sh.width + p[1] + u]) return p[11] ? p[0] : null;
    }
    return null;
  }
  var alfa = [];
  sh.onload = function () {
    var c = document.createElement("canvas"), g, d; c.width = sh.width; c.height = sh.height; g = c.getContext("2d"); g.drawImage(sh, 0, 0); d = g.getImageData(0, 0, c.width, c.height).data; alfa = new Uint8Array(d.length / 4); for (var i = 0; i < alfa.length; i++) alfa[i] = d[i * 4 + 3] > 0 ? 1 : 0;
    hazir = true; olcu(); setTimeout(hareket, kok.classList.contains("mavi") ? 1200 : 150);
  };
  sh.src = "parcalar.webp";
  cv.addEventListener("click", function (e) { var p = vur(e); if (p) sec(p); });
  cv.addEventListener("pointermove", function (e) { if (e.pointerType === "touch") return; isaret(vur(e)); });
  cv.addEventListener("pointerleave", function () { isaret(null); });
  function isaret(p) { if (p === uz) return; uz = p; $$(".et").forEach(function (e) { e.classList.toggle("uz", e.getAttribute("data-p") === p); }); if (az.matches) ciz(); else hareket(); }
  $$(".et").forEach(function (e) {
    e.addEventListener("click", function () { sec(e.getAttribute("data-p")); });
    e.addEventListener("pointerenter", function (o) { if (o.pointerType !== "touch") isaret(e.getAttribute("data-p")); });
    e.addEventListener("pointerleave", function () { isaret(null); });
  });
  $$("[data-cihaz]").forEach(function (b) { b.addEventListener("click", function () { degistir(b.getAttribute("data-cihaz")); }); });
  $$("[name=yas]").forEach(function (r) { r.addEventListener("change", function () { yas = +r.value; fis(); }); });
  $(".kalemler").addEventListener("click", function (e) {
    var b = e.target.closest("[data-tip],[data-sil],[data-genis]"); if (!b) return;
    if (b.hasAttribute("data-genis")) { son_ = b.getAttribute("data-genis"); fis(); var ilk = $(".kalemler [data-sil=" + son_ + "]"); if (ilk) ilk.focus({ preventScroll: true }); return; }
    if (b.hasAttribute("data-sil")) { var s = b.getAttribute("data-sil"); sec(s); var et = $(".etiketler:not([hidden]) [data-p=" + s + "]"); if (et) et.focus({ preventScroll: true }); }
    else { var q = b.getAttribute("data-tip").split(","); secili[cihaz][q[0]] = q[1]; fis(); }
  });

  // ---------- fiyat tablosu
  function fiyat(c) { $$("[data-tablo]").forEach(function (t) { t.hidden = t.getAttribute("data-tablo") !== c; }); $$("[data-fiyat]").forEach(function (b) { b.setAttribute("aria-pressed", b.getAttribute("data-fiyat") === c); }); }
  $$("[data-fiyat]").forEach(function (b) { b.addEventListener("click", function () { fiyat(b.getAttribute("data-fiyat")); }); });

  // ---------- pencereler
  var z = 10, toplaD = $(".topla");
  function one(p) { if (+p.style.zIndex !== z) p.style.zIndex = ++z; }
  function yer(p, x, y) { p._x = x; p._y = y; p.style.transform = x || y ? "translate(" + Math.round(x) + "px," + Math.round(y) + "px)" : ""; toplaD.hidden = !$$(".pen").some(function (q) { return q._x || q._y || q.classList.contains("kapali"); }); }
  function sinirla(p, x, y) { var a = $(".masa").getBoundingClientRect(), r = p.getBoundingClientRect(), bx = r.left - (p._x || 0) - a.left, by = r.top - (p._y || 0) - a.top; return [Math.max(120 - bx - r.width, Math.min(a.width - 160 - bx, x)), Math.max(8 - by, Math.min(a.height - 80 - by, y))]; }
  function ac_(p, odak) {
    var kapali = p.classList.contains("kapali"); p.classList.remove("kapali"); one(p); yer(p, p._x || 0, p._y || 0);
    if (genis.matches) {
      var r = p.getBoundingClientRect(), ust = 76;
      if (r.top < ust - 4 || r.top > innerHeight - 260) { var q = sinirla(p, (p._x || 0) + (z % 4) * 14, (p._y || 0) + ust + 18 + (z % 4) * 12 - r.top); yer(p, q[0], q[1]); kapali = true; }
    } else p.scrollIntoView({ behavior: az.matches ? "auto" : "smooth", block: "start" });
    if (kapali) { var ic = $(".ic", p); ic.classList.remove("aciliyor"); void ic.offsetWidth; ic.classList.add("aciliyor"); }
    if (odak) $("h1,h2", p).focus({ preventScroll: true });
    if (p.id === "bozuk") olcu();
  }
  $$("[data-ac]").forEach(function (a) { a.addEventListener("click", function (e) { e.preventDefault(); ac_($("#" + a.getAttribute("data-ac")), true); }); });
  $$(".pen").forEach(function (p) {
    p._x = p._y = 0;
    p.addEventListener("pointerdown", function () { one(p); }); p.addEventListener("focusin", function () { one(p); });
    function kapat() { p.classList.add("kapali"); yer(p, p._x, p._y); var a = $("[data-ac=" + p.id + "]"); a.focus({ preventScroll: genis.matches }); }
    $(".kapat", p).addEventListener("click", kapat);
    p.addEventListener("keydown", function (e) { if (e.key === "Escape" && p.id !== "bozuk" && !$(".v-balon:not([hidden])")) kapat(); });
    var u = $(".ust", p), s = null;
    u.addEventListener("pointerdown", function (e) { if (!genis.matches || e.button || e.target.closest(".kapat")) return; s = [e.clientX - p._x, e.clientY + scrollY - p._y]; u.setPointerCapture(e.pointerId); });
    u.addEventListener("pointermove", function (e) { if (!s) return; var q = sinirla(p, e.clientX - s[0], e.clientY + scrollY - s[1]); yer(p, q[0], q[1]); });
    ["pointerup", "pointercancel"].forEach(function (o) { u.addEventListener(o, function () { s = null; }); });
    $(".tut", p).addEventListener("keydown", function (e) { var y = { ArrowLeft: [-24, 0], ArrowRight: [24, 0], ArrowUp: [0, -24], ArrowDown: [0, 24] }[e.key]; if (!y) return; e.preventDefault(); var q = sinirla(p, p._x + y[0], p._y + y[1]); yer(p, q[0], q[1]); });
  });
  toplaD.addEventListener("click", function () { $$(".pen").forEach(function (p) { p.classList.remove("kapali"); p.style.zIndex = ""; yer(p, 0, 0); }); });

  // ---------- dükkân fotoğrafı: altı renk ya da gerçek renk
  $("[data-renk]").addEventListener("click", function () {
    var g = $(".foto"), b = this, a = b.getAttribute("aria-pressed") !== "true", i = new Image();
    i.onload = function () { g.src = i.src; g.classList.toggle("gercek", !a); b.textContent = a ? "Gerçek renge dön" : "Altı renge indir"; b.setAttribute("aria-pressed", a); };
    i.src = a ? "tezgah.webp" : "tezgah-renkli.webp";
  });

  // ---------- çöp kutusu
  var cop = ["Silinemedi. Dosya başka bir çekmecede açık.", "Emin misiniz? Biri belki lazım olur.", "Peki. Getirin, ayırıp elektronik atık noktasına biz götürelim."], ci = 0;
  $("[data-bosalt]").addEventListener("click", function () { $(".cevap").textContent = cop[ci]; ci = (ci + 1) % cop.length; this.textContent = ci === 0 ? "Çöpü boşalt" : ci === 1 ? "Yine de boşalt" : "Eminim"; });

  fiyat("tel"); durum(); fis(); setInterval(function () { durum(); fis(); }, 60000);
  var zm; addEventListener("resize", function () { clearTimeout(zm); zm = setTimeout(function () { if (!genis.matches) $$(".pen").forEach(function (p) { yer(p, 0, 0); }); olcu(); }, 80); });
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(olcu);
})();
