// Külah: en altta kaymak durur, üstüne iki top daha konur. Topa dokununca geri alınır.
(function () {
  var AD = { kaymak: "Kaymak", cilek: "Çilek", mersin: "Yaban mersini", kayisi: "Kayısı", limon: "Limon" };
  var Z = [.16, 1.12, 2.04], X = [0, .07, -.05], R = [0, -5, 4];
  var kutu = document.querySelector(".toplar"), kulah = document.querySelector(".kulah"), liste = document.querySelector(".liste"), secili = ["kaymak"];
  Object.keys(AD).forEach(function (k) { new Image().src = "top-" + k + ".webp"; });
  function ciz(yeni) {
    kutu.textContent = "";
    secili.forEach(function (k, i) {
      var b = document.createElement("button"); b.type = "button"; b.setAttribute("aria-label", AD[k] + (i ? ", çıkar" : ", bizden"));
      b.style.setProperty("--z", Z[i]); b.style.setProperty("--x", X[i]); b.style.setProperty("--r", R[i] + "deg");
      if (yeni === i) b.className = "yeni";
      b.innerHTML = '<img src="top-' + k + '.webp" width="760" height="643" alt="">';
      b.addEventListener("click", function () { if (i) { secili.splice(i, 1); ciz(); kutu.lastElementChild.focus({ preventScroll: true }); } });
      kutu.appendChild(b);
    });
    if (yeni != null) { kulah.classList.remove("sars"); void kulah.offsetWidth; kulah.classList.add("sars"); }
    var n = secili.length;
    liste.textContent = secili.map(function (k) { return k === "kaymak" ? "Kaymak" : AD[k].toLocaleLowerCase("tr"); }).join(", ") + ". " + (n < 3 ? (3 - n === 2 ? "İki top daha seçebilirsiniz." : "Bir top daha seçebilirsiniz.") : "90 TL, kaymak bizden.");
    document.querySelectorAll("[data-top]").forEach(function (b) { b.textContent = n > 2 ? "Üsttekiyle değiştir" : "Külaha koy"; });
  }
  document.querySelectorAll("[data-top]").forEach(function (b) {
    b.addEventListener("click", function () { if (secili.length > 2) secili.pop(); secili.push(b.getAttribute("data-top")); ciz(secili.length - 1); });
  });
  document.querySelector(".ayir").addEventListener("click", function () {
    window.ornekMesaj("Merhaba, yarım saate bir külah hazırlar mısınız?\nAlttan üste: " + secili.map(function (k) { return AD[k]; }).join(", "));
  });
  ciz();
})();
