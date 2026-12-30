// Öğlene Kalmaz: tezgâh, tepsi, haftalık menü. Hiçbir şey göndermez ve kaydetmez.
(function () {
  var D = JSON.parse(document.querySelector("[data-veri]").textContent), Y = D.y, G = D.g;
  var $ = function (s, k) { return (k || document).querySelector(s); }, $$ = function (s, k) { return [].slice.call((k || document).querySelectorAll(s)); };
  var AY = "Ocak Şubat Mart Nisan Mayıs Haziran Temmuz Ağustos Eylül Ekim Kasım Aralık".split(" ");
  var AC = 11 * 60 + 30, KAPA = 15 * 60 + 30, SON = 15 * 60 + 15; // SON: son ayırtma saati
  var TATIL = ["1-1", "23-4", "1-5", "19-5", "15-7", "30-8", "29-10"];
  var az = matchMedia("(prefers-reduced-motion: reduce)");
  var saat = function (d) { return ("0" + Math.floor(d / 60)).slice(-2) + "." + ("0" + d % 60).slice(-2); };
  var tl = function (n) { return String(n).replace(/\B(?=(\d{3})+$)/g, ".") + " TL"; };
  var simdi = function () { return new Date(); }, dk = function (t) { return t.getHours() * 60 + t.getMinutes(); };
  var acikGun = function (t) { return t.getDay() !== 0 && TATIL.indexOf(t.getDate() + "-" + (t.getMonth() + 1)) < 0; };
  var ekle = function (t, n) { return new Date(t.getFullYear(), t.getMonth(), t.getDate() + n); };
  var ayni = function (a, b) { return a.toDateString() === b.toDateString(); };
  var gunu = function (t) { return G[t.getDay() - 1]; };
  // Haftanın her günü için sıradaki açık tarih; bugün satış bittiyse bugünün sırası gelecek haftadadır.
  function tarih(i) {
    var t = simdi(), n;
    for (n = 0; n < 22; n++) { var g = ekle(t, n); if (g.getDay() === i + 1 && acikGun(g) && !(n === 0 && dk(t) >= SON)) return g; }
  }
  function ilk() { var t = simdi(), n; for (n = 0; n < 12; n++) { var g = ekle(t, n); if (acikGun(g) && !(n === 0 && dk(t) >= SON)) return g; } }
  function gunSozu(g) { var t = simdi(); return ayni(g, t) ? "bugün" : ayni(g, ekle(t, 1)) ? "yarın" : gunu(g).a.toLocaleLowerCase("tr") + " günü"; }
  function kisa(g) { return ayni(g, ekle(simdi(), 1)) ? "Yarın" : gunu(g).a; }

  var gun = ilk(), boy = "tam", tepsi = [], SINIR = 6;
  var tz = $("[data-tezgah]"), tb = $("[data-tabaklar]"), sec = $("[data-kacta]"), ses = $("[data-ses]");
  var fiyat = function (k, b) { return b === "az" && Y[k].z ? Y[k].z : Y[k].f; };
  var adi = function (p) { return (p.b === "az" ? "Az " + Y[p.k].a.toLocaleLowerCase("tr") : Y[p.k].a); };
  var bitti = function (k) { var t = simdi(); return ayni(gun, t) && Y[k].b && dk(t) >= Y[k].b; };
  function yineNeZaman(k) { var n; for (n = 1; n < 22; n++) { var g = ekle(simdi(), n); if (acikGun(g) && gunu(g).m.indexOf(k) >= 0) return kisa(g).toLocaleLowerCase("tr"); } }

  function durum() {
    var t = simdi(), d = dk(t), s = $("[data-saat]"), h = $("[data-hal]"), a = acikGun(t);
    s.textContent = ["Pazar", "Pazartesi", "Salı", "Çarşamba", "Perşembe", "Cuma", "Cumartesi"][t.getDay()] + ", " + saat(d);
    var y = ilk(), ya = kisa(y);
    h.textContent = !a ? "Bugün kapalıyız. Tezgâhta " + (ya === "Yarın" ? "yarının" : ya.toLocaleLowerCase("tr") + " gününün") + " yemekleri var."
      : d < AC ? "Yemekler ocakta, 11.30'da açıyoruz."
      : d < KAPA ? "Açığız, 15.30'a kadar."
      : "Bugünlük kapandık. Bu, " + (ya === "Yarın" ? "yarının" : ya.toLocaleLowerCase("tr") + " gününün") + " tezgâhı.";
    document.documentElement.setAttribute("data-acik", a && d >= AC && d < KAPA ? "1" : "0");
  }
  // Sekmeler sıradaki açık günden başlayıp tarih sırasıyla dizilir.
  function sirala() {
    var u = $(".gunler"), L = $$("li", u).map(function (li) { return { li: li, t: tarih(gunNo($("[data-gun]", li))) }; }), eski = L.map(function (x) { return x.li; });
    L.sort(function (a, b) { return a.t - b.t; });
    if (L.some(function (x, i) { return x.li !== eski[i]; })) L.forEach(function (x) { u.appendChild(x.li); });
  }
  function gunNo(b) { return G.map(function (g) { return g.k; }).indexOf(b.getAttribute("data-gun")); }
  function gunler() {
    sirala();
    $$("[data-gun]").forEach(function (b) {
      var i = gunNo(b), g = tarih(i), s = ayni(g, gun); b.setAttribute("aria-pressed", s);
      $("span", b).textContent = ayni(g, simdi()) ? "Bugün" : ayni(g, ekle(simdi(), 1)) ? "Yarın" : g.getDate() + " " + AY[g.getMonth()];
      var h = $('[data-hafta="' + G[i].k + '"]'); h.classList.toggle("secili", s);
    });
  }
  function kuvetler(gir) {
    tz.textContent = "";
    gunu(gun).m.forEach(function (k, i) {
      var y = Y[k], b = bitti(k), li = document.createElement("li"), d = document.createElement("button"), r = b ? "bos" : k;
      d.type = "button"; d.setAttribute("data-y", k); li.className = (b ? "bitti" : y.s ? "sicak" : "") + (gir ? " gir" : ""); li.style.setProperty("--i", i);
      d.innerHTML = '<img src="' + r + '-s.webp" srcset="' + r + "-s.webp 400w, " + r + '.webp 680w" sizes="(max-width:600px) 50vw, (max-width:1000px) 25vw, 19vw" width="400" height="478" alt=""' + (i < 4 ? ' fetchpriority="high"' : "") + '><span class="buhar" aria-hidden="true"><i></i><i></i></span><span class="cubukk"><b></b><em></em></span><span class="kac" hidden></span>';
      li.appendChild(d); tz.appendChild(li);
    });
    etiket();
  }
  function etiket() {
    $$("[data-y]", tz).forEach(function (d) {
      var k = d.getAttribute("data-y"), y = Y[k], b = bitti(k), a = boy === "az" && y.z, n = tepsi.filter(function (p) { return p.k === k; }).length, kc = $(".kac", d), z = b && yineNeZaman(k);
      $("b", d).textContent = (a ? "Az " + y.a.toLocaleLowerCase("tr") : y.a);
      $("em", d).textContent = b ? "Bitti, " + z + " yine var" : tl(fiyat(k, boy));
      kc.hidden = !n; kc.textContent = n;
      d.setAttribute("aria-disabled", b ? "true" : "false");
      d.setAttribute("aria-label", b ? y.a + ", bugün bitti, " + z + " yine var" : (a ? "Az " : "") + y.a + ", " + tl(fiyat(k, boy)) + ", tepsiye koy" + (n ? ". Tepside " + n + " tane var" : ""));
    });
  }
  function saatler() {
    var t = simdi(), bugun = ayni(gun, t), i = AC, eski = sec.value, L = [];
    if (bugun) i = Math.max(AC, Math.ceil((dk(t) + 10) / 15) * 15);
    for (; i <= SON; i += 15) L.push(i);
    if (!L.length) L = [SON];
    sec.textContent = "";
    L.forEach(function (m) { var o = document.createElement("option"); o.value = m; o.textContent = saat(m); sec.appendChild(o); });
    sec.value = L.indexOf(+eski) >= 0 ? eski : L.indexOf(750) >= 0 ? 750 : L[0];
  }
  var EK = { "00": "da", "15": "te", "30": "da", "45": "te" };
  function saatte(m) { // 12.30'da, 12.45'te, 13.00'te, 14.00'te, 12.00'de
    var d = m % 60, h = Math.floor(m / 60);
    return saat(m) + "'" + (d ? EK[d] : { 11: "de", 12: "de", 13: "te", 14: "te", 15: "te" }[h]);
  }
  function hesap() {
    var t = tepsi.reduce(function (a, p) { return a + fiyat(p.k, p.b); }, 0), a = $("[data-ayirt]"), n = tepsi.length;
    $("[data-tutar]").textContent = tl(t); $("[data-adet]").textContent = n ? (gunSozu(gun) === "bugün" ? "Bugün, " : kisa(gun) + ", ") + n + " tabak" : "Tepsi boş";
    document.body.classList.toggle("dolu", n > 0);
    var say = {}, sira = [];
    tepsi.forEach(function (p) { var s = adi(p); if (!say[s]) sira.push(s); say[s] = (say[s] || 0) + 1; });
    a.setAttribute("data-mesaj", n ? "Merhaba, " + gunSozu(gun) + " " + saatte(+sec.value) + " geliyorum, şunları ayırın:\n" + sira.map(function (s) { return say[s] + " " + s.toLocaleLowerCase("tr"); }).join("\n") + "\nToplam " + tl(t)
      : "Merhaba, " + gunSozu(gun) + " " + saatte(+sec.value) + " geleceğim. Tezgâhta neler olacak?");
    etiket();
  }
  function tabakCiz(p) {
    var li = document.createElement("li"), b = document.createElement("button"), i = document.createElement("img");
    b.type = "button"; b.setAttribute("aria-label", adi(p) + ", tepsiden al"); b.title = "Tepsiden al"; i.src = p.k + "-t.webp"; i.width = i.height = 260; i.alt = ""; if (p.b === "az") li.className = "az";
    b.appendChild(i); li.appendChild(b); p.el = li; tb.appendChild(li);
    b.addEventListener("click", function () { var n = tepsi.indexOf(p); if (n < 0) return; tepsi.splice(n, 1); ses.textContent = adi(p) + " tepsiden alındı."; var o = li.nextElementSibling || li.previousElementSibling; li.remove(); hesap(); var h = o ? $("button", o) : $("[data-y]", tz); if (h) h.focus({ preventScroll: true }); });
    return i;
  }
  function koy(k, d) {
    if (bitti(k)) { ses.textContent = Y[k].a + " bugün bitti, " + yineNeZaman(k) + " yine var."; salla(d.parentNode); return; }
    if (tepsi.length >= SINIR) { ses.textContent = "Tepsi doldu. Altı tabak sığıyor."; $("[data-adet]").textContent = "Tepsi doldu, altı tabak sığıyor"; salla($(".tepsi")); return; }
    var p = { k: k, b: boy === "az" && Y[k].z ? "az" : "tam" }; tepsi.push(p); var i = tabakCiz(p); hesap();
    ses.textContent = adi(p) + " tepsiye kondu. Toplam " + $("[data-tutar]").textContent + ".";
    if (az.matches || !i.animate) return;
    var a = $("img", d).getBoundingClientRect(), z = i.getBoundingClientRect(); if (!z.width) return;
    var dx = a.left + a.width / 2 - z.left - z.width / 2, dy = a.top + a.height * .45 - z.top - z.height / 2, s = Math.min(3, a.width * .8 / z.width);
    p.el.classList.add("ucar");
    i.animate([{ transform: "translate(" + dx + "px," + dy + "px) scale(" + s * .55 + ")", opacity: 0 }, { transform: "translate(" + dx + "px," + (dy - 18) + "px) scale(" + s + ")", opacity: 1, offset: .28, easing: "cubic-bezier(.5,0,.2,1)" }, { transform: "translate(0,0) scale(1.05)", opacity: 1, offset: .86 }, { transform: "none", opacity: 1 }], { duration: 760, easing: "ease-out" }).onfinish = function () { p.el.classList.remove("ucar"); };
  }
  function salla(e) { if (!az.matches && e.animate) e.animate([{ transform: "none" }, { transform: "translateX(-5px)" }, { transform: "translateX(4px)" }, { transform: "none" }], { duration: 260 }); }
  function gunSec(g, kay) {
    if (!ayni(g, gun)) {
      gun = g; var m = gunu(g).m, once = tepsi.length;
      tepsi = tepsi.filter(function (p) { if (m.indexOf(p.k) >= 0 && !bitti(p.k)) return true; p.el.remove(); return false; });
      gunler(); saatler(); kuvetler(true); hesap();
      ses.textContent = gunu(g).a + " tezgâhı açıldı." + (tepsi.length < once ? " O gün olmayan yemekler tepsiden çıktı." : "");
    }
    if (kay) { $(".dukkan").scrollIntoView({ behavior: az.matches ? "auto" : "smooth", block: "start" }); $('[data-gun="' + gunu(gun).k + '"]').focus({ preventScroll: true }); }
  }
  tz.addEventListener("click", function (e) { var d = e.target.closest("[data-y]"); if (d) koy(d.getAttribute("data-y"), d); });
  document.addEventListener("click", function (e) {
    var b = e.target.closest("[data-gun],[data-ac],[data-boy]"); if (!b) return;
    if (b.hasAttribute("data-boy")) { boy = b.getAttribute("data-boy"); $$("[data-boy]").forEach(function (x) { x.setAttribute("aria-pressed", x === b); }); etiket(); return; }
    var k = b.getAttribute("data-gun") || b.getAttribute("data-ac"), i = G.map(function (g) { return g.k; }).indexOf(k); gunSec(tarih(i), b.hasAttribute("data-ac"));
  });
  sec.addEventListener("change", hesap);

  // toplu yemek
  var kisi = 15, KB = { 3: 450, 4: 540 };
  function toplu() {
    var c = $("[name=cesit]:checked").value, t = simdi(), n = dk(t) < 16 * 60 ? 1 : 2, g = ekle(t, n);
    while (!acikGun(g)) g = ekle(g, 1);
    var s = ayni(g, ekle(t, 1)) ? "yarın" : g.getDate() + " " + AY[g.getMonth()] + " " + gunu(g).a;
    $("[data-kisi-sayi]").textContent = kisi; $("[data-toplu-tutar]").textContent = tl(kisi * KB[c]);
    $("[data-toplu-gun]").textContent = "Kişi başı " + KB[c] + " TL. En erken " + s + ", 12.00.";
    $("[data-kisi='-1']").disabled = kisi <= 10;
    $("[data-toplu]").setAttribute("data-mesaj", "Merhaba, işyerimize " + s + " saat 12.00'ye " + kisi + " kişilik, " + (c === "3" ? "üç" : "dört") + " çeşit öğle yemeği istiyoruz. " + gunu(g).a + " tezgâhından ne önerirsiniz?");
  }
  $(".hesapla").addEventListener("submit", function (e) { e.preventDefault(); });
  $$("[data-kisi]").forEach(function (b) { b.addEventListener("click", function () { kisi = Math.max(10, Math.min(120, kisi + +b.getAttribute("data-kisi") * (kisi >= 30 && !(kisi === 30 && b.getAttribute("data-kisi") === "-1") ? 5 : 1))); toplu(); }); });
  $$("[name=cesit]").forEach(function (r) { r.addEventListener("change", toplu); });

  function hepsi() { durum(); gunler(); saatler(); kuvetler(false); hesap(); toplu(); }
  hepsi();
  // Dakikada bir bak: saat ilerler, biten küvet boşalır.
  var iz = gunu(gun).m.filter(bitti).join();
  setInterval(function () { durum(); gunler(); var g = ilk(); if (gun < g && !ayni(gun, g)) { gunSec(g); iz = ""; return; } var y = gunu(gun).m.filter(bitti).join(); if (y !== iz) { iz = y; tepsi = tepsi.filter(function (p) { if (!bitti(p.k)) return true; p.el.remove(); return false; }); kuvetler(false); } saatler(); hesap(); toplu(); }, 30000);
  // Tabak görselleri ilk dokunuştan önce hazır olsun
  addEventListener("load", function () { setTimeout(function () { gunu(gun).m.forEach(function (k) { new Image().src = k + "-t.webp"; }); }, 600); });
})();
