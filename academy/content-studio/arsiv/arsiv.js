// Rehberler arşivi: arama, konu, saklananlar, okuma ilerlemesi ve yazılar arasındaki bağlar. Her şey yalnız bu cihazda tutulur, hiçbir yere gönderilmez. Kütüphane yok.
(function () {
  var A = "vitrudio-arsiv", $ = function (s, k) { return (k || document).querySelector(s); }, $$ = function (s, k) { return [].slice.call((k || document).querySelectorAll(s)); };
  function oku() { try { return JSON.parse(localStorage.getItem(A)) || {}; } catch (e) { return {}; } }
  function yaz(f) { var d = oku(); d.sakli = d.sakli || []; d.okuma = d.okuma || {}; f(d); try { localStorage.setItem(A, JSON.stringify(d)); } catch (e) {} return d; }
  function sakla(slug) { return yaz(function (d) { var i = d.sakli.indexOf(slug); if (i < 0) d.sakli.push(slug); else d.sakli.splice(i, 1); }).sakli.indexOf(slug) >= 0; }
  function sade(s) { return s.toLocaleLowerCase("tr").normalize("NFD").replace(/[\u0300-\u036f]/g, "").replace(/ı/g, "i"); }

  /* Yazı sayfası */
  var makale = $("[data-yazi]");
  if (makale) {
    var slug = makale.getAttribute("data-yazi"), govde = $(".cs-govde", makale), cizgi = $(".ra-cizgi"), dg = $(".ra-sakla"), bekle = 0, sonO = 0;
    var dgYaz = function (s) { dg.setAttribute("aria-pressed", s); $("span", dg).textContent = s ? "Kaydedildi" : "Kaydedin"; };
    dgYaz((oku().sakli || []).indexOf(slug) >= 0); dg.hidden = false; dg.onclick = function () { dgYaz(sakla(slug)); };
    var ilerle = function (o) { cizgi.style.setProperty("--o", o.toFixed(4)); if (o > sonO) { sonO = o; clearTimeout(bekle); bekle = setTimeout(kaydet, 500); } };
    var olc = function () { if (document.documentElement.classList.contains("ok-kitap")) return; var r = govde.getBoundingClientRect(), o = Math.min(1, Math.max(0, (innerHeight * .8 - r.top) / r.height)); if (scrollY < 80) o = 0; ilerle(o); };
    var kaydet = function () { if (sonO > .04) yaz(function (d) { var e = d.okuma[slug]; d.okuma[slug] = { o: Math.max(e ? e.o : 0, +sonO.toFixed(3)), t: Date.now() }; }); };
    addEventListener("scroll", olc, { passive: true }); addEventListener("resize", olc); addEventListener("pagehide", kaydet); olc(); document.addEventListener("kitap-okuma", function (e) { ilerle(e.detail); });   // açık kitapta ilerleme sayfa sayfa
  }

  /* Ciltlerin üstündeki işaretler (arşiv ve ilgili yazılar) */
  var raf = $(".ra-raf"); if (!raf) return; var K = $$(".ra-k", raf);
  function isaretle() { var d = oku(); K.forEach(function (k) { var s = k.getAttribute("data-slug"), o = d.okuma && d.okuma[s] ? d.okuma[s].o : 0, y = $(".ra-yol", k), b = $(".ra-alt button", k), v = (d.sakli || []).indexOf(s) >= 0; k.classList.toggle("sakli", v); b.setAttribute("aria-pressed", v); y.hidden = o < .04; y.style.setProperty("--o", o > .93 ? 1 : o); $("[data-dk]", k).textContent = o > .93 ? "Okundu" : o >= .04 ? "%" + Math.round(o * 100) + " okundu" : $("[data-dk]", k).getAttribute("data-dk"); }); return d; }
  isaretle(); addEventListener("pageshow", function () { isaretle(); if (suz) suz(); });
  raf.addEventListener("click", function (e) { var b = e.target.closest(".ra-alt button"); if (!b) return; sakla(b.closest(".ra-k").getAttribute("data-slug")); isaretle(); if (suz) suz(); });

  var suz = null, kutu = $(".ra-ara input"); if (!kutu) return;
  var dug = $$(".ra-konu button"), sayac = $("[data-sayac]"), bos = $(".ra-bos"), devam = $(".ra-devam"), konu = new URLSearchParams(location.search).get("konu") || "", saklilar = $("[data-konu=saklanan]");
  K.forEach(function (k) { k._a = sade(k.getAttribute("data-ara")); }); if (konu && !dug.some(function (b) { return b.getAttribute("data-konu") === konu; })) konu = "";
  suz = function () {
    var d = oku(), S = d.sakli || [], q = sade(kutu.value.trim()).split(/\s+/), n = 0; saklilar.hidden = !S.length; saklilar.textContent = "Kaydettiklerim (" + S.length + ")"; if (konu === "saklanan" && !S.length) konu = "";
    K.forEach(function (k) { var v = (!konu || (konu === "saklanan" ? S.indexOf(k.getAttribute("data-slug")) >= 0 : k.getAttribute("data-kat") === konu)) && q.every(function (w) { return k._a.indexOf(w) >= 0; }); k.hidden = !v; if (v) n++; });
    dug.forEach(function (b) { b.setAttribute("aria-pressed", b.getAttribute("data-konu") === konu); }); bos.hidden = n > 0; sayac.textContent = kutu.value || konu ? n + " rehber" : ""; bagSil();
    var son = null; for (var s in d.okuma || {}) { var o = d.okuma[s]; if (o.o >= .06 && o.o <= .93 && (!son || o.t > son.t)) son = { s: s, t: o.t, o: o.o }; }
    var kk = son && K.filter(function (k) { return k.getAttribute("data-slug") === son.s; })[0]; devam.hidden = !kk || !!konu || !!kutu.value; if (kk) { devam.href = $("a", kk).getAttribute("href"); $("b", devam).textContent = $("h2,h3", kk).textContent; $("[data-oran]", devam).textContent = "%" + Math.round(son.o * 100) + " okudunuz"; }
  };
  function sec(k, kay) { konu = k; suz(); try { history.replaceState(null, "", k ? "?konu=" + k : location.pathname); } catch (e) {} if (kay) $("#akis").scrollIntoView({ behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth" }); }
  dug.forEach(function (b) { b.onclick = function () { sec(b.getAttribute("data-konu")); }; }); kutu.addEventListener("input", function () { suz(); }); $("button", bos).onclick = function () { kutu.value = ""; sec(""); kutu.focus(); };
  $$(".ra-tab a").forEach(function (a) { a.addEventListener("click", function (e) { if (e.ctrlKey || e.metaKey || e.shiftKey) return; e.preventDefault(); kutu.value = ""; sec(a.getAttribute("data-konu"), true); }); });

  /* Bağlar: bir cildin üstüne gelince ilgili ciltlere altın iplikler uzanır (fare ve klavye) */
  var NS = "http://www.w3.org/2000/svg", svg = document.createElementNS(NS, "svg"), az = matchMedia("(prefers-reduced-motion: reduce)").matches, zam = 0; svg.setAttribute("class", "ra-ip"); svg.setAttribute("aria-hidden", "true"); raf.append(svg);
  function bagSil() { clearTimeout(zam); raf.classList.remove("bag"); svg.replaceChildren(); K.forEach(function (k) { k.classList.remove("bagli"); }); }
  function bag(k) {
    bagSil(); var R = raf.getBoundingClientRect(), orta = function (x) { var r = $(".ra-cilt", x).getBoundingClientRect(); return [r.left - R.left + r.width / 2, r.top - R.top + r.height * .5, r.width]; }, a = orta(k), n = 0; k.classList.add("bagli");
    k.getAttribute("data-ilgili").split(" ").forEach(function (s) { var h = K.filter(function (x) { return x.getAttribute("data-slug") === s && !x.hidden; })[0]; if (!h) return; h.classList.add("bagli"); var b = orta(h), p = document.createElementNS(NS, "path"), sark = 50 + Math.abs(b[0] - a[0]) * .10; p.setAttribute("d", "M" + a[0] + " " + a[1] + "C" + (a[0] + (b[0] - a[0]) * .3) + " " + (a[1] + sark) + " " + (a[0] + (b[0] - a[0]) * .7) + " " + (b[1] + sark) + " " + b[0] + " " + b[1]); svg.append(p); var L = p.getTotalLength(); if (!az) p.animate([{ strokeDasharray: L, strokeDashoffset: L }, { strokeDasharray: L, strokeDashoffset: 0 }], { duration: 650, delay: n * 90, easing: "cubic-bezier(.3,.7,.2,1)", fill: "backwards" }); n++; });
    if (n) raf.classList.add("bag");
  }
  K.forEach(function (k) { var a = $("a", k); a.addEventListener("pointerenter", function (e) { if (e.pointerType !== "mouse") return; clearTimeout(zam); zam = setTimeout(function () { bag(k); }, 260); }); a.addEventListener("pointerleave", bagSil); a.addEventListener("focus", function () { if (a.matches(":focus-visible")) bag(k); }); a.addEventListener("blur", bagSil); });
  suz(); if (konu && location.search) $("#akis").scrollIntoView();
})();
