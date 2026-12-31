(function () {
  "use strict";
  var $ = function (s, k) { return (k || document).querySelector(s); }, $$ = function (s, k) { return [].slice.call((k || document).querySelectorAll(s)); };
  var V = JSON.parse($("[data-veri]").textContent), kok = document.documentElement, govde = document.body;
  var sahne = $(".sahne"), tut = $(".tut"), dusen = $(".dusen"), tel = $(".tel .ters"), sakin = matchMedia("(prefers-reduced-motion: reduce)");
  var BOY = [["Ense", 26], ["Omuz", 42], ["Göğüs", 59], ["Bel", 99]], DUR = [22, 36, 50, 67], EN_AZ = 15, EN_COK = 68;
  var ad = { siyah: "siyah", kestane: "koyu kestane", kahve: "sıcak kahve", kizil: "kızıl", bakir: "bakır", bal: "bal", kullu: "küllü sarı", platin: "platin" };
  var bakim = {
    siyah: "Sekiz haftada bir dip yeter.", kestane: "Yedi haftada bir dip yeter.", kahve: "Altı haftada bir dip ister.",
    kizil: "Kızıl çabuk solar, dört haftada bir cila ister.", bakir: "Bakır çabuk solar, beş haftada bir cila ister.",
    bal: "Sekiz haftada bir tonlama yeter.", kullu: "Haftada bir mor şampuan, altı haftada bir tonlama ister.", platin: "Dört haftada bir dip ister, bakımı en çok olan renk budur."
  };
  var simdiAd = { 0: "siyah boyalı", 3: "koyu kahve", 5: "kumral", 8: "sarı" }, gurAd = ["ince telli", "orta gür", "çok gür"], GUR = [0.9, 1, 1.15];
  var d = { boy: 50, islem: "balyaj", renk: "bakir", simdi: 3, gur: 1 };

  var bin = function (n) { return String(n).replace(/\B(?=(\d{3})+$)/g, "."); };
  var bolge = function (b) { for (var i = 0; i < 4; i++) if (b <= BOY[i][1]) return i; return 3; };
  function sure(a, b) {
    var s = function (x) { return Math.floor(x / 60) + (x % 60 ? ",5" : ""); };
    if (b < 60 || a % 30 || b % 30 || (a < 60 && a !== b)) return a === b ? a + " dk" : a + " ile " + b + " dk";
    return a === b ? s(a) + " saat" : s(a) + " ile " + s(b) + " saat";
  }
  function renkIsi() {
    if (d.islem === "kesim" || d.islem === "fon" || d.islem === "bakim") return { m: "Bu işlem renginizi değiştirmez. Tutamın rengi yalnız fikir versin.", ek: 0, dk: 0 };
    var r = V.renk[d.renk], fark = r.t - d.simdi, A = r.a, c = bakim[d.renk];
    if (d.islem === "dip") return { m: "Dipler boylardaki tona eşlenir. " + (fark > 4 ? "Diplerde " + fark + " ton açma gerekir, iki saati bulur. " : "") + c, ek: 0, dk: 0 };
    if (d.simdi === 0 && fark > 1) return { m: "Siyah boya önce sökülür, sonra " + (fark > 6 ? "azar azar açılır. En az üç seans sürer" : "açılır. İki seans sürer") + ", yazan fiyat bir seans içindir. " + c, ek: 0.12, dk: 30, seans: 1 };
    if (fark <= -3) return { m: "Açma gerekmez. Açık saç koyu rengi bırakmasın diye önce ara ton sürülür, tek seans yeter. " + c, ek: 0, dk: 0 };
    if (fark <= 0) return { m: "Açma gerekmez, tek seans yeter. " + c, ek: 0, dk: 0 };
    if (fark <= 2) return { m: A + " için " + (fark === 1 ? "bir ton" : "iki ton") + " açmak yeter, onu boyanın kendisi yapar. Tek seans. " + c, ek: 0, dk: 0 };
    if (fark <= 4) return { m: A + " için " + (fark === 3 ? "üç" : "dört") + " ton açılır, aynı gün tonlanır. Tek seans yeter. " + c, ek: d.islem === "boya" ? 0.2 : 0, dk: d.islem === "boya" ? 60 : 0 };
    if (fark <= 6) return { m: A + " için " + (fark === 5 ? "beş" : "altı") + " ton açmak gerekir. Üç hafta arayla iki seans, yazan fiyat bir seans içindir. " + c, ek: d.islem === "boya" ? 0.2 : 0, dk: d.islem === "boya" ? 60 : 0, seans: 1 };
    return { m: A + " için yedi ton açmak gerekir. Üç seansa böleriz, yazan fiyat bir seans içindir. " + c, ek: d.islem === "boya" ? 0.2 : 0, dk: d.islem === "boya" ? 60 : 0, seans: 1 };
  }
  var SAAT = { 0: [660, 1080], 2: [600, 1170], 3: [600, 1170], 4: [600, 1170], 5: [600, 1170], 6: [540, 1200] }, GUN = ["pazar", "pazartesi", "salı", "çarşamba", "perşembe", "cuma", "cumartesi"];
  var ss = function (m) { return ("0" + Math.floor(m / 60)).slice(-2) + "." + ("0" + m % 60).slice(-2); };
  function gunBul(dk) { // bu işin sığdığı ilk gün
    var t = new Date(), s = t.getHours() * 60 + t.getMinutes();
    for (var i = 0; i < 8; i++) { var g = (t.getDay() + i) % 7, a = SAAT[g]; if (a && (i || s + 60 <= a[1] - dk)) return { i: i, g: g, son: Math.floor((a[1] - dk) / 30) * 30 }; }
  }
  var duyurZ;
  function yaz() {
    var i = bolge(d.boy), I = V.islem[d.islem], q = renkIsi(), k = GUR[d.gur] * (1 + q.ek), yuv = function (x) { return Math.round(x / 50) * 50; };
    var a = yuv(I.f[i][0] * k), b = yuv(I.f[i][1] * k), dk = d.gur === 2 && I.d[i][1] >= 60 ? 30 : 0, s1 = I.d[i][0] + q.dk, s2 = I.d[i][1] + q.dk + dk;
    var renkli = !(d.islem === "kesim" || d.islem === "fon" || d.islem === "bakim"), is = (renkli ? ad[d.renk] + " " : "") + I.k, boy = BOY[i][0].toLocaleLowerCase("tr") + " boyu";
    $(".ne").textContent = BOY[i][0] + " boyu, " + is;
    $(".fiyat").innerHTML = "<span>" + bin(a) + " ile</span> <span>" + bin(b) + " TL</span>";
    $(".sure").textContent = sure(s1, s2) + (q.seans ? ", bir seans" : "");
    $(".renk-is").textContent = q.m;
    var g = gunBul(s2), ne = g.i === 0 ? "bugün" : g.i === 1 ? "yarın" : GUN[g.g] + " günü";
    $(".baslangic").textContent = "Bu işe " + ne + " en geç " + ss(g.son) + "’da başlayabiliriz.".replace("’da", ek(ss(g.son)));
    var m = "Merhaba, " + boy + " (" + d.boy + " cm), " + gurAd[d.gur] + " saçım var" + (renkli ? ", şu an " + simdiAd[d.simdi] : "") + ". " + (renkli ? V.renk[d.renk].a + " (" + V.renk[d.renk].k + ") " + I.k : I.a) + " düşünüyorum. Sitede " + sure(s1, s2) + ", " + bin(a) + " ile " + bin(b) + " TL yazıyor. " + ne.charAt(0).toLocaleUpperCase("tr") + ne.slice(1) + " için yer var mı?";
    $(".detay .d").setAttribute("data-mesaj", m); $("[data-son]").setAttribute("data-mesaj", m);
    $$(".islem li").forEach(function (li) { $("em", li).textContent = bin(yuv(V.islem[$("input", li).value].f[i][0] * GUR[d.gur])); });
    $$(".cizelge [data-b]").forEach(function (e) { var v = +e.getAttribute("data-b") === i; if (e.tagName === "BUTTON") e.setAttribute("aria-pressed", v); else e.classList.toggle("sec", v); });
    $("b", tut).textContent = d.boy; tut.setAttribute("aria-valuenow", d.boy); tut.setAttribute("aria-valuetext", d.boy + " santim, " + boy);
    clearTimeout(duyurZ); duyurZ = setTimeout(function () { $("[data-duyur]").textContent = BOY[i][0] + " boyu, " + is + ": " + sure(s1, s2) + ", " + bin(a) + " ile " + bin(b) + " TL"; }, 700);
  }
  function ek(s) { var x = s.slice(-2) === "30" ? "da" : { "09": "da", "10": "da", "11": "de", "12": "de", "13": "te", "14": "te", "15": "te", "16": "da", "17": "de", "18": "de", "19": "da" }[s.slice(0, 2)] || "da"; return "’" + x; }

  // ---- kesim: kısalınca kesilen parça düşer, uzayınca tutam uzar
  var koy = function (ad, x) { kok.style.setProperty(ad, x); };
  function parca(ust, alt) { // ust ile alt cm arasındaki parça
    var t = $(".ters", dusen); t.textContent = ""; var g = $("img.on", tel).cloneNode(); g.alt = ""; g.removeAttribute("fetchpriority"); t.appendChild(g);
    koy("--b2", ust); koy("--e", alt); dusen.classList.remove("dus"); dusen.hidden = false;
  }
  var dusZ;
  function birak() { clearTimeout(dusZ); if (sakin.matches) { dusen.hidden = true; return; } void dusen.offsetWidth; dusen.classList.add("dus"); dusZ = setTimeout(function () { dusen.hidden = true; dusen.classList.remove("dus"); }, 1150); }
  function anlik(f) { sahne.classList.add("anlik"); f(); void sahne.offsetWidth; requestAnimationFrame(function () { sahne.classList.remove("anlik"); }); }
  function boyla(b) {
    b = Math.max(EN_AZ, Math.min(EN_COK, Math.round(b))); var o = d.boy; if (b === o) return; d.boy = b;
    if (o - b > 2) { anlik(function () { koy("--b", b); parca(b, o); }); birak(); } else koy("--b", b);
    yaz();
  }
  window.tutamBoy = boyla;
  var s = null;
  tut.addEventListener("pointerdown", function (e) {
    if (e.button) return; e.preventDefault(); tut.focus({ preventScroll: true }); tut.setPointerCapture(e.pointerId); clearTimeout(dusZ); dusen.hidden = true;
    s = { y: e.clientY, b: d.boy, cm: sahne.offsetHeight / 86 }; sahne.classList.add("anlik");
  });
  tut.addEventListener("pointermove", function (e) {
    if (!s) return; var b = Math.max(EN_AZ, Math.min(EN_COK, s.b + (e.clientY - s.y) / s.cm)), y = Math.round(b);
    koy("--b", b.toFixed(2)); if (b < s.b - 0.3) { if (dusen.hidden) parca(b, s.b); koy("--b2", b.toFixed(2)); } else dusen.hidden = true;
    if (y !== d.boy) { d.boy = y; yaz(); }
  });
  function bitir() { if (!s) return; koy("--b", d.boy); if (!dusen.hidden) { koy("--b2", d.boy); birak(); } s = null; requestAnimationFrame(function () { sahne.classList.remove("anlik"); }); }
  tut.addEventListener("pointerup", bitir); tut.addEventListener("pointercancel", bitir);
  tut.addEventListener("keydown", function (e) {
    var k = { ArrowDown: 1, ArrowRight: 1, ArrowUp: -1, ArrowLeft: -1, PageDown: 10, PageUp: -10 }[e.key];
    if (k) { e.preventDefault(); boyla(d.boy + k); } else if (e.key === "Home") { e.preventDefault(); boyla(EN_AZ); } else if (e.key === "End") { e.preventDefault(); boyla(EN_COK); }
  });
  sahne.addEventListener("click", function (e) { if (e.target.closest(".tut")) return; var r = sahne.getBoundingClientRect(); boyla((e.clientY - r.top) / r.height * 86 - 10); });

  // ---- renk
  function boya(r) {
    if (r === d.renk) return; d.renk = r; yaz();
    var y = new Image(); y.width = 720; y.height = 1548; y.alt = "Çelik askıya tutturulmuş " + ad[r] + " saç tutamı"; y.sizes = "(max-width:560px) 280px, 46svh"; y.srcset = "sac-" + r + "-k.webp 480w, sac-" + r + ".webp 720w"; y.src = "sac-" + r + ".webp"; y.style.opacity = 0;
    var bitti = function () {
      if (d.renk !== r) return; govde.setAttribute("data-renk", r); var e = $$("img", tel); tel.appendChild(y); void y.offsetWidth; y.style.opacity = 1; e.forEach(function (x) { x.classList.remove("on"); }); y.className = "on";
      setTimeout(function () { e.forEach(function (x) { x.remove(); }); }, 760); var t = $("meta[name=theme-color]"); t.content = getComputedStyle(govde).getPropertyValue("--zemin").trim();
    };
    (y.decode ? y.decode() : Promise.resolve()).then(bitti, bitti);
  }
  document.addEventListener("change", function (e) {
    var t = e.target;
    if (t.name === "islem") { d.islem = t.value; yaz(); } else if (t.name === "renk") boya(t.value);
    else if (t.name === "simdi") { d.simdi = +t.value; yaz(); } else if (t.name === "gur") { d.gur = +t.value; koy("--g", [0.86, 1, 1.13][d.gur]); yaz(); }
  });
  $$("thead [data-b]").forEach(function (b) { b.addEventListener("click", function () { boyla(DUR[+b.getAttribute("data-b")]); }); });
  // öbür renkler boşta iner, dokununca beklenmez
  window.addEventListener("load", function () { setTimeout(function () { var k = innerWidth <= 560 && devicePixelRatio < 2; if (navigator.connection && navigator.connection.saveData) return; Object.keys(ad).forEach(function (r) { if (r !== d.renk) { var y = new Image(); y.sizes = "(max-width:560px) 280px, 46svh"; y.srcset = "sac-" + r + "-k.webp 480w, sac-" + r + ".webp 720w"; } }); }, 1500); });

  // ---- bugün
  (function () {
    var t = new Date(), g = t.getDay(), s = t.getHours() * 60 + t.getMinutes(), a = SAAT[g], x, e = function (m) { return ss(m) + ek(ss(m)); };
    if (a && s >= a[0] && s < a[1]) x = "Şu an açığız, bugün " + ss(a[1]) + (a[1] === 1080 ? "’e" : a[1] === 1200 ? "’ye" : "’a") + " kadar buradayız.";
    else if (a && s < a[0]) x = "Bugün " + e(a[0]) + " açıyoruz."; else { var n = 1; while (!SAAT[(g + n) % 7]) n++; x = (a ? "Bugünlük kapattık, " : "Pazartesileri kapalıyız, ") + (n === 1 ? "yarın " : GUN[(g + n) % 7] + " günü ") + e(SAAT[(g + n) % 7][0]) + " açıyoruz."; }
    $("[data-durum]").textContent = x;
    $$(".saat div")[g === 0 ? 2 : g === 1 ? 3 : g === 6 ? 1 : 0].classList.add("bugun");
    var ac = a && s < a[1] ? 0 : 1; while (!SAAT[(g + ac) % 7]) ac++; var h = (g + ac) % 7, soz = ac === 0 ? "Bugün" : ac === 1 ? "Yarın" : GUN[h].charAt(0).toLocaleUpperCase("tr") + GUN[h].slice(1) + " günü";
    $$(".ekip li").forEach(function (l) { if (l.getAttribute("data-gun").indexOf(h) > -1) { var p = $(".gun", l), b = document.createElement("strong"); b.textContent = soz + " salonda. "; p.insertBefore(b, p.firstChild); } });
  })();
  yaz();
  // açılışta uzun tutam bir kez kesilir
  if (!sakin.matches && !scrollY) { d.boy = 66; anlik(function () { koy("--b", 66); }); var bas = function () { if (d.boy === 66 && !s) boyla(50); }; yaz(); setTimeout(bas, 900); }
})();
