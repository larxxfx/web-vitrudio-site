// Boş Koltuk: çevrilen koltuk ve bugünün saatleri. Hiçbir şey göndermez, saklamaz.
(function () {
  "use strict";
  var $ = function (q) { return document.querySelector(q); }, el = function (t, c, m) { var e = document.createElement(t); if (c) e.className = c; if (m != null) e.textContent = m; return e; };
  var V = JSON.parse($("[data-veri]").textContent), sakin = matchMedia("(prefers-reduced-motion:reduce)");
  var ACIL = 540, SON = 1200, N = (SON - ACIL) / 30, GUN = ["Pazar", "Pazartesi", "Salı", "Çarşamba", "Perşembe", "Cuma", "Cumartesi"], AY = ["Ocak", "Şubat", "Mart", "Nisan", "Mayıs", "Haziran", "Temmuz", "Ağustos", "Eylül", "Ekim", "Kasım", "Aralık"];
  var iki = function (n) { return (n < 10 ? "0" : "") + n; }, yaz = function (d) { return iki(Math.floor(d / 60)) + "." + iki(d % 60); };
  var S = { usta: 0, is: 0, gun: 0, saat: null };
  document.documentElement.classList.add("js");

  /* ---- defter: güne ve ustaya göre değişmeyen bir düzen ---- */
  function defter(tarih, u, yakin) {
    var t = (tarih.getFullYear() * 372 + tarih.getMonth() * 31 + tarih.getDate()) * 7 + u * 131 + 5, d = [], i = 0;
    var z = function () { t = (t * 1664525 + 1013904223) >>> 0; return ((t >>> 8) & 65535) / 65536; };
    z(); z();
    for (i = 0; i < N; i++) d.push(0);
    i = z() < .5 ? 0 : 1;
    while (i < N) { var uz = [1, 2, 2, 3, 1][Math.floor(z() * 5)]; for (var k = 0; k < uz && i < N; k++) d[i++] = 1; i += (yakin ? [1, 2, 2, 3, 3] : [2, 3, 3, 4, 5])[Math.floor(z() * 5)]; }
    d[[8, 9, 7][u]] = 2; // öğle molası
    return d;
  }
  function gunler() { // bugün açıksa bugün, değilse sıradaki açık gün; ardından bir sonraki
    var s = new Date(), dk = s.getHours() * 60 + s.getMinutes(), L = [], i = 0;
    for (; L.length < 2; i++) {
      var g = new Date(s.getFullYear(), s.getMonth(), s.getDate() + i);
      if (g.getDay() === 0 || (i === 0 && dk > SON - 30)) continue;
      L.push({ t: g, ad: i === 0 ? "Bugün" : i === 1 ? "Yarın" : GUN[g.getDay()], simdi: i === 0 ? dk : -1, yakin: i === 0 });
    }
    return L;
  }
  function durum(g, u, is) { // her yarım saat: gec, dolu, mola, az (iş sığmaz), bos
    var d = defter(g.t, u, g.yakin), sure = V.is[is].f[u][1], k = Math.ceil(sure / 30), R = [];
    for (var i = 0; i < N; i++) {
      var b = ACIL + i * 30, sigar = i + k <= N;
      for (var j = 0; j < k && sigar; j++) if (d[i + j]) sigar = false;
      R.push(b < g.simdi ? (d[i] && b + 30 > g.simdi ? "dolu" : "gec") : d[i] === 2 ? "mola" : d[i] ? "dolu" : sigar ? "bos" : "az");
    }
    return R;
  }

  var G = gunler(), uK = $(".ustalar"), iK = $(".isler"), gK = $(".gunler"), sK = $(".saatler"), sa = $("[data-saat]"), oz = $("[data-ozet]"), ses = $("[data-ses]");
  function dugme(kap, metin, bas) { var b = el("button", "", metin); b.type = "button"; b.addEventListener("click", bas); kap.appendChild(b); return b; }
  V.usta.forEach(function (u, i) { var b = dugme(uK, "", function () { ustaSec(i); }), k = el("i"); k.style.background = u.r; b.appendChild(k); b.appendChild(document.createTextNode(u.a)); });
  V.is.forEach(function (x, i) { var b = dugme(iK, x.k, function () { S.is = i; ciz(true); }); b.appendChild(el("span")); });
  [0, 1].forEach(function (i) { dugme(gK, "", function () { S.gun = i; S.saat = null; ciz(true); }); });

  // fiyat tablosu da aynı seçimi yapar
  var F = [];
  document.querySelectorAll("[data-fiyatlar] tr").forEach(function (tr, i) {
    tr.querySelectorAll("td").forEach(function (td, u) {
      var b = el("button"), f = V.is[i].f[u]; b.type = "button"; b.innerHTML = td.innerHTML; td.textContent = ""; td.appendChild(b); td.style.setProperty("--r", V.usta[u].r);
      b.setAttribute("aria-label", V.usta[u].a + ", " + V.is[i].a.toLocaleLowerCase("tr") + ", " + f[0] + " lira, " + f[1] + " dakika. Boş saatlerini aç");
      b.addEventListener("click", function () { S.is = i; if (u !== S.usta) ustaSec(u); else ciz(true); yukari(); }); F.push([b, i, u]);
    });
  });
  function yukari() { window.scrollTo({ top: 0, behavior: sakin.matches ? "auto" : "smooth" }); }
  $("[data-cocuk]").addEventListener("click", function () { S.is = 3; if (S.usta !== 2) ustaSec(2); else ciz(true); yukari(); });

  function ilkBos(R) { return R.indexOf("bos"); }
  var once = "";
  function ciz(soyle) {
    G = gunler();
    var D = G.map(function (g) { return durum(g, S.usta, S.is); });
    if (ilkBos(D[S.gun]) < 0) { S.gun = ilkBos(D[0]) >= 0 ? 0 : 1; S.saat = null; }
    var R = D[S.gun], g = G[S.gun], u = V.usta[S.usta], is = V.is[S.is], f = is.f[S.usta], k = Math.ceil(f[1] / 30);
    if (S.saat === null || R[S.saat] !== "bos") { var sec = ilkBos(R), a = S.saat === null ? -1 : S.saat; for (var q = a + 1; q < N && S.saat !== null; q++) if (R[q] === "bos") { sec = q; break; } S.saat = sec; }
    document.documentElement.style.setProperty("--usta", u.r);
    [].forEach.call(uK.children, function (b, i) { b.setAttribute("aria-pressed", i === S.usta); });
    [].forEach.call(iK.children, function (b, i) { var x = V.is[i].f[S.usta]; b.setAttribute("aria-pressed", i === S.is); b.lastChild.textContent = x[0] + " TL"; b.setAttribute("aria-label", V.is[i].a + ", " + x[0] + " lira, " + x[1] + " dakika"); });
    [].forEach.call(gK.children, function (b, i) { var var_ = ilkBos(D[i]) >= 0; b.textContent = G[i].ad + (var_ ? "" : " dolu"); b.disabled = !var_; b.setAttribute("aria-pressed", i === S.gun); });
    F.forEach(function (x) { x[0].setAttribute("aria-pressed", x[1] === S.is && x[2] === S.usta); });
    var odak = sK.contains(document.activeElement);
    sK.textContent = "";
    var simdi = g.simdi >= 0 ? Math.floor((g.simdi - ACIL) / 30) : -1;
    R.forEach(function (r, i) {
      var z = yaz(ACIL + i * 30), icte = i > S.saat && i < S.saat + k, e;
      if (r === "bos" && !icte) {
        e = el("button", "", z); e.type = "button"; e.setAttribute("aria-pressed", i === S.saat); e.setAttribute("aria-label", z + ", boş");
        e.addEventListener("click", function () { S.saat = i; ciz(true); });
      } else if (icte) { // seçilen işin kapladığı ikinci yarım saat, yine de seçilebilir
        e = el(r === "bos" ? "button" : "div", "uz", z); if (r === "bos") { e.type = "button"; e.setAttribute("aria-pressed", "false"); e.setAttribute("aria-label", z + ", boş, seçtiğiniz işin içinde"); e.addEventListener("click", function () { S.saat = i; ciz(true); }); } else e.setAttribute("aria-hidden", "true");
      } else {
        e = el("div", r === "mola" ? "dolu" : r, r === "az" || r === "gec" ? z : "");
        if (r === "mola") e.appendChild(el("span", "", "mola"));
        if (i === simdi && r === "dolu") e.className += " simdi";
        e.setAttribute("role", "img"); e.setAttribute("aria-label", z + (r === "gec" ? ", geçti" : r === "az" ? ", bu işe yetmez" : r === "mola" ? ", öğle molası" : ", dolu"));
      }
      e.style.setProperty("--bx", -(i % 11) * 7 + "px");
      sK.appendChild(e);
    });
    if (odak) { var sb = sK.querySelector("[aria-pressed=true]"); if (sb) sb.focus({ preventScroll: true }); }
    var z = yaz(ACIL + S.saat * 30), p = z.split("."), P = sa.children;
    if (once !== z) { P[0].textContent = p[0]; P[2].textContent = p[1]; if (once) { sa.classList.remove("deg"); void sa.offsetWidth; sa.classList.add("deg"); } once = z; }
    oz.innerHTML = ""; oz.appendChild(el("b", "", u.a + ", " + is.a.toLocaleLowerCase("tr"))); oz.appendChild(el("span", "", f[1] + " dakika, " + f[0] + " TL"));
    var gt = g.t.getDate() + " " + AY[g.t.getMonth()] + " " + GUN[g.t.getDay()];
    document.querySelectorAll(".ayir").forEach(function (b) {
      b.textContent = b.closest(".dukkan") ? "Randevu al" : g.ad + " " + z + " için randevu al";
      b.setAttribute("data-mesaj", "Merhaba, " + gt + " saat " + z + " için " + u.den + " randevu almak istiyorum.\n" + is.a + ", " + f[1] + " dakika, " + f[0] + " TL. Uygun mu?");
    });
    if (soyle) ses.textContent = g.ad + " " + u.de + " boş koltuk " + z + ". " + is.a + ", " + f[1] + " dakika, " + f[0] + " lira.";
  }
  function ustaSec(i) { var ayni = i === S.usta; S.usta = i; ciz(true); if (!ayni) don(); }

  // bugünün satırı
  var hs = document.querySelectorAll("[data-hafta] li")[(new Date().getDay() + 6) % 7]; if (hs) hs.classList.add("bugun");

  /* ---- koltuk: 36 kare, 10 derecede bir ---- */
  var K = $("[data-koltuk]"), cv = K.querySelector("canvas"), cx = cv.getContext("2d", { willReadFrequently: true }), Kr = [], hazir = false, aci = 4, hiz = 0, renk = 0, bagli = false, son = "", hedef = null;
  // deri kırmızısını öteki ustanın rengine taşıyan matris; krom ve emaye gibi nötr tonlara dokunmaz
  var M = [null, [-.0753, .7384, .3369, .2551, .0263, .7186, .7709, .2571, -.028], [.018, .3889, .5931, .6618, -.0616, .3998, .4581, .6119, -.0701]];
  function goster() {
    if (!hazir) return;
    var i = ((Math.round(aci) % 36) + 36) % 36, ad = i + "." + renk; if (ad === son || !Kr[i]) return; son = ad;
    cx.clearRect(0, 0, cv.width, cv.height); cx.drawImage(Kr[i], 0, 0);
    var m = M[renk];
    if (m) {
      var I = cx.getImageData(0, 0, cv.width, cv.height), d = I.data;
      for (var j = 0, n = d.length; j < n; j += 4) {
        var r = d[j], g = d[j + 1], b = d[j + 2]; if (r - b < 5 || !d[j + 3]) continue;
        d[j] = m[0] * r + m[1] * g + m[2] * b; d[j + 1] = m[3] * r + m[4] * g + m[5] * b; d[j + 2] = m[6] * r + m[7] * g + m[8] * b;
      }
      cx.putImageData(I, 0, 0);
    }
    var y = i * 10; K.setAttribute("aria-valuenow", y); K.setAttribute("aria-valuetext", y < 30 || y > 330 ? "Önden" : y < 90 ? "Önden, hafif sağa dönük" : y < 150 ? "Sağdan arkaya" : y < 210 ? "Arkadan" : y < 270 ? "Soldan arkaya" : "Önden, hafif sola dönük");
  }
  var calis = 0, gecen = 0;
  function kare(t) {
    var dt = Math.min(50, t - gecen || 16); gecen = t;
    if (hedef) { // usta değişince tam tur; renk arkası dönükken değişir
      hedef.z += dt; var o = Math.min(1, hedef.z / 1250), e = 1 - Math.pow(1 - o, 3); aci = hedef.a + (hedef.b - hedef.a) * e;
      if (e > hedef.r) renk = S.usta;
      if (o >= 1) { renk = S.usta; aci = ((hedef.b % 36) + 36) % 36; hedef = null; }
    } else if (!bagli) { aci += hiz * dt; hiz *= Math.pow(.994, dt); if (Math.abs(hiz) < .0012) hiz = 0; }
    goster();
    if (hedef || hiz || bagli) calis = requestAnimationFrame(kare); else calis = 0;
  }
  function basla() { if (!calis) { gecen = performance.now(); calis = requestAnimationFrame(kare); } }
  function don() {
    if (!hazir || sakin.matches) { renk = S.usta; aci = 4; goster(); return; }
    var a = ((aci % 36) + 36) % 36, b = 40; if (b - a < 24) b += 36; hiz = 0; hedef = { a: a, b: b, z: 0, r: ((a < 18 ? 18 : 54) - a) / (b - a) }; basla();
  }
  function yukle() {
    var kucuk = K.clientWidth * Math.min(2, devicePixelRatio || 1) < 620, yol = kucuk ? "k/" : "b/", kalan = 36;
    for (var i = 0; i < 36; i++) (function (i) {
      var im = new Image(); im.decoding = "async"; im.src = yol + iki(i) + ".webp";
      (im.decode ? im.decode() : new Promise(function (r, x) { im.onload = r; im.onerror = x; })).then(function () { Kr[i] = im; if (!--kalan) { cv.width = im.naturalWidth; cv.height = im.naturalHeight; hazir = true; renk = S.usta; goster(); K.classList.add("hazir"); } }).catch(function () {});
    })(i);
  }
  if (document.readyState === "complete") yukle(); else addEventListener("load", yukle);
  var x0 = 0, y0 = 0, a0 = 0, sx = 0, st = 0, aday = false;
  K.addEventListener("pointerdown", function (e) { if (!hazir || (e.pointerType === "mouse" && e.button)) return; aday = true; x0 = sx = e.clientX; y0 = e.clientY; a0 = aci; st = e.timeStamp; hiz = 0; hedef = null; renk = S.usta; });
  addEventListener("pointermove", function (e) {
    if (!aday) return; var dx = e.clientX - x0;
    if (!bagli) { if (Math.abs(dx) < 5) return; bagli = true; K.classList.add("tut", "denendi"); try { K.setPointerCapture(e.pointerId); } catch (h) {} a0 = aci; x0 = e.clientX; dx = 0; basla(); }
    var bir = K.clientWidth * .62 / 18; aci = a0 + dx / bir; // yarım tur, koltuğun genişliği kadar
    var dt = e.timeStamp - st; if (dt > 8) { hiz = hiz * .4 + .6 * (e.clientX - sx) / bir / dt; sx = e.clientX; st = e.timeStamp; }
  });
  function birak(e) { if (!aday) return; aday = false; if (bagli) { bagli = false; K.classList.remove("tut"); if (e.type === "pointercancel" || e.timeStamp - st > 90 || sakin.matches) hiz = 0; hiz = Math.max(-.045, Math.min(.045, hiz)); basla(); } }
  addEventListener("pointerup", birak); addEventListener("pointercancel", birak);
  K.addEventListener("keydown", function (e) { var y = { ArrowRight: 1, ArrowUp: 1, ArrowLeft: -1, ArrowDown: -1, PageUp: 9, PageDown: -9 }[e.key]; if (e.key === "Home") { aci = 0; y = 0; } if (y === undefined) return; e.preventDefault(); hedef = null; hiz = 0; renk = S.usta; aci = Math.round(aci) + y; K.classList.add("denendi"); goster(); });
  window.koltukCevir = function (a) { hedef = null; hiz = 0; aci = a; K.classList.add("denendi"); goster(); }; // tanıtım çekimi için

  ciz(false);
  setInterval(function () { if (!document.hidden) { var a = document.activeElement; if (!sK.contains(a)) ciz(false); } }, 60000);
})();
