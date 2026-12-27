/* 3B Galeri vitrini, sayfa tarafı: bölüm ekrana yaklaşınca sahneyi yükler. Aygıt uygun değilse Blender görseli kalır, yazı ve bağlantılar aynı işler. */
const ES = /*ESERLER*/{}, SURUM = "/*SURUM*/", KOK = new URL("./", import.meta.url).href, mm = (q) => matchMedia(q).matches;
for (const kok of document.querySelectorAll("[data-vitrin]")) {
  const sahne = kok.querySelector(".vt-sahne"), tam = kok.dataset.vitrin === "tam", q = (s) => kok.querySelector(s), sakin = mm("(prefers-reduced-motion: reduce)"), kap = q(".vt-kap");
  let V = null, ad = tam && ES[location.hash.slice(1)] ? location.hash.slice(1) : "usturlap", ayrik = false, gun = 0;
  const baslik = q(".vt-bilgi h3"), oz = q(".vt-bilgi p"), gor = q(".vt-gor"), ayir = q(".vt-ayir"), raf = [...kok.querySelectorAll(".vt-raf button")], tamGit = q("[data-tam]"), dene = q(".vt-dene"), dar = () => mm("(max-width: 760px)"); let et = null, cizim = null, etk = {}, secili = -1, saatNo = 0;
  const el = (t, c, ic) => { const x = document.createElement(t); if (c) x.className = c; if (ic) x.append(...ic); return x; }, SVG = "http://www.w3.org/2000/svg";
  /* Eserin üstündeki adlar: ince çizgiyle parçayı gösterir. Basınca parçaya yaklaşır, ne işe yaradığını yazar. */
  const notKapat = () => { if (secili < 0) return; secili = -1; oz.textContent = ES[ad].oz; for (const k in etk) etk[k].b.setAttribute?.("aria-expanded", "false"); kok.classList.remove("yakin"); };
  function etiketler() {
    et.replaceChildren(); cizim.replaceChildren(); etk = {}; const e = ES[ad];
    const koy = (id, b, k, tik) => { const x = el(tik ? "button" : "span", "vt-et" + (id === "okuma" ? " vt-okuma" : ""), [el("b", "", [b]), ...(k ? [el("small", "", [k])] : [])]); if (tik) { x.type = "button"; x.setAttribute("aria-expanded", "false"); x.onclick = tik; } else x.setAttribute("aria-hidden", "true"); const l = document.createElementNS(SVG, "polyline"), n = document.createElementNS(SVG, "circle"); n.setAttribute("r", 3); if (id !== "okuma") cizim.append(l, n); et.append(x); etk[id] = { b: x, l, n, on: null }; };
    e.notlar.forEach((n, i) => koy("n" + i, n.b, n.k, () => { if (secili === i) { notKapat(); V.sifirla(); return; } notKapat(); secili = i; etk["n" + i].b.setAttribute("aria-expanded", "true"); oz.textContent = n.m; kok.classList.add("yakin"); V.bak(i); }));
    for (const p in e.ayirAd || {}) koy("p" + p, e.ayirAd[p]); if (e.dene?.tur === "gece") koy("okuma", "18.00"); if (e.dene?.tur === "istanbul") koy("ist", "İstanbul");
  }
  function isaret(L) {
    const G = kap.clientWidth, H = kap.clientHeight, d = dar(), sag = d ? G - 6 : Math.min(G - 8, (kok.querySelector(".vt-raf").getBoundingClientRect().left - kap.getBoundingClientRect().left) - 10); let y0 = -99, say = 0;
    for (const a of L.filter((a) => !a.uste && !a.alt).sort((a, b) => a.y - b.y)) { const t = etk[a.id]; if (!t) continue; if (d && a.on && a.id[0] === "n" && ++say > 2) a.on = false; if (!a.on) continue; const w = t.w || (t.w = t.b.offsetWidth), h = t.h || (t.h = t.b.offsetHeight); a.ty = Math.max(a.y, y0 + h + 8, h / 2 + 4); a.ty = Math.min(a.ty, H - h / 2 - 4); y0 = a.ty; a.tx = Math.min(a.lx || a.x + 60, sag - w); if (a.tx < a.x + 16) a.tx = Math.min(a.x + 16, sag - w); }
    for (const a of L) {
      const t = etk[a.id]; if (!t) continue; if (t.on !== a.on) { t.on = a.on; t.b.classList.toggle("on", a.on); t.l.classList.toggle("on", a.on); t.n.classList.toggle("on", a.on); if (t.b.tagName === "BUTTON") t.b.tabIndex = a.on ? 0 : -1; } if (!a.on) continue;
      if (a.uste) { t.b.style.transform = `translate(${a.x.toFixed(1)}px,${a.y.toFixed(1)}px) translate(-50%,-50%)`; continue; }
      t.n.setAttribute("cx", a.x); t.n.setAttribute("cy", a.y);
      if (a.alt) { const y = Math.min(H - 20, a.y + 26 + a.alt * 26); t.b.style.transform = `translate(${a.x.toFixed(1)}px,${y.toFixed(1)}px) translate(-50%,-50%)`; t.l.setAttribute("points", `${a.x},${a.y} ${a.x},${y - 13}`); continue; }
      t.b.style.transform = `translate(${a.tx.toFixed(1)}px,${a.ty.toFixed(1)}px) translate(0,-50%)`; const k = Math.max(a.x, a.tx - 22); t.l.setAttribute("points", `${a.x},${a.y} ${k},${a.ty} ${a.tx - 6},${a.ty}`);
    }
  }
  /* "Nasıl çalışır": her eserde aynı yerde tek bir deneme */
  const ss = (x) => String(x).padStart(2, "0"), saatYaz = (x) => { const z = (18 + x) % 24, a = Math.floor(z + 1e-6), b = Math.round((z - a) * 60); return ss(a) + "." + ss(b); };
  function deneYaz() {
    clearInterval(saatNo); const n = ES[ad].dene; dene.replaceChildren(); dene.hidden = !n; if (!n) return;
    if (n.tur === "gece") { const r = el("input"), o = el("output", "", ["18.00"]), l = el("label", "", [el("span", "", [n.ad]), r]); r.type = "range"; r.min = 0; r.max = 12; r.step = .25; r.value = 0; r.setAttribute("aria-valuetext", "Saat 18.00"); r.oninput = () => { notKapat(); if (ayrik) { ayrik = false; V.ayir(false); ayirYaz(); } const t = saatYaz(+r.value); o.textContent = t; r.setAttribute("aria-valuetext", "Saat " + t); r.style.setProperty("--d", r.value / 12); etk.okuma.b.firstChild.textContent = t; V.gece(+r.value); }; dene.append(l, o); }
    if (n.tur === "saat") { const o = el("output", ""), y = () => { const z = new Date(), t = ss(z.getHours()) + "." + ss(z.getMinutes()); if (o.textContent !== t) o.textContent = t; }; y(); saatNo = setInterval(y, 1000); o.setAttribute("aria-live", "off"); dene.append(el("span", "", ["Sizin saatiniz"]), o); }
    if (n.tur === "istanbul") { const b = el("button", "vt-b", [el("span", "", [n.ad])]); b.type = "button"; b.insertAdjacentHTML("afterbegin", '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 21s6.5-6.2 6.5-11a6.5 6.5 0 0 0-13 0c0 4.800 6.500 11 6.500 11z"/><circle cx="12" cy="10" r="2.300"/></svg>'); b.onclick = () => { notKapat(); if (ayrik) { ayrik = false; ayirYaz(); } V.istanbul(); }; dene.append(b); }
  }
  const ayirYaz = () => { ayir.lastChild.textContent = ayrik ? "Birleştirin" : "Parçalarına ayırın"; ayir.setAttribute("aria-pressed", ayrik); };
  function yaz() {
    const e = ES[ad]; baslik.textContent = e.ad; oz.textContent = e.oz; gor.replaceChildren(...e.gorunus.map((g, i) => { const b = el("button", "", [el("i"), g.ad]); b.type = "button"; b.style.setProperty("--r", g.r); b.setAttribute("aria-pressed", i === gun); b.onclick = () => { gun = i; V?.gorunus(i); [...gor.children].forEach((x, k) => x.setAttribute("aria-pressed", k === i)); }; return b; }));
    raf.forEach((b) => b.setAttribute("aria-pressed", b.dataset.eser === ad)); ayirYaz(); if (tamGit) tamGit.href = "/gallery/modeller#" + ad;
    secili = -1; kok.classList.remove("yakin"); if (et) { etiketler(); deneYaz(); }
  }
  async function sec(a) { ad = a; ayrik = false; gun = 0; yaz(); if (tam) try { history.replaceState(null, "", "#" + a); } catch {} await V.sec(a, 0); }
  function uygun() { if ((navigator.connection && navigator.connection.saveData) || (navigator.deviceMemory || 8) < 3 || typeof DecompressionStream === "undefined") return false; const g = document.createElement("canvas").getContext("webgl2"); if (!g) return false; const u = g.getExtension("WEBGL_debug_renderer_info"), r = u ? String(g.getParameter(u.UNMASKED_RENDERER_WEBGL)) : ""; g.getExtension("WEBGL_lose_context")?.loseContext(); return !/swiftshader|llvmpipe|software|basic render/i.test(r); }
  const kay = () => { const d = dar(), G = kap.clientWidth, k = kap.getBoundingClientRect(), sol = d ? 6 : q(".vt-yazi").getBoundingClientRect().right - k.left + 14, sg = d ? G - 112 : q(".vt-raf").getBoundingClientRect().left - k.left - 176, orta = d ? G * .37 : Math.max(G * .5, (sol + sg) / 2); V.kaydir([.5 - orta / G, d ? (tam ? 0 : .01) : .012]); V.alan(2 * Math.max(90, Math.min(orta - sol, sg - orta)));
    for (const x of [cizim, et]) if (x) Object.assign(x.style, { left: kap.offsetLeft + "px", top: kap.offsetTop + "px", width: G + "px", height: kap.clientHeight + "px" }); };
  async function ac() {
    const { kur } = await import(KOK + "vitrin3b.js?v=" + SURUM); V = await kur(kap, { kok: KOK, surum: SURUM, eserler: ES, tam, sakin, hafif: mm("(pointer: coarse)"), isaret, oynadi: () => { if (secili >= 0) notKapat(); } });
    et = el("div", "vt-etler"); cizim = document.createElementNS(SVG, "svg"); cizim.setAttribute("class", "vt-cizim"); cizim.setAttribute("aria-hidden", "true"); sahne.append(cizim, et); new ResizeObserver(kay).observe(kap);
    V.tuval.setAttribute("aria-hidden", "true"); kay(); addEventListener("resize", kay); yaz(); await V.sec(ad, 0); if (!sakin) V.basAyrik(); V.basla(); kok.classList.add("canli"); requestAnimationFrame(() => requestAnimationFrame(() => sahne.classList.add("uc")));
    ayir.onclick = () => { ayrik = !ayrik; notKapat(); V.ayir(ayrik); ayirYaz(); }; document.fonts?.ready.then(() => { for (const k in etk) etk[k].w = etk[k].h = 0; V.kare(); }); raf.forEach((b) => { b.onclick = () => sec(b.dataset.eser); });
    V.tuval.addEventListener("webglcontextlost", () => { kok.classList.remove("canli"); sahne.classList.remove("uc"); }); window.__vitrin = V;
    if (tam) {
      const d = (s) => q(`[data-is=${s}]`); d("yakin").onclick = () => V.yakin(.72); d("uzak").onclick = () => V.yakin(1.39); d("ekran").hidden = !sahne.requestFullscreen; d("ekran").onclick = () => document.fullscreenElement ? document.exitFullscreen() : sahne.requestFullscreen();
      addEventListener("keydown", (e) => { if (e.key === "Escape" && secili >= 0) { notKapat(); V.sifirla(); } else if (/^Arrow/.test(e.key) && e.target === kap) { e.preventDefault(); V.cevir(e.key === "ArrowLeft" ? -.3 : e.key === "ArrowRight" ? .3 : 0, e.key === "ArrowUp" ? .15 : e.key === "ArrowDown" ? -.15 : 0); } });
      kap.tabIndex = 0; kap.setAttribute("role", "group"); kap.setAttribute("aria-label", "Eser: ok tuşlarıyla çevirin"); addEventListener("hashchange", () => { const a = location.hash.slice(1); if (ES[a] && a !== ad) sec(a); });
    }
  }
  if (uygun()) { let bir = false; new IntersectionObserver((g, o) => { if (g[0].isIntersecting && !bir) { bir = true; o.disconnect(); ac().catch((e) => { console.warn("vitrin", e); kap.replaceChildren(); }); } }, { rootMargin: tam ? "0px" : "500px 0px" }).observe(sahne); }
}
