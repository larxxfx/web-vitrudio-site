// Örnek sayfaların küçük etkileşimleri. Başka kütüphane yok.
(function () {
  var az = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  // Buket: düğmeye basınca çiçekler açar, mektup görünür.
  var ac = document.querySelector("[data-buket-ac]");
  if (ac) ac.addEventListener("click", function () {
    document.body.classList.add("acik");
    ac.setAttribute("aria-expanded", "true");
    var m = document.getElementById("mektup"); if (m) m.focus();
  });

  // Sürpriz: düğmeye basınca yıldızlar saçılır.
  var s = document.querySelector("[data-surpriz]");
  if (s) s.addEventListener("click", function () {
    document.body.classList.add("acik");
    if (az) return;
    var kutu = document.querySelector(".yildizlar");
    for (var i = 0; i < 28; i++) {
      var y = document.createElement("i");
      y.style.left = Math.random() * 100 + "%";
      y.style.animationDelay = Math.random() * 0.6 + "s";
      y.style.setProperty("--x", (Math.random() * 160 - 80) + "px");
      kutu.appendChild(y);
    }
  });

  // 3B galeri: parmakla ya da fareyle sürükleyince döner, oklarla da döner.
  var halka = document.querySelector(".halka");
  if (halka) {
    var n = halka.children.length, aci = 0, basla = null, ilk = 0;
    function ciz() { halka.style.transform = "translateZ(var(--r-eksi)) rotateY(" + aci + "deg)"; }
    var sahne = halka.parentElement;
    sahne.addEventListener("pointerdown", function (e) { basla = e.clientX; ilk = aci; sahne.setPointerCapture(e.pointerId); halka.style.transition = "none"; });
    sahne.addEventListener("pointermove", function (e) { if (basla === null) return; aci = ilk + (e.clientX - basla) * 0.35; ciz(); });
    function birak() { if (basla === null) return; basla = null; var adim = 360 / n; aci = Math.round(aci / adim) * adim; halka.style.transition = ""; ciz(); }
    sahne.addEventListener("pointerup", birak); sahne.addEventListener("pointercancel", birak);
    document.querySelectorAll("[data-dondur]").forEach(function (b) {
      b.addEventListener("click", function () { aci += (+b.getAttribute("data-dondur")) * 360 / n; ciz(); });
    });
    ciz();
  }

  // Kişisel panel: tarih ve yapılacaklar (yalnızca bu cihazda, hiçbir yere gönderilmez).
  var tarih = document.querySelector("[data-tarih]");
  if (tarih) tarih.textContent = new Date().toLocaleDateString("tr-TR", { weekday: "long", day: "numeric", month: "long" });
  var ANAHTAR = "vitrudio-ornek-panel", kayit = {};
  try { kayit = JSON.parse(localStorage.getItem(ANAHTAR)) || {}; } catch (e) {} // gizli sekmede depolama kapalı olabilir
  document.querySelectorAll(".liste input").forEach(function (k, i) {
    function isle() { k.closest("li").classList.toggle("bitti", k.checked); }
    k.checked = !!kayit[i];
    isle();
    k.addEventListener("change", function () {
      kayit[i] = k.checked;
      isle();
      try { localStorage.setItem(ANAHTAR, JSON.stringify(kayit)); } catch (e) {}
    });
  });
})();
