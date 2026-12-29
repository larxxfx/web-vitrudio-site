// İğne seçilen bandın üstüne iner; "Plağı çevir" menünün öbür yüzünü getirir. Kol da parmakla sürüklenebilir.
(function () {
  var az = matchMedia("(prefers-reduced-motion:reduce)").matches;
  var pikap = document.querySelector(".pikap"), kol = pikap.querySelector(".kol"), plak = pikap.querySelector(".plak"), halka = pikap.querySelector(".halka"), soz = document.querySelector(".soz");
  var DIS = 142, IC = 60, BANT = (DIS - IC) / 5, yuz = "A", L = 2.473, D = 2.469;
  function aci(r) { r /= 100; return 143.7 - Math.acos((L * L + D * D - r * r) / (2 * L * D)) * 180 / Math.PI; } // yarıçaptan kolun açısı
  for (var i = 0; i < 5; i++) {
    var h = document.createElementNS("http://www.w3.org/2000/svg", "circle"); h.setAttribute("r", DIS - BANT * (i + .5)); h.setAttribute("stroke-width", BANT - 1.5); halka.appendChild(h);
    var a = document.createElementNS("http://www.w3.org/2000/svg", "circle"); a.setAttribute("r", DIS - BANT * (i + 1)); a.setAttribute("class", "ayrac"); halka.appendChild(a);
  }
  var bantlar = halka.querySelectorAll("circle:not(.ayrac)");
  function dugmeler() { return [].slice.call(document.querySelectorAll('[data-yuz="' + yuz + '"] button')); }
  function sec(n) {
    kol.style.setProperty("--k", aci(DIS - BANT * (n + .5)).toFixed(2) + "deg");
    [].forEach.call(bantlar, function (b, i) { b.classList.toggle("sec", i === n); });
    dugmeler().forEach(function (b, i) { b.setAttribute("aria-pressed", i === n); if (i === n) soz.textContent = b.getAttribute("data-soz"); });
  }
  document.querySelectorAll(".parcalar").forEach(function (l) { [].forEach.call(l.querySelectorAll("button"), function (b, i) { b.addEventListener("click", function () { sec(i); }); }); });
  var mesgul = false;
  document.querySelector(".cevir").addEventListener("click", function () {
    if (mesgul) return; mesgul = true; kol.style.setProperty("--k", "101deg"); [].forEach.call(bantlar, function (b) { b.classList.remove("sec"); });
    setTimeout(function () { plak.classList.add("donuyor"); }, az ? 0 : 450);
    setTimeout(function () {
      yuz = yuz === "A" ? "B" : "A";
      document.querySelectorAll("[data-yuz]").forEach(function (l) { l.hidden = l.getAttribute("data-yuz") !== yuz; });
      document.querySelector(".yuz h2").textContent = yuz === "A" ? "A yüzü, gündüz" : "B yüzü, akşam";
      pikap.querySelector(".e3").textContent = yuz; pikap.querySelector(".e4").textContent = yuz === "A" ? "Gündüz" : "Akşam";
      pikap.querySelector(".alt-renk").setAttribute("fill", yuz === "A" ? "#1c7d76" : "#cf3f0c");
    }, az ? 0 : 850);
    setTimeout(function () { plak.classList.remove("donuyor"); }, az ? 0 : 900);
    setTimeout(function () { sec(0); mesgul = false; }, az ? 10 : 1500);
  });
  // Plağa dokununca iğne dokunulan banda gider; parmak kayınca bantlar arasında gezer.
  function dokun(e) {
    var k = plak.getBoundingClientRect(), r = Math.hypot(e.clientX - k.left - k.width / 2, e.clientY - k.top - k.height / 2) / (k.width / 2) * 152;
    if (r < IC - 6 || r > DIS + 6) return false; sec(Math.max(0, Math.min(4, Math.floor((DIS - r) / BANT)))); return true;
  }
  var tut = false;
  plak.style.cursor = "pointer"; plak.style.touchAction = "pan-y";
  plak.addEventListener("pointerdown", function (e) { tut = dokun(e); }); plak.addEventListener("pointermove", function (e) { if (tut) dokun(e); }); addEventListener("pointerup", function () { tut = false; });
  setTimeout(function () { sec(1); }, az ? 0 : 900);
})();
