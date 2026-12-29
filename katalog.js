// Tasarım kataloğu: süzgeç (adrese yazılır), görününce oynayan kart videoları, işaretlenenler listesi ve canlı önizleme.
(function () {
  var kok = document.querySelector("[data-katalog]"); if (!kok) return;
  var WA = "https://wa.me/905010683308?text=", az = matchMedia("(prefers-reduced-motion:reduce)").matches;
  var tasarruf = navigator.connection && navigator.connection.saveData;

  // --- videolar: yalnız ekrandaki en çok üç kart oynar, çıkınca durur
  if (!az && !tasarruf && "IntersectionObserver" in window) {
    var goz = new IntersectionObserver(function (L) {
      L.forEach(function (e) {
        var v = e.target;
        if (e.isIntersecting) {
          if (!v.src) { v.src = v.getAttribute("data-kaynak"); v.addEventListener("playing", function () { v.classList.add("oynuyor"); }); }
          var p = v.play(); if (p) p.catch(function () {});
        } else if (v.src) v.pause();
      });
    }, { threshold: .45 });
    kok.querySelectorAll("video[data-kaynak]").forEach(function (v) { goz.observe(v); });
  }

  // --- işaretlenenler: yalnız bu sekmede durur, hiçbir yere gönderilmez
  var serit = kok.querySelector(".kt-serit"), L = [];
  try { L = JSON.parse(sessionStorage.getItem("katalog") || "[]").filter(function (o) { return o && o.s && o.a; }); } catch (e) { L = []; }
  function boya() {
    kok.querySelectorAll("[data-isaret]").forEach(function (b) {
      var v = L.some(function (o) { return o.s === b.getAttribute("data-isaret"); });
      b.setAttribute("aria-pressed", v); b.lastElementChild.textContent = v ? "Listemde" : "Listeme ekle";
    });
    serit.hidden = !L.length; document.body.style.paddingBottom = L.length ? serit.offsetHeight + "px" : "";
    if (!L.length) return;
    serit.querySelector("p").textContent = L.length + " tasarım listenizde: " + L.map(function (o) { return o.a; }).join(", ");
    serit.querySelector("[data-gonder]").href = WA + encodeURIComponent("Merhaba, katalogda " + (L.length > 1 ? "şu tasarımları" : "şu tasarımı") + " beğendim:\n" + L.map(function (o) { return "- " + o.a + " (vitrudio.com/katalog/" + o.s + ")"; }).join("\n") + "\nİşletmem için benzerini konuşmak istiyorum.");
  }
  function sakla() { try { sessionStorage.setItem("katalog", JSON.stringify(L)); } catch (e) {} boya(); }
  kok.addEventListener("click", function (e) {
    var b = e.target.closest("[data-isaret]");
    if (b) { var s = b.getAttribute("data-isaret"), n = L.length; L = L.filter(function (o) { return o.s !== s; }); if (L.length === n) L.push({ s: s, a: b.getAttribute("data-ad") }); sakla(); }
    if (e.target.closest("[data-temizle]")) { L = []; sakla(); }
  });
  addEventListener("resize", boya); boya();

  var geri = kok.querySelector(".kt-geri");
  if (geri) try { var q0 = sessionStorage.getItem("katalog-suz"); if (/^[a-z=&-]+$/.test(q0 || "")) geri.href = "/katalog?" + q0; } catch (e) {}

  // --- süzgeç
  var kartlar = [].slice.call(kok.querySelectorAll(".kt-suz ~ .kt-liste .kt-kart, .kt-gercek .kt-kart")), sayac = kok.querySelector("[data-sayac]");
  if (sayac) {
    var sec = { sektor: "", tarz: "" }, liste = kok.querySelector(".kt-liste"), bos = kok.querySelector("[data-bos]"), gercek = kok.querySelector("[data-gercek]");
    var uyar = function (k, t, d) { return !d || (" " + k.getAttribute("data-" + t) + " ").indexOf(" " + d + " ") > -1; };
    var suz = function (yaz) {
      var n = 0, g = 0, son = null;
      kartlar.forEach(function (k) { var v = uyar(k, "sektor", sec.sektor) && uyar(k, "tarz", sec.tarz), G = gercek.contains(k); k.hidden = !v; k.classList.remove("tek"); if (v) { if (G) g++; else { n++; son = k; } } });
      kok.classList.toggle("kt-suzuk", !!(sec.sektor || sec.tarz)); if (son && n % 2) son.classList.add("tek");
      bos.hidden = n + g > 0; liste.hidden = !n; gercek.hidden = !g;
      sayac.textContent = n + " tasarım" + (g ? ", " + g + " yayında olan iş" : "");
      ["sektor", "tarz"].forEach(function (t) {
        var o = t === "sektor" ? "tarz" : "sektor";
        kok.querySelectorAll("[data-" + t + "-sec]").forEach(function (b) {
          var d = b.getAttribute("data-" + t + "-sec"); b.setAttribute("aria-pressed", d === sec[t]);
          b.classList.toggle("yok", !kartlar.some(function (k) { return uyar(k, t, d) && uyar(k, o, sec[o]); }));
        });
      });
      try { sessionStorage.setItem("katalog-suz", (sec.sektor ? "is=" + sec.sektor : "") + (sec.sektor && sec.tarz ? "&" : "") + (sec.tarz ? "tarz=" + sec.tarz : "")); } catch (e) {}
      if (yaz) { var q = []; if (sec.sektor) q.push("is=" + sec.sektor); if (sec.tarz) q.push("tarz=" + sec.tarz); history.replaceState(null, "", location.pathname + (q.length ? "?" + q.join("&") : "")); }
    };
    var P = new URLSearchParams(location.search), var_mi = function (t, d) { return d && /^[a-z-]+$/.test(d) && kok.querySelector("[data-" + t + '-sec="' + d + '"]') ? d : ""; };
    sec.sektor = var_mi("sektor", P.get("is")); sec.tarz = var_mi("tarz", P.get("tarz"));
    ["sektor", "tarz"].forEach(function (t) { kok.querySelectorAll("[data-" + t + "-sec]").forEach(function (b) { b.addEventListener("click", function () { var d = b.getAttribute("data-" + t + "-sec"); sec[t] = sec[t] === d ? "" : d; suz(true); }); }); });
    kok.querySelector("[data-sifirla]").addEventListener("click", function () { sec.sektor = sec.tarz = ""; suz(true); kok.querySelector("[data-sektor-sec]").focus(); });
    suz(false);
    // seçili düğme dar ekranda görünür kalsın
    kok.querySelectorAll(".kt-sira button[aria-pressed=true]").forEach(function (b) { var k = b.parentNode; k.scrollLeft = b.offsetLeft - k.offsetLeft - (k.clientWidth - b.offsetWidth) / 2; });
  }

  // --- canlı önizleme: geniş ekranda örneğin kendisi, seçilen cihaz ölçüsünde
  var pano = kok.querySelector(".kt-pano");
  if (pano) {
    var B = { pc: [1280, 0], tablet: [820, 1120], tel: [390, 800] }, cihaz = "pc", f = document.createElement("iframe");
    f.title = pano.getAttribute("data-ad") + " canlı önizleme"; f.addEventListener("load", function () { setTimeout(function () { f.classList.add("hazir"); pano.classList.add("kt-canli"); }, 250); });
    var olc = function () {
      var W = pano.clientWidth, H = pano.clientHeight, w = B[cihaz][0], h = B[cihaz][1], o;
      if (cihaz === "pc") { o = W / w; h = H / o; } else { o = Math.min(1, H / h, W / w); if (cihaz === "tel") { o = Math.min(1, H / 700); h = H / o; } }
      f.style.width = w + "px"; f.style.height = h + "px"; f.style.transform = "scale(" + o + ") translateX(-50%)"; pano.classList.toggle("kt-kucuk-cihaz", cihaz !== "pc");
    };
    var genis = matchMedia("(min-width:900px)"), ac = function () {
      if (genis.matches) { if (!f.parentNode) { f.src = pano.getAttribute("data-canli"); pano.appendChild(f); } olc(); }
      else if (f.parentNode) { f.remove(); f.classList.remove("hazir"); pano.classList.remove("kt-kucuk-cihaz", "kt-canli"); }
    };
    if (genis.addEventListener) genis.addEventListener("change", ac); else genis.addListener(ac);
    ac(); addEventListener("resize", function () { if (genis.matches) olc(); });
    kok.querySelectorAll("[data-cihaz]").forEach(function (b) { b.addEventListener("click", function () { cihaz = b.getAttribute("data-cihaz"); kok.querySelectorAll("[data-cihaz]").forEach(function (d) { d.setAttribute("aria-pressed", d === b); }); olc(); }); });
  }
})();
