// Sitenin tek ayar dosyası. Boş bırakılan alanlar sayfada kesikli kutu olarak görünür.
// Canlıya almadan önce hepsini doldur.
window.SITE = {
  ad: "Vitrudio",    // marka adı
  sahip: "",         // ad soyad (künye için yasal zorunluluk)
  whatsapp: "",      // ülke koduyla, boşluksuz: 905xxxxxxxxx
  instagram: "vitrudio", // kullanıcı adı, @ olmadan
  eposta: "",        // iş e-postası
  il: "",            // hizmet verdiğin il, ör. "İstanbul"
  vergi: "",         // vergi dairesi ve numarası (mükellefiyet açılınca)
  alanAdi: "",       // ör. "vitrudio.com.tr" (henüz alınmadı)
  luevraGoster: true // müşteri izin vermezse false yap: örnek iş bölümü gizlenir
};

(function () {
  var S = window.SITE;
  function bos(etiket) {
    var s = document.createElement("span");
    s.className = "bos";
    s.textContent = etiket;
    return s;
  }
  document.querySelectorAll("[data-k]").forEach(function (el) {
    var k = el.getAttribute("data-k");
    if (S[k]) el.textContent = (k === "instagram" ? "@" : "") + S[k];
    else { el.textContent = ""; el.appendChild(bos(el.getAttribute("data-bos") || k)); }
  });
  document.querySelectorAll("[data-wa]").forEach(function (a) {
    var p = a.getAttribute("data-paket");
    var mesaj = encodeURIComponent(p
      ? "Merhaba, " + p + " paketi hakkında bilgi almak istiyorum."
      : "Merhaba, işletmem için web sitesi hakkında bilgi almak istiyorum.");
    if (S.whatsapp) a.href = "https://wa.me/" + S.whatsapp + "?text=" + mesaj;
    else a.setAttribute("aria-disabled", "true");
  });
  document.querySelectorAll("[data-ig]").forEach(function (a) {
    if (S.instagram) a.href = "https://www.instagram.com/" + S.instagram + "/";
  });
  if (!S.luevraGoster) document.querySelectorAll("[data-luevra]").forEach(function (el) { el.remove(); });
})();
