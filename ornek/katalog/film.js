// Kaydırdıkça ilerleyen 3B hikâye. Kareler önceden Blender'da çizilir, tuvalde oynar; WebGL ve kütüphane yok.
// Bölüm: <section data-film="/ornek/katalog/<slug>/film/" data-surum="1" data-genis=".3,.5" data-dik=".5,.6"><div class="fl-ic"><article class="fl-durak">…
// Paket (genis.bin, dik.bin) kaynak/katalog/film-paket.py ile yapılır: önce duraklar ve seyrek kareler iner, araları sonra dolar.
// Betik yoksa, hareket azaltılmışsa ya da veri tasarrufu açıksa bölüm görselli düz sayfa olarak kalır (.canli gelmez).
// Sayfanın kendi işi için: bölümde "film" olayı, detail {p: durak konumu 0..son, t: sahne anı}; ayrıca --p değişkeni.
(function () {
  "use strict";
  var kok = document.querySelector("[data-film]"); if (!kok) return;
  var az = matchMedia("(prefers-reduced-motion: reduce)"), tasarruf = navigator.connection && navigator.connection.saveData;
  if (az.matches || tasarruf || !window.createImageBitmap || !("IntersectionObserver" in window)) return;
  var ic = kok.querySelector(".fl-ic"), durak = [].slice.call(kok.querySelectorAll(".fl-durak")), son = durak.length - 1, yer = kok.getAttribute("data-film"), surum = "?v=" + kok.getAttribute("data-surum");
  var dik = matchMedia("(max-aspect-ratio: 1/1)"), tuval = document.createElement("canvas"), cx = tuval.getContext("2d", { alpha: false }), net = new Image();
  tuval.setAttribute("aria-hidden", "true"); net.alt = ""; net.className = "fl-net"; net.decoding = "async"; ic.insertBefore(net, ic.firstChild); ic.insertBefore(tuval, net);
  kok.classList.add("canli");
  var bicim, T = [], damla = [], acik = new Map(), ister = new Set(), cizilen = -1, hedef = 0, konum = -1, once = 0, doner = false, gorunur = false, indi = false, durgun = 0, netNo = -1, kesik = null, tur = 0;
  function odak() { return (kok.getAttribute(bicim === "dik" ? "data-dik" : "data-genis") || ".5,.5").split(",").map(Number); }

  function indir() {
    bicim = dik.matches ? "dik" : "genis"; indi = true; var bu = ++tur, o = odak(); if (kesik) kesik.abort(); kesik = window.AbortController ? new AbortController() : null;
    T = []; damla = []; acik.forEach(function (m) { m.close(); }); acik.clear(); ister.clear(); cizilen = -1; netNo = -1; net.classList.remove("gor");
    net.style.objectPosition = o[0] * 100 + "% " + o[1] * 100 + "%";
    fetch(yer + bicim + ".bin" + surum, kesik ? { signal: kesik.signal } : {}).then(function (r) {
      if (!r.ok || !r.body) throw 0;
      var ok = r.body.getReader(), parca = [], boy = 0, bas = null, sira = 0, bb = 0;
      function al(n) { var c = new Uint8Array(n), i = 0; boy -= n; while (i < n) { var p = parca[0], k = Math.min(p.length, n - i); c.set(p.subarray(0, k), i); i += k; if (k === p.length) parca.shift(); else parca[0] = p.subarray(k); } return c; }
      return (function oku() {
        return ok.read().then(function (s) {
          if (bu !== tur) return;
          if (!s.done) { parca.push(s.value); boy += s.value.length; }
          if (!bas) { if (!bb && boy >= 4) bb = new DataView(al(4).buffer).getUint32(0, true); if (bb && boy >= bb) { bas = JSON.parse(new TextDecoder().decode(al(bb))); T = bas.T; tuval.width = bas.en; tuval.height = bas.boy; sigdir(); } }
          while (bas && sira < bas.sira.length && boy >= bas.sira[sira][1]) { damla[bas.sira[sira][0]] = new Blob([al(bas.sira[sira][1])], { type: "image/webp" }); sira++; }
          uyan(); if (!s.done) return oku(); kok.setAttribute("data-indi", "");
        });
      })();
    }).catch(function () { if (bu === tur && !damla.length) duz(); });
  }
  function duz() { kok.classList.remove("canli"); durak.forEach(function (d) { d.style.opacity = ""; d.classList.remove("acik"); d.inert = false; }); tuval.remove(); net.remove(); gorunur = false; indi = "hayir"; kok.dispatchEvent(new CustomEvent("film", { detail: { duz: true } })); }

  function no(t) { var a = 0, b = T.length - 1; while (b - a > 1) { var m = (a + b) >> 1; if (T[m] <= t) a = m; else b = m; } return t - T[a] < T[b] - t ? a : b; }
  function ac(i) {
    if (!damla[i] || acik.has(i) || ister.has(i) || ister.size > 3) return; var bu = tur; ister.add(i);
    createImageBitmap(damla[i]).then(function (m) { if (bu !== tur) return m.close(); ister.delete(i); acik.set(i, m); uyan(); }).catch(function () { ister.delete(i); damla[i] = null; });
  }
  function kare(t, yon) {
    var n = no(t), k, en = -1; ac(n); for (k = 1; k < 7; k++) { ac(n + k * yon); if (k < 3) ac(n - k * yon); }
    if (!damla[n]) for (k = 1; k < 24; k++) if (damla[n - k] || damla[n + k]) { ac(n - k); ac(n + k); break; }
    acik.forEach(function (m, i) { if (en < 0 || Math.abs(i - n) < Math.abs(en - n)) en = i; });
    if (acik.size > 14) acik.forEach(function (m, i) { if (Math.abs(i - n) > 7 && i !== en) { m.close(); acik.delete(i); } });
    if (en >= 0 && en !== cizilen) { cx.drawImage(acik.get(en), 0, 0, tuval.width, tuval.height); cizilen = en; tuval.classList.add("hazir"); }
    return n === en || (!damla[n] && !ister.size);
  }
  function sigdir() {
    var W = ic.clientWidth, H = ic.clientHeight; if (!tuval.width || !W) return;
    var o = odak(), s = Math.max(W / tuval.width, H / tuval.height), w = tuval.width * s, h = tuval.height * s;
    tuval.style.width = w + "px"; tuval.style.height = h + "px"; tuval.style.left = (W - w) * o[0] + "px"; tuval.style.top = (H - h) * o[1] + "px";
  }
  function keskin(i) {
    if (i === netNo) return; netNo = i; net.classList.remove("gor"); if (i < 0) return;
    net.onload = function () { if (i === netNo) net.classList.add("gor"); };
    net.src = yer + bicim + "-" + i + (bicim === "genis" && ic.clientWidth * Math.min(2, devicePixelRatio || 1) <= 1440 ? "-o" : "") + ".webp" + surum;
  }
  function yum(a, b, x) { x = Math.min(1, Math.max(0, (x - a) / (b - a))); return x * x * (3 - 2 * x); }
  // Her durakta kısa bekleme, arada akıcı geçiş
  function zaman(p) { var i = Math.min(son - 1, Math.floor(p)); return i + Math.min(1, Math.max(0, (p - i - .14) / .72)); }
  function olc() { var k = kok.getBoundingClientRect(), y = k.height - ic.clientHeight; hedef = Math.min(1, Math.max(0, -k.top / y)) * son; }
  function yaz(p, t) {
    durak.forEach(function (d, i) { var g = 1 - yum(.17, .3, Math.abs(p - i)); if ((i === son && p > i) || (!i && p < .17)) g = 1; d.style.opacity = g; d.classList.toggle("acik", g > .6); });
    kok.style.setProperty("--p", p.toFixed(3)); kok.dispatchEvent(new CustomEvent("film", { detail: { p: p, t: t } }));
  }
  function tik(an) {
    var dt = Math.min(.05, (an - once) / 1000 || .016); once = an; olc(); var fark = hedef - konum;
    if (konum < 0 || Math.abs(fark) > 1.6) konum = hedef; else konum += fark * (1 - Math.exp(-dt * 9)); if (Math.abs(hedef - konum) < .0008) konum = hedef;
    var t = zaman(konum), tam = T.length ? kare(t, fark < 0 ? -1 : 1) : false; yaz(konum, t);
    var i = Math.round(konum), yerinde = tam && Math.abs(t - i) < .002; durgun = yerinde && konum === hedef ? durgun + dt : yerinde ? durgun : 0;
    if (!yerinde) keskin(-1); else if (durgun > .12) keskin(i);
    if (gorunur && !document.hidden && (konum !== hedef || !tam || (yerinde && durgun <= .12))) requestAnimationFrame(tik); else doner = false;
  }
  function uyan() { if (!doner && gorunur) { doner = true; once = performance.now(); sigdir(); requestAnimationFrame(tik); } }
  // Paket ancak sayfa açılıp bölüm yaklaşınca iner
  new IntersectionObserver(function (g) { if (g[g.length - 1].isIntersecting && !indi) indir(); }, { rootMargin: "40% 0px" }).observe(kok);
  new IntersectionObserver(function (g) { gorunur = g[g.length - 1].isIntersecting; uyan(); }).observe(kok);
  addEventListener("scroll", uyan, { passive: true });
  addEventListener("resize", function () { if (indi === "hayir") return; if (indi === true && (dik.matches ? "dik" : "genis") !== bicim) indir(); sigdir(); uyan(); });
  document.addEventListener("visibilitychange", function () { if (!document.hidden) uyan(); });
  if (az.addEventListener) az.addEventListener("change", function () { if (az.matches && indi !== "hayir") duz(); });
  // Klavyeyle bir durağın bağlantısına gelince ya da [data-duraga] düğmesiyle sahne o durağa gider
  function gitD(i, yumusak) { var k = kok.getBoundingClientRect(); scrollTo({ top: scrollY + k.top + (k.height - ic.clientHeight) * i / son, behavior: yumusak ? "smooth" : "instant" }); }
  durak.forEach(function (d, i) { d.addEventListener("focusin", function () { if (indi !== "hayir" && Math.abs(hedef - i) >= .2) gitD(i); }); });
  kok.addEventListener("click", function (e) { var b = e.target.closest("[data-duraga]"); if (b && indi !== "hayir") { e.preventDefault(); gitD(+b.getAttribute("data-duraga"), true); } });
  olc(); yaz(hedef, zaman(hedef));
})();
