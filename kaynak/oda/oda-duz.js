// Academy ana sayfası, kitaplık: cilde dokununca raftan çıkar, döner ve ne anlattığını tek cümleyle söyler. JavaScript yoksa cilt doğrudan yazıya götürür. Kütüphane yok.
(function () {
  var yer = document.currentScript.src.replace(/[^\/]*$/, ""), raf = document.querySelector(".rf-raf"); if (!raf || !window.HTMLDialogElement || !raf.animate) return;
  var az = matchMedia("(prefers-reduced-motion: reduce)").matches, d = document.createElement("dialog"), son = null; d.className = "rf-ac"; d.setAttribute("aria-labelledby", "rf-ad");
  d.innerHTML = '<div class="rf-ic"><div class="rf-cilt" aria-hidden="true"><div class="rf-don"><div class="rf-yan"></div><div class="rf-on"><b></b></div></div></div><div><p class="rf-tur"></p><h3 class="gizli" id="rf-ad"></h3><p class="rf-oz"></p><a class="rf-oku">Okuyun</a><button type="button">Rafa koy</button></div></div>';
  raf.closest("section").append(d); var ic = d.firstChild, cilt = d.querySelector(".rf-cilt"), don = d.querySelector(".rf-don"), on = d.querySelector(".rf-on"), yan = d.querySelector(".rf-yan");
  var kay = raf.parentNode; if (kay.scrollWidth > kay.clientWidth + 40) kay.scrollLeft = raf.clientWidth * .1;   // telefonda ciltler görünür başlasın
  function ac(k) {
    son = k; var ad = k.textContent.trim(), renk = k.dataset.kapak; ic.className = "rf-ic rf-" + renk; on.style.backgroundImage = "url(" + yer + "kapak-" + renk + ".webp)"; on.firstChild.textContent = ad;
    d.querySelector(".rf-tur").textContent = k.dataset.tur; d.querySelector("#rf-ad").textContent = ad; d.querySelector(".rf-oz").textContent = k.dataset.oz; var a = d.querySelector(".rf-oku"); a.href = k.getAttribute("href"); a.setAttribute("aria-label", ad + ", okuyun");
    var b = getComputedStyle(k, "::before"); yan.style.backgroundSize = b.backgroundSize; yan.style.backgroundPosition = b.backgroundPosition;
    d.showModal(); a.focus({ preventScroll: true }); k.style.visibility = "hidden"; requestAnimationFrame(function () { d.classList.add("acik"); }); if (!az) git(k, false);
  }
  function git(k, ters) {                                              // raftaki yerinden ortaya: konum ve büyüklük, aynı anda sırttan kapağa dönüş
    k.style.visibility = ""; var r = k.getBoundingClientRect(); k.style.visibility = "hidden"; var c = cilt.getBoundingClientRect(), o = r.height / c.height / .966, s = "translate(" + (r.left + r.width / 2 - c.left - c.width / 2) + "px," + (r.top + r.height / 2 - c.top - c.height / 2) + "px) scale(" + o + ")";
    var e = { duration: ters ? 420 : 760, easing: "cubic-bezier(.3,.7,.15,1)", fill: "both", direction: ters ? "reverse" : "normal" };
    cilt.animate([{ transform: s }, { transform: "none" }], e);
    return don.animate([{ transform: "translateZ(" + -c.width * .476 + "px) rotateY(90deg)" }, { transform: "rotateY(24deg)" }], e);
  }
  function kapat() { if (!d.open || d.dataset.k) return; d.dataset.k = 1; d.classList.remove("acik"); var k = son, b = function () { d.close(); delete d.dataset.k; k.style.visibility = ""; cilt.getAnimations().concat(don.getAnimations()).forEach(function (x) { x.cancel(); }); k.focus({ preventScroll: true }); k.classList.remove("on"); }; if (az) b(); else git(k, true).finished.then(b); }
  raf.addEventListener("click", function (e) { var k = e.target.closest(".rf-k"); if (!k || e.ctrlKey || e.metaKey || e.shiftKey || e.button) return; e.preventDefault(); ac(k); });
  d.addEventListener("cancel", function (e) { e.preventDefault(); kapat(); }); d.querySelector("button").onclick = kapat; d.addEventListener("click", function (e) { if (e.target === d || e.target === ic) kapat(); });
  addEventListener("pageshow", function (e) { if (e.persisted && d.open) { d.classList.remove("acik"); d.close(); if (son) son.style.visibility = ""; } });
  new IntersectionObserver(function (g, o) { if (g[0].isIntersecting) { o.disconnect(); ["bordo", "taba", "krem", "yesil", "koyu"].forEach(function (r) { new Image().src = yer + "kapak-" + r + ".webp"; }); } }).observe(raf);
})();
