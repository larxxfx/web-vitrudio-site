// VİTRUDİO 2.0 sayfaları: proje sahnesi, büyük görsel, arama ve süzgeç, mesaj hazırlayıcı. Kütüphane yok.
(function () {
  var az = matchMedia("(prefers-reduced-motion: reduce)").matches;

  // Project Universe: ekranın ortasındaki projenin kapağı sahneye gelir.
  var sahne = document.querySelector(".ev-sahne");
  if (sahne && "IntersectionObserver" in window) {
    var gorseller = [].slice.call(sahne.querySelectorAll(".ev-kare")), simdi = 0;
    var bloklar = [].slice.call(document.querySelectorAll(".ev-blok[data-sira]"));
    function yukle(n) {
      return gorseller[n] ? [].slice.call(gorseller[n].querySelectorAll("img")).map(function (x) { x.loading = "eager"; return x.decode ? x.decode() : 0; }) : [];
    }
    function getir(i) {
      if (i === simdi || !gorseller[i]) return;
      var g = gorseller[i], e = gorseller[simdi], geri = i < simdi;
      simdi = i;
      function goster() {
        if (simdi !== i) return;
        gorseller.forEach(function (x) { if (x !== e && x !== g) x.className = "ev-kare"; });
        e.className = "ev-kare alt";
        g.className = "ev-kare ust" + (geri ? " geri" : "");
      }
      var bekle = yukle(i); yukle(i + 1); yukle(i + 2);
      if (bekle.length && window.Promise) Promise.all(bekle).then(goster, goster); else goster();
    }
    var goz = new IntersectionObserver(function (l) {
      l.forEach(function (x) { if (x.isIntersecting) getir(+x.target.getAttribute("data-sira")); });
    }, { rootMargin: "-48% 0px -48% 0px" });
    bloklar.forEach(function (b) { goz.observe(b); });
    // Dizinde bir ada gelince kapağı görünür; sayfa kayınca ortadaki projeye döner.
    if (matchMedia("(hover:hover)").matches) document.querySelectorAll(".ev-dizin a").forEach(function (a, i) {
      a.addEventListener("pointerenter", function () { getir(i); });
    });
  }

  // Deney grafikleri: ekrana girince dolar; satıra dokununca ayrıntı açılır.
  var grafikler = [].slice.call(document.querySelectorAll(".gr"));
  if (grafikler.length && !az && "IntersectionObserver" in window) {
    document.documentElement.classList.add("js-gr");
    var grGozcu = new IntersectionObserver(function (l) {
      l.forEach(function (x) { if (x.isIntersecting) { x.target.classList.add("gor"); grGozcu.unobserve(x.target); } });
    }, { threshold: 0.25 });
    grafikler.forEach(function (g) { grGozcu.observe(g); });
  }
  document.querySelectorAll(".gr-satir button").forEach(function (b) {
    b.addEventListener("click", function () {
      var acik = b.getAttribute("aria-expanded") === "true";
      var p = document.getElementById(b.getAttribute("aria-controls"));
      b.setAttribute("aria-expanded", acik ? "false" : "true");
      if (p) p.hidden = acik;
    });
  });

  // Deney akışı: mesaj türü seçilince yoldaki yazılar değişir.
  document.querySelectorAll("[data-akis]").forEach(function (k) {
    var dugmeler = k.querySelectorAll("[data-yol]");
    dugmeler.forEach(function (b) {
      b.addEventListener("click", function () {
        var yol = b.getAttribute("data-yol");
        dugmeler.forEach(function (x) { x.setAttribute("aria-pressed", x === b ? "true" : "false"); });
        k.querySelectorAll("[data-yol-yazi]").forEach(function (y) { y.hidden = y.getAttribute("data-yol-yazi") !== yol; });
      });
    });
  });

  // Dar ekranda proje kapakları ekrana girince yerine oturur.
  var kapaklar = [].slice.call(document.querySelectorAll(".ev-blok"));
  if (kapaklar.length && !az && "IntersectionObserver" in window && matchMedia("(max-width: 899.98px)").matches) {
    document.documentElement.classList.add("js-gor");
    var gozcu = new IntersectionObserver(function (l) {
      l.forEach(function (x) { if (x.isIntersecting) { x.target.classList.add("gor"); gozcu.unobserve(x.target); } });
    }, { rootMargin: "0px 0px -12% 0px" });
    kapaklar.forEach(function (b) { gozcu.observe(b); });
  }

  // Büyük görsel: ekran görüntüsüne dokununca açılır, oklarla gezilir.
  var acanlar = [].slice.call(document.querySelectorAll("[data-buyuk]"));
  if (acanlar.length && window.HTMLDialogElement) {
    var d = document.createElement("dialog"), sira = 0;
    d.className = "ev-buyuk";
    d.setAttribute("aria-label", "Büyük görsel");
    d.innerHTML = '<img alt=""><div><p aria-live="polite"></p><button class="ok-dugme geri" type="button" aria-label="Önceki görsel"></button><button class="ok-dugme ileri" type="button" aria-label="Sonraki görsel"></button><button class="kapat" type="button">Kapat</button></div>';
    document.body.appendChild(d);
    var im = d.querySelector("img"), yazi = d.querySelector("p");
    function ac(i) {
      sira = (i + acanlar.length) % acanlar.length;
      var k = acanlar[sira].querySelector("img");
      im.src = acanlar[sira].getAttribute("data-buyuk") || k.currentSrc; im.alt = k.alt; yazi.textContent = k.alt;
    }
    if (acanlar.length < 2) d.querySelectorAll(".ok-dugme").forEach(function (b) { b.hidden = true; });
    acanlar.forEach(function (b, i) { b.addEventListener("click", function () { ac(i); d.showModal(); }); });
    d.querySelector(".geri").addEventListener("click", function () { ac(sira - 1); });
    d.querySelector(".ileri").addEventListener("click", function () { ac(sira + 1); });
    d.querySelector(".kapat").addEventListener("click", function () { d.close(); });
    d.addEventListener("click", function (e) { if (e.target === d || e.target === im) d.close(); });
    d.addEventListener("keydown", function (e) {
      if (e.key === "ArrowRight") ac(sira + 1); else if (e.key === "ArrowLeft") ac(sira - 1);
    });
    d.addEventListener("close", function () { acanlar[sira].focus(); });
  }

  // Arama ve süzgeç: [data-suz] içindeki satırlar yazıya ve seçili kategoriye göre süzülür. Adres çubuğuna yazılır, paylaşılabilir.
  document.querySelectorAll("[data-suz]").forEach(function (kok) {
    var ara = kok.querySelector("input[type=search]"), dugmeler = [].slice.call(kok.querySelectorAll("[data-kat]"));
    var satirlar = [].slice.call(kok.querySelectorAll("[data-ara]")), sayac = kok.querySelector("[data-sayac]"), bos = kok.querySelector("[data-bos]");
    var kat = "";
    function sade(s) { return s.toLocaleLowerCase("tr").replace(/[çğıöşüâîû]/g, function (c) { return { "ç": "c", "ğ": "g", "ı": "i", "ö": "o", "ş": "s", "ü": "u", "â": "a", "î": "i", "û": "u" }[c]; }); }
    function suz(yaz) {
      var q = sade(ara ? ara.value.trim() : ""), n = 0;
      satirlar.forEach(function (s) {
        var uyar = (!kat || (" " + s.getAttribute("data-kategori") + " ").indexOf(" " + kat + " ") > -1) && q.split(/\s+/).every(function (p) { return sade(s.getAttribute("data-ara")).indexOf(p) > -1; });
        s.hidden = !uyar; if (uyar) n++;
      });
      kok.querySelectorAll("[data-grup]").forEach(function (g) { g.hidden = !g.querySelector("[data-ara]:not([hidden])"); });
      dugmeler.forEach(function (b) { b.setAttribute("aria-pressed", b.getAttribute("data-kat") === kat ? "true" : "false"); });
      if (sayac) sayac.textContent = (q || kat) ? n + " sonuç" : "";
      if (bos) bos.hidden = n > 0;
      kok.classList.toggle("ariyor", !!(q || kat)); // Academy ana sayfası sonuç listesini yalnızca ararken gösterir
      if (yaz) {
        var u = new URL(location.href);
        q ? u.searchParams.set("ara", ara.value.trim()) : u.searchParams.delete("ara");
        kat ? u.searchParams.set("kategori", kat) : u.searchParams.delete("kategori");
        history.replaceState(null, "", u);
      }
    }
    var p = new URLSearchParams(location.search);
    if (ara && p.get("ara")) ara.value = p.get("ara");
    if (dugmeler.some(function (b) { return b.getAttribute("data-kat") === p.get("kategori"); })) kat = p.get("kategori");
    if (ara) ara.addEventListener("input", function () { suz(true); });
    dugmeler.forEach(function (b) { b.addEventListener("click", function () { kat = b.getAttribute("data-kat"); suz(true); }); });
    var temiz = kok.querySelector("[data-temizle]");
    if (temiz) temiz.addEventListener("click", function () { if (ara) { ara.value = ""; ara.focus(); } kat = ""; suz(true); });
    suz(false);
  });

  // Örnek metni kopyala
  if (navigator.clipboard) document.querySelectorAll("[data-kopya]").forEach(function (b) {
    b.hidden = false; b.setAttribute("aria-live", "polite");
    b.addEventListener("click", function () {
      navigator.clipboard.writeText(b.parentNode.querySelector("code").textContent).then(function () {
        b.textContent = "Kopyalandı"; setTimeout(function () { b.textContent = "Kopyala"; }, 1800);
      });
    });
  });

  // Contact: yazılanlardan mesaj hazırlar. Hiçbir şey kaydedilmez ve gönderilmez; mesaj ziyaretçinin kendi uygulamasında açılır.
  var yazici = document.querySelector(".ev-yazici");
  if (yazici) {
    var ad = yazici.querySelector("[name=ad]"), not = yazici.querySelector("[name=not]");
    var wa = yazici.querySelector("[data-ac=whatsapp]"), ep = yazici.querySelector("[data-ac=eposta]");
    function mesaj() {
      var t = yazici.querySelector("[name=tur]:checked"), s = ["Merhaba, " + (t ? t.value : "bir proje") + " hakkında görüşmek istiyorum."];
      if (ad.value.trim()) s.push("Ad ya da işletme: " + ad.value.trim());
      if (not.value.trim()) s.push(not.value.trim());
      return s.join("\n\n");
    }
    function yenile() {
      var S = window.SITE || {}, m = encodeURIComponent(mesaj());
      if (S.whatsapp) wa.href = "https://wa.me/" + S.whatsapp + "?text=" + m;
      if (S.eposta) ep.href = "mailto:" + S.eposta + "?subject=" + encodeURIComponent("Proje başvurusu" + (ad.value.trim() ? ": " + ad.value.trim() : "")) + "&body=" + m;
    }
    yazici.addEventListener("input", yenile);
    window.addEventListener("load", yenile);
  }
})();
