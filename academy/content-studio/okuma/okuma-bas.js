// Sayfa çizilmeden önce: kitap biçimi seçiliyse yeri ayırır. okuma.js gelmezse yazı düz haliyle görünür.
(function (k) { try { if (localStorage.getItem("vitrudio-okuma-bicimi") === "duz") return; } catch (e) {} k.classList.add("ok-kitap", "ok-bekle"); setTimeout(function () { if (k.classList.contains("ok-bekle")) k.classList.remove("ok-kitap", "ok-bekle"); }, 6000); })(document.documentElement);
