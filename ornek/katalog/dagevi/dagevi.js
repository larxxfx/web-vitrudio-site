// Şalter, kar yağışı, pencereye yaklaşma ve gece seçimi.
(function () {
  var az = matchMedia("(prefers-reduced-motion:reduce)").matches;
  var g = document.querySelector(".gece"), sahne = document.querySelector(".sahne"), foto = document.querySelector(".foto"), sicak = document.querySelector(".sicak");
  var salter = document.querySelector(".salter"), h1 = document.querySelector("h1"), alt = document.querySelector(".alt");
  function isik(a) { sahne.classList.toggle("acik", a); salter.setAttribute("aria-pressed", a); }
  salter.addEventListener("click", function () { isik(!sahne.classList.contains("acik")); });
  isik(false);
  var ilk = new Image(); ilk.onload = ilk.onerror = function () { setTimeout(function () { isik(true); }, az ? 0 : 900); }; ilk.src = "gece.webp";

  var t = 0, bekle = 0;
  function ciz() {
    bekle = 0; if (az) return;
    t = Math.min(1, Math.max(0, scrollY / (g.offsetHeight - innerHeight)));
    var e = t * t * (3 - 2 * t);
    foto.style.transform = "scale(" + (1 + e * 3.4).toFixed(4) + ")";
    var s = Math.max(0, 1 - t * 2.6); h1.style.opacity = s; alt.style.opacity = s; alt.style.visibility = s ? "" : "hidden";
    h1.style.transform = "translateY(" + (-t * 120).toFixed(1) + "px)";
    sicak.style.opacity = Math.max(0, (t - .72) / .28).toFixed(3);
    if (t > .3 && !sahne.classList.contains("acik")) isik(true);
  }
  addEventListener("scroll", function () { if (!bekle) bekle = requestAnimationFrame(ciz); }, { passive: true }); ciz();

  // Kar: üç uzaklıkta taneler; pencereye yaklaştıkça taneler de yaklaşır.
  if (!az) {
    var c = sahne.querySelector("canvas"), x = c.getContext("2d"), W, H, O, once = 0, gor = true, p = [];
    for (var i = 0; i < (innerWidth < 760 ? 130 : 260); i++) p.push({ x: Math.random(), y: Math.random(), z: .25 + Math.pow(Math.random(), 2.4) * 1.5, f: Math.random() * 6.3 });
    function boy() { O = Math.min(2, devicePixelRatio || 1); W = c.width = c.clientWidth * O; H = c.height = c.clientHeight * O; }
    boy(); addEventListener("resize", boy);
    new IntersectionObserver(function (l) { gor = l[0].isIntersecting; }).observe(sahne);
    requestAnimationFrame(function don(z) {
      requestAnimationFrame(don); var dt = Math.min(.05, (z - once) / 1000 || 0); once = z; if (!gor) return;
      x.clearRect(0, 0, W, H); x.fillStyle = "#fff";
      p.forEach(function (k) {
        k.y += dt * .06 * (.6 + k.z); k.x += dt * (.012 * k.z + Math.sin(z / 1800 + k.f) * .006);
        if (k.y > 1.03) { k.y = -.03; k.x = Math.random(); } if (k.x > 1.02) k.x = -.02;
        var r = k.z * 1.7 * O * (1 + t * 1.2), px = (.605 + (k.x - .605) * (1 + t * k.z)) * W, py = (.7 + (k.y - .7) * (1 + t * k.z)) * H;
        x.globalAlpha = k.z > 1.2 ? .45 : .35 + k.z * .4; x.beginPath(); x.arc(px, py, r, 0, 6.3); x.fill();
      });
      x.globalAlpha = 1;
    });
  }

  // Takvim: bugünden sonraki pazartesiden başlayan iki hafta. Dolu geceler örnektir.
  var kutu = document.querySelector(".takvim"), ozet = document.querySelector(".ozet p"), sor = document.querySelector(".ozet button");
  var gun = ["Paz", "Pzt", "Sal", "Çar", "Per", "Cum", "Cmt"], ay = ["Ocak", "Şubat", "Mart", "Nisan", "Mayıs", "Haziran", "Temmuz", "Ağustos", "Eylül", "Ekim", "Kasım", "Aralık"];
  var bas = new Date(); bas.setHours(12, 0, 0, 0); bas.setDate(bas.getDate() + ((8 - bas.getDay()) % 7 || 7));
  var dolu = { 2: 1, 5: 1, 6: 1, 11: 1 }, gunler = [], a = 7, z = 9;
  for (var n = 0; n < 14; n++) {
    var d = new Date(bas); d.setDate(bas.getDate() + n);
    var f = d.getDay() === 5 || d.getDay() === 6 ? 6200 : 4400, b = document.createElement("button");
    b.type = "button"; b.innerHTML = "<span>" + gun[d.getDay()] + (n === 0 || d.getDate() === 1 ? " <i>" + ay[d.getMonth()] + "</i>" : "") + "</span><b>" + d.getDate() + "</b><span class=\"f\">" + f.toLocaleString("tr-TR") + "<small> TL</small></span>";
    b.setAttribute("aria-label", d.getDate() + " " + ay[d.getMonth()] + ", " + f + " lira" + (dolu[n] ? ", dolu" : ""));
    (function (n) { b.addEventListener("click", function () { if (z === null && cikis(n)) z = n; else { a = n; z = null; } boya(); }); })(n);
    kutu.appendChild(b); gunler.push({ d: d, f: f, b: b });
  }
  // ayrılış günü olabilir mi: girişten sonra ve arada dolu gece yok (ayrılınan gecenin kendisi dolu olabilir)
  function cikis(n) { if (n <= a) return false; for (var i = a; i < n; i++) if (dolu[i]) return false; return true; }
  function ad(n) { return gunler[n].d.getDate() + " " + ay[gunler[n].d.getMonth()]; }
  var metin = "";
  function boya() {
    gunler.forEach(function (g, i) { g.b.classList.toggle("sec", z === null ? i === a : i >= a && i <= z); g.b.classList.toggle("uc", i === a || i === z);
      var c = z === null && cikis(i); g.b.disabled = !c && (!!dolu[i] || i === 13); g.b.classList.toggle("dolu", !!dolu[i] && !c && i !== z);
      g.b.lastElementChild.innerHTML = i === z || c && dolu[i] ? "Çıkış" : g.f.toLocaleString("tr-TR") + "<small> TL</small>"; });
    sor.disabled = z === null;
    if (z === null) { ozet.textContent = ad(a) + " girişli. Şimdi ayrılış gününü seçin."; return; }
    var t = 0; for (var i = a; i < z; i++) t += gunler[i].f;
    metin = ad(a) + " giriş, " + ad(z) + " çıkış. " + (z - a) + " gece, " + t.toLocaleString("tr-TR") + " TL"; ozet.textContent = metin + ".";
  }
  boya();
  sor.addEventListener("click", function () { window.ornekMesaj("Merhaba, bu geceler için ev ayırmak istiyorum:\n" + metin); });
})();
