// OFICE örnek görünümü: ekran seçimi, yörünge düğümleri ve kat listesi. Veriler uydurmadır, hiçbir yere bağlanmaz.
(function () {
  "use strict";
  var $ = function (s, k) { return (k || document).querySelector(s); };
  var az = matchMedia("(prefers-reduced-motion: reduce)").matches;
  var DURUM = { live: "Çalışıyor", ok: "Hazır", wait: "Sinyal bekleniyor", idle: "Boşta" };

  var KATLAR = [
    { k: "K1", ad: "CEO ve Üst Yönetim", not: "Kurucu, CEO'lar ve Genel Müdür" },
    { k: "K2", ad: "Operasyon", not: "Proje koordinasyonu ve iş akışı" },
    { k: "K3", ad: "Mühendislik", not: "Yazılım, test ve altyapı" },
    { k: "K4", ad: "Kreatif Stüdyo", not: "Tasarım, görsel üretim ve video" },
    { k: "K5", ad: "Pazarlama ve Büyüme", not: "Kampanya ve sosyal medya" },
    { k: "K7", ad: "Araştırma", not: "Pazar ve rakip analizi" }
  ];
  var KISILER = [
    { id: "claude", ad: "Claude", kisa: "C", rol: "AI CEO · Yazılım ve Mühendislik", kat: "K1", d: "live", is: "Haftalık yol haritasını gözden geçiriyor" },
    { id: "gpt", ad: "ChatGPT", kisa: "G", rol: "AI CEO · Strateji ve Operasyon", kat: "K1", d: "ok", is: "Boşta, hazır" },
    { id: "gm", ad: "Genel Müdür", kisa: "GM", rol: "Mesajları görevlere çevirir", kat: "K1", d: "ok", is: "Boşta, hazır" },
    { id: "ops", ad: "Operasyon Direktörü", kisa: "OD", rol: "Operasyon", kat: "K2", d: "wait", is: "Onay bekliyor" },
    { id: "plan", ad: "Planlama Uzmanı", kisa: "PU", rol: "Operasyon", kat: "K2", d: "live", is: "Yeni dönem çalışma planı şablonu" },
    { id: "eng", ad: "Mühendislik Direktörü", kisa: "MD", rol: "Mühendislik", kat: "K3", d: "live", is: "Çözüm ekranında yükleme süresini kısaltıyor" },
    { id: "fe", ad: "Arayüz Geliştirici", kisa: "AG", rol: "Mühendislik", kat: "K3", d: "live", is: "Randevu takvimini telefona uyarlıyor" },
    { id: "qa", ad: "Test Uzmanı", kisa: "TU", rol: "Mühendislik", kat: "K3", d: "idle", is: "Sıradaki görevi bekliyor" },
    { id: "cre", ad: "Kreatif Direktör", kisa: "KD", rol: "Kreatif Stüdyo", kat: "K4", d: "ok", is: "Bir işi incelemeye gönderdi" },
    { id: "mot", ad: "Hareket Tasarımcısı", kisa: "HT", rol: "Kreatif Stüdyo", kat: "K4", d: "live", is: "Koleksiyon vitrini için açılış hareketi" },
    { id: "mkt", ad: "Büyüme Direktörü", kisa: "BD", rol: "Pazarlama ve Büyüme", kat: "K5", d: "idle", is: "Sıradaki görevi bekliyor" },
    { id: "soc", ad: "Sosyal Medya Uzmanı", kisa: "SM", rol: "Pazarlama ve Büyüme", kat: "K5", d: "wait", is: "Metin taslağı için sinyal bekleniyor" },
    { id: "res", ad: "Araştırma Analisti", kisa: "AA", rol: "Araştırma", kat: "K7", d: "idle", is: "Son görevi bitirdi" }
  ];
  var DEPT = [
    { id: "d2", ad: "Operasyon", kat: "K2" }, { id: "d3", ad: "Mühendislik", kat: "K3" }, { id: "d4", ad: "Kreatif", kat: "K4" },
    { id: "d5", ad: "Pazarlama", kat: "K5" }, { id: "d7", ad: "Araştırma", kat: "K7" }
  ];
  var PROJELER = [
    { id: "p1", ad: "CASE DE LUEVRA", kisa: "CL", ekip: "Kreatif Direktör, Hareket Tasarımcısı", acik: 2, d: "live" },
    { id: "p2", ad: "ÇİZ HOCAM", kisa: "ÇH", ekip: "Mühendislik Direktörü, Arayüz Geliştirici", acik: 1, d: "live" },
    { id: "p3", ad: "ROVETA", kisa: "RV", ekip: "Operasyon Direktörü, Planlama Uzmanı", acik: 1, d: "live" },
    { id: "p4", ad: "KAROLIVIA", kisa: "KR", ekip: "Büyüme Direktörü, Sosyal Medya Uzmanı", acik: 1, d: "wait" },
    { id: "p5", ad: "KATS", kisa: "KT", ekip: "Mühendislik Direktörü, Test Uzmanı", acik: 2, d: "live" }
  ];

  // Ekran seçimi
  var sekmeler = [].slice.call(document.querySelectorAll(".of-nav [role=tab]"));
  function sec(b) {
    sekmeler.forEach(function (x) {
      var on = x === b; x.setAttribute("aria-selected", on ? "true" : "false"); x.tabIndex = on ? 0 : -1;
      document.getElementById(x.getAttribute("aria-controls")).hidden = !on;
    });
  }
  sekmeler.forEach(function (b, i) {
    b.addEventListener("click", function () { sec(b); });
    b.addEventListener("keydown", function (e) {
      var y = e.key === "ArrowDown" || e.key === "ArrowRight" ? 1 : e.key === "ArrowUp" || e.key === "ArrowLeft" ? -1 : 0;
      if (!y) return; e.preventDefault(); var n = sekmeler[(i + y + sekmeler.length) % sekmeler.length]; sec(n); n.focus();
    });
  });

  // Çekmece
  var bos = $("#cekmece-bos"), detay = $("#cekmece-detay");
  function goster(o) {
    bos.hidden = true; detay.hidden = false;
    $("#cd-yer").innerHTML = "<b>" + o.yer[0] + "</b>" + o.yer[1];
    $("#cd-ad").textContent = o.ad; $("#cd-rol").textContent = o.rol;
    var d = $("#cd-durum"); d.innerHTML = '<span class="dot dot-' + o.d + '"></span>' + DURUM[o.d];
    $("#cd-bilgi").innerHTML = o.bilgi.map(function (b) { return "<div><dt>" + b[0] + "</dt><dd>" + b[1] + "</dd></div>"; }).join("");
    document.querySelectorAll(".secili").forEach(function (x) { x.classList.remove("secili"); });
    document.querySelectorAll('[data-id="' + o.id + '"]').forEach(function (x) { x.classList.add("secili"); });
  }
  function kisiAc(k) {
    var kat = KATLAR.filter(function (x) { return x.k === k.kat; })[0];
    goster({ id: k.id, ad: k.ad, rol: k.rol, d: k.d, yer: [k.kat, " · " + kat.ad], bilgi: [["Şu an", k.is], ["Ortam", "Örnek veri"]] });
  }

  // Yörünge
  var NS = "http://www.w3.org/2000/svg", g = $("#dugumler");
  function el(t, a) { var e = document.createElementNS(NS, t); for (var k in a) e.setAttribute(k, a[k]); return e; }
  function dugum(x, y, r, sinif, yazi, alt, d, id, ac) {
    var n = el("g", { "class": "dugum " + sinif, tabindex: "0", role: "button", "data-id": id, "aria-label": alt + ", " + DURUM[d] });
    n.appendChild(el("circle", { "class": "d", cx: x, cy: y, r: r }));
    var t = el("text", { "class": "k", x: x, y: y + 4 }); t.textContent = yazi; n.appendChild(t);
    n.appendChild(el("circle", { "class": "s s-" + d, cx: x + r * .72, cy: y - r * .72, r: 4.5 }));
    var l = el("text", { x: x, y: y + r + 14 }); l.textContent = alt; n.appendChild(l);
    n.addEventListener("click", ac);
    n.addEventListener("keydown", function (e) { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); ac(); } });
    g.appendChild(n);
  }
  function halka(liste, r, bas, cb) {
    liste.forEach(function (o, i) {
      var a = bas + i * (Math.PI * 2 / liste.length), x = 320 + Math.cos(a) * r, y = 320 + Math.sin(a) * r;
      cb(o, Math.round(x), Math.round(y));
    });
  }
  halka(KISILER.slice(0, 3), 108, -Math.PI / 2 + Math.PI / 3, function (k, x, y) { dugum(x, y, 20, "yonetim", k.kisa, k.ad, k.d, k.id, function () { kisiAc(k); }); });
  halka(DEPT, 190, -Math.PI / 2 + Math.PI / 5, function (dp, x, y) {
    var ek = KISILER.filter(function (k) { return k.kat === dp.kat; });
    var d = ek.some(function (k) { return k.d === "live"; }) ? "live" : ek.some(function (k) { return k.d === "wait"; }) ? "wait" : "idle";
    dugum(x, y, 22, "dept", dp.kat, dp.ad, d, dp.id, function () {
      goster({ id: dp.id, ad: dp.ad, rol: ek.length + " çalışan", d: d, yer: [dp.kat, " · Departman"], bilgi: ek.map(function (k) { return [k.ad, DURUM[k.d]]; }) });
    });
  });
  halka(PROJELER, 272, -Math.PI / 2 + Math.PI / 5, function (p, x, y) {
    dugum(x, y, 24, "proje", p.kisa, p.ad, p.d, p.id, function () {
      goster({ id: p.id, ad: p.ad, rol: "Proje odası · K8", d: p.d, yer: ["K8", " · Proje katı"], bilgi: [["Ekip", p.ekip], ["Açık görev", String(p.acik)]] });
    });
  });

  // Kat listesi
  var ol = $("#katlar");
  KATLAR.forEach(function (kat) {
    var li = document.createElement("li"); li.className = "of-kat";
    var kisiler = KISILER.filter(function (k) { return k.kat === kat.k; });
    li.innerHTML = '<div class="of-kat-ad"><span>' + kat.k.replace("K", "") + '</span><div><b>' + kat.ad + '</b><small>' + kat.not + '</small></div></div><div class="of-kat-oda"></div>';
    var oda = li.querySelector(".of-kat-oda");
    kisiler.forEach(function (k) {
      var b = document.createElement("button"); b.type = "button"; b.className = "kisi"; b.setAttribute("data-id", k.id);
      b.innerHTML = "<i>" + k.kisa + "</i><span><b>" + k.ad + '</b><small><span class="dot dot-' + k.d + '"></span>' + DURUM[k.d] + "</small></span>";
      b.addEventListener("click", function () { kisiAc(k); });
      oda.appendChild(b);
    });
    ol.appendChild(li);
  });
})();
