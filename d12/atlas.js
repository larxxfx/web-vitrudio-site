// Bilgi Atlası: bölge seçimi, haritada arama, derinlik ve ışık. Kütüphane yok. Süzgecin kendisi evren.js içindedir.
(function () {
  var hr = document.querySelector("[data-atlas]");
  if (!hr) return;
  var az = matchMedia("(prefers-reduced-motion: reduce)"), fare = matchMedia("(hover:hover) and (pointer:fine) and (min-width:1000px)");
  var hepsi = function (s, k) { return [].slice.call((k || document).querySelectorAll(s)); };
  var paneller = hepsi("[data-bilgi]", hr), parcalar = hepsi(".yk,.yz path,.tp,.bolgeler li", hr);
  var bag = {}, simdi = "", bekle = 0;
  hepsi(".bolgeler a", hr).forEach(function (a) { bag[a.getAttribute("data-b")] = a; });
  paneller.forEach(function (p) { var t = p.querySelector("[data-tepe]"); if (t) t.ilk = t.textContent; });

  // Etkin bölge: haritası parlar, soldaki alanda adı ve açıklaması görünür. "" ise harita işaretleri geri gelir.
  function sec(b, tepe) {
    clearTimeout(bekle);
    if (b !== simdi) {
      simdi = b;
      hr.classList.toggle("secili", !!b);
      parcalar.forEach(function (x) { x.classList.toggle("etkin", !!b && x.classList.contains(b)); });
      paneller.forEach(function (p) {
        p.classList.toggle("acik", p.getAttribute("data-bilgi") === b); // paneldeki bağlantı sekme durağı değildir: bölge adı aynı sayfayı açar
      });
    }
    paneller.forEach(function (p) { var t = p.querySelector("[data-tepe]"); if (t) { var y = tepe && p.getAttribute("data-bilgi") === b ? tepe : t.ilk; if (t.textContent !== y) t.textContent = y; } });
  }
  function birak() { clearTimeout(bekle); bekle = setTimeout(function () { sec(""); }, 260); }

  var harita = hr.querySelector(".hr-harita"), dokunma = false;
  harita.addEventListener("pointerdown", function (e) { dokunma = e.pointerType !== "mouse"; });
  harita.addEventListener("pointerover", function (e) {
    if (e.pointerType !== "mouse") return;
    var x = e.target.closest("[data-b]");
    if (x) sec(x.getAttribute("data-b"), x.getAttribute("data-ad")); else birak();
  });
  hr.addEventListener("pointerleave", function (e) {
    var o = document.activeElement;
    if (e.pointerType === "mouse" && !(o && o.closest(".bolgeler") && o.matches(":focus-visible"))) birak();
  });
  hr.addEventListener("focusout", function (e) { if (simdi && !hr.contains(e.relatedTarget)) birak(); });
  hr.querySelector(".hr-panel").addEventListener("pointerenter", function () { clearTimeout(bekle); });
  // Dokunmatikte ilk dokunuş bölgeyi tanıtır, ikincisi arşivi açar. Farede tek tık yeter.
  harita.addEventListener("click", function (e) {
    var x = e.target.closest("[data-b]");
    if (!x) { if (dokunma) sec(""); return; }
    var b = x.getAttribute("data-b");
    if (dokunma && e.detail && b !== simdi) { // detail 0: klavye ya da yardımcı teknoloji, doğrudan açar
      e.preventDefault(); sec(b);
      hr.querySelector(".hr-panel").scrollIntoView({ block: "nearest", behavior: az.matches ? "auto" : "smooth" });
      return;
    }
    if (!e.target.closest("a") && bag[b]) bag[b].click(); // kapalı bölgenin bağlantısı yoktur
  });
  Object.keys(bag).forEach(function (b) {
    bag[b].addEventListener("focus", function () { if (bag[b].matches(":focus-visible")) sec(b); });
  });
  hr.addEventListener("keydown", function (e) { if (e.key === "Escape") sec(""); });

  // Haritada arama: aynı arama Son yayınlar bölümünü süzer, haritada da bulunan tepeler kalır.
  var ust = document.getElementById("hr-q"), alt = document.getElementById("ar-q"), sayac = hr.querySelector("[data-hr-sayac]");
  var arsiv = document.getElementById("son-yayinlar"), liste = arsiv.querySelector(".ar-liste"), dahasi = arsiv.querySelector("[data-dahasi]"), acik = false;
  var satir = {}, tepeler = hepsi(".tp", hr);
  hepsi("[data-ara]", liste).forEach(function (l) { satir[l.querySelector("a").getAttribute("href")] = l; });
  function sade(s) { return s.toLocaleLowerCase("tr").normalize("NFD").replace(/[\u0300-\u036f]/g, "").replace(/ı/g, "i"); }
  function yenile() {
    var q = alt.value.trim(), kd = arsiv.querySelector("[data-kat][aria-pressed=true]"), kat = kd ? kd.getAttribute("data-kat") : "", suzulu = !!(q || kat);
    var soz = sade(q).split(/\s+/), n = hepsi("[data-ara]:not([hidden])", liste).length;
    tepeler.forEach(function (t) {
      var l = satir[t.getAttribute("href")], v = l ? !l.hidden : false;
      if (!l && q && !kat) { // müzenin salonları listede yoktur, haritada aranır
        var ad = sade("3b galeri müze creative lab " + t.getAttribute("data-ad"));
        v = soz.every(function (p) { return ad.indexOf(p) > -1; }); if (v) n++;
      }
      t.classList.toggle("bulundu", suzulu && v); t.classList.toggle("sonuk", suzulu && !v);
    });
    sayac.textContent = q ? (n ? n + " sonuç bulundu, haritada işaretli" : "Haritada böyle bir yer yok. Başka bir sözcük deneyin.") : "";
    liste.classList.toggle("onde", !suzulu); liste.classList.toggle("kisa", !acik && !suzulu); dahasi.hidden = acik || suzulu;
  }
  // Üstteki kutu her şeyde arar: aşağıda seçili kalmış kategori varsa kalkar
  ust.addEventListener("input", function () {
    if (alt.value === ust.value) return;
    alt.value = ust.value;
    var t = arsiv.querySelector('[data-kat=""]');
    if (t && t.getAttribute("aria-pressed") !== "true") t.click();
    alt.dispatchEvent(new Event("input", { bubbles: true }));
  });
  alt.addEventListener("input", function () { ust.value = alt.value; });
  alt.addEventListener("input", yenile);
  arsiv.addEventListener("click", function (e) { if (e.target.closest("[data-kat],[data-temizle]")) { ust.value = alt.value; yenile(); } });
  dahasi.addEventListener("click", function () { var ilk = hepsi("li", liste).filter(function (l) { return !l.offsetParent && !l.classList.contains("one-tekrar"); })[0]; acik = true; yenile(); if (ilk) ilk.querySelector("a").focus({ preventScroll: true }); });
  function git() { document.getElementById("ar-bas").focus({ preventScroll: true }); arsiv.scrollIntoView({ behavior: az.matches ? "auto" : "smooth" }); }
  alt.addEventListener("keydown", function (e) { if (e.key === "Enter") alt.blur(); }); // telefonda klavye sonuçların önünden çekilir
  ust.addEventListener("keydown", function (e) { if (e.key === "Enter") { e.preventDefault(); git(); } });
  hr.querySelector("[data-git]").addEventListener("click", git);
  // evren.js adresteki ?ara= ve ?kategori= değerlerini uyguladıktan sonra
  function ilk() { ust.value = alt.value; yenile(); }
  ilk(); addEventListener("pageshow", ilk);

  // Derinlik: imleçle çizgiler, tepeler ve adlar yüksekliklerine göre birkaç piksel kayar; ışık yönü döner. Yalnızca farede.
  var sahne = hr.querySelector(".at-sahne"), dogu = hr.querySelector(".dogu"), hx = 0, hy = 0, x = 0, y = 0, isik = 0, isikH = 0, son = 0, donuyor = false;
  var katman = [[".kt", 2.5], [".tepeler", 4.5], ["nav", 8]].map(function (k) { return [sahne.querySelector(k[0]), k[1]]; });
  function baslat() { if (!donuyor) { donuyor = true; son = 0; requestAnimationFrame(kare); } }
  function isigiGetir() {
    if (dogu.src) return;
    hr.classList.add("derin"); dogu.hidden = false;
    dogu.src = "/img/atlas/" + dogu.getAttribute("data-isik") + (sahne.offsetWidth * devicePixelRatio > 1300 ? ".webp" : "-k.webp") + "?v=" + dogu.getAttribute("data-v");
    dogu.decode().then(function () { isikH = 1; baslat(); }, function () {});
  }
  function kare(t) {
    var a = 1 - Math.pow(.91, (son ? Math.min(t - son, 50) : 16.7) / 16.7); son = t; // ekranın tazeleme hızından bağımsız
    x += (hx - x) * a; y += (hy - y) * a; isik += (isikH - isik) * a;
    if (Math.abs(hx - x) + Math.abs(hy - y) + Math.abs(isikH - isik) < .002) { x = hx; y = hy; isik = isikH; donuyor = false; }
    katman.forEach(function (k) { k[0].style.transform = "translate3d(" + (-x * k[1]).toFixed(2) + "px," + (-y * k[1]).toFixed(2) + "px,0)"; });
    dogu.style.opacity = (isik * Math.max(0, Math.min(.85, x * .5 + .2))).toFixed(3);
    if (donuyor) requestAnimationFrame(kare);
  }
  hr.addEventListener("pointermove", function (e) {
    if (e.pointerType !== "mouse" || !fare.matches || az.matches) return;
    isigiGetir();
    var r = hr.getBoundingClientRect(); hx = (e.clientX - r.left) / r.width * 2 - 1; hy = (e.clientY - r.top) / r.height * 2 - 1;
    baslat();
  });
  fare.addEventListener("change", function () { if (!fare.matches) katman.forEach(function (k) { k[0].style.transform = ""; }); });
})();
