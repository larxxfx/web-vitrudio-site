// Tasarım kataloğu: sayfaları gerçekten çevrilen kitap, içindekiler süzgeci, işaretlenenler listesi.
(function () {
  var kok = document.querySelector("[data-katalog]"); if (!kok) return;
  var WA = "https://wa.me/905010683308?text=", V = "?v=" + kok.getAttribute("data-surum"), H = document.documentElement;
  var az = matchMedia("(prefers-reduced-motion:reduce)"), dar = matchMedia("(max-width:700px)"), tasarruf = navigator.connection && navigator.connection.saveData;
  var $ = function (s, k) { return (k || kok).querySelector(s); };

  // --- işaretlenenler: yalnız bu sekmede durur, hiçbir yere gönderilmez
  var serit = $(".kt-serit"), L = [];
  try { L = JSON.parse(sessionStorage.getItem("katalog") || "[]").filter(function (o) { return o && o.s && o.a; }); } catch (e) { L = []; }
  function boya() {
    document.querySelectorAll("[data-isaret]").forEach(function (b) {
      var v = L.some(function (o) { return o.s === b.getAttribute("data-isaret"); });
      b.setAttribute("aria-pressed", v); b.setAttribute("aria-label", (v ? "Listemde: " : "Listeme ekle: ") + b.getAttribute("data-ad")); b.lastElementChild.textContent = v ? "Listemde" : "Listeme ekle";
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
  document.body.appendChild(serit); addEventListener("resize", boya); boya();

  // --- basılı sayfadaki hareket: açık duran sayfada sitenin kaydı oynar
  function video(kat, slug, oyna) {
    var v = kat.querySelector("video");
    if (!oyna || az.matches || tasarruf) { clearTimeout(kat.bek); if (v) v.pause(); return; }
    var y = "/img/katalog/" + slug + (dar.matches ? "-d" : "") + ".mp4" + V;
    if (!v) {
      v = document.createElement("video"); v.muted = v.loop = v.playsInline = true; v.setAttribute("playsinline", ""); v.setAttribute("aria-hidden", "true"); v.tabIndex = -1;
      v.addEventListener("playing", function () { v.classList.add("oynuyor"); }); kat.appendChild(v);
    }
    if (v.getAttribute("src") !== y) { v.classList.remove("oynuyor"); v.setAttribute("src", y); v.preload = "auto"; }
    // sayfa önce durur, tasarım okunur; hareket sonra başlar
    clearTimeout(kat.bek); kat.bek = setTimeout(function () { if (!v.isConnected) return; var p = v.play(); if (p) p.catch(function () {}); }, 900);
  }
  // sitenin içine: sayfa ekrana doğru yaklaşır
  function gir(e) {
    var a = e.target.closest("[data-gir]"), k = $(".kp-kitap"), s = $(".kp-sayfalar");
    if (!a || e.metaKey || e.ctrlKey || e.shiftKey || e.button || az.matches || !k.animate) return;
    e.preventDefault(); var r = s.getBoundingClientRect(); if (dar.matches) r = { left: r.left + r.width / 2, width: r.width / 2, top: r.top, height: r.height };
    var o = Math.max(innerWidth / r.width, innerHeight / r.height) * 1.03, x = innerWidth / 2 - r.left - r.width / 2, y = innerHeight / 2 - r.top - r.height / 2, R = k.getBoundingClientRect();
    k.style.transformOrigin = (r.left + r.width / 2 - R.left) + "px " + (r.top + r.height / 2 - R.top) + "px"; k.classList.add("yaklas");
    var h = k.animate([{ transform: "none" }, { transform: "translate(" + x + "px," + y + "px) scale(" + o + ")" }], { duration: 560, easing: "cubic-bezier(.6,0,.72,.35)", fill: "forwards" });
    h.onfinish = function () { location.href = a.href; };
    addEventListener("pageshow", function () { h.cancel(); k.classList.remove("yaklas"); }, { once: true });
  }
  kok.addEventListener("click", gir);

  // --- tek tasarım sayfası: kitap o sayfada açık durur
  if (kok.hasAttribute("data-slug")) {
    var tk = $(".kp-s"), ts = kok.getAttribute("data-slug"), oyn = function (v) { video(tk, ts, v); };
    if ("IntersectionObserver" in window) new IntersectionObserver(function (l) { oyn(l[0].isIntersecting); }, { threshold: .2 }).observe(tk); else oyn(true);
    dar.addEventListener("change", function () { oyn(true); }); return;
  }

  // --- kitap
  var O = JSON.parse($("[data-veri]").textContent), kitap = $(".kp-kitap"), yer = $(".kp-sayfalar"), golge = $(".kp-golge"), tuval = $("canvas"), ic0 = $("[data-ic]"), son0 = $("[data-son]");
  var oncekiB = $("[data-yon='-1']"), sonrakiB = $("[data-yon='1']"), say = $("[data-say]"), bolum = $(".kp"), ornek = $("[data-ornek]"), sonuc = $("[data-sonuc]");
  var sec = { sektor: $("[data-sec=sektor]"), tarz: $("[data-sec=tarz]") };
  ic0.remove(); son0.remove();
  var D = [], su = 0, kat = null, mesgul = false, SATIR = 8, uyanlar = O;            // D: kitabın yaprakları (içindekiler, örnekler, son sayfa)
  function uyar(o) { return (!sec.sektor.value || o.k.indexOf(sec.sektor.value) > -1) && (!sec.tarz.value || o.t.indexOf(sec.tarz.value) > -1); }
  function diz() { var u = O.filter(uyar), n = u.length, ic = []; uyanlar = n ? u : O; for (var i = 0; i < (dar.matches ? Math.ceil(uyanlar.length / SATIR) : 1); i++) ic.push({ ic: i + 1 }); D = ic.concat(uyanlar, [{ son: 1 }]); return n; }
  function resim(d) { return "/img/katalog/" + d.s + (dar.matches ? "-d" : "") + ".webp" + V; }
  function katKur(d) {
    var k;
    if (d.s) { k = document.createElement("div"); k.className = "kp-s"; var i = new Image(); i.alt = d.alt; i.decoding = "async"; i.draggable = false; i.src = resim(d); var a = document.createElement("a"); a.href = "/ornek/katalog/" + d.s + "/"; a.setAttribute("data-gir", ""); a.setAttribute("aria-label", d.a + " sitesini gezin"); a.draggable = false; a.appendChild(i); k.appendChild(a); }
    else { k = (d.ic ? ic0 : son0).cloneNode(true); k.hidden = false; if (d.ic) isle(k, d.ic); }
    k.d = d; return k;
  }
  // içindekiler: yalnız uyan örnekler yazar; bilgisayarda iki sütun, telefonda sayfa başına sekiz satır
  function isle(k, no) {
    var L = {}, ol = k.querySelectorAll("ol"); k.querySelectorAll("li").forEach(function (l) { L[l.firstChild.getAttribute("data-git")] = l; l.remove(); });
    var bol = dar.matches ? SATIR : Math.ceil(O.length / 2), P = dar.matches ? uyanlar.slice((no - 1) * SATIR, no * SATIR) : uyanlar;
    P.forEach(function (o, i) { ol[!dar.matches && i >= bol ? 1 : 0].appendChild(L[o.s]); }); ol[1].hidden = !ol[1].firstChild;
  }
  function hazir(k) { var i = k.querySelector("img"); if (!i) return document.fonts && document.fonts.ready || Promise.resolve(); return Promise.race([i.decode ? i.decode().catch(function () {}) : Promise.resolve(), new Promise(function (r) { setTimeout(r, 1500); })]); }

  function yazdir(d, hemen, ilk) {
    var o = !!d.s; bolum.classList.toggle("acik", o && !ilk); ornek.hidden = !o;
    if (o) {
      $("h2", ornek).textContent = d.a; $("[data-is]", ornek).textContent = d.i; $("[data-cumle]", ornek).textContent = d.c;
      $("[data-gir]", ornek).href = "/ornek/katalog/" + d.s + "/"; $("[data-iste]", ornek).href = WA + encodeURIComponent('Merhaba, katalogdaki "' + d.a + '" tasarımını beğendim (vitrudio.com/katalog/' + d.s + "). İşletmem için benzerini konuşmak istiyorum."); $("[data-ayrinti]", ornek).href = "/katalog/" + d.s;
      var b = $("[data-isaret]", ornek); b.setAttribute("data-isaret", d.s); b.setAttribute("data-ad", d.a); boya();
      if (!hemen && !az.matches && ornek.animate) ornek.animate([{ opacity: 0 }, { opacity: 1 }], { duration: 320, easing: "ease-out" });
    }
    var no = o ? (dar.matches ? (uyanlar.indexOf(d) + 1) + " / " + uyanlar.length : "Sayfa " + d.n + " – " + (d.n + 1)) : d.ic ? "İçindekiler" : "Son sayfa";
    say.firstChild.data = no; say.lastElementChild.textContent = o ? ", " + d.i + ": " + d.a : ""; dugme();
    try { if (o && !ilk) sessionStorage.setItem("katalog-sayfa", d.s); else sessionStorage.removeItem("katalog-sayfa"); } catch (e) {}
  }
  function dugme() { oncekiB.disabled = su === 0; sonrakiB.disabled = su === D.length - 1; }
  function yerles(k, n) {
    if (kat && kat !== k) { video(kat, "", false); kat.remove(); }
    kat = k; su = n; k.style.clipPath = ""; k.style.webkitClipPath = ""; k.inert = false; if (!k.parentNode) yer.insertBefore(k, golge);
    if (k.d.s) video(k, k.d.s, true);
    [n - 1, n + 1].forEach(function (i) { if (D[i] && D[i].s) new Image().src = resim(D[i]); });
  }

  // --- dönen yaprak: kâğıt gibi kıvrılır, ışığı ve altına düşen gölgesi hesaplanır
  var gl = null, P = {}, KY = 52, KD = 14, TAMP = null, IDX = 0, CEV = .16, golDoku = null, dizi = new Float32Array((KY + 1) * (KD + 1) * 6);
  function kur() {
    if (gl !== null) return gl; try { gl = tuval.getContext("webgl2", { alpha: true, premultipliedAlpha: true, antialias: true }) || false; } catch (e) { gl = false; }
    if (!gl) return false;
    var der = function (t, s) { var g = gl.createShader(t); gl.shaderSource(g, s); gl.compileShader(g); return g; }, bag = function (v, f) { var p = gl.createProgram(); gl.attachShader(p, der(gl.VERTEX_SHADER, v)); gl.attachShader(p, der(gl.FRAGMENT_SHADER, f)); gl.bindAttribLocation(p, 0, "p"); gl.bindAttribLocation(p, 1, "q"); gl.linkProgram(p); return p; };
    var bas = "#version 300 es\nprecision highp float;\n";
    // p: x (sayfa eni), y (0 üst, 1 alt), z; q: u, v, eğim
    var yerlesim = "uniform float cev,boy;vec4 yer(vec3 p){float D=7.;float s=D/(D-p.z);vec2 a=vec2(p.x*s,(p.y-.5)*boy*s);return vec4(a.x/(1.+2.*cev),-a.y/(boy*.5+2.*cev),0.,1.);}";
    P.y = bag(bas + yerlesim + "in vec3 p;in vec3 q;out vec3 k;out vec2 e;void main(){k=q;gl_Position=yer(p);e=vec2(p.x*.5+.5,p.y);}",
      bas + "in vec3 k;in vec2 e;out vec4 c;uniform sampler2D on,arka,golge;uniform vec4 onR,arkaR;uniform vec3 kagit;uniform float bos;" +
      "void main(){bool f=gl_FrontFacing;vec2 uv=f?vec2(mix(onR.x,onR.z,k.x),mix(onR.y,onR.w,k.y)):vec2(mix(arkaR.x,arkaR.z,k.x),mix(arkaR.y,arkaR.w,k.y));vec3 r=f?texture(on,uv).rgb:(bos>.5?kagit:texture(arka,uv).rgb);" +
      "float a=k.z,d=(f?1.:-1.)*(.55*sin(a)+.8*cos(a))/.8;float i=.42+.58*clamp(d,0.,1.12);i=max(i,(!f&&bos>.5)?.86:.62-.1*abs(sin(a)));float yat=1.-min(1.,abs(sin(a))*1.6);float g=texture(golge,e).a*yat;" +
      "i*=1.-.16*exp(-k.x*16.)*(1.-yat);r*=i;r=mix(r,vec3(.17,.10,.06),g);r+=.05*pow(max(0.,sin(a*2.-.6)),8.)*(f?1.:0.);c=vec4(r,1.);}");
    P.g = bag(bas + yerlesim + "in vec3 p;in vec3 q;out vec3 k;out float h;void main(){k=q;h=p.z;gl_Position=yer(vec3(p.x+p.z*.42,p.y+p.z*.16,0.));}",
      bas + "in vec3 k;in float h;out vec4 c;void main(){float y=.05+h*.16;float s=smoothstep(0.,y,1.-k.x)*smoothstep(0.,y,k.y)*smoothstep(0.,y,1.-k.y);c=vec4(0.,0.,0.,.40*s*(1.-.55*min(1.,h))*smoothstep(0.,.05,h));}");
    TAMP = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, TAMP); gl.bufferData(gl.ARRAY_BUFFER, dizi.byteLength, gl.DYNAMIC_DRAW);
    gl.enableVertexAttribArray(0); gl.vertexAttribPointer(0, 3, gl.FLOAT, false, 24, 0); gl.enableVertexAttribArray(1); gl.vertexAttribPointer(1, 3, gl.FLOAT, false, 24, 12);
    var I = []; for (var x = 0; x < KY; x++) for (var y = 0; y < KD; y++) { var a = x * (KD + 1) + y, b = a + KD + 1; I.push(a, a + 1, b, b, a + 1, b + 1); }
    IDX = I.length; gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ELEMENT_ARRAY_BUFFER, new Uint16Array(I), gl.STATIC_DRAW);
    tuval.addEventListener("webglcontextlost", function () { gl = false; });
    return gl;
  }
  function doku(k) {
    var t = gl.createTexture(); gl.bindTexture(gl.TEXTURE_2D, t); gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL, false);
    [[gl.TEXTURE_MIN_FILTER, gl.LINEAR], [gl.TEXTURE_MAG_FILTER, gl.LINEAR], [gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE], [gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE]].forEach(function (x) { gl.texParameteri(gl.TEXTURE_2D, x[0], x[1]); });
    try { gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, k); } catch (e) { gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, 1, 1, 0, gl.RGBA, gl.UNSIGNED_BYTE, new Uint8Array([240, 234, 224, 255])); } return t;
  }
  // yazılı sayfanın resmini, ekrandaki yerleşimini okuyarak çizer
  function yazidan(k) {
    var R = k.getBoundingClientRect(), o = Math.min(2, devicePixelRatio || 1), c = document.createElement("canvas"); c.width = R.width * o; c.height = R.height * o; var x = c.getContext("2d");
    x.scale(o, o); x.fillStyle = getComputedStyle(k).backgroundColor; x.fillRect(0, 0, R.width, R.height); x.textBaseline = "alphabetic";
    k.querySelectorAll("li,.cizgi").forEach(function (l) { var r = l.getBoundingClientRect(), s = getComputedStyle(l); if (!r.width || !parseFloat(s.borderBottomWidth)) return; x.fillStyle = s.borderBottomColor; x.fillRect(r.left - R.left, r.bottom - R.top - 1, r.width, 1); });
    var w = document.createTreeWalker(k, NodeFilter.SHOW_TEXT), n, a = document.createRange();
    while ((n = w.nextNode())) {
      if (!n.data.trim()) continue; var s = getComputedStyle(n.parentNode); if (s.visibility === "hidden") continue; x.font = s.fontStyle + " " + s.fontWeight + " " + s.fontSize + " " + s.fontFamily; x.fillStyle = s.color;
      var op = n.parentNode.closest(".uzak"); x.globalAlpha = op ? .3 : 1; var m = x.measureText("Hg"), re = /\S+/g, b;
      while ((b = re.exec(n.data))) { a.setStart(n, b.index); a.setEnd(n, b.index + b[0].length); var r = a.getBoundingClientRect(); if (r.width) x.fillText(b[0], r.left - R.left, r.top - R.top + (r.height - m.fontBoundingBoxAscent - m.fontBoundingBoxDescent) / 2 + m.fontBoundingBoxAscent); }
    }
    return c;
  }
  function kaynakOf(k) { var v = k.querySelector("video.oynuyor"), i = k.querySelector("img"); return k.d.s ? (v && v.readyState > 1 ? v : i) : yazidan(k); }
  function boyutla() { var r = yer.getBoundingClientRect(), o = Math.min(dar.matches ? 2 : 1.6, devicePixelRatio || 1); tuval.width = Math.round(r.width * (1 + 2 * CEV) * o); tuval.height = Math.round((r.height + 2 * CEV * r.width) * o); }
  function ciz(t, y) {
    // her satırda yaprak dipten uca biraz geç kalkar: kıvrılma buradan gelir
    var g = 0, u, v, du = 1 / KY, B = .62;
    for (v = 0; v <= KD; v++) {
      var kay = (v / KD - .5) * .07, x = 0, z = 0, T = Math.min(1, Math.max(0, t));
      for (u = 0; u <= KY; u++) {
        var s = u / KY, e = Math.min(1, Math.max(0, T * (1 + B) - B * (1 - s) + kay * Math.sin(Math.PI * T))); e = e * e * (3 - 2 * e); var a = Math.PI * e;
        if (u) { x += Math.cos(a) * du; z += Math.sin(a) * du; }
        g = (u * (KD + 1) + v) * 6; dizi[g] = x; dizi[g + 1] = v / KD; dizi[g + 2] = z; dizi[g + 3] = s; dizi[g + 4] = v / KD; dizi[g + 5] = a;
      }
    }
    gl.bindBuffer(gl.ARRAY_BUFFER, TAMP); gl.bufferSubData(gl.ARRAY_BUFFER, 0, dizi); gl.viewport(0, 0, tuval.width, tuval.height); gl.clearColor(0, 0, 0, 0); gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT);
    var U = function (p, a) { return gl.getUniformLocation(p, a); }, boy = 1.25;
    gl.disable(gl.DEPTH_TEST); gl.enable(gl.BLEND); gl.blendFunc(gl.ONE, gl.ONE); gl.blendEquation(gl.MAX); gl.useProgram(P.g); gl.uniform1f(U(P.g, "cev"), CEV); gl.uniform1f(U(P.g, "boy"), boy); gl.drawElements(gl.TRIANGLES, IDX, gl.UNSIGNED_SHORT, 0);
    gl.blendEquation(gl.FUNC_ADD); gl.disable(gl.BLEND); gl.useProgram(P.y); gl.uniform1f(U(P.y, "cev"), CEV); gl.uniform1f(U(P.y, "boy"), boy);
    [y.on, y.arka || y.on, golDoku].forEach(function (d, i) { gl.activeTexture(gl.TEXTURE0 + i); gl.bindTexture(gl.TEXTURE_2D, d); }); gl.uniform1i(U(P.y, "on"), 0); gl.uniform1i(U(P.y, "arka"), 1); gl.uniform1i(U(P.y, "golge"), 2);
    gl.uniform4fv(U(P.y, "onR"), y.onR); gl.uniform4fv(U(P.y, "arkaR"), y.arkaR); gl.uniform1f(U(P.y, "bos"), y.arka ? 0 : 1); gl.uniform3f(U(P.y, "kagit"), .925, .895, .85);
    gl.frontFace(gl.CCW); gl.drawElements(gl.TRIANGLES, IDX, gl.UNSIGNED_SHORT, 0);
  }
  function dortgen(k, on) { // yaprağın yüzüne sayfanın hangi parçası basılır
    if (!dar.matches) return on ? [.5, 0, 1, 1] : [.5, 0, 0, 1];
    if (!k.d.s) return [.5, 0, 1, 1]; var i = k.querySelector("img"), h = (i.naturalWidth || 546) * 1.25 / (i.naturalHeight || 910); return [0, 0, 1, Math.min(1, h)];
  }
  // n'den m'ye bir yaprak hazırlar; oynat(t) çağrılınca o andaki hâli çizer
  function yaprak(m) {
    var ileri = m > su, yeni = katKur(D[m]); yeni.inert = true; yeni.style.visibility = "hidden"; yer.insertBefore(yeni, golge);
    return hazir(yeni).then(function () {
      if (az.matches || !kur()) return { duz: true, yeni: yeni, m: m };
      if (!golDoku) { if (!golge.complete || !golge.naturalWidth) return { duz: true, yeni: yeni, m: m }; golDoku = doku(golge); }
      boyutla(); var a = ileri ? kat : yeni, b = ileri ? yeni : kat, y = { yeni: yeni, m: m, ileri: ileri, onR: dortgen(a, true), arkaR: dortgen(b, false) };
      y.on = doku(kaynakOf(a)); y.arka = dar.matches ? null : doku(kaynakOf(b));
      y.oynat = function (t) { ciz(t, y); if (!y.kuruldu) { y.kuruldu = true; tuval.classList.add("var"); kirp(a, "sol"); kirp(b, "sag"); yeni.style.visibility = ""; } };
      y.bitir = function (tamam) { gl.deleteTexture(y.on); if (y.arka) gl.deleteTexture(y.arka); if (tamam) yerles(yeni, m); else { yeni.remove(); kirp(kat, ""); } tuval.classList.remove("var"); mesgul = false; };
      return y;
    });
  }
  function kirp(k, y) { k.style.webkitClipPath = k.style.clipPath = y === "sol" ? "inset(0 50% 0 0)" : y === "sag" ? "inset(0 0 0 50%)" : ""; }
  function akit(y, t0, t1, sure, bitti) {
    var b = 0; requestAnimationFrame(function kare(z) { b = b || z; var o = Math.min(1, (z - b) / sure), e = o < .5 ? 2 * o * o : 1 - Math.pow(-2 * o + 2, 2) / 2; y.oynat(t0 + (t1 - t0) * e); if (o < 1) requestAnimationFrame(kare); else bitti(); });
  }
  // sayfa değişince odağı kaybolan klavye kullanıcısı yeni sayfanın başlığında kalır
  function odakla() { var a = document.activeElement; if (a && a !== document.body && a.offsetParent) return; var h = D[su].s ? $("h2", ornek) : kat.querySelector("h2"); if (h) { h.tabIndex = -1; h.focus({ preventScroll: true }); } }
  function git(m) {
    if (mesgul || m === su || !D[m]) return; mesgul = true; var klavye = document.activeElement && document.activeElement !== document.body, sonra = klavye && odakla;
    yaprak(m).then(function (y) {
      if (y.duz) { y.yeni.style.visibility = ""; if (!az.matches && y.yeni.animate) y.yeni.animate([{ opacity: 0 }, { opacity: 1 }], 260); yerles(y.yeni, m); yazdir(D[m]); mesgul = false; if (sonra) sonra(); return; }
      var ad = D[m]; su = m; yazdir(ad); akit(y, y.ileri ? 0 : 1, y.ileri ? 1 : 0, 860, function () { y.bitir(true); if (sonra) sonra(); });
    });
  }

  // --- parmakla çevirmek
  var tut = null;
  yer.addEventListener("pointerdown", function (e) { if (e.button || mesgul) return; tut = { x: e.clientX, y: e.clientY, z: e.timeStamp, id: e.pointerId, son: e.clientX, hiz: 0 }; });
  addEventListener("pointermove", function (e) {
    if (!tut || e.pointerId !== tut.id) return; var d = e.clientX - tut.x, gen = yer.clientWidth / 2;
    if (!tut.yon) { if (Math.abs(d) < 9 || Math.abs(d) < Math.abs(e.clientY - tut.y) * 1.2) return; tut.yon = d < 0 ? 1 : -1; if (!D[su + tut.yon]) { tut = null; return; } mesgul = true; var T = tut; tut.bekle = yaprak(su + tut.yon).then(function (y) { T.yap = y; if (!T.bitti && !y.duz) surukle(T); return y; }); }
    tut.hiz = (e.clientX - tut.son) / Math.max(1, e.timeStamp - (tut.sz || tut.z)); tut.son = e.clientX; tut.sz = e.timeStamp; tut.o = Math.min(1, Math.max(0, -tut.yon * d / (gen * 1.5))); if (tut.yap && !tut.yap.duz && !tut.ist) { tut.ist = requestAnimationFrame(surukle.bind(null, tut)); }
  });
  function surukle(T) { T.ist = 0; if (T.bitti) return; T.t = T.yon > 0 ? T.o : 1 - T.o; T.yap.oynat(T.t); }
  function birak(e) {
    if (!tut || e.pointerId !== tut.id) return; var T = tut; tut = null; if (!T.yon) return; T.bitti = true; var tamam = e.type !== "pointercancel" && (T.o > .28 || -T.yon * T.hiz > .35);
    // sürükleme bitince altta kalan bağlantı açılmasın
var yut = function (x) { x.stopPropagation(); x.preventDefault(); }; addEventListener("click", yut, true); setTimeout(function () { removeEventListener("click", yut, true); }, 60);
    T.bekle.then(function (y) {
      var m = su + T.yon;
      if (y.duz) { if (tamam) { y.yeni.style.visibility = ""; yerles(y.yeni, m); yazdir(D[m]); } else y.yeni.remove(); mesgul = false; return; }
      var t0 = T.t === undefined ? (T.yon > 0 ? 0 : 1) : T.t, t1 = (T.yon > 0) === tamam ? 1 : 0; if (tamam) { su = m; yazdir(D[m]); } akit(y, t0, t1, 260 + 520 * Math.abs(t1 - t0), function () { y.bitir(tamam); });
    });
  }
  addEventListener("pointerup", birak); addEventListener("pointercancel", birak);
  yer.addEventListener("dragstart", function (e) { e.preventDefault(); });

  // --- düğmeler, içindekiler, süzgeç
  oncekiB.addEventListener("click", function () { git(su - 1); }); sonrakiB.addEventListener("click", function () { git(su + 1); });
  addEventListener("keydown", function (e) { if (e.altKey || e.metaKey || e.ctrlKey || /^(SELECT|INPUT|TEXTAREA)$/.test(e.target.tagName)) return; if (e.key === "ArrowRight") git(su + 1); if (e.key === "ArrowLeft") git(su - 1); });
  function bul(s) { for (var i = 0; i < D.length; i++) if (D[i].s === s) return i; return -1; }
  kok.addEventListener("click", function (e) {
    if (e.metaKey || e.ctrlKey || e.shiftKey || e.button) return;
    var a = e.target.closest("[data-git]"); if (a) { var i = bul(a.getAttribute("data-git")); if (i > -1) { e.preventDefault(); git(i); } return; }
    if (e.target.closest("[data-basa]")) git(0);
  });
  // seçilen işte örneği olmayan tarz listede kapalı durur; iş değişince boşa düşen tarz bırakılır
  function suz(yaz, t) {
    if (t && !O.some(uyar)) sec[t === "sektor" ? "tarz" : "sektor"].value = "";
    [].forEach.call(sec.tarz.options, function (o) { o.disabled = !!o.value && !O.some(function (y) { return y.t.indexOf(o.value) > -1 && (!sec.sektor.value || y.k.indexOf(sec.sektor.value) > -1); }); });
    var n = diz(), suzuk = sec.sektor.value || sec.tarz.value; sonuc.textContent = suzuk ? n + " örnek uyuyor." : "";
    if (!yaz) return; var q = []; if (sec.sektor.value) q.push("is=" + sec.sektor.value); if (sec.tarz.value) q.push("tarz=" + sec.tarz.value); q = q.join("&"); history.replaceState(null, "", "/katalog" + (q ? "?" + q : "")); try { sessionStorage.setItem("katalog-suz", q); } catch (e) {}
    // açık sayfa uyuyorsa yerinde kalır, uymuyorsa ilk uyan örneğe çevrilir
    var d = kat.d, i = d.s ? bul(d.s) : -1; if (i > -1) { su = i; yazdir(D[su], true, !bolum.classList.contains("acik")); return; }
    var ilk = bul(uyanlar[0].s); su = d.son ? D.length - 1 : 0; git(ilk);
  }
  ["sektor", "tarz"].forEach(function (t) { sec[t].addEventListener("change", function () { (function dene() { if (mesgul) setTimeout(dene, 80); else suz(true, t); })(); }); });
  var Q = new URLSearchParams(location.search), koy = function (s, d) { if (d && [].some.call(s.options, function (o) { return o.value === d; })) s.value = d; };
  // örnekten geri dönünce süzgeç ve sayfa yerinde kalır
  var donus = "", sq = ""; try { if (/\/(ornek\/katalog|katalog)\//.test(document.referrer) || (performance.getEntriesByType("navigation")[0] || {}).type === "back_forward") { donus = sessionStorage.getItem("katalog-sayfa") || ""; sq = sessionStorage.getItem("katalog-suz") || ""; } } catch (e) {}
  if (!location.search && sq) Q = new URLSearchParams(sq);
  koy(sec.sektor, Q.get("is")); koy(sec.tarz, Q.get("tarz")); suz(false);
  var geri = bul(donus || location.hash.slice(1)), ilkmi = geri < 0, bas = ilkmi ? bul(uyanlar[0].s) : geri; su = bas; yerles(katKur(D[bas]), bas); yazdir(D[bas], true, ilkmi); kitap.classList.add("hazir");
  var son = dar.matches; dar.addEventListener("change", function () { if (son === dar.matches || mesgul) return; son = dar.matches; var d = kat.d; diz(); var i = d.s ? bul(d.s) : d.son ? D.length - 1 : 0; kat.remove(); kat = null; yerles(katKur(D[i]), i); yazdir(D[i], true); });

  // ilk gelişte sağ sayfanın ucu bir kez kalkar: kitabın çevrildiği anlaşılır
  var gordu = false; try { gordu = sessionStorage.getItem("katalog-uc"); sessionStorage.setItem("katalog-uc", "1"); } catch (e) {}
  if (!gordu && !az.matches && ilkmi) setTimeout(function () {
    if (mesgul || su !== bas || tut) return; mesgul = true; yaprak(bas + 1).then(function (y) { if (y.duz) { y.yeni.remove(); mesgul = false; return; } akit(y, 0, .17, 620, function () { akit(y, .17, 0, 560, function () { y.bitir(false); }); }); });
  }, 1700);
})();
