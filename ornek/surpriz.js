// Sürpriz sayfa örneği. Hediyeler Blender'da çizildi: her biri 72 karede tam tur döner, 44 karede açılır.
// Parmakla çevirince kare değişir, bırakınca parmağın hızıyla süzülür; dokununca öne döner ve açılır.
(function () {
  "use strict";
  var D = document, $ = function (id) { return D.getElementById(id); };
  var az = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var sahne = $("sahne"), kare = $("kare"), durgun = $("durgun"), tuval = $("tuval"), tut = $("tut"), alt = $("s-alt"), kart = $("s-kart"), yuk = $("yuk"), anilar = $("anilar"), cv = $("konfeti"), acBtn = $("ac");
  if (!sahne || !tuval || !window.Kareler) return;
  var c = tuval.getContext("2d"), KLASOR = "../img/ornek/surpriz/", SURUM = "?v=1", TUR = 72, AC = 44, SON = TUR + AC - 1;
  var kucuk = Math.min(screen.width, screen.height) < 600 || (navigator.connection && navigator.connection.saveData);

  var H = {
    kutu: { ad: "Kadife kutuyu", alt: "Şampanya rengi saten kurdeleyle bağlanmış, şarap rengi kadife hediye kutusu", altAcik: "Açılmış kadife kutu: ipek kâğıdın üstünde İyi ki doğdun yazan bir kart, yanında kurdeleli kapak", ipucu: "Kutuyu parmağınla çevir, açmak için dokun.", ust: "25 yaşın kutlu olsun", baslik: "Yeni yaşın sana güzel haberler getirsin.", metin: "Uzun yollar, bol kahkaha ve sevdiklerinle geçen sakin akşamlar dileriz. Bu sayfa senin için hazırlandı; ne zaman açsan bugünü hatırla.", imza: "Seni sevenler", efekt: "konfeti" },
    mektup: { ad: "Mühürlü mektubu", alt: "Pirinç ayakta duran, bordo mumla mühürlenmiş kâğıt zarf", altAcik: "Açılmış zarf ve içinden çıkan, Sevgili Ece diye başlayan mektup", ipucu: "Çevir, arkasında adın yazıyor. Mühre dokun, açılsın.", ust: "Sana bir mektup var", baslik: "Sevgili Ece,", metin: "Bu satırları yazarken ilk tanıştığımız günü düşündüm. İyi ki varsın. Yeni yaşın, bugüne kadarki en güzel sayfan olsun.", imza: "Deniz", efekt: "toz" },
    ani: { ad: "Anı kutusunu", alt: "Pirinç köşeli, üstünde Anılarımız yazan ceviz kutu", altAcik: "Açık anı kutusu: kadife astarın önünde dört fotoğraf ve kurdeleyle bağlı mektuplar", ipucu: "Kutuyu çevir, açmak için dokun.", ust: "Birlikte geçen bir yıl", baslik: "En güzel anlarımız burada.", metin: "Bir fotoğrafa dokun, yakından bak. Yeni yaşında da birlikte yenilerini biriktirelim.", imza: "Seni sevenler", efekt: "konfeti" }
  };
  var SIRA = ["kutu", "mektup", "ani"], secili = "kutu", acik = false, mesgul = false, kutular = {};

  /* --- Kareler --- */
  function yukle(ad) {
    if (!kutular[ad] || kutular[ad].hata) kutular[ad] = new Kareler(KLASOR + ad + (kucuk ? "-k" : "") + ".bin" + SURUM, 22);
    return kutular[ad];
  }
  var basili = -1;
  function bas(i) {   // i. kareyi tuvale basar; hazır değilse en yakın hazır kareyi bekler
    var k = kutular[secili]; if (!k) return false;
    var r = k.al(i); if (!r) return false;
    if (tuval.width !== r.width) { tuval.width = r.width; tuval.height = r.height; }
    c.drawImage(r, 0, 0); basili = i;
    if (!tuval.classList.contains("var")) tuval.classList.add("var");
    durgun.classList.add("soluk"); return true;
  }
  function dinlen(hal) {   // hareket bitince keskin, büyük görsele geçer
    var ad = secili, yol = KLASOR + ad + "-" + hal + ".webp" + (hal === "kapali" && ad === "kutu" ? "" : SURUM), g = new Image();
    durgun.alt = hal === "acik" ? H[ad].altAcik : H[ad].alt;
    g.src = yol;
    (g.decode ? g.decode() : Promise.resolve()).catch(function () {}).then(function () {
      if (ad !== secili || (hal === "acik") !== acik || mesgul || surukle || hiz) return;
      if (hal === "kapali" && mod(Math.round(aci)) !== 0) return;
      if (durgun.getAttribute("src") !== yol) durgun.src = yol;
      durgun.classList.remove("soluk");
      setTimeout(function () { if (!durgun.classList.contains("soluk")) { tuval.classList.remove("var"); basili = -1; } }, 380);
    });
  }

  /* --- Çevirme --- */
  var aci = 0, hiz = 0, surukle = false, oynadi = false, raf = 0, basX = 0, sonX = 0, sonT = 0, dokundu = false;
  function mod(a) { return ((a % TUR) + TUR) % TUR; }
  function don() {
    raf = 0;
    if (mesgul || acik) return;
    if (!surukle) { hiz *= 0.93; if (Math.abs(hiz) < 0.02) hiz = 0; aci += hiz; }
    var i = mod(Math.round(aci)), k = kutular[secili], yon = hiz < 0 ? -1 : 1;
    if (i !== basili) bas(i);
    if (k) for (var n = 1; n < 6; n++) k.al(mod(i + n * yon));
    if (k) { k.al(mod(i - yon)); k.al(mod(i - 2 * yon)); }
    if (surukle || hiz || basili !== i) raf = requestAnimationFrame(don);
    else if (i === 0) dinlen("kapali");
  }
  function uyan() { if (!raf) raf = requestAnimationFrame(don); }
  tut.addEventListener("pointerdown", function (e) {
    if (acik || mesgul) return;
    surukle = true; oynadi = false; dokundu = true; basX = sonX = e.clientX; sonT = performance.now(); hiz = 0;
    try { tut.setPointerCapture(e.pointerId); } catch (h) {}
    uyan();
  });
  tut.addEventListener("pointermove", function (e) {
    if (!surukle) return;
    if (Math.abs(e.clientX - basX) > 6) oynadi = true;
    var dx = (e.clientX - sonX) * TUR / (kare.clientWidth * 1.15), t = performance.now();
    aci += dx; hiz = dx * 16 / Math.max(8, t - sonT); sonX = e.clientX; sonT = t; uyan();
  });
  function birak(e) {
    if (!surukle) return; surukle = false;
    if (performance.now() - sonT > 80) hiz = 0;
    if (e.type === "pointercancel") oynadi = true;
    hiz = Math.max(-3, Math.min(3, hiz)); uyan();
  }
  tut.addEventListener("pointerup", birak); tut.addEventListener("pointercancel", birak);
  tut.addEventListener("keydown", function (e) {
    if (e.key !== "ArrowLeft" && e.key !== "ArrowRight" || acik || mesgul) return;
    e.preventDefault(); dokundu = true; if (az) aci += e.key === "ArrowLeft" ? -4 : 4; else hiz = e.key === "ArrowLeft" ? -0.6 : 0.6; uyan();
  });
  tut.addEventListener("click", function () { if (oynadi) { oynadi = false; return; } if (!acik) ac(); });

  /* --- Sırayla kare oynatma --- */
  function oynat(a, b, sn, bitti, her) {   // a'dan b'ye, saniyede sn kare; kare gecikirse bekler, atlamaz
    var ad = secili, k = yukle(ad), yon = b >= a ? 1 : -1, i = a - yon, t0 = 0, sonIlerleme = performance.now();
    (function tik(t) {
      if (ad !== secili) return;
      if (!t0) t0 = t;
      if (k.hata || t - sonIlerleme > 6000) { bitti(true); return; }
      var h = i + yon; for (var n = 0; n < 8; n++) { var q = h + n * yon; if ((b - q) * yon >= 0) k.al(q); }
      if (t - t0 >= Math.abs(h - a) * 1000 / sn && bas(h)) {
        i = h; sonIlerleme = t; if (her) her(i);
        var gec = t - t0 - Math.abs(h - a) * 1000 / sn; if (gec > 2000 / sn) t0 += gec;
      }
      if (i === b) bitti(false); else requestAnimationFrame(tik);
    })(performance.now());
  }

  /* --- Hediye seçimi --- */
  var sekmeler = Array.prototype.slice.call(D.querySelectorAll("[data-sec]"));
  function sec(ad, odakla) {
    if (!H[ad] || ad === secili) return;
    if (acik) kartKapat();
    acik = mesgul = false; secili = ad; aci = hiz = 0; basili = -1; D.body.classList.remove("s-acik"); tut.setAttribute("aria-expanded", "false"); anilar.hidden = true;
    tuval.classList.remove("var"); durgun.src = KLASOR + ad + "-kapali.webp" + (ad === "kutu" ? "" : SURUM); durgun.alt = H[ad].alt; durgun.classList.remove("soluk");
    sahne.setAttribute("data-hediye", ad); $("tut-ad").textContent = H[ad].ad + " aç. Ok tuşlarıyla çevrilir."; alt.textContent = H[ad].ipucu; yuk.textContent = "";
    sekmeler.forEach(function (b) { var on = b.getAttribute("data-sec") === ad; b.setAttribute("aria-selected", on ? "true" : "false"); b.tabIndex = on ? 0 : -1; if (on && odakla) b.focus(); });
    yukle(ad); tanit();
  }
  sekmeler.forEach(function (b, i) {
    b.tabIndex = b.getAttribute("aria-selected") === "true" ? 0 : -1;
    b.addEventListener("click", function () { dokundu = false; sec(b.getAttribute("data-sec")); });
    b.addEventListener("keydown", function (e) {
      if (e.key !== "ArrowRight" && e.key !== "ArrowLeft") return;
      e.preventDefault(); sec(sekmeler[(i + (e.key === "ArrowRight" ? 1 : -1) + sekmeler.length) % sekmeler.length].getAttribute("data-sec"), true);
    });
  });
  // İlk gelişte hediye bir kez öne doğru döner; çevrilebildiği anlaşılsın
  function tanit() {
    if (az) return; var ad = secili, k = yukle(ad);
    k.bekle(TUR - 1).then(function () { return k.coz(TUR - 16); }).then(function () {
      if (ad !== secili || dokundu || acik || mesgul) return;
      aci = -16; hiz = 1.12; bas(TUR - 16); uyan();
      setTimeout(function duz() { if (ad !== secili || surukle || acik || mesgul || dokundu) return; if (hiz) { setTimeout(duz, 60); return; } oneDon(function () { dinlen("kapali"); }); }, 200);
    }).catch(function () {});
  }
  function oneDon(sonra) {   // en kısa yoldan ön yüze
    var b = Math.round(aci / TUR) * TUR, a = aci, sure = az ? 0 : Math.min(650, 120 + Math.abs(b - a) * 22), t0 = performance.now(), ad = secili;
    hiz = 0;
    (function tik(t) {
      if (ad !== secili || surukle) return;
      var p = sure ? Math.min(1, Math.max(0, (t - t0) / sure)) : 1, e = 1 - Math.pow(1 - p, 3); aci = a + (b - a) * e;
      var i = mod(Math.round(aci)); if (i !== basili && Math.abs(b - a) > .5) bas(i);
      if (p < 1) requestAnimationFrame(tik); else { aci = 0; sonra(); }
    })(t0);
  }

  /* --- Açma ve kapama --- */
  function kartAc() {
    Array.prototype.forEach.call(kart.querySelectorAll("[data-k]"), function (e) { e.textContent = H[secili][e.getAttribute("data-k")]; });
    D.body.classList.add("s-acik"); alt.textContent = ""; kart.hidden = false;
    requestAnimationFrame(function () { requestAnimationFrame(function () { kart.classList.add("cikti"); }); });
    kart.focus({ preventScroll: true });
    if (kart.getBoundingClientRect().top > innerHeight * .8) kart.scrollIntoView({ behavior: az ? "auto" : "smooth", block: "nearest" });
  }
  function kartKapat() {
    kart.classList.remove("cikti"); kart.hidden = true; D.body.classList.remove("s-acik"); alt.textContent = H[secili].ipucu; anilar.hidden = true;
    Array.prototype.forEach.call(anilar.querySelectorAll(".one"), kucult);
  }
  function ac() {
    if (acik || mesgul) return; mesgul = true; tut.setAttribute("aria-expanded", "true");
    var ad = secili, k = yukle(ad), bitir = function (hata) {
      if (ad !== secili) return; mesgul = false; acik = true; yuk.textContent = ""; anilar.hidden = ad !== "ani";
      if (hata) { tuval.classList.remove("var"); } dinlen("acik"); if (kart.hidden) kartAc();
    };
    if (az) { acik = true; mesgul = false; anilar.hidden = ad !== "ani"; tuval.classList.remove("var"); dinlen("acik"); kartAc(); return; }
    var bekliyor = setTimeout(function () { if (mesgul && ad === secili && !k.var(TUR + 6)) yuk.textContent = "Hediye hazırlanıyor"; }, 500);
    oneDon(function () {
      k.bekle(TUR + 6).then(function () {
        clearTimeout(bekliyor); if (ad !== secili) return; yuk.textContent = "";
        oynat(TUR, SON, 25, bitir, function (i) { if (i === TUR + 16) efekt(H[ad].efekt); if (i === TUR + 32) kartAc(); });
      }).catch(function () { clearTimeout(bekliyor); bitir(true); });
    });
  }
  function kapat() {
    if (!acik || mesgul) return; var ad = secili; acik = false; kartKapat(); tut.setAttribute("aria-expanded", "false");
    if (matchMedia("(max-width:860px)").matches) scrollTo({ top: 0, behavior: az ? "auto" : "smooth" });
    tut.focus({ preventScroll: true });
    if (az) { dinlen("kapali"); return; }
    mesgul = true; oynat(SON, TUR, 46, function () { if (ad !== secili) return; mesgul = false; aci = 0; bas(0); dinlen("kapali"); });
  }
  acBtn.addEventListener("click", ac); $("kapat").addEventListener("click", kapat);
  $("baska").addEventListener("click", function () { dokundu = false; sec(SIRA[(SIRA.indexOf(secili) + 1) % SIRA.length], true); if (matchMedia("(max-width:860px)").matches) scrollTo({ top: 0, behavior: az ? "auto" : "smooth" }); });

  /* --- Anı kutusu: fotoğrafa dokununca büyür --- */
  function kucult(b) { b.classList.remove("one"); b.setAttribute("aria-expanded", "false"); }
  Array.prototype.forEach.call(anilar.querySelectorAll(".ani"), function (b) {
    b.addEventListener("click", function () {
      var oldu = b.classList.contains("one"); Array.prototype.forEach.call(anilar.querySelectorAll(".one"), kucult);
      if (!oldu) { b.classList.add("one"); b.setAttribute("aria-expanded", "true"); }
    });
  });
  D.addEventListener("keydown", function (e) { if (e.key !== "Escape") return; var b = anilar.querySelector(".one"); if (b) kucult(b); else if (acik) kapat(); });

  /* --- Konfeti ve altın toz --- */
  function efekt(tur) {
    if (az || !cv) return;
    var x = cv.getContext("2d"), dpr = Math.min(2, devicePixelRatio || 1), r = cv.getBoundingClientRect(); cv.width = r.width * dpr; cv.height = r.height * dpr; x.setTransform(dpr, 0, 0, dpr, 0, 0);
    var h = kare.getBoundingClientRect(), ox = h.left - r.left + h.width * (tur === "toz" ? .5 : .42), oy = h.top - r.top + h.height * (tur === "toz" ? .42 : .5), p = [], i, sure = tur === "toz" ? 3 : 3.6;
    var renk = ["#C9A56A", "#EAD2A2", "#7E1A2E", "#A93A4E", "#F6EAD6"];
    for (i = 0; i < (tur === "toz" ? 70 : 130); i++) {
      if (tur === "toz") p.push({ x: ox + (Math.random() - .5) * h.width * .5, y: oy + (Math.random() - .3) * h.height * .3, vx: (Math.random() - .5) * .5, vy: -.4 - Math.random() * 1.3, s: .8 + Math.random() * 1.7, d: Math.random() * 6.28 });
      else { var a = -Math.PI / 2 + (Math.random() - .5) * 1.5, s = 5 + Math.random() * 10; p.push({ x: ox + (Math.random() - .5) * h.width * .2, y: oy, vx: Math.cos(a) * s, vy: Math.sin(a) * s, w: 4 + Math.random() * 5, h: 7 + Math.random() * 8, r: Math.random() * 6.28, vr: (Math.random() - .5) * .3, c: renk[i % renk.length], d: Math.random() * 6.28 }); }
    }
    var t0 = performance.now(), once = t0;
    requestAnimationFrame(function ciz(t) {
      var g = Math.max(0, (t - t0) / 1000), k = Math.min(3, Math.max(.2, (t - once) / 16.7)), son = Math.max(0, 1 - Math.max(0, g - (sure - 1.1)) / 1.1); once = t; x.clearRect(0, 0, r.width, r.height);
      p.forEach(function (q) {
        x.save();
        if (tur === "toz") { q.x += (q.vx + Math.sin(g * 2 + q.d) * .25) * k; q.y += q.vy * k; x.globalAlpha = son * (.25 + .6 * (.5 + .5 * Math.sin(g * 5 + q.d))); x.fillStyle = "#F0D9A8"; x.beginPath(); x.arc(q.x, q.y, q.s, 0, 6.283); x.fill(); }
        else { q.vy += .2 * k; q.vx *= Math.pow(.982, k); q.vy *= Math.pow(.982, k); q.x += (q.vx + Math.sin(g * 3 + q.d) * .7) * k; q.y += q.vy * k; q.r += q.vr * k; var m = Math.cos(q.r * 1.7); x.translate(q.x, q.y); x.rotate(q.r); x.globalAlpha = son * (.72 + .28 * Math.abs(m)); x.fillStyle = q.c; x.fillRect(-q.w / 2, -q.h / 2 * Math.abs(m), q.w, q.h * Math.abs(m) + 1); }
        x.restore();
      });
      if (g < sure) requestAnimationFrame(ciz); else x.clearRect(0, 0, r.width, r.height);
    });
  }

  // Sayfa açıldıktan sonra seçili hediyenin kareleri iner; ötekiler seçilince
  function basla() { yukle("kutu"); tanit(); }
  if (D.readyState === "complete") basla(); else addEventListener("load", basla);
})();
