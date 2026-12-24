// Sürpriz sayfa örneği. Kutu parmakla ya da fareyle çevrilir, bırakınca süzülerek yavaşlar;
// dokununca kapak uçar, yan yüzler açılır, konfeti saçılır ve kart çıkar. Başka kütüphane yok.
(function () {
  "use strict";
  var az = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var kutu = document.getElementById("kutu"), k3 = kutu && kutu.querySelector(".kutu-3b");
  var acBtn = document.getElementById("ac"), kapatBtn = document.getElementById("kapat");
  var kart = document.getElementById("s-kart"), cv = document.getElementById("konfeti");
  if (!kutu || !k3) return;

  /* --- Çevirme: açı, hız ve bırakınca yavaşlama --- */
  var ry = -28, hiz = 0, surukle = false, oynadi = false, sonX = 0, sonT = 0, basX = 0, raf = 0, dokundu = false;
  function yaz() { k3.style.setProperty("--ry", ry.toFixed(2) + "deg"); }
  function dongu(t) {
    raf = 0;
    if (!surukle) {
      hiz *= 0.94;
      ry += hiz;
      // Kendi başına hafifçe sağa sola salınır; dokunulduysa salınım durur
      if (!az && !dokundu && Math.abs(hiz) < 0.05) ry += Math.sin(t / 1600) * 0.12;
    }
    yaz();
    if (surukle || Math.abs(hiz) > 0.02 || (!az && !dokundu)) raf = requestAnimationFrame(dongu);
  }
  function uyan() { if (!raf) raf = requestAnimationFrame(dongu); }
  kutu.addEventListener("pointerdown", function (e) {
    surukle = true; oynadi = false; dokundu = true; basX = sonX = e.clientX; sonT = performance.now(); hiz = 0;
    if (kutu.setPointerCapture) kutu.setPointerCapture(e.pointerId);
    uyan();
  });
  kutu.addEventListener("pointermove", function (e) {
    if (!surukle) return;
    if (Math.abs(e.clientX - basX) > 6) oynadi = true;
    var dx = e.clientX - sonX, now = performance.now(), dt = Math.max(8, now - sonT);
    ry += dx * 0.45;
    hiz = (dx * 0.45) * (16 / dt); // bırakınca parmağın hızıyla devam eder
    sonX = e.clientX; sonT = now;
  });
  function birak() { surukle = false; if (performance.now() - sonT > 80) hiz = 0; uyan(); }
  kutu.addEventListener("pointerup", birak);
  kutu.addEventListener("pointercancel", function () { surukle = false; oynadi = true; uyan(); });
  kutu.addEventListener("keydown", function (e) {
    if (e.key === "ArrowLeft" || e.key === "ArrowRight") { e.preventDefault(); dokundu = true; hiz = e.key === "ArrowLeft" ? -4 : 4; uyan(); }
  });

  /* --- Açma ve kapama --- */
  var acik = false;
  function ac() {
    if (acik) return;
    acik = true;
    document.body.classList.add("s-acik");
    kutu.setAttribute("aria-expanded", "true");
    kart.hidden = false;
    requestAnimationFrame(function () { requestAnimationFrame(function () { kart.classList.add("cikti"); }); });
    setTimeout(function () {
      kart.focus({ preventScroll: true });
      kart.scrollIntoView({ behavior: az ? "auto" : "smooth", block: "center" });
    }, az ? 0 : 1300);
    if (!az) setTimeout(konfeti, 420);
  }
  function kapat() {
    if (!acik) return;
    acik = false;
    kart.classList.remove("cikti");
    document.body.classList.remove("s-acik");
    kutu.setAttribute("aria-expanded", "false");
    setTimeout(function () { kart.hidden = true; }, az ? 0 : 500);
    kutu.focus({ preventScroll: true });
    window.scrollTo({ top: 0, behavior: az ? "auto" : "smooth" });
  }
  kutu.addEventListener("click", function () { if (oynadi) { oynadi = false; return; } ac(); });
  if (acBtn) acBtn.addEventListener("click", ac);
  if (kapatBtn) kapatBtn.addEventListener("click", kapat);

  /* --- Konfeti: altın, bordo ve krem kâğıtlar, yerçekimi ve hava direnciyle --- */
  function konfeti() {
    if (!cv || !cv.getContext) return;
    var ctx = cv.getContext("2d"), dpr = Math.min(2, window.devicePixelRatio || 1);
    var r = cv.getBoundingClientRect(); cv.width = r.width * dpr; cv.height = r.height * dpr;
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    var kr = kutu.getBoundingClientRect(), ox = kr.left - r.left + kr.width / 2, oy = kr.top - r.top + kr.height * 0.35;
    var renk = ["#B89455", "#E9C98B", "#8E1F35", "#C24A5E", "#FFF4E0", "#F1D58A"], p = [];
    for (var i = 0; i < 170; i++) {
      var a = -Math.PI / 2 + (Math.random() - 0.5) * 1.9, s = 5 + Math.random() * 9;
      p.push({ x: ox, y: oy, vx: Math.cos(a) * s, vy: Math.sin(a) * s, w: 5 + Math.random() * 6, h: 8 + Math.random() * 8, r: Math.random() * 6.28, vr: (Math.random() - 0.5) * 0.35, c: renk[i % renk.length], d: Math.random() * 6.28 });
    }
    var bas = performance.now();
    (function ciz(t) {
      var g = (t - bas) / 1000;
      ctx.clearRect(0, 0, r.width, r.height);
      for (var j = 0; j < p.length; j++) {
        var q = p[j];
        q.vy += 0.22; q.vx *= 0.985; q.vy *= 0.985;
        q.x += q.vx + Math.sin(g * 3 + q.d) * 0.6; q.y += q.vy; q.r += q.vr;
        ctx.save(); ctx.translate(q.x, q.y); ctx.rotate(q.r);
        ctx.globalAlpha = Math.max(0, 1 - Math.max(0, g - 2.6) / 1.2);
        ctx.fillStyle = q.c; ctx.fillRect(-q.w / 2, -q.h / 2 * Math.abs(Math.cos(q.r * 1.7)), q.w, q.h * Math.abs(Math.cos(q.r * 1.7)) + 1);
        ctx.restore();
      }
      if (g < 3.9) requestAnimationFrame(ciz); else ctx.clearRect(0, 0, r.width, r.height);
    })(bas);
  }

  yaz(); uyan();
})();
