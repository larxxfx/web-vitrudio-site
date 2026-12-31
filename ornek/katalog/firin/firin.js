// Dört Buçuk: filmin saati, bugün çıkanların hâli, ayırtma hesabı, açık mı kapalı mı.
(function () {
  "use strict";
  var $ = function (s, k) { return (k || document).querySelector(s); }, $$ = function (s, k) { return [].slice.call((k || document).querySelectorAll(s)); };
  function yz(d) { return ("0" + Math.floor(d / 60)).slice(-2) + "." + ("0" + d % 60).slice(-2); }
  function dk(s) { s = s.split("."); return s[0] * 60 + +s[1]; }
  // saatten sonra gelen ek: 07.30'da, 08.10'da, 09.00'da, 14.00'te
  function ek(d) { var m = d % 60, s = Math.floor(d / 60), n = m || s; return m ? { 10: "da", 30: "da", 40: "ta" }[m] || "de" : { 7: "de", 8: "de", 9: "da", 10: "da", 11: "de", 12: "de", 13: "te", 14: "te", 15: "te", 16: "da", 17: "de", 18: "de", 19: "da" }[n]; }

  // --- film: kaydırma çubuğu saattir
  var film = $("[data-film]"), saat = $(".saat"), DUR = $$(".fl-durak time").map(function (t) { return dk(t.textContent); }), eski = "";
  film.addEventListener("film", function (e) {
    if (e.detail.duz) { film.classList.remove("gunduz"); return; }
    var t = e.detail.t, i = Math.min(DUR.length - 2, Math.floor(t)), s = yz(Math.round(DUR[i] + (DUR[i + 1] - DUR[i]) * (t - i)));
    if (s !== eski) { eski = s; saat.textContent = s; }
    film.classList.toggle("gunduz", t > 3.53); film.style.setProperty("--gece-pay", Math.min(1, Math.max(0, (3.5 - t) / .12)).toFixed(2));
  });

  // --- gün: pazartesi kapalı, pazar 14.00'e kadar
  var AC = 450, KAPA = [840, 0, 1140, 1140, 1140, 1140, 1140], GUN = ["Pazar", "Pazartesi", "Salı", "Çarşamba", "Perşembe", "Cuma", "Cumartesi"], sim = new Date(), g = sim.getDay(), d = sim.getHours() * 60 + sim.getMinutes(), acik = d >= AC && d < KAPA[g], yarin = d >= KAPA[g] || !KAPA[g];
  var gun = g, say = 0; if (yarin) do { gun = (gun + 1) % 7; say++; } while (!KAPA[gun]);
  var ne = say === 0 ? "bugün" : say === 1 ? "yarın" : GUN[gun].toLocaleLowerCase("tr") + " günü";
  $(".cikan h2").textContent = say === 0 ? "Bugün ne zaman ne çıkıyor?" : (say === 1 ? "Yarın" : GUN[gun] + " günü") + " ne zaman ne çıkıyor?";
  $$(".cikan li").forEach(function (l) { var c = dk(l.getAttribute("data-cik")); $(".hal", l).textContent = say === 0 && d >= c ? "Fırından çıktı" : say === 0 && c - d <= 60 ? c - d + " dakika sonra" : yz(c) + "'" + ek(c) + " çıkar"; });
  $("[data-durum]").textContent = acik ? "Açığız, saat " + yz(KAPA[g]) + "'" + (KAPA[g] === 840 ? "e" : "a") + " kadar." : d < AC && KAPA[g] && d >= 270 ? "Kepenk kapalı ama fırın yanıyor. 07.30'da açılır." : "Şimdi hamur dinleniyor. " + (say === 1 ? "Yarın" : say ? GUN[gun] : "Bugün") + " 07.30'da açılır.";
  $(".yer").classList.toggle("acik", acik);

  // --- ayırt
  var form = $(".ayirt form"), adet = 1, secS = form.elements.saat;
  function saatler() {
    var c = dk($("input[name=ekmek]:checked", form).getAttribute("data-cik")), b = Math.max(c, AC), v = secS.value, H = ""; if (say === 0 && d > b) b = Math.ceil((d + 20) / 30) * 30;
    for (var s = b; s <= KAPA[gun] - 30; s += 30) H += "<option>" + yz(s) + "</option>"; secS.innerHTML = H || "<option>" + yz(KAPA[gun] - 10) + "</option>"; if (v) $$("option", secS).forEach(function (o) { if (o.value === v) o.selected = true; });
  }
  function hesap() { var e = $("input[name=ekmek]:checked", form); $(".adet output").textContent = adet; $("[data-top]").textContent = (adet * e.getAttribute("data-tl")).toLocaleString("tr-TR") + " TL"; $("[data-ad='-1']").disabled = adet < 2; }
  form.addEventListener("change", function (e) { if (e.target.name === "ekmek") saatler(); hesap(); });
  $$("[data-ad]").forEach(function (b) { if (b.tagName === "BUTTON") b.addEventListener("click", function () { adet = Math.min(20, Math.max(1, adet + +b.getAttribute("data-ad"))); hesap(); }); });
  form.addEventListener("submit", function (e) {
    e.preventDefault(); var s = $("input[name=ekmek]:checked", form), ad = s.nextElementSibling.textContent.toLocaleLowerCase("tr"), c = dk(secS.value);
    window.ornekMesaj("Merhaba, " + ne + " " + yz(c) + "'" + ek(c) + " gelip " + adet + " " + ad + " almak istiyorum." + (form.elements.dilim.checked ? " Dilimler misiniz?" : "") + "\nTutarı " + $("[data-top]").textContent + ". Ayırır mısınız?");
  });
  saatler(); hesap();
})();
