// Tak Tak Usta: evde bozuk olana dokununca çekiç iner, o köşe tamir olmuş hâliyle değişir, hesap kendiliğinden toplanır.
(function () {
  var ev = document.querySelector(".ev"), I = JSON.parse(document.querySelector("[data-isler]").textContent), sec = {}, cekic = document.querySelector(".cekic"), oz = document.querySelector("[data-ozet]"), d = document.querySelector(".hesap .d"), tl = function (x) { return x.toLocaleString("tr-TR") + " TL"; };
  I.forEach(function (o) {
    var g = ev.querySelector('.iyi[data-is="' + o.s + '"]'), n = ev.querySelector('.nokta[data-is="' + o.s + '"]'), m = o.b.map(function (b) { return "radial-gradient(" + b[2] * 1.15 + "% " + b[3] * 1.15 + "% at " + b[0] + "% " + b[1] + "%,#000 78%,transparent)"; }).join(",");
    g.style.webkitMaskImage = m; g.style.maskImage = m; n.style.left = o.n[0] + "%"; n.style.top = o.n[1] + "%";
  });
  function yap(s) {
    var o = I.filter(function (x) { return x.s === s; })[0]; sec[s] = !sec[s]; ev.querySelector('.iyi[data-is="' + s + '"]').classList.toggle("tamam", sec[s]);
    document.querySelectorAll('button[data-is="' + s + '"]').forEach(function (b) { b.setAttribute("aria-pressed", sec[s]); });
    if (sec[s]) { cekic.style.left = "calc(" + o.n[0] + "% - 10px)"; cekic.style.top = "calc(" + o.n[1] + "% - " + cekic.getBoundingClientRect().height * .62 + "px)"; cekic.classList.remove("vur"); void cekic.getBoundingClientRect(); cekic.classList.add("vur"); }
    var L = I.filter(function (x) { return sec[x.s]; }), t = 0, k = 0; L.forEach(function (x) { t += x.f; k += x.d; });
    oz.innerHTML = ""; var b = document.createElement("b"); b.textContent = L.length ? tl(t) : "Yedi arıza var."; oz.appendChild(b);
    oz.appendChild(document.createTextNode(!L.length ? " Dokunduğunuz tamir olur, hesabı burada yazar." : L.length === I.length ? " tuttu, ev tamam. Aşağı yukarı " + Math.round(k / 60) + " saatlik iş." : ", " + L.length + " iş, " + k + " dakika. Malzeme içinde."));
    d.setAttribute("data-mesaj", L.length ? "Merhaba usta, evde şunlar var: " + L.map(function (x) { return x.a.toLocaleLowerCase("tr"); }).join(", ") + ". Sitede " + tl(t) + " görünüyor. Yarın gelebilir misiniz?" : "Merhaba usta, evde birkaç iş birikti. Yarın gelebilir misiniz?");
  }
  document.addEventListener("click", function (e) { var b = e.target.closest("button[data-is]"); if (b) yap(b.getAttribute("data-is")); });
})();
