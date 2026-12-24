// Telefon menüsü, iş vitrini ve kaydırınca beliren öğeler. Başka kütüphane yok.
(function () {
  var dugme = document.querySelector(".menu-dugme");
  var menu = document.getElementById("menu");
  if (dugme && menu) {
    var etiket = dugme.querySelector(".gizli");
    function ayarla(acik) {
      menu.classList.toggle("acik", acik);
      dugme.setAttribute("aria-expanded", acik ? "true" : "false");
      if (etiket) etiket.textContent = acik ? "Menüyü kapat" : "Menüyü aç";
    }
    dugme.addEventListener("click", function () { ayarla(!menu.classList.contains("acik")); });
    menu.addEventListener("click", function (e) { if (e.target.closest("a")) ayarla(false); });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && menu.classList.contains("acik")) { ayarla(false); dugme.focus(); }
    });
    window.matchMedia("(min-width: 821px)").addEventListener("change", function (m) { if (m.matches) ayarla(false); });
  }

  var azHareket = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  // Açılıştaki iş vitrini: parmakla, ok tuşlarıyla ya da düğmelerle kaydırılır.
  // Kendiliğinden ilerler; ziyaretçi bir kez dokunduğu, kaydırdığı ya da tuşa bastığı anda bu tamamen durur.
  // Az hareket isteyenlerde kendiliğinden ilerlemez.
  var kaydir = document.querySelector(".kaydir");
  if (kaydir) {
    var slaytlar = Array.prototype.slice.call(kaydir.querySelectorAll(".slayt"));
    var noktaKutu = document.querySelector(".vitrin-kontrol .noktalar");
    var geri = document.querySelector(".vitrin-kontrol .geri");
    var ileri = document.querySelector(".vitrin-kontrol .ileri");
    var noktalar = [];
    var telSerit = document.querySelector(".tel-serit");
    var telEkran = document.querySelector(".tel-ekran");
    var adYazi = document.querySelector(".slayt-ad");
    // Telefonun ekranı tabletin kaydırmasını adım adım izler; telefon kendisi yerinde durur.
    var telKare = 0;
    function telIzle() {
      telKare = 0;
      if (!telSerit || !telEkran) return;
      // Yüzdeyle kaydırılır: ekran genişliği küsuratlı olunca iş sayısı arttıkça yandaki işin kenarı görünmesin.
      var oran = kaydir.scrollLeft / Math.max(1, kaydir.getBoundingClientRect().width);
      telSerit.style.transform = "translate3d(" + (-oran * 100) + "%,0,0)";
    }
    var otomatik = !azHareket && slaytlar.length > 1;
    var zamanlayici = null;
    var simdiki = 0;
    slaytlar.forEach(function (sl, i) {
      var ad = sl.getAttribute("data-ad") || String(i + 1);
      sl.setAttribute("aria-label", (i + 1) + " / " + slaytlar.length + ": " + ad);
      if (!noktaKutu) return;
      var b = document.createElement("button");
      b.type = "button";
      b.setAttribute("role", "tab");
      b.textContent = ad;
      b.addEventListener("click", function () { dur(); git(i); });
      noktaKutu.appendChild(b);
      noktalar.push(b);
    });
    if (slaytlar.length < 2) { var k = document.querySelector(".vitrin-kontrol"); if (k) k.hidden = true; }
    function isaretle(i) {
      simdiki = i;
      noktalar.forEach(function (b, n) {
        b.setAttribute("aria-selected", n === i ? "true" : "false");
        b.tabIndex = n === i ? 0 : -1;
      });
      slaytlar.forEach(function (sl, n) { sl.setAttribute("aria-hidden", n === i ? "false" : "true"); });
      if (adYazi && slaytlar[i]) {
        var tur = slaytlar[i].getAttribute("data-tur");
        adYazi.textContent = slaytlar[i].getAttribute("data-ad") + (tur ? " · " + tur : "");
      }
    }
    function git(i) {
      i = (i + slaytlar.length) % slaytlar.length;
      kaydir.scrollTo({ left: slaytlar[i].offsetLeft - kaydir.offsetLeft, behavior: azHareket ? "auto" : "smooth" });
      isaretle(i);
    }
    function dur() {
      otomatik = false;
      if (adYazi) adYazi.setAttribute("aria-live", "polite");
      if (zamanlayici) { clearInterval(zamanlayici); zamanlayici = null; }
    }
    var bekleme = null;
    kaydir.addEventListener("scroll", function () {
      if (!telKare) telKare = requestAnimationFrame(telIzle);
      clearTimeout(bekleme);
      bekleme = setTimeout(function () {
        var i = Math.round(kaydir.scrollLeft / kaydir.clientWidth);
        if (i !== simdiki && slaytlar[i]) isaretle(i);
      }, 60);
    }, { passive: true });
    ["pointerdown", "touchstart", "wheel", "keydown", "focusin"].forEach(function (olay) {
      kaydir.addEventListener(olay, dur, { passive: true });
    });
    kaydir.addEventListener("keydown", function (e) {
      if (e.key === "ArrowRight") { e.preventDefault(); git(simdiki + 1); }
      else if (e.key === "ArrowLeft") { e.preventDefault(); git(simdiki - 1); }
    });
    if (noktaKutu) noktaKutu.addEventListener("keydown", function (e) {
      if (e.key !== "ArrowRight" && e.key !== "ArrowLeft") return;
      e.preventDefault(); dur();
      git(simdiki + (e.key === "ArrowRight" ? 1 : -1));
      if (noktalar[simdiki]) noktalar[simdiki].focus();
    });
    if (geri) geri.addEventListener("click", function () { dur(); git(simdiki - 1); });
    if (ileri) ileri.addEventListener("click", function () { dur(); git(simdiki + 1); });
    window.addEventListener("resize", telIzle);
    isaretle(0);
    telIzle();
    if (otomatik) {
      // Kendiliğinden ilerlerken ekran okuyucu her işi yeniden okumaz.
      if (adYazi) adYazi.setAttribute("aria-live", "off");
      zamanlayici = setInterval(function () {
        if (document.hidden || !otomatik) return;
        var r = kaydir.getBoundingClientRect();
        if (r.bottom < 0 || r.top > window.innerHeight) return;
        git(simdiki + 1);
      }, 6000);
    }
  }

  // Örnek işler: soldaki listeden seçilen iş sağda büyük görünür.
  var isSahne = document.querySelector(".is-sahne");
  if (isSahne) {
    var sekmeler = Array.prototype.slice.call(isSahne.querySelectorAll('[role="tab"]'));
    var paneller = sekmeler.map(function (t) { return document.getElementById(t.getAttribute("aria-controls")); });
    function isSec(i, odak) {
      sekmeler.forEach(function (t, n) {
        var acik = n === i;
        t.setAttribute("aria-selected", acik ? "true" : "false");
        t.tabIndex = acik ? 0 : -1;
        if (paneller[n]) { paneller[n].classList.toggle("acik", acik); paneller[n].setAttribute("aria-hidden", acik ? "false" : "true"); }
      });
      if (odak) sekmeler[i].focus();
    }
    sekmeler.forEach(function (t, i) {
      var no = t.querySelector(".no");
      if (no) no.textContent = (i < 9 ? "0" : "") + (i + 1);
      t.addEventListener("click", function () { isSec(i); });
      t.addEventListener("keydown", function (e) {
        var y = { ArrowDown: 1, ArrowRight: 1, ArrowUp: -1, ArrowLeft: -1 }[e.key];
        if (e.key === "Home") y = -i; else if (e.key === "End") y = sekmeler.length - 1 - i;
        if (y === undefined) return;
        e.preventDefault();
        isSec((i + y + sekmeler.length) % sekmeler.length, true);
      });
    });
    if (sekmeler.length) { isSahne.classList.add("hazir"); isSec(0); }
  }

  // Paket grupları: kendi içinde yana kaydırılır, ortadaki kart seçilidir.
  // Yan kartlar içe dönük durur; yan karta dokununca ortaya gelir. Seçilen paket WhatsApp mesajına yazılır.
  var S = window.SITE || {};
  document.querySelectorAll("[data-akis]").forEach(function (akis) {
    var ray = akis.querySelector(".akis-ray");
    var kartlar = Array.prototype.slice.call(ray.querySelectorAll(".akis-kart"));
    if (!kartlar.length) return;
    var yazi = akis.querySelector(".akis-secim b");
    var cta = akis.querySelector("[data-secim]");
    var geri = akis.querySelector(".geri"), ileri = akis.querySelector(".ileri");
    var secili = -1, kare = 0;
    var hedef = -1, durulma = null; // kaydırma sürerken gidilen kart; art arda dokunuşlar bunun üstüne sayılır
    function merkez(k) { return k.offsetLeft + k.offsetWidth / 2 - ray.clientWidth / 2; }
    function git(i) {
      i = Math.max(0, Math.min(kartlar.length - 1, i));
      hedef = i;
      ray.scrollTo({ left: merkez(kartlar[i]), behavior: azHareket ? "auto" : "smooth" });
    }
    function adimla(y) { git((hedef < 0 ? secili : hedef) + y); }
    function sec(i) {
      if (i === secili) return;
      secili = i;
      if (geri) geri.setAttribute("aria-disabled", i === 0 ? "true" : "false");
      if (ileri) ileri.setAttribute("aria-disabled", i === kartlar.length - 1 ? "true" : "false");
      kartlar.forEach(function (k, n) {
        k.classList.toggle("secili", n === i);
        k.setAttribute("aria-current", n === i ? "true" : "false");
      });
      var ad = kartlar[i].getAttribute("data-ad"), fiyat = kartlar[i].getAttribute("data-fiyat");
      if (yazi) yazi.textContent = ad + (fiyat ? " · " + fiyat : "");
      if (cta && S.whatsapp) {
        cta.href = "https://wa.me/" + S.whatsapp + "?text=" + encodeURIComponent("Merhaba, " + ad + " paketini seçtim" + (fiyat ? " (" + fiyat + ")" : "") + ". Bilgi almak istiyorum.");
        cta.textContent = ad + " paketini sor";
      }
    }
    function ciz() {
      kare = 0;
      var orta = ray.scrollLeft + ray.clientWidth / 2, enYakin = 0, enAz = Infinity;
      // Dar ekranda yan kart az döner; yoksa kenarı ekranın dışında kalır ve yanda paket olduğu anlaşılmaz.
      var dar = ray.clientWidth <= 640, egim = dar ? 10 : 30, kucul = dar ? .05 : .12;
      kartlar.forEach(function (k, n) {
        var adim = k.offsetWidth + 16;
        var d = (k.offsetLeft + k.offsetWidth / 2 - orta) / adim;
        if (Math.abs(d) < enAz) { enAz = Math.abs(d); enYakin = n; }
        if (azHareket) { k.style.transform = ""; k.style.opacity = Math.abs(d) > .5 ? ".75" : ""; return; }
        var a = Math.max(-1.6, Math.min(1.6, d));
        k.style.transform = "rotateY(" + (-a * egim).toFixed(2) + "deg) scale(" + (1 - Math.min(Math.abs(a), 1.2) * kucul).toFixed(3) + ")";
        k.style.opacity = (1 - Math.min(Math.abs(a), 1.6) * .28).toFixed(3);
        k.style.zIndex = String(10 - Math.round(Math.abs(a) * 3));
      });
      sec(enYakin);
    }
    ray.addEventListener("scroll", function () {
      if (!kare) kare = requestAnimationFrame(ciz);
      clearTimeout(durulma);
      durulma = setTimeout(function () { hedef = -1; }, 150);
    }, { passive: true });
    window.addEventListener("resize", function () { if (!kare) kare = requestAnimationFrame(ciz); });
    // Yan karta dokunmak onu ortaya getirir; içindeki bağlantı ancak kart ortadayken çalışır.
    kartlar.forEach(function (k, n) {
      k.addEventListener("click", function (e) {
        if (surukledi) { e.preventDefault(); return; } // sürükleme bitti; altındaki bağlantı açılmaz
        if (n === secili) return;
        e.preventDefault();
        git(n);
      });
    });
    if (geri) geri.addEventListener("click", function () { adimla(-1); });
    if (ileri) ileri.addEventListener("click", function () { adimla(1); });
    ray.addEventListener("keydown", function (e) {
      if (e.target !== ray) return;
      if (e.key === "ArrowRight") { e.preventDefault(); adimla(1); }
      else if (e.key === "ArrowLeft") { e.preventDefault(); adimla(-1); }
    });
    // Farede sürükleyerek kaydırma (dokunmatikte tarayıcının kendi kaydırması çalışır).
    var surukle = null, surukledi = false;
    ray.addEventListener("pointerdown", function (e) {
      if (e.pointerType !== "mouse" || e.button !== 0) return;
      surukle = { x: e.clientX, sol: ray.scrollLeft }; surukledi = false;
    });
    window.addEventListener("pointermove", function (e) {
      if (!surukle) return;
      var dx = e.clientX - surukle.x;
      if (!surukledi && Math.abs(dx) < 6) return;
      if (!surukledi) { surukledi = true; ray.classList.add("surukle"); }
      ray.scrollLeft = surukle.sol - dx;
    });
    window.addEventListener("pointerup", function () {
      if (!surukle) return;
      surukle = null;
      if (surukledi) {
        ray.classList.remove("surukle");
        var orta = ray.scrollLeft + ray.clientWidth / 2, en = 0, az = Infinity;
        kartlar.forEach(function (k, n) { var d = Math.abs(k.offsetLeft + k.offsetWidth / 2 - orta); if (d < az) { az = d; en = n; } });
        git(en);
        setTimeout(function () { surukledi = false; }, 0);
      }
    });
    ray.addEventListener("dragstart", function (e) { e.preventDefault(); });
    var ilk = parseInt(akis.getAttribute("data-secili"), 10) || 0;
    ilk = Math.min(ilk, kartlar.length - 1);
    ray.scrollLeft = merkez(kartlar[ilk]);
    ciz();
    window.addEventListener("load", function () { ray.scrollLeft = merkez(kartlar[secili]); ciz(); });
  });

  if (azHareket || !("IntersectionObserver" in window)) return;
  var izle = new IntersectionObserver(function (girdiler) {
    girdiler.forEach(function (g) {
      if (!g.isIntersecting) return;
      g.target.classList.add("belir");
      g.target.classList.remove("bekle");
      izle.unobserve(g.target);
    });
  }, { rootMargin: "0px 0px -8% 0px" });
  // Hareketli zeminler ekrandan çıkınca durur.
  var uyut = new IntersectionObserver(function (girdiler) {
    girdiler.forEach(function (g) { g.target.classList.toggle("uyu", !g.isIntersecting); });
  });
  document.querySelectorAll(".cizgiler, .kadife").forEach(function (el) { uyut.observe(el); });
  // Yalnızca ekranın altında kalanlar gizlenir; ilk görünen kısım hiç kıpırdamaz.
  var alt = window.innerHeight;
  document.querySelectorAll("[data-r]").forEach(function (el) {
    if (el.getBoundingClientRect().top > alt) { el.classList.add("bekle"); izle.observe(el); }
  });
})();
