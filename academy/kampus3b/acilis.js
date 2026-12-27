/* Academy ana sayfasındaki 3B kampüs. Sayfa önce sabit görselle açılır; cihaz uygunsa sahne sonra, sayfa boştayken yüklenir.
   Tabelalar sayfanın kendi bağlantılarıdır; sahne açılınca binaların üstünde gezinirler. Bir şey ters giderse sabit görsel kalır. */
const sahne = document.querySelector(".kp-3b .kp-sahne"), li = {}, GIT = { rehber: "Rehberlere girin", arac: "Araçlara girin", yazi: "Dergiye girin", lab: "Galeriye girin" };
const BOYUT = {"agac-k.webp":266970,"agac.webp":743032,"desen.webp":21206,"ince.bin":120894,"isik-k.webp":102982,"isik.webp":360320,"kampus-k.bin":518601,"kampus.bin":503077,"logo.webp":7898,"zemin-k.webp":49538,"zemin.webp":178242}, SURUM = "4288d7b6", mm = (q) => matchMedia(q).matches, kok = new URL("./", import.meta.url).href;
if (sahne) for (const l of sahne.querySelectorAll(".kp-t")) for (const b in GIT) if (l.classList.contains(b)) li[b] = l;

function uygun() {
  if (!sahne || mm("(prefers-reduced-motion: reduce)") || (navigator.connection && navigator.connection.saveData) || (navigator.deviceMemory || 8) < 4 || typeof DecompressionStream === "undefined" || typeof createImageBitmap === "undefined") return false;
  const g = document.createElement("canvas").getContext("webgl2", { failIfMajorPerformanceCaveat: true }); if (!g) return false;
  const e = g.getExtension("WEBGL_debug_renderer_info"), ad = e ? String(g.getParameter(e.UNMASKED_RENDERER_WEBGL)) : ""; g.getExtension("WEBGL_lose_context")?.loseContext(); return !/swiftshader|llvmpipe|software|basic render/i.test(ad);
}

/* Kuş bakışı açılış: oturumda bir kez, ziyaretçi henüz kaydırmadıysa */
function ilkMi() { try { if (scrollY > 200 || sessionStorage.getItem("kampus-ucus")) return false; sessionStorage.setItem("kampus-ucus", "1"); return true; } catch { return false; } }

async function baslat() {
  const kap = document.createElement("div"); kap.className = "kp-kap"; kap.setAttribute("aria-hidden", "true");
  const kart = document.createElement("aside"); kart.className = "kp-kart"; kart.hidden = true; kart.setAttribute("aria-live", "polite"); kart.innerHTML = '<button type="button">Kampüse dön</button><h2></h2><p></p><a></a>';
  const [geri, bas, alt, git] = kart.children, ipucu = document.createElement("p"); ipucu.className = "kp-ipucu"; ipucu.textContent = mm("(hover: hover)") ? "Döndürmek için sürükleyin, bir binaya basın" : "Yana kaydırıp döndürün, bir binaya dokunun";
  const yer = {}; let sayac = 0, K = null, dar = false, sonra = null;
  const olc = () => { dar = mm("(max-width: 1023.98px)"); for (const b in li) { li[b].g = li[b].offsetWidth / 2 + 4; li[b].b = li[b].offsetHeight + (dar ? 4 : 8); } };
  const diz = () => {                                                  // üst üste gelen tabelalar yukarı dizilir, çizgileri uzar
    const kon = []; for (const [b, [x, y, k, h]] of Object.entries(yer).sort((p, q) => q[1][1] - p[1][1])) { let t = y; for (const [X, Y, W] of kon) if (Math.abs(X - x) < W + k && Math.abs(Y - t) < h) t = Y - h; kon.push([x, t, k]); kon.sort((p, q) => q[1] - p[1]); const n = Math.round(y - t); if (li[b].k !== n) { li[b].k = n; li[b].style.setProperty("--k", n + "px"); } }
  };
  const ac = (b) => { const a = li[b].querySelector("a"); K.git(b); sahne.classList.add("secili"); bas.textContent = a.querySelector("b").textContent; alt.textContent = a.querySelector("span").textContent; git.href = a.getAttribute("href"); git.textContent = GIT[b]; kart.hidden = false; ipucu.classList.add("bitti"); geri.focus({ preventScroll: true, focusVisible: false }); sonra = b; };
  const don = () => { K.git(null); sahne.classList.remove("secili"); kart.hidden = true; if (sonra) li[sonra].querySelector("a").focus({ preventScroll: true, focusVisible: false }); K.ustGoster(null); sonra = null; };
  const { kur } = await import(kok + "kampus3b.js?v=" + SURUM); olc();
  K = await kur(kap, { kok, surum: SURUM, gomulu: true, ucus: ilkMi(), bolumler: Object.keys(li), boyutlar: BOYUT, hafif: mm("(max-width: 900px), (pointer: coarse) and (max-width: 1100px)"),
    tabela: (b, x, y, on, sec, en, boy) => { const l = li[b], k = Math.min(Math.max(x, l.g), en - l.g); yer[b] = [k, y, l.g, l.b]; l.style.transform = `translate(${k.toFixed(1)}px,${y.toFixed(1)}px) translate(-50%,-100%)`; if (++sayac % Object.keys(li).length === 0) diz(); },
    ustunde: (b) => { for (const k in li) li[k].classList.toggle("on", k === b); }, basildi: (b) => { if (kart.hidden) ac(b); }, oynadi: () => ipucu.classList.add("bitti") });
  geri.onclick = don; addEventListener("keydown", (e) => { if (e.key === "Escape" && !kart.hidden) don(); }); addEventListener("resize", olc); document.fonts?.ready.then(olc);
  for (const b in li) { const a = li[b].querySelector("a"); a.addEventListener("pointerenter", (e) => { if (e.pointerType === "mouse") K.ustGoster(b); }); a.addEventListener("pointerleave", () => K.ustGoster(null)); a.addEventListener("focus", () => K.ustGoster(b)); a.addEventListener("blur", () => K.ustGoster(null)); }
  K.tuval.addEventListener("webglcontextlost", () => { sahne.classList.remove("uc", "hazir", "secili"); K.dur(); kap.remove(); kart.remove(); ipucu.remove(); for (const b in li) li[b].removeAttribute("style"); });
  sahne.prepend(kap); sahne.append(ipucu, kart); K.basla();
  requestAnimationFrame(() => requestAnimationFrame(() => { sahne.classList.add("uc"); setTimeout(() => sahne.classList.contains("uc") && sahne.classList.add("hazir"), 1000); }));
  window.kampus3b = K;
}
if (uygun()) {
  const go = new IntersectionObserver((e) => { if (!e[0].isIntersecting) return; go.disconnect(); (window.requestIdleCallback || ((f) => setTimeout(f, 300)))(() => baslat().catch((h) => console.error("3B kampüs açılamadı:", h)), { timeout: 2500 }); });
  const izle = () => go.observe(sahne); document.readyState === "complete" ? izle() : addEventListener("load", izle);
}
