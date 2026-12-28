// Sitenin tek ayar dosyası. Boş bırakılan e-posta ve künye alanları sayfada gizlenir.
// Canlıya almadan önce hepsini doldur.
window.SITE = {
  ad: "VİTRUDİO",    // marka adı
  sahip: "",         // ad soyad (künye için yasal zorunluluk)
  whatsapp: "905010683308", // ülke koduyla, boşluksuz: 905xxxxxxxxx
  instagram: "vitrudio", // kullanıcı adı, @ olmadan
  youtube: "vitrudio.studio",   // YouTube kanal adı, @ olmadan
  eposta: "vitrudio@gmail.com", // iş e-postası
  il: "",            // hizmet verdiğin il, ör. "İstanbul"
  vergi: "",         // vergi dairesi ve numarası (mükellefiyet açılınca)
  alanAdi: "vitrudio.com", // sitenin adresi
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
  function telefon(n) { // 905010683308 -> +90 501 068 33 08
    var m = /^90(\d{3})(\d{3})(\d{2})(\d{2})$/.exec(n);
    return m ? "+90 " + m[1] + " " + m[2] + " " + m[3] + " " + m[4] : n;
  }
  document.querySelectorAll("[data-k]").forEach(function (el) {
    var k = el.getAttribute("data-k");
    if (S[k]) el.textContent = (k === "instagram" || k === "youtube") ? "@" + S[k] : k === "whatsapp" ? telefon(S[k]) : S[k];
    else if (el.closest("[data-satir]")) el.closest("[data-satir]").remove(); // boş satır gizlenir
    else { el.textContent = ""; el.appendChild(bos(el.getAttribute("data-bos") || k)); }
  });
  // Birden çok alanı virgülle birleştirir; hepsi boşsa satırı gizler.
  document.querySelectorAll("[data-liste]").forEach(function (el) {
    var v = el.getAttribute("data-liste").split(",").map(function (k) { return S[k]; }).filter(Boolean);
    if (v.length) el.textContent = (el.getAttribute("data-on") || "") + v.join(", ") + (el.getAttribute("data-son") || "");
    else (el.closest("[data-satir]") || el).remove();
  });
  document.querySelectorAll("[data-wa]").forEach(function (a) {
    var p = a.getAttribute("data-paket");
    var kart = a.closest("[data-fiyat]"), fiyat = kart ? kart.getAttribute("data-fiyat") : "";
    var kampanya = kart && kart.closest('[data-kampanya="acik"]') && kart.getAttribute("data-kampanyali"); // anahtar index.html, #kucuk-paketler
    if (kampanya) fiyat = "kampanyada " + kampanya;
    var mesaj = encodeURIComponent(p
      ? "Merhaba, " + p + " paketi" + (fiyat ? " (" + fiyat.replace(/'den$/, "'den başlayan") + ")" : "") + " hakkında bilgi almak istiyorum."
      : "Merhaba, işletmem için web sitesi hakkında bilgi almak istiyorum.");
    if (S.whatsapp) { a.href = "https://wa.me/" + S.whatsapp + "?text=" + mesaj; a.target = "_blank"; a.rel = "noopener"; }
    else a.setAttribute("aria-disabled", "true");
  });
  document.querySelectorAll("[data-ig]").forEach(function (a) {
    if (S.instagram) a.href = "https://www.instagram.com/" + S.instagram + "/";
  });
  document.querySelectorAll("[data-yt]").forEach(function (a) {
    if (S.youtube) a.href = "https://www.youtube.com/@" + S.youtube;
  });
  document.querySelectorAll("[data-ep]").forEach(function (a) {
    if (S.eposta) a.href = "mailto:" + S.eposta;
  });
  if (!S.luevraGoster) document.querySelectorAll("[data-luevra]").forEach(function (el) { el.remove(); });
})();
