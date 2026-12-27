/* 3B Galeri vitrini, sayfa tarafı: bölüm ekrana yaklaşınca sahneyi yükler. Aygıt uygun değilse Blender görseli kalır, yazı ve bağlantılar aynı işler. */
const ES = /*ESERLER*/{}, SURUM = "/*SURUM*/", KOK = new URL("./", import.meta.url).href, mm = (q) => matchMedia(q).matches;
for (const kok of document.querySelectorAll("[data-vitrin]")) {
  const sahne = kok.querySelector(".vt-sahne"), tam = kok.dataset.vitrin === "tam", q = (s) => kok.querySelector(s), sakin = mm("(prefers-reduced-motion: reduce)"), kap = q(".vt-kap");
  let V = null, ad = tam && ES[location.hash.slice(1)] ? location.hash.slice(1) : "usturlap", ayrik = false, gun = 0;
  const baslik = q(".vt-bilgi h3"), oz = q(".vt-bilgi p"), gor = q(".vt-gor"), ayir = q(".vt-ayir"), raf = [...kok.querySelectorAll(".vt-raf button")], tamGit = q("[data-tam]"), acik = q(".vt-acik"), olcu = q(".vt-olcu"); let not = [];
  const notKapat = () => { if (!acik || acik.hidden) return; acik.hidden = true; not.forEach((b) => b.setAttribute("aria-expanded", "false")); };
  const ayirYaz = () => { ayir.textContent = ayrik ? "Birleştirin" : "Parçalarına ayırın"; ayir.setAttribute("aria-pressed", ayrik); };
  function yaz() {
    const e = ES[ad]; baslik.textContent = e.ad; oz.textContent = e.oz; gor.replaceChildren(...e.gorunus.map((g, i) => { const b = document.createElement("button"); b.type = "button"; b.style.setProperty("--r", g.r); b.title = g.ad; b.setAttribute("aria-label", g.ad); b.setAttribute("aria-pressed", i === gun); b.onclick = () => { gun = i; V?.gorunus(i); [...gor.children].forEach((x, k) => x.setAttribute("aria-pressed", k === i)); }; return b; }));
    raf.forEach((b) => b.setAttribute("aria-pressed", b.dataset.eser === ad)); ayirYaz(); if (tamGit) tamGit.href = "/gallery/modeller#" + ad; if (olcu) olcu.textContent = `${e.ucgen.toLocaleString("tr-TR")} üçgen, ${e.kb} KB, ${Object.keys(e.ayir).length} parça`;
    if (tam) { notKapat(); not.forEach((b) => b.remove()); not = e.notlar.map((n, i) => { const b = document.createElement("button"); b.type = "button"; b.className = "vt-not"; b.setAttribute("aria-label", n.b); b.setAttribute("aria-expanded", "false"); b.onclick = () => { if (b.getAttribute("aria-expanded") === "true") { notKapat(); V.sifirla(); return; } not.forEach((x) => x.setAttribute("aria-expanded", x === b)); acik.querySelector("h3").textContent = n.b; acik.querySelector("p").textContent = n.m; acik.hidden = false; V.bak(i); }; return b; }); kap.after(...not); }
  }
  async function sec(a) { ad = a; ayrik = false; gun = 0; yaz(); if (tam) try { history.replaceState(null, "", "#" + a); } catch {} await V.sec(a, 0); }
  function uygun() { if ((navigator.connection && navigator.connection.saveData) || (navigator.deviceMemory || 8) < 3 || typeof DecompressionStream === "undefined") return false; const g = document.createElement("canvas").getContext("webgl2"); if (!g) return false; const u = g.getExtension("WEBGL_debug_renderer_info"), r = u ? String(g.getParameter(u.UNMASKED_RENDERER_WEBGL)) : ""; g.getExtension("WEBGL_lose_context")?.loseContext(); return !/swiftshader|llvmpipe|software|basic render/i.test(r); }
  const kay = () => V.kaydir(mm("(max-width: 760px)") ? [0, tam ? 0 : .02] : [-.10, .012]);
  async function ac() {
    const { kur } = await import(KOK + "vitrin3b.js?v=" + SURUM); V = await kur(kap, { kok: KOK, surum: SURUM, eserler: ES, tam, sakin, hafif: mm("(pointer: coarse)"), isaret: (i, x, y, on) => { const b = not[i]; if (b) { b.style.transform = `translate(${(kap.offsetLeft + x).toFixed(1)}px,${(kap.offsetTop + y).toFixed(1)}px)`; b.classList.toggle("on", on); } } });
    V.tuval.setAttribute("aria-hidden", "true"); kay(); addEventListener("resize", kay); yaz(); await V.sec(ad, 0); if (!sakin) V.basAyrik(); V.basla(); kok.classList.add("canli"); requestAnimationFrame(() => requestAnimationFrame(() => sahne.classList.add("uc")));
    ayir.onclick = () => { ayrik = !ayrik; notKapat(); V.ayir(ayrik); ayirYaz(); }; raf.forEach((b) => { b.onclick = () => sec(b.dataset.eser); });
    V.tuval.addEventListener("webglcontextlost", () => { kok.classList.remove("canli"); sahne.classList.remove("uc"); }); window.__vitrin = V;
    if (tam) {
      const d = (s) => q(`[data-is=${s}]`); d("yakin").onclick = () => V.yakin(.72); d("uzak").onclick = () => V.yakin(1.39); d("ekran").hidden = !sahne.requestFullscreen; d("ekran").onclick = () => document.fullscreenElement ? document.exitFullscreen() : sahne.requestFullscreen();
      addEventListener("keydown", (e) => { if (e.key === "Escape" && !acik.hidden) { notKapat(); V.sifirla(); } else if (/^Arrow/.test(e.key) && e.target === kap) { e.preventDefault(); V.cevir(e.key === "ArrowLeft" ? -.3 : e.key === "ArrowRight" ? .3 : 0, e.key === "ArrowUp" ? .15 : e.key === "ArrowDown" ? -.15 : 0); } });
      kap.tabIndex = 0; kap.setAttribute("role", "group"); kap.setAttribute("aria-label", "Eser: ok tuşlarıyla çevirin"); addEventListener("hashchange", () => { const a = location.hash.slice(1); if (ES[a] && a !== ad) sec(a); });
    }
  }
  if (uygun()) { let bir = false; new IntersectionObserver((g, o) => { if (g[0].isIntersecting && !bir) { bir = true; o.disconnect(); ac().catch((e) => { console.warn("vitrin", e); kap.replaceChildren(); }); } }, { rootMargin: tam ? "0px" : "500px 0px" }).observe(sahne); }
}
