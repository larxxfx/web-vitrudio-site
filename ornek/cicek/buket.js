/* Dijital buket örneği. Çiçekler binlerce noktadan kodla çizilir (motor-gul.js, motor-lale.js),
   sahne.js noktaları harf ızgarasına yansıtır. Sayfa açılınca buket hazır durur; "Baştan izle"
   noktaların uçup gelişini ve çiçeklerin açışını oynatır. Başka kütüphane yok. */
(function () {
  "use strict";
  var $ = function (s) { return document.querySelector(s); };
  var az = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  // Kelebeğin noktaları (x, y, z, r, g, b) gelir; sahne (x, y, r, g, b) bekler.
  function bes(p) {
    if (p.length % 6) return p;
    var o = new Float32Array((p.length / 6) * 5);
    for (var i = 0, j = 0; i < p.length; i += 6, j += 5) { o[j] = p[i]; o[j + 1] = p[i + 1]; o[j + 2] = p[i + 3]; o[j + 3] = p[i + 4]; o[j + 4] = p[i + 5]; }
    return o;
  }
  var BQ = [
    { ad: "Pembe karma", kod: "Buket", tur: "mix", yap: function () { return Sahne.create(Buket.build(7, "mix"), bes(Buket.butterfly(5)), { macro: false }); } },
    { ad: "Laleler", kod: "BuketLale", tur: "lale", yap: function () { return Sahne.create(BuketLale.build(7, "lale"), BuketLale.ladybug(3), { macro: false }); } },
    { ad: "Beyaz güller", kod: "Buket", tur: "rose", yap: function () { return Sahne.create(Buket.build(7, "rose"), bes(Buket.butterfly(3)), { macro: false }); } },
    { ad: "Beyaz zambaklar", kod: "Buket", tur: "lily", yap: function () { return Sahne.create(Buket.build(7, "lily"), bes(Buket.butterfly(4)), { macro: false }); } },
    { ad: "Papatyalar", kod: "BuketLale", tur: "papatya", yap: function () { return Sahne.create(BuketLale.build(7, "papatya"), BuketLale.ladybug(4), { macro: false }); } }
  ];
  var views = [];
  function gor(i) { return views[i] || (views[i] = BQ[i].yap()); }

  var cv = $("#cv"); if (!cv) return;
  var ctx = cv.getContext("2d");
  var bi = 0, view = gor(0);
  var END = view.T.done, ENTER = 4.4;
  var vs = 0, voff = END; // açılışta buket tamamlanmış halde
  var t0 = performance.now(), tr = null;
  var W = 0, H = 0, fs = 8, cw = 5, chh = 8;

  var user = { yaw: 0, pitch: 0, dx: 0, fit: 1 };

  function now() { return (performance.now() - t0) / 1000; }
  function size() {
    var r = cv.getBoundingClientRect();
    if (!r.width) return;
    W = r.width; H = r.height;
    var dpr = Math.min(2, window.devicePixelRatio || 1);
    cv.width = (W * dpr) | 0; cv.height = (H * dpr) | 0;
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    // Telefonda harfler okunacak kadar büyük, geniş ekranda buket ince işlenecek kadar küçük
    var cols = Math.max(74, Math.min(240, W / (W < 520 ? 4.7 : 4.05)));
    // Dar ekranda buketin iki yanı kesilmesin
    user.fit = Math.min(W / 3.5, H / 3.5) / Math.min(W / 2.75, H / 3.45);
    cw = W / cols; fs = cw / 0.6; chh = fs;
    ctx.font = "700 " + fs.toFixed(2) + 'px Menlo, Consolas, "DejaVu Sans Mono", "Courier New", monospace';
    ctx.textAlign = "left"; ctx.textBaseline = "top";
  }

  /* --- Parmakla ya da fareyle çevirme; hızlı yana kaydırma buketi değiştirir --- */
  
  var vel = 0, dragging = false, lastX = 0, lastY = 0, lastMove = 0, prevT = 0, touched = false, g0 = null;
  cv.addEventListener("pointerdown", function (e) {
    dragging = true; touched = true; lastX = e.clientX; lastY = e.clientY; vel = 0;
    g0 = { x: e.clientX, y: e.clientY, at: performance.now(), yaw: user.yaw, pitch: user.pitch };
    if (cv.setPointerCapture) cv.setPointerCapture(e.pointerId);
    document.body.classList.add("cevrildi");
    uyan();
  });
  cv.addEventListener("pointermove", function (e) {
    if (!dragging) return;
    var dx = e.clientX - lastX, dy = e.clientY - lastY;
    lastX = e.clientX; lastY = e.clientY;
    var k = 5.2 / Math.max(260, W);
    user.yaw += dx * k; vel = dx * k * 30;
    user.pitch = Math.max(-0.35, Math.min(0.3, user.pitch + dy * k * 0.5));
    lastMove = performance.now();
  });
  function birak(e) {
    dragging = false;
    if (performance.now() - lastMove > 90) vel = 0;
    if (!g0 || !e || e.type !== "pointerup") { g0 = null; return; }
    var dx = e.clientX - g0.x, dy = e.clientY - g0.y, dt = performance.now() - g0.at;
    if (dt < 380 && Math.abs(dx) > Math.max(46, W * 0.09) && Math.abs(dx) > Math.abs(dy) * 1.5) {
      user.yaw = g0.yaw; user.pitch = g0.pitch; vel = 0;
      git(dx < 0 ? 1 : -1);
    }
    g0 = null;
  }
  cv.addEventListener("pointerup", birak);
  cv.addEventListener("pointercancel", birak);
  cv.addEventListener("keydown", function (e) {
    if (e.key === "ArrowLeft") { e.preventDefault(); git(-1); }
    else if (e.key === "ArrowRight") { e.preventDefault(); git(1); }
  });

  /* --- Buket seçimi --- */
  var adEl = $("#bad"), cipler = document.querySelectorAll("[data-bq]");
  function boya() {
    var k = tr ? tr.to : bi;
    if (adEl) adEl.textContent = BQ[k].ad;
    cipler.forEach(function (c, i) { c.setAttribute("aria-pressed", i === k ? "true" : "false"); });
    kodYaz(k);
  }

  /* --- Kod paneli: satırlardaki değerler çizimle birlikte değişir --- */
  var kp = {}, satirlar = Array.prototype.slice.call(document.querySelectorAll(".kod-satir")), bin = new Intl.NumberFormat("tr-TR"), sonKod = 0, yazim = false;
  document.querySelectorAll("[data-kod]").forEach(function (e) { kp[e.getAttribute("data-kod")] = e; });
  function koy(ad, v) { if (kp[ad] && kp[ad].textContent !== v) kp[ad].textContent = v; }
  function kodYaz(k) {
    koy("motor", BQ[k].kod); koy("tur", '"' + BQ[k].tur + '"');
    if (views[k]) koy("nokta", bin.format(views[k].n));
  }
  function kodCanli(t, harf) {
    if (t - sonKod < 0.1 && t > sonKod) return; sonKod = t;
    var d = Math.round(user.yaw * 180 / Math.PI) % 360; koy("aci", (d < 0 ? d + 360 : d) + "°"); koy("harf", bin.format(harf));
    // "Baştan izle": satırlar, noktalar yerine otururken sırayla yazılır
    var oran = yazim ? Math.min(1, (t - vs) / 9) : 1; if (oran === 1) yazim = false;
    var n = Math.ceil(oran * satirlar.length);
    satirlar.forEach(function (e, i) { e.classList.toggle("bekliyor", i >= n); e.classList.toggle("yaziliyor", oran < 1 && i === n - 1); });
  }
  function git(dir, to) {
    if (tr) return;
    var n = BQ.length, hedef = to == null ? (bi + dir + n) % n : to;
    if (hedef === bi) return;
    if (to != null) dir = hedef > bi ? 1 : -1;
    if (az) { bi = hedef; view = gor(bi); vs = now(); voff = END; user.yaw = 0; boya(); uyan(); return; }
    tr = { to: hedef, dir: dir, start: now(), swapped: false };
    boya(); uyan();
  }
  function adim(t) {
    if (!tr) return;
    var OUT = 0.42, IN = 0.6, p = t - tr.start;
    var ease = function (x) { return x * x * (3 - 2 * x); };
    if (p < OUT) { user.dx = -tr.dir * W * 0.85 * ease(p / OUT); return; }
    if (!tr.swapped) {
      tr.swapped = true; bi = tr.to; view = gor(bi);
      vs = t; voff = ENTER; yazim = false; user.yaw = 0; user.pitch = 0; vel = 0;
    }
    var q = Math.min(1, (p - OUT) / IN);
    user.dx = tr.dir * W * 0.85 * (1 - ease(q));
    if (q >= 1) { user.dx = 0; tr = null; boya(); }
  }
  $("#pv").addEventListener("click", function () { git(-1); });
  $("#nx").addEventListener("click", function () { git(1); });
  cipler.forEach(function (c, i) { c.addEventListener("click", function () { git(null, i); }); });
  var bastan = $("#bastan");
  if (bastan) bastan.addEventListener("click", function () {
    if (tr || az) return;
    vs = now(); voff = 0; yazim = true;
    if (cv.getBoundingClientRect().top < 40) (document.querySelector(".cicek-bas") || cv).scrollIntoView({ behavior: "smooth", block: "center" }); user.yaw = 0; user.pitch = 0; vel = 0; touched = false;
    uyan();
  });

  // İlk buket çizildikten sonra diğerlerini sırayla, boş anlarda hazırla
  function isit() {
    var bos = window.requestIdleCallback ? function (f) { requestIdleCallback(f, { timeout: 1500 }); } : function (f) { f(); };
    BQ.forEach(function (_, k) { if (k) setTimeout(function () { bos(function () { gor(k); }); }, 900 + k * 1300); });
  }

  function don(t) {
    var dt = Math.min(0.1, Math.max(0, t - prevT)); prevT = t;
    if (dragging) return;
    vel *= Math.pow(0.04, dt);
    user.yaw += vel * dt;
    if (!az && !touched) user.yaw += dt * 0.2;
    user.pitch *= Math.pow(0.5, dt);
  }

  var stars = [];
  for (var s = 0; s < 60; s++) stars.push([Math.sin(s * 91.7) * 0.5 + 0.5, Math.sin(s * 37.3 + 1) * 0.5 + 0.5, s]);

  function ciz(t) {
    if (!W) return;
    ctx.clearRect(0, 0, W, H);
    ctx.fillStyle = "rgba(184,148,85,.45)";
    for (var i = 0; i < stars.length; i++) { var st = stars[i]; if (az || Math.sin(t * 1.3 + st[2] * 4.1) > 0.2) ctx.fillText(st[2] % 3 ? "." : "*", st[0] * W, st[1] * H); }
    don(t); adim(t);
    var f = view.frame(t - vs + voff, W, H, cw, chh, user);
    var g = f.glyph, c = f.col, kovalar = new Map();
    for (var k = 0, m = g.length / 3; k < m; k++) {
      var key = ((c[k * 3] >> 3) << 10) | ((c[k * 3 + 1] >> 3) << 5) | (c[k * 3 + 2] >> 3);
      var a = kovalar.get(key);
      if (!a) { a = []; kovalar.set(key, a); }
      a.push(g[k * 3] * cw, g[k * 3 + 1] * chh, g[k * 3 + 2]);
    }
    // Önce her hücreye rengin koyu bir zemini, sonra harfin kendisi: şekil net okunur
    var bw = cw + 0.6, bh = chh + 0.6;
    kovalar.forEach(function (a, key) {
      ctx.fillStyle = "rgb(" + ((((key >> 10) & 31) * 8 + 4) * 0.46 | 0) + "," + ((((key >> 5) & 31) * 8 + 4) * 0.46 | 0) + "," + (((key & 31) * 8 + 4) * 0.46 | 0) + ")";
      for (var q = 0; q < a.length; q += 3) ctx.fillRect(a[q], a[q + 1], bw, bh);
    });
    kodCanli(t, m);
    kovalar.forEach(function (a, key) {
      ctx.fillStyle = "rgb(" + (((key >> 10) & 31) * 8 + 4) + "," + (((key >> 5) & 31) * 8 + 4) + "," + ((key & 31) * 8 + 4) + ")";
      for (var q = 0; q < a.length; q += 3) ctx.fillText(a[q + 2], a[q], a[q + 1]);
    });
  }

  /* --- Çizim döngüsü: ekranda değilken ya da sekme gizliyken durur --- */
  var raf = 0, last = 0, gorunur = true;
  function hareketli() { return !az || dragging || tr || Math.abs(vel) > 0.01; }
  function dongu(n) {
    raf = 0;
    if (!gorunur || document.hidden) return;
    var t = now();
    if (n - last >= 33) { last = n; ciz(t); }
    if (hareketli()) raf = requestAnimationFrame(dongu);
  }
  function uyan() { if (!raf && gorunur && !document.hidden) raf = requestAnimationFrame(dongu); }
  if ("IntersectionObserver" in window) {
    new IntersectionObserver(function (es) { gorunur = es[0].isIntersecting; if (gorunur) uyan(); }).observe(cv);
  }
  var durdu = 0;
  document.addEventListener("visibilitychange", function () {
    if (document.hidden) durdu = now();
    else { t0 = performance.now() - durdu * 1000; uyan(); }
  });
  if ("ResizeObserver" in window) new ResizeObserver(function () { size(); last = 0; if (az) ciz(now()); uyan(); }).observe(cv);
  else window.addEventListener("resize", function () { size(); uyan(); });

  size(); boya(); ciz(0); uyan(); isit();
  document.body.classList.add("hazir");

  /* --- Mektup --- */
  var ac = $("[data-mektup-ac]"), mk = $("#mektup");
  if (ac && mk) ac.addEventListener("click", function () {
    var acik = ac.getAttribute("aria-expanded") === "true";
    ac.setAttribute("aria-expanded", acik ? "false" : "true");
    ac.textContent = acik ? "Mektubu aç" : "Mektubu kapat";
    mk.hidden = acik;
    if (!acik) { requestAnimationFrame(function () { mk.classList.add("acik"); mk.focus({ preventScroll: true }); mk.scrollIntoView({ behavior: az ? "auto" : "smooth", block: "nearest" }); }); }
    else mk.classList.remove("acik");
  });
})();
