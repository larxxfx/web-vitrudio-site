// Telefon menüsü ve kaydırınca beliren öğeler. Başka kütüphane yok.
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
