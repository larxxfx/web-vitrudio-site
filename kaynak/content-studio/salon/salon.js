// Kubbeli kütüphanenin canlı hali (27 Aralık 2026). Sahne hazır olunca aynı görüntünün yerine geçer: ışıklar sırayla yanar, yerküre döner, raftaki ciltler imlecin altında öne çıkar.
// Bir konuya basınca o kemerin önüne yürünür, konunun rehberleri raftan çıkar. Aygıt uygun değilse Blender görseli kalır ve tabelalar listeyi süzer (arsiv.js). Kütüphane: three (kampüsle ortak parça).
(function () {
  var salon = document.querySelector(".ra-salon"), resim = salon && salon.querySelector("picture"), yer = document.currentScript.src.replace(/[^\/]*$/, ""), SURUM = "/*SURUM*/", mm = function (q) { return matchMedia(q).matches; }; if (!salon || !window.IntersectionObserver) return;
  var sakin = mm("(prefers-reduced-motion: reduce)"), dar = mm("(max-width:760px)"), tab = [].slice.call(salon.querySelectorAll(".ra-tab a")), S = null, acik = -1, mesgul = false;
  function uygun() { if ((navigator.connection && navigator.connection.saveData) || (navigator.deviceMemory || 8) < 3 || typeof DecompressionStream === "undefined") return false; var g = document.createElement("canvas").getContext("webgl2"); if (!g) return false; var u = g.getExtension("WEBGL_debug_renderer_info"), r = u ? String(g.getParameter(u.UNMASKED_RENDERER_WEBGL)) : "", x = g.getExtension("WEBGL_lose_context"); if (x) x.loseContext(); return !/swiftshader|llvmpipe|software|basic render/i.test(r); }
  var kap = document.createElement("div"); kap.className = "ra-canli"; kap.setAttribute("aria-hidden", "true"); resim.after(kap);
  var ic = document.createElement("div"); ic.className = "ra-kemer"; ic.hidden = true; ic.innerHTML = '<p class="ra-kbas" tabindex="-1"></p><div class="ra-kraf"></div><button type="button">Salona dönün</button>'; salon.append(ic); var kbas = ic.firstChild, kraf = ic.children[1], don = ic.lastChild;

  function doldur(i) {
    var konu = tab[i].getAttribute("data-konu"); kbas.textContent = tab[i].firstChild.textContent; kraf.replaceChildren();
    [].forEach.call(document.querySelectorAll('.ra-raf .ra-k[data-kat="' + konu + '"]'), function (k) { var c = k.cloneNode(true); c.hidden = false; c.classList.remove("sakli", "bagli"); c.removeAttribute("data-slug"); c.querySelector(".ra-alt").remove(); var y = c.querySelector(".ra-yol"); if (y) y.remove(); kraf.append(c); });
    var d = document.querySelector('.ra-konu [data-konu="' + konu + '"]'); if (d) d.click();
  }
  function ac(i) {
    if (mesgul || acik >= 0) return; mesgul = true; acik = i; doldur(i); salon.classList.add("yuruyor"); var r = salon.getBoundingClientRect(); if (r.top < -40) scrollTo({ top: r.top + scrollY - 60, behavior: sakin ? "auto" : "smooth" });
    S.git(i).then(function () { ic.hidden = false; ic.offsetWidth; ic.classList.add("acik"); kbas.focus({ preventScroll: true });
      if (!sakin) [].forEach.call(kraf.children, function (c, j) { var a = c.getBoundingClientRect(), R = kap.getBoundingClientRect(), x = R.left + R.width / 2 - a.left - a.width / 2 + (j - (kraf.children.length - 1) / 2) * R.width * .05, y = R.top + R.height * .55 - a.top - a.height / 2; c.animate([{ transform: "translate(" + x + "px," + y + "px) scale(.16) rotateY(78deg)", opacity: 0 }, { opacity: 1, offset: .22 }, { transform: "none", opacity: 1 }], { duration: 950, delay: 220 + j * 150, easing: "cubic-bezier(.2,.75,.15,1)", fill: "backwards" }); }); mesgul = false; });
  }
  function kapat() { if (mesgul || acik < 0) return; mesgul = true; ic.classList.remove("acik"); var i = acik; setTimeout(function () { ic.hidden = true; }, 300); var d = document.querySelector('.ra-konu [data-konu=""]'); if (d) d.click(); S.don().then(function () { salon.classList.remove("yuruyor"); acik = -1; mesgul = false; tab[i].focus({ preventScroll: true }); }); }
  don.onclick = kapat; addEventListener("keydown", function (e) { if (e.key === "Escape" && acik >= 0) kapat(); });
  salon.querySelector(".ra-tab").addEventListener("click", function (e) { var a = e.target.closest("a"); if (!a || !S || e.ctrlKey || e.metaKey || e.shiftKey) return; e.preventDefault(); e.stopImmediatePropagation(); ac(tab.indexOf(a)); }, true);

  function kur() {
    return import(yer + "../../kampus3b/salon3b.js?v=" + SURUM).then(function (m) { return m.kur(kap, { kok: yer + "salon3b/", surum: SURUM, dar: dar, sakin: sakin, hafif: mm("(pointer: coarse)") }); }).then(function (s) {
      S = s; salon._s = s; s.basla(); requestAnimationFrame(function () { requestAnimationFrame(function () { salon.classList.add("canli"); if (!sakin) setTimeout(s.yak, 500); }); }); setTimeout(s.onYukle, 1500);
      new IntersectionObserver(function (g) { g[0].isIntersecting && !document.hidden ? s.basla() : s.dur(); }).observe(kap); document.addEventListener("visibilitychange", function () { document.hidden ? s.dur() : s.basla(); }); addEventListener("resize", s.olc);
      addEventListener("scroll", function () { s.kaydir(scrollY / kap.clientHeight); }, { passive: true });
      if (!sakin) salon.addEventListener("pointermove", function (e) { if (e.pointerType !== "mouse") return; var r = kap.getBoundingClientRect(); s.fare((e.clientX - r.left) / r.width * 2 - 1, (e.clientY - r.top) / r.height * 2 - 1); });
      kap.addEventListener("click", function (e) { if (acik >= 0) return kapat(); var r = kap.getBoundingClientRect(), x = (e.clientX - r.left) / r.width * 2 - 1, y = (e.clientY - r.top) / r.height * 2 - 1; if (s.kureCevir(x, y)) return; var i = s.fare(x, y); if (i >= 0) ac(i); });
      if (!dar) { var taban = tab.map(function (a, i) { return s.yer(i); }); s.her(function () { if (acik >= 0) return; tab.forEach(function (a, i) { var y = s.yer(i), W = kap.clientWidth, H = kap.clientHeight, b = ILK[i] || (ILK[i] = y); a.style.translate = ((y[0] - b[0]) * W / 100).toFixed(1) + "px " + ((y[1] - b[1]) * H / 100).toFixed(1) + "px"; }); }); }
      s.tuval.addEventListener("webglcontextlost", function () { salon.classList.remove("canli"); s.dur(); S = null; });
    });
  }
  var ILK = [];
  if (uygun()) { var basla = function () { kur().catch(function (h) { console.warn("salon", h); kap.replaceChildren(); }); }; document.readyState === "complete" ? basla() : addEventListener("load", basla); }
})();
