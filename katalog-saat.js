// Yaşayan bina: sayfa çizilmeden önce ziyaretçinin saatine göre sahneyi seçer (sabah, gündüz, akşam, gece).
// Denemek için adrese ?saat=21 gibi bir saat eklenir.
(function () {
  var H = document.documentElement, simdi = new Date(), gun = Math.floor((simdi - new Date(simdi.getFullYear(), 0, 1)) / 864e5);
  // gün doğumu ve batımı: Türkiye ortası (39. enlem), yaz saati yok
  var egim = -23.44 * Math.cos(2 * Math.PI * (gun + 10) / 365) * Math.PI / 180, yari = Math.acos(-Math.tan(39 * Math.PI / 180) * Math.tan(egim)) * 12 / Math.PI + .1, D = 12.95 - yari, B = 12.95 + yari;
  var S = { dogum: D, batim: B, saat: 12, an: "" };
  S.kur = function (h) {
    h = (h % 24 + 24) % 24; S.saat = h;
    var an = h < D - .4 || h >= B + .5 ? "gece" : h < D + 1.4 ? "sabah" : h < B - 1 ? "gunduz" : "aksam", ay = h < D - .1 || h > B + .3;
    // güneş ya da ay: soldan doğar, tepeden geçer, sağdan batar
    var t = ay ? ((h - B + 24) % 24) / (24 - B + D) : (h - D) / (B - D); t = Math.max(-.02, Math.min(1.02, t));
    if (an !== S.an) { ["sabah", "gunduz", "aksam", "gece"].forEach(function (a) { H.classList.toggle("an-" + a, a === an); }); S.an = an; }
    H.classList.toggle("ay-var", ay); H.style.setProperty("--yol", t.toFixed(4)); H.style.setProperty("--kavis", Math.sin(Math.PI * Math.max(0, Math.min(1, t))).toFixed(4)); S.ay = ay; S.t = t;
  };
  var evre = Math.round((((simdi - Date.UTC(2024, 0, 11, 11, 57)) / 864e5) % 29.530588 + 29.530588) % 29.530588 / 29.530588 * 8) % 8; H.style.setProperty("--evre", evre || 1);
  var m = /[?&]saat=(\d{1,2})(?:[.:](\d{2}))?/.exec(location.search); S.elle = !!m;
  var not = null; if (!m) try { not = sessionStorage.getItem("katalog-saat"); } catch (e) {} if (not && !isNaN(+not)) { S.elle = true; S.secilen = true; }
  S.gercek = function () { var d = new Date(); return d.getHours() + d.getMinutes() / 60; };
  S.kur(m ? +m[1] + (+m[2] || 0) / 60 : S.secilen ? +not : S.gercek()); window.katalogSaat = S;
})();
