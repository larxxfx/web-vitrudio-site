// Rehber yazısı: açık kitap. Yazı sayfadaki gerçek metindir; burada yalnız sayfalara bölünür ve sayfa çevrilir. Kitap görseli Blender'dan (acik_kitap.py). Kütüphane yok, hiçbir yere veri gitmez.
(function () {
  var KOK = document.documentElement, ok = document.querySelector("[data-kitap]"); if (!ok) { KOK.classList.remove("ok-kitap", "ok-bekle"); return; }
  var YER = {"genis":{"oran":1.5499999999999998,"sol":[17.1,16.14,32.9,62.65],"sag":[50.0,15.99,32.9,62.65],"kitap":[14.92,14.67,70.16,69.26]},"tek":{"oran":0.5391304347826087,"sol":[-83.61,9.37,90.33,74.29],"sag":[6.72,9.19,90.33,74.29],"kitap":[-90.87,7.67,195.18,81.94]}}, yer = document.currentScript.src.replace(/[^\/]*$/, ""), surum = document.currentScript.src.split("?")[1] || "", az = matchMedia("(prefers-reduced-motion: reduce)").matches, makale = ok.closest("[data-yazi]"), slug = makale.getAttribute("data-yazi"), renk = ok.getAttribute("data-kitap"), akis = ok.querySelector(".ok-akis"), PI = Math.PI;
  function el(c, ic, e) { var d = document.createElement(e || "div"); d.className = c; if (ic) d.innerHTML = ic; return d; }
  function kis(x, a, b) { return Math.min(b, Math.max(a, x)); }
  function depo(d, k, v) { try { if (v === undefined) return window[d].getItem(k); window[d].setItem(k, v); } catch (e) {} return null; }
  function css(d, o) { for (var k in o) d.style[k] = typeof o[k] === "number" ? o[k] + "px" : o[k]; return d; }

  var baslik = ok.querySelector("h1").textContent.trim(), kat = ok.querySelector(".cs-kirinti li:last-child a").textContent.trim();
  var sahne = el("ok-sahne"), masa = el("ok-masa"), resim = el("ok-resim"), pen = el("ok-pen"), yuzey = el("ok-ust"), yaprakY = el("ok-yapraklar"); [masa, resim, yuzey, yaprakY].forEach(function (d) { d.setAttribute("aria-hidden", "true"); });
  var alt = el("ok-alt", '<button type="button" class="ok-gec">Düz okuyun</button><div class="ok-cev"><button type="button" data-y="-1"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M15 5l-7 7 7 7"/></svg><span>Önceki sayfa</span></button><p aria-live="polite"></p><button type="button" data-y="1"><span>Sonraki sayfa</span><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 5l7 7-7 7"/></svg></button></div>');
  var gecDuz = el("ok-gec ok-gec-duz", "Kitap olarak okuyun", "button"); gecDuz.type = "button";
  var geri = alt.querySelector("[data-y='-1']"), ileri = alt.querySelector("[data-y='1']"), sayac = alt.querySelector("p");
  var B = null, s = 0, n = 0, S = 0, mesgul = null, acildi = false;                                   // B: ölçüler, s: açık yüz, n: sayfa sayısı, S: açılış sayısı

  /* Ölçü: kitabı ekrana sığdır, metni sayfalara böl */
  function olc() {
    var gw = ok.clientWidth, gh = ok.clientHeight, tek = gw / gh < 1.06, Y = YER[tek ? "tek" : "genis"], k = Y.kitap, bos = gh - 64, W, H;
    if (tek) { H = (bos - 12) / (k[3] / 100); W = Math.min(gw, H * .67); H = Math.min(H, W / .47); } else { W = Math.min((bos - 14) / (k[3] / 100) * Y.oran, (gw - 28) / (k[2] / 100), 1960); H = W / Y.oran; }
    var p = function (r) { return { x: r[0] / 100 * W, y: r[1] / 100 * H, w: r[2] / 100 * W, h: r[3] / 100 * H }; }, sag = p(Y.sag), sol = tek ? null : p(Y.sol), ph = sag.h, pw = sag.w, ic = pw * (tek ? .075 : .115), dis = pw * (tek ? .07 : .10), us = ph * (tek ? .070 : .098), al = ph * (tek ? .068 : .092);
    var w = Math.floor(pw - ic - dis), h = Math.floor(ph - us - al), g = tek ? 80 : Math.round(2 * ic), fs = kis(w * (tek ? .0505 : .0515), 17, tek ? 26 : 21.5);
    B = { tek: tek, W: W, H: H, sag: sag, sol: sol, pw: pw, ph: ph, py: sag.y, x0: sag.x, tx: tek ? sag.x + ic : sag.x - ic - w, ty: sag.y + us, w: w, h: h, g: g, ic: ic, dis: dis, us: us, kitap: p(k), sy: tek ? 6 - k[1] / 100 * H : Math.max(8 - k[1] / 100 * H, (bos - k[3] / 100 * H) / 2 - k[1] / 100 * H) };
    css(sahne, { width: W, height: H, left: (gw - W) / 2, top: B.sy }); ok.classList.toggle("tek", tek);
    ok.style.setProperty("--fs", fs + "px"); ok.style.setProperty("--w", w + "px"); ok.style.setProperty("--h", h + "px");
    resim.style.backgroundImage = "url(" + yer + (tek ? "tek-" : "genis-") + renk + ".webp?" + surum + ")"; masa.style.backgroundImage = tek ? "none" : "url(" + yer + "masa.webp?" + surum + ")";
    css(pen, { left: B.tx - 10, top: B.ty - 6, width: (tek ? w : 2 * w + g) + 20, height: h + 12 }); akis.classList.toggle("ok-dar", w < 430);
    css(akis, { width: tek ? w : 2 * w + g, height: h, columnWidth: w, columnGap: g }); akis.style.transform = "none";
    if (tek) { var gy = akis.querySelector(".cs-giris-yazi"); for (var im = .46; im > .12; im -= .03) { akis.style.setProperty("--im", im.toFixed(2)); if (gy.scrollHeight <= gy.clientHeight + 1) break; } }   // uzun adda resim küçülür
    n = Math.max(1, Math.round((akis.scrollWidth + g) / (w + g))); S = tek ? n : Math.ceil(n / 2); parcala();
  }
  /* Her sayfada hangi parçalar var: çevrilen yaprağa bütün yazı değil, yalnız o sayfa kopyalanır */
  var ATOM = ".cs-yazi-giris figure,.cs-giris-yazi,.cs-govde>*,.cs-yan,.cs-medya h2,.cs-medya figure", P = [], KAL = {};
  function parcala() {
    KAL = {}; var a = akis.getBoundingClientRect(), k = B.w + B.g; P = [].map.call(akis.querySelectorAll(ATOM), function (e) { var R = e.getClientRects(), f = R[0], l = R[R.length - 1]; if (!f) return { a: -1, z: -2, y: 0 }; return { a: Math.floor((f.left - a.left + 2) / k), z: Math.floor((l.left - a.left + 2) / k), y: f.top - a.top }; });
  }
  function kopya(i) {
    if (!KAL[i]) {
      var c = akis.cloneNode(true), A = c.querySelectorAll(ATOM), bas = -1, f = i; P.forEach(function (q, j) { if (q.a <= i && q.z >= i) { if (bas < 0) { bas = j; f = q.a; } } else A[j].remove(); });
      if (bas >= 0) { var e = A[bas]; e.style.setProperty("margin-top", "0", "important"); for (var u = e; u && u !== c; u = u.parentElement) u.style.setProperty("break-before", "auto", "important"); if (bas > 2 || P[bas].y > 1) { var b = el("ok-bosluk"); b.style.height = P[bas].y + "px"; e.before(b); } }
      [].slice.call(c.querySelectorAll("section,div,header,aside")).reverse().forEach(function (x) { if (!x.childElementCount && !x.textContent.trim() && !x.classList.contains("ok-bosluk")) x.remove(); }); [].forEach.call(c.querySelectorAll("[id]"), function (x) { x.removeAttribute("id"); }); css(c, { width: B.w }); kaydir(c, i - f); KAL[i] = c;
    }
    return KAL[i].cloneNode(true);
  }
  function kaydir(a, i) { a.style.transform = "translateX(" + -i * (B.w + B.g) + "px)"; }
  function ilk(k) { return B.tek ? k : 2 * k; }
  function ustyazi(i, kap) {                                                                             // sayfa başlığı ve numarası
    var sagda = B.tek || i % 2, x = (B.tek || i % 2 ? B.sag.x : B.sol.x), d = el("ok-uy " + (sagda ? "sag" : "sol")); css(d, { left: kap ? 0 : x, top: kap ? 0 : B.py, width: B.pw, height: B.ph, paddingLeft: sagda ? B.ic : B.dis, paddingRight: sagda ? B.dis : B.ic });
    if (i >= n) d.append(el("ok-son")); else if (i >= (B.tek ? 1 : 2)) { d.append(el("ok-bas")); d.firstChild.textContent = sagda && !(B.tek && i % 2 === 0) ? baslik : kat; d.append(el("ok-no")); d.lastChild.textContent = i + 1; }
    return d;
  }
  function yaz(sessiz) {
    kaydir(akis, ilk(s)); yuzey.replaceChildren(ustyazi(ilk(s))); if (!B.tek) yuzey.append(ustyazi(ilk(s) + 1)); pen.scrollLeft = pen.scrollTop = 0;
    geri.disabled = s <= 0; ileri.disabled = s >= S - 1; sayac.textContent = Math.min(n, B.tek ? s + 1 : 2 * s + 2) + " / " + n; ok.dataset.son = s >= S - 1 ? 1 : "";
    if (!sessiz) document.dispatchEvent(new CustomEvent("kitap-okuma", { detail: S > 1 ? s / (S - 1) : 1 }));
  }

  /* Bir sayfanın yüzü: kâğıt, metnin o sayfaya kaydırılmış kopyası, üst yazı. i < 0 ise boş kâğıt */
  function yuz(i, solMu) {
    var d = el("ok-yuz"), r = solMu && !B.tek ? B.sol : B.sag, z = el("ok-kagit"); css(d, { width: B.pw, height: B.ph }); css(z, { backgroundImage: resim.style.backgroundImage, backgroundSize: B.W + "px " + B.H + "px", backgroundPosition: -r.x + "px " + -r.y + "px" }); if (solMu && B.tek) z.style.transform = "scaleX(-1)"; d.append(z);
    if (i >= 0) { if (i < n) { var p = el("ok-pen"), a = kopya(i); css(p, { left: (solMu ? B.dis : B.ic) - 10, top: B.us - 6, width: B.w + 20, height: B.h + 12 }); p.append(a); d.append(p); } d.append(ustyazi(i, true)); }
    return d;
  }
  /* Kıvrılan yaprak: dikey şeritler, her biri bir öncekinin ucundan biraz daha dönmüş */
  function yaprak(on, arka) {
    var N = matchMedia("(pointer: coarse)").matches ? 10 : 12, sw = B.pw / N, k = el("ok-yaprak"), Q = []; css(k, { left: B.x0, top: B.py, width: B.pw, height: B.ph });
    for (var j = 0; j < N; j++) {
      var q = el("ok-serit"), f = el("ok-on"), b = el("ok-ar"), g1 = el("ok-g a"), g2 = el("ok-g b"), h1 = el("ok-g b"), h2 = el("ok-g a"), y1 = on.cloneNode(true), y2 = arka.cloneNode(true); css(q, { width: sw + .7, height: B.ph });
      y1.style.left = -j * sw + "px"; y2.style.left = -(B.pw - (j + 1) * sw) + .7 + "px"; f.append(y1, g1, g2); b.append(y2, h1, h2); q.append(f, b); k.append(q); Q.push([q, g1, g2, h1, h2]);
    }
    var gs = el("ok-golge sag"), gl = el("ok-golge sol"); css(gs, { left: B.x0, top: B.py, width: B.pw, height: B.ph }); css(gl, { left: B.x0 - B.pw, top: B.py, width: B.pw, height: B.ph });
    yaprakY.append(gs, gl, k);
    return {
      koy: function (p) {
        var x = 0, z = 0, L = .62, uc = 0, A = function (v) { var u = kis(p * (1 + L) - L * (1 - v), 0, 1); return PI * u * u * (3 - 2 * u); }, on = function (a) { return .52 * Math.pow(Math.max(0, Math.sin(a)), .8); }, ar = function (a) { return .30 * Math.max(0, Math.sin(a)); };
        for (var j = 0; j < N; j++) { var a = A((j + .5) / N); a = a < .02 ? 0 : a > PI - .02 ? PI : a; var b0 = A(j / N), b1 = A((j + 1) / N), q = Q[j], sn = Math.sin(a); q[0].style.transform = "translate3d(" + x.toFixed(2) + "px,0," + (z + .4).toFixed(2) + "px) rotateY(" + (-a).toFixed(4) + "rad)"; q[1].style.opacity = on(b0).toFixed(3); q[2].style.opacity = on(b1).toFixed(3); q[3].style.opacity = ar(b0).toFixed(3); q[4].style.opacity = ar(b1).toFixed(3); x += Math.cos(a) * sw; z += sn * sw; uc = Math.max(uc, z); }
        var yuk = kis(uc / B.pw, 0, 1); gs.style.opacity = yuk * .9; gs.style.setProperty("--k", kis(x / B.pw, 0, 1).toFixed(3)); gl.style.opacity = x < 0 ? yuk * .9 : 0; gl.style.setProperty("--k", kis(-x / B.pw, 0, 1).toFixed(3));
      }, sil: function () { k.remove(); gs.remove(); gl.remove(); }
    };
  }
  /* Çevirme: yön 1 ileri, -1 geri. Sürükleme de aynı yaprağı kullanır */
  function hazirla(yon) {
    var e = s, y = s + yon; if (y < 0 || y >= S) return null; var L, sabit = null, a = ilk(Math.min(e, y)), c = ilk(Math.max(e, y));   // a: önceki açılış, c: sonraki
    if (B.tek) L = yaprak(yuz(a), yuz(-1, true)); else { L = yaprak(yuz(a + 1), yuz(c, true)); sabit = el("ok-sabit"); var t = yon > 0 ? yuz(a, true) : yuz(c + 1); sabit.append(t); css(sabit, { left: yon > 0 ? B.sol.x : B.sag.x, top: B.py }); yaprakY.prepend(sabit); }
    s = y; yaz(true); L.koy(yon > 0 ? 0 : 1);
    var I = { yon: yon, p: yon > 0 ? 0 : 1, L: L, bitir: function (tamam) { L.sil(); if (sabit) sabit.remove(); if (!tamam) s = e; mesgul = null; ok.classList.remove("donuyor"); yaz(); } }; mesgul = I; ok.classList.add("donuyor"); return I;
  }
  function gotur(I, hedef, sure, hiz) {
    var b = I.p, t0 = performance.now(), d = Math.max(180, sure * Math.abs(hedef - b)); I.iptal = false;
    var ge = 0; (function kare(t) { if (I.iptal) return; ge += Math.min(40, Math.max(0, t - t0)); t0 = t; var u = kis(ge / d, 0, 1), e = hiz ? 1 - Math.pow(1 - u, 3) : u < .5 ? 2 * u * u : 1 - Math.pow(-2 * u + 2, 2) / 2; I.p = b + (hedef - b) * e; I.L.koy(I.p); if (u < 1) requestAnimationFrame(kare); else I.bitir(I.yon > 0 ? hedef === 1 : hedef === 0); })(t0);
  }
  function cevir(yon) { if (mesgul) { if (mesgul.atla) return mesgul.atla(); mesgul.iptal = true; mesgul.bitir(true); } if (az) { var y = s + yon; if (y < 0 || y >= S) return; s = y; yaz(); return; } var I = hazirla(yon); if (I) requestAnimationFrame(function () { gotur(I, yon > 0 ? 1 : 0, B.tek ? 760 : 980); }); }
  function git(k) { k = kis(k, 0, S - 1); if (k !== s && !mesgul) { s = k; yaz(); } }

  /* Açılış: kapalı cilt açılır, ilk yaprak peşinden döner */
  function kapakAc() {
    var K = B.kitap, kw = B.tek ? B.pw * 1.03 : K.x + K.w - B.x0, d = el("ok-kapak"), on = el("ok-kon"), ar = el("ok-kar"); on.style.backgroundImage = "url(" + yer + "../../oda/kapak-" + renk + ".webp)"; on.append(el("")); on.firstChild.textContent = baslik; d.append(on, ar);
    css(d, { left: B.x0, top: K.y, width: kw, height: K.h }); yaprakY.append(d); var L = B.tek ? null : yaprak(yuz(-1), yuz(ilk(s), true)), t0 = 0, bitti = false, duz = null; if (L) L.koy(0); ok.classList.add("donuyor", "aciliyor");
    var ease = function (u) { return u < .5 ? 4 * u * u * u : 1 - Math.pow(-2 * u + 2, 3) / 2; };
    function koy(t) {
      var u = ease(kis((t - 260) / 900, 0, 1)), v = kis((t - 640) / 900, 0, 1), a = PI * u; if (!B.tek && u >= 1 && !duz) { duz = el("ok-kar duz"); css(duz, { left: B.x0 - kw, top: K.y, width: kw, height: K.h }); yuzey.append(duz); d.remove(); }   // yere yatan kapak düz katmana geçer; üst üste binen iki yüzey tarayıcıyı takıyordu
      d.style.transform = "translateZ(" + (B.tek ? 3 : u > .5 ? .2 : 3) + "px) rotateY(" + (-a * (B.tek ? 1 : .9995)) + "rad)"; ar.style.setProperty("--g", (.55 * Math.sin(a)).toFixed(3)); on.style.setProperty("--g", (.5 * Math.sin(a)).toFixed(3));
      if (!B.tek) { sahne.style.transform = "translateX(" + (-(1 - u) * B.pw / 2) + "px)"; var acik = u > .5 ? -Math.cos(a) : 0; resim.style.clipPath = "inset(0 0 0 " + (B.x0 - acik * (B.x0 + 2)) + "px)"; if (L) L.koy(v < .5 ? 2 * v * v : 1 - Math.pow(-2 * v + 2, 2) / 2); }
      else d.style.opacity = u > .92 ? (1 - u) / .08 : 1;
    }
    function son() { if (bitti) return; bitti = true; d.remove(); if (L) L.sil(); sahne.style.transform = resim.style.clipPath = ""; mesgul = null; ok.classList.remove("donuyor", "aciliyor"); ["pointerdown", "keydown", "wheel"].forEach(function (o) { removeEventListener(o, son, true); }); yaz(); }
    mesgul = { atla: son }; koy(0); var ge = 0; requestAnimationFrame(function kare(t) { if (bitti) return; ge += t0 ? Math.min(40, t - t0) : 0; t0 = t; koy(ge); if (ge < (B.tek ? 1200 : 1560)) requestAnimationFrame(kare); else son(); });   // takılan kare atlatmaz, yalnız bekletir
     setTimeout(son, 4000);
    ["pointerdown", "keydown", "wheel"].forEach(function (o) { addEventListener(o, son, true); });
  }

  /* Dokunma, fare, klavye */
  var T = null, ETK = "a,button,input,select,textarea,summary,video";
  function bolge(e) { var r = sahne.getBoundingClientRect(), x = e.clientX - r.left, y = e.clientY - r.top; if (y < B.py || y > B.py + B.ph) return 0; var sagUc = B.x0 + B.pw, solUc = B.tek ? B.x0 : B.x0 - B.pw, m = Math.max(B.dis * 1.05, 44); return x > sagUc - m && x < sagUc + 40 ? 1 : x < solUc + m && x > solUc - 40 ? -1 : 0; }
  sahne.addEventListener("pointerdown", function (e) { if (mesgul || e.button || e.target.closest(ETK)) return; var z = bolge(e); if (e.pointerType === "mouse" && !z) return; T = { x: e.clientX, y: e.clientY, z: z, t: performance.now(), id: e.pointerId, I: null, v: 0, sx: e.clientX, st: performance.now() }; });
  addEventListener("pointermove", function (e) {
    if (!T) { if (e.pointerType === "mouse" && B && KOK.classList.contains("ok-kitap") && sahne.contains(e.target)) { var z = mesgul ? 0 : bolge(e); sahne.style.cursor = (z > 0 && s < S - 1) || (z < 0 && s > 0) ? "pointer" : ""; } return; } if (e.pointerId !== T.id) return;
    var dx = e.clientX - T.x, dy = e.clientY - T.y; if (!T.I) { if (Math.abs(dy) > 12 && Math.abs(dy) > Math.abs(dx)) { T = null; return; } if (Math.abs(dx) < 9) return; if (az) return; T.I = hazirla(dx < 0 ? 1 : -1); if (!T.I) { T = null; return; } T.x = e.clientX; dx = 0; try { sahne.setPointerCapture(e.pointerId); } catch (x) {} getSelection().removeAllRanges(); }
    var t = performance.now(); if (t > T.st) T.v = .6 * T.v + .4 * (e.clientX - T.sx) / (t - T.st); T.sx = e.clientX; T.st = t; var yol = B.pw * (B.tek ? 1.05 : 1.75), I = T.I; I.p = I.yon > 0 ? kis(-dx / yol, 0, 1) : kis(1 - dx / yol, 0, 1); I.L.koy(I.p); e.preventDefault();
  }, { passive: false });
  function birak(e) { if (!T || e.pointerId !== T.id) return; var t = T; T = null; if (t.I) { var h = t.I.yon > 0 ? -t.v : t.v, il = t.I.yon > 0 ? t.I.p : 1 - t.I.p, tamam = e.type !== "pointercancel" && (h > .35 || (il > .32 && h > -.25)); gotur(t.I, (t.I.yon > 0) === tamam ? 1 : 0, 620, true); return; } if (e.type === "pointerup") { var dx = e.clientX - t.x; if (az && Math.abs(dx) > 40) cevir(dx < 0 ? 1 : -1); else if (Math.abs(dx) < 9 && t.z && performance.now() - t.t < 500 && String(getSelection()) === "") cevir(t.z); } }
  addEventListener("pointerup", birak); addEventListener("pointercancel", birak);
  sahne.addEventListener("dragstart", function (e) { if (e.target.tagName === "IMG") e.preventDefault(); });
  addEventListener("keydown", function (e) { if (!KOK.classList.contains("ok-kitap") || e.altKey || e.ctrlKey || e.metaKey || e.defaultPrevented || e.target.closest("input,textarea,select,[data-gezgin],dialog")) return; var r = ok.getBoundingClientRect(); if (r.bottom < 120 || r.top > innerHeight * .6) return; if (e.key === "ArrowRight" || e.key === "PageDown") cevir(1); else if (e.key === "ArrowLeft" || e.key === "PageUp") cevir(-1); else if (e.key === "Home" && s) git(0); else if (e.key === "End" && s < S - 1) git(S - 1); else return; e.preventDefault(); });
  geri.onclick = function () { cevir(-1); }; ileri.onclick = function () { cevir(1); };
  pen.addEventListener("focusin", function (e) { if (!B || mesgul) return; pen.scrollLeft = pen.scrollTop = 0; var a = akis.getBoundingClientRect(), r = e.target.getClientRects()[0]; if (!r) return; var i = Math.floor((r.left - a.left + 4) / (B.w + B.g)); git(B.tek ? i : i >> 1); });
  pen.addEventListener("scroll", function () { pen.scrollLeft = pen.scrollTop = 0; });

  /* Kurulum ve iki okuma biçimi */
  function kur() {
    KOK.classList.add("ok-kitap"); if (!sahne.isConnected) { pen.append(akis); sahne.append(masa, resim, pen, yuzey, yaprakY); ok.append(sahne, alt); } gecDuz.remove(); olc();
  }
  function sok() { if (mesgul && mesgul.atla) mesgul.atla(); KOK.classList.remove("ok-kitap", "ok-bekle"); akis.removeAttribute("style"); akis.classList.remove("ok-dar"); ok.prepend(akis); sahne.remove(); alt.remove(); makale.insertBefore(gecDuz, ok); }
  alt.querySelector(".ok-gec").onclick = function () { var o = S > 1 ? s / (S - 1) : 0; depo("localStorage", "vitrudio-okuma-bicimi", "duz"); sok(); var g = makale.querySelector(".cs-govde").getBoundingClientRect(); scrollTo(0, o < .15 ? 0 : g.top + scrollY + g.height * o - innerHeight * .4); gecDuz.focus({ preventScroll: true }); };
  gecDuz.onclick = function () { depo("localStorage", "vitrudio-okuma-bicimi", "kitap"); scrollTo(0, 0); kur(); s = 0; yaz(); hazir(); alt.querySelector(".ok-gec").focus({ preventScroll: true }); };
  function hazir() { KOK.classList.remove("ok-bekle"); ok.classList.add("hazir"); }
  var gs = 0, eg = 0, eh = 0; addEventListener("resize", function () { clearTimeout(gs); gs = setTimeout(function () { if (!KOK.classList.contains("ok-kitap") || !B || (ok.clientWidth === eg && ok.clientHeight === eh)) return; if (mesgul && mesgul.atla) mesgul.atla(); eg = ok.clientWidth; eh = ok.clientHeight; var o = S > 1 ? s / (S - 1) : 0; olc(); s = Math.round(o * (S - 1)); yaz(true); }, 160); });
  if (depo("localStorage", "vitrudio-okuma-bicimi") === "duz" || (window.CSS && !CSS.supports("transform-style", "preserve-3d"))) { sok(); return; }
  var yaziT = document.fonts ? Promise.all(["400 18px 'EB Garamond'", "italic 400 18px 'EB Garamond'", "500 18px 'EB Garamond'"].map(function (f) { return document.fonts.load(f, "Aığşİ"); })).catch(function () {}) : Promise.resolve();
  Promise.race([yaziT, new Promise(function (r) { setTimeout(r, 1500); })]).then(function () {
    kur(); eg = ok.clientWidth; eh = ok.clientHeight; var kay = null; try { kay = (JSON.parse(localStorage.getItem("vitrudio-arsiv")) || {}).okuma[slug]; } catch (e) {} s = kay && kay.o > .04 && kay.o < .93 ? Math.round(kay.o * (S - 1)) : 0; yaz(true);
    var basla = function () { if (acildi) return; acildi = true; var raftan = depo("sessionStorage", "vitrudio-kitap-acik") === slug, gordu = depo("sessionStorage", "ok-" + slug); depo("sessionStorage", "ok-" + slug, "1"); if (raftan) depo("sessionStorage", "vitrudio-kitap-acik", ""); if (!az && !raftan && !gordu && scrollY < 40) kapakAc(); hazir(); }; var coz = function (u) { var g = new Image(); g.src = u; return g.decode ? g.decode().catch(function () {}) : new Promise(function (r) { g.onload = g.onerror = r; }); }; Promise.all([resim.style.backgroundImage, masa.style.backgroundImage].filter(function (u) { return u !== "none"; }).map(function (u) { return u.slice(5, -2); }).concat(yer + "../../oda/kapak-" + renk + ".webp").map(coz)).then(basla); setTimeout(basla, 3000);
  });
  window.__kitap = { cevir: cevir, git: git, durum: function () { return [s, S, n, B && B.w, B && B.h]; } };
})();
