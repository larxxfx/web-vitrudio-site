// Köşe Boks: torba gerçekten sallanır. İlk yumrukla 30 saniyelik raunt başlar, yumruklar sayılır.
(function () {
  var t = document.querySelector(".torba"), dev = document.querySelector(".dev"), sa = document.querySelector("[data-saat]"), sy = document.querySelector("[data-say]"), son = document.querySelector(".son"), ring = document.querySelector(".ring");
  var a = .05, h = 0, e = 0, n = 0, bas = 0, once = 0, durdu = 0, acik = true, sinir = innerWidth < 760 ? .24 : .4, az = matchMedia("(prefers-reduced-motion:reduce)").matches;
  function yaz(s) { sa.textContent = "0:" + (s < 10 ? "0" : "") + s; }
  function vur(x, y) {
    if (son.classList.contains("acik")) return; var r = ring.getBoundingClientRect(), yon = x < r.left + r.width / 2 ? -1 : 1; if (x == null) yon = n % 2 ? 1 : -1;
    h += yon * Math.max(0, 1.1 - Math.max(0, a * yon) / sinir * 1.3); e = 1; n++; sy.textContent = n; if (!bas) bas = performance.now();
    if (!az && x != null) { var p = document.createElement("div"), k = ring.getBoundingClientRect(); p.className = "parla"; p.style.left = x - k.left + "px"; p.style.top = y - k.top + "px"; for (var i = 0; i < 9; i++) { var c = document.createElement("i"); c.style.transform = "rotate(" + i * 40 + "deg) translateY(16px)"; p.appendChild(c); } ring.appendChild(p); setTimeout(function () { p.remove(); }, 320); }
  }
  // torba sallanıp parmaktan kaçsa da ortadaki alana vurmak sayılır; kaydırma yumruk değildir
  var bas0 = {};
  function alan(o) { var r = ring.getBoundingClientRect(); return !o.target.closest(".son,.ust") && Math.abs(o.clientX - r.left - r.width / 2) < Math.max(130, r.width * .24); }
  ring.addEventListener("pointerdown", function (o) { if (!alan(o)) return; if (o.pointerType === "mouse") { vur(o.clientX, o.clientY); return; } bas0[o.pointerId] = [o.clientX, o.clientY]; });
  ring.addEventListener("pointerup", function (o) { var b = bas0[o.pointerId]; delete bas0[o.pointerId]; if (b && Math.abs(b[0] - o.clientX) + Math.abs(b[1] - o.clientY) < 16) vur(o.clientX, o.clientY); });
  ring.addEventListener("pointercancel", function (o) { delete bas0[o.pointerId]; });
  t.addEventListener("keydown", function (o) { if (o.key === " " || o.key === "Enter") { o.preventDefault(); if (!o.repeat) vur(null); } });
  window.vur = function (yon) { var r = t.getBoundingClientRect(); vur(r.left + r.width * (yon > 0 ? .3 : .7), r.top + r.height * .72); };
  function bitir() { bas = 0; son.querySelector("[data-sonuc]").textContent = n + " yumruk"; son.querySelector("[data-yorum]").textContent = n < 40 ? "Isınma sayılır. Gelin, kolunuzu birlikte açalım." : n < 110 ? "Fena değil. Torba sizi hatırlayacak." : "Torba şikâyetçi. Sizi ringe bekliyoruz."; son.querySelector("[data-mesaj]").setAttribute("data-mesaj", "Merhaba, sitedeki torbaya 30 saniyede " + n + " yumruk attım. Ücretsiz deneme dersine gelmek istiyorum."); son.classList.add("acik", "bekle"); son.querySelector("h2").focus({ preventScroll: true }); setTimeout(function () { son.classList.remove("bekle"); }, 1000); }
  son.querySelector("[data-yine]").addEventListener("click", function () { if (son.classList.contains("bekle")) return; son.classList.remove("acik"); n = 0; sy.textContent = 0; yaz(30); t.focus({ preventScroll: true }); });
  function kare(z) {
    requestAnimationFrame(kare); var d = Math.min(.032, (z - once) / 1000 || .016); once = z; if (!acik) return;
    if (!az) { for (var i = 0; i < 4; i++) { h += (-9.2 * a - .85 * h) * d / 4; a += h * d / 4; } a = Math.max(-sinir, Math.min(sinir, a)); e *= Math.pow(.002, d); t.style.transform = "rotate(" + a + "rad) scale(" + (1 + e * .035) + "," + (1 - e * .02) + ")"; dev.style.transform = "translate(" + -a * 120 + "px," + e * 10 + "px) rotate(" + -a * 6 + "deg)"; }
    if (bas) { var s = 30 - Math.floor((z - bas) / 1000); if (s <= 0) { yaz(0); bitir(); } else yaz(Math.min(30, s)); }
  }
  if ("IntersectionObserver" in window) new IntersectionObserver(function (l) { var g = l[0].isIntersecting; if (!g && acik) durdu = performance.now(); if (g && !acik && bas && durdu) bas += performance.now() - durdu; acik = g; }).observe(ring);
  requestAnimationFrame(kare);
})();

// Alt satır: ziyaretçinin saatine göre salondaki sıradaki ders.
(function () {
  var D = [[1, 420, "Sabahçılar"], [3, 420, "Sabahçılar"], [5, 420, "Sabahçılar"], [2, 1140, "İlk eldiven"], [4, 1140, "İlk eldiven"], [1, 1230, "Kadınlar ringi"], [3, 1230, "Kadınlar ringi"], [6, 660, "Çırak sınıfı"]];
  var G = ["pazar", "pazartesi", "salı", "çarşamba", "perşembe", "cuma", "cumartesi"], n = new Date(), s = n.getDay() * 1440 + n.getHours() * 60 + n.getMinutes(), en = null;
  D.forEach(function (d) { var f = (d[0] * 1440 + d[1] - s + 10080) % 10080; if (!en || f < en.f) en = { f: f, d: d }; });
  var fark = (en.d[0] - n.getDay() + 7) % 7, gun = fark === 0 && en.f < 1440 ? "bugün" : fark === 1 ? "yarın" : G[en.d[0]], k = en.d[1];
  document.querySelector("[data-sira]").textContent = "Sıradaki ders: " + en.d[2] + ", " + gun + " " + ("0" + (k / 60 | 0)).slice(-2) + "." + ("0" + k % 60).slice(-2);
})();
