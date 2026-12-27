// Satış sitesinin 3B sahneleri: açılıştaki döner tabla ve proje sokağı. Kütüphane yok.
// Kareler Blender'da (Cycles) çekildi, kaynağı kaynak/satis3b. Ekranlardaki siteler karede değil: gerçek ekran görüntüsü, o karedeki
// ekran köşelerine perspektifle oturtulur. Böylece yazılar keskin kalır, yeni iş eklemek için yeniden çekim gerekmez.
(function () {
  "use strict";
  var az = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var tasarruf = navigator.connection && navigator.connection.saveData;
  var dar = window.matchMedia("(max-width: 999.98px)");
  function q(k, s) { return Array.prototype.slice.call(k.querySelectorAll(s)); }
  function yuklenince(f) { if (document.readyState === "complete") setTimeout(f, 60); else window.addEventListener("load", function () { setTimeout(f, 60); }); }

  // w x h boyutundaki kutuyu dört köşeye taşıyan matris (köşeler: sol üst, sağ üst, sağ alt, sol alt).
  function matris(w, h, p) {
    var x0 = p[0], y0 = p[1], x1 = p[2], y1 = p[3], x2 = p[4], y2 = p[5], x3 = p[6], y3 = p[7];
    var dx1 = x1 - x2, dx2 = x3 - x2, sx = x0 - x1 + x2 - x3, dy1 = y1 - y2, dy2 = y3 - y2, sy = y0 - y1 + y2 - y3;
    var det = dx1 * dy2 - dx2 * dy1, g = (sx * dy2 - dx2 * sy) / det, k = (dx1 * sy - sx * dy1) / det;
    return "matrix3d(" + [(x1 - x0 + g * x1) / w, (y1 - y0 + g * y1) / w, 0, g / w, (x3 - x0 + k * x3) / h, (y3 - y0 + k * y3) / h, 0, k / h, 0, 0, 1, 0, x0, y0, 0, 1]
      .map(function (s) { return +s.toFixed(7); }).join(",") + ")";
  }

  function acilis(kok) {
    var alan = kok.querySelector(".sh-alan"), tuval = kok.querySelector("canvas"), cx = tuval.getContext("2d");
    var ekranlar = { pc: kok.querySelector(".sh-ekran.pc"), tel: kok.querySelector(".sh-ekran.tel") };
    var dugmeler = q(kok, ".noktalar button"), yazi = kok.querySelector(".slayt-ad");
    var isler = dugmeler.map(function (b) { return { ad: b.textContent, tur: b.getAttribute("data-tur"), g: b.getAttribute("data-gorsel") }; });
    var veri = null, kareler = [], simdiki = 0, konum = 0, hedef = 0, hiz = 0, dinlenme = 0, tut = null, gorunur = true, donuyor = false, oto = !az && !tasarruf, oncekiAn = 0, son = -1, bekle = 0;
    var kucuk = dar.matches && window.innerWidth < 700;

    function ekranKoy(i, hemen) {
      ["pc", "tel"].forEach(function (t) {
        var k = ekranlar[t], im = new Image();
        im.alt = ""; im.decoding = "async";
        im.onload = function () {
          var eski = q(k, "img");
          k.appendChild(im); void im.offsetWidth; im.className = "gel";
          setTimeout(function () { eski.forEach(function (e) { e.remove(); }); }, hemen || az ? 0 : 900);
        };
        im.src = "/larxxfx/web-vitrudio-site/claude/satis-deneme/img/v3/" + isler[i].g + "-" + t + (kucuk || t === "tel" ? "-k" : "") + ".webp";
      });
    }
    function isaretle(i) {
      simdiki = i;
      dugmeler.forEach(function (b, n) { b.setAttribute("aria-pressed", n === i ? "true" : "false"); });
      yazi.textContent = isler[i].tur;
    }
    function git(i) {
      i = (i + isler.length) % isler.length;
      if (i === simdiki) return;
      isaretle(i); ekranKoy(i);
      dinlenme = dinlenme === veri.dinlenme[0] ? veri.dinlenme[1] : veri.dinlenme[0];
      baslat();
    }
    function dur() { oto = false; clearTimeout(bekle); yazi.setAttribute("aria-live", "polite"); }
    function sirada() { clearTimeout(bekle); if (oto) bekle = setTimeout(function () { if (gorunur && !document.hidden && !tut) git(simdiki + 1); sirada(); }, 5200); }

    function ciz(f) {
      var n = veri.koseler.length - 1; f = Math.max(0, Math.min(n, f));
      if (Math.abs(f - son) < .004) return;
      son = f;
      var i = Math.min(n, Math.floor(f)), t = f - i;
      while (i > 0 && !kareler[i]) i--;
      if (!kareler[i]) i = veri.ilk;
      if (!kareler[i]) return;
      cx.globalAlpha = 1; cx.drawImage(kareler[i], 0, 0, tuval.width, tuval.height);
      if (t > .01 && kareler[i + 1]) { cx.globalAlpha = t; cx.drawImage(kareler[i + 1], 0, 0, tuval.width, tuval.height); }
      var W = alan.clientWidth, H = alan.clientHeight, a = veri.koseler[Math.min(n, Math.floor(f))], b = veri.koseler[Math.min(n, Math.floor(f) + 1)];
      ["pc", "tel"].forEach(function (k) {
        var p = a[k].map(function (v, j) { return (v + (b[k][j] - v) * t) * (j % 2 ? H : W); }), e = ekranlar[k];
        e.style.transform = matris(e.offsetWidth, e.offsetHeight, p);
      });
    }
    function tik(an) {
      var dt = Math.min(.05, (an - oncekiAn) / 1000 || .016); oncekiAn = an;
      var h = tut ? hedef : dinlenme + (az ? 0 : 1.5 * Math.sin(an / 2300));
      hiz += ((h - konum) * (tut ? 90 : 16) - hiz * (tut ? 17 : 6.6)) * dt; konum += hiz * dt;
      ciz(konum);
      if (gorunur && !document.hidden && !az) requestAnimationFrame(tik);
      else if (az && Math.abs(h - konum) > .01) requestAnimationFrame(tik);
      else donuyor = false;
    }
    function baslat() { if (!donuyor && gorunur && kok.classList.contains("hazir")) { donuyor = true; oncekiAn = performance.now(); requestAnimationFrame(tik); } }

    dugmeler.forEach(function (b, i) { b.addEventListener("click", function () { dur(); if (veri) git(i); }); });
    q(kok, ".ok-dugme").forEach(function (b) { b.addEventListener("click", function () { dur(); if (veri) git(simdiki + (b.classList.contains("ileri") ? 1 : -1)); }); });
    var tutacak = kok.querySelector(".sh-tut");
    tutacak.addEventListener("pointerdown", function (e) {
      if (!veri || !e.isPrimary || (e.pointerType === "mouse" && e.button)) return;
      dur(); tut = { x: e.clientX, f: konum, id: e.pointerId }; hedef = konum; kok.classList.add("tutuldu"); if (e.pointerType === "mouse") tutacak.setPointerCapture(e.pointerId); baslat();
    });
    tutacak.addEventListener("pointermove", function (e) { if (tut && e.pointerId === tut.id) hedef = Math.max(0, Math.min(veri.koseler.length - 1, tut.f + (e.clientX - tut.x) / tutacak.clientWidth * 26)); });
    function birak(e) {
      if (!tut || e.pointerId !== tut.id) return;
      var dx = e.clientX - tut.x; tut = null; kok.classList.remove("tutuldu");
      if (e.type === "pointerup" && Math.abs(dx) > 90) git(simdiki + (dx < 0 ? 1 : -1));
      baslat();
    }
    tutacak.addEventListener("pointerup", birak); tutacak.addEventListener("pointercancel", birak);

    function kare(i) {
      return fetch("/larxxfx/web-vitrudio-site/claude/satis-deneme/img/sahne/a" + (kucuk ? "k" : "") + "-" + (i < 10 ? "0" : "") + i + ".webp?v=" + veri.surum).then(function (r) { if (!r.ok) throw 0; return r.blob(); })
        .then(function (b) { return createImageBitmap(b); }).then(function (m) { kareler[i] = m; return m; });
    }
    isaretle(0);
    yuklenince(function () {
      fetch("/larxxfx/web-vitrudio-site/claude/satis-deneme/img/sahne/acilis.json?v=" + kok.getAttribute("data-surum")).then(function (r) { return r.json(); }).then(function (v) {
        veri = v; dinlenme = konum = hedef = veri.ilk; ekranKoy(0, true);
        return kare(veri.ilk);
      }).then(function (m) {
        tuval.width = m.width; tuval.height = m.height; son = -1; ciz(veri.ilk);
        setTimeout(function () { kok.classList.add("hazir"); baslat(); sirada(); }, 350);
        window.addEventListener("resize", function () { son = -1; ciz(konum); });
        if (tasarruf) return;
        // Dinlenme noktalarından başlayarak öbür kareler; hepsi gelene kadar en yakın kare görünür.
        var sira = veri.koseler.map(function (_, i) { return i; }).filter(function (i) { return i !== veri.ilk; }).sort(function (a, b) { return Math.abs(a - veri.ilk) - Math.abs(b - veri.ilk); });
        (function surdur() { var p = sira.splice(0, 4); if (p.length) Promise.all(p.map(function (i) { return kare(i).catch(function () {}); })).then(surdur); })();
      }).catch(function () { /* durgun görsel yerinde kalır */ });
    });
    if ("IntersectionObserver" in window) new IntersectionObserver(function (g) { gorunur = g[g.length - 1].isIntersecting; if (gorunur) baslat(); }).observe(kok);
    document.addEventListener("visibilitychange", function () { if (!document.hidden) baslat(); });
  }

  // Proje sokağı: beş dükkân. Geniş ekranda düğmeye basınca kamera sokakta yürür (ara kareler), telefonda parmakla yana kaydırılır.
  function sokak(kok) {
    var sekme = q(kok, '[role="tab"]'), panel = sekme.map(function (t) { return document.getElementById(t.getAttribute("aria-controls")); });
    var perde = kok.querySelector(".so-perde"), cx = perde.getContext("2d"), serit = kok.querySelector(".so-serit");
    var N = parseInt(kok.getAttribute("data-ara"), 10), v = kok.getAttribute("data-surum"), ara = {}, simdiki = 0, yuruyor = 0, yakin = false;
    function orta(i) { return panel[i].offsetLeft - (serit.clientWidth - panel[i].offsetWidth) / 2; }
    function goster(i) {
      sekme.forEach(function (t, n) { t.setAttribute("aria-selected", n === i ? "true" : "false"); t.tabIndex = n === i ? 0 : -1; panel[n].classList.toggle("acik", n === i); if (!dar.matches) panel[n].setAttribute("aria-hidden", n === i ? "false" : "true"); else panel[n].removeAttribute("aria-hidden"); });
    }
    function indir(a) { // a ile a+1 arasındaki kareler
      if (a < 0 || a >= sekme.length - 1 || ara[a]) return ara[a];
      ara[a] = Promise.all(Array.apply(null, Array(N)).map(function (_, k) {
        return fetch("/larxxfx/web-vitrudio-site/claude/satis-deneme/img/sokak/y" + a + "-" + (k + 1) + ".webp?v=" + v).then(function (r) { if (!r.ok) throw 0; return r.blob(); }).then(function (b) { return createImageBitmap(b); });
      })).catch(function () { return null; });
      return ara[a];
    }
    function sec(i, odak) {
      i = (i + sekme.length) % sekme.length;
      if (odak) sekme[i].focus();
      if (i === simdiki) return;
      if (dar.matches) { serit.scrollTo({ left: orta(i), behavior: az ? "auto" : "smooth" }); return; }
      var bas = simdiki, y = i > bas ? 1 : -1, no = ++yuruyor, adim = [];
      simdiki = i;
      if (az || tasarruf) { goster(i); return; }
      for (var a = bas; a !== i; a += y) adim.push(indir(y > 0 ? a : a - 1));
      Promise.race([Promise.all(adim), new Promise(function (r) { setTimeout(r, 900); })]).then(function (g) {
        if (no !== yuruyor) return;
        if (!g || g.some(function (x) { return !x; })) { goster(i); return; }
        var film = []; g.forEach(function (x) { film = film.concat(y > 0 ? x : x.slice().reverse()); });
        perde.width = film[0].width; perde.height = film[0].height;
        var sure = 520 + 230 * g.length, t0 = performance.now(), degisti = false;
        kok.classList.add("yuruyor");
        (function kare(an) {
          if (no !== yuruyor) return;
          var t = Math.max(0, Math.min(1, (an - t0) / sure)), f = t * (film.length - 1), k = Math.floor(f);
          cx.globalAlpha = 1; cx.drawImage(film[k], 0, 0);
          if (film[k + 1]) { cx.globalAlpha = f - k; cx.drawImage(film[k + 1], 0, 0); }
          if (t > .3 && !degisti) { degisti = true; goster(i); }
          if (t < 1) requestAnimationFrame(kare); else kok.classList.remove("yuruyor");
        })(t0);
        indir(i); indir(i - 1);
      });
    }
    sekme.forEach(function (t, i) {
      t.addEventListener("click", function () { sec(i); });
      t.addEventListener("keydown", function (e) {
        var y = { ArrowRight: i + 1, ArrowDown: i + 1, ArrowLeft: i - 1, ArrowUp: i - 1, Home: 0, End: sekme.length - 1 }[e.key];
        if (y !== undefined) { e.preventDefault(); sec(y, true); }
      });
    });
    q(kok, ".ok-dugme").forEach(function (b) { b.addEventListener("click", function () { sec(simdiki + (b.classList.contains("ileri") ? 1 : -1)); }); });
    // Geniş ekranda sahneyi yana sürüklemek de komşu dükkâna götürür.
    var bx = null;
    serit.addEventListener("pointerdown", function (e) { if (!dar.matches && e.isPrimary) bx = e.clientX; });
    window.addEventListener("pointerup", function (e) { if (bx === null) return; var d = e.clientX - bx; bx = null; if (Math.abs(d) > 70) { var h = simdiki + (d < 0 ? 1 : -1); if (h >= 0 && h < sekme.length) sec(h); } });
    serit.addEventListener("dragstart", function (e) { e.preventDefault(); });
    var bek = 0;
    serit.addEventListener("scroll", function () { if (!dar.matches || bek) return; bek = requestAnimationFrame(function () { bek = 0; var i = Math.round(serit.scrollLeft / panel[0].offsetWidth); if (i !== simdiki && sekme[i]) { simdiki = i; goster(i); } }); }, { passive: true });
    dar.addEventListener("change", function () { serit.scrollLeft = dar.matches ? orta(simdiki) : 0; goster(simdiki); });
    kok.classList.add("hazir"); goster(0);
    if ("IntersectionObserver" in window) { var g = new IntersectionObserver(function (e) { if (e[0].isIntersecting && !yakin) { yakin = true; g.disconnect(); if (!dar.matches && !az && !tasarruf) indir(0); q(kok, "img").forEach(function (m) { m.loading = "eager"; }); } }, { rootMargin: "500px" }); g.observe(kok); }
  }

  // Eğitim kartı: ekrana girince kampüs kitabın sayfasından bir kez yükselir; sonda keskin durgun görsel kalır.
  function kitap(kok) {
    var tuval = kok.querySelector("canvas"), cx = tuval.getContext("2d"), n = parseInt(kok.getAttribute("data-kare"), 10), v = kok.getAttribute("data-surum"), film = null, oynadi = false;
    if (az || tasarruf || dar.matches || !("IntersectionObserver" in window)) return;
    function ciz(f) {
      var k = Math.min(n - 1, Math.floor(f)), t = f - k; cx.globalAlpha = 1; cx.drawImage(film[k], 0, 0);
      if (t > .01 && film[k + 1]) { cx.globalAlpha = t; cx.drawImage(film[k + 1], 0, 0); }
    }
    var on = new IntersectionObserver(function (g) {
      if (!g[0].isIntersecting) return; on.disconnect();
      Promise.all(Array.apply(null, Array(n)).map(function (_, i) { return fetch("/larxxfx/web-vitrudio-site/claude/satis-deneme/img/kitap/k-" + (i < 10 ? "0" : "") + i + ".webp?v=" + v).then(function (r) { if (!r.ok) throw 0; return r.blob(); }).then(function (b) { return createImageBitmap(b); }); }))
        .then(function (f) {
          if (kok.getBoundingClientRect().top < window.innerHeight * .35) return; // ziyaretçi geçti; geri sarma
          film = f; tuval.width = f[0].width; tuval.height = f[0].height; ciz(0); kok.classList.add("oynuyor"); gor.observe(kok);
        }).catch(function () {});
    }, { rootMargin: "1200px" });
    var gor = new IntersectionObserver(function (g) {
      if (oynadi || !g[0].isIntersecting) return; oynadi = true; gor.disconnect();
      var t0 = 0; requestAnimationFrame(function kare(an) { t0 = t0 || an; var t = Math.min(1, (an - t0) / 2400); ciz(t * (n - 1)); if (t < 1) requestAnimationFrame(kare); else { kok.classList.remove("oynuyor"); film = null; } });
    }, { threshold: .4 });
    on.observe(kok);
  }

  q(document, "[data-sahne=acilis]").forEach(acilis);
  q(document, "[data-sahne=sokak]").forEach(sokak);
  q(document, "[data-sahne=kitap]").forEach(kitap);
})();
