// Düğün ve davet sitesi örneği: zarf açılır, düğüne kalan süre sayılır, takvime eklenir,
// katılım mesajı hazırlanır. Örnekte hiçbir yere mesaj gönderilmez. Başka kütüphane yok.
(function () {
  "use strict";
  var az = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var $ = function (id) { return document.getElementById(id); };
  // Örnek tarih: 12 Haziran 2027 Cumartesi 19.00, Türkiye saati (UTC+3)
  var TARIH = new Date("2027-06-12T19:00:00+03:00");

  /* --- Zarf: Blender'da çizilen 47 kare oynar (kare.js); kart ekranı kaplayınca davetiye altından gelir --- */
  var zarf = $("zarf"), dv = $("davetiye"), alan = $("zarf-alan"), tuval = $("z-tuval"), G = document.body, SON = 46, aciliyor = false, kutu = null, hangi = "";
  var dik = window.matchMedia("(max-aspect-ratio: 1/1)");
  function yukle() {
    var h = dik.matches ? "dik" : "yan";
    if (aciliyor || (h === hangi && kutu && !kutu.hata)) return;
    hangi = h; kutu = new Kareler("../img/ornek/davet/zarf-" + h + ".bin?v=2", 14); kutu.coz(0).catch(function () {});
  }
  function goster(hizli) {
    aciliyor = false; dv.hidden = false; scrollTo({ top: 0, behavior: "instant" });
    G.classList.add("z-gitti"); alan.inert = true;
    requestAnimationFrame(function () { dv.classList.add("goster"); dv.focus({ preventScroll: true }); });
    setTimeout(function () { if (G.classList.contains("z-gitti")) alan.hidden = true; }, hizli ? 0 : 900);
  }
  function ac() {
    if (aciliyor || G.classList.contains("z-gitti")) return;
    yukle(); aciliyor = true; G.classList.add("z-acik"); zarf.setAttribute("aria-expanded", "true");
    if (az || !window.Kareler) { goster(true); return; }
    var c = tuval.getContext("2d"), k = kutu, i = -1, t0 = 0, son = performance.now(), HIZ = 20;
    k.bekle(8).then(function () {
      requestAnimationFrame(function tik(t) {
        if (!G.classList.contains("z-acik")) return;
        if (!t0) t0 = son = t;
        if (k.hata || t - son > 5000) { if (aciliyor) goster(); return; }   // kareler gelmezse davetiye yine açılsın
        var h = i + 1; for (var n = 0; n < 7 && h + n <= SON; n++) k.al(h + n);
        if (t - t0 >= h * 1000 / HIZ) {
          var r = k.al(h);
          if (r) {
            if (tuval.width !== r.width) { tuval.width = r.width; tuval.height = r.height; }
            c.drawImage(r, 0, 0); tuval.classList.add("var"); i = h; son = t;
            var gec = t - t0 - h * 1000 / HIZ; if (gec > 100) t0 += gec;
          }
        }
        if (i >= SON - 5 && !G.classList.contains("z-gitti")) goster();   // son kareler sürerken davetiye altından belirir
        if (i < SON && !alan.hidden) requestAnimationFrame(tik);
      });
    }).catch(function () { goster(); });
  }
  if (zarf && dv && alan) {
    if (window.Kareler) { yukle(); if (dik.addEventListener) dik.addEventListener("change", yukle); }
    zarf.addEventListener("click", ac);
    alan.addEventListener("click", function (e) { if (e.target !== zarf) ac(); });
    $("yeniden").addEventListener("click", function () {
      scrollTo({ top: 0, behavior: "instant" }); alan.hidden = false; alan.inert = false; dv.classList.remove("goster"); dv.hidden = true;
      G.classList.remove("z-gitti", "z-acik"); tuval.classList.remove("var"); zarf.setAttribute("aria-expanded", "false"); yukle(); zarf.focus({ preventScroll: true });
    });
  }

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

  /* --- Sofra kartındaki yazı, çizimdeki kartın dört köşesine oturur --- */
  var sofra = document.querySelector(".sofra"), sad = document.querySelector(".sofra-ad"), dar = window.matchMedia("(max-width: 860px)");
  function oturt() {
    if (!sofra || !sofra.offsetHeight) return;
    var q = dar.matches ? [[0.321, 0.4484], [0.6754, 0.4399], [0.6788, 0.5344], [0.3247, 0.5429]] : [[0.3444, 0.4299], [0.6526, 0.4184], [0.6555, 0.5467], [0.3476, 0.5583]], w = 800, h = 230;
    var p = q.map(function (a) { return [a[0] * sofra.offsetWidth, a[1] * sofra.offsetHeight]; });
    var a1 = p[1][0] - p[2][0], a2 = p[3][0] - p[2][0], a3 = p[0][0] - p[1][0] + p[2][0] - p[3][0], b1 = p[1][1] - p[2][1], b2 = p[3][1] - p[2][1], b3 = p[0][1] - p[1][1] + p[2][1] - p[3][1], t = a1 * b2 - a2 * b1, g = (a3 * b2 - a2 * b3) / t, k = (a1 * b3 - a3 * b1) / t;
    sad.style.transform = "matrix3d(" + [(p[1][0] - p[0][0] + g * p[1][0]) / w, (p[1][1] - p[0][1] + g * p[1][1]) / w, 0, g / w, (p[3][0] - p[0][0] + k * p[3][0]) / h, (p[3][1] - p[0][1] + k * p[3][1]) / h, 0, k / h, 0, 0, 1, 0, p[0][0], p[0][1], 0, 1].join(",") + ")";
    sad.classList.add("hazir");
  }
  if (sofra && "ResizeObserver" in window) new ResizeObserver(oturt).observe(sofra);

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
      var ad = ($("lcv-ad").value || "").trim();
      mesaj.textContent = gelir()
        ? "Merhaba Deniz ve Arda,\n" + (ad ? "Ben " + ad + ". " : "") + "Düğününüze " + (n > 1 ? n + " kişi geliyoruz." : "geliyorum.") + " Şimdiden tebrikler!"
        : "Merhaba Deniz ve Arda,\n" + (ad ? "Ben " + ad + ". " : "") + "Düğününüze maalesef gelemiyorum. Mutluluklar dilerim!";
      on.hidden = false;
      requestAnimationFrame(function () { requestAnimationFrame(function () { on.classList.add("goster"); }); });
      on.scrollIntoView({ behavior: az ? "auto" : "smooth", block: "nearest" });
    });
    guncelle();
  }
})();
