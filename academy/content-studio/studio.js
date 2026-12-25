// Content Studio: ışığı gezdirilen açılış, beş dizi, içerik penceresi, paylaşım sayfaları, takvim ve önce/sonra sürgüsü. Kütüphane yok.
(function () {
  var az = matchMedia("(prefers-reduced-motion: reduce)").matches;
  var $ = function (s, k) { return (k || document).querySelector(s); };
  var $$ = function (s, k) { return Array.prototype.slice.call((k || document).querySelectorAll(s)); };

  /* Açılış. Aynı sahne dört ayrı ışıkla çizildi; ışıkların ağırlığı değişince ışık gerçekten yer değiştirir. */
  function isik(kok) {
    var tuval = $("canvas", kok), resim = $("img", kok);
    if (az || !tuval) return;
    var gl = tuval.getContext("webgl", { alpha: false, antialias: false, powerPreference: "low-power" });
    if (!gl) return;
    var dikMi = matchMedia("(max-aspect-ratio:4/5)"), dik = dikMi.matches;
    var vs = "attribute vec2 p;varying vec2 u;uniform vec4 k;void main(){u=(p*.5+.5)*k.xy+k.zw;gl_Position=vec4(p,0.,1.);}";
    var fs = "precision mediump float;varying vec2 u;uniform sampler2D a,b,c,d;uniform vec4 w;vec3 L(sampler2D s){vec3 x=texture2D(s,u).rgb;return x*x;}" +
      "void main(){vec3 r=L(a)*w.x+L(b)*w.y+L(c)*w.z+L(d)*w.w;r=r/(1.+.32*r);gl_FragColor=vec4(sqrt(r),1.);}";
    function golge(t, s) { var g = gl.createShader(t); gl.shaderSource(g, s); gl.compileShader(g); return g; }
    var pr = gl.createProgram();
    gl.attachShader(pr, golge(gl.VERTEX_SHADER, vs)); gl.attachShader(pr, golge(gl.FRAGMENT_SHADER, fs)); gl.linkProgram(pr);
    if (!gl.getProgramParameter(pr, gl.LINK_STATUS)) return;
    gl.useProgram(pr);
    gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer());
    gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW);
    var yer = gl.getAttribLocation(pr, "p"); gl.enableVertexAttribArray(yer); gl.vertexAttribPointer(yer, 2, gl.FLOAT, false, 0, 0);
    var uK = gl.getUniformLocation(pr, "k"), uW = gl.getUniformLocation(pr, "w");
    gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL, true);
    var adlar = ["sol", "orta", "sag", "arka"], kalan = 4, gen = 1, yuk = 1;
    adlar.forEach(function (ad, n) {
      gl.uniform1i(gl.getUniformLocation(pr, "abcd"[n]), n);
      var im = new Image();
      im.decoding = "async";
      im.onload = function () {
        gl.activeTexture(gl.TEXTURE0 + n); gl.bindTexture(gl.TEXTURE_2D, gl.createTexture());
        gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE);
        gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER, gl.LINEAR);
        gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGB, gl.RGB, gl.UNSIGNED_BYTE, im);
        gen = im.naturalWidth; yuk = im.naturalHeight;
        if (!--kalan) basla();
      };
      im.src = "/img/cs/isik-" + ad + (dik ? "-dik" : "") + ".webp";
    });
    var x = -.95, hedef = -.35, guc = 0, tutan = false, gorunur = true, son = 0, bitti = false, ilk = 0;
    function boyut() {
      var g = tuval.clientWidth, y = tuval.clientHeight, d = Math.min(devicePixelRatio || 1, dik ? 2 : 1.5);
      var tg = Math.round(g * d), ty = Math.round(y * d);
      if (tuval.width !== tg || tuval.height !== ty) { tuval.width = tg; tuval.height = ty; gl.viewport(0, 0, tg, ty); }
      // CSS'teki object-fit: cover ve object-position ile aynı kırpma
      var o = (g / y) / (gen / yuk), kx = Math.min(1, o), ky = Math.min(1, 1 / o), px = dik ? .5 : .6, py = dik ? 0 : .3;
      gl.uniform4f(uK, kx, ky, (1 - kx) * px, (1 - ky) * (1 - py));
    }
    function can(m) { var q = (x - m) / .62; return Math.exp(-q * q); }
    function ciz(t) {
      if (bitti || !gorunur || document.hidden) { son = 0; return; }
      requestAnimationFrame(ciz);
      if (t - son < 24) return; // saniyede en çok ~40 kare; ışık yavaş, pil önemli
      var dt = son ? Math.min(80, t - son) / 1000 : .03; son = t; if (!ilk) ilk = t;
      if (!tutan) hedef = Math.sin((t - ilk) / 5200 - .5) * .85;
      x += (hedef - x) * (1 - Math.exp(-dt * (tutan ? 5 : 1.4)));
      guc += (1 - guc) * (1 - Math.exp(-dt * 1.1));
      boyut();
      gl.uniform4f(uW, can(-.95) * 1.5 * guc, (.42 + can(0) * 1.1) * guc, can(.95) * 1.5 * guc, .85 * guc);
      gl.drawArrays(gl.TRIANGLES, 0, 3);
    }
    function basla() {
      kok.classList.add("canli"); requestAnimationFrame(ciz);
      new IntersectionObserver(function (g) { var v = g[0].isIntersecting; if (v && !gorunur) { gorunur = true; requestAnimationFrame(ciz); } gorunur = v; }).observe(kok);
      document.addEventListener("visibilitychange", function () { if (!document.hidden && gorunur) requestAnimationFrame(ciz); });
      kok.addEventListener("pointermove", function (o) {
        var r = kok.getBoundingClientRect(); hedef = ((o.clientX - r.left) / r.width) * 2.3 - 1.15; tutan = true; kok.classList.add("dokunuldu");
      }, { passive: true });
      var birak = null;
      ["pointerleave", "pointerup", "pointercancel"].forEach(function (a) {
        kok.addEventListener(a, function () { clearTimeout(birak); birak = setTimeout(function () { tutan = false; ilk = 0; }, 2500); }, { passive: true });
      });
    }
    tuval.addEventListener("webglcontextlost", function (o) { o.preventDefault(); bitti = true; kok.classList.remove("canli"); });
    // Telefon çevrilince sahnenin diğer kadrajına geçmek yerine durgun görsel gösterilir.
    dikMi.addEventListener("change", function () { bitti = true; kok.classList.remove("canli"); });
  }
  var acilis = $("[data-isik]");
  if (acilis) { if (document.readyState === "complete") isik(acilis); else addEventListener("load", function () { isik(acilis); }); }

  /* Beş dizi: fareyle üzerine gelince, klavyeyle odaklanınca ya da ilk dokunuşta açılır; açık olana dokununca sayfasına gider. */
  var ogeler = $$(".cs-dizi-oge"), genisMi = matchMedia("(min-width: 821px)");
  function ac(o) { ogeler.forEach(function (d) { d.classList.toggle("acik", d === o); }); }
  ogeler.forEach(function (o) {
    var isaret = "";
    o.addEventListener("pointerenter", function (e) { if (e.pointerType === "mouse") ac(o); });
    o.addEventListener("pointerdown", function (e) { isaret = e.pointerType; });
    o.addEventListener("focusin", function () { if ($("a", o).matches(":focus-visible")) ac(o); });
    o.addEventListener("click", function (e) { if (genisMi.matches && isaret && isaret !== "mouse" && !o.classList.contains("acik")) { e.preventDefault(); ac(o); } isaret = ""; });
  });

  /* Paylaşım sayfaları: parmak, ok düğmesi ve ok tuşları */
  function gezgin(kok, bildir) {
    var serit = $(".cs-serit", kok), geri = $(".geri", kok), ileri = $(".ileri", kok), bekle = 0;
    function say() { return serit.children.length; }
    function adim() { var c = serit.children; return c.length > 1 ? c[1].offsetLeft - c[0].offsetLeft : serit.clientWidth; }
    function sira() { return Math.round(serit.scrollLeft / Math.max(1, adim())); }
    function git(n) { serit.scrollTo({ left: n * adim(), behavior: az ? "auto" : "smooth" }); }
    function guncelle() {
      var s = sira(), son = serit.scrollLeft + serit.clientWidth >= serit.scrollWidth - 4;
      geri.disabled = s <= 0; ileri.disabled = son;
      if (bildir) bildir(s + 1, say());
    }
    geri.addEventListener("click", function () { git(sira() - 1); });
    ileri.addEventListener("click", function () { git(sira() + 1); });
    serit.addEventListener("scroll", function () { clearTimeout(bekle); bekle = setTimeout(guncelle, 70); }, { passive: true });
    kok.addEventListener("keydown", function (e) {
      if (e.key === "ArrowRight") { e.preventDefault(); git(sira() + 1); } else if (e.key === "ArrowLeft") { e.preventDefault(); git(sira() - 1); }
    });
    addEventListener("resize", guncelle);
    guncelle();
    return { basa: function () { serit.scrollTo({ left: 0, behavior: "instant" }); guncelle(); }, git: git, sira: sira };
  }

  /* İçerik penceresi */
  var p = $(".cs-pencere");
  $$("[data-gezgin]").forEach(function (g) { if (!p || !p.contains(g)) gezgin(g); });
  if (p && p.showModal) {
    var sira = $(".cs-sira", p), pg = gezgin($("[data-gezgin]", p), function (n, t) { sira.textContent = n + " / " + t; }), kaynak = null;
    $$("[data-ac]").forEach(function (a) {
      a.addEventListener("click", function (e) {
        if (e.metaKey || e.ctrlKey || e.shiftKey || e.button) return;
        var s = a.parentNode.querySelector("template"), d = s.dataset;
        e.preventDefault(); kaynak = a;
        var serit = $(".cs-serit", p); serit.textContent = ""; serit.appendChild(s.content.cloneNode(true));
        $$("img", serit).forEach(function (i) { i.loading = "eager"; });
        $("#cs-pencere-ad").textContent = $(".cs-kapak-ad", a).textContent;
        $("[data-ozet]", p).textContent = d.ozet; $("[data-kategori]", p).textContent = d.kategori; $("[data-durum]", p).textContent = d.durum; $("[data-tarih]", p).textContent = d.tarih;
        $("[data-oku]", p).href = a.getAttribute("href");
        var ig = $("[data-insta]", p);
        if (d.ig) { ig.href = d.ig; ig.textContent = "Gönderiyi Instagram'da açın"; } else { ig.href = $("[data-ig]").href; ig.textContent = "Instagram profilimiz"; }
        $("[data-demo-not]", p).hidden = d.demo !== "1";
        p.showModal(); document.documentElement.style.overflow = "hidden"; pg.basa(); p.scrollTop = 0; serit.focus({ preventScroll: true });
      });
    });
    $(".cs-kapat", p).addEventListener("click", function () { p.close(); });
    p.addEventListener("click", function (e) { if (e.target === p) p.close(); });
    p.addEventListener("close", function () { document.documentElement.style.overflow = ""; if (kaynak) kaynak.focus({ preventScroll: true }); });
  }

  /* Kategori süzgeci ve arama. Seçim adreste durur; bağlantı paylaşılınca aynı liste açılır. */
  var suz = $(".cs-suz");
  if (suz) {
    var kartlar = $$(".cs-akis .cs-kart"), katlar = $$("[data-kat]", suz), kutu = $("input", suz), bos = $(".cs-bos"), sonuc = $("[data-sonuc]"), secili = "";
    var sade = function (s) { return s.toLocaleLowerCase("tr").normalize("NFD").replace(/[\u0300-\u036f]/g, "").replace(/ı/g, "i"); };
    kartlar.forEach(function (k) { k._ara = sade(k.getAttribute("data-ara")); });
    var uygula = function (ilk) {
      var s = sade(kutu.value).split(/\s+/).filter(Boolean), n = 0;
      kartlar.forEach(function (k) {
        var var_ = (!secili || k.getAttribute("data-kat") === secili) && s.every(function (w) { return k._ara.indexOf(w) > -1; });
        k.hidden = !var_; if (var_) n++;
      });
      katlar.forEach(function (b) { b.setAttribute("aria-pressed", b.getAttribute("data-kat") === secili ? "true" : "false"); });
      bos.hidden = n > 0;
      if (ilk) return;
      sonuc.textContent = n ? n + " yazı gösteriliyor" : "Yazı bulunamadı";
      var u = new URL(location.href);
      if (secili) u.searchParams.set("kategori", secili); else u.searchParams.delete("kategori");
      if (kutu.value.trim()) u.searchParams.set("ara", kutu.value.trim()); else u.searchParams.delete("ara");
      history.replaceState(null, "", u);
    };
    katlar.forEach(function (b) { b.addEventListener("click", function () { secili = b.getAttribute("data-kat"); uygula(); }); });
    kutu.addEventListener("input", function () { uygula(); });
    $("button", bos).addEventListener("click", function () { secili = ""; kutu.value = ""; uygula(); kutu.focus(); });
    var ilkAdres = new URLSearchParams(location.search), ik = ilkAdres.get("kategori") || "";
    if (katlar.some(function (b) { return b.getAttribute("data-kat") === ik; })) secili = ik;
    kutu.value = ilkAdres.get("ara") || "";
    suz.hidden = false; uygula(true);
  }

  /* Yazıyı paylaşma: cihazın kendi paylaşım penceresi, yoksa bağlantıyı kopyalar */
  var py = $("[data-paylas]");
  if (py && (navigator.share || navigator.clipboard)) {
    py.hidden = false;
    if (!navigator.share) py.textContent = "Bağlantıyı kopyalayın";
    py.addEventListener("click", function () {
      var u = $("link[rel=canonical]").href;
      if (navigator.share) { navigator.share({ title: document.title, url: u }).catch(function (h) { if (h.name !== "AbortError") py.textContent = "Paylaşım açılamadı"; }); return; }
      navigator.clipboard.writeText(u).then(function () { py.textContent = "Bağlantı kopyalandı"; }, function () { py.textContent = u; });
    });
  }

  /* Takvim: bu haftanın günleri Türkiye saatine göre; seçilen günün sütunu ve paneli birlikte değişir. */
  var tk = $(".cs-takvim");
  if (tk) {
    var tr = new Date(new Date().toLocaleString("en-US", { timeZone: "Europe/Istanbul" })), bugun = (tr.getDay() + 6) % 7;
    var pzt = new Date(tr.getFullYear(), tr.getMonth(), tr.getDate() - bugun), AY = "Ocak Şubat Mart Nisan Mayıs Haziran Temmuz Ağustos Eylül Ekim Kasım Aralık".split(" ");
    var gun = function (n) { return new Date(pzt.getFullYear(), pzt.getMonth(), pzt.getDate() + n); };
    $$("[data-tarih]", tk).forEach(function (b) { b.textContent = gun(+b.getAttribute("data-tarih")).getDate(); });
    var a = gun(0), z = gun(6);
    $("[data-hafta]", tk).textContent = a.getDate() + (a.getMonth() === z.getMonth() ? "" : " " + AY[a.getMonth()]) + " ile " + z.getDate() + " " + AY[z.getMonth()] + " arası";
    var dugmeler = $$("button[data-gun]", tk);
    var sec = function (n) {
      $$("[data-gun]", tk).forEach(function (h) { h.classList.toggle("sec", +h.getAttribute("data-gun") === n); });
      dugmeler.forEach(function (d, k) { d.setAttribute("aria-pressed", k === n ? "true" : "false"); });
      $$("[data-panel]", tk).forEach(function (g) { g.classList.toggle("acik", +g.getAttribute("data-panel") === n); });
    };
    $("[data-gunler]", tk).classList.add("hazir");
    dugmeler[bugun].parentNode.classList.add("bugun");
    dugmeler[bugun].insertAdjacentHTML("beforeend", '<span class="gizli">(bugün)</span>');
    $(".cs-cizelge", tk).addEventListener("click", function (e) { var h = e.target.closest("[data-gun]"); if (h) sec(+h.getAttribute("data-gun")); });
    sec(bugun);
  }

  /* Önce / sonra: gerçek bir aralık girdisi; parmak, fare ve ok tuşlarıyla çalışır. */
  $$("[data-karsi]").forEach(function (k) {
    var g = $("input", k);
    function yaz() { k.style.setProperty("--b", g.value + "%"); g.setAttribute("aria-valuetext", "Eski hali yüzde " + g.value + " görünüyor"); }
    g.addEventListener("input", yaz);
    k.addEventListener("pointermove", function (e) { if (e.pointerType === "touch" || e.buttons) { var r = k.getBoundingClientRect(); g.value = Math.round((e.clientX - r.left) / r.width * 100); yaz(); } });
    yaz();
    if (az || !("IntersectionObserver" in window)) return;
    // İlk görünüşte sürgü bir kez kendiliğinden kayar: kaydırılabildiği anlaşılır.
    var i = new IntersectionObserver(function (o) {
      if (!o[0].isIntersecting) return; i.disconnect();
      var t0 = 0, dokundu = false; k.addEventListener("pointerdown", function () { dokundu = true; }, { once: true });
      requestAnimationFrame(function f(t) { if (!t0) t0 = t; var s = (t - t0) / 2200; if (dokundu || s >= 1) { return; } g.value = 50 + Math.sin(s * Math.PI * 2) * 26; yaz(); requestAnimationFrame(f); });
    }, { threshold: .5 });
    i.observe(k);
  });
})();
