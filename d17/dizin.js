// Academy ana sayfası, Dizin açılışı: üstteki arama Son yayınlar listesini süzer. Süzgecin kendisi evren.js içindedir. Kütüphane yok.
(function () {
  var ust = document.getElementById("dz-q"), arsiv = document.getElementById("son-yayinlar");
  if (!ust || !arsiv) return;
  var az = matchMedia("(prefers-reduced-motion: reduce)");
  var alt = document.getElementById("ar-q"), liste = arsiv.querySelector(".ar-liste"), dahasi = arsiv.querySelector("[data-dahasi]");
  var sayac = document.querySelector("[data-dz-sayac]"), acik = false;
  function hepsi(s, k) { return [].slice.call((k || document).querySelectorAll(s)); }
  function yenile() {
    var q = alt.value.trim(), kd = arsiv.querySelector("[data-kat][aria-pressed=true]"), suzulu = !!(q || (kd && kd.getAttribute("data-kat")));
    var n = hepsi("[data-ara]:not([hidden])", liste).length;
    sayac.textContent = q ? (n ? n + " sonuç bulundu, aşağıda listelendi" : "Bu sözcükle bir içerik bulunamadı. Başka bir sözcük deneyin.") : "";
    liste.classList.toggle("onde", !suzulu); liste.classList.toggle("kisa", !acik && !suzulu); dahasi.hidden = acik || suzulu;
  }
  ust.addEventListener("input", function () {
    if (alt.value === ust.value) return;
    alt.value = ust.value;
    var t = arsiv.querySelector('[data-kat=""]');
    if (t && t.getAttribute("aria-pressed") !== "true") t.click();
    alt.dispatchEvent(new Event("input", { bubbles: true }));
  });
  alt.addEventListener("input", function () { ust.value = alt.value; });
  alt.addEventListener("input", yenile);
  arsiv.addEventListener("click", function (e) { if (e.target.closest("[data-kat],[data-temizle]")) { ust.value = alt.value; yenile(); } });
  dahasi.addEventListener("click", function () {
    var ilk = hepsi("li", liste).filter(function (l) { return !l.offsetParent && !l.classList.contains("one-tekrar"); })[0];
    acik = true; yenile(); if (ilk) ilk.querySelector("a").focus({ preventScroll: true });
  });
  function git() { document.getElementById("ar-bas").focus({ preventScroll: true }); arsiv.scrollIntoView({ behavior: az.matches ? "auto" : "smooth" }); }
  alt.addEventListener("keydown", function (e) { if (e.key === "Enter") alt.blur(); });
  ust.addEventListener("keydown", function (e) { if (e.key === "Enter") { e.preventDefault(); git(); } });
  document.querySelector(".dz-ara [data-git]").addEventListener("click", git);
  function ilk() { ust.value = alt.value; yenile(); }
  ilk(); addEventListener("pageshow", ilk);
})();
