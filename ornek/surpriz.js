// Sürpriz sayfa örneği: dört hediye arasından seçilir, dokununca açılır.
// Kutu parmakla çevrilir ve bırakınca parmağın hızıyla süzülür. Başka kütüphane yok.
(function () {
  "use strict";
  var az = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var sahne = document.getElementById("sahne"), alt = document.getElementById("s-alt");
  var kart = document.getElementById("s-kart"), cv = document.getElementById("konfeti");
  var acBtn = document.getElementById("ac"), kapatBtn = document.getElementById("kapat"), baskaBtn = document.getElementById("baska");
  var sekmeler = Array.prototype.slice.call(document.querySelectorAll(".hediye-sec [data-sec]"));
  var hediyeler = {};
  Array.prototype.forEach.call(document.querySelectorAll(".hediye"), function (h) { hediyeler[h.getAttribute("data-ad")] = h; });
  if (!sahne || !kart) return;

  var metin = {
    kutu: { ipucu: "Kutuyu parmağınla çevir, açmak için dokun.", ust: "25 yaşın kutlu olsun", baslik: "Yeni yaşın sana güzel haberler getirsin.", metin: "Uzun yollar, bol kahkaha ve sevdiklerinle geçen sakin akşamlar dileriz. Bu sayfa senin için hazırlandı; ne zaman açsan bugünü hatırla.", imza: "Seni sevenler", efekt: "konfeti" },
    mektup: { ipucu: "Mühre dokun, mektup açılsın.", ust: "Sana bir mektup var", baslik: "Sevgili Ece,", metin: "Bu satırları yazarken ilk tanıştığımız günü düşündüm. İyi ki varsın. Yeni yaşın, bugüne kadarki en güzel sayfan olsun.", imza: "Deniz", efekt: "toz" },
    cicek: { ipucu: "Kurdeleye dokun, buket açılsın.", ust: "Sana bir buket", baslik: "Her çiçek bir dilek.", metin: "Kırmızı güller sevgi, beyaz zambaklar yeni başlangıçlar için. Hepsini senin için seçtik.", imza: "Seni sevenler", efekt: "yaprak" },
    ani: { ipucu: "Kutuya dokun, anılar dağılsın. Bir fotoğrafa dokununca büyür.", ust: "Birlikte geçen bir yıl", baslik: "En güzel anlarımız burada.", metin: "Her fotoğrafın arkasında bir hikâye var. Yeni yaşında da birlikte yenilerini biriktirelim.", imza: "Seni sevenler", efekt: "konfeti" }
  };
  var secili = "kutu", acik = false;

  /* --- Hediye seçimi --- */
  function sec(ad, odakla) {
    if (!hediyeler[ad] || ad === secili) return;
    if (acik) kapat(true);
    hediyeler[secili].classList.remove("aktif");
    secili = ad;
    hediyeler[ad].classList.add("aktif");
    sahne.setAttribute("data-hediye", ad);
    sekmeler.forEach(function (b) {
      var on = b.getAttribute("data-sec") === ad;
      b.setAttribute("aria-selected", on ? "true" : "false");
      b.tabIndex = on ? 0 : -1;
      if (on && odakla) b.focus();
    });
    if (alt) alt.textContent = metin[ad].ipucu;
  }
  sekmeler.forEach(function (b, i) {
    b.tabIndex = b.getAttribute("aria-selected") === "true" ? 0 : -1;
    b.addEventListener("click", function () { sec(b.getAttribute("data-sec")); });
    b.addEventListener("keydown", function (e) {
      if (e.key !== "ArrowRight" && e.key !== "ArrowLeft") return;
      e.preventDefault();
      var j = (i + (e.key === "ArrowRight" ? 1 : -1) + sekmeler.length) % sekmeler.length;
      sec(sekmeler[j].getAttribute("data-sec"), true);
    });
  });

  /* --- Açma ve kapama --- */
  function kartiDoldur(ad) {
    var m = metin[ad];
    Array.prototype.forEach.call(kart.querySelectorAll("[data-k]"), function (el) { el.textContent = m[el.getAttribute("data-k")]; });
  }
  function ac() {
    if (acik) return;
    acik = true;
    var h = hediyeler[secili];
    kartiDoldur(secili);
    h.classList.add("acik");
    document.body.classList.add("s-acik");
    var hedef = h.querySelector(".ac-hedef"); if (hedef) hedef.setAttribute("aria-expanded", "true");
    kart.hidden = false;
    requestAnimationFrame(function () { requestAnimationFrame(function () { kart.classList.add("cikti"); }); });
    setTimeout(function () {
      kart.focus({ preventScroll: true });
      kart.scrollIntoView({ behavior: az ? "auto" : "smooth", block: "center" });
    }, az ? 0 : 1500);
    if (!az) setTimeout(function () { efekt(metin[secili].efekt); }, secili === "cicek" ? 650 : 420);
  }
  function kapat(sessiz) {
    if (!acik) return;
    acik = false;
    var h = hediyeler[secili];
    kart.classList.remove("cikti");
    document.body.classList.remove("s-acik");
    h.classList.remove("acik");
    Array.prototype.forEach.call(h.querySelectorAll(".polaroid.one"), function (p) { p.classList.remove("one"); });
    var hedef = h.querySelector(".ac-hedef"); if (hedef) hedef.setAttribute("aria-expanded", "false");
    setTimeout(function () { if (!acik) kart.hidden = true; }, az ? 0 : 500);
    if (sessiz !== true) {
      if (hedef) hedef.focus({ preventScroll: true });
      window.scrollTo({ top: 0, behavior: az ? "auto" : "smooth" });
    }
  }
  if (acBtn) acBtn.addEventListener("click", ac);
  if (kapatBtn) kapatBtn.addEventListener("click", kapat);
  if (baskaBtn) baskaBtn.addEventListener("click", function () {
    var sira = ["kutu", "mektup", "cicek", "ani"], j = (sira.indexOf(secili) + 1) % sira.length;
    kapat(true); window.scrollTo({ top: 0, behavior: az ? "auto" : "smooth" }); sec(sira[j], true);
  });
  Array.prototype.forEach.call(document.querySelectorAll(".ac-hedef:not(#kutu)"), function (b) { b.addEventListener("click", ac); });

  // Anı kutusu açıkken bir fotoğrafa dokununca büyür, ikinci dokunuşta yerine döner
  Array.prototype.forEach.call(document.querySelectorAll(".polaroid"), function (p) {
    p.addEventListener("click", function () {
      if (!acik || secili !== "ani") { ac(); return; }
      var oldu = p.classList.contains("one");
      Array.prototype.forEach.call(document.querySelectorAll(".polaroid.one"), function (q) { q.classList.remove("one"); });
      if (!oldu) p.classList.add("one");
    });
  });

  /* --- Kadife kutu: çevirme, hız ve bırakınca yavaşlama --- */
  var kutu = document.getElementById("kutu"), k3 = kutu && kutu.querySelector(".kutu-3b");
  if (kutu && k3) {
    var ry = -28, hiz = 0, surukle = false, oynadi = false, sonX = 0, sonT = 0, basX = 0, raf = 0, dokundu = false;
    var yaz = function () { k3.style.setProperty("--ry", ry.toFixed(2) + "deg"); };
    var dongu = function (t) {
      raf = 0;
      if (!surukle) {
        hiz *= 0.94; ry += hiz;
        if (!az && !dokundu && Math.abs(hiz) < 0.05) ry += Math.sin(t / 1600) * 0.12;
      }
      yaz();
      if (surukle || Math.abs(hiz) > 0.02 || (!az && !dokundu)) raf = requestAnimationFrame(dongu);
    };
    var uyan = function () { if (!raf) raf = requestAnimationFrame(dongu); };
    kutu.addEventListener("pointerdown", function (e) {
      surukle = true; oynadi = false; dokundu = true; basX = sonX = e.clientX; sonT = performance.now(); hiz = 0;
      if (kutu.setPointerCapture) kutu.setPointerCapture(e.pointerId);
      uyan();
    });
    kutu.addEventListener("pointermove", function (e) {
      if (!surukle) return;
      if (Math.abs(e.clientX - basX) > 6) oynadi = true;
      var dx = e.clientX - sonX, now = performance.now(), dt = Math.max(8, now - sonT);
      ry += dx * 0.45; hiz = (dx * 0.45) * (16 / dt);
      sonX = e.clientX; sonT = now;
    });
    kutu.addEventListener("pointerup", function () { surukle = false; if (performance.now() - sonT > 80) hiz = 0; uyan(); });
    kutu.addEventListener("pointercancel", function () { surukle = false; oynadi = true; uyan(); });
    kutu.addEventListener("keydown", function (e) {
      if (e.key === "ArrowLeft" || e.key === "ArrowRight") { e.preventDefault(); dokundu = true; hiz = e.key === "ArrowLeft" ? -4 : 4; uyan(); }
    });
    kutu.addEventListener("click", function () { if (oynadi) { oynadi = false; return; } ac(); });
    yaz(); uyan();
  }

  /* --- Efektler: konfeti, altın toz ve düşen gül yaprakları --- */
  function efekt(tur) {
    if (!cv || !cv.getContext) return;
    var ctx = cv.getContext("2d"), dpr = Math.min(2, window.devicePixelRatio || 1);
    var r = cv.getBoundingClientRect(); cv.width = r.width * dpr; cv.height = r.height * dpr;
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    var hr = hediyeler[secili].getBoundingClientRect(), ox = hr.left - r.left + hr.width / 2, oy = hr.top - r.top + hr.height * 0.42;
    var p = [], i, sure = tur === "yaprak" ? 5.2 : tur === "toz" ? 3.2 : 3.9;
    if (tur === "konfeti") {
      var renk = ["#B89455", "#E9C98B", "#8E1F35", "#C24A5E", "#FFF4E0", "#F1D58A"];
      for (i = 0; i < 170; i++) {
        var a = -Math.PI / 2 + (Math.random() - 0.5) * 1.9, s = 5 + Math.random() * 9;
        p.push({ x: ox, y: oy, vx: Math.cos(a) * s, vy: Math.sin(a) * s, w: 5 + Math.random() * 6, h: 8 + Math.random() * 8, r: Math.random() * 6.28, vr: (Math.random() - 0.5) * 0.35, c: renk[i % renk.length], d: Math.random() * 6.28 });
      }
    } else if (tur === "toz") {
      for (i = 0; i < 90; i++) {
        p.push({ x: ox + (Math.random() - 0.5) * hr.width * 0.7, y: oy + (Math.random() - 0.2) * hr.height * 0.4, vx: (Math.random() - 0.5) * 0.6, vy: -0.6 - Math.random() * 1.6, s: 1 + Math.random() * 2.4, d: Math.random() * 6.28 });
      }
    } else {
      var yr = ["#7d1a2f", "#a3223b", "#c93a54", "#e86a80", "#f3d6dc"];
      for (i = 0; i < 46; i++) {
        p.push({ x: Math.random() * r.width, y: -20 - Math.random() * r.height * 0.6, vx: (Math.random() - 0.5) * 0.6, vy: 0.8 + Math.random() * 1.4, s: 7 + Math.random() * 8, r: Math.random() * 6.28, vr: (Math.random() - 0.5) * 0.06, c: yr[i % yr.length], d: Math.random() * 6.28 });
      }
    }
    var bas = performance.now();
    (function ciz(t) {
      var g = (t - bas) / 1000, son = Math.max(0, 1 - Math.max(0, g - (sure - 1.2)) / 1.2);
      ctx.clearRect(0, 0, r.width, r.height);
      for (var j = 0; j < p.length; j++) {
        var q = p[j];
        ctx.save();
        if (tur === "konfeti") {
          q.vy += 0.22; q.vx *= 0.985; q.vy *= 0.985;
          q.x += q.vx + Math.sin(g * 3 + q.d) * 0.6; q.y += q.vy; q.r += q.vr;
          ctx.translate(q.x, q.y); ctx.rotate(q.r); ctx.globalAlpha = son; ctx.fillStyle = q.c;
          var k = Math.abs(Math.cos(q.r * 1.7));
          ctx.fillRect(-q.w / 2, -q.h / 2 * k, q.w, q.h * k + 1);
        } else if (tur === "toz") {
          q.x += q.vx + Math.sin(g * 2 + q.d) * 0.3; q.y += q.vy; q.vy *= 0.995;
          var parla = 0.5 + 0.5 * Math.sin(g * 6 + q.d);
          ctx.globalAlpha = son * (0.35 + 0.65 * parla);
          ctx.fillStyle = "#F6DFA4"; ctx.shadowColor = "rgba(246,223,164,.9)"; ctx.shadowBlur = 8;
          ctx.beginPath(); ctx.arc(q.x, q.y, q.s, 0, 6.283); ctx.fill();
        } else {
          q.x += q.vx + Math.sin(g * 1.4 + q.d) * 0.9; q.y += q.vy; q.r += q.vr + Math.sin(g + q.d) * 0.01;
          ctx.translate(q.x, q.y); ctx.rotate(q.r); ctx.scale(1, 0.55 + 0.45 * Math.abs(Math.sin(g * 2 + q.d)));
          ctx.globalAlpha = son * 0.92; ctx.fillStyle = q.c;
          ctx.beginPath(); ctx.moveTo(0, -q.s); ctx.bezierCurveTo(q.s * 0.9, -q.s * 0.6, q.s * 0.7, q.s * 0.7, 0, q.s);
          ctx.bezierCurveTo(-q.s * 0.7, q.s * 0.7, -q.s * 0.9, -q.s * 0.6, 0, -q.s); ctx.fill();
        }
        ctx.restore();
      }
      if (g < sure) requestAnimationFrame(ciz); else ctx.clearRect(0, 0, r.width, r.height);
    })(bas);
  }
})();
