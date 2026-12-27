// Düğün ve davet sitesi örneği: zarf açılır, düğüne kalan süre sayılır, takvime eklenir,
// katılım mesajı hazırlanır. Örnekte hiçbir yere mesaj gönderilmez. Başka kütüphane yok.
(function () {
  "use strict";
  var az = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var $ = function (id) { return document.getElementById(id); };
  // Örnek tarih: 12 Haziran 2027 Cumartesi 19.00, Türkiye saati (UTC+3)
  var TARIH = new Date("2027-06-12T19:00:00+03:00");

  /* --- Zarf --- */
  var zarf = $("zarf"), dv = $("davetiye");
  function ac() {
    if (document.body.classList.contains("z-acik")) { dv.scrollIntoView({ behavior: az ? "auto" : "smooth", block: "start" }); return; }
    document.body.classList.add("z-acik");
    zarf.setAttribute("aria-expanded", "true");
    dv.hidden = false;
    setTimeout(function () {
      dv.classList.add("goster");
      dv.scrollIntoView({ behavior: az ? "auto" : "smooth", block: "start" });
      dv.focus({ preventScroll: true });
    }, az ? 0 : 1500);
  }
  if (zarf && dv) zarf.addEventListener("click", ac);

  /* --- Geri sayım --- */
  var hucre = {};
  document.querySelectorAll("[data-s]").forEach(function (b) { hucre[b.dataset.s] = b; });
  function say() {
    var ms = Math.max(0, TARIH - Date.now()), s = Math.floor(ms / 1000);
    var v = { g: Math.floor(s / 86400), s: Math.floor(s / 3600) % 24, d: Math.floor(s / 60) % 60, n: s % 60 };
    for (var k in v) { var t = String(v[k]).padStart(k === "g" ? 1 : 2, "0"); if (hucre[k] && hucre[k].textContent !== t) hucre[k].textContent = t; }
    var sy = $("sayac"); if (sy) sy.setAttribute("aria-label", "Düğüne " + v.g + " gün " + v.s + " saat kaldı");
  }
  say(); setInterval(say, 1000);

  /* --- Takvime ekle: örnek etkinliği .ics dosyası olarak indirir --- */
  var takvim = $("takvim");
  if (takvim) takvim.addEventListener("click", function () {
    var bas = TARIH.toISOString().replace(/[-:]/g, "").replace(/\.\d{3}/, ""), bit = new Date(TARIH.getTime() + 6 * 3600e3).toISOString().replace(/[-:]/g, "").replace(/\.\d{3}/, "");
    var ics = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//VITRUDIO//Ornek davet//TR", "BEGIN:VEVENT", "UID:ornek-davet@vitrudio.com", "DTSTAMP:" + bas, "DTSTART:" + bas, "DTEND:" + bit,
      "SUMMARY:Deniz & Arda düğünü (örnek)", "LOCATION:Örnek Bahçe\\, Örnek Mahallesi", "DESCRIPTION:VİTRUDİO örnek davetiyesi. İsimler ve yer uydurmadır.", "END:VEVENT", "END:VCALENDAR"].join("\r\n");
    var url = URL.createObjectURL(new Blob([ics], { type: "text/calendar;charset=utf-8" }));
    var a = document.createElement("a"); a.href = url; a.download = "deniz-arda-dugun-ornek.ics";
    document.body.appendChild(a); a.click(); a.remove();
    setTimeout(function () { URL.revokeObjectURL(url); }, 4000);
  });
  var yol = $("yol"), yolNot = $("yol-not");
  if (yol && yolNot) yol.addEventListener("click", function () { yolNot.hidden = false; });

  /* --- Katılım --- */
  var form = $("lcv"), kisi = $("kisi"), kisiAlan = $("kisi-alan"), on = $("onizleme"), mesaj = $("mesaj");
  var n = 2;
  function gelir() { var r = form.querySelector('input[name="gel"]:checked'); return !r || r.value === "evet"; }
  function guncelle() { kisiAlan.classList.toggle("kapali", !gelir()); kisi.textContent = String(n); }
  if (form) {
    form.querySelectorAll("[data-kisi]").forEach(function (b) {
      b.addEventListener("click", function () { n = Math.max(1, Math.min(6, n + Number(b.dataset.kisi))); guncelle(); });
    });
    form.querySelectorAll('input[name="gel"]').forEach(function (r) { r.addEventListener("change", guncelle); });
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var ad = ($("lcv-ad").value || "").trim() || "Ben";
      mesaj.textContent = gelir()
        ? "Merhaba Deniz ve Arda,\n" + ad + " olarak düğününüze " + n + " kişi geliyoruz. Şimdiden tebrikler!"
        : "Merhaba Deniz ve Arda,\n" + ad + " olarak düğününüze maalesef gelemiyorum. Mutluluklar dilerim!";
      on.hidden = false;
      requestAnimationFrame(function () { requestAnimationFrame(function () { on.classList.add("goster"); }); });
      on.scrollIntoView({ behavior: az ? "auto" : "smooth", block: "nearest" });
    });
    guncelle();
  }
})();
