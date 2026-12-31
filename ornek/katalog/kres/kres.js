// Kâğıt Gemi: güneş çubuğu günün saatidir (8.00 + 10 dakikalık 60 adım). Kareler önceden Blender'da çizildi; gelmezse ilk resim ve yazılar yeter.
(function () {
  "use strict";
  var $ = function (s) { return document.querySelector(s); }, kok = $(".sahne"), cubuk = $("#gunes"), kutu = $(".saatler");
  var G = [
    { ad: "Kapıda", b: 0, d: 2, y: "Montunu kendi asar. Kapıda vedalaşırsınız, öğretmeni içeride bekler." },
    { ad: "Kahvaltı", b: 4, d: 7, y: "Yumurta, peynir, domates. Acele yok, yarım saat sürer." },
    { ad: "Atölye", b: 10, d: 14, y: "Boya, kil, makas. Üstü kirlenir, yedek kıyafeti dolabında durur." },
    { ad: "Bahçe", b: 19, d: 22, y: "Yağmurda da çıkılır. Çizme ve yağmurluk bizden." },
    { ad: "Öğle yemeği", b: 26, d: 28, y: "Zorla yedirmeyiz. Ne kadar yediğini akşam size yazarız." },
    { ad: "Uyku", b: 32, d: 36, y: "Herkesin yatağı ayrı. Uyumayan yan odada sessizce oynar." },
    { ad: "Masal", b: 41, d: 45, y: "İkindiden sonra halıda bir kitap. Kitabı sırayla çocuklar seçer." },
    { ad: "Eve", b: 50, d: 55, y: "Ne yediği, ne kadar uyuduğu telefonunuza gelir. Kapı 18.30'da kapanır." }];
  function yz(d) { return ("0" + Math.floor(d / 60)).slice(-2) + "." + ("0" + d % 60).slice(-2); }
  function hangi(v) { var i = G.length - 1; while (i && v < G[i].b) i--; return i; }

  var saat = $(".saat"), bas = $(".an h2"), ne = $(".ne"), sonI = -1, dug = [];
  function yazi(v) {
    var i = hangi(v), s = yz(480 + v * 10); saat.textContent = s; cubuk.setAttribute("aria-valuetext", s + ", " + G[i].ad);
    if (i !== sonI) { sonI = i; bas.textContent = G[i].ad; ne.textContent = G[i].y; dug.forEach(function (b, k) { b.setAttribute("aria-pressed", k === i); }); }
  }
  function yon(m, ad, k) { var b = document.createElement("button"); b.type = "button"; b.className = "yon"; b.textContent = m; b.setAttribute("aria-label", ad); b.addEventListener("click", function () { git(G[Math.min(G.length - 1, Math.max(0, hangi(+cubuk.value) + k))].d); }); return b; }
  kutu.appendChild(yon("←", "Önceki bölüm", -1));
  G.forEach(function (g) { var b = document.createElement("button"); b.type = "button"; b.textContent = g.ad; b.addEventListener("click", function () { git(g.d); }); kutu.appendChild(b); dug.push(b); });
  kutu.appendChild(yon("→", "Sonraki bölüm", 1));

  // --- film
  var az = matchMedia("(prefers-reduced-motion: reduce)").matches, tasarruf = navigator.connection && navigator.connection.saveData, dik = matchMedia("(max-aspect-ratio: 1/1)"), yer = kok.getAttribute("data-film"), sr = "?v=" + kok.getAttribute("data-surum");
  var tuval = document.createElement("canvas"), cx = tuval.getContext("2d", { alpha: false }), net = new Image(), ilk = $(".ilk"), bicim, T = [], damla = [], acik = new Map(), ister = new Set(), tur = 0, konum = +cubuk.value, hedef = konum, doner = false, once = 0, cizilen = -1, netI = -1;
  net.className = "net"; net.alt = ""; tuval.setAttribute("aria-hidden", "true"); net.decoding = "async"; ilk.parentNode.after(tuval, net);
  function resim(i) { return yer + bicim + "-" + i + (bicim === "genis" && kok.clientWidth * Math.min(2, devicePixelRatio || 1) <= 1440 ? "-o" : "") + ".webp" + sr; }
  function keskin(i) { if (i === netI) return; netI = i; net.classList.remove("gor"); if (i < 0) return; net.onload = function () { if (netI === i) net.classList.add("gor"); }; net.src = resim(i); }
  function durakta(v) { for (var i = 0; i < G.length; i++) if (G[i].d === v) return i; return -1; }
  function ac(i) { if (!damla[i] || acik.has(i) || ister.has(i) || ister.size > 3) return; var bu = tur; ister.add(i); createImageBitmap(damla[i]).then(function (m) { if (bu !== tur) return m.close(); ister.delete(i); acik.set(i, m); uyan(); }).catch(function () { ister.delete(i); damla[i] = null; }); }
  function kare(v, y) {
    var n = Math.round(v), en = -1, k; ac(n); for (k = 1; k < 6; k++) { ac(n + k * y); if (k < 3) ac(n - k * y); }
    if (!damla[n]) for (k = 1; k < 30; k++) if (damla[n - k] || damla[n + k]) { ac(n - k); ac(n + k); break; }
    acik.forEach(function (m, i) { if (en < 0 || Math.abs(i - n) < Math.abs(en - n)) en = i; });
    if (acik.size > 14) acik.forEach(function (m, i) { if (Math.abs(i - n) > 7 && i !== en) { m.close(); acik.delete(i); } });
    if (en >= 0 && en !== cizilen) { cx.drawImage(acik.get(en), 0, 0, tuval.width, tuval.height); cizilen = en; tuval.classList.add("hazir"); }
    return n === en;
  }
  function tik(an) {
    var dt = Math.min(.05, (an - once) / 1000 || .016); once = an; var f = hedef - konum, hiz = Math.abs(f) > 16 ? Math.abs(f) * 6 : Math.min(Math.abs(f) * 7, 46); konum += Math.sign(f) * Math.min(Math.abs(f), hiz * dt); if (Math.abs(hedef - konum) < .02) konum = hedef;
    var tam = kare(konum, f < 0 ? -1 : 1), i = konum === hedef ? durakta(hedef) : -1; keskin(i);
    if (konum !== hedef || (!tam && ister.size)) requestAnimationFrame(tik); else doner = false;
  }
  function uyan() { if (!doner && T.length) { doner = true; once = performance.now(); requestAnimationFrame(tik); } }
  function git(v) { cubuk.value = v; degis(); }
  function degis() {
    hedef = +cubuk.value; yazi(hedef); if (T.length) return uyan();
    var i = hangi(hedef); bicim = dik.matches ? "dik" : "genis"; keskin(i); // film yoksa en yakın durağın resmi
  }
  function indir() {
    bicim = dik.matches ? "dik" : "genis"; var bu = ++tur; T = []; damla = []; acik.forEach(function (m) { m.close(); }); acik.clear(); ister.clear(); cizilen = -1; netI = -1; net.classList.remove("gor"); tuval.classList.remove("hazir"); keskin(durakta(hedef));
    if (az || tasarruf || !window.createImageBitmap) return;
    fetch(yer + bicim + ".bin" + sr).then(function (r) {
      if (!r.ok || !r.body) throw 0; var ok = r.body.getReader(), P = [], boy = 0, h = null, s = 0, bb = 0;
      function al(n) { var c = new Uint8Array(n), i = 0; boy -= n; while (i < n) { var p = P[0], k = Math.min(p.length, n - i); c.set(p.subarray(0, k), i); i += k; if (k === p.length) P.shift(); else P[0] = p.subarray(k); } return c; }
      return (function oku() { return ok.read().then(function (x) {
        if (bu !== tur) return; if (!x.done) { P.push(x.value); boy += x.value.length; }
        if (!h) { if (!bb && boy >= 4) bb = new DataView(al(4).buffer).getUint32(0, true); if (bb && boy >= bb) { h = JSON.parse(new TextDecoder().decode(al(bb))); T = h.T; tuval.width = h.en; tuval.height = h.boy; } }
        while (h && s < h.sira.length && boy >= h.sira[s][1]) { damla[h.sira[s][0]] = new Blob([al(h.sira[s][1])], { type: "image/webp" }); s++; }
        uyan(); if (!x.done) return oku(); kok.setAttribute("data-indi", "");
      }); })();
    }).catch(function () { });
  }
  cubuk.addEventListener("input", degis); dik.addEventListener("change", indir);

  // --- şimdi okulda ne var
  var n = new Date(), gun = n.getDay(), dk = n.getHours() * 60 + n.getMinutes(), ici = gun > 0 && gun < 6, sb = $("[data-simdi]"), uy = $("[data-uyku]"), v0 = 14;
  if (ici && dk >= 480 && dk <= 1080) { v0 = Math.round((dk - 480) / 10); sb.hidden = false; sb.textContent = "Şu an " + yz(dk) + ", okula bak"; sb.addEventListener("click", function () { git(v0); }); }
  else { uy.hidden = false; uy.textContent = ici && dk < 480 ? "Kapı 08.00'de açılıyor" : "Şimdi okul uyuyor, " + (gun === 5 || gun === 6 ? "pazartesi" : "yarın") + " 08.00'de açılır"; }
  yazi(+cubuk.value); (window.requestIdleCallback || setTimeout)(indir, { timeout: 900 });

  // --- yemek listesi: hafta sonu gelecek haftayı söyler
  var h = $("[data-hafta]"); if (!ici) h.textContent = gun === 6 || gun === 0 ? "Gelecek hafta ne yiyecekler?" : h.textContent; else { var tr = $('[data-g="' + gun + '"]'); tr.classList.add("bugun"); tr.setAttribute("aria-current", "date"); }

  // --- tanışma
  var AD = ["Pazar", "Pazartesi", "Salı", "Çarşamba", "Perşembe", "Cuma"], AY = ["Ocak", "Şubat", "Mart", "Nisan", "Mayıs", "Haziran", "Temmuz", "Ağustos", "Eylül", "Ekim", "Kasım", "Aralık"], Y = $("[data-gunler]"), t = new Date(n), k = 0, H = "";
  while (k < 4) { t.setDate(t.getDate() + 1); var w = t.getDay(), tatil = t.getMonth() === 0 && t.getDate() === 1; if (w === 0 || w === 6 || tatil) continue; var x = t.getDate() + " " + AY[t.getMonth()] + " " + AD[w]; H += '<label><input type="radio" name="gun" value="' + x + '"' + (k ? "" : " checked") + "><span>" + t.getDate() + " " + AY[t.getMonth()] + "<br>" + AD[w] + "</span></label>"; k++; }
  Y.innerHTML = H;
  $(".tanis form").addEventListener("submit", function (e) { e.preventDefault(); var f = e.target.elements; window.ornekMesaj("Merhaba, okulu görmek istiyoruz. Çocuğumuz " + f.yas.value + " yaşında.\n" + f.gun.value + " saat " + f.kac.value + " uygun mu?"); });
})();
