// Derinlik ölçer, basınçla daralan başlıklar ve kabarcıklar. Kaydırma tarayıcının kendi kaydırmasıdır.
(function () {
  var kok = document.documentElement, az = matchMedia("(prefers-reduced-motion:reduce)").matches;
  kok.classList.add("js");
  document.querySelectorAll(".su li").forEach(function (l, i) { l.style.setProperty("--d", l.getAttribute("data-d")); l.style.setProperty("--n", i); });
  var ol = document.querySelector(".olcer"), sayi = ol.querySelector("b"), bar = ol.querySelector("small"), iz = ol.querySelector(".ol-iz");
  var duraklar = [], basliklar = [].slice.call(document.querySelectorAll("[data-genis]")), H, izBoy;
  function olc() {
    H = innerHeight; izBoy = iz.offsetHeight;
    duraklar = [[0, 0]].concat([].map.call(document.querySelectorAll("[data-m]"), function (s) {
      return [s.getBoundingClientRect().top + scrollY + s.offsetHeight / 2 - H / 2, +s.getAttribute("data-m")];
    }));
    var son = kok.scrollHeight - H; duraklar[duraklar.length - 1][0] = Math.min(duraklar[duraklar.length - 1][0], son - 2);
  }
  function derinlik(y) {
    for (var i = 1; i < duraklar.length; i++) if (y < duraklar[i][0]) { var a = duraklar[i - 1], b = duraklar[i]; return a[1] + (b[1] - a[1]) * Math.max(0, y - a[0]) / (b[0] - a[0]); }
    return duraklar[duraklar.length - 1][1];
  }
  var d = 0;
  function ciz() {
    bekle = 0; d = derinlik(scrollY);
    sayi.textContent = Math.round(d); bar.textContent = (1 + d / 10).toFixed(1).replace(".", ",") + " bar";
    ol.style.setProperty("--y", d / 30 * izBoy);
    basliklar.forEach(function (h) {
      var r = h.getBoundingClientRect(); if (r.bottom < -80 || r.top > H + 80) return;
      var t = az ? .5 : Math.min(1, Math.max(0, 1 - (r.top + r.height / 2) / H)); if (h.tagName === "H1") t = az ? 0 : Math.min(1, scrollY / (H * .7));
      var g = +h.getAttribute("data-genis"), k = +h.getAttribute("data-dar");
      h.style.setProperty("--g", (g + (k - g) * t).toFixed(1));
    });
  }
  var bekle = 0; function iste() { if (!bekle) bekle = requestAnimationFrame(ciz); }
  addEventListener("scroll", iste, { passive: true }); addEventListener("resize", function () { olc(); iste(); }); addEventListener("load", function () { olc(); iste(); });
  olc(); ciz();
  new IntersectionObserver(function (l, o) { l.forEach(function (x) { if (x.isIntersecting) { x.target.classList.add("gor"); o.disconnect(); } }); }, { threshold: .3 }).observe(document.querySelector(".su"));

  // Kabarcıklar yukarı çıkar; derinde azalır, yerine süzülen tortu gelir. Yüzeyde (0-1 m) çizilmez.
  if (!az) {
    var c = document.querySelector(".kabarcik"), x = c.getContext("2d"), N = innerWidth < 760 ? 26 : 54, p = [], once = 0, W, O;
    function boy() { O = Math.min(2, devicePixelRatio || 1); W = c.clientWidth; c.width = W * O; c.height = c.clientHeight * O; }
    for (var i = 0; i < N; i++) p.push({ x: Math.random(), y: Math.random(), r: .8 + Math.pow(Math.random(), 3) * 7, f: Math.random() * 6, h: .5 + Math.random() });
    boy(); addEventListener("resize", boy);
    var sonY = scrollY, hiz = 0;
    requestAnimationFrame(function don(t) {
      requestAnimationFrame(don);
      var dt = Math.min(.05, (t - once) / 1000 || 0); once = t;
      hiz += ((scrollY - sonY) - hiz) * .2; sonY = scrollY;
      x.clearRect(0, 0, c.width, c.height);
      var gor = Math.min(1, Math.max(0, d - .6)); if (!gor) return;
      var kab = Math.max(0, 1 - d / 26), h = c.clientHeight;
      p.forEach(function (b, i) {
        var kabarcik = i / N < kab;
        b.y -= (kabarcik ? (.05 + b.r * .018) : -.012) * b.h * dt + hiz / h * (.25 + b.r * .05); b.y = (b.y % 1.1 + 1.1) % 1.1;
        var px = (b.x * W + Math.sin(t / 900 + b.f) * b.r * 2) * O, py = (b.y - .05) * h * O;
        x.beginPath(); x.arc(px, py, (kabarcik ? b.r : 1.1) * O, 0, 6.3);
        if (kabarcik) { x.strokeStyle = "rgba(255,255,255," + .55 * gor + ")"; x.lineWidth = O; x.stroke(); x.beginPath(); x.arc(px - b.r * .3 * O, py - b.r * .35 * O, b.r * .22 * O, 0, 6.3); x.fillStyle = "rgba(255,255,255," + .8 * gor + ")"; x.fill(); }
        else { x.fillStyle = "rgba(210,235,255," + .5 * gor + ")"; x.fill(); }
      });
    });
  }
  document.querySelector("form").addEventListener("submit", function (e) {
    e.preventDefault(); var f = new FormData(e.target);
    window.ornekMesaj("Merhaba, " + f.get("k") + " kişi için " + f.get("t") + " teknesinde yer ayırmak istiyorum.\nDalış: " + f.get("d"));
  });
})();
