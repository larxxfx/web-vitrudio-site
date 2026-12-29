// Kaydırma yolu beş durak: kapalı ev, çatı, üst kat, zemin, arsa. Duraklar arasında katlar yumuşakça kalkar.
(function () {
  var sahne = document.querySelector(".sahne"), tut = document.querySelector(".tut"), maket = document.querySelector(".maket"), az = matchMedia("(prefers-reduced-motion:reduce)").matches;
  var K = {}; ["arsa", "zemin", "ust", "cati", "on"].forEach(function (k) { K[k] = document.querySelector(".k-" + k); });
  document.querySelectorAll(".et").forEach(function (e) { e.style.left = e.getAttribute("data-x") + "%"; e.style.top = e.getAttribute("data-y") + "%"; });
  //          kapalı  çatı    üst     zemin   arsa   (yükseklikler maket genişliğinin oranı)
  var YOL = { cati: [0, -.13, -.42, -.9, -.95], ust: [0, 0, -.13, -.62, -.8], zemin: [0, 0, 0, 0, -.2], on: [0, 0, 0, 0, 0], arsa: [0, 0, 0, 0, 0] };
  var SOL = { cati: [1, 1, .0, 0, 0], ust: [1, 1, 1, 0, 0], zemin: [1, 1, 1, 1, 1], on: [1, 1, 1, .25, 1], arsa: [1, 1, 1, 1, 1] };
  var OL = [1, 1.02, 1.06, 1.12, .96], AS = [innerWidth < innerHeight ? 13 : 0, 6, 8, -2, 4], simdi = 0, hedef = 0, son = -1;
  function y(t) { return t * t * (3 - 2 * t); }
  function ara(d, p) { var i = Math.min(3, Math.floor(p)), t = p - i; t = y(Math.min(1, Math.max(0, (t - .2) / .6))); return d[i] + (d[i + 1] - d[i]) * t; }
  function olc() { var r = sahne.getBoundingClientRect(); hedef = Math.min(4, Math.max(0, -r.top / (r.height - innerHeight) * 4.35)); }
  function ciz() {
    simdi += (hedef - simdi) * (az ? 1 : .14); if (Math.abs(hedef - simdi) < .0005) simdi = hedef;
    if (simdi !== son) {
      son = simdi;
      for (var k in K) { K[k].style.setProperty("--y", ara(YOL[k], simdi).toFixed(4)); K[k].style.opacity = ara(SOL[k], simdi).toFixed(3); }
      maket.style.setProperty("--ol", ara(OL, simdi).toFixed(4)); maket.style.setProperty("--as", ara(AS, simdi).toFixed(3));
      tut.style.setProperty("--ac", y(Math.min(1, simdi / .8)).toFixed(4));
      var a = Math.round(simdi); if (tut.getAttribute("data-adim") !== String(a)) { tut.setAttribute("data-adim", a); document.querySelectorAll(".kesit button").forEach(function (b, i) { b.setAttribute("aria-current", i + 1 === a); }); }
    }
    requestAnimationFrame(ciz);
  }
  addEventListener("scroll", olc, { passive: true }); addEventListener("resize", olc); olc(); simdi = hedef; ciz();
  document.querySelectorAll("[data-git]").forEach(function (b) { b.addEventListener("click", function () { scrollTo({ top: sahne.offsetTop + (sahne.offsetHeight - innerHeight) * b.getAttribute("data-git") / 4.35, behavior: az ? "auto" : "smooth" }); }); });
  // plan ile tablo birbirini işaretler
  function isaret(n) { document.querySelectorAll("[data-no]").forEach(function (e) { e.classList.toggle("isaret", e.getAttribute("data-no") === n); }); }
  document.querySelectorAll("[data-no]").forEach(function (e) {
    var n = e.getAttribute("data-no");
    e.addEventListener("pointerenter", function () { isaret(n); }); e.addEventListener("click", function () { isaret(n); });
    if (e.tagName === "TR" && !e.querySelector("button")) document.querySelector('.ev[data-no="' + n + '"]').classList.add("dolu");
  });
})();
