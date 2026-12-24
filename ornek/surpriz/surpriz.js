// Sürpriz sayfa: kurdele parmakla kare kare çözülür, kutu açılır, mumlar tek tek söner.
(function () {
  "use strict";
  var IMG = "../img/ornek/surpriz/", D = document, $ = function (s) { return D.querySelector(s); };
  var sakin = matchMedia("(prefers-reduced-motion: reduce)").matches;
  var sahne = $(".sahne"), kare = $(".kare"), tuval = $(".tuval"), c = tuval.getContext("2d"), dt = $(".duman"), d = dt.getContext("2d");
  var etiket = $(".etiket"), etiketAd = etiket.querySelector("span"), isik = $(".isik");
  var W = 1200, H = 900, COZ = 26, SON = 73;       // 0-25 kurdele çözülür, 26-72 kutu açılır
  var dar = matchMedia("(max-aspect-ratio: 3/5)").matches, kutu, mum, YER = window.SURPRIZ_YER;

  /* İsim: etikette, başlıkta ve mektupta aynı anda değişir */
  function adYaz(a) {
    a = (a || "").replace(/\s+/g, " ").trim().slice(0, 14) || "Elif";
    a = a.charAt(0).toLocaleUpperCase("tr") + a.slice(1);
    D.querySelectorAll("[data-ad]").forEach(function (e) { e.textContent = a; });
    etiketAd.style.fontSize = Math.min(196, 1180 / Math.max(4, a.length)) + "px";
  }
  $("#isim").addEventListener("input", function () { adYaz(this.value); });
  $("[data-isimlik]").addEventListener("submit", function (e) { e.preventDefault(); $("#isim").blur(); });

  /* Etiketteki yazı, kâğıdın perspektifine oturur (dört köşe eşlemesi) */
  function koseler(q) {
    var w = 600, h = 230, p = q.map(function (a) { return [a[0] * kare.offsetWidth, a[1] * kare.offsetHeight]; });
    var x0 = p[0][0], y0 = p[0][1], x1 = p[1][0], y1 = p[1][1], x2 = p[2][0], y2 = p[2][1], x3 = p[3][0], y3 = p[3][1];
    var dx1 = x1 - x2, dx2 = x3 - x2, dx3 = x0 - x1 + x2 - x3, dy1 = y1 - y2, dy2 = y3 - y2, dy3 = y0 - y1 + y2 - y3, t = dx1 * dy2 - dx2 * dy1;
    var g = (dx3 * dy2 - dx2 * dy3) / t, hh = (dx1 * dy3 - dx3 * dy1) / t;
    var a = x1 - x0 + g * x1, b = x3 - x0 + hh * x3, dd = y1 - y0 + g * y1, e = y3 - y0 + hh * y3;
    etiket.style.transform = "matrix3d(" + [a / w, dd / w, 0, g / w, b / h, e / h, 0, hh / h, 0, 0, 1, 0, x0, y0, 0, 1].join(",") + ")";
  }
  function etiketKur(i) {
    var q = YER.etiket[Math.max(0, i - COZ + 1)];
    if (!q || (i > 0 && q[0][1] > 1.05)) { etiket.classList.remove("hazir"); return; }
    koseler(q); etiket.classList.add("hazir");
  }

  function ciz(r, saydam) {
    if (!r) return;
    c.globalAlpha = saydam === undefined ? 1 : saydam;
    c.drawImage(r, (W - r.width * (H / r.height)) / 2, 0, r.width * (H / r.height), H);
    c.globalAlpha = 1;
  }
  function soz(ad) {
    var odakta = $(".soz").contains(D.activeElement) || D.activeElement === D.body;
    D.querySelectorAll("[data-soz]").forEach(function (e) { var a = e.dataset.soz === ad; e.hidden = !a; e.classList.toggle("gecis", a); if (a && odakta) { var g = e.querySelector("button,a"); if (g) g.focus({ preventScroll: true }); } });
  }

  /* 1. Kurdele */
  var tur = 0;                                    // her baştan başlatmada artar, eski zamanlayıcılar buna bakıp durur
  var hedef = 0, simdi = 0, tutan = null, basY = 0, sonY = 0, basX = 0, basla = 0, oynat = false, sonCizilen = -1, dongu = 0;
  function kapali() { return sahne.dataset.hal === "kapali" && !oynat; }
  function adim() {
    dongu = 0;
    if (!kapali()) return;
    simdi += (hedef - simdi) * 0.28;
    if (Math.abs(hedef - simdi) < 0.02) simdi = hedef;
    var i = Math.round(simdi * (COZ - 1)), r = kutu.al(i);
    for (var n = 1; n < 4; n++) kutu.al(Math.min(COZ - 1, i + n));
    if (r) { ciz(r); sonCizilen = i; tuval.style.opacity = i > 0 ? 1 : 0; }
    if (simdi !== hedef || !r) dongu = requestAnimationFrame(adim);
  }
  function uyan() { if (!dongu) dongu = requestAnimationFrame(adim); }
  sahne.addEventListener("pointerdown", function (e) {
    if (!kapali() || e.target.closest("button,input,label,a") || sakin) return;
    tutan = e.pointerId; basY = sonY = e.clientY; basX = e.clientX; basla = hedef; sahne.setPointerCapture(tutan); sahne.classList.add("tutuyor");
  });
  sahne.addEventListener("pointermove", function (e) {
    if (e.pointerId === tutan && kapali()) {
      if (e.clientY < basY - 4 && Math.abs(e.clientX - basX) < 60 && !hedef) { scrollBy(0, sonY - e.clientY); sonY = e.clientY; return; } // yukarı kaydıran sayfayı gezsin
      sonY = e.clientY;
      var yol = Math.max(e.clientY - basY, Math.abs(e.clientX - basX) * 0.8);
      hedef = Math.max(0, Math.min(1, basla + yol / (sahne.clientHeight * 0.34))); uyan();
    }
    if (sahne.dataset.hal === "mum") ustunden(e);
  });
  function birak(e) {
    if (e.pointerId !== tutan) return;
    tutan = null; sahne.classList.remove("tutuyor");
    if (!kapali()) return;
    if (hedef > 0.45) ac(); else { hedef = 0; uyan(); }
  }
  sahne.addEventListener("pointerup", birak); sahne.addEventListener("pointercancel", birak);
  $("[data-ac]").addEventListener("click", function () { ac(); });

  /* 2. Kutu açılır */
  function mumYukle() { if (!mum || mum.hata) mum = new Kareler(IMG + (dar ? "mum-dar.bin" : "mum.bin"), 12); return mum; }
  function ac() {
    if (oynat || sahne.dataset.hal !== "kapali") return;
    var bu = tur; oynat = true; mumYukle(); if (kutu.hata) kutu = kutuAc();
    sahne.classList.add("oynuyor"); D.querySelector('[data-soz="kapali"]').hidden = true;
    if (!isik.src) isik.src = IMG + "isik.webp";
    if (sakin) { kutu.coz(SON - 1).then(function (r) { if (bu !== tur) return; ciz(r); mumHali(); }, function () { if (bu === tur) sorun(); }); return; }
    var i0 = Math.max(0, sonCizilen), t0 = 0, son = -1, HIZ = 25, sonKare = performance.now();
    var bekci = setTimeout(function () { if (bu === tur && son < 0) { bu = -1; sorun(); } }, 12000);
    kutu.bekle(Math.min(SON - 1, i0 + 14)).then(function () {
      requestAnimationFrame(function tik(t) {
        if (bu !== tur) return;
        if (!t0) t0 = sonKare = t;
        if (kutu.hata || t - sonKare > 5000) { sorun(); return; }
        var i = Math.min(SON - 1, i0 + Math.floor((t - t0) / 1000 * HIZ));
        if (i > son + 1 && son >= 0) i = son + 1 + (kutu.var(son + 2) && kutu.acik.get(son + 2) && kutu.acik.get(son + 2).resim ? 1 : 0);
        i = Math.min(i, SON - 1);
        for (var n = 0; n < 7; n++) kutu.al(Math.min(SON - 1, i + n));
        var r = i !== son && kutu.al(i);
        if (r) { ciz(r); tuval.style.opacity = 1; etiketKur(i); son = i; sonKare = t; clearTimeout(bekci); t0 = Math.max(t0, t - (i - i0 + 1) / HIZ * 1000); }
        if (son < SON - 1) requestAnimationFrame(tik); else mumHali();
      });
    }).catch(function () { clearTimeout(bekci); if (bu === tur) sorun(); });
  }
  // Kareler inmezse hediye yine görünsün.
  function sorun() { etiket.classList.remove("hazir"); isik.src = IMG + "isik.webp"; bitir(); }

  /* 3. Mumlar */
  var yanan = 31, eski = null, yeni = null, gecis = 1, titre = 0, dumanlar = [], sonT = 0, mumDongu = 0;
  // ışık ve duman lekeleri bir kez çizilir, sonra yalnızca damgalanır
  function leke(duraklar) {
    var t = D.createElement("canvas"), x = t.getContext("2d"), g = x.createRadialGradient(64, 64, 0, 64, 64, 64); t.width = t.height = 128;
    duraklar.forEach(function (q) { g.addColorStop(q[0], q[1]); }); x.fillStyle = g; x.fillRect(0, 0, 128, 128); return t;
  }
  var HALE = leke([[0, "rgba(255,176,84,1)"], [.22, "rgba(255,140,50,.4)"], [1, "rgba(255,110,30,0)"]]), IS = leke([[0, "rgba(214,200,196,1)"], [1, "rgba(214,200,196,0)"]]);
  function mumHali() {
    var bu = tur; tuval.style.opacity = 1; oynat = false; sahne.dataset.hal = "mum"; sahne.classList.remove("oynuyor"); etiket.classList.remove("hazir"); soz("mum");
    mumYukle().bekle(36).then(function () { if (bu !== tur) return; sonT = 0; if (!mumDongu) mumDongu = requestAnimationFrame(mumCiz); }).catch(function () { if (bu === tur) sorun(); });
  }
  function sira() { return yanan === 31 ? [31, 32, 33, 34, 35, 36][Math.floor(titre) % 6] : yanan; }
  // Duman yüzeyi yalnız mumların çevresi kadar; tabletin yükü azalsın
  var DX = Math.min.apply(0, YER.mum.map(function (m) { return m[0]; })) * W - 130, DY = Math.min.apply(0, YER.mum.map(function (m) { return m[1]; })) * H - 190,
    DW = Math.ceil(Math.max.apply(0, YER.mum.map(function (m) { return m[0]; })) * W + 130 - DX), DH = Math.ceil(Math.max.apply(0, YER.mum.map(function (m) { return m[1]; })) * H + 120 - DY);
  dt.width = DW; dt.height = DH; dt.style.left = DX / W * 100 + "%"; dt.style.top = DY / H * 100 + "%"; dt.style.width = DW / W * 100 + "%"; dt.style.height = DH / H * 100 + "%"; dt.style.right = dt.style.bottom = "auto"; d.setTransform(1, 0, 0, 1, -DX, -DY);
  function mumCiz(t) {
    if (sonT && t - sonT < 30) { mumDongu = requestAnimationFrame(mumCiz); return; } // saniyede 30 kare aleve yeter
    var dtm = sonT ? Math.min(60, t - sonT) : 16; sonT = t;
    mumDongu = sahne.dataset.hal === "mum" || dumanlar.length ? requestAnimationFrame(mumCiz) : 0;
    if (sahne.dataset.hal === "mum") {
      titre += dtm / 1000 * (sakin ? 0 : 7);
      var r = mum.al(sira()); mum.al([31, 32, 33, 34, 35, 36][Math.floor(titre + 1) % 6]);
      if (r && r !== yeni) { yeni = r; gecis = 0; }
      if (yeni && gecis < 1) { gecis = Math.min(1, gecis + dtm / (yanan === 31 ? 150 : 130)); if (yeni.width) ciz(yeni, sakin ? 1 : Math.max(.25, gecis)); }
    }
    d.clearRect(DX, DY, DW, DH); d.globalCompositeOperation = "lighter";
    if (sahne.dataset.hal === "mum") YER.mum.forEach(function (m, i) {
      if (!(yanan >> i & 1)) return;
      var x = m[0] * W, y = m[1] * H, g = .15 + (sakin ? 0 : .035 * Math.sin(t / 90 + i * 2) + .02 * Math.sin(t / 37 + i)), R = 105;
      d.globalAlpha = g * 1.9; d.drawImage(HALE, x - R, y - R, 2 * R, 2 * R);
    });
    dumanlar = dumanlar.filter(function (p) {
      p.o += dtm / p.s; if (p.o >= 1) return false; if (p.o <= 0) return true;
      var x = p.x + Math.sin(p.f + p.o * 5) * 16 * p.o * p.y2, y = p.y - p.o * 150, R = 5 + p.o * 26, a = .13 * (1 - p.o) * Math.min(1, p.o * 8);
      d.globalAlpha = a; d.drawImage(IS, x - R, y - R, 2 * R, 2 * R); return true;
    });
    d.globalAlpha = 1;
  }
  function sondur(i) {
    if (!(yanan >> i & 1)) return;
    yanan &= ~(1 << i); mum.al(yanan);
    if (!sakin) for (var n = 0; n < 28; n++) dumanlar.push({ x: YER.mum[i][0] * W + 3, y: YER.mum[i][1] * H + 8, o: -n * .034, s: 2100, f: i + n * .06, y2: i % 2 ? 1 : -1 });
    var bu = tur; if (!yanan) setTimeout(function () { if (bu === tur) bitir(); }, sakin ? 200 : 1300);
  }
  function ustunden(e) {
    var k = kare.getBoundingClientRect(), x = (e.clientX - k.left) / k.width, y = (e.clientY - k.top) / k.height;
    YER.mum.forEach(function (m, i) { if (Math.abs(x - m[0]) < .022 && Math.abs(y - m[1]) < .085) sondur(i); });
  }
  sahne.addEventListener("pointerdown", function (e) { if (sahne.dataset.hal === "mum" && !e.target.closest("button")) ustunden(e); });
  $("[data-ufle]").addEventListener("click", function () {
    var bu = tur;
    [1, 4, 0, 2, 3].sort(function (a, b) { return YER.mum[a][0] - YER.mum[b][0]; }).forEach(function (i, n) { setTimeout(function () { if (bu === tur) sondur(i); }, sakin ? 0 : n * 130); });
  });

  /* 4. Işıklar gelir */
  function bitir() {
    if (sahne.dataset.hal === "son") return;
    sahne.dataset.hal = "son"; oynat = false; sahne.classList.remove("oynuyor"); isik.hidden = false;
    var goster = function () { requestAnimationFrame(function () { isik.classList.add("yandi"); }); soz("son"); };
    if (isik.decode) isik.decode().then(goster, goster); else goster();
  }
  $("[data-bastan]").addEventListener("click", function () {
    tur++; sahne.dataset.hal = "kapali"; sahne.classList.remove("oynuyor"); oynat = false; sayac = 0; yanan = 31; hedef = simdi = 0; sonCizilen = -1; yeni = null; dumanlar = []; d.clearRect(DX, DY, DW, DH);
    isik.classList.remove("yandi"); isik.hidden = true; tuval.style.opacity = 0; soz("kapali"); etiketKur(0); biletKur();
    scrollTo({ top: 0, behavior: sakin ? "auto" : "smooth" }); $("[data-ac]").focus({ preventScroll: true });
  });

  /* Fotoğraflar: tutulur, kaydırılır; telefonda deste gibi arkaya geçer */
  var masa = $("[data-masa]"), baskilar = [].slice.call(masa.children), genis = matchMedia("(min-width: 761px)");
  var DUZEN = [[-37, -8, -7], [-13, 9, 4], [12, -7, -3], [36, 8, 6]], DESTE = [[0, 0, -3], [3, -2, 4], [-3, 2, -7], [1, 3, 8]], sirasi = [3, 1, 2, 0].map(function (n) { return baskilar[n]; }); // alttakiler önce; yazılar açıkta kalsın
  function diz() {
    sirasi.forEach(function (b, i) {
      var n = baskilar.indexOf(b), q = genis.matches ? DUZEN[n] : DESTE[sirasi.length - 1 - i];
      b.style.setProperty("--x", q[0] / 100 * (genis.matches ? masa.clientWidth : 320) + "px"); b.style.setProperty("--y", q[1] / 100 * masa.clientHeight * (genis.matches ? 1.3 : .6) + "px"); b.style.setProperty("--d", q[2] + "deg");
      b.style.zIndex = i + 1; b.setAttribute("aria-hidden", !genis.matches && i < sirasi.length - 1 ? "true" : "false");
    });
  }
  function usteAl(b) { sirasi.splice(sirasi.indexOf(b), 1); sirasi.push(b); sirasi.forEach(function (x, i) { x.style.zIndex = i + 1; }); }
  function arkaya(b) { sirasi.splice(sirasi.indexOf(b), 1); sirasi.unshift(b); diz(); }
  baskilar.forEach(function (b) {
    var bx, by, sx, sy, id = null, vx = 0, px = 0, pt = 0;
    b.addEventListener("pointerdown", function (e) {
      if (e.button) return; id = e.pointerId; b.setPointerCapture(id); bx = px = e.clientX; by = e.clientY; pt = e.timeStamp; vx = 0;
      sx = parseFloat(b.style.getPropertyValue("--x")) || 0; sy = parseFloat(b.style.getPropertyValue("--y")) || 0; if (genis.matches) usteAl(b); b.classList.add("tutulan");
    });
    b.addEventListener("pointermove", function (e) {
      if (e.pointerId !== id) return;
      vx = .7 * vx + .3 * (e.clientX - px) / Math.max(1, e.timeStamp - pt); px = e.clientX; pt = e.timeStamp;
      b.style.setProperty("--x", sx + e.clientX - bx + "px"); b.style.setProperty("--y", sy + e.clientY - by + "px"); b.style.setProperty("--d", Math.max(-16, Math.min(16, vx * 9 + (e.clientX - bx) * .02)) + "deg");
    });
    function bitti(e) {
      if (e.pointerId !== id) return; id = null; b.classList.remove("tutulan");
      var yol = e.clientX - bx;
      if (!genis.matches) { if (Math.abs(yol) > 70 || Math.abs(vx) > .5) { b.style.setProperty("--x", Math.sign(yol || vx) * innerWidth * .8 + "px"); setTimeout(function () { arkaya(b); }, sakin ? 0 : 230); } else diz(); return; }
      var m = masa.clientWidth / 2, x = Math.max(-m, Math.min(m, sx + yol + vx * 120)), y = Math.max(-masa.clientHeight / 2, Math.min(masa.clientHeight / 2, sy + e.clientY - by));
      b.style.setProperty("--x", x + "px"); b.style.setProperty("--y", y + "px");
    }
    b.addEventListener("pointerup", bitti); b.addEventListener("pointercancel", bitti);
  });
  $("[data-sonraki]").addEventListener("click", function () { arkaya(sirasi[sirasi.length - 1]); });
  var masaEn = 0; function masaBak() { if (masa.clientWidth !== masaEn) { masaEn = masa.clientWidth; diz(); } }
  addEventListener("resize", masaBak); masaBak();
  $("[data-foto-ipucu]").textContent = genis.matches ? "Fotoğrafları tutup masanın üstünde gezdirebilirsin." : "Alttakini görmek için üstteki fotoğrafı yana kaydır.";

  /* Bilet: gerçek kazıma */
  var bilet = $("[data-bilet]"), kz = $("[data-kazi]"), k = kz.getContext("2d", { willReadFrequently: true }), ic = $("[data-bilet-ic]"), varak = new Image(), kaziyor = null, sayac = 0;
  function biletKur() {
    bilet.classList.remove("acik"); ic.setAttribute("aria-hidden", "true"); $("[data-kaziyo]").disabled = false;
    kz.width = 1000; kz.height = 500; k.globalCompositeOperation = "source-over"; k.fillStyle = "#B98B4A"; k.fillRect(0, 0, 1000, 500);
    if (varak.naturalWidth) k.drawImage(varak, 0, 0, 1000, 500);
  }
  function biletAc() { bilet.classList.add("acik"); ic.removeAttribute("aria-hidden"); if (D.activeElement === $("[data-kaziyo]")) ic.focus({ preventScroll: true }); }
  function kazi(e) {
    var b = kz.getBoundingClientRect(), x = (e.clientX - b.left) / b.width * 1000, y = (e.clientY - b.top) / b.height * 500;
    k.globalCompositeOperation = "destination-out"; k.lineCap = k.lineJoin = "round"; k.lineWidth = 74;
    k.beginPath(); k.moveTo(kaziyor[0], kaziyor[1]); k.lineTo(x + .1, y); k.stroke();
    // kenarda kalan ince pullar
    for (var i = 0; i < 5; i++) { k.beginPath(); k.arc(x + (Math.random() - .5) * 96, y + (Math.random() - .5) * 96, 2 + Math.random() * 7, 0, 7); k.fill(); }
    kaziyor = [x, y];
    if (++sayac % 8 === 0) { var p = k.getImageData(0, 0, 1000, 500).data, n = 0; for (var j = 3; j < p.length; j += 400) if (p[j] < 40) n++; if (n / (p.length / 400) > .5) biletAc(); }
  }
  kz.addEventListener("pointerdown", function (e) { kz.setPointerCapture(e.pointerId); var b = kz.getBoundingClientRect(); kaziyor = [(e.clientX - b.left) / b.width * 1000, (e.clientY - b.top) / b.height * 500]; kazi(e); });
  kz.addEventListener("pointermove", function (e) { if (kaziyor) kazi(e); });
  ["pointerup", "pointercancel"].forEach(function (a) { kz.addEventListener(a, function () { kaziyor = null; }); });
  $("[data-kaziyo]").addEventListener("click", biletAc);
  varak.onload = function () { if (!sayac) biletKur(); }; varak.src = IMG + "varak.webp"; biletKur();

  /* Açılış */
  adYaz(""); etiketKur(0);
  addEventListener("resize", function () { if (sahne.dataset.hal === "kapali" && !oynat) etiketKur(0); });
  function kutuAc() { return new Kareler(IMG + (dar ? "kutu-dar.bin" : "kutu.bin"), 16); }
  if (sakin) $("[data-kurdele-ipucu]").textContent = "Açmak için düğmeye bas.";
  kutu = kutuAc();
  kutu.bekle(SON - 1).then(function () { if (!(navigator.connection && navigator.connection.saveData)) mumYukle(); }, function () {});
})();
