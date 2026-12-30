// Tasarım kataloğu: bina, süzgeç (sönen ışıklar), dükkânın içi, işaretlenenler listesi ve canlı önizleme.
(function () {
  var kok = document.querySelector("[data-katalog]"); if (!kok) return;
  var WA = "https://wa.me/905010683308?text=", az = matchMedia("(prefers-reduced-motion:reduce)").matches, V = "?v=" + kok.getAttribute("data-surum");
  var tasarruf = navigator.connection && navigator.connection.saveData, dik = matchMedia("(max-aspect-ratio:3/4)");
  var H = document.documentElement, kr = null;

  // --- duvardaki site: içinde durulan dükkânda videosu oynar
  function video(oda, m, oyna) {
    var ic = oda.querySelector(".dkn-ic"), v = ic.querySelector("video"), y = m + (dik.matches ? "-d" : "") + ".mp4" + V;
    if (!oyna || az || tasarruf) { if (v) v.pause(); return; }
    if (!v) {
      v = document.createElement("video"); v.muted = v.loop = v.playsInline = true; v.setAttribute("playsinline", ""); v.setAttribute("aria-hidden", "true"); v.tabIndex = -1;
      v.addEventListener("playing", function () { v.classList.add("oynuyor"); }); ic.insertBefore(v, ic.querySelector(".dkn-duvar"));
    }
    if (v.getAttribute("src") !== y) { v.classList.remove("oynuyor"); v.setAttribute("src", y); }
    var p = v.play(); if (p) p.catch(function () {});
  }
  // siteye girerken duvara yaklaşılır
  function gir(oda, git) {
    var k = oda.querySelector(".dkn-kutu"), d = oda.querySelector(".dkn-site img").getBoundingClientRect(), r = k.getBoundingClientRect();
    if (az || !k.animate || !d.width) { git(); return; }
    var s = Math.max(r.width / d.width, r.height / d.height) * 1.04, x = r.left + r.width / 2 - (d.left + d.width / 2), y = r.top + r.height / 2 - (d.top + d.height / 2);
    var a = k.querySelector(".dkn-ic").animate([{ transform: "translate(-50%,-50%)" }, { transform: "translate(calc(-50% + " + x * s + "px),calc(-50% + " + y * s + "px)) scale(" + s + ")" }], { duration: 520, easing: "cubic-bezier(.6,0,.75,.4)", fill: "forwards" });
    a.onfinish = git; addEventListener("pageshow", function () { a.cancel(); }, { once: true });
  }
  document.addEventListener("click", function (e) {
    if (e.metaKey || e.ctrlKey || e.shiftKey || e.button) return;
    var oda = e.target.closest(".dkn-oda"); if (!oda) return;
    var b = e.target.closest("[data-gir]"); if (!b && e.target.closest(".dkn-kutu") && !e.target.closest("iframe")) b = oda.querySelector("[data-gir]");
    if (!b) return; e.preventDefault(); gir(oda, function () { location.href = b.href; });
  });

  // --- işaretlenenler: yalnız bu sekmede durur, hiçbir yere gönderilmez
  var serit = kok.querySelector(".kt-serit"), L = [];
  try { L = JSON.parse(sessionStorage.getItem("katalog") || "[]").filter(function (o) { return o && o.s && o.a; }); } catch (e) { L = []; }
  function boya() {
    document.querySelectorAll("[data-isaret]").forEach(function (b) {
      var v = L.some(function (o) { return o.s === b.getAttribute("data-isaret"); });
      b.setAttribute("aria-pressed", v); b.lastElementChild.textContent = v ? "Listemde" : "Listeme ekle";
    });
    serit.hidden = !L.length; var b = L.length ? serit.offsetHeight + "px" : ""; document.body.style.paddingBottom = b; H.style.setProperty("--serit", b || "0px");
    if (!L.length) return;
    serit.querySelector("p").firstChild.data = L.length + " tasarım"; serit.querySelector("p span").textContent = " listenizde: " + L.map(function (o) { return o.a; }).join(", ");
    serit.querySelector("[data-gonder]").href = WA + encodeURIComponent("Merhaba, katalogda " + (L.length > 1 ? "şu tasarımları" : "şu tasarımı") + " beğendim:\n" + L.map(function (o) { return "- " + o.a + " (vitrudio.com/katalog/" + o.s + ")"; }).join("\n") + "\nİşletmem için benzerini konuşmak istiyorum.");
  }
  function sakla() { try { sessionStorage.setItem("katalog", JSON.stringify(L)); } catch (e) {} boya(); }
  document.addEventListener("click", function (e) {
    var b = e.target.closest("[data-isaret]");
    if (b) { var s = b.getAttribute("data-isaret"), n = L.length; L = L.filter(function (o) { return o.s !== s; }); if (L.length === n) L.push({ s: s, a: b.getAttribute("data-ad") }); sakla(); }
    if (e.target.closest("[data-temizle]")) { L = []; sakla(); }
  });
  addEventListener("resize", boya); boya();

  // --- tek tasarım sayfası: geniş ekranda duvardaki site canlıdır, dükkânın içinde gezilir
  var tek = kok.querySelector(".tk-oda");
  if (tek) {
    // binadan girilip örnek gezildikten sonra geri gelindiyse bina aynı belgede sayılır, sayfa kendisi yenilenmez
    addEventListener("popstate", function () { if (location.pathname !== "/katalog/" + kok.getAttribute("data-slug")) location.reload(); });
    if (history.state && history.state.kr) { history.scrollRestoration = "manual"; scrollTo(0, 0); }
    var geri = kok.querySelector(".kt-geri"), ic = tek.querySelector(".dkn-ic"), genis = matchMedia("(min-width:1000px) and (min-aspect-ratio:3/4)"), cam = null, f = null;
    try { var q0 = sessionStorage.getItem("katalog-suz"); if (/^[a-z=&-]+$/.test(q0 || "")) geri.href = "/katalog?" + q0; } catch (e) {}
    var olc = function () { if (!f) return; var o = cam.clientWidth / 1280; f.style.width = "1280px"; f.style.height = cam.clientHeight / o + "px"; f.style.transform = "scale(" + o + ")"; };
    var kur = function () {
      if (genis.matches) {
        video(tek, tek.getAttribute("data-m"), false);
        if (!f) { cam = document.createElement("div"); cam.className = "dkn-cam"; f = document.createElement("iframe"); f.title = ic.getAttribute("data-ad") + " canlı önizleme"; f.addEventListener("load", function () { setTimeout(function () { if (f) f.classList.add("hazir"); }, 250); }); f.src = ic.getAttribute("data-canli"); cam.appendChild(f); ic.insertBefore(cam, ic.querySelector(".dkn-duvar")); }
        olc();
      } else { if (f) { cam.remove(); f = null; } video(tek, tek.getAttribute("data-m"), true); }
    };
    [genis, dik].forEach(function (m) { if (m.addEventListener) m.addEventListener("change", kur); else m.addListener(kur); });
    kur(); addEventListener("resize", olc);
    if ("IntersectionObserver" in window) new IntersectionObserver(function (l) { if (!genis.matches) video(tek, tek.getAttribute("data-m"), l[0].isIntersecting); }, { threshold: .2 }).observe(tek);
    return;
  }

  // --- süzgeç: uymayan dükkânlar kepenk indirir
  var bina = kok.querySelector("[data-bina]"), dk = [].slice.call(bina.querySelectorAll(".bn-d[data-slug]")), isler = [].slice.call(kok.querySelectorAll(".kt-gercek .kt-kart")), gercek = kok.querySelector("[data-gercek]"), sayac = kok.querySelector("[data-sayac]");
  var sec = { sektor: "", tarz: "" }, hepsi = dk.concat(isler), birakti = "";
  function uyar(k, t, d) { return !d || (" " + k.getAttribute("data-" + t) + " ").indexOf(" " + d + " ") > -1; }
  function cift(t, d, o) { return dk.some(function (k) { return uyar(k, t, d) && uyar(k, o, sec[o]); }); }
  // birlikte dükkânı olmayan seçimde öteki sıra "Hepsi"ye döner, bina hiç kararmaz
  function dusur(t) { var o = t === "sektor" ? "tarz" : "sektor"; if (sec[t] && sec[o] && !cift(t, sec[t], o)) { birakti = kok.querySelector("[data-" + o + '-sec="' + sec[o] + '"]').textContent; sec[o] = ""; } }
  // yüksek binada içinde açık dükkân kalmayan kat toplanır, uyanlar çatının altında bir araya gelir
  var ul = bina.querySelector(".bn-kat"), yuksek = ul.classList.contains("yuksek"), katGec = 0;
  function topla(canli) {
    if (!yuksek) return;
    var L = [].slice.call(ul.children), once = getComputedStyle(ul).gridTemplateRows; clearTimeout(katGec);
    ul.classList.add("dur"); ul.style.gridTemplateRows = ""; L.forEach(function (d) { d.inert = false; d.classList.remove("kapali"); });
    var olcu = getComputedStyle(ul).gridTemplateRows.split(" "), y = [], kat = {};
    L.forEach(function (d) { var t = d.offsetTop; if (!(t in kat)) { kat[t] = { l: [], a: false }; y.push(t); } kat[t].l.push(d); if (!d.classList.contains("sonuk")) kat[t].a = true; });
    var kapali = y.filter(function (t) { return !kat[t].a; }).length;
    if (!kapali || kapali === y.length || y.length !== olcu.length) { if (canli && !az && once.split(" ").length === olcu.length && once !== olcu.join(" ")) akit(once, olcu.join(" "), true); else ul.classList.remove("dur"); return; }
    y.forEach(function (t, i) { if (!kat[t].a) { olcu[i] = "0px"; kat[t].l.forEach(function (d) { d.inert = true; d.classList.add("kapali"); }); } });
    if (canli && !az) akit(once, olcu.join(" ")); else { ul.style.gridTemplateRows = olcu.join(" "); }
  }
  function akit(a, b, sil) { ul.style.gridTemplateRows = a; ul.offsetHeight; ul.classList.remove("dur"); ul.style.gridTemplateRows = b; if (sil) katGec = setTimeout(function () { ul.classList.add("dur"); ul.style.gridTemplateRows = ""; ul.offsetHeight; ul.classList.remove("dur"); }, 750); }
  if (yuksek) { var en = innerWidth; addEventListener("resize", function () { if (innerWidth !== en) { en = innerWidth; topla(false); } }); }
  function suz(yaz) {
    var n = 0, g = 0, suzuk = sec.sektor || sec.tarz;
    hepsi.forEach(function (k) { var v = uyar(k, "sektor", sec.sektor) && uyar(k, "tarz", sec.tarz), G = isler.indexOf(k) > -1; if (G) { k.hidden = !v; if (v) g++; } else { k.classList.toggle("sonuk", !v); if (v) n++; } });
    bina.querySelector(".bn-bos").classList.toggle("sonuk", !!(suzuk && n)); gercek.hidden = !g;
    sayac.textContent = !suzuk ? "Dükkânlardan birine dokunun." : n ? n + " dükkân açık" + (birakti ? "" : ", ötekiler kepenk indirdi") + (g ? ", " + g + " yayında olan iş aşağıda" : "") + "." : "Bu ikisi bir arada henüz yok. Boş dükkân sizin olabilir."; if (birakti) sayac.textContent = birakti + " seçimi kaldırıldı. " + sayac.textContent; birakti = "";
    ["sektor", "tarz"].forEach(function (t) {
      var o = t === "sektor" ? "tarz" : "sektor";
      kok.querySelectorAll("[data-" + t + "-sec]").forEach(function (b) { var d = b.getAttribute("data-" + t + "-sec"); b.setAttribute("aria-pressed", d === sec[t]); b.classList.toggle("yok", !cift(t, d, o)); });
    });
    var q = []; if (sec.sektor) q.push("is=" + sec.sektor); if (sec.tarz) q.push("tarz=" + sec.tarz); q = q.join("&");
    try { sessionStorage.setItem("katalog-suz", q); } catch (e) {}
    topla(yaz);
    if (!yaz) return;
    history.replaceState(null, "", "/katalog" + (q ? "?" + q : ""));
    // telefonda ilk yanan dükkân görünür kalsın
    var ilk = suzuk && dk.filter(function (k) { return !k.classList.contains("sonuk"); })[0];
    if (ilk) { var r = ilk.getBoundingClientRect(); if (yuksek) { r = ul.getBoundingClientRect(); r = { top: r.top, bottom: r.top + 170 }; } if (r.bottom > innerHeight || r.top < 60) scrollTo({ top: scrollY + r.top - innerHeight * .45, behavior: az ? "auto" : "smooth" }); }
  }
  var P = new URLSearchParams(location.search), varMi = function (t, d) { return d && /^[a-z-]+$/.test(d) && kok.querySelector("[data-" + t + '-sec="' + d + '"]') ? d : ""; };
  sec.sektor = varMi("sektor", P.get("is")); sec.tarz = varMi("tarz", P.get("tarz"));
  ["sektor", "tarz"].forEach(function (t) { kok.querySelectorAll("[data-" + t + "-sec]").forEach(function (b) { b.addEventListener("click", function () { var d = b.getAttribute("data-" + t + "-sec"); sec[t] = sec[t] === d ? "" : d; dusur(t); suz(true); }); }); });
  dusur("sektor"); suz(false); document.body.appendChild(serit);
  kok.querySelectorAll(".kt-sira button[aria-pressed=true]").forEach(function (b) { var k = b.parentNode; k.scrollLeft = b.offsetLeft - k.offsetLeft - (k.clientWidth - b.offsetWidth) / 2; });
  // ilk açılışta gündüz kepenkler, akşam ışıklar birer birer açılır
  var gordu = false; try { gordu = sessionStorage.getItem("katalog-isik"); sessionStorage.setItem("katalog-isik", "1"); } catch (e) {}
  if (!az && !gordu && !sec.sektor && !sec.tarz) {
    var sira = [].slice.call(bina.querySelectorAll(".bn-d")); sira.forEach(function (d, i) { d.classList.add("yaniyor"); d.style.setProperty("--i", i); d.querySelector(".bn-oda").style.setProperty("--gec", (120 + ((i * 7) % sira.length) * 95) + "ms"); });
    setTimeout(function () { sira.forEach(function (d) { d.classList.remove("yaniyor"); }); }, 2400);
  }

  // --- yaşayan bina: saat ilerledikçe gök döner, düğme ya da güneş günü ilerletir
  var Z = window.katalogSaat, gunes = bina.querySelector(".bn-gunes"), anYazi = kok.querySelector("[data-an]"), gunu = kok.querySelector("[data-gunu]");
  if (Z) {
    var AN = { sabah: "bina yeni uyanıyor", gunduz: "binada gündüz", aksam: "binada akşam oluyor", gece: "binada gece" }, akis = 0, yazGec = 0;
    var saatYaz = function () {
      var d = Math.round(Z.saat * 60) % 1440, y = ("0" + Math.floor(d / 60)).slice(-2) + "." + ("0" + d % 60).slice(-2);
      anYazi.textContent = (Z.elle ? "Saat " : "Şu an ") + y + ", " + AN[Z.an] + "."; gunu.textContent = Z.elle && !Z.adres ? "Saatime dön" : Z.an === "gece" ? "Gündüz olsun" : "Gece olsun"; gunu.hidden = false;
      gunes.setAttribute("aria-valuenow", Math.round(Z.saat * 10) / 10); gunes.setAttribute("aria-valuetext", y + ", " + AN[Z.an]);
      // seçilen saat örnekten geri dönünce de kalsın
      clearTimeout(yazGec); yazGec = setTimeout(function () { try { if (Z.elle && !Z.adres) sessionStorage.setItem("katalog-saat", Z.saat.toFixed(2)); else sessionStorage.removeItem("katalog-saat"); } catch (e) {} }, 150);
    };
    // sahnelerin görselleri ancak gün ilerletilince iner
    var yukle = function (sonra) {
      if (H.classList.contains("yuk")) { sonra(); return; }
      var dar = innerWidth <= 760 ? "cati-dar-" : "cati-", bekle = ["gunduz", "aksam", "gece"].map(function (a) { return new Promise(function (r) { var i = new Image(); i.onload = i.onerror = r; i.src = "/img/katalog/" + dar + a + ".webp" + V; }); });
      Promise.race([Promise.all(bekle), new Promise(function (r) { setTimeout(r, 1500); })]).then(function () { H.classList.add("yuk"); sonra(); });
    };
    var ilerlet = function (hedef) {
      cancelAnimationFrame(akis); var bas = Z.saat, yol = (hedef - bas + 24) % 24, t0 = 0, sure = 1400 + yol * 130;
      if (az) { Z.kur(hedef); saatYaz(); return; }
      var kare = function (t) { t0 = t0 || t; var o = Math.min(1, (t - t0) / sure), e = o < .5 ? 2 * o * o : 1 - Math.pow(-2 * o + 2, 2) / 2; Z.kur(bas + yol * e); saatYaz(); if (o < 1) akis = requestAnimationFrame(kare); };
      akis = requestAnimationFrame(kare);
    };
    Z.adres = Z.elle && !Z.secilen; saatYaz();
    gunu.addEventListener("click", function () { var don = Z.elle && !Z.adres, gece = Z.an === "gece"; yukle(function () { Z.adres = false; Z.elle = !don; ilerlet(don ? Z.gercek() : gece ? 12.5 : Math.max(21.5, Z.batim + 1)); }); });
    // güneşi ya da ayı sürüklemek
    var tut = null;
    gunes.addEventListener("pointerdown", function (e) { cancelAnimationFrame(akis); tut = { x: e.clientX, s: Z.saat }; try { gunes.setPointerCapture(e.pointerId); } catch (x) {} yukle(function () {}); });
    gunes.addEventListener("pointermove", function (e) {
      if (!tut) return; var gen = bina.clientWidth * .92, sure = Z.ay ? 24 - Z.batim + Z.dogum : Z.batim - Z.dogum, d = (e.clientX - tut.x) / gen * sure; if (!d) return;
      tut.x = e.clientX; Z.elle = true; Z.adres = false; Z.kur(Z.saat + d); saatYaz();
    });
    ["pointerup", "pointercancel"].forEach(function (o) { gunes.addEventListener(o, function () { tut = null; }); });
    gunes.addEventListener("keydown", function (e) { var d = { ArrowRight: .5, ArrowUp: .5, ArrowLeft: -.5, ArrowDown: -.5, Home: 12 - Z.saat, End: 23 - Z.saat }[e.key]; if (!d) return; e.preventDefault(); yukle(function () { Z.elle = true; Z.adres = false; Z.kur(Z.saat + d); saatYaz(); }); });
    setInterval(function () { if (!Z.elle && !document.hidden) { Z.kur(Z.gercek()); saatYaz(); } }, 60000);
    document.addEventListener("visibilitychange", function () { if (!document.hidden && !Z.elle) { Z.kur(Z.gercek()); saatYaz(); } });
  }

  // --- dükkânın içi: yana kaydırılan tam ekran odalar
  var veri = JSON.parse(kok.querySelector("[data-odalar]").textContent), baslik = document.title, acik = [], su = -1, itti = false, donus = null, ray, ok;
  function kurKr() {
    kr = document.createElement("div"); kr.className = "dkn"; kr.hidden = true; kr.setAttribute("role", "dialog"); kr.setAttribute("aria-label", "Dükkânın içi");
    kr.innerHTML = '<button type="button" class="dkn-don">Binaya dön</button><div class="dkn-ray"></div><button type="button" class="dkn-ok" data-yon="-1" aria-label="Önceki dükkân"></button><p class="dkn-say"></p><button type="button" class="dkn-ok" data-yon="1" aria-label="Sonraki dükkân"></button>';
    document.body.appendChild(kr); ray = kr.querySelector(".dkn-ray"); ok = kr.querySelectorAll(".dkn-ok");
    kr.querySelector(".dkn-don").addEventListener("click", kapat);
    ok.forEach(function (b) { b.addEventListener("click", function () { git(su + +b.getAttribute("data-yon")); }); });
    var z; ray.addEventListener("scroll", function () { clearTimeout(z); z = setTimeout(yerles, 90); }, { passive: true });
    addEventListener("resize", function () { if (kr.hidden) return; var o = ray.children[su]; if (o) ray.scrollLeft = o.offsetLeft; if (o) video(o, acik[su].m, true); });
    kr.addEventListener("keydown", function (e) {
      if (e.key === "Escape") kapat(); if (e.key === "ArrowRight") git(su + 1); if (e.key === "ArrowLeft") git(su - 1);
    });
  }
  function doldur(i) { var o = ray.children[i]; if (o && !o.firstChild) { var t = document.createElement("template"); t.innerHTML = acik[i].h; var y = t.content.firstChild; o.innerHTML = y.innerHTML; o.setAttribute("aria-label", acik[i].a); } }
  function secili(i) {
    if (i === su) return; if (su > -1 && ray.children[su].firstChild) video(ray.children[su], acik[su].m, false);
    su = i; doldur(i); doldur(i + 1); doldur(i - 1); boya(); video(ray.children[i], acik[i].m, true);
    [].forEach.call(ray.children, function (o, n) { o.inert = n !== i; });
    kr.querySelector(".dkn-say").textContent = (i + 1) + " / " + acik.length; ok[0].disabled = i === 0; ok[1].disabled = i === acik.length - 1; document.title = acik[i].a + " | " + baslik.split(" | ").pop();
    if (itti) history.replaceState({ kr: acik[i].s }, "", "/katalog/" + acik[i].s);
  }
  function yerles() { if (kr.hidden) return; var i = Math.round(ray.scrollLeft / (ray.children[0].offsetWidth + 22)); if (i > -1 && i < acik.length) secili(i); }
  function git(i) { if (i < 0 || i >= acik.length) return; doldur(i); ray.scrollTo({ left: ray.children[i].offsetLeft, behavior: az ? "auto" : "smooth" }); }
  function ac(slug, hucre, gecmis) {
    if (!kr) kurKr();
    var yanan = function (s) { var d = bina.querySelector('[data-slug="' + s + '"]'); return !d.classList.contains("sonuk"); };
    acik = veri.filter(function (o) { return yanan(slug) ? yanan(o.s) : true; }); su = -1; ray.textContent = "";
    acik.forEach(function () { var o = document.createElement("section"); o.className = "dkn-oda"; ray.appendChild(o); });
    var i = acik.map(function (o) { return o.s; }).indexOf(slug); if (i < 0) return;
    if (gecmis) { history.pushState({ kr: slug }, "", "/katalog/" + slug); itti = true; }
    kr.hidden = false; H.style.overflow = "hidden"; [].forEach.call(document.body.children, function (o) { if (o !== kr && o !== serit) o.inert = true; });
    donus = hucre || bina.querySelector('[data-slug="' + slug + '"] a'); secili(i); ray.scrollLeft = ray.children[i].offsetLeft; kr.querySelector(".dkn-don").focus({ preventScroll: true });
    oynat(donus, false);
  }
  // hücreden odaya tek hareket: aynı oda büyür, bina da ona doğru yaklaşır
  function oynat(a, tersi, bitti) {
    var h = a && a.querySelector(".bn-oda"), r = h && h.getBoundingClientRect(), oda = ray.children[su], k = oda.querySelector(".dkn-kutu"), alt = oda.querySelector(".dkn-alt");
    if (az || !kr.animate || !r || !r.width || r.bottom < 0 || r.top > innerHeight) { if (bitti) bitti(); return; }
    var R = k.getBoundingClientRect(), W = innerWidth, B = innerHeight, s = Math.max(r.width, r.height * 1.4627) / Math.max(R.width, R.height * 1.4627); if (dik.matches) s = r.height / R.height * 1.25;
    var x = r.left + r.width / 2 - (R.left + R.width / 2), y = r.top + r.height / 2 - (R.top + R.height / 2), E = { duration: tersi ? 420 : 620, easing: "cubic-bezier(.3,.05,.1,1)", direction: tersi ? "reverse" : "normal", fill: "both" };
    var L = [kr.animate([{ clipPath: "inset(" + r.top + "px " + (W - r.right) + "px " + (B - r.bottom) + "px " + r.left + "px)" }, { clipPath: "inset(0px 0px 0px 0px)" }], E),
      k.animate([{ transform: "translate(" + x + "px," + y + "px) scale(" + s + ")" }, { transform: "none" }], E),
      alt.animate([{ transform: "translateY(100%)" }, { transform: "translateY(100%)", offset: .5 }, { transform: "none" }], E)];
    L[0].onfinish = function () { if (bitti) bitti(); L.forEach(function (q) { q.cancel(); }); };
  }
  function kapa() {
    if (!kr || kr.hidden) return; var s = acik[su].s, a = bina.querySelector('[data-slug="' + s + '"] a');
    [].forEach.call(document.body.children, function (o) { o.inert = false; }); H.style.overflow = ""; document.title = baslik; itti = false;
    var r = a.getBoundingClientRect(); if (r.top < 60 || r.bottom > innerHeight) scrollTo(0, scrollY + r.top - innerHeight * .4);
    oynat(a, true, function () { kr.hidden = true; video(ray.children[su], acik[su].m, false); }); a.focus({ preventScroll: true });
  }
  function kapat() { if (itti) history.back(); else kapa(); }
  addEventListener("popstate", function (e) { if (e.state && e.state.kr) { ac(e.state.kr, null, false); itti = true; } else kapa(); });
  bina.addEventListener("click", function (e) {
    if (e.metaKey || e.ctrlKey || e.shiftKey || e.button) return;
    var d = e.target.closest(".bn-d[data-slug]"); if (!d) return; e.preventDefault(); ac(d.getAttribute("data-slug"), d.querySelector("a"), true);
  });
})();
