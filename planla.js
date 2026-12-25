// Proje planlayıcı: üç adım, canlı özet, gönderim. Sunucu her alanı yeniden denetler (sunucu/basvuru.js).
(function () {
  var f = document.getElementById("planla"); if (!f) return;
  f.hidden = false;
  var adimlar = [].slice.call(f.querySelectorAll("[data-adim]")), simdi = 0, kod = null, gonderiliyor = false;
  var ileri = f.querySelector("[data-ileri]"), geri = f.querySelector("[data-geri]"), son = f.querySelector("[type=submit]"), sira = document.getElementById("pl-sira");
  var ozet = document.getElementById("pl-ozet"), liste = ozet.querySelector("dl"), gorsel = document.getElementById("pl-gorsel"), P = JSON.parse(f.getAttribute("data-paketler"));
  var ALAN = [["hizmetler", "sektor"], ["aciklama", "butce", "zaman"], ["ad", "telefon", "eposta"]];

  function kodAl() { return fetch("/api/form").then(function (r) { return r.ok ? r.json() : null; }).then(function (v) { kod = v && v.kod; }).catch(function () {}); }
  kodAl();

  function secili(ad) { return [].slice.call(f.querySelectorAll('[name="' + ad + '"]:checked')).map(function (x) { return x.value; }); }
  function yazi(ad) { return [].slice.call(f.querySelectorAll('[name="' + ad + '"]:checked + span')).map(function (x) { return x.textContent; }).join(", "); }
  function d(ad) { return f.elements[ad].value.trim(); }
  function secYazi(ad) { var s = f.elements[ad]; return s.value ? s.options[s.selectedIndex].text : ""; }

  function hata(ad, mesaj) {
    var e = f.querySelector('[data-hata="' + ad + '"]') || f.querySelector('[data-hata="genel"]');
    e.textContent = mesaj || ""; e.hidden = !mesaj;
    var a = f.elements[ad]; if (a && a.setAttribute) { if (mesaj) a.setAttribute("aria-invalid", "true"); else a.removeAttribute("aria-invalid"); }
  }
  function temizle() { ["hizmetler", "aciklama", "butce", "ad", "telefon", "eposta", "genel"].forEach(function (a) { hata(a); }); }
  function denetle(n) {
    var h = [];
    if (n === 0 && !secili("hizmetler").length) h.push(["hizmetler", "En az bir hizmet seçin."]);
    if (n === 1) {
      if (d("aciklama").length < 10) h.push(["aciklama", "Projenizi birkaç kelimeyle anlatın."]);
      if (!secili("butce").length) h.push(["butce", "Yaklaşık bütçenizi seçin. Bilmiyorsanız \"Henüz bilmiyorum\" da olur."]);
    }
    if (n === 2) {
      if (!d("ad")) h.push(["ad", "Adınızı yazın."]);
      if (!d("telefon") && !d("eposta")) h.push(["telefon", "Size ulaşabilmemiz için telefon ya da e-posta yazın."]);
      else if (d("telefon") && d("telefon").replace(/\D/g, "").length < 10) h.push(["telefon", "Telefon numarasını kontrol edin."]);
      if (d("eposta") && !/^\S+@\S+\.\S{2,}$/.test(d("eposta"))) h.push(["eposta", "E-posta adresini kontrol edin."]);
    }
    temizle(); h.forEach(function (x) { hata(x[0], x[1]); });
    if (h.length) odakla(h[0][0]);
    return !h.length;
  }
  function odakla(ad) { var a = f.elements[ad]; a = a && a.length && !a.options ? a[0] : a; if (a && a.focus) a.focus(); }
  function git(n, odak) {
    simdi = n;
    adimlar.forEach(function (a, i) { a.hidden = i !== n; });
    sira.textContent = "Adım " + (n + 1) + " / 3";
    geri.hidden = n === 0; ileri.hidden = n === 2; son.hidden = n !== 2;
    if (odak) { adimlar[n].querySelector("legend").focus({ preventScroll: true }); f.scrollIntoView({ block: "start", behavior: "instant" }); }
  }

  // En yakın paket: yalnızca ana sayfadaki paketlerle gerçekten karşılanan işlerde önerilir.
  function paket() {
    var h = secili("hizmetler"); if (!h.length) return "";
    if (h.some(function (x) { return ["uygulama", "yapayzeka", "otomasyon", "randevu"].indexOf(x) > -1; })) return "Size özel kapsam, fiyatı görüşmede yazılır";
    var ad = h.indexOf("marka") > -1 ? "Marka" : h.indexOf("eticaret") > -1 ? "Katalog" : h.indexOf("web") > -1 ? "Vitrin" : "";
    return ad && P[ad] ? ad + ", " + P[ad].fiyat + ", teslim " + P[ad].sure : "";
  }
  function satirlar() { return [["Hizmet", yazi("hizmetler")], ["Sektör", secYazi("sektor")], ["Bütçe", yazi("butce")], ["Başlangıç", yazi("zaman")], ["En yakın paket", paket()]].filter(function (x) { return x[1]; }); }
  function ozetle() {
    var s = satirlar(); ozet.hidden = !s.length; gorsel.hidden = !!s.length;
    liste.textContent = "";
    s.forEach(function (x) { var k = document.createElement("div"), a = document.createElement("dt"), b = document.createElement("dd"); a.textContent = x[0]; b.textContent = x[1]; k.append(a, b); liste.append(k); });
  }
  function waAdres() {
    var m = ["Merhaba, projem için yazıyorum."].concat(satirlar().slice(0, 4).map(function (x) { return x[0] + ": " + x[1]; }));
    if (d("aciklama")) m.push(d("aciklama")); if (d("ad")) m.push("Ad: " + d("ad") + (d("isletme") ? ", " + d("isletme") : ""));
    return "https://wa.me/" + ((window.SITE || {}).whatsapp || "905010683308") + "?text=" + encodeURIComponent(m.join("\n").slice(0, 1500));
  }

  f.addEventListener("input", function (e) { var a = e.target.name; if (f.querySelector('[data-hata="' + a + '"]')) hata(a); if (a === "eposta") hata("telefon"); ozetle(); });
  ileri.addEventListener("click", function () { if (denetle(simdi)) git(simdi + 1, true); });
  geri.addEventListener("click", function () { temizle(); git(simdi - 1, true); });
  f.addEventListener("submit", function (e) {
    e.preventDefault();
    if (simdi < 2) { if (denetle(simdi)) git(simdi + 1, true); return; }
    if (gonderiliyor || !denetle(2)) return;
    gonderiliyor = true; son.disabled = true; son.textContent = "Gönderiliyor";
    (kod ? Promise.resolve() : kodAl()).then(function () {
      return fetch("/api/basvuru", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ kod: kod, hizmetler: secili("hizmetler"), sektor: d("sektor"), aciklama: d("aciklama"), butce: secili("butce")[0], zaman: secili("zaman")[0], ad: d("ad"), isletme: d("isletme"), telefon: d("telefon"), eposta: d("eposta"), il: d("il"), ilce: d("ilce"), kanal: d("kanal"), ileti_onayi: f.elements.ileti_onayi.checked, site_adresi: f.elements.site_adresi.value }) });
    }).then(function (r) { return r.json().then(function (v) { return { iyi: r.ok, v: v }; }); }).then(function (c) {
      if (!c.iyi) {
        if (/yenileyip/.test(c.v.hata || "")) kodAl();
        var a = c.v.alan, n = a ? ALAN.findIndex(function (x) { return x.indexOf(a) > -1; }) : -1;
        if (n > -1) { git(n); hata(a, c.v.hata); odakla(a); } else baglanti(c.v.hata);
        return;
      }
      document.getElementById("pl-no").textContent = c.v.no ? "Başvuru numaranız: " + c.v.no : "";
      document.querySelector("[data-pl-wa]").href = waAdres();
      var b = document.getElementById("pl-bitti"); f.hidden = true; b.hidden = false; b.focus({ preventScroll: true }); b.scrollIntoView({ block: "center", behavior: "instant" });
    }).catch(function () { baglanti("Başvurunuz gönderilemedi."); }).then(function () { gonderiliyor = false; son.disabled = false; son.textContent = "Başvuruyu gönder"; });
  });
  // Gönderilemezse yazılanlar kaybolmaz: aynı bilgiler WhatsApp mesajına taşınır.
  function baglanti(m) {
    hata("genel", (m || "Bir sorun oluştu.") + " Yazdıklarınız duruyor; yeniden deneyebilir ya da ");
    var a = document.createElement("a"); a.href = waAdres(); a.target = "_blank"; a.rel = "noopener"; a.className = "pl-bag"; a.textContent = "WhatsApp'tan gönderebilirsiniz.";
    f.querySelector('[data-hata="genel"]').append(a);
  }

  // Bağlantıdan gelen seçim: /contact?hizmet=web&sektor=berber
  var q = new URLSearchParams(location.search);
  (q.get("hizmet") || "").split(",").forEach(function (h) { [].forEach.call(f.querySelectorAll("[name=hizmetler]"), function (x) { if (x.value === h) x.checked = true; }); });
  if (q.get("sektor") && [].some.call(f.elements.sektor.options, function (o) { return o.value === q.get("sektor"); })) f.elements.sektor.value = q.get("sektor");
  ozetle(); git(0);
})();
