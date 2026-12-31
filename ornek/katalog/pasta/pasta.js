// Pasta seçimi: kare değişir, krema yazısı pastanın gövdesinde gerçek kamera ve ışıkla hesaplanır, fiyat ve gün takvimden çıkar.
(function () {
  var $ = function (s) { return document.querySelector(s); }, az = matchMedia("(prefers-reduced-motion:reduce)").matches, dar = matchMedia("(max-width:600px)");
  var bolum = $(".siparis"), f = $(".secim"), kare = $(".kare"), tuval = $(".krema"), kisi = $("#kisi"), metin = $("#metin"), kes = $(".kes");
  var KAT = [null,
    { ad: "tek kat, 6-8 kişilik", say: "Tek katlı", taban: 2900, meyve: 550, cik: 300, fis: 450, gun: 1 },
    { ad: "iki kat, 12-15 kişilik", say: "İki katlı", taban: 5000, meyve: 900, cik: 500, fis: 850, gun: 2 },
    { ad: "üç kat, 25-30 kişilik", say: "Üç katlı", taban: 9800, meyve: 1700, cik: 900, fis: 1600, gun: 3 }];
  var KAP = { vanilya: "Vanilya beyazı", fistik: "Antep fıstığı", mersin: "Yaban mersini", cikolata: "Çikolata" };
  var UST = { meyve: "Mevsim meyvesi", cikolata: "Çikolata akıtma", sade: "Sade" };
  var GUN = ["Pazar", "Pazartesi", "Salı", "Çarşamba", "Perşembe", "Cuma", "Cumartesi"], AY = ["Ocak", "Şubat", "Mart", "Nisan", "Mayıs", "Haziran", "Temmuz", "Ağustos", "Eylül", "Ekim", "Kasım", "Aralık"];
  var para = function (n) { return String(n).replace(/\B(?=(\d{3})+$)/g, ".") + " TL"; };
  function ekle(d, n) { return new Date(d.getFullYear(), d.getMonth(), d.getDate() + n); }
  function tarih(d) { return d.getDate() + " " + AY[d.getMonth()] + " " + GUN[d.getDay()]; }
  function kapanis(d) { var g = d.getDay(); return g === 1 ? 0 : g === 0 || g === 6 ? 21 : 20; }

  /* ---- takvim: Pazartesi sayılmaz, kapanıştan sonra gelen mesaj ertesi sabahın işidir ---- */
  function plan(kat, yazili) {
    var simdi = new Date(), bas = ekle(simdi, 0), n = kat === 1 && !yazili ? 0 : KAT[kat].gun;
    if (simdi.getHours() >= kapanis(simdi) || (n === 0 && simdi.getHours() >= 13)) bas = ekle(bas, 1);
    while (bas.getDay() === 1) bas = ekle(bas, 1);
    var son = bas, kalan = n;
    while (kalan) { son = ekle(son, 1); if (son.getDay() !== 1) kalan--; }
    return { bas: bas, son: son, n: n, bugun: ekle(simdi, 0) };
  }
  function takvim(p, s) {
    var ol = $(".gunler"), d = p.bugun, h = "", is = p.n === 3 ? ["Pandispanyalar pişer.", "Katlar tek tek doldurulur, dolapta oturur."] : ["Pandispanya pişer, dolgusu hazırlanır."], k = 0;
    function satir(t, ad, y, c) { h += '<li class="' + c + '"><b>' + ad + "</b>" + t.getDate() + " " + AY[t.getMonth()] + "<br>" + y + "</li>"; }
    for (; d <= p.son; d = ekle(d, 1)) {
      var bugun = +d === +p.bugun, ad = bugun ? "Bugün, " + GUN[d.getDay()] : GUN[d.getDay()], son = +d === +p.son;
      if (son) satir(d, ad, (bugun ? "Mesajınız gelir, hemen başlarız. " : p.n > 1 ? "Sabah kaplanır" + (s.yazi ? ", yazısı yazılır" : "") + ". " : "Sabah pişer, öğlen kaplanır" + (s.yazi ? ", yazısı yazılır" : "") + ". ") + (s.kat === 1 ? "17.00’den" : s.kat === 2 ? "14.00’ten" : "15.00’ten") + " sonra hazır.", "son");
      else if (bugun) satir(d, ad, (d.getDay() === 1 ? "Kapalıyız ama mesajınızı okuruz. " : "Mesajınız gelir, akşama kadar yazar, ") + (d.getDay() === 1 ? "Kapora gelince sıraya alırız." : "kaporayla kesinleştiririz."), d.getDay() === 1 ? "kapali" : "");
      else if (d.getDay() === 1) satir(d, ad, "Kapalıyız.", "kapali");
      else if (d < p.bas || k >= is.length) satir(d, ad, "Malzeme alınır.", ""); else satir(d, ad, is[k++], "");
    }
    ol.innerHTML = h;
  }

  /* ---- krema yazısı ----
     Render ile aynı kamera (birim 10 cm): 17 birim uzakta, Z yüksekliğinde, karenin boyu F birim. Her piksel için silindirle kesişim bulunur. */
  var CD = 17, UF = 1 - CD / 19.4, KAM = [null, { R: 1.0, h: 1.15, z: 1.362, F: 4.5, Z: 5.5 }, { R: 1.2, h: 1.12, z: .962, F: 5.0, Z: 6.0 }, { R: 1.4, h: 1.12, z: .612, F: 5.8, Z: 6.6 }];
  var ISIK = (function () { var a = [-.80, -.50, .37], n = Math.hypot.apply(0, a); return a.map(function (v) { return v / n; }); })();
  var KREMA = { vanilya: [[92, 38, 18], [120, 92, 70], .55], fistik: [[255, 250, 236], [78, 88, 30], .16], mersin: [[255, 250, 240], [58, 44, 84], .16], cikolata: [[255, 243, 220], [38, 16, 8], .16] };
  var FR = document.createElement("canvas");
  function yaz(s) {
    var c = KAM[s.kat], t = s.yazi, H = 900, o = H / c.F * 1.6, R = c.R + .014; // o: birim başına piksel
    if (!t) { tuval.width = tuval.height = 1; tuval.setAttribute("aria-label", "Pastada yazı yok"); return; }
    tuval.setAttribute("aria-label", "Pastanın önünde krema ile yazılmış: " + t);
    /* 1. düz yazı */
    var zz = s.ust === "cikolata" ? c.h * .74 : c.h * .98, en = 1.72 * c.R, px = o * 1.05, W = Math.ceil(en * px), Y = Math.ceil(zz * px), x = FR.getContext("2d", { willReadFrequently: true });
    FR.width = W; FR.height = Y; var b = .40 * px, sat = [t];
    function olc(a, b) { x.font = b + "px Borel"; return Math.max.apply(0, a.map(function (v) { return x.measureText(v).width; })); }
    if (olc(sat, b) > W * .94 && / /.test(t)) { var en2 = 1e9; for (var i = 0; i < t.length; i++) if (t[i] === " ") { var a = [t.slice(0, i), t.slice(i + 1)], w = olc(a, b); if (w < en2) { en2 = w; sat = a; } } }
    /* harfin gövde ve kuyruğu ölçülür, blok yüzün ortasına oturur, taşarsa küçülür */
    b = Math.min((sat.length > 1 ? .36 : .44) * px, b * W * .9 / olc(sat, b));
    var ust, alti, ara, boy = s.ust === "cikolata" ? .70 : .74;
    for (i = 0; i < 2; i++) { x.font = b + "px Borel"; ara = b * 1.1; ust = x.measureText(sat[0]).actualBoundingBoxAscent; alti = x.measureText(sat[sat.length - 1]).actualBoundingBoxDescent + (sat.length - 1) * ara; if (ust + alti > Y * boy) b *= Y * boy / (ust + alti); }
    x.font = b + "px Borel"; x.textAlign = "center"; x.textBaseline = "alphabetic"; x.lineJoin = x.lineCap = "round"; x.fillStyle = x.strokeStyle = "#000"; x.lineWidth = Math.max(b * .028, .012 * px);
    var y0 = Y * (s.ust === "cikolata" ? .53 : .49) - (ust + alti) / 2 + ust;
    sat.forEach(function (v, i) { x.fillText(v, W / 2, y0 + i * ara); x.strokeText(v, W / 2, y0 + i * ara); });
    /* 2. uzaklık alanı -> yuvarlak fitil yüksekliği */
    var A = x.getImageData(0, 0, W, Y).data, n = W * Y, d = new Float32Array(n), q, r = 1.414;
    for (q = 0; q < n; q++) d[q] = A[q * 4 + 3] > 127 ? 1e4 : 0;
    for (var j = 1; j < Y; j++) for (i = 1; i < W - 1; i++) { q = j * W + i; if (d[q]) d[q] = Math.min(d[q], d[q - 1] + 1, d[q - W] + 1, d[q - W - 1] + r, d[q - W + 1] + r); }
    for (j = Y - 2; j >= 0; j--) for (i = W - 2; i > 0; i--) { q = j * W + i; if (d[q]) d[q] = Math.min(d[q], d[q + 1] + 1, d[q + W] + 1, d[q + W - 1] + r, d[q + W + 1] + r); }
    var rr = Math.max(2, b * .056), h = new Float32Array(n), g = new Float32Array(n);
    for (q = 0; q < n; q++) if (d[q]) { var k = Math.min(1, (d[q] - .5) / rr); h[q] = rr * Math.sqrt(Math.max(0, 1 - (1 - k) * (1 - k))) * (1 + .05 * Math.sin(q % W * .21 + (q / W | 0) * .13)); }
    for (var tur = 0; tur < 2; tur++) { for (q = W + 1; q < n - W - 1; q++) g[q] = (h[q] * 2 + h[q - 1] + h[q + 1] + h[q - W] + h[q + W]) / 6; var tt = h; h = g; g = tt; }
    /* 3. silindire giydir, ışıklandır */
    var RX = R * CD / (CD - R) * .995, X0 = -RX, zb = UF * c.Z - .32 * c.F, zu = c.z + zz + .1, za = c.Z + (c.z - c.Z) * CD / (CD - R) - .03, CW = Math.ceil(2 * RX * o), CH = Math.ceil((zu - za) * o), im = new ImageData(CW, CH), P = im.data, KR = KREMA[s.kaplama], kesik = s.kes && s.kat === 1;
    var hor = function (u, v) { if (u < 1 || v < 1 || u >= W - 2 || v >= Y - 2) return 0; var a = u | 0, e = v | 0, m = u - a, z = v - e, q = e * W + a; return (h[q] * (1 - m) + h[q + 1] * m) * (1 - z) + (h[q + W] * (1 - m) + h[q + W + 1] * m) * z; };
    for (i = 0; i < CW; i++) {
      var X = X0 + (i + .5) / o, aa = X * X + CD * CD, D = CD * CD * CD * CD - aa * (CD * CD - R * R); if (D < 0) continue;
      var T = (CD * CD - Math.sqrt(D)) / aa, fi = Math.atan2(X * T, CD - CD * T), u = fi * c.R * px + W / 2; if (u < 0 || u > W) continue;
      if (kesik && fi > .30) continue;
      var S = Math.sin(fi), C = Math.cos(fi), Ln = ISIK[0] * S - ISIK[1] * C, Lt = ISIK[0] * C + ISIK[1] * S, Lv = ISIK[2], gol = Math.max(0, Math.min(1, Ln * 4)), LN = Math.max(.22, Ln);
      for (j = 0; j < CH; j++) {
        var zp = zu - (j + .5) / o, z = c.Z + T * (zp - c.Z), v = (c.z + zz - z) * px; if (v < 0 || v > Y) continue;
        var hh = hor(u, v), al = 0, R1, G1, B1, p = (j * CW + i) * 4;
        if (hh > rr * .12) {
          var nx = hor(u - 1, v) - hor(u + 1, v), ny = hor(u, v + 1) - hor(u, v - 1), nl = Math.hypot(nx, ny, 2), a1 = nx / nl, a2 = ny / nl, a3 = 2 / nl;
          var dif = a1 * Lt + a2 * Lv + a3 * Ln, w1 = Math.max(0, (dif + .28) / 1.28) * gol, HV = [Lt, Lv + .22, Ln + 1], hl = Math.hypot(HV[0], HV[1], HV[2]), sp = Math.pow(Math.max(0, (a1 * HV[0] + a2 * HV[1] + a3 * HV[2]) / hl), 38) * gol, L = .46 + .16 * a2 + .62 * w1;
          R1 = KR[0][0] * L + 255 * sp * KR[2]; G1 = KR[0][1] * L * .985 + 250 * sp * KR[2]; B1 = KR[0][2] * L * .955 + 238 * sp * KR[2]; al = Math.min(1, (hh / rr - .12) * 3.2);
        }
        var go = 0; for (var m = 1; m < 7; m++) { var se = m * rr * .34; if (hor(u + Lt / LN * se, v - Lv / LN * se) > se * .8) { go = 1 - (m - 1) * .1; break; } }
        var ao = Math.max(hor(u - 2, v), hor(u + 2, v), hor(u, v - 2), hor(u, v + 2)) / rr * .3, ga = Math.min(.62, Math.max(go * .5 * gol, ao)) * (1 - al), te = al + ga;
        if (te < .01) continue;
        P[p] = al > .01 ? (R1 * al + KR[1][0] * ga) / te : KR[1][0]; P[p + 1] = al > .01 ? (G1 * al + KR[1][1] * ga) / te : KR[1][1]; P[p + 2] = al > .01 ? (B1 * al + KR[1][2] * ga) / te : KR[1][2]; P[p + 3] = te * 255;
      }
    }
    tuval.width = CW; tuval.height = CH; tuval.getContext("2d").putImageData(im, 0, 0);
    tuval.style.left = 68 + X0 / c.F * 50 + "%"; tuval.style.width = CW / o / c.F * 50 + "%"; tuval.style.top = (1 - (zu - zb) / c.F) * 100 + "%"; tuval.style.height = CH / o / c.F * 100 + "%";
  }

  /* ---- kare ---- */
  var bellek = {}, sira = 0, simdiki = "2-vanilya-meyve";
  function ad(s, k) { return s.kat + "-" + s.kaplama + "-" + s.ust + (k ? "-k" : ""); }
  function getir(a) { var y = "kare/" + (dar.matches ? "m-" : "") + a + ".webp"; if (!bellek[y]) { var i = new Image(); i.src = y; i.alt = ""; bellek[y] = i.decode().then(function () { return i; }, function () { delete bellek[y]; return i; }); } return bellek[y]; }
  function goster(s, sonra) {
    var a = ad(s, s.kes), no = ++sira; if (a === simdiki) { sonra(); return; }
    getir(a).then(function (i) {
      if (no !== sira) return; simdiki = a; var y = i.cloneNode(); y.className = "foto gelen"; y.alt = alt(s);
      if (s.katDegisti) tuval.classList.add("sus");
      kare.insertBefore(y, tuval); void y.offsetWidth; y.classList.add("var"); setTimeout(sonra, az ? 0 : 150);
      setTimeout(function () { kare.querySelectorAll("picture,.foto").forEach(function (e) { if (e !== y && (e.compareDocumentPosition(y) & 4) && !e.contains(y)) e.remove(); }); y.classList.remove("gelen"); }, az ? 0 : 460);
    });
  }
  function alt(s) { return KAT[s.kat].say + ", " + { vanilya: "vanilya beyazı", fistik: "Antep fıstığı yeşili", mersin: "yaban mersini moru", cikolata: "çikolata kaplı" }[s.kaplama] + " pasta; " + { meyve: "üstünde ahududu, böğürtlen ve yaban mersini", cikolata: "kenarından çikolata akıyor", sade: "üstü sade" }[s.ust] + (s.kes ? ". Bir dilimi kesilmiş, içi görünüyor" : ""); }

  /* ---- hepsi ---- */
  var onceki = 2;
  function oku() { var n = +kisi.value; return { kisi: n, kat: n <= 9 ? 1 : n <= 16 ? 2 : 3, kaplama: f.kaplama.value, ust: f.ust.value, yazi: metin.value.replace(/\s+/g, " ").trim(), kes: kes.getAttribute("aria-pressed") === "true" }; }
  function uygula(yalnizYazi) {
    var s = oku(), k = KAT[s.kat], p = plan(s.kat, !!s.yazi), tutar = k.taban + (s.ust === "meyve" ? k.meyve : s.ust === "cikolata" ? k.cik : 0) + (s.kaplama === "fistik" ? k.fis : 0), fark = Math.round((p.son - p.bugun) / 864e5);
    $(".kisi output").textContent = s.kisi; $("[data-kat]").textContent = k.ad; kisi.style.setProperty("--dolu", (s.kisi - 6) / 24 * 100 + "%"); kisi.setAttribute("aria-valuetext", s.kisi + " kişi, " + k.ad);
    bolum.setAttribute("data-kaplama", s.kaplama);
    $("[data-fiyat]").textContent = para(tutar); $("[data-gun]").textContent = "En erken " + (fark === 0 ? "bugün" : fark === 1 ? "yarın" : "") + (fark < 2 ? ", " : "") + tarih(p.son);
    $("[data-alerji]").textContent = "İçinde buğday, süt, yumurta" + (s.kaplama === "fistik" ? ", Antep fıstığı" : "") + (s.kaplama === "cikolata" || s.ust === "cikolata" ? ", soya" : "") + " var. " + (s.kaplama === "fistik" ? "Fıstık alerjisi olana uygun değil." : "Mutfağımızda fındık ve fıstık kullanılıyor.");
    $("[data-takvim]").textContent = k.say + ", " + (s.yazi ? "yazılı" : "yazısız") + " pastanız şimdi sipariş verirseniz böyle ilerler. Pazartesi kapalıyız.";
    $("[data-kapora]").textContent = "Bu pasta için " + para(Math.round(tutar / 200) * 100) + ". Kalanı teslimde ödenir. Teslime 48 saat kalana kadar vazgeçerseniz kaporayı geri göndeririz.";
    takvim(p, s);
    document.querySelectorAll(".icinde li").forEach(function (l) { l.classList.toggle("sizin", l.getAttribute("data-t") === s.kaplama); });
    $(".yaz").setAttribute("data-mesaj", "Merhaba, pasta siparişi vermek istiyorum.\n" + s.kisi + " kişiyiz (" + k.ad + ")\nKaplama: " + KAP[s.kaplama] + "\nÜstü: " + UST[s.ust] + "\nYazısı: " + (s.yazi ? "“" + s.yazi + "”" : "olmasın") + "\nTeslim: " + tarih(p.son) + "\nSitedeki fiyat: " + para(tutar) + "\nO güne yetişir mi?");
    if (yalnizYazi === true) { yaz(s); return; }
    s.katDegisti = s.kat !== onceki; onceki = s.kat;
    goster(s, function () { var y = oku(); if (ad(y, y.kes) === simdiki) yaz(y); tuval.classList.remove("sus"); }); // yazı bu arada değişmiş olabilir
  }
  f.addEventListener("submit", function (e) { e.preventDefault(); metin.blur(); });
  f.addEventListener("change", function (e) { if (e.target !== metin && e.target !== kisi) uygula(); });
  kisi.addEventListener("input", uygula);
  var bek; metin.addEventListener("input", function () { cancelAnimationFrame(bek); bek = requestAnimationFrame(function () { uygula(true); }); });
  kes.addEventListener("click", function () { var a = kes.getAttribute("aria-pressed") !== "true"; kes.setAttribute("aria-pressed", a); kes.textContent = a ? "Dilimi geri koy" : "İçini gör"; uygula(); });
  dar.addEventListener("change", function () { simdiki = ""; uygula(); });
  // parmak seçeneğin üstüne gelince karesi önden iner
  f.addEventListener("pointerover", function (e) { var i = e.target.closest("label"); i = i && i.querySelector("[type=radio]"); if (i) { var s = oku(); s[i.name] = i.value; getir(ad(s, s.kes)); } });
  kes.addEventListener("pointerenter", function () { getir(ad(oku(), true)); });
  addEventListener("load", function () { setTimeout(function () { var s = oku(); [1, 3].forEach(function (k) { s.kat = k; getir(ad(s)); }); }, 900); });

  /* ---- dükkân saati ---- */
  (function () {
    var d = new Date(), h = d.getHours(), g = d.getDay(), k = kapanis(d), e = $("[data-durum]"), t = $("[data-tezgah]"), acik = k && h >= 9 && h < k, y = ekle(d, h >= (k || 0) ? 1 : 0);
    if (y.getDay() === 1) y = ekle(y, 1);
    var ne = +y === +ekle(d, 0) ? "bugün" : +y === +ekle(d, 1) ? "yarın" : GUN[y.getDay()].toLocaleLowerCase("tr") + " günü";
    e.textContent = acik ? "Açığız, bu akşam " + k + ".00’" + (k === 20 ? "ye" : "e") + " kadar." : "Şu an kapalıyız, " + ne + " 09.00’da açarız.";
    if (!acik) { $(".tezgah h2").textContent = (ne === "bugün" ? "Bugün" : ne === "yarın" ? "Yarın" : GUN[y.getDay()]) + " tezgâhta"; }
    t.textContent = acik ? "Sipariş gerekmez, uğrayıp alırsınız. Biten ertesi sabaha kalır." : "Sabah 09.00’da çıkar. Sipariş gerekmez, uğrayıp alırsınız.";
  })();
  document.querySelectorAll(".tezgah li i").forEach(function (i, n) { i.style.setProperty("--x", -(128 / .22) * ((n - 2.5) * 1.95 / 12.5 + .5) + 52 + "px"); });
  uygula(true); if (document.fonts && document.fonts.load) document.fonts.load("40px Borel", "ığşİ aA").then(function () { uygula(true); });
})();
