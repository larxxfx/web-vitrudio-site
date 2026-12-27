// İletişim: forma yazılanı mektup kâğıdında da gösterir. Metni evren.js hazırlar; burada WhatsApp bağlantısındaki aynı metin okunur.
(function () {
  var form = document.querySelector(".il-form"); if (!form) return;
  var kagit = form.querySelector(".il-kagit"), wa = form.querySelector("[data-ac=whatsapp]");
  function yaz() {
    var m = ""; try { m = new URL(wa.href).searchParams.get("text") || ""; } catch (e) {}
    if (!m) return;
    kagit.textContent = "";
    m.split("\n\n").forEach(function (s) { var p = document.createElement("p"); p.textContent = s; kagit.appendChild(p); });
    var k = 1; kagit.style.setProperty("--k", k);
    while (kagit.scrollHeight > kagit.clientHeight + 1 && k > .5) { k -= .06; kagit.style.setProperty("--k", k); }
    kagit.classList.toggle("uzun", kagit.scrollHeight > kagit.clientHeight + 1);
  }
  form.addEventListener("input", yaz);
  window.addEventListener("load", yaz);
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(yaz);
})();
