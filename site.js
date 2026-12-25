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
    window.matchMedia("(min-width: 1020px)").addEventListener("change", function (m) { if (m.matches) ayarla(false); });
  }


  // Üst pencere: kaydırınca koyulaşır; geniş ekranda menüde imlecin altındaki bağlantıya kayan bir vurgu gider.
  var bar = document.querySelector(".bar");
  if (bar) {
    var kaydi = function () { bar.classList.toggle("kaydi", window.scrollY > 8); };
    kaydi(); window.addEventListener("scroll", kaydi, { passive: true });
  }
  if (menu && window.matchMedia("(hover: hover) and (min-width: 1020px)").matches) {
    var iz = document.createElement("span"); iz.className = "links-iz"; iz.setAttribute("aria-hidden", "true"); menu.prepend(iz);
    var simdikiBag = menu.querySelector("a[aria-current]");
    var gotur = function (a) {
      if (!a || a.offsetParent === null) { iz.classList.remove("gor"); return; }
      iz.style.width = a.offsetWidth + "px"; iz.style.transform = "translateX(" + a.offsetLeft + "px)"; iz.classList.add("gor");
    };
    menu.querySelectorAll("a").forEach(function (a) {
      a.addEventListener("pointerenter", function () { gotur(a); });
      a.addEventListener("focus", function () { gotur(a); });
    });
    menu.addEventListener("pointerleave", function () { gotur(simdikiBag); });
    var ilk = function () { iz.style.transition = "none"; gotur(simdikiBag); void iz.offsetWidth; iz.style.transition = ""; };
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(ilk); else ilk();
    window.addEventListener("resize", ilk);
  }

  var azHareket = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  // Açılıştaki üç boyutlu vitrin. Bilgisayarın kapağı sayfa kaydırıldıkça açılır; iş değişince ekran ışıkla
  // süpürülür, telefon bir tur döner. Parmakla, fareyle, düğmelerle ya da ok tuşlarıyla değişir.
  // Kendiliğinden ilerler; ziyaretçi dokunduğu ya da tuşa bastığı anda bu tamamen durur.
  // Az hareket isteyenlerde, veri tasarrufunda ya da WebGL yoksa aynı sahnenin durgun resimleri görünür.
  var kutu = document.querySelector(".vitrin3b");
  if (kutu) {
    var dugmeler = Array.prototype.slice.call(document.querySelectorAll(".vitrin-kontrol .noktalar button"));
    var adYazi = document.querySelector(".slayt-ad");
    var isler = dugmeler.map(function (b) {
      var g = b.getAttribute("data-gorsel");
      return { ad: b.getAttribute("data-ad"), tur: b.getAttribute("data-tur"), tarif: b.getAttribute("data-tarif"),
        pc: "/img/v3/" + g + "-pc.webp", tel: "/img/v3/" + g + "-tel.webp", yedek: "/img/v3/yedek-" + g + ".webp" };
    });
    var simdiki = 0, motor = null, yedekte = false, zamanlayici = null, gorunur = false, otomatik = !azHareket && isler.length > 1;
    function isaretle(i) {
      simdiki = i;
      dugmeler.forEach(function (b, n) { b.setAttribute("aria-pressed", n === i ? "true" : "false"); });
      if (!adYazi) return;
      adYazi.textContent = isler[i].tur;
      var gizli = document.createElement("span");
      gizli.className = "gizli";
      gizli.textContent = " " + isler[i].ad + ": " + isler[i].tarif;
      adYazi.appendChild(gizli);
    }
    function yedekGoster(i) {
      var eski = kutu.querySelectorAll("img.yedek"), im = new Image(1600, 800);
      im.className = "yedek";
      im.alt = "";
      im.onload = function () { eski.forEach(function (e) { e.remove(); }); im.classList.add("tamam"); };
      im.src = isler[i].yedek;
      kutu.appendChild(im);
    }
    function gitIs(i, yon) {
      var n = isler.length;
      if (!yon) yon = i > simdiki ? 1 : -1;
      i = (i + n) % n;
      if (i === simdiki) return;
      isaretle(i);
      if (motor) motor.git(i, yon);
      else if (yedekte) yedekGoster(i);
    }
    function dur() {
      otomatik = false;
      if (adYazi) adYazi.setAttribute("aria-live", "polite");
      if (zamanlayici) { clearInterval(zamanlayici); zamanlayici = null; }
    }
    dugmeler.forEach(function (b, i) { b.addEventListener("click", function () { dur(); gitIs(i); }); });
    document.querySelectorAll(".vitrin-kontrol .ok-dugme").forEach(function (b) {
      var y = b.classList.contains("ileri") ? 1 : -1;
      b.addEventListener("click", function () { dur(); gitIs(simdiki + y, y); });
    });
    kutu.addEventListener("keydown", function (e) {
      var y = { ArrowRight: 1, ArrowLeft: -1 }[e.key];
      if (!y) return;
      e.preventDefault(); dur(); gitIs(simdiki + y, y);
    });
    kutu.addEventListener("focusin", dur);
    if (isler.length < 2) document.querySelector(".vitrin-kontrol").hidden = true;

    // Parmakla ya da fareyle tutup çevirme. Dikey kaydırma tarayıcıda kalır (touch-action: pan-y).
    var tut = null;
    kutu.addEventListener("pointerdown", function (e) {
      if (e.pointerType === "mouse" && e.button !== 0) return;
      if (!e.isPrimary) { tut = null; if (motor) motor.cevir(0); return; } // iki parmakla yakınlaştırma
      dur(); tut = { x: e.clientX, id: e.pointerId };
      if (e.pointerType === "mouse") { kutu.setPointerCapture(e.pointerId); kutu.classList.add("tutuldu"); }
    });
    kutu.addEventListener("pointermove", function (e) {
      if (tut && e.pointerId === tut.id) {
        var dx = e.clientX - tut.x;
        if (motor) motor.cevir(Math.max(-.55, Math.min(.55, dx / kutu.clientWidth * 1.7)));
      } else if (motor && e.pointerType === "mouse") {
        var r = kutu.getBoundingClientRect();
        motor.bak((e.clientX - r.left) / r.width * 2 - 1, (e.clientY - r.top) / r.height * 2 - 1);
      }
    });
    function birak(e) {
      if (!tut || e.pointerId !== tut.id) return;
      var dx = e.clientX - tut.x; tut = null;
      kutu.classList.remove("tutuldu");
      if (motor) motor.cevir(0);
      if (e.type === "pointerup" && Math.abs(dx) > Math.min(70, kutu.clientWidth * .12)) gitIs(simdiki + (dx < 0 ? 1 : -1), dx < 0 ? 1 : -1);
    }
    kutu.addEventListener("pointerup", birak);
    kutu.addEventListener("pointercancel", birak);
    kutu.addEventListener("pointerleave", function () { if (motor && !tut) motor.bak(0, 0); });

    // Kapak, vitrin ekrana girdikçe açılır; bir kez tam açılınca açık kalır.
    var enAcik = 0, kareK = 0;
    function kapakOlc() {
      kareK = 0;
      if (!motor || enAcik >= 1) return;
      var r = kutu.getBoundingClientRect(), p = (window.innerHeight - r.top) / Math.max(1, r.height);
      p = Math.max(0, Math.min(1, (p - .22) / .62));
      if (p > enAcik) { enAcik = p; motor.kapak(p); }
    }
    window.addEventListener("scroll", function () { if (!kareK) kareK = requestAnimationFrame(kapakOlc); }, { passive: true });
    window.addEventListener("resize", kapakOlc);

    function yedegeGec() {
      if (yedekte) return;
      yedekte = true; motor = null;
      var c = kutu.querySelector("canvas"); if (c) c.remove();
      yedekGoster(simdiki);
    }
    function basla() {
      import("/vitrin3b.js?v=22").then(function (m) {
        var kurulan = m.kur({
          kutu: kutu, isler: isler, logo: "/img/v3/logo-altin.webp",
          hazir: function (api) {
            if (yedekte) return;
            motor = api; kutu.classList.add("hazir");
            if (simdiki) api.git(simdiki, 1);
            api.gorun(gorunur); kapakOlc();
            setTimeout(api.gerisi, 600);
          }
        });
        if (!kurulan) { yedegeGec(); return; }
        kurulan.kayip = yedegeGec;
      }).catch(yedegeGec);
    }
    isaretle(0);
    var tasarruf = navigator.connection && navigator.connection.saveData;
    if (azHareket || tasarruf || !("IntersectionObserver" in window) || !window.ResizeObserver) yedegeGec();
    else {
      new IntersectionObserver(function (g) { gorunur = g[g.length - 1].isIntersecting; if (motor) motor.gorun(gorunur); }, { rootMargin: "80px" }).observe(kutu);
      // Sayfanın kendisi çizildikten sonra yüklenir; ilk açılışı yavaşlatmaz.
      if (document.readyState === "complete") basla(); else window.addEventListener("load", function () { setTimeout(basla, 60); });
    }
    if (otomatik) {
      // Kendiliğinden ilerlerken ekran okuyucu her işi yeniden okumaz.
      if (adYazi) adYazi.setAttribute("aria-live", "off");
      zamanlayici = setInterval(function () {
        if (document.hidden || !otomatik || !gorunur || !motor || enAcik < 1 || kutu.matches(":hover")) return;
        gitIs(simdiki + 1, 1);
      }, 5200);
    }
  }

  // Örnek işler: seçilen iş büyük görünür. Kadife perdenin kapanıp açılması stil.css'tedir.
  var isSahne = document.querySelector(".is-sahne");
  if (isSahne) {
    var sekmeler = Array.prototype.slice.call(isSahne.querySelectorAll('[role="tab"]'));
    var paneller = sekmeler.map(function (t) { return document.getElementById(t.getAttribute("aria-controls")); });
    var oturma = null;
    function isSec(i, odak) {
      sekmeler.forEach(function (t, n) {
        var acik = n === i;
        t.setAttribute("aria-selected", acik ? "true" : "false");
        t.tabIndex = acik ? 0 : -1;
        if (paneller[n]) { paneller[n].classList.toggle("acik", acik); paneller[n].setAttribute("aria-hidden", acik ? "false" : "true"); }
      });
      if (odak) sekmeler[i].focus();
      isSahne.classList.remove("oturdu");
      clearTimeout(oturma);
      oturma = setTimeout(function () { isSahne.classList.add("oturdu"); }, 1900);
    }
    // Komşu işlerin görselleri önceden iner; perde açılınca arkası boş kalmaz.
    function isYukle() { isSahne.querySelectorAll("img").forEach(function (im) { im.loading = "eager"; }); }
    sekmeler.forEach(function (t, i) {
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
    if (azHareket || !("IntersectionObserver" in window)) { isSahne.classList.add("goruldu"); isYukle(); }
    else {
      var on = new IntersectionObserver(function (g) { if (g[0].isIntersecting) { isYukle(); on.disconnect(); } }, { rootMargin: "600px" });
      on.observe(isSahne);
      var perde = new IntersectionObserver(function (g) { if (g[0].isIntersecting) { isSahne.classList.add("goruldu"); perde.disconnect(); } }, { threshold: .3 });
      perde.observe(isSahne);
    }
    // Fareyle bakınca ekran hafifçe ziyaretçiye döner.
    if (!azHareket && window.matchMedia("(hover:hover) and (pointer:fine)").matches) {
      var kareI = 0, son = null;
      isSahne.addEventListener("pointermove", function (e) {
        son = e;
        if (!kareI) kareI = requestAnimationFrame(function () {
          kareI = 0;
          var r = isSahne.getBoundingClientRect();
          isSahne.style.setProperty("--bx", (((son.clientX - r.left) / r.width - .5) * 2).toFixed(3));
          isSahne.style.setProperty("--by", (((son.clientY - r.top) / r.height - .5) * 2).toFixed(3));
        });
      });
      isSahne.addEventListener("pointerleave", function () { isSahne.style.setProperty("--bx", 0); isSahne.style.setProperty("--by", 0); });
    }
  }

  // Web sitesi paketleri: geniş ekranda üçü yan yana durur (stil.css); dar ekranda yana kaydırılır, ortadaki kart seçilidir.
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
    var genis = window.matchMedia("(min-width: 900px)");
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
      ray.tabIndex = genis.matches ? -1 : 0;
      if (genis.matches) {
        kartlar.forEach(function (k) { k.style.transform = k.style.opacity = k.style.zIndex = ""; k.classList.remove("secili"); k.removeAttribute("aria-current"); });
        secili = -1;
        return;
      }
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
        k.style.opacity = (1 - Math.min(Math.abs(a), 1.6) * .14).toFixed(3);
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
        if (genis.matches || n === secili) return;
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
      if (genis.matches || e.pointerType !== "mouse" || e.button !== 0) return;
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
    function ortala() { if (!genis.matches) ray.scrollLeft = merkez(kartlar[secili < 0 ? ilk : secili]); ciz(); }
    ortala();
    window.addEventListener("load", ortala);
    genis.addEventListener("change", ortala);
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

// Çerezsiz sayaç: sayfanın adresi ve gelinen kanal toplam sayıya eklenir. Kimlik, IP, cihaz bilgisi gönderilmez; "izleme" istemeyen tarayıcıda hiç çalışmaz.
(function () {
  if (navigator.doNotTrack === "1" || navigator.globalPrivacyControl || !navigator.sendBeacon) return;
  var ev = "", utm = new URLSearchParams(location.search).get("utm_source") || "";
  try { ev = document.referrer ? new URL(document.referrer).hostname : ""; } catch (e) {}
  if (ev === location.hostname && !utm) ev = null; // site içi geçiş
  var K = [["google", /google\./], ["instagram", /instagram/], ["youtube", /youtu\.?be/], ["whatsapp", /whatsapp|wa\.me/], ["tiktok", /tiktok/], ["yapayzeka", /chatgpt|openai|perplexity|gemini|claude|copilot/]];
  var nerden = (utm || ev || "").toLowerCase(), k = nerden ? "diger" : "dogrudan";
  if (/gemini/.test(nerden)) k = "yapayzeka"; else K.some(function (x) { if (x[1].test(nerden)) { k = x[0]; return true; } });
  window.addEventListener("load", function () { navigator.sendBeacon("/api/sayac", JSON.stringify({ s: location.pathname, k: k, z: ev === null ? 0 : 1 })); });
})();
