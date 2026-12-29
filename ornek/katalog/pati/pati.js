// Saat ziyaretçinin saatidir. Işık imleci izler, dokunmatikte kendi gezinir; kaydırınca kedi tümüyle aydınlanır, zemin sabaha döner.
(function () {
  var az = matchMedia("(prefers-reduced-motion:reduce)").matches, dar = matchMedia("(max-width:700px)").matches;
  var gece = document.querySelector(".gece"), foto = document.querySelector(".foto"), tum = document.querySelector(".tum"), nobet = document.querySelector(".nobet"), t = document.querySelector("time");
  function saat() { var d = new Date(), s = ("0" + d.getHours()).slice(-2), k = ("0" + d.getMinutes()).slice(-2); t.textContent = s + "." + k; t.setAttribute("datetime", s + ":" + k); }
  saat(); setInterval(saat, 10000);
  var x = 58, y = 40, hx = x, hy = y, elde = 0, gor = true;
  gece.addEventListener("pointermove", function (e) { var r = foto.getBoundingClientRect(); hx = (e.clientX - r.left) / r.width * 100; hy = (e.clientY - r.top) / r.height * 100; elde = performance.now(); });
  function p() { return Math.min(1, Math.max(0, scrollY / (gece.offsetHeight - innerHeight || 1))); }
  function ciz(z) {
    if (gor) {
      if (!elde || z - elde > 3500) { var a = az ? 1 : z / 2300, m = dar ? 58 : 72; hx = m + Math.sin(a) * (dar ? 26 : 17); hy = 52 + Math.sin(a * .73 + 1) * 24; }
      x += (hx - x) * .08; y += (hy - y) * .08; var k = p();
      tum.style.setProperty("--x", x.toFixed(2) + "%"); tum.style.setProperty("--y", y.toFixed(2) + "%"); tum.style.setProperty("--r", (dar ? 27 : 17) + k * k * 130);
    }
    requestAnimationFrame(ciz);
  }
  new IntersectionObserver(function (e) { gor = e[0].isIntersecting; }).observe(gece); requestAnimationFrame(ciz);
  // gece siyahı > lacivert > şafak
  var R = [[5, 6, 8], [12, 20, 40], [42, 58, 102], [98, 80, 116], [164, 94, 82]];
  function gok() { var r = nobet.getBoundingClientRect(), k = Math.min(1, Math.max(0, (innerHeight * 1.5 - r.top) / (r.height + innerHeight * .5))) * 3.999, i = Math.floor(k), f = k - i, a = R[i], b = R[i + 1]; document.body.style.setProperty("--zemin", "rgb(" + a.map(function (v, n) { return Math.round(v + (b[n] - v) * f); }) + ")"); }
  addEventListener("scroll", gok, { passive: true }); gok();
  var c = document.querySelector(".cevap"), secili = document.querySelector(".sec button");
  document.querySelectorAll(".sec button").forEach(function (b) { b.addEventListener("click", function () {
    secili.setAttribute("aria-pressed", false); secili = b; b.setAttribute("aria-pressed", true);
    c.setAttribute("data-hal", b.getAttribute("data-hal")); c.querySelector(".bas").textContent = b.getAttribute("data-bas"); c.querySelector(".not").textContent = b.getAttribute("data-not");
  }); });
  c.querySelector(".yaz").addEventListener("click", function () { window.ornekMesaj("Merhaba, bir şey danışacağım. Durum: " + secili.textContent.toLocaleLowerCase("tr") + ". Ne yapmalıyız?"); });
})();
