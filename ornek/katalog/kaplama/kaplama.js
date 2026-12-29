// Renk ve yüzey seçimi. Yeni renk folyo çekilir gibi soldan sağa gelir; adı arabanın arkasına yazılır.
(function () {
  var kok = document.documentElement, az = matchMedia("(prefers-reduced-motion:reduce)").matches;
  var dev = document.querySelector(".dev"), secim = document.querySelector(".secim"), f = document.querySelector("form");
  var sayac = 0, simdi = "#a63f25";
  function acik(h) { var n = parseInt(h.slice(1), 16), l = function (v) { v /= 255; return v <= .03928 ? v / 12.92 : Math.pow((v + .055) / 1.055, 2.4); }; return .2126 * l(n >> 16) + .7152 * l(n >> 8 & 255) + .0722 * l(n & 255) > .2; }
  document.querySelectorAll("[data-renk]").forEach(function (l) { l.querySelector("i").style.setProperty("--r", l.getAttribute("data-renk")); });
  function sigdir() { // yazı ekranı kenardan kenara doldursun
    dev.style.setProperty("--dev", "100px"); var a = document.createRange(); a.selectNodeContents(dev); var g = a.getBoundingClientRect().width;
    var dar = innerWidth < 820 || innerWidth < innerHeight;
    dev.style.setProperty("--dev", Math.min(100 * innerWidth * .955 / g, innerHeight * (dar ? .4 : .78)) + "px");
  }
  function uygula(ilk) {
    var l = f.querySelector("[name=renk]:checked").parentNode, r = l.getAttribute("data-renk"), z = l.getAttribute("data-zemin"), d = f.querySelector("[name=doku]:checked").value, ad = l.querySelector("input").value;
    kok.style.setProperty("--par", { Mat: .1, Saten: .42, Parlak: .95 }[d]);
    kok.style.setProperty("--zemin", z); kok.style.setProperty("--ustu", acik(z) ? "#17120f" : "#fff"); kok.style.setProperty("--ust2", acik(r) ? "#17120f" : "#fff");
    dev.textContent = ad; sigdir();
    secim.textContent = d + " " + ad;
    if (r === simdi) return;
    kok.style.setProperty("--eski", simdi); kok.style.setProperty("--renk", r); simdi = r;
    var no = ++sayac, t0 = 0; if (az) return;
    kok.style.setProperty("--cek", "0%");
    requestAnimationFrame(function kare(t) {
      if (no !== sayac) return; t0 = t0 || t; var k = Math.min(1, (t - t0) / 900), e = k < .5 ? 2 * k * k : 1 - Math.pow(-2 * k + 2, 2) / 2;
      kok.style.setProperty("--cek", (e * 100).toFixed(1) + "%");
      if (k < 1) requestAnimationFrame(kare);
    });
  }
  f.addEventListener("change", function () { uygula(); });
  addEventListener("resize", sigdir); if (document.fonts) document.fonts.ready.then(sigdir);
  uygula(true);
  document.querySelector(".son button").addEventListener("click", function () { window.ornekMesaj("Merhaba, aracımı kaplatmak istiyorum.\nRenk: " + secim.textContent + "\nEn yakın boş gününüz ne zaman?"); });
})();
