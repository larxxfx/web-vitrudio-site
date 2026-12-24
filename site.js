// Telefon menüsü, iş vitrini ve kaydırınca beliren öğeler. Başka kütüphane yok.
(function () {
  var dugme = document.querySelector(".menu-dugme");
  var menu = document.getElementById("menu");
  if (dugme && menu) {
    var etiket = dugme.querySelector(".gizli");
    function ayarla(acik) {
      menu.classList.toggle("acik", acik);
      dugme.setAttribute("aria-expanded", acik ? "true" : "false");
      if (etiket) etiket.textContent = acik ? "Menüyü kapat" : "Menüyü aç";
    }
    dugme.addEventListener("click", function () { ayarla(!menu.classList.contains("acik")); });
    menu.addEventListener("click", function (e) { if (e.target.closest("a")) ayarla(false); });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && menu.classList.contains("acik")) { ayarla(false); dugme.focus(); }
    });
    window.matchMedia("(min-width: 821px)").addEventListener("change", function (m) { if (m.matches) ayarla(false); });
  }

  var azHareket = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  // Açılıştaki iş vitrini: parmakla, ok tuşlarıyla ya da düğmelerle kaydırılır.
  // Kendiliğinden ilerler; ziyaretçi bir kez dokunduğu, kaydırdığı ya da tuşa bastığı anda bu tamamen durur.
  // Az hareket isteyenlerde kendiliğinden ilerlemez.
  var kaydir = document.querySelector(".kaydir");
  if (kaydir) {
    var slaytlar = Array.prototype.slice.call(kaydir.querySelectorAll(".slayt"));
    var noktaKutu = document.querySelector(".vitrin-kontrol .noktalar");
    var geri = document.querySelector(".vitrin-kontrol .geri");
    var ileri = document.querySelector(".vitrin-kontrol .ileri");
    var noktalar = [];
    var otomatik = !azHareket && slaytlar.length > 1;
    var zamanlayici = null;
    var simdiki = 0;
    slaytlar.forEach(function (sl, i) {
      var ad = sl.getAttribute("data-ad") || String(i + 1);
      sl.setAttribute("aria-label", (i + 1) + " / " + slaytlar.length + ": " + ad);
      if (!noktaKutu) return;
      var b = document.createElement("button");
      b.type = "button";
      b.setAttribute("role", "tab");
      b.textContent = ad;
      b.addEventListener("click", function () { dur(); git(i); });
      noktaKutu.appendChild(b);
      noktalar.push(b);
    });
    if (slaytlar.length < 2) { var k = document.querySelector(".vitrin-kontrol"); if (k) k.hidden = true; }
    function isaretle(i) {
      simdiki = i;
      noktalar.forEach(function (b, n) {
        b.setAttribute("aria-selected", n === i ? "true" : "false");
        b.tabIndex = n === i ? 0 : -1;
      });
      slaytlar.forEach(function (sl, n) { sl.setAttribute("aria-hidden", n === i ? "false" : "true"); });
    }
    function git(i) {
      i = (i + slaytlar.length) % slaytlar.length;
      kaydir.scrollTo({ left: slaytlar[i].offsetLeft - kaydir.offsetLeft, behavior: azHareket ? "auto" : "smooth" });
      isaretle(i);
    }
    function dur() {
      otomatik = false;
      if (zamanlayici) { clearInterval(zamanlayici); zamanlayici = null; }
    }
    var bekleme = null;
    kaydir.addEventListener("scroll", function () {
      clearTimeout(bekleme);
      bekleme = setTimeout(function () {
        var i = Math.round(kaydir.scrollLeft / kaydir.clientWidth);
        if (i !== simdiki && slaytlar[i]) isaretle(i);
      }, 60);
    }, { passive: true });
    ["pointerdown", "touchstart", "wheel", "keydown"].forEach(function (olay) {
      kaydir.addEventListener(olay, dur, { passive: true });
    });
    kaydir.addEventListener("keydown", function (e) {
      if (e.key === "ArrowRight") { e.preventDefault(); git(simdiki + 1); }
      else if (e.key === "ArrowLeft") { e.preventDefault(); git(simdiki - 1); }
    });
    if (noktaKutu) noktaKutu.addEventListener("keydown", function (e) {
      if (e.key !== "ArrowRight" && e.key !== "ArrowLeft") return;
      e.preventDefault(); dur();
      git(simdiki + (e.key === "ArrowRight" ? 1 : -1));
      if (noktalar[simdiki]) noktalar[simdiki].focus();
    });
    if (geri) geri.addEventListener("click", function () { dur(); git(simdiki - 1); });
    if (ileri) ileri.addEventListener("click", function () { dur(); git(simdiki + 1); });
    isaretle(0);
    if (otomatik) {
      zamanlayici = setInterval(function () {
        if (document.hidden || !otomatik) return;
        var r = kaydir.getBoundingClientRect();
        if (r.bottom < 0 || r.top > window.innerHeight) return;
        git(simdiki + 1);
      }, 6000);
    }
  }

  if (azHareket || !("IntersectionObserver" in window)) return;
  var izle = new IntersectionObserver(function (girdiler) {
    girdiler.forEach(function (g) {
      if (!g.isIntersecting) return;
      g.target.classList.add("belir");
      g.target.classList.remove("bekle");
      izle.unobserve(g.target);
    });
  }, { rootMargin: "0px 0px -8% 0px" });
  // Yalnızca ekranın altında kalanlar gizlenir; ilk görünen kısım hiç kıpırdamaz.
  var alt = window.innerHeight;
  document.querySelectorAll("[data-r]").forEach(function (el) {
    if (el.getBoundingClientRect().top > alt) { el.classList.add("bekle"); izle.observe(el); }
  });
})();
