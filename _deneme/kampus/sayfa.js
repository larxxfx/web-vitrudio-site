/* Deneme sayfasının arayüzü. Sahne kampus3b.js içindedir. */
import { kur, BOLUM } from "./kampus3b.js";
const $ = (s) => document.querySelector(s), kok = document.documentElement;
const YAZI = {
  rehber: ["Rehberler", "12 rehber, öğrenip uygulayın", "https://academy.vitrudio.com/content-studio", "Rehberlere girin"],
  arac: ["AI Araçları", "17 araç, karşılaştırıp seçin", "https://academy.vitrudio.com/toolbox", "Araçlara girin"],
  yazi: ["Dergi", "6 yazı, kaynaklı yazılar", "https://academy.vitrudio.com/journal", "Dergiye girin"],
  lab: ["3B Galeri", "7 salon, içinde yürüyün", "https://academy.vitrudio.com/gallery", "Galeriye girin"],
  deney: ["Deneyler", "Şimdilik kapalı", "", ""]
};
const BOYUT = {"agac.webp":650994,"zemin-k.webp":35296,"isik-k.webp":162004,"agac-k.webp":240122,"kampus.bin":829857,"logo.webp":7898,"zemin.webp":130612,"ince.bin":120711,"desen.webp":21206,"isik.webp":83370};
const sahne = $("#sahne"), liste = $("#tabelalar"), bekle = $("#bekle"), kart = $("#kart"), li = {}; let K3 = null;
const az = matchMedia("(prefers-reduced-motion: reduce)").matches, hafif = matchMedia("(max-width: 900px), (pointer: coarse) and (max-width: 1100px)").matches || (navigator.deviceMemory || 8) < 4, tasarruf = !!(navigator.connection && navigator.connection.saveData);
for (const [b, y] of Object.entries(YAZI)) { const l = document.createElement("li"), d = document.createElement("button"), s = document.createElement("small"); d.type = "button"; d.append(y[0]); s.textContent = y[1]; d.append(s); if (!y[2]) l.className = "kapali"; d.onclick = () => ac(b); d.onpointerenter = d.onfocus = () => K3 && K3.ustGoster(b); d.onpointerleave = d.onblur = () => K3 && K3.ustGoster(null); l.append(d); liste.append(l); li[b] = l;
  const a = document.createElement(y[2] ? "a" : "span"); a.textContent = y[2] ? y[0] : y[0] + " (şimdilik kapalı)"; if (y[2]) { a.href = y[2]; a.target = "_blank"; a.rel = "noopener"; } $("#liste").append(a); }
function ac(b) { const y = YAZI[b]; K3.git(b); sahne.classList.add("secili"); kart.querySelector("h1").textContent = y[0]; kart.querySelector("p").textContent = y[1]; const a = kart.querySelector("a"); a.hidden = !y[2]; if (y[2]) { a.href = y[2]; a.textContent = y[3]; } kart.hidden = false; $("#ipucu").hidden = true; $("#kapat").focus({ preventScroll: true }); son = b; }
let son = null; function don() { K3.git(null); sahne.classList.remove("secili"); kart.hidden = true; if (son) li[son].firstChild.focus({ preventScroll: true }); if (K3) K3.ustGoster(null); son = null; }
$("#kapat").onclick = don; addEventListener("keydown", (e) => { if (e.key === "Escape" && !kart.hidden) don(); });
function duz(neden) { bekle.replaceChildren(neden); $("#liste").hidden = false; }
async function baslat() {
  let gl = null; try { gl = document.createElement("canvas").getContext("webgl2"); } catch {}
  if (!gl || typeof DecompressionStream === "undefined") return duz("Bu cihaz üç boyutlu sahneyi açamıyor, sabit görsel gösteriliyor.");
  gl.getExtension("WEBGL_lose_context")?.loseContext(); bekle.innerHTML = "<i></i><span>Kampüs hazırlanıyor</span>";
  try {
    K3 = await kur($("#kap"), { hafif, sakin: az, boyutlar: BOYUT, ilerleme: (o) => bekle.style.setProperty("--o", (o * 100).toFixed(1) + "%"),
      tabela: (b, x, y, on) => { const s = li[b].style, w = sahne.clientWidth, h = sahne.clientHeight; s.transform = `translate(${x.toFixed(1)}px,${y.toFixed(1)}px)`; s.visibility = on && x > -40 && x < w + 40 && y > 40 && y < h + 20 ? "visible" : "hidden"; const g = li[b].firstChild, k = (g.g || (g.g = g.offsetWidth)) / 2 + 6, kay = x < k ? k - x : x > w - k ? w - k - x : 0; g.style.marginLeft = kay.toFixed(1) + "px"; },
      ustunde: (b) => { for (const k in li) li[k].classList.toggle("on", k === b); }, basildi: (b) => { if (kart.hidden) ac(b); }, oynadi: () => { $("#ipucu").style.opacity = 0; } });
    addEventListener("resize", () => { for (const k in li) li[k].firstChild.g = 0; });
    K3.basla(); sahne.classList.add("uc"); bekle.hidden = true; liste.hidden = false; $("#ipucu").hidden = false; window.kampus = K3;
    setInterval(() => { const o = K3.olc(); $("#olcu").textContent = (o.kps ? o.kps + " kare/sn, " : "") + Math.round(o.ucgen / 1000) + " bin üçgen, " + (o.inen / 1048576).toFixed(1).replace(".", ",") + " MB"; }, 800);
  } catch (e) { console.error(e); duz("Üç boyutlu sahne açılamadı, sabit görsel gösteriliyor."); }
}
if (az || tasarruf) { bekle.replaceChildren(); const d = document.createElement("button"); d.type = "button"; d.textContent = "Üç boyutlu kampüsü açın"; d.onclick = baslat; bekle.append(d); $("#liste").hidden = false; }
else if (document.readyState === "complete") baslat(); else addEventListener("load", baslat);
