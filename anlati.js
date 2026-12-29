// Kaydırdıkça ilerleyen anlatı: mesaj, plan, yerine oturan sayfa, gece vitrini, sipariş, sabah. Kütüphane yok.
// Kareler Blender'da (Cycles) çekildi, kaynağı kaynak/anlati3b. Tek pakette durur (genis.bin, dik.bin): önce seyrek kareler iner,
// anlatı hemen çalışır, araları dolar. Bellekte yalnız çevredeki kareler açık tutulur; iPad'de bütün film açılmaz.
(function () {
  "use strict";
  var kok = document.querySelector("[data-anlati]"); if (!kok) return;
  var az = window.matchMedia("(prefers-reduced-motion: reduce)"), tasarruf = navigator.connection && navigator.connection.saveData;
  if (az.matches || tasarruf || !window.createImageBitmap || !window.ReadableStream || !("IntersectionObserver" in window)) return;
  var ic = kok.querySelector(".an-ic"), duraklar = Array.prototype.slice.call(kok.querySelectorAll(".an-durak")), son = duraklar.length - 1;
  var bar = document.querySelector(".bar"), surum = kok.getAttribute("data-surum"), dikMi = window.matchMedia("(max-aspect-ratio: 1/1)"), fare = window.matchMedia("(hover: hover) and (pointer: fine)");
  var tuval = document.createElement("canvas"), cx = tuval.getContext("2d", { alpha: false }), net = new Image(), iz = document.createElement("canvas"), icx = iz.getContext("2d");
  tuval.setAttribute("aria-hidden", "true"); iz.setAttribute("aria-hidden", "true"); net.alt = ""; net.className = "an-net"; net.decoding = "async";
  ic.insertBefore(iz, ic.firstChild); ic.insertBefore(net, iz); ic.insertBefore(tuval, net);
  kok.classList.add("canli");
  var adres = location.hash.length > 1 && document.getElementById(location.hash.slice(1)); if (adres) adres.scrollIntoView({ behavior: "instant" }); // bölüm uzadı, /#paketler yerini yeniden bulur

  var bicim, T = [], damla = [], acik = new Map(), isteniyor = new Set(), cizilen = -1, hedef = 0, konum = -1, onceki = 0, donuyor = false, gorunur = false, indi = false, durgun = 0, netNo = -1, kesik = null, tur = 0;
  // Ekrana sığdırmada korunacak nokta: geniş karede sayfa solda, dik karede altta
  function odak() { return bicim === "dik" ? [.5, .54] : [.2, .5]; }
  function yum(a, b, x) { x = Math.min(1, Math.max(0, (x - a) / (b - a))); return x * x * (3 - 2 * x); }

  function indir() {
    bicim = dikMi.matches ? "dik" : "genis"; indi = true;
    var bu = ++tur, o = odak(); kesik && kesik.abort(); kesik = window.AbortController ? new AbortController() : null;
    T = []; damla = []; acik.forEach(function (m) { m.close(); }); acik.clear(); isteniyor.clear(); cizilen = -1; netNo = -1; net.classList.remove("gor");
    ic.style.setProperty("--ox", o[0] * 100 + "%"); ic.style.setProperty("--oy", o[1] * 100 + "%");
    fetch("/img/anlati/" + bicim + ".bin?v=" + surum, kesik ? { signal: kesik.signal } : {}).then(function (r) {
      if (!r.ok) throw 0;
      var ok = r.body.getReader(), parca = [], boy = 0, bas = null, sira = 0, yer = 0;
      function al(n) { // baştan n bayt
        var c = new Uint8Array(n), i = 0; boy -= n;
        while (i < n) { var p = parca[0], k = Math.min(p.length, n - i); c.set(p.subarray(0, k), i); i += k; if (k === p.length) parca.shift(); else parca[0] = p.subarray(k); }
        return c;
      }
      return (function oku() {
        return ok.read().then(function (s) {
          if (bu !== tur) return;
          if (!s.done) { parca.push(s.value); boy += s.value.length; }
          if (!bas) {
            if (!yer && boy >= 4) yer = new DataView(al(4).buffer).getUint32(0, true);
            if (yer && boy >= yer) { bas = JSON.parse(new TextDecoder().decode(al(yer))); T = bas.T; tuval.width = bas.en; tuval.height = bas.boy; sigdir(); }
          }
          while (bas && sira < bas.sira.length && boy >= bas.sira[sira][1]) { damla[bas.sira[sira][0]] = new Blob([al(bas.sira[sira][1])], { type: "image/webp" }); sira++; }
          uyan();
          if (!s.done) return oku();
        });
      })();
    }).catch(function () { if (bu === tur && !damla.length) duz(); }); // paket gelmezse düz sayfaya dön
  }
  function duz() { kok.classList.remove("canli", "gece"); bar && bar.classList.remove("gece"); duraklar.forEach(function (d) { d.removeAttribute("style"); }); [tuval, net, iz].forEach(function (e) { e.remove(); }); gorunur = false; indi = "hayir"; }

  function kareNo(t) { // T değerine en yakın kare
    var a = 0, b = T.length - 1; while (b - a > 1) { var m = (a + b) >> 1; if (T[m] <= t) a = m; else b = m; }
    return t - T[a] < T[b] - t ? a : b;
  }
  function ac(i) {
    if (!damla[i] || acik.has(i) || isteniyor.has(i) || isteniyor.size > 3) return;
    var bu = tur; isteniyor.add(i);
    createImageBitmap(damla[i]).then(function (m) { if (bu !== tur) return m.close(); isteniyor.delete(i); acik.set(i, m); uyan(); }).catch(function () { isteniyor.delete(i); damla[i] = null; });
  }
  function kare(t, yon) {
    var n = kareNo(t), k, en = -1;
    ac(n); for (k = 1; k < 7; k++) { ac(n + k * yon); if (k < 3) ac(n - k * yon); }
    if (!damla[n]) for (k = 1; k < 24; k++) if (damla[n - k] || damla[n + k]) { ac(n - k); ac(n + k); break; } // paket inerken en yakın kare
    acik.forEach(function (m, i) { if (en < 0 || Math.abs(i - n) < Math.abs(en - n)) en = i; });
    if (acik.size > 14) acik.forEach(function (m, i) { if (Math.abs(i - n) > 7 && i !== en) { m.close(); acik.delete(i); } });
    if (en >= 0 && en !== cizilen) { cx.drawImage(acik.get(en), 0, 0, tuval.width, tuval.height); cizilen = en; tuval.classList.add("hazir"); }
    return n === en || (!damla[n] && !isteniyor.size);
  }

  // Tuval ekranı object-fit: cover gibi doldurur
  function sigdir() {
    var W = ic.clientWidth, H = ic.clientHeight; if (!tuval.width || !W) return;
    var o = odak(), s = Math.max(W / tuval.width, H / tuval.height), w = tuval.width * s, h = tuval.height * s;
    tuval.style.inset = "auto"; tuval.style.width = w + "px"; tuval.style.height = h + "px"; tuval.style.left = (W - w) * o[0] + "px"; tuval.style.top = (H - h) * o[1] + "px";
  }
  // Durakta keskin kare: hareket bitince büyük görsel üstüne gelir
  function keskin(i) {
    if (i === netNo) return; netNo = i; net.classList.remove("gor"); if (i < 0) return;
    var bu = i; net.onload = function () { if (bu === netNo) net.classList.add("gor"); };
    net.src = "/img/anlati/" + bicim + "-" + i + (bicim === "genis" && ic.clientWidth * Math.min(2, window.devicePixelRatio || 1) <= 1440 ? "-o" : "") + ".webp?v=" + surum;
  }

  // Plan durağında imlecin geçtiği yerde bitmiş sayfa görünür
  var bitmis = null, bitmisNe = "", gosteri = 0, uc = null, maske = document.createElement("canvas"), mx = maske.getContext("2d"), izli = 0;
  ic.addEventListener("pointermove", function (e) {
    if (Math.abs(konum - 1) > .12) { uc = null; return; }
    gosteri = -1; bitmisAc();
    var k = ic.getBoundingClientRect(); uc = { x: e.clientX - k.left, y: e.clientY - k.top, ox: uc ? uc.x : e.clientX - k.left, oy: uc ? uc.y : e.clientY - k.top }; izli = 1; uyan();
  });
  ["pointerleave", "pointercancel", "pointerup"].forEach(function (a) { ic.addEventListener(a, function (e) { if (a === "pointerleave" || e.pointerType !== "mouse") uc = null; }); });
  function bitmisAc() { if (bitmis && bitmisNe === bicim) return; bitmisNe = bicim; bitmis = new Image(); bitmis.onload = uyan; bitmis.src = "/img/anlati/bitmis" + (bicim === "dik" ? "-d" : "") + ".webp?v=" + surum; }
  // Dokunmatik ekranda imleç yok: plan durağında bir kez kendiliğinden gezinir, sonrası parmağa kalır
  function goster(dt) {
    if (gosteri < 0 || fare.matches || konum !== 1) { if (gosteri > 0) { gosteri = -1; uc = null; } return; }
    bitmisAc(); if (!bitmis.complete || !bitmis.naturalWidth) return;
    gosteri += dt; izli = 1; var u = (gosteri - .5) / 2.8; if (u < 0) return; if (u > 1) { gosteri = -1; uc = null; return; }
    var dik = bicim === "dik", W = ic.clientWidth, H = ic.clientHeight, x = W * (dik ? .12 + .74 * u : .12 + .44 * u), y = H * ((dik ? .62 : .5) + .09 * Math.sin(u * 7.5));
    uc = { x: x, y: y, ox: uc ? uc.x : x, oy: uc ? uc.y : y };
  }
  function izCiz(dt) {
    if (!izli) return;
    var W = ic.clientWidth, H = ic.clientHeight, w = Math.round(W * .75), h = Math.round(H * .75), k = w / W;
    if (iz.width !== w || iz.height !== h) { iz.width = maske.width = w; iz.height = maske.height = h; }
    mx.globalCompositeOperation = "destination-out"; mx.fillStyle = "rgba(0,0,0," + Math.min(1, dt * 1.7 + (Math.abs(konum - 1) > .12 ? .2 : 0)) + ")"; mx.fillRect(0, 0, w, h); mx.globalCompositeOperation = "source-over";
    if (uc) {
      var n = Math.max(1, Math.ceil(Math.hypot(uc.x - uc.ox, uc.y - uc.oy) / 14)), r = Math.min(W, H) * .15 * k, i;
      for (i = 1; i <= n; i++) { var x = (uc.ox + (uc.x - uc.ox) * i / n) * k, y = (uc.oy + (uc.y - uc.oy) * i / n) * k, g = mx.createRadialGradient(x, y, 0, x, y, r); g.addColorStop(0, "rgba(0,0,0,.9)"); g.addColorStop(.55, "rgba(0,0,0,.55)"); g.addColorStop(1, "rgba(0,0,0,0)"); mx.fillStyle = g; mx.fillRect(x - r, y - r, 2 * r, 2 * r); }
      uc.ox = uc.x; uc.oy = uc.y; izli = 1;
    } else { izli -= dt / 3.2; if (izli <= 0) { izli = 0; mx.clearRect(0, 0, w, h); } }
    icx.globalCompositeOperation = "source-over"; icx.clearRect(0, 0, w, h);
    if (!izli || !bitmis || !bitmis.complete || !bitmis.naturalWidth) return;
    icx.drawImage(maske, 0, 0); icx.globalCompositeOperation = "source-in";
    var o = odak(), s = Math.max(w / bitmis.naturalWidth, h / bitmis.naturalHeight), bw = bitmis.naturalWidth * s, bh = bitmis.naturalHeight * s; icx.drawImage(bitmis, (w - bw) * o[0], (h - bh) * o[1], bw, bh);
    iz.style.opacity = 1;
  }

  // Kaydırma payı: her durakta kısa bir bekleme, arada akıcı geçiş
  function olc() { var k = kok.getBoundingClientRect(), y = k.height - ic.clientHeight; hedef = Math.min(1, Math.max(0, -k.top / y)) * son; }
  function zaman(p) { var i = Math.min(son - 1, Math.floor(p)), u = p - i; return i + Math.min(1, Math.max(0, (u - .14) / .72)); }
  function yaz(p) {
    duraklar.forEach(function (d, i) {
      var g = 1 - yum(.16, .29, Math.abs(p - i)); if (i === son && p > i) g = 1; if (!i && p < .2) g = 1;
      d.style.opacity = g; d.classList.toggle("acik", g > .6);
    });
    var gece = p > 2.5 && p < 4.42;
    kok.classList.toggle("gece", gece); if (bar) bar.classList.toggle("gece", gece && gorunur && kok.getBoundingClientRect().top < 30);
    ic.style.setProperty("--ust", 1 - yum(.05, .5, p)); ic.style.setProperty("--alt", yum(4.5, 4.95, p));
  }
  function tik(an) {
    var dt = Math.min(.05, (an - onceki) / 1000 || .016); onceki = an; olc();
    var fark = hedef - konum, yon = fark < 0 ? -1 : 1;
    if (konum < 0 || Math.abs(fark) > 1.6) konum = hedef; else konum += fark * (1 - Math.exp(-dt * 9));
    if (Math.abs(hedef - konum) < .0008) konum = hedef;
    var t = zaman(konum), tam = T.length ? kare(t, yon) : false; yaz(konum); goster(dt); izCiz(dt);
    var i = Math.round(konum), yerinde = tam && Math.abs(t - i) < .002; durgun = yerinde && konum === hedef ? durgun + dt : yerinde ? durgun : 0;
    if (!yerinde) keskin(-1); else if (durgun > .12) keskin(i);
    if (gorunur && !document.hidden && (konum !== hedef || !tam || izli || (yerinde && durgun <= .12))) requestAnimationFrame(tik); else donuyor = false;
  }
  function uyan() { if (!donuyor && gorunur) { donuyor = true; onceki = performance.now(); sigdir(); requestAnimationFrame(tik); } }

  // Paket, sayfa açılışı bitip bölüm yaklaşınca iner
  var yakin = false, yuklu = document.readyState === "complete";
  function basla() { if (yakin && yuklu && !indi) indir(); }
  if (!yuklu) window.addEventListener("load", function () { yuklu = true; setTimeout(basla, 200); });
  new IntersectionObserver(function (g) { if (g[g.length - 1].isIntersecting) { yakin = true; basla(); } }, { rootMargin: "35% 0px" }).observe(kok);
  new IntersectionObserver(function (g) { gorunur = g[g.length - 1].isIntersecting; if (gorunur) uyan(); else if (bar) bar.classList.remove("gece"); }).observe(kok);
  window.addEventListener("scroll", uyan, { passive: true });
  window.addEventListener("resize", function () { if (indi === "hayir") return; if (indi === true && (dikMi.matches ? "dik" : "genis") !== bicim) indir(); sigdir(); uyan(); });
  document.addEventListener("visibilitychange", function () { if (!document.hidden) uyan(); });
  az.addEventListener && az.addEventListener("change", function () { if (az.matches) duz(); });
  // Klavyeyle bir durağın bağlantısına gelince sahne de o durağa gider
  duraklar.forEach(function (d, i) { d.addEventListener("focusin", function () { if (indi === "hayir" || Math.abs(hedef - i) < .2) return; var k = kok.getBoundingClientRect(); window.scrollTo({ top: window.scrollY + k.top + (k.height - ic.clientHeight) * i / son, behavior: "instant" }); }); });
  olc(); yaz(hedef);
})();
