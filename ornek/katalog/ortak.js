// Katalog örneklerinin ortak parçası. Hiçbir şey göndermez ve kaydetmez.
(function () {
  if (window.top !== window.self) document.documentElement.classList.add("v-icte"); // katalogdaki önizleme çerçevesi
  var ad = document.body.getAttribute("data-ornek"), baslik = document.body.getAttribute("data-ad");
  var s = document.createElement("aside");
  s.className = "v-serit"; s.setAttribute("aria-label", "Örnek bilgisi");
  s.innerHTML = '<p>Örnek tasarım<span class="v-uzun">. İşletme, fiyat ve adresler uydurmadır.</span></p><a href="/katalog">Kataloğa dön</a><a target="_blank" rel="noopener">Bu tarzı istiyorum</a>';
  s.lastChild.href = "https://wa.me/905010683308?text=" + encodeURIComponent('Merhaba, katalogdaki "' + baslik + '" tasarımını beğendim (vitrudio.com/katalog/' + ad + "). İşletmem için benzerini konuşmak istiyorum.");
  document.body.appendChild(s);

  // Gerçek sitede mesaj işletmenin WhatsApp'ına açılır; örnekte ne gideceğini gösterir.
  var b, donus;
  window.ornekMesaj = function (metin) {
    if (!b) {
      b = document.createElement("section"); b.className = "v-balon"; b.setAttribute("role", "status");
      b.innerHTML = '<b>Gerçek sitede bu mesaj işletmenin WhatsApp\'ına açılır</b><blockquote></blockquote><small>Bu bir örnek, mesaj gönderilmedi.</small><button type="button" aria-label="Kapat">×</button>';
      b.querySelector("button").addEventListener("click", function () { b.hidden = true; if (donus) donus.focus(); });
      document.body.appendChild(b);
    }
    donus = document.activeElement;
    b.hidden = true; void b.offsetWidth; b.hidden = false;
    b.querySelector("blockquote").textContent = metin;
  };
  document.addEventListener("click", function (e) {
    var a = e.target.closest("[data-mesaj]");
    if (a) { e.preventDefault(); window.ornekMesaj(a.getAttribute("data-mesaj")); }
  });
  document.addEventListener("keydown", function (e) { if (e.key === "Escape" && b && !b.hidden) b.querySelector("button").click(); });
})();
