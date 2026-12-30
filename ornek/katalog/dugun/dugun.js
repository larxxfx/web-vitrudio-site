(function () {
  "use strict";
  var $ = function (s, k) { return (k || document).querySelector(s); }, $$ = function (s, k) { return Array.prototype.slice.call((k || document).querySelectorAll(s)); };
  var K = JSON.parse($("[data-kareler]").textContent), N = K.length, az = matchMedia("(prefers-reduced-motion:reduce)"), tel = matchMedia("(max-width:640px)"), fareli = matchMedia("(hover:hover)");
  var iki = function (n) { return (n < 10 ? "0" : "") + n; }, tl = function (n) { return String(n).replace(/\B(?=(\d{3})+$)/g, ".") + " TL"; };
  var masa = $(".masa"), sahne = $(".sahne"), kutu = $(".kareler"), cizgi = $(".cizgiler"), lup = $(".lup"), tuval = $("canvas", lup), kalem = $(".kalem"), kalemD = $(".kalem-d"), anSaat = $(".an .saat"), anCumle = $(".an .cumle");
  var NS = "http://www.w3.org/2000/svg";

  /* Masadaki şeritlerin yeri santimetre olarak; masa.webp aynı ölçülerle çizildi. */
  var YATAY = { W: 50.8, H: 25.4, ox: 50.8, oy: 12.7, n: 6, w: 23.4, h: 3.5, kw: 3.6, kh: 2.4, S: [[-12.95, 10.32, -.35], [-12.55, 6.24, .28], [-13.1, 2.16, -.18], [-12.7, -1.95, .42], [-13, -6.08, -.3], [-12.6, -10.2, .2]] };
  var DIKEY = { W: 12.2, H: 25.6, ox: 6.1, oy: 12.8, n: 12, w: 3.5, h: 23.6, kw: 2.4, kh: 1.6, S: [[-3.98, -.55, .25], [.02, -.25, -.3], [3.98, -.8, .2]] };
  var G, F, c = 1, dugme = [], secili = [10, 17, 27, 36], mod = "lup";

  function halka(i, b) { // elle çizilmiş daire, birim: santimetre
    var p = [], r = function (k) { var x = Math.sin(i * 91.7 + k * 37.3) * 4375.5; return x - Math.floor(x); }, a0 = -2.5 + r(1) * .9, tur = 6.283 * (1.09 + r(2) * .09), m = 24;
    for (var j = 0; j <= m; j++) { var t = j / m, a = a0 + tur * t, q = 1 + .035 * Math.sin(a * 2 + r(3) * 6) + .03 * Math.sin(a * 3 + r(4) * 6) + .075 * (t - .5); p.push([2.08 * q * Math.cos(a) * b, 1.5 * q * Math.sin(a + .06) * b]); }
    var d = "M" + p[0].map(f3);
    for (j = 0; j < m; j++) { var A = p[Math.max(0, j - 1)], B = p[j], C = p[j + 1], D = p[Math.min(m, j + 2)]; d += "C" + [B[0] + (C[0] - A[0]) / 6, B[1] + (C[1] - A[1]) / 6, C[0] - (D[0] - B[0]) / 6, C[1] - (D[1] - B[1]) / 6, C[0], C[1]].map(f3); }
    return d;
  }
  function f3(n) { return n.toFixed(3); }

  function kur() {
    G = tel.matches ? DIKEY : YATAY; F = [];
    G.S.forEach(function (s, si) {
      var a = s[2] * Math.PI / 180, cs = Math.cos(a), sn = Math.sin(a);
      for (var i = 0; i < G.n; i++) {
        var lx = G === YATAY ? 2.2 + 3.8 * i - 11.7 : 0, ly = G === YATAY ? 0 : 11.8 - (1.35 + 1.9 * i);
        F.push({ x: s[0] + lx * cs - ly * sn + G.ox, y: G.oy - (s[1] + lx * sn + ly * cs), a: -s[2] });
      }
    });
    F.forEach(function (f, i) { var b = dugme[i].style; b.left = f.x / G.W * 100 + "%"; b.top = f.y / G.H * 100 + "%"; b.transform = "translate(-50%,-50%) rotate(" + f.a + "deg)"; });
    cizgi.setAttribute("viewBox", "0 0 " + G.W + " " + G.H); $$("g", cizgi).forEach(function (g) { g.remove(); }); secili.forEach(function (n) { ciz(n); });
    olc(); git(G === DIKEY ? 14 : 17, true);
  }
  function ciz(n, yeni) {
    var g = document.createElementNS(NS, "g"), p = document.createElementNS(NS, "path"), f = F[n - 1];
    g.setAttribute("transform", "translate(" + f3(f.x) + " " + f3(f.y) + ") rotate(" + f.a + ")"); g.setAttribute("data-n", n);
    // doku süzgeci küçük birimlerde çalışsın diye çizim 60 kat büyük, grup küçültülmüş
    var s = document.createElementNS(NS, "g"); s.setAttribute("transform", "scale(.02)"); s.setAttribute("filter", "url(#yag)");
    p.setAttribute("d", halka(n, 50 * (G === DIKEY ? .7 : 1))); p.setAttribute("pathLength", "1"); p.setAttribute("stroke-width", G === DIKEY ? 8 : 9.5); if (yeni) p.classList.add("ciz");
    s.appendChild(p); g.appendChild(s); cizgi.appendChild(g);
  }

  /* Büyüteç */
  var R = 1, dpr = 1, ic = tuval.getContext("2d"), arka = document.createElement("canvas"), ak = arka.getContext("2d"), yer = { x: 0, y: 0 }, hedef = { x: 0, y: 0 }, resim = [], kirli = true, calisiyor = false, simdi = 0, BUK = .3, ZOOM = 3;
  function olc() {
    c = sahne.clientHeight / G.H; R = tuval.clientWidth / 2; dpr = Math.min(2, window.devicePixelRatio || 1);
    var b = Math.round(R * 2 * dpr); if (tuval.width !== b) { tuval.width = tuval.height = b; arka.width = arka.height = Math.ceil(b * (1 + BUK)); }
    kirli = true; uyan();
  }
  function al(i) { if (i < 0 || i >= N) return null; if (!resim[i]) { var im = new Image(); im.onload = function () { im.tamam = 1; kirli = true; uyan(); }; im.src = "k/" + iki(i + 1) + ".webp"; resim[i] = im; } return resim[i]; }
  function hedefle(x, y) { // santimetre
    hedef.x = Math.max(G === YATAY ? 25.4 : .4, Math.min(G.W - .6, x)); hedef.y = Math.max(.6, Math.min(G.H - .6, y));
    var en = 0, u = 1e9; F.forEach(function (f, i) { var d = (f.x - hedef.x) * (f.x - hedef.x) / 2.2 + (f.y - hedef.y) * (f.y - hedef.y); if (d < u) { u = d; en = i; } }); an(en + 1); uyan();
  }
  function git(n, hemen) { var f = F[n - 1]; hedefle(f.x, f.y); if (hemen) { yer.x = hedef.x; yer.y = hedef.y; kirli = true; } }
  function an(n) { if (n === simdi) return; simdi = n; anSaat.textContent = K[n - 1].t; anCumle.textContent = K[n - 1].c; dugme.forEach(function (b, i) { b.tabIndex = i === n - 1 ? 0 : -1; }); }
  function uyan() { if (!calisiyor) { calisiyor = true; requestAnimationFrame(kare); } }
  function kare() {
    if (!(tuval.width > 1 && c > 0)) { calisiyor = false; return; } // yerleşim henüz yok, olc() yeniden uyandırır
    var dx = hedef.x - yer.x, dy = hedef.y - yer.y, h = az.matches ? 1 : .2;
    if (Math.abs(dx) + Math.abs(dy) > .004) { yer.x += dx * h; yer.y += dy * h; kirli = true; } else { yer.x = hedef.x; yer.y = hedef.y; }
    if (kirli) { kirli = false; lup.style.transform = "translate3d(" + (yer.x * c) + "px," + (yer.y * c) + "px,0) translate(-50%,-50%)"; mercek(); }
    if (kirli || yer.x !== hedef.x || yer.y !== hedef.y) requestAnimationFrame(kare); else calisiyor = false;
  }
  function mercek() {
    var A = arka.width, k = c * ZOOM * dpr, g = A / 2 / k + .2; // görünen yarıçap, cm
    ak.setTransform(1, 0, 0, 1, 0, 0); ak.fillStyle = "#fffefb"; ak.fillRect(0, 0, A, A);
    ak.setTransform(k, 0, 0, k, A / 2 - yer.x * k, A / 2 - yer.y * k);
    if (G === YATAY) { ak.fillStyle = "#262423"; ak.fillRect(yer.x - g, 0, 24.6 - yer.x + g, G.H); } else { ak.fillStyle = "#262423"; ak.fillRect(0, -2, G.W, 2.85); }
    ak.imageSmoothingQuality = "high";
    G.S.forEach(function (s, si) {
      var X = s[0] + G.ox, Y = G.oy - s[1]; if (Math.abs(yer.x - X) > G.w / 2 + g || Math.abs(yer.y - Y) > G.h / 2 + g) return;
      ak.save(); ak.translate(X, Y); ak.rotate(-s[2] * Math.PI / 180); ak.translate(-G.w / 2, -G.h / 2);
      var sx = yer.x - X + G.w / 2, sy = yer.y - Y + G.h / 2; // şerit içi konum
      ak.fillStyle = "#0b0a0a"; ak.fillRect(0, 0, G.w, G.h); ak.fillStyle = "#fffefb"; ak.beginPath();
      var j, i, n, p;
      for (j = 0; j < 50; j++) {
        p = (G === YATAY ? .09 : .14) + .475 * j; if (p + .198 > Math.max(G.w, G.h)) break; if (Math.abs(p - (G === YATAY ? sx : sy)) > g + .3) continue;
        [.2, 3.02].forEach(function (q) { G === YATAY ? delik(p, q, .198, .28) : delik(q, p, .28, .198); });
      }
      ak.fill();
      for (i = 0; i < G.n; i++) {
        n = si * G.n + i; var x = G === YATAY ? .4 + 3.8 * i : .55, y = G === YATAY ? .55 : .55 + 1.9 * i;
        if (Math.abs(x + G.kw / 2 - sx) > G.kw / 2 + g || Math.abs(y + G.kh / 2 - sy) > G.kh / 2 + g) continue;
        var im = al(n); if (im && im.tamam) ak.drawImage(im, x, y, G.kw, G.kh); else { ak.fillStyle = "#3a3836"; ak.fillRect(x, y, G.kw, G.kh); }
        ak.fillStyle = "#e6e4df"; ak.font = "700 .13px Franklin,sans-serif";
        if (G === YATAY) { ak.textBaseline = "top"; ak.fillText("KSP 400", x + .3, .045); ak.fillText(n + 1, x + 1.6, .045); ak.fillText(n + 1 + "A", x + 3.3, .045); ak.fillText("▸ " + (n + 1), x + 1.5, 3.33); ak.fillText(n + 1 + "A", x + 3.4, 3.33); }
        else [[.04, n + 1], [3.32, i % 2 ? "KSP 400" : n + 1 + "A"]].forEach(function (q) { ak.save(); ak.translate(q[0] + .02, y + .4); ak.rotate(Math.PI / 2); ak.textBaseline = "bottom"; ak.fillText(q[1], 0, 0); ak.restore(); });
      }
      ak.restore();
    });
    secili.forEach(function (n) { var f = F[n - 1]; if (Math.abs(f.x - yer.x) > g + 3 || Math.abs(f.y - yer.y) > g + 2) return; ak.save(); ak.translate(f.x, f.y); ak.rotate(f.a * Math.PI / 180); ak.strokeStyle = "rgba(201,29,31,.93)"; ak.lineWidth = .14; ak.lineCap = "round"; ak.stroke(new Path2D(halka(n, G === DIKEY ? .7 : 1))); ak.restore(); });
    // mercek bükülmesi: dıştan içe halkalar
    var B = tuval.width, M = 34; ic.setTransform(1, 0, 0, 1, 0, 0);
    for (var j = M; j > 0; j--) { var r = j / M, o = (j - .5) / M, e = 1 / (1 + BUK * o * o * o); ic.save(); ic.beginPath(); ic.arc(B / 2, B / 2, B / 2 * r, 0, 7); ic.clip(); ic.drawImage(arka, B / 2 - A * e / 2, B / 2 - A * e / 2, A * e, A * e); ic.restore(); }
  }
  function delik(x, y, w, h) { var r = .05; ak.moveTo(x + r, y); ak.arcTo(x + w, y, x + w, y + h, r); ak.arcTo(x + w, y + h, x, y + h, r); ak.arcTo(x, y + h, x, y, r); ak.arcTo(x, y, x + w, y, r); ak.closePath(); }

  /* Kareler */
  K.forEach(function (k, i) {
    var b = document.createElement("button"); b.type = "button"; b.tabIndex = -1; etiket(b, i); kutu.appendChild(b); dugme.push(b);
    b.addEventListener("click", function (e) { if (bastir) { bastir = false; return; } if (mod === "kalem") isaretle(i + 1); else ac(i + 1); });
    b.addEventListener("focus", function () { if (!b.matches(":focus-visible")) return; git(i + 1); });
  });
  function etiket(b, i) { b.setAttribute("aria-label", "Kare " + (i + 1) + ", saat " + K[i].t + ". " + K[i].a + (secili.indexOf(i + 1) > -1 ? ". Albümde" : "")); }
  kutu.addEventListener("keydown", function (e) {
    var i = dugme.indexOf(document.activeElement); if (i < 0) return; var d = { ArrowRight: G === YATAY ? 1 : 12, ArrowLeft: G === YATAY ? -1 : -12, ArrowDown: G === YATAY ? 6 : 1, ArrowUp: G === YATAY ? -6 : -1 }[e.key];
    if (!d) return; e.preventDefault(); var y = i + d; if (y >= 0 && y < N) { dugme[y].tabIndex = 0; dugme[y].focus({ preventScroll: G === YATAY }); }
  });

  /* Fare büyüteci taşır; parmakta yatay sürükleme ya da basılı tutma taşır, dikey kaydırma serbest kalır */
  var bas = null, bastir = false, tasi = false, sure;
  function nokta(e, ust) { var r = sahne.getBoundingClientRect(); hedefle((e.clientX - r.left) / c, (e.clientY - r.top - (ust || 0)) / c); }
  masa.addEventListener("pointermove", function (e) {
    if (e.pointerType === "mouse") {
      if (mod === "kalem") { var r = sahne.getBoundingClientRect(); kalem.style.translate = (e.clientX - r.left) + "px " + (e.clientY - r.top) + "px"; }
      if (e.target.closest(".sahne") && (e.clientX - sahne.getBoundingClientRect().left) / c > (G === YATAY ? 23.6 : 0)) nokta(e); return;
    }
    if (!bas) return; var dx = e.clientX - bas.x, dy = e.clientY - bas.y;
    if (!tasi && Math.abs(dx) > 10 && Math.abs(dx) > Math.abs(dy) * 1.2) basla(); else if (!tasi && Math.abs(dy) > 10) { clearTimeout(sure); }
    if (tasi) nokta(e, lup.clientHeight / 2 + 26);
  });
  function basla() { tasi = true; clearTimeout(sure); }
  sahne.addEventListener("pointerdown", function (e) { bastir = false; if (e.pointerType === "mouse" || !e.isPrimary) return; bas = { x: e.clientX, y: e.clientY }; tasi = false; clearTimeout(sure); if (mod === "lup") sure = setTimeout(function () { basla(); nokta(e, lup.clientHeight / 2 + 26); }, 260); });
  ["pointerup", "pointercancel"].forEach(function (a) { addEventListener(a, function () { clearTimeout(sure); if (tasi) { bastir = true; setTimeout(function () { bastir = false; }, 350); } bas = null; tasi = false; }); });
  sahne.addEventListener("touchmove", function (e) { if (tasi && e.cancelable) e.preventDefault(); }, { passive: false });
  sahne.addEventListener("contextmenu", function (e) { if (!fareli.matches) e.preventDefault(); });

  window.buyutec = function (x, y) { hedefle(x / c, y / c); }; // katalog videosu için

  /* Kırmızı kalem */
  function kalemle() {
    mod = mod === "kalem" ? "lup" : "kalem"; var a = mod === "kalem"; masa.classList.toggle("kalemde", a); masa.classList.toggle("elde", a && fareli.matches);
    [kalem, kalemD].forEach(function (b) { b.setAttribute("aria-pressed", a); }); kalemD.textContent = a ? (tel.matches ? "Bırakın" : "Büyütece dön") : "Kalemi alın"; $("span", kalem).textContent = a ? "Kalemi bırakın" : "Kırmızı kalemi alın";
    if (a && fareli.matches) kalem.style.translate = (dugme[simdi - 1].offsetLeft + 1.4 * c) + "px " + (dugme[simdi - 1].offsetTop + c) + "px"; else kalem.style.translate = "";
    if (a) anCumle.textContent = "Albüme girecek kareleri işaretleyin."; else { var s = simdi; simdi = 0; an(s); }
  }
  kalem.addEventListener("click", kalemle); kalemD.addEventListener("click", kalemle);
  addEventListener("keydown", function (e) { if (e.key === "Escape" && mod === "kalem" && !buyuk.open) kalemle(); });

  function isaretle(n) {
    var i = secili.indexOf(n); if (i > -1) { secili.splice(i, 1); var g = $('g[data-n="' + n + '"]', cizgi); if (g) g.remove(); } else { secili.push(n); secili.sort(function (a, b) { return a - b; }); ciz(n, true); }
    etiket(dugme[n - 1], n - 1); yaprak = i > -1 ? yaprak : Math.floor(secili.indexOf(n) / 4); album(); kirli = true; uyan();
  }

  /* Büyük kare */
  var buyuk = $(".buyuk"), bImg = $("img", buyuk), acik = 0, isaretD = $("[data-isaret]", buyuk), renkD = $("[data-renk]", buyuk), bSvg = $("svg", buyuk);
  function ac(n) { goster(n); if (!buyuk.open) { buyuk.showModal(); document.documentElement.style.overflow = "hidden"; } }
  function goster(n) {
    acik = n; var k = K[n - 1], ad = iki(n) + ".webp"; bImg.src = "k/" + ad; bImg.alt = k.a; var im = new Image(); im.onload = function () { if (acik === n) bImg.src = im.src; }; im.src = "b/" + ad;
    $(".saat", buyuk).textContent = k.t; $(".cumle", buyuk).textContent = k.c; $("[data-git='-1']", buyuk).disabled = n === 1; $("[data-git='1']", buyuk).disabled = n === N; daire(false); git(n, true);
  }
  function daire(yeni) {
    var v = secili.indexOf(acik) > -1; isaretD.setAttribute("aria-pressed", v); isaretD.textContent = v ? "Albümden çıkar" : "Albüme al"; bSvg.textContent = "";
    if (v) { var p = document.createElementNS(NS, "path"); p.setAttribute("d", halka(acik, 345)); p.setAttribute("transform", "translate(750 500)"); p.setAttribute("filter", "url(#yag)"); p.setAttribute("pathLength", "1"); if (yeni) p.classList.add("ciz"); bSvg.appendChild(p); }
  }
  isaretD.addEventListener("click", function () { isaretle(acik); daire(true); });
  renkD.addEventListener("click", function () { var r = buyuk.classList.toggle("renkli"); renkD.setAttribute("aria-pressed", r); renkD.textContent = r ? "Siyah beyaz" : "Renkli"; });
  $$("[data-git]", buyuk).forEach(function (b) { b.addEventListener("click", function () { goster(acik + +b.dataset.git); }); });
  $(".kapat", buyuk).addEventListener("click", function () { buyuk.close(); });
  buyuk.addEventListener("close", function () { document.documentElement.style.overflow = ""; if (kaynak === "album") { kaynak = ""; var b = $(".sayfa button"); b && b.focus({ preventScroll: true }); } else dugme[acik - 1].focus({ preventScroll: true }); });
  buyuk.addEventListener("keydown", function (e) { var d = e.key === "ArrowRight" ? 1 : e.key === "ArrowLeft" ? -1 : 0; if (d && acik + d > 0 && acik + d <= N) { e.preventDefault(); goster(acik + d); } });
  var sx = null; $("figure", buyuk).addEventListener("pointerdown", function (e) { sx = e.clientX; });
  buyuk.addEventListener("pointerup", function (e) { if (sx === null) return; var d = e.clientX - sx; sx = null; if (Math.abs(d) > 50) { var y = acik + (d < 0 ? 1 : -1); if (y > 0 && y <= N) goster(y); } });
  bImg.draggable = false;

  /* Albüm */
  var yaprak = 0, kaynak = "", sol = $(".sayfa.sol"), sag = $(".sayfa.sag"), secimD = $("[data-secim]");
  function album() {
    var T = Math.max(1, Math.ceil(secili.length / 4)); yaprak = Math.max(0, Math.min(T - 1, yaprak)); var L = secili.slice(yaprak * 4, yaprak * 4 + 4);
    $("[data-sayi]").textContent = secili.length; $("[data-yaprak]").textContent = (yaprak + 1) + " / " + T; $(".cevir").classList.toggle("tek", T < 2); $("[data-cevir='-1']").disabled = !yaprak; $("[data-cevir='1']").disabled = yaprak >= T - 1;
    sol.textContent = sag.textContent = ""; $(".bosluk").hidden = !!L.length; sag.className = "sayfa sag" + (L.length === 3 ? " ustte" : L.length === 4 ? " iki" : "");
    L.forEach(function (n, i) { var b = document.createElement("button"), im = document.createElement("img"); b.type = "button"; b.setAttribute("aria-label", "Kare " + n + ", saat " + K[n - 1].t + ", büyüt"); im.alt = ""; im.loading = "lazy"; im.width = 600; im.height = 400; im.src = (i ? "k/" : "b/") + iki(n) + ".webp"; b.appendChild(im); b.addEventListener("click", function () { kaynak = "album"; ac(n); }); (i ? sag : sol).appendChild(b); });
    secimD.disabled = !L.length; secimD.setAttribute("data-mesaj", secili.length ? "Merhaba, albüm için seçtiğimiz kareler: " + secili.join(", ") + ". Toplam " + secili.length + " kare." : "Merhaba, henüz kare seçmedik.");
  }
  $$("[data-cevir]").forEach(function (b) { b.addEventListener("click", function () { yaprak += +b.dataset.cevir; album(); }); });

  /* Takvim: örnek doluluk, gerçek takvim ve gerçek gün batımı */
  var AY = "Ocak Şubat Mart Nisan Mayıs Haziran Temmuz Ağustos Eylül Ekim Kasım Aralık".split(" "), GUN = "Pazar Pazartesi Salı Çarşamba Perşembe Cuma Cumartesi".split(" ");
  var bugun = new Date(); bugun.setHours(0, 0, 0, 0); var aylar = [], tarih = null, ayD = $(".aylar"), govde = $("tbody"), tarihD = $("[data-tarih]");
  function dolu(d) { var a = d.getMonth(), g = d.getDay(), o = g === 6 ? [.3, .3, .35, .5, .7, .75, .6, .7, .8, .6, .4, .4][a] : g === 0 ? [.2, .2, .25, .35, .5, .6, .5, .5, .6, .4, .3, .3][a] : g === 5 ? .3 : .07, x = Math.sin(d.getFullYear() * 7.13 + a * 311.7 + d.getDate() * 74.7) * 43758.5; return x - Math.floor(x) < o; }
  function batis(d) { // Bursa, 40,19 K 29,06 D
    var n = Math.round((Date.UTC(d.getFullYear(), d.getMonth(), d.getDate()) - Date.UTC(d.getFullYear(), 0, 0)) / 864e5), r = Math.PI / 180, b = 2 * Math.PI * (n - 81) / 365, eq = 9.87 * Math.sin(2 * b) - 7.53 * Math.cos(b) - 1.5 * Math.sin(b), de = 23.45 * r * Math.sin(b), h = Math.acos((Math.sin(-.833 * r) - Math.sin(40.19 * r) * Math.sin(de)) / (Math.cos(40.19 * r) * Math.cos(de))) / r;
    return Math.round(720 + 4 * h - 4 * 29.06 - eq + 180);
  }
  var sa = function (m) { return iki(Math.floor(m / 60)) + "." + iki(m % 60); };
  var EK = { 0: "", 1: "de", 2: "de", 3: "te", 4: "te", 5: "te", 6: "da", 7: "de", 8: "de", 9: "da" };
  function da(m) { var d = m % 60, s = Math.floor(m / 60), ek; if (!d) ek = { 9: "da", 10: "da", 11: "de", 12: "de", 13: "te", 14: "te", 15: "te", 16: "da", 17: "de", 18: "de", 19: "da", 20: "de" }[s] || "de"; else ek = d % 10 ? EK[d % 10] : { 10: "da", 20: "de", 30: "da", 40: "ta", 50: "de" }[d]; return sa(m) + "’" + ek; }
  for (var q = 0; q < 14; q++) aylar.push(new Date(bugun.getFullYear(), bugun.getMonth() + q, 1));
  aylar.forEach(function (a, i) {
    var s = 0, v = 0, g = new Date(a); while (g.getMonth() === a.getMonth()) { if (g.getDay() === 6 && g > bugun) { v++; if (!dolu(g)) s++; } g.setDate(g.getDate() + 1); }
    var b = document.createElement("button"), k = document.createElement("small"); b.type = "button"; b.append(AY[a.getMonth()] + (a.getMonth() === 0 || i === 0 ? " " + a.getFullYear() : "")); k.textContent = s ? s + " boş cumartesi" : v ? "cumartesi dolu" : "kalmadı"; b.append(k); b.addEventListener("click", function () { ay(i); }); ayD.appendChild(b); a.bos = s;
  });
  function ay(i) {
    $$("button", ayD).forEach(function (b, j) { b.setAttribute("aria-pressed", i === j); }); var a = aylar[i]; $(".ay h3").textContent = AY[a.getMonth()] + " " + a.getFullYear(); govde.textContent = "";
    var d = new Date(a); d.setDate(1 - (d.getDay() + 6) % 7);
    do {
      var tr = document.createElement("tr"); for (var j = 0; j < 7; j++) {
        var td = document.createElement("td"); if (j > 4) td.className = "hs";
        if (d.getMonth() === a.getMonth()) {
          var gecti = d <= bugun, x = !gecti && dolu(d), e = document.createElement(gecti || x ? "span" : "button"); e.textContent = d.getDate();
          if (x) { e.className = "dolu"; e.setAttribute("aria-label", d.getDate() + ", dolu"); e.setAttribute("role", "text"); } else if (!gecti) { e.type = "button"; e.setAttribute("aria-label", d.getDate() + " " + AY[d.getMonth()] + " " + GUN[d.getDay()] + ", boş"); gun(e, new Date(d)); }
          td.appendChild(e);
        } tr.appendChild(td); d.setDate(d.getDate() + 1);
      } govde.appendChild(tr);
    } while (d.getMonth() === a.getMonth());
  }
  function gun(b, d) { if (tarih && +tarih === +d) secGun(b, d, false); else b.setAttribute("aria-pressed", "false"); b.addEventListener("click", function () { secGun(b, d, true); }); }
  function secGun(b, d, yeni) {
    $$("button", govde).forEach(function (x) { x.setAttribute("aria-pressed", "false"); var s = $("svg", x); s && s.remove(); }); tarih = d; b.setAttribute("aria-pressed", "true");
    var s = document.createElementNS(NS, "svg"), p = document.createElementNS(NS, "path"); s.setAttribute("viewBox", "-60 -40 120 80"); s.setAttribute("aria-hidden", "true"); p.setAttribute("d", halka(d.getDate() + d.getMonth() * 3, 24)); p.setAttribute("pathLength", "1"); if (yeni) p.classList.add("ciz"); s.appendChild(p); b.appendChild(s);
    var m = batis(d); $("[data-sonuc]").textContent = tam(d) + " boş görünüyor. O gün güneş " + da(m) + " batıyor, dış çekime " + da(Math.round((m - 85) / 5) * 5) + " çıkarız."; tarihD.setAttribute("data-mesaj", "Merhaba, " + tam(d) + " günü düğünümüz var. O gün boş musunuz?"); hesap();
  }
  function tam(d) { return d.getDate() + " " + AY[d.getMonth()] + " " + d.getFullYear() + " " + GUN[d.getDay()]; }

  /* Fiyat */
  var gunK = $(".gun"), form = $(".hesap");
  K.forEach(function (k, i) { var e = document.createElement("i"); e.style.backgroundPosition = (i % 12) / 11 * 100 + "% " + Math.floor(i / 12) * 50 + "%"; gunK.appendChild(e); });
  var SOZ = { 4: "Dört saat kalırsak 19.40’ta geliriz: bahçenin ışıkları, ilk dans, pist.", 6: "Altı saat kalırsak 17.40’ta geliriz. Gün batımına yetişir, sonra düğüne geçeriz.", 8: "Sekiz saat kalırsak 15.40’ta geliriz. Nikâhtan sonrası, dış çekim ve düğün tamam.", 10: "On saat kalırsak 13.40’ta geliriz. Nikâh, dış çekim ve düğün tamam, sabah hazırlığı dışarıda kalır.", 14: "09.10’da kapıdayız, son dansa kadar kalırız." };
  function hesap() {
    var r = $("input[name=saat]:checked", form), s = +r.value, t = +r.dataset.f, bas = s === 14 ? 550 : 1420 - s * 60, ad = [s === 14 ? "bütün gün çekim" : s + " saat çekim"];
    $$("i", gunK).forEach(function (e, i) { var p = K[i].t.split("."); e.classList.toggle("var", p[0] * 60 + +p[1] >= bas); });
    $$("input[name=ek]:checked", form).forEach(function (e) { t += +e.dataset.f; ad.push(e.dataset.ad.charAt(0).toLocaleLowerCase("tr") + e.dataset.ad.slice(1)); });
    $("[data-kapsam]").textContent = SOZ[s] + (s === 14 ? "" : " Son danstan geriye saydık, başlangıcı siz de seçebilirsiniz."); $("[data-toplam]").textContent = tl(t); $("[data-kare]").textContent = "Yaklaşık " + r.dataset.k + " kare, 30 günde teslim. KDV içinde. Tarih 10.000 TL kaporayla tutulur.";
    $("[data-teklif]").setAttribute("data-mesaj", "Merhaba, " + (tarih ? tam(tarih) + " günü düğünümüz var. " : "") + "İstediklerimiz: " + ad.join(", ") + ". Sitede " + tl(t) + " çıktı. Uygun musunuz?");
  }
  form.addEventListener("change", hesap); form.addEventListener("submit", function (e) { e.preventDefault(); });

  /* Stüdyo açık mı */
  (function () {
    var n = new Date(), g = n.getDay(), s = n.getHours(), a = g > 1 && g < 5, y;
    if (a && s >= 11 && s < 19) y = "Şu an stüdyodayız, 19.00’a kadar."; else if (a && s < 11) y = "Bugün 11.00’de açıyoruz."; else { var k = g; do k = (k + 1) % 7; while (k < 2 || k > 4); y = (k === (g + 1) % 7 ? "Yarın" : GUN[k] + " günü") + " 11.00’de açıyoruz."; }
    $("[data-acik]").textContent = y;
  })();

  kur(); album(); ay(bugun.getDate() > 20 ? 1 : 0); hesap();
  tel.addEventListener("change", kur); addEventListener("resize", olc); if (window.ResizeObserver) new ResizeObserver(olc).observe(sahne); document.fonts && document.fonts.ready.then(function () { kirli = true; uyan(); });
  addEventListener("load", function () { olc(); var s = [17, 16, 11, 23, 10, 22, 15, 18]; for (var i = 1; i <= N; i++) if (s.indexOf(i) < 0) s.push(i); (function ileri() { var n = s.shift(); if (!n) return; var im = al(n - 1); if (im.tamam) return ileri(); im.addEventListener("load", function () { setTimeout(ileri, 30); }); im.addEventListener("error", ileri); })(); });
})();
