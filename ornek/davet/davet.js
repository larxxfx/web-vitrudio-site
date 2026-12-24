// Örnek düğün davetiyesi: mühür açılır, kart zarftan çıkar, davet kâğıdın üstünde devam eder.
(function () {
  "use strict";
  var D = document, H = D.documentElement, $ = function (s) { return D.querySelector(s); }, IMG = "../img/ornek/davet/";
  var sakin = matchMedia("(prefers-reduced-motion: reduce)").matches, YER = window.DAVET_YER;
  H.classList.add("js", "kilitli"); history.scrollRestoration = "manual"; basa();
  function basa() { scrollTo({ top: 0, behavior: "instant" }); }
  var zarf = $(".zarf"), kare = $(".zarf .kare"), tuval = $(".zarf .tuval"), c = tuval.getContext("2d"), zad = $(".zarf-ad"), muhur = $(".muhur"), kad = $(".kart-ad"), ana = $("#davetiye");
  var dik = matchMedia("(max-aspect-ratio: 1/1)"), dar = matchMedia("(max-width: 760px)"), kutu = null, hangi = "", aciliyor = false, SON = 47;
  ana.inert = true;

  /* Bir yazıyı görseldeki kâğıdın dört köşesine oturtur */
  function oturt(el, w, h, q, gw, gh) {
    var p = q.map(function (a) { return [a[0] * gw, a[1] * gh]; }), x0 = p[0][0], y0 = p[0][1], x1 = p[1][0], y1 = p[1][1], x2 = p[2][0], y2 = p[2][1], x3 = p[3][0], y3 = p[3][1];
    var a1 = x1 - x2, a2 = x3 - x2, a3 = x0 - x1 + x2 - x3, b1 = y1 - y2, b2 = y3 - y2, b3 = y0 - y1 + y2 - y3, t = a1 * b2 - a2 * b1, g = (a3 * b2 - a2 * b3) / t, k = (a1 * b3 - a3 * b1) / t;
    el.style.transform = "matrix3d(" + [(x1 - x0 + g * x1) / w, (y1 - y0 + g * y1) / w, 0, g / w, (x3 - x0 + k * x3) / h, (y3 - y0 + k * y3) / h, 0, k / h, 0, 0, 1, 0, x0, y0, 0, 1].join(",") + ")";
    el.classList.add("hazir");
  }
  function yerles() {
    var y = YER[dik.matches ? "dik" : "yan"], s = $(".sofra-gorsel");
    oturt(zad, 800, 200, y.ad, kare.offsetWidth, kare.offsetHeight);
    muhur.style.left = y.muhur[0] * 100 + "%"; muhur.style.top = y.muhur[1] * 100 + "%";
    if (s.offsetHeight > 50) oturt(kad, 800, 230, YER[dar.matches ? "kartDik" : "kartYan"], s.offsetWidth, s.offsetHeight);
  }
  function hazirla() {
    var h = dik.matches ? "dik" : "yan";
    if (h !== hangi && !aciliyor) { hangi = h; kutu = new Kareler(IMG + "zarf-" + h + ".bin", 16); kutu.coz(0).catch(function () {}); }
    yerles();
  }

  /* Davetlinin adı: ?kime=... ile ya da sayfadaki kutudan */
  function kimeYaz(a) {
    a = (a || "").replace(/\s+/g, " ").trim().slice(0, 24) || "Ayşe ve Mehmet";
    D.querySelectorAll("[data-kime]").forEach(function (e) { e.textContent = a; });
    var b = Math.min(124, 1750 / Math.max(6, a.length)); zad.style.fontSize = b + "px"; kad.style.fontSize = b * 1.08 + "px";
  }
  $("#kime").addEventListener("input", function () { kimeYaz(this.value); });
  $("[data-kime-form]").addEventListener("submit", function (e) { e.preventDefault(); $("#kime").blur(); });
  kimeYaz(new URLSearchParams(location.search).get("kime"));

  /* Zarfın açılması */
  function bitir() {
    aciliyor = false; zarf.classList.add("gitti"); H.classList.remove("kilitli"); ana.inert = false; zarf.inert = true;
    basa(); ana.focus({ preventScroll: true }); yerles();
  }
  function ac() {
    if (aciliyor) return; aciliyor = true; zarf.classList.add("aciliyor");
    if (sakin) { bitir(); return; }
    if (kutu.hata) { hangi = ""; aciliyor = false; hazirla(); aciliyor = true; }
    var i = -1, t0 = 0, HIZ = 21, k = kutu, sonKare = 0, bekci = setTimeout(function () { if (i < 0) { i = SON; bitir(); } }, 12000);
    k.bekle(16).then(function () {
      if (i >= SON) return;
      tuval.width = k.bilgi.w; tuval.height = k.bilgi.h;
      requestAnimationFrame(function tik(t) {
        if (i >= SON) return;
        if (!t0) t0 = sonKare = t;
        if (k.hata || t - sonKare > 5000) { clearTimeout(bekci); bitir(); return; } // kareler gelmezse davetiye yine açılsın
        var h = Math.min(SON - 1, i + 1); for (var n = 0; n < 7; n++) k.al(Math.min(SON - 1, h + n));
        if (t - t0 >= h * 1000 / HIZ) {
          var r = k.al(h);
          if (r) { c.drawImage(r, 0, 0); tuval.style.opacity = 1; i = h; sonKare = t; clearTimeout(bekci); if (t - t0 > (h + 2) * 1000 / HIZ) t0 = t - (h + 1) * 1000 / HIZ; }
        }
        if (i < SON - 1) requestAnimationFrame(tik); else bitir();
      });
    }).catch(function () { clearTimeout(bekci); if (i < SON) bitir(); });
  }
  D.querySelectorAll("[data-ac]").forEach(function (b) { b.addEventListener("click", ac); });
  $("[data-kapat]").addEventListener("click", function () {
    basa();
    zarf.classList.remove("gitti", "aciliyor"); zarf.inert = false; tuval.style.opacity = 0; H.classList.add("kilitli"); ana.inert = true; hazirla(); $(".zarf-alt .dugme").focus({ preventScroll: true });
  });

  /* Geri sayım */
  var GUN = Date.UTC(2027, 5, 12, 16, 0), say = { g: $("[data-g]"), s: $("[data-s]"), d: $("[data-d]"), n: $("[data-n]") };
  function sayac() {
    var f = Math.max(0, Math.floor((GUN - Date.now()) / 1000));
    say.g.textContent = Math.floor(f / 86400); say.s.textContent = Math.floor(f / 3600) % 24; say.d.textContent = Math.floor(f / 60) % 60; say.n.textContent = f % 60;
  }
  sayac(); setInterval(sayac, 1000);

  /* Paylaş ve yol tarifi */
  $("[data-paylas]").addEventListener("click", function () {
    var u = location.href.split("#")[0], s = $("[data-paylas-durum]");
    if (navigator.share) { navigator.share({ title: "Deniz & Arda (örnek davetiye)", url: u }).catch(function () {}); return; }
    (navigator.clipboard ? navigator.clipboard.writeText(u) : Promise.reject()).then(function () { s.textContent = "Bağlantı kopyalandı."; }, function () { s.textContent = "Bağlantıyı adres çubuğundan kopyalayabilirsiniz."; });
  });
  $("[data-yol]").addEventListener("click", function () { $("[data-yol-durum]").textContent = "Bu adres uydurma. Sizin davetiyenizde bu düğme telefonun haritasını açar."; });

  /* Kroki */
  (function () {
    var s = $(".harita"), N = "http://www.w3.org/2000/svg", i;
    function e(ad, o, m) { var x = D.createElementNS(N, ad); for (var a in o) x.setAttribute(a, o[a]); if (m) x.textContent = m; s.appendChild(x); return x; }
    e("path", { class: "deniz", d: "M0 330C70 318 96 366 160 372C232 380 250 432 330 440C420 450 470 470 640 474L640 520L0 520Z" });
    for (i = 1; i < 4; i++) e("path", { class: "kiyi", opacity: .7 - i * .17, d: "M0 330C70 318 96 366 160 372C232 380 250 432 330 440C420 450 470 470 640 474", transform: "translate(" + -i * 9 + " " + i * 13 + ")" });
    var YOLLAR = ["M168 356C210 300 262 306 300 262C340 216 330 150 398 128C440 114 470 132 500 120", "M0 214C90 210 180 250 300 262C420 274 520 330 640 322", "M398 128C396 80 420 40 412 0"];
    YOLLAR.forEach(function (d) { e("path", { class: "yol-k", d: d }); }); YOLLAR.forEach(function (d) { e("path", { class: "yol", d: d }); });
    e("path", { class: "rota", d: YOLLAR[0] });
    var r = 7; function rast() { r = (r * 16807) % 2147483647; return r / 2147483647; }
    var A = []; for (i = 0; i < 90 && A.length < 46; i++) { var x = 440 + rast() * 190, y = 20 + rast() * 250; if (y > 84 && y < 236 && x < 574 || y > 176 && y < 240) continue; if (A.some(function (q) { return Math.hypot(q[0] - x, q[1] - y) < 24; })) continue; A.push([x, y]); }
    for (i = 0; i < 9; i++) A.push([40 + rast() * 240, 40 + rast() * 130]);
    A.sort(function (a, b) { return a[1] - b[1]; }).forEach(function (q) { var b = 8 + rast() * 6; e("ellipse", { class: "golge", cx: q[0] + 6, cy: q[1] + 6, rx: b * 1.15, ry: b * .8 }); e("circle", { class: rast() > .5 ? "agac" : "agac2", cx: q[0], cy: q[1], r: b }); e("circle", { class: "agac", cx: q[0] - b * .3, cy: q[1] - b * .35, r: b * .52, opacity: .75 }); });
    e("rect", { x: 484, y: 98, width: 74, height: 48, rx: 2, fill: "#F7F0E4", stroke: "#5B0F1E", "stroke-width": 2 }); e("path", { d: "M484 122H558M521 98V146", stroke: "#5B0F1E", "stroke-width": 1 });
    e("rect", { x: 146, y: 352, width: 13, height: 58, fill: "#8A6A48" }); e("text", { x: 62, y: 446 }, "İskele, servis kalkışı"); e("text", { class: "buyuk", x: 432, y: 218 }, "Örnek Bahçe"); e("text", { x: 34, y: 205 }, "Sahil yolu");
  })();

  /* LCV: yalnızca bu cihazda */
  var AN = "vitrudio-ornek-lcv", ORNEK = [["Selin ve Barış", 2, "Ekrem'e çekirdek almayı unutmayın, sahnede çok konuşuyor."], ["Halamlar", 5, "Dedemi biz getiriyoruz."], ["Okan", 0, "O hafta yurt dışındayım, gönlüm sizinle."], ["Lise tayfası", 8, "İlk şarkı bizden olsun."]];
  var f = $("[data-lcv]"), say2 = $("[data-say]"), kisi = 2, yanit = null, hata = $("#lhata");
  try { yanit = JSON.parse(localStorage.getItem(AN)); } catch (e) {}
  if (!yanit || typeof yanit.ad !== "string") yanit = null;
  function liste(yeni) {
    var u = $("[data-liste]"), T = ORNEK.slice(), gelen = 0, yok = 0; u.textContent = "";
    if (yanit) T.unshift([yanit.ad, yanit.kisi | 0, yanit.not || ""]);
    T.forEach(function (q, i) {
      var li = D.createElement("li"), b = D.createElement("b"), s = D.createElement("span"); b.textContent = q[0]; s.textContent = q[1] ? q[1] + " kişi" : "Gelemiyor"; li.append(b, s);
      if (q[2]) { var p = D.createElement("p"); p.textContent = q[2]; li.append(p); }
      if (!q[1]) li.className = "yok"; if (yanit && !i) li.classList.add("yeni"); u.append(li); if (q[1]) gelen += q[1]; else yok++;
    });
    $("[data-gelen]").textContent = gelen; $("[data-gelmeyen]").textContent = yok; $("[data-sil]").hidden = !yanit;
    f.querySelector("[type=submit]").textContent = yanit ? "Yanıtı güncelle" : "Yanıtı gönder";
    if (yeni) $(".cift").scrollIntoView({ behavior: sakin ? "auto" : "smooth", block: "center" });
  }
  function kisiYaz(n) { kisi = Math.max(1, Math.min(10, n)); say2.textContent = kisi; }
  $("[data-az]").addEventListener("click", function () { kisiYaz(kisi - 1); }); $("[data-cok]").addEventListener("click", function () { kisiYaz(kisi + 1); });
  f.addEventListener("change", function () { $("[data-kisi]").hidden = f.g.value === "hayir"; });
  f.addEventListener("submit", function (e) {
    e.preventDefault(); var ad = f.ad.value.trim();
    if (!ad) { hata.textContent = "Listeye ekleyebilmemiz için adınızı yazın."; f.ad.setAttribute("aria-invalid", "true"); f.ad.focus(); return; }
    hata.textContent = ""; f.ad.removeAttribute("aria-invalid");
    yanit = { ad: ad, kisi: f.g.value === "evet" ? kisi : 0, not: f.not.value.trim() };
    try { localStorage.setItem(AN, JSON.stringify(yanit)); } catch (x) {}
    liste(true);
  });
  $("[data-sil]").addEventListener("click", function () { yanit = null; try { localStorage.removeItem(AN); } catch (x) {} liste(); f.ad.focus(); });
  liste();

  dik.addEventListener("change", hazirla); addEventListener("resize", yerles); addEventListener("load", yerles);
  $(".sofra-gorsel img").addEventListener("load", yerles); hazirla();
})();
