// 585: yüzüğü çevirme (36 karelik tam tur, nötr metal; ayar rengi tuvalde çarpılır), açık hesap, ekranda ölçü, hurda hesabı.
(function () {
  "use strict";
  var $ = function (s) { return document.querySelector(s); }, f = $(".sec"), el = $(".yuzuk"), HAS = 7200;
  // cm³ (14 ölçüde), gram başı işçilik, sabit işçilik
  var M = { alyans: { ad: "düz alyans", v: .185, g: 480, s: 1500, k: 5 }, cekic: { ad: "çekiçli alyans", v: .262, g: 720, s: 2600, k: 4 }, sovalye: { ad: "mühür yüzük", v: .545, g: 610, s: 5200, k: 34, y: 96 } };
  var A = { 585: { ad: "14", d: 13.1 }, 750: { ad: "18", d: 15.5 }, 916: { ad: "22", d: 17.7 } };
  var R = { sari: { 585: [250, 206, 122], 750: [255, 202, 100], 916: [255, 190, 66] }, beyaz: { 585: [240, 238, 234], 750: [243, 240, 234] }, roze: { 585: [246, 184, 150], 750: [248, 186, 146] } };
  var tl = function (n) { return Math.round(n).toLocaleString("tr-TR") + " TL"; }, say = function (n) { return n.toFixed(2).replace(".", ","); };
  var cevre = function (o) { return +o + 40; }; // Türkiye'de ölçü: iç çevre (mm) eksi 40

  function secim() { return { m: f.elements.model.value, a: f.elements.ayar.value, r: f.elements.renk.value, o: +f.elements.olcu.value }; }
  function hesap() {
    var s = secim(); [].forEach.call(f.elements.renk, function (x) { x.disabled = s.a === "916" && x.value !== "sari"; }); if (s.a === "916" && s.r !== "sari") { f.elements.renk[0].checked = true; s.r = "sari"; }
    var m = M[s.m], g = Math.round(m.v * (cevre(s.o) / 54) * A[s.a].d * 100) / 100, has = g * s.a / 1000, al = Math.round(has * HAS / 10) * 10, is = Math.round((m.s + m.g * g) / 50) * 50;
    $("[data-gram]").textContent = say(g) + " gram"; $("[data-has]").textContent = say(has) + " gram"; $("[data-altin]").textContent = tl(al); $("[data-iscilik]").textContent = tl(is); $("[data-toplam]").textContent = tl(al + is);
    $("[data-f1]").textContent = say(g); $("[data-f2]").textContent = s.a; $("[data-f3]").textContent = HAS.toLocaleString("tr-TR"); $("[data-f4]").textContent = is.toLocaleString("tr-TR"); $("[data-f5]").textContent = (al + is).toLocaleString("tr-TR");
    $(".damga").textContent = s.a; $(".olcu output").textContent = s.o; renk = R[s.r][s.a]; if (s.m !== model) yukle(s.m); else ciz(true);
    return { s: s, t: al + is, g: g };
  }

  // --- yüzük
  var tuval = document.createElement("canvas"), cx = tuval.getContext("2d"), model = "", renk = R.sari[585], paket = {}, kare = 5, cizilen = -1, hiz = 0, tutus = null, donus = false, az = matchMedia("(prefers-reduced-motion: reduce)").matches, once = 0;
  tuval.width = tuval.height = 900; tuval.setAttribute("aria-hidden", "true");
  function ciz(zorla) {
    var P = paket[model]; if (!P) return; var n = ((Math.round(kare) % 36) + 36) % 36, i = -1, k; for (k = 0; k < 19 && i < 0; k++) { if (P[(n + k) % 36]) i = (n + k) % 36; else if (P[(n - k + 36) % 36]) i = (n - k + 36) % 36; }
    if (i < 0 || (i === cizilen && !zorla)) return; var g = P[i], y = M[model].y || 0; cizilen = i;
    cx.globalCompositeOperation = "source-over"; cx.globalAlpha = 1; cx.clearRect(0, 0, 900, 900); cx.drawImage(g, 0, y);
    cx.globalCompositeOperation = "multiply"; cx.fillStyle = "rgb(" + renk + ")"; cx.fillRect(0, 0, 900, 900);
    cx.globalCompositeOperation = "screen"; cx.globalAlpha = .13; cx.drawImage(g, 0, y); cx.globalAlpha = 1; cx.globalCompositeOperation = "destination-in"; cx.drawImage(g, 0, y);
    if (!tuval.parentNode) { el.appendChild(tuval); el.querySelector("img").style.visibility = "hidden"; }
    var a = n * 10; el.setAttribute("aria-valuenow", a); el.setAttribute("aria-valuetext", a + " derece");
  }
  function yukle(m) {
    var ilkKez = !model; model = m; cizilen = -1; if (!ilkKez) kare = M[m].k; if (paket[m]) return ciz(true);
    fetch("/ornek/katalog/kuyum/" + m + ".bin?v=1").then(function (r) { if (!r.ok) throw 0; return r.arrayBuffer(); }).then(function (b) {
      var n = new DataView(b).getUint32(0, true), h = JSON.parse(new TextDecoder().decode(new Uint8Array(b, 4, n))), y = 4 + n, P = []; paket[m] = P;
      h.forEach(function (x) { var d = new Blob([new Uint8Array(b, y, x[1])], { type: "image/webp" }); y += x[1]; createImageBitmap(d).then(function (r) { P[x[0]] = r; if (model === m && (cizilen < 0 || Math.round(kare) % 36 === x[0])) ciz(true); }); });
      if (ilkKez && !az && !tutus) { hiz = .22; don(); }
    }).catch(function () { });
  }
  function don() { if (donus) return; donus = true; once = performance.now(); requestAnimationFrame(function adim(t) {
    var d = Math.min(50, t - once) / 16.7; once = t; if (!tutus) { kare += hiz * d; hiz *= Math.pow(.982, d); } ciz(); if (tutus || Math.abs(hiz) > .012) requestAnimationFrame(adim); else donus = false; }); }
  el.addEventListener("pointerdown", function (e) { tutus = { x: e.clientX, k: kare, sx: e.clientX, t: e.timeStamp }; hiz = 0; el.setPointerCapture(e.pointerId); $(".tezgah").classList.add("dokundu"); don(); });
  el.addEventListener("pointermove", function (e) { if (!tutus) return; var o = 30 / el.clientWidth; kare = tutus.k + (e.clientX - tutus.x) * o; var dt = Math.max(1, e.timeStamp - tutus.t); hiz = hiz * .5 + (e.clientX - tutus.sx) * o / dt * 16.7 * .5; tutus.sx = e.clientX; tutus.t = e.timeStamp; });
  ["pointerup", "pointercancel", "lostpointercapture"].forEach(function (o) { el.addEventListener(o, function () { if (!tutus) return; tutus = null; if (az) hiz = 0; hiz = Math.max(-1.6, Math.min(1.6, hiz)); }); });
  el.addEventListener("keydown", function (e) { var y = { ArrowLeft: -1, ArrowDown: -1, ArrowRight: 1, ArrowUp: 1 }[e.key]; if (!y) return; e.preventDefault(); hiz = 0; kare = Math.round(kare) + y; ciz(); });

  f.addEventListener("input", hesap); f.addEventListener("submit", function (e) { e.preventDefault(); }); hesap();
  $("[data-iste]").addEventListener("click", function () { var h = hesap(), s = h.s; window.ornekMesaj("Merhaba, " + A[s.a].ad + " ayar " + { sari: "sarı", beyaz: "beyaz", roze: "roze" }[s.r] + " " + M[s.m].ad + " yaptırmak istiyorum.\nÖlçü " + s.o + ", yaklaşık " + say(h.g) + " gram, bugünkü tutarı " + tl(h.t) + ".\nAtölyeye ne zaman gelebilirim?"); });

  // --- ekranda ölçü: 1 lira 26,15 mm
  var ay = $("#ayarla"), bu = $("#bul"), para = $("[data-para]"), hal = $("[data-halka]");
  function olc() { var p = +ay.value, mm = p / 26.15, c = cevre(bu.value) / Math.PI * mm; para.style.width = para.style.height = p + "px"; hal.style.width = hal.style.height = c + "px"; $("[data-bul]").textContent = bu.value; }
  ay.addEventListener("input", olc); bu.addEventListener("input", olc); olc();
  $("[data-kullan]").addEventListener("click", function () { f.elements.olcu.value = bu.value; hesap(); $(".tezgah").scrollIntoView({ behavior: az ? "auto" : "smooth" }); });

  // --- eski altın
  var hf = $(".hurda form"); function hurda() { var g = parseFloat($("#hg").value.replace(",", ".")); $("[data-hurda]").textContent = g > 0 && g < 5000 ? tl(Math.round(g * hf.elements.ha.value / 1000 * HAS * .98 / 10) * 10) : "Gramı yazın"; }
  hf.addEventListener("input", hurda); hf.addEventListener("submit", function (e) { e.preventDefault(); }); hurda();
})();
