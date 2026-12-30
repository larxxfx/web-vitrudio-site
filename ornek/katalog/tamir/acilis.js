// İlk boyamadan önce: mavi ekran şakası gösterilecek mi?
(function () {
  var h = document.documentElement, goster = true;
  h.classList.add("js");
  try { goster = !sessionStorage.getItem("mavi-ekran"); sessionStorage.setItem("mavi-ekran", "1"); } catch (e) {}
  if (goster && !matchMedia("(prefers-reduced-motion: reduce)").matches) h.classList.add("mavi");
})();
