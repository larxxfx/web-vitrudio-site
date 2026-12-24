// Kişisel panel örneği. Hiçbir veri bir yere gönderilmez ve hiçbir yerden çekilmez; hepsi örnektir.
(function () {
  "use strict";
  var az = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var $ = function (s, k) { return (k || document).querySelector(s); };
  var $$ = function (s, k) { return Array.prototype.slice.call((k || document).querySelectorAll(s)); };

  /* --- Sekmeler --- */
  var sekmeler = $$(".p-sec [role=tab]");
  function sekme(b, odak) {
    sekmeler.forEach(function (x) {
      var on = x === b;
      x.setAttribute("aria-selected", on ? "true" : "false");
      x.tabIndex = on ? 0 : -1;
      document.getElementById(x.getAttribute("aria-controls")).hidden = !on;
    });
    if (odak) b.focus();
    if (b.id === "t-arlo") kureBoyut();
  }
  sekmeler.forEach(function (b, i) {
    b.addEventListener("click", function () { sekme(b); });
    b.addEventListener("keydown", function (e) {
      if (e.key !== "ArrowRight" && e.key !== "ArrowLeft") return;
      e.preventDefault();
      sekme(sekmeler[(i + (e.key === "ArrowRight" ? 1 : -1) + sekmeler.length) % sekmeler.length], true);
    });
  });

  /* --- Saat ve selam --- */
  var saat = $("#a-saat"), gun = $("#a-gun"), merhaba = $("#a-merhaba");
  function saatYaz() {
    var d = new Date();
    saat.textContent = d.toLocaleTimeString("tr-TR", { hour: "2-digit", minute: "2-digit" });
  }
  var h = new Date().getHours();
  merhaba.textContent = (h < 6 ? "İyi geceler" : h < 12 ? "Günaydın" : h < 18 ? "İyi günler" : "İyi akşamlar") + ", Deniz.";
  gun.textContent = new Date().toLocaleDateString("tr-TR", { weekday: "long", day: "numeric", month: "long" });
  saatYaz(); setInterval(saatYaz, 10000);

  /* --- Hatırlatmalar --- */
  $$(".a-hatir button").forEach(function (b) {
    b.addEventListener("click", function () { b.setAttribute("aria-pressed", b.getAttribute("aria-pressed") === "true" ? "false" : "true"); });
  });

  /* --- Yanıt alanı --- */
  var yanit = $("#a-yanit");
  function soyle(t) {
    yanit.classList.remove("yeni"); void yanit.offsetWidth; yanit.classList.add("yeni");
    yanit.textContent = t;
  }

  /* --- Küre: binlerce noktadan oluşan, dokununca dağılıp yeniden toplanan bulut --- */
  var cv = $("#kure"), ctx = cv.getContext && cv.getContext("2d"), N = 1100, P = [], W = 0, H = 0, dpr = 1;
  for (var i = 0; i < N; i++) {
    var y = 1 - (i / (N - 1)) * 2, r = Math.sqrt(1 - y * y), t = i * 2.39996323;
    P.push({ x: Math.cos(t) * r, y: y, z: Math.sin(t) * r, ox: (Math.random() - .5) * 2, oy: (Math.random() - .5) * 2, oz: (Math.random() - .5) * 2, s: Math.random() });
  }
  var don = 0, dagil = 0, hedefDagil = 0, vurgu = -1, raf = 0, son = 0;
  function kureBoyut() {
    if (!ctx) return;
    var b = cv.getBoundingClientRect(); if (!b.width) return;
    dpr = Math.min(2, window.devicePixelRatio || 1); W = b.width; H = b.height;
    cv.width = W * dpr; cv.height = H * dpr; ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    ciz(performance.now());
  }
  function ciz(t) {
    if (!ctx || !W) return;
    var dt = Math.min(50, t - (son || t)); son = t;
    don += dt * 0.00018;
    dagil += (hedefDagil - dagil) * Math.min(1, dt * 0.004);
    ctx.clearRect(0, 0, W, H);
    var R = Math.min(W, H) * 0.3, cx = W / 2, cy = H / 2, c = Math.cos(don), s = Math.sin(don), nefes = 1 + Math.sin(t * 0.0012) * 0.02;
    var g = ctx.createRadialGradient(cx, cy, 0, cx, cy, R * 1.6);
    g.addColorStop(0, "rgba(98,227,210,.10)"); g.addColorStop(1, "rgba(98,227,210,0)");
    ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
    for (var j = 0; j < N; j++) {
      var p = P[j], k = 1 + dagil * (0.8 + p.s * 1.6);
      var x = (p.x * k + p.ox * dagil * 0.5) * nefes, y = (p.y * k + p.oy * dagil * 0.5) * nefes, z = p.z * k + p.oz * dagil * 0.5;
      var xr = x * c - z * s, zr = x * s + z * c, d = 1 / (1.9 - zr * 0.45);
      var px = cx + xr * R * d * 1.25, py = cy + y * R * d * 1.25, a = 0.25 + (zr + 1) * 0.35;
      var m = (y + 1) / 2;
      ctx.fillStyle = "rgba(" + Math.round(98 + (255 - 98) * m) + "," + Math.round(227 + (180 - 227) * m) + "," + Math.round(210 + (138 - 210) * m) + "," + a.toFixed(2) + ")";
      var bo = (0.6 + (zr + 1) * 0.6) * (vurgu >= 0 && Math.abs(Math.atan2(xr, -y) - (vurgu * 1.2566 - 1.57)) < 0.35 ? 1.8 : 1);
      ctx.fillRect(px, py, bo, bo);
    }
    if (!az) raf = requestAnimationFrame(ciz);
  }
  if (ctx) {
    window.addEventListener("resize", kureBoyut);
    kureBoyut();
    if (az) { setInterval(function () { ciz(performance.now()); }, 1000); }
  }
  $("#kure-dugme").addEventListener("click", function () {
    if (az) { soyle("Buradayım. Bugün üç işin var, ilki saat 10:00'da."); return; }
    hedefDagil = 1.1; soyle("Dinliyorum…");
    setTimeout(function () { hedefDagil = 0; soyle("Buradayım. Bugün üç işin var, ilki saat 10:00'da."); }, 900);
  });
  var dugumBilgi = [
    "Ders: bugün iki konu ve 40 soru, en zayıf konu türev.",
    "Spor: haftada 3 antrenmanın 2'si tamam, sıradaki perşembe.",
    "Mağaza: dün 4 sipariş geldi, 1'i kargoya hazır.",
    "Video: yeni bölümün kurgusu %70, kapak görseli bekliyor.",
    "Ev: akşam alışverişi ve çamaşır listede."
  ];
  $$(".dugum").forEach(function (b) {
    b.addEventListener("click", function () {
      var n = +b.getAttribute("data-d");
      $$(".dugum").forEach(function (x) { x.classList.toggle("on", x === b); });
      vurgu = n; soyle(dugumBilgi[n]);
      if (az) ciz(performance.now());
    });
  });

  /* --- Sistem denetimi: maddeler sırayla yeniden denetlenir --- */
  var dl = $$("#denetim li"), sira = 0;
  if (!az) setInterval(function () {
    var li = dl[sira % dl.length], onceki = li.getAttribute("data-d");
    li.setAttribute("data-d", "calisiyor");
    setTimeout(function () { li.setAttribute("data-d", (sira % 7 === 4) ? "uyari" : "ok"); if (onceki === "uyari") li.setAttribute("data-d", "ok"); }, 1100);
    sira++;
  }, 2200);

  /* --- Yazışma kutusu: hazır örnek yanıtlar --- */
  function cevap(s) {
    var q = s.toLocaleLowerCase("tr-TR");
    if (/hava|yağmur|sıcak|soğuk/.test(q)) return "Bugün 14°, parçalı bulutlu. Akşam için ince bir mont iyi olur.";
    if (/şarkı|müzik|çal/.test(q)) return "Odak listesi açılıyor: sakin piyano, 45 dakika.";
    if (/bugün|plan|ne var|görev/.test(q)) return "10:00 matematik tekrarı, 13:30 kargo teslimi, 19:00 akşam yürüyüşü.";
    if (/merhaba|selam/.test(q)) return "Merhaba! Bugünü birlikte planlayalım mı?";
    return "Bu bir örnek panel. Gerçek sürümde ARLO notlarını, takvimini ve görevlerini burada yanıtlar.";
  }
  var form = $("#a-form"), giris = $("#a-giris");
  form.addEventListener("submit", function (e) {
    e.preventDefault();
    var s = giris.value.trim(); if (!s) { giris.focus(); return; }
    soyle(cevap(s)); giris.value = "";
  });
  $$(".a-kisa button").forEach(function (b) { b.addEventListener("click", function () { soyle(cevap(b.getAttribute("data-soru"))); }); });

  /* --- OFICE: kişiler ve onaylar --- */
  var kisiler = [
    { kat: "Yönetim", ad: "Kurucu", is: "Haftalık hedefleri belirledi, üç onay bekliyor.", y: 40, d: "mesgul" },
    { kat: "Yönetim", ad: "Genel Müdür", is: "Bu haftanın planını ekiplere dağıtıyor.", y: 64, d: "calisiyor" },
    { kat: "Yazılım", ad: "Site ajanı", is: "Fiyat sayfasının yeni düzenini hazırladı, onaya gönderdi.", y: 90, d: "" },
    { kat: "Yazılım", ad: "Test ajanı", is: "Telefon ve tablet görünümünü deniyor.", y: 55, d: "calisiyor" },
    { kat: "Yazılım", ad: "Uygulama ajanı", is: "Yeni hatırlatma ekranının taslağında.", y: 30, d: "calisiyor" },
    { kat: "Pazarlama", ad: "Reklam ajanı", is: "Hafta sonu kampanyası için üç metin önerdi.", y: 75, d: "" },
    { kat: "Pazarlama", ad: "Analiz ajanı", is: "Geçen haftanın ziyaretçi raporunu çıkarıyor.", y: 48, d: "calisiyor" },
    { kat: "İçerik", ad: "Video ajanı", is: "Haftalık video taslağı onay bekliyor.", y: 85, d: "mesgul" },
    { kat: "İçerik", ad: "Metin ajanı", is: "Şu an boşta, yeni iş bekliyor.", y: 0, d: "bos" },
    { kat: "İçerik", ad: "Tasarım ajanı", is: "Kampanya görselini bitirdi, onaya gönderdi.", y: 100, d: "" }
  ];
  var kb = $$(".kisi");
  kb.forEach(function (b) {
    var k = kisiler[+b.getAttribute("data-k")];
    if (k.d) b.classList.add(k.d);
    b.setAttribute("aria-label", k.ad + ", " + k.kat);
    b.addEventListener("click", function () {
      kb.forEach(function (x) { x.classList.toggle("secili", x === b); x.setAttribute("aria-pressed", x === b ? "true" : "false"); });
      $("#od-kat").textContent = k.kat; $("#od-ad").textContent = k.ad; $("#od-is").textContent = k.is;
      $("#od-bar").style.width = k.y + "%"; $("#od-yuzde").textContent = k.y ? "%" + k.y + " tamam" : "Henüz başlamadı";
    });
  });
  var bekleyen = $("#o-bekleyen");
  $$("#onaylar li").forEach(function (li) {
    $$("button", li).forEach(function (b) {
      b.addEventListener("click", function () {
        var evet = b.getAttribute("data-o") === "evet", p = $("p", li);
        p.setAttribute("data-sonuc", evet ? "Onaylandı" : "Reddedildi");
        li.classList.add("tamam"); li.classList.toggle("red", !evet);
        bekleyen.textContent = Math.max(0, $$("#onaylar li:not(.tamam)").length);
      });
    });
  });
})();
