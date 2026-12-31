// Yelkovan: tezgâhtaki parça sayısı ve günlük sapma (film anına bağlı), fiş hesabı, çalışma saati kadranı.
(function () {
  "use strict";
  var $ = function (s, k) { return (k || document).querySelector(s); }, $$ = function (s, k) { return [].slice.call((k || document).querySelectorAll(s)); };

  // --- film: sahnedeki sökme ve takma anları (kaynak/katalog/saat/sahne3d.py ile aynı çizelge)
  var ESIK = [[.97,1],[1.465,2],[1.486,3],[1.506,4],[1.526,5],[1.547,6],[1.568,7],[1.588,8],[1.609,9],[1.629,10],[1.65,11],[1.67,12],[1.691,13],[1.711,14],[1.732,15],[1.752,16],[1.772,17],[1.793,18],[1.814,19],[1.834,20],[1.855,21],[1.875,22],[1.896,23],[1.916,24],[1.937,25],[1.95,26],[1.975,27],[2.13,26],[2.565,25],[2.69,24],[2.73,23],[2.758,22],[2.786,21],[2.814,20],[2.865,19],[2.92,18],[2.94,17],[2.96,16],[3.265,15],[3.303,14],[3.34,13],[3.378,12],[3.415,11],[3.453,10],[3.49,9],[3.528,8],[3.565,7],[3.603,6],[3.64,5],[3.678,4],[3.715,3],[3.753,2],[3.79,1],[4.47,0]];
  var film = $("[data-film]"), parca = $(".parca b"), cent = $(".cent"), sapma = $(".sapma b"), on = $(".sapma p"), iz = $(".sapma path"), eskiN = -1, eskiS = "", i;
  for (i = 0; i < 27; i++) cent.appendChild(document.createElement("i"));
  var cizgi = $$("i", cent);
  function kadraj() { var o = innerWidth / innerHeight > .64 ? .6 : .15; film.setAttribute("data-dik", ".5," + o); film.style.setProperty("--fy", o * 100 + "%"); }
  kadraj(); addEventListener("resize", kadraj);
  function yumusa(a, b, x) { x = Math.min(1, Math.max(0, (x - a) / (b - a))); return x * x * (3 - 2 * x); }
  film.addEventListener("film", function (e) {
    if (e.detail.duz) return;
    var t = e.detail.t, n = 0, s, k, d = "";
    for (k = 0; k < ESIK.length && ESIK[k][0] <= t; k++) n = ESIK[k][1];
    if (n !== eskiN) { eskiN = n; parca.textContent = n; cizgi.forEach(function (c, j) { c.className = j < n ? "var" : ""; }); }
    // Zaman kâğıdı: her vuruş bir nokta. Eğim saatin sapmasıdır, düz çizgi doğru saat demektir.
    var dolu = yumusa(3.8, 3.97, t), sn = Math.round(38 - 34 * yumusa(4.04, 4.55, t));
    s = dolu < .05 ? "durmuş" : "+" + sn + " sn"; if (s + dolu.toFixed(2) === eskiS) return; eskiS = s + dolu.toFixed(2);
    sapma.textContent = s; on.firstChild.textContent = dolu < .05 ? "Saat " : "Günde ";
    for (k = 0; k < 40 * dolu; k++) { var y = 27 - k * sn * .0165; d += "M" + (3 + k * 6) + " " + y.toFixed(1) + "h.01M" + (3 + k * 6) + " " + (y - 8).toFixed(1) + "h.01"; }
    iz.setAttribute("d", d);
  });

  // --- fiş
  var SAAT = { kol: "Kurmalı kol saati", oto: "Otomatik kol saati", cep: "Cep saati", pil: "Pilli saat" }, YAS = { eski: "elli yılı geçmiş", orta: "yirmi ile elli yaş arası", yeni: "yirmi yıldan genç" };
  var BAKIM = { kol: [4500, 7500, 10, 14], oto: [6000, 9500, 12, 16], cep: [5500, 9000, 12, 18] };
  var DERT = { durdu: "Çalışmıyor", sasar: "Geri kalıyor ya da ileri gidiyor", kolu: "Kurma kolu boşa dönüyor", cam: "Camı çizik ya da kırık", su: "İçine su girdi", kayis: "Kayışı koptu" };
  var CUMLE = { durdu: "çalışmıyor", sasar: "doğru gitmiyor", kolu: "kurulmuyor, kolu boşa dönüyor", cam: "camı değişmeli", su: "su aldı", kayis: "kayışı koptu" };
  function hesap(t, d, y) {
    var b = BAKIM[t], ek = y === "eski" ? 1.25 : y === "orta" ? 1.1 : 1, gun = y === "eski" ? 5 : 0, r;
    if (d === "kayis") return [t === "cep" ? "Zincir halkası ya da yeni zincir" : "Yeni kayış, istenirse yeni pim", 900, 2400, "beklerken", "Kayış genişliğini ölçmeniz gerekmez, saati getirin yeter."];
    if (d === "cam") return y === "yeni" ? ["Mineral ya da safir cam", 700, 5000, "1 – 6 gün", "Kırık camla kurmayın; cam tozu mekanizmaya iner."] : ["Pleksi ya da mineral cam", 700, 1800, "1 – 2 gün", "Kırık camla kurmayın; cam tozu mekanizmaya iner."];
    if (t === "pil") return { durdu: ["Pil ve temas; olmazsa yeni mekanizma", 350, 2800, "beklerken – 4 gün", "Bitmiş pil akar. Bugün getiremiyorsanız pili çıkartın."], sasar: ["Ölçüm, pil, gerekirse yeni mekanizma", 350, 2800, "1 – 4 gün", "Pilli saatte ayar olmaz; sapma pilden ya da devreden gelir."], kolu: ["Kurma kolu ve mili", 1800, 3200, "3 – 5 gün", "Kolu yerine bastırmayın, mil bükülür."], su: ["Hemen açma, kurutma, yeni mekanizma", 1500, 4300, "2 – 5 gün", "Bugün getirin. Kolu çekili bırakın, saç kurutma makinesi tutmayın."] }[d];
    if (d === "kolu") return ["Kurma kolu ve mili; yay kopmuşsa ana yay", 1800, Math.round(3800 * ek / 100) * 100, "3 – " + (5 + gun) + " gün", "Boşa dönen kol çoğu zaman kopmuş ana yaydır. Kurmaya zorlamayın."];
    r = [Math.round(b[1] * ek / 100) * 100, (b[2] + gun - (gun ? 1 : 0)) + " – " + (b[3] + gun + (gun ? 1 : 0)) + " gün"];
    if (d === "sasar") return ["Önce ölçüm ve ayar; tutmazsa tam bakım", 900, r[0], "2 – " + (b[3] + gun) + " gün", "Mıknatıslanmış olabilir. Hoparlör ve tablet kapağından uzak tutun."];
    if (d === "su") return ["Hemen açma ve kurutma, ardından tam bakım", b[0] + 1500, r[0] + 1500, "ilk gün açılır, " + r[1], "Bugün getirin. Kurmayın, pirince koymayın; pas bir gecede başlar."];
    return ["Tam bakım; yay kopmuşsa değişir", b[0], r[0], r[1], y === "eski" ? "Kurmaya zorlamayın. Eski parça bulunmazsa tornada yapılır, süre bundan uzar." : "Kurmaya zorlamayın. Bakımda her parça sökülür, yıkanır, yeniden yağlanır."];
  }
  var form = $(".soru"), alan = {}; $$("[data-f]").forEach(function (e) { alan[e.getAttribute("data-f")] = e; });
  function tl(n) { return String(n).replace(/\B(?=(\d{3})+$)/g, "."); }
  function fis() {
    var v = function (a) { return $("input[name=" + a + "]:checked", form).value; }, t = v("tur"), d = v("sorun"), y = v("yas"), h = hesap(t, d, y);
    alan.saat.textContent = SAAT[t] + ", " + YAS[y]; alan.dert.textContent = DERT[d]; alan.is.textContent = h[0]; alan.tl.textContent = tl(h[1]) + " – " + tl(h[2]); alan.sure.textContent = h[3]; alan.not.textContent = h[4];
    $(".fis button").setAttribute("data-mesaj", "Merhaba, saatimi anlattım:\n" + SAAT[t] + ", " + YAS[y] + ".\nDerdi: " + CUMLE[d] + ".\nSayfadaki tahmin " + tl(h[1]) + " – " + tl(h[2]) + " TL, " + h[3] + ".\nNe zaman getirebilirim?");
  }
  form.addEventListener("change", fis); form.addEventListener("submit", function (e) { e.preventDefault(); }); fis();
  $(".fb time").textContent = new Date().toLocaleDateString("tr-TR", { day: "numeric", month: "long", year: "numeric" });

  // --- çalışma saatleri: kadranda açık aralık, ibrelerde o an
  var SA = [null, [570, 1110], [570, 1110], [570, 1110], [570, 1110], [570, 1110], [600, 1020]], GUN = ["Pazar", "Pazartesi", "Salı", "Çarşamba", "Perşembe", "Cuma", "Cumartesi"], NS = "http://www.w3.org/2000/svg", g = $(".cizgi");
  function nok(r, a) { return (r * Math.sin(a)).toFixed(2) + " " + (-r * Math.cos(a)).toFixed(2); }
  for (i = 0; i < 60; i++) { var l = document.createElementNS(NS, "line"), a = i * Math.PI / 30, b = i % 5 ? 95 : 90; l.setAttribute("x1", b * Math.sin(a)); l.setAttribute("y1", -b * Math.cos(a)); l.setAttribute("x2", 100 * Math.sin(a)); l.setAttribute("y2", -100 * Math.cos(a)); if (!(i % 5)) l.setAttribute("class", "b"); g.appendChild(l); }
  for (i = 1; i < 13; i++) { var x = document.createElementNS(NS, "text"); x.textContent = i; x.setAttribute("x", 66 * Math.sin(i * Math.PI / 6)); x.setAttribute("y", -66 * Math.cos(i * Math.PI / 6)); g.appendChild(x); }
  function yz(m) { return ("0" + (m / 60 | 0)).slice(-2) + "." + ("0" + m % 60).slice(-2); }
  function ek(m) { return { "09.30": "'da", "10.00": "'da", "17.00": "'de", "18.30": "'da" }[yz(m)]; }
  function simdi() {
    var n = new Date(), gn = n.getDay(), dk = n.getHours() * 60 + n.getMinutes(), s = SA[gn], y, q, k = gn, goster = s, ar;
    if (s && dk >= s[0] && dk < s[1]) y = "Şu an açık, " + yz(s[1]) + ek(s[1]) + " kapanır";
    else if (s && dk < s[0]) y = "Bugün " + yz(s[0]) + ek(s[0]) + " açılır";
    else { for (q = 1; q < 8; q++) { k = (gn + q) % 7; if (SA[k]) break; } goster = SA[k]; y = "Şimdi kapalı. " + (q === 1 ? "Yarın " : GUN[k] + " ") + yz(goster[0]) + ek(goster[0]) + " açılır"; }
    if ($(".durum").textContent !== y) $(".durum").textContent = y;
    ar = goster.map(function (m) { return m / 720 * 2 * Math.PI; }); $(".acikyay").setAttribute("d", "M" + nok(82, ar[0]) + "A82 82 0 " + (ar[1] - ar[0] > Math.PI ? 1 : 0) + " 1 " + nok(82, ar[1]));
    ibre(".ak", 47, 4.6, dk / 720); ibre(".ye", 78, 3.4, dk % 60 / 60);
  }
  function ibre(s, uz, en, tur) { $(s).setAttribute("d", "M0 -" + uz + "C" + en + " -" + uz * .62 + " " + en + " -" + uz * .3 + " 1.4 0L1.2 12H-1.2L-1.4 0C-" + en + " -" + uz * .3 + " -" + en + " -" + uz * .62 + " 0 -" + uz + "Z"); $(s).setAttribute("transform", "rotate(" + (tur * 360).toFixed(2) + ")"); }
  simdi(); setInterval(simdi, 15000);
})();
