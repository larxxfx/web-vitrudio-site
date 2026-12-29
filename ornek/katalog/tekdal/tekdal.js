// Tek Dal: haftanın günleri birer şerit, seçilen gün açılır. Dal sayısı değiştikçe demet dizilir.
(function () {
  var gunler = [].slice.call(document.querySelectorAll(".gun")), n = 7, sec, demet = document.querySelector(".demet"), cik = document.querySelector("output"), tut = document.querySelector("[data-tutar]"), ver = document.querySelector(".ver"), hangi = document.querySelector("[data-hangi]");
  function ac(g) { sec = g; gunler.forEach(function (x) { x.setAttribute("aria-pressed", x === g); }); ciz(); }
  function ciz() {
    var d = sec.dataset; while (demet.children.length < n) { demet.appendChild(document.createElement("i")); }
    [].forEach.call(demet.children, function (i, k) {
      // her dal bir şerit: ortadakiler uzun, kenardakiler kısa
      var u = n > 1 ? k / (n - 1) * 2 - 1 : 0; i.hidden = k >= n; i.style.backgroundImage = "url(img/" + d.gun + "-k.webp)";
      i.style.flexGrow = 1; i.style.height = 100 - u * u * 26 - ((k * 5) % 3) * 7 + "%"; i.style.backgroundPosition = 50 + u * 9 + "% " + (44 + ((k * 7) % 5) * 3) + "%";
    });
    cik.textContent = n; hangi.textContent = d.ad.toLocaleLowerCase("tr"); tut.textContent = (n * d.fiyat).toLocaleString("tr-TR") + " TL";
    ver.setAttribute("data-mesaj", "Merhaba, " + d.gunad + " günü için " + n + " dal " + d.ad.toLocaleLowerCase("tr") + " istiyorum. Tutarı " + tut.textContent + " görünüyor, sabah alabilir miyim?");
  }
  gunler.forEach(function (g) { g.addEventListener("click", function () { ac(g); }); if (matchMedia("(hover:hover) and (min-width:801px)").matches) g.addEventListener("mouseenter", function () { ac(g); }); });
  document.querySelectorAll("[data-ekle]").forEach(function (b) { b.addEventListener("click", function () { n = Math.min(21, Math.max(1, n + +b.getAttribute("data-ekle"))); ciz(); }); });
  ac(gunler[(new Date().getDay() + 6) % 7]);
})();
