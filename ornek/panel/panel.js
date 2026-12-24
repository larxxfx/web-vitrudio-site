// Kişisel panel örneği. Her şey bu cihazda kalır; hiçbir yere veri gönderilmez.
(function () {
  "use strict";
  var D = document, $ = function (s) { return D.querySelector(s); }, sakin = matchMedia("(prefers-reduced-motion: reduce)").matches;
  var ALAN = { siparis: ["Siparişler", "#8FB3FF"], atolye: ["Atölye", "#FFB48A"], ev: ["Ev", "#6FDCCB"], kendim: ["Kendim", "#C6A5F2"] };
  // Odaların sırası, çizimdeki yerleriyle aynı (yukarıdan aşağı, soldan sağa).
  var ODA = [["Toplantı odası", "siparis"], ["Kargo masası", "siparis"], ["Atölye", "atolye"], ["Fırın", "atolye"], ["Mutfak", "ev"], ["Salon", "ev"], ["Spor odası", "kendim"], ["Kitaplık", "kendim"]];
  var ILK = [["Kafe Lodos'la 40 fincanı konuş", 0, 0], ["Üç siparişi paketle", 1, 1], ["Seladon sırını dene", 2, 0], ["Fırını boşalt, vazoları diz", 3, 1], ["Pazar listesini yaz", 4, 0], ["Çiçekleri sula", 5, 1], ["Yarım saat yoga", 6, 0], ["Kitaptan 20 sayfa", 7, 0]];
  var GUNDEM = [["09:30", "Fırın açılışı", "Kapak 90 derecenin altında açılır"], ["11:00", "Kafe Lodos görüşmesi", "Logolu fincan, 40 adet"], ["14:30", "Kargo alımı", "Üç paket"], ["17:00", "Çamur atölyesi", "Altı kişi kayıtlı"], ["20:30", "Annemle görüntülü konuşma", "Pasta tarifini sor"]];
  var HAFTA = [75, 50, 100, 25, 90, 0, 40], AN = "vitrudio-ornek-panel-2", k = null, secAlan = null, secOda = null;
  try { k = JSON.parse(localStorage.getItem(AN)); } catch (e) {}
  if (!k || !Array.isArray(k.isler) || !k.isler.every(function (i) { return i && typeof i.m === "string" && ODA[i.o]; })) k = { isler: ILK.map(function (i, n) { return { id: n + 1, m: i[0], o: i[1], b: !!i[2] }; }), odak: 0, gun: "" };
  var bugun = new Date().toDateString(); if (k.gun !== bugun) { k.odak = 0; k.gun = bugun; }
  function sakla() { try { localStorage.setItem(AN, JSON.stringify(k)); } catch (e) {} }

  /* Saat, selam */
  function iki(n) { return (n < 10 ? "0" : "") + n; }
  function saatStr(d) { return iki(d.getHours()) + ":" + iki(d.getMinutes()); }
  function selam() { var s = new Date().getHours(); return s < 6 ? "İyi geceler" : s < 12 ? "Günaydın" : s < 18 ? "İyi günler" : "İyi akşamlar"; }
  function saat() {
    var d = new Date(); $("[data-saat]").textContent = saatStr(d); $("[data-tarih]").textContent = d.toLocaleDateString("tr-TR", { day: "numeric", month: "long", weekday: "long" });
    $("[data-selam]").textContent = selam() + ", Selin"; gundem();
  }

  /* Üstteki ince kayıt */
  var kayit = [];
  function not(m) { kayit.unshift([saatStr(new Date()), m]); kayit = kayit.slice(0, 5); var u = $("[data-kayit]"); u.textContent = ""; kayit.forEach(function (q) { var l = D.createElement("li"), t = D.createElement("time"); t.textContent = q[0]; l.append(t, q[1]); u.append(l); }); }

  /* MİRA konuşur */
  var yaz = 0, soz = $("[data-soz]"), sesli = $("[data-sesli]");
  function de(m, oneri) {
    clearInterval(yaz); if (kure) kure.konus(true); sesli.textContent = m;
    if (sakin) { soz.textContent = m; if (kure) kure.konus(false); } else {
      var i = 0; soz.textContent = "";
      yaz = setInterval(function () { i += 2; soz.textContent = m.slice(0, i); if (i >= m.length) { clearInterval(yaz); if (kure) kure.konus(false); } }, 22);
    }
    var o = $("[data-oneriler]"), odakta = o.contains(D.activeElement); o.textContent = "";
    (oneri || ["Bugün ne var?", $(".panel").dataset.gorunum === "ev" ? "Küreyi göster" : "Evi göster", "25 dk odak"]).forEach(function (x) { var b = D.createElement("button"); b.type = "button"; b.textContent = x; b.addEventListener("click", function () { komut(x); }); o.append(b); });
    if (odakta) o.firstChild.focus({ preventScroll: true });
  }

  /* İşler */
  function acikIs(f) { return k.isler.filter(function (i) { return !i.b && (!f || f(i)); }); }
  function odaIsleri(o) { return k.isler.filter(function (i) { return i.o === o; }); }
  function odaYanik(o) { var l = odaIsleri(o); return l.length > 0 && l.every(function (i) { return i.b; }); }
  function gorunen() { return k.isler.filter(function (i) { return secOda !== null ? i.o === secOda : secAlan ? ODA[i.o][1] === secAlan : true; }); }
  function bas(id, v) {
    var i = k.isler.find(function (x) { return x.id === id; }); if (!i) return; var once = odaYanik(i.o); i.b = v; sakla(); not((v ? "Bitti: " : "Yeniden açıldı: ") + i.m);
    if (v && $(".panel").dataset.gorunum === "kure") gor("ev"); // ışığın yandığı görülsün
    ciz();
    if (v && !once && odaYanik(i.o)) {
      var kalan = acikIs().length;
      de(kalan ? ODA[i.o][0] + " tamam, ışığını yaktım. " + kalan + " iş kaldı." : "Bugünkü işlerin hepsi bitti. Evin bütün ışıkları yanıyor, çatıdaki de.", kalan ? null : ["Evi göster", "Baştan başlat"]);
    }
  }
  function ekle(m, oda) {
    m = m.replace(/\s+/g, " ").trim().slice(0, 60); if (!m) return null;
    m = m.charAt(0).toLocaleUpperCase("tr") + m.slice(1);
    var n = { id: Date.now(), m: m, o: oda === undefined ? odaBul(m) : oda, b: false }; k.isler.unshift(n); sakla(); not("Eklendi: " + m); ciz(); return n;
  }
  var IPUCU = [[/ (kargo|paket|sipariş|gönder)/, 1], [/ (çamur|torna|vazo|fincan|tasar|sır )/, 2], [/ (fırın|pişir)/, 3], [/ (pazar|market|yemek|mutfak)/, 4], [/ (spor|yoga|koş|yürü)/, 6], [/ (kitap|oku|ders)/, 7], [/ (toplant|görüş|teklif|müşteri|fatura|ara |mail)/, 0], [/ (temizl|çiçek|ev |anne|arkadaş)/, 5], [/ al /, 4]];
  function odaBul(m) { if (secOda !== null) return secOda; if (secAlan) return ODA.findIndex(function (o) { return o[1] === secAlan; }); m = " " + m.toLocaleLowerCase("tr") + " "; var h = IPUCU.find(function (i) { return i[0].test(m); }); return h ? h[1] : 5; }

  function ciz() {
    var u = $("[data-isler]"), odak = D.activeElement && D.activeElement.dataset ? D.activeElement.dataset.id : null; u.textContent = "";
    var l = gorunen().slice().sort(function (a, b) { return a.b - b.b; });
    l.forEach(function (i) {
      var li = D.createElement("li"), la = D.createElement("label"), c = D.createElement("input"), b = D.createElement("b"), s = D.createElement("span");
      la.className = "is"; c.type = "checkbox"; c.checked = i.b; c.dataset.id = i.id; b.textContent = i.m; s.textContent = ODA[i.o][0]; s.style.setProperty("--r", ALAN[ODA[i.o][1]][1]);
      c.addEventListener("change", function () { bas(i.id, c.checked); }); la.append(c, b, s); li.append(la); u.append(li);
    });
    if (!l.length) { var p = D.createElement("li"); p.className = "bos"; p.textContent = "Burada iş yok. Aşağıya yazıp ekleyebilirsin."; u.append(p); }
    if (odak) { var e = u.querySelector('[data-id="' + odak + '"]'); if (e) e.focus({ preventScroll: true }); }
    $("[data-is-baslik]").textContent = secOda !== null ? ODA[secOda][0] : secAlan ? ALAN[secAlan][0] : "Bugünün işleri"; $("[data-hepsi]").hidden = secOda === null && !secAlan;
    var a = acikIs().length, bt = k.isler.length - a;
    $("[data-acik]").textContent = a; $("[data-biten]").textContent = bt; $("[data-odak-dk]").textContent = k.odak;
    $("[data-ozet]").textContent = !a ? "Bugün için iş kalmadı." : bt ? bt + " iş bitti, sırada " + a + " iş var." : a + " iş seni bekliyor.";
    D.querySelectorAll(".dugum").forEach(function (d) { var al = d.dataset.alan, n = acikIs(function (i) { return ODA[i.o][1] === al; }).length; d.style.setProperty("--r", ALAN[al][1]); d.querySelector("span").textContent = n ? n + " açık iş" : "tamam"; d.setAttribute("aria-pressed", String(secAlan === al)); });
    var yanik = 0;
    ODA.forEach(function (o, n) { var y = odaYanik(n), q = acikIs(function (i) { return i.o === n; }).length; if (y) yanik++; isik[n].classList.toggle("yanik", y); dug[n].setAttribute("aria-pressed", String(secOda === n)); dug[n].setAttribute("aria-label", o[0] + (y ? ", ışığı yanıyor" : q ? ", " + q + " açık iş" : ", iş yok")); });
    isik[8].classList.toggle("yanik", k.isler.length > 0 && !a); bina.style.setProperty("--isi", yanik / 8); hafta();
  }

  /* Ev: her oda, ışıklı çizimin o odaya kırpılmış hali */
  var bina = $("[data-bina]"), isik = [], dug = [], Y = window.PANEL_YER;
  Y.concat([[[0, 0], [1, 0], [1, Y[0][0][1] - .012], [0, Y[0][0][1] - .012]]]).forEach(function (q, n) {
    var d = D.createElement("div"); d.className = "oda-isik"; d.style.clipPath = "polygon(" + q.map(function (p) { return p[0] * 100 + "% " + p[1] * 100 + "%"; }).join(",") + ")"; bina.append(d); isik.push(d);
  });
  ODA.forEach(function (o, n) {
    var q = Y[n], x = Math.max(q[0][0], q[3][0]), y = Math.max(q[0][1], q[1][1]), b = D.createElement("button"), s = D.createElement("span");
    b.type = "button"; b.className = "oda"; b.style.left = x * 100 + "%"; b.style.top = y * 100 + "%"; b.style.width = (Math.min(q[1][0], q[2][0]) - x) * 100 + "%"; b.style.height = (Math.min(q[2][1], q[3][1]) - y) * 100 + "%"; s.textContent = o[0]; b.append(s); bina.append(b); dug.push(b);
    b.addEventListener("click", function () { secAlan = null; secOda = secOda === n ? null : n; ciz(); if (secOda !== null) { var l = acikIs(function (i) { return i.o === n; }); de(l.length ? o[0] + " için sırada şu var: " + l[0].m + "." : odaYanik(n) ? o[0] + " tamam. Işığı yanıyor." : o[0] + " için iş yok."); } });
  });
  function gor(g) {
    $(".panel").dataset.gorunum = g; $(".kure-alan").hidden = g !== "kure"; $(".ev-alan").hidden = g !== "ev";
    D.querySelectorAll("[data-gor]").forEach(function (b) { b.setAttribute("aria-pressed", String(b.dataset.gor === g)); }); if (kure) kure.calis(g === "kure" && !D.hidden && !dlg.open);
  }
  D.querySelectorAll("[data-gor]").forEach(function (b) { b.addEventListener("click", function () { secAlan = secOda = null; gor(b.dataset.gor); ciz(); }); });
  D.querySelectorAll(".dugum").forEach(function (b) { b.addEventListener("click", function () { var a = b.dataset.alan; secOda = null; secAlan = secAlan === a ? null : a; ciz(); if (secAlan) { var l = acikIs(function (i) { return ODA[i.o][1] === a; }); de(l.length ? ALAN[a][0] + " tarafında " + l.length + " açık iş var. İlki: " + l[0].m + "." : ALAN[a][0] + " tarafında her şey tamam."); } }); });
  $("[data-hepsi]").addEventListener("click", function () { secAlan = secOda = null; ciz(); });
  $("[data-ekle]").addEventListener("submit", function (e) { e.preventDefault(); var y = $("#yeni"), n = ekle(y.value); if (n) { y.value = ""; de("Ekledim: " + n.m + ". Yeri " + ODA[n.o][0].toLocaleLowerCase("tr") + "."); } else y.focus(); });

  /* Gündem ve hafta */
  var gundemAn = "";
  function gundem() {
    var s = saatStr(new Date()); if (s === gundemAn) return; gundemAn = s;
    var u = $("[data-gundem]"), sira = false; u.textContent = "";
    GUNDEM.forEach(function (g) { var l = D.createElement("li"), t = D.createElement("time"), d = D.createElement("div"), m = D.createElement("small"); t.textContent = g[0]; d.textContent = g[1]; m.textContent = g[2]; d.append(m); l.append(t, d); if (g[0] < s) l.className = "gecti"; else if (!sira) { sira = true; l.className = "sirada"; } u.append(l); });
  }
  function hafta() {
    var g = (new Date().getDay() + 6) % 7, v = HAFTA.map(function (x, i) { return i < g ? x : i === g ? k.odak : 0; }), t = v.reduce(function (a, b) { return a + b; }, 0), u = $("[data-hafta]"), en = Math.max(60, Math.max.apply(0, v)); u.textContent = "";
    ["Pt", "Sa", "Ça", "Pe", "Cu", "Ct", "Pz"].forEach(function (a, i) { var d = D.createElement("div"), c = D.createElement("i"); c.style.height = Math.max(3, v[i] / en * 62) + "px"; d.append(c, a); if (i === g) d.className = "bugun"; u.append(d); });
    $("[data-hafta-top]").textContent = Math.floor(t / 60) + " sa " + t % 60 + " dk"; u.setAttribute("aria-label", "Bu hafta toplam " + t + " dakika odak");
  }

  /* Komutlar: örnekte yalnızca bu cihazdaki paneli yönetir */
  function komut(m) {
    var h = m.toLocaleLowerCase("tr").trim(), a = acikIs(), s = saatStr(new Date()); if (!h) return; if (kure) kure.dagil(); not("“" + m.slice(0, 34) + "”");
    var e = h.match(/^(?:ekle[:\s]+)(.+)$/) || h.match(/^(.+?)\s+ekle$/), dk = h.match(/(\d{1,3})\s*(?:dk|dakika)?/);
    if (e) { var i = m.toLocaleLowerCase("tr").indexOf(e[1]), n = ekle(m.substr(i, e[1].length)); de("Ekledim: " + n.m + ". Yeri " + ODA[n.o][0].toLocaleLowerCase("tr") + "."); return; }
    var bt = h.match(/^(.+?)\s+(?:bitti|tamam|bitir)$/) || h.match(/^(?:bitti|bitir|tamamla)[:\s]+(.+)$/);
    if (bt) { var x = a.find(function (i) { return i.m.toLocaleLowerCase("tr").indexOf(bt[1]) >= 0; }); if (x) { bas(x.id, true); if (!odaYanik(x.o)) de("Bitti olarak işaretledim: " + x.m + "."); } else de("Buna benzeyen açık bir iş bulamadım."); return; }
    if (/oda[kğ]|pomodoro|zamanlay/.test(h)) { odakAc(dk ? Math.max(1, Math.min(120, +dk[1])) : 25); return; }
    if (/baştan|sıfırla/.test(h)) { k.isler = ILK.map(function (x, n) { return { id: n + 1, m: x[0], o: x[1], b: !!x[2] }; }); k.odak = 0; secAlan = secOda = null; sakla(); ciz(); de("Örnek günü baştan kurdum."); return; }
    if (/ev(i|e|in)?\b.*(göster|aç|geç)|bina|ışık/.test(h)) { gor("ev"); de("Ev burada. Işığı yanan odalarda iş bitti."); return; }
    if (/küre/.test(h)) { gor("kure"); de("Küre burada."); return; }
    if (/hava/.test(h)) { de("Bugün 14 derece, parçalı bulutlu. Örnek veri; seninkinde yaşadığın yerin havası görünür."); return; }
    if (/saat/.test(h)) { de("Saat " + s + "."); return; }
    if (/ne var|bugün|özet|gün|sırada/.test(h)) { ozet(); return; }
    de("Bunu örnekte yapamıyorum. İş ekleyebilir, bitirebilir, odak başlatabilir ya da evi gösterebilirim.");
  }
  function ozet() {
    var a = acikIs(), s = saatStr(new Date()), g = GUNDEM.find(function (x) { return x[0] >= s; });
    de((a.length ? a.length + " açık işin var, ilki: " + a[0].m + ". " : "Açık işin kalmadı. ") + (g ? "Gündemde sıradaki, saat " + g[0] + ": " + g[1] + "." : "Gündem bugünlük bitti."));
  }
  $("[data-komut]").addEventListener("submit", function (e) { e.preventDefault(); var i = $("#komut"); komut(i.value); i.value = ""; });

  /* Odak zamanlayıcısı */
  var dlg = $("[data-odak]"), sure = 1500, bitis = 0, kalan = 0, id = 0, islenen = 0;
  function odakAc(dk) { sure = dk * 60; kalan = sure; islenen = 0; var a = gorunen().filter(function (i) { return !i.b; })[0]; $("[data-odak-is]").textContent = a ? a.m : "Sessiz çalışma"; if (dlg.showModal) dlg.showModal(); else dlg.setAttribute("open", ""); if (kure) kure.calis(false); surdur(); not(dk + " dk odak başladı"); }
  function surdur() { bitis = Date.now() + kalan * 1000; clearInterval(id); id = setInterval(odakTik, 250); $("[data-odak-dur]").textContent = "Duraklat"; odakTik(); }
  function odakTik() {
    kalan = Math.max(0, Math.ceil((bitis - Date.now()) / 1000)); $("[data-sure]").textContent = iki(Math.floor(kalan / 60)) + ":" + iki(kalan % 60); $(".ilerle").style.strokeDashoffset = 100 * (1 - kalan / sure);
    var g = Math.floor((sure - kalan) / 60); if (g > islenen) { k.odak += g - islenen; islenen = g; sakla(); ciz(); }
    if (!kalan) { dlg.close ? dlg.close() : odakKapandi(); de(Math.round(sure / 60) + " dakikalık odak bitti. Beş dakika nefes al."); }
  }
  function odakKapandi() { clearInterval(id); id = 0; dlg.removeAttribute("open"); gor($(".panel").dataset.gorunum); }
  dlg.addEventListener("close", odakKapandi);
  $("[data-odak-dur]").addEventListener("click", function () { if (id) { clearInterval(id); id = 0; this.textContent = "Sürdür"; } else surdur(); });
  $("[data-odak-bit]").addEventListener("click", function () { if (dlg.close) dlg.close(); else odakKapandi(); de(islenen ? islenen + " dakika odaklandın." : "Odağı kapattım."); });
  $("[data-odak-ac]").addEventListener("click", function () { odakAc(25); });

  /* Yıldızlar */
  var yz = $(".yildiz"), y2 = yz.getContext("2d");
  function yildiz() {
    var w = yz.clientWidth, h = yz.clientHeight, o = Math.min(2, devicePixelRatio || 1), r = 11, i; yz.width = w * o; yz.height = h * o; y2.scale(o, o);
    function s() { r = (r * 16807) % 2147483647; return r / 2147483647; }
    for (i = 0; i < w * h / 5200; i++) { var x = s() * w, y = s() * h, b = Math.pow(s(), 4) * 1.3 + .35; y2.globalAlpha = .25 + s() * .6; y2.fillStyle = ["#fff", "#CFE0FF", "#FFE3C4"][Math.floor(s() * 3)]; y2.beginPath(); y2.arc(x, y, b, 0, 7); y2.fill(); }
  }
  var zz = 0; addEventListener("resize", function () { clearTimeout(zz); zz = setTimeout(yildiz, 150); }); yildiz();

  /* Küre */
  var kt = $("[data-kure]"), kure = window.kureKur ? window.kureKur(kt, sakin) : null;
  if (!kure) kt.classList.add("yedek"); // WebGL kapalıysa kürenin hazır resmi görünür
  function kureBas() { if (kure) kure.dagil(); ozet(); }
  kt.addEventListener("click", kureBas); kt.addEventListener("keydown", function (e) { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); kureBas(); } });
  if (kure) { addEventListener("pointermove", function (e) { kure.bak(e.clientX / innerWidth * 2 - 1, e.clientY / innerHeight * 2 - 1); }, { passive: true }); D.addEventListener("visibilitychange", function () { kure.calis(!D.hidden && $(".panel").dataset.gorunum === "kure" && !dlg.open); }); }

  saat(); setInterval(saat, 10000); not("Panel açıldı"); ciz(); gor("kure");
  de("Hoş geldin Selin. " + (acikIs().length ? "Bugün " + acikIs().length + " işin açık." : "Bugün için iş kalmadı.") + " Bir şey yaz ya da küreye dokun.");
})();
