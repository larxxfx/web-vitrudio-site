// Virgül: kırmızı virgül rakamların arasında gezer, tutar ve anlamı değişir. Altta dağınık fişler sıraya dizilir.
(function () {
  var R = "1250000".split(""), dar = matchMedia("(max-width:760px)");
  var SOZ = { 1: ["1,25 TL", "Yerde görseniz eğilmezsiniz."], 2: ["12,50 TL", "Çayın yanındaki şeker."], 3: ["125,00 TL", "Bir kahve, biraz da bahşiş."], 4: ["1.250,00 TL", "İki kişilik bir akşam yemeği."], 5: ["12.500,00 TL", "Dükkânın bu ayki elektriği."] };
  var h = document.querySelector(".hesap"), v = document.querySelector(".virgul"), tut = document.querySelector("[data-tutar]"), soz = document.querySelector("[data-soz]"), yer = 4, son = 0, H = [];
  function kur() {
    H.forEach(function (s) { s.remove(); }); H = R.slice(0, dar.matches ? 6 : 7).map(function (c) { var s = document.createElement("span"); s.textContent = c; s.setAttribute("aria-hidden", "true"); h.insertBefore(s, v); return s; });
    son = H.length - 2; v.setAttribute("aria-valuemax", son); koy(Math.min(yer, son));
  }
  function xi(k) { return H[k].offsetLeft + 0; }
  function koy(k) {
    yer = k; v.style.transform = "translateX(" + xi(k) + "px)"; var tam = k;
    H.forEach(function (s, i) { s.classList.toggle("kurus", i >= k); s.classList.toggle("yok", i > k + 1); s.classList.toggle("nokta", i < tam - 1 && (tam - 1 - i) % 3 === 0); });
    tut.textContent = SOZ[k][0]; soz.textContent = SOZ[k][1]; v.setAttribute("aria-valuenow", k); v.setAttribute("aria-valuetext", SOZ[k][0]);
  }
  function en(x) { var b = 1, f = 1e9; for (var k = 1; k <= son; k++) { var d = Math.abs(xi(k) - x); if (d < f) { f = d; b = k; } } return b; }
  var tutuk = false;
  h.addEventListener("pointerdown", function (e) { tutuk = true; v.classList.add("tutuk"); try { h.setPointerCapture(e.pointerId); } catch (x) {} oyna(e); });
  function oyna(e) { if (!tutuk) return; var x = e.clientX - h.getBoundingClientRect().left; x = Math.max(xi(1), Math.min(xi(son), x)); var k = en(x); if (k !== yer) koy(k); v.style.transform = "translateX(" + x + "px) rotate(" + (x - xi(k)) / 12 + "deg)"; }
  h.addEventListener("pointermove", oyna);
  function birak() { if (!tutuk) return; tutuk = false; v.classList.remove("tutuk"); koy(yer); } h.addEventListener("pointerup", birak); h.addEventListener("pointercancel", birak);
  v.addEventListener("keydown", function (e) { var d = e.key === "ArrowRight" || e.key === "ArrowUp" ? 1 : e.key === "ArrowLeft" || e.key === "ArrowDown" ? -1 : 0; if (d) { e.preventDefault(); koy(Math.max(1, Math.min(son, yer + d))); } });
  window.virgulKoy = koy; addEventListener("resize", kur); kur(); if (document.fonts) document.fonts.ready.then(kur);

  var masa = document.querySelector(".masa"), F = [].slice.call(masa.querySelectorAll("li")), P = [].slice.call(masa.querySelectorAll("p")), b = document.querySelector("[data-topla]"), duz = false;
  function diz() {
    var W = masa.clientWidth, H0 = masa.clientHeight, w = F[0].offsetWidth, iki = matchMedia("(max-width:900px)").matches, n = iki ? 2 : 4, ara = (W - n * w) / Math.max(1, n - 1), say = [0, 0, 0, 0], ust = iki ? 510 : 0; ara = Math.min(ara, dar.matches ? ara : 90);
    F.forEach(function (f, i) {
      var g = +f.getAttribute("data-g"), k = say[g]++;
      if (duz) f.style.transform = "translate(" + (g % n) * (w + ara) + "px," + (Math.floor(g / n) * ust + 44 + k * (iki ? 142 : 150)) + "px)";
      else { var a = Math.sin(i * 12.9) * .5 + .5, c = Math.sin(i * 7.3 + 2) * .5 + .5; f.style.transform = "translate(" + a * (W - w) + "px," + c * (H0 - 190) + "px) rotate(" + (Math.sin(i * 5.1) * 38) + "deg)"; }
    });
    P.forEach(function (p, g) { p.style.transform = "translate(" + (g % n) * (w + ara) + "px," + Math.floor(g / n) * ust + "px)"; });
    masa.classList.toggle("duz", duz); b.textContent = duz ? "Yine dağıt" : "Toparla";
  }
  b.addEventListener("click", function () { duz = !duz; diz(); }); addEventListener("resize", diz); diz();
})();
