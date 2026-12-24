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

  // Açılıştaki tablet ve telefon ekranları işleri sırayla gösterir.
  // Az hareket isteyenlerde ve sekme arka plandayken durur; fareyle üstüne gelince bekler.
  document.querySelectorAll("[data-donen]").forEach(function (kutu) {
    var resimler = kutu.querySelectorAll("img");
    if (!resimler.length) return;
    if (!kutu.querySelector("img.on")) resimler[0].classList.add("on");
    if (azHareket || resimler.length < 2) return;
    var sure = +kutu.getAttribute("data-donen") || 5000;
    var gecik = +kutu.getAttribute("data-gecik") || 0;
    var bekle = false;
    var sahne = kutu.closest(".stage") || kutu;
    sahne.addEventListener("mouseenter", function () { bekle = true; });
    sahne.addEventListener("mouseleave", function () { bekle = false; });
    function ilerle() {
      if (bekle || document.hidden) return;
      var simdi = kutu.querySelector("img.on");
      var liste = Array.prototype.slice.call(kutu.querySelectorAll("img"));
      var sonraki = liste[(liste.indexOf(simdi) + 1) % liste.length];
      simdi.classList.remove("on");
      sonraki.classList.add("on");
    }
    setTimeout(function () { setInterval(ilerle, sure); }, gecik);
  });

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
