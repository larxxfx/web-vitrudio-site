// Gözlük imleci ya da parmağı izler; net katman yalnız iki camın biçiminde kesilir. "Gözlüğü tak" bütün levhayı netleştirir.
(function () {
  var m = document.querySelector(".muayene"), net = document.querySelector(".net"), g = document.querySelector(".gozluk"), tak = document.querySelector(".tak"), az = matchMedia("(prefers-reduced-motion:reduce)").matches;
  // camların iç yolu, 300x120 ölçüsünde (M,C,Q,Z mutlak)
  var CAM = {
    yuvarlak: "M34 60C34 0 126 0 126 60C126 120 34 120 34 60ZM174 60C174 0 266 0 266 60C266 120 174 120 174 60Z",
    kose: "M34 40C34 30 38 28 46 28L114 28C122 28 126 30 126 40L126 80C126 90 122 92 114 92L46 92C38 92 34 90 34 80ZM174 40C174 30 178 28 186 28L254 28C262 28 266 30 266 40L266 80C266 90 262 92 254 92L186 92C178 92 174 90 174 80Z",
    kedi: "M27 25C62 27 108 31 126 43C133 76 110 95 80 95C47 95 32 70 27 25ZM273 25C238 27 192 31 174 43C167 76 190 95 220 95C253 95 268 70 273 25Z",
    damla: "M32 30C59 18 111 20 128 33C134 69 115 104 80 104C47 104 28 71 32 30ZM268 30C241 18 189 20 172 33C166 69 185 104 220 104C253 104 272 71 268 30Z"
  }, tip = "yuvarlak", gw = 0, W, H, x, y, hx, hy, elde = 0, gor = true, egim = 0;
  function olc() { W = m.clientWidth; H = m.clientHeight; gw = Math.min(W * .86, Math.max(300, Math.min(W * .54, H * 1.02))); m.style.setProperty("--gw", gw + "px"); }
  function yol(ox, oy, k, a) {
    var c = Math.cos(a), s = Math.sin(a), n = [];
    return CAM[tip].replace(/(-?\d+) (-?\d+)/g, function (_, u, v) { u = (u - 150) * k; v = (v - 60) * k; return (ox + u * c - v * s).toFixed(1) + " " + (oy + u * s + v * c).toFixed(1); });
  }
  olc(); x = hx = W * .5; y = hy = H * .3; addEventListener("resize", olc);
  m.addEventListener("pointermove", function (e) { var r = m.getBoundingClientRect(); hx = e.clientX - r.left; hy = e.clientY - r.top; elde = performance.now(); });
  function ciz(z) {
    if (gor && !m.classList.contains("takili")) {
      if (!elde || z - elde > 4000) { var a = az ? .6 : z / 2600; hx = W * (.5 + Math.sin(a) * (W < 700 ? .1 : .16)); hy = H * (.4 + Math.sin(a * .61) * .27); }
      var ox = x; x += (hx - x) * .13; y += (hy - y) * .13; egim += ((x - ox) * .006 - egim) * .1; var A = Math.max(-.2, Math.min(.2, egim));
      g.style.transform = "translate(" + (x - gw / 2).toFixed(1) + "px," + (y - gw * .2).toFixed(1) + "px) rotate(" + A.toFixed(4) + "rad)";
      var p = 'path("' + yol(x, y, gw / 300, A) + '")'; net.style.webkitClipPath = p; net.style.clipPath = p;
    }
    requestAnimationFrame(ciz);
  }
  new IntersectionObserver(function (e) { gor = e[0].isIntersecting; }).observe(m); requestAnimationFrame(ciz);
  tak.addEventListener("click", function () { var t = m.classList.toggle("takili"); tak.textContent = t ? "Gözlüğü çıkar" : "Gözlüğü tak"; });
  document.querySelectorAll("[data-cer]").forEach(function (b) { b.addEventListener("click", function () {
    tip = b.getAttribute("data-cer"); document.querySelectorAll("[data-cer]").forEach(function (d) { d.setAttribute("aria-pressed", d === b); });
    g.setAttribute("class", "gozluk c c-" + tip); g.firstElementChild.setAttribute("href", "#c-" + tip); m.classList.remove("takili"); tak.textContent = "Gözlüğü tak";
    setTimeout(function () { scrollTo({ top: 0, behavior: az ? "auto" : "smooth" }); }, 280);
  }); });
  // E oyunu
  var e = document.querySelector(".e"), d = document.querySelector(".durum"), n = 0, dogru = 0, yon = 0, B = [1, .72, .52, .38, .27, .19, .135, .095, .066, .046], hiz = 0;
  function yeni() { var o = yon; while (o === yon) yon = Math.floor(Math.random() * 4); hiz = yon; e.style.setProperty("--d", yon); e.style.setProperty("--b", B[Math.min(9, dogru)]); }
  function cevap(k) {
    if (n >= 10) { n = dogru = 0; }
    n++; var ok = k === yon; if (ok) dogru++;
    if (n >= 10) { d.textContent = "10 harfin " + dogru + " tanesi doğru. " + (dogru > 8 ? "Gözünüz keskin, güneş gözlüğü bakalım." : "Bir de bizim levhada deneyelim.") + " Yeniden oynamak için bir yön seçin."; dogru = Math.min(dogru, 9); }
    else d.textContent = (ok ? "Doğru. " : "Değildi. ") + (n + 1) + ". harf";
    yeni();
  }
  yeni(); document.querySelectorAll("[data-yon]").forEach(function (b) { b.addEventListener("click", function () { cevap(+b.getAttribute("data-yon")); }); });
})();
