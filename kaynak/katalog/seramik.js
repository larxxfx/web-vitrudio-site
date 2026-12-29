// Çark Atölye: kabın kesiti bir yarıçap dizisidir; parmak o yükseklikteki yarıçapı iter ya da çeker, tel örgü her karede yeniden dizilir.
import { Scene, PerspectiveCamera, WebGLRenderer, PMREMGenerator, BufferGeometry, BufferAttribute, MeshPhysicalMaterial, MeshStandardMaterial, Mesh, CylinderGeometry, PlaneGeometry, MeshBasicMaterial, CanvasTexture, RepeatWrapping, DirectionalLight, Color, DoubleSide, SRGBColorSpace, ACESFilmicToneMapping } from "three";
import { RoomEnvironment } from "three/examples/jsm/environments/RoomEnvironment.js";

const $ = s => document.querySelector(s), az = matchMedia("(prefers-reduced-motion:reduce)").matches;
const N = 72, Y = 112; // kesit ve çevre bölünmesi
const HAZIR = {
  vazo: t => .62 + .55 * Math.sin(Math.PI * Math.min(1, t * 1.25)) - .5 * Math.exp(-Math.pow((t - .86) / .1, 2)) * .9 + .16 * Math.pow(t, 9),
  kase: t => .5 + 1.02 * Math.pow(t, .62),
  kupa: t => .84 + .05 * Math.sin(t * Math.PI),
  surahi: t => .7 + .52 * Math.sin(Math.PI * Math.pow(t, .8)) * (1 - t * .35) - .08 * t + .12 * Math.pow(t, 12)
};
const BOY = { vazo: 2.75, kase: 1.25, kupa: 1.7, surahi: 2.4 };
const SIR = {
  kobalt: { r: "#0d2f9a", z: "#f4bfa6", y: "#1a1330" }, seladon: { r: "#86b59b", z: "#17392f", y: "#e9f3e6" },
  sut: { r: "#f4efe4", z: "#b83c22", y: "#fff3e4" }, murdum: { r: "#4a1330", z: "#e3b53a", y: "#2a0d1c" }
};
let hedef = Array.from({ length: N }, (_, i) => HAZIR.vazo(i / (N - 1))), r = hedef.map(() => .85), boy = 1.1, hBoy = BOY.vazo;
let sir = null, piş = 0, hPiş = 0, kor = 0, renk = new Color("#8d5a43"), sirRenk = new Color("#0d2f9a");

// --- doku: çark izleri ve kil lekesi
function doku(ciz, w, h) { const c = document.createElement("canvas"); c.width = w; c.height = h; ciz(c.getContext("2d"), w, h); const t = new CanvasTexture(c); t.wrapS = t.wrapT = RepeatWrapping; return t; }
const iz = doku((g, w, h) => { for (let y = 0; y < h; y++) { const v = 128 + 46 * Math.sin(y * .33 + Math.sin(y * .05) * 3) + (Math.random() - .5) * 46; g.fillStyle = `rgb(${v},${v},${v})`; g.fillRect(0, y, w, 1); } for (let i = 0; i < 2600; i++) { g.fillStyle = `rgba(${Math.random() > .5 ? 255 : 0},${0},${0},.10)`; g.fillRect(Math.random() * w, Math.random() * h, 2 + Math.random() * 26, 1); } }, 512, 512);

const kap = $(".cark canvas"); let ren;
try { ren = new WebGLRenderer({ canvas: kap, antialias: true, alpha: true }); } catch (e) { ren = null; }
const g2 = ren ? null : kap.getContext("2d"); // WebGL yoksa kap iki boyutlu gölgeli çizilir
const sahne = new Scene(), kam = new PerspectiveCamera(24, 1, .1, 60);
let geo, kilMesh, tabla, golge;
if (ren) {
  ren.outputColorSpace = SRGBColorSpace; ren.toneMapping = ACESFilmicToneMapping; ren.toneMappingExposure = 1.05;
  const pm = new PMREMGenerator(ren); sahne.environment = pm.fromScene(new RoomEnvironment(), .035).texture; sahne.environmentIntensity = .5;
  const g1 = new DirectionalLight("#fff1dc", 1.9); g1.position.set(-4, 5, 4.5); sahne.add(g1); const g2 = new DirectionalLight("#b9c8ff", 1.1); g2.position.set(5, 2, -2); sahne.add(g2);
  geo = new BufferGeometry(); const M = N * 2, say = M * (Y + 1);
  geo.setAttribute("position", new BufferAttribute(new Float32Array(say * 3), 3)); geo.setAttribute("normal", new BufferAttribute(new Float32Array(say * 3), 3)); geo.setAttribute("color", new BufferAttribute(new Float32Array(say * 3), 3));
  const uv = new Float32Array(say * 2), idx = [];
  for (let i = 0; i < M; i++) for (let j = 0; j <= Y; j++) { const k = i * (Y + 1) + j; uv[k * 2] = j / Y; uv[k * 2 + 1] = i / N * 1.1; if (i < M - 1 && j < Y) idx.push(k, k + Y + 1, k + 1, k + 1, k + Y + 1, k + Y + 2); }
  geo.setAttribute("uv", new BufferAttribute(uv, 2)); geo.setIndex(idx);
  const mat = new MeshPhysicalMaterial({ vertexColors: true, roughness: .78, bumpMap: iz, bumpScale: 1.3, side: DoubleSide, clearcoat: .1, clearcoatRoughness: .5, emissive: "#ff5a14", emissiveIntensity: 0 });
  kilMesh = new Mesh(geo, mat); kilMesh.frustumCulled = false; sahne.add(kilMesh);
  tabla = new Mesh(new CylinderGeometry(1.95, 1.95, .13, 96), new MeshStandardMaterial({ color: "#d9d2c6", roughness: .85, metalness: 0, bumpMap: iz, bumpScale: .4 })); tabla.position.y = -.066; sahne.add(tabla);
  const dt = doku((g, w) => { const q = g.createRadialGradient(w / 2, w / 2, w * .1, w / 2, w / 2, w / 2); q.addColorStop(0, "rgba(20,10,20,.55)"); q.addColorStop(.62, "rgba(20,10,20,.34)"); q.addColorStop(1, "rgba(20,10,20,0)"); g.fillStyle = q; g.fillRect(0, 0, w, w); }, 256, 256);
  golge = new Mesh(new PlaneGeometry(6.6, 6.6), new MeshBasicMaterial({ map: dt, transparent: true, depthWrite: false })); golge.rotation.x = -Math.PI / 2; golge.position.y = -.16; sahne.add(golge);
}
// --- telörgü: dış yüz aşağıdan yukarı, iç yüz yukarıdan aşağı
const kc = new Color(), kil = new Color("#94593d"), piskil = new Color("#c98f66"), P = [];
function ör() {
  const M = N * 2, p = geo.attributes.position.array, n = geo.attributes.normal.array, c = geo.attributes.color.array, et = .075;
  for (let i = 0; i < N; i++) { P[i] = [r[i], i / (N - 1) * boy]; }
  for (let i = 0; i < N; i++) { const k = N - 1 - i, y = P[k][1]; P[N + i] = [Math.max(.02, r[k] - et * (k === N - 1 ? .5 : 1)), Math.max(.1, y - (k === N - 1 ? -.012 : 0))]; }
  for (let i = 0; i < M; i++) {
    const a = P[Math.max(0, i - 1)], b = P[Math.min(M - 1, i + 1)]; let nx = b[1] - a[1], ny = a[0] - b[0]; const l = Math.hypot(nx, ny) || 1; nx /= l; ny /= l;
    const t = i < N ? i / (N - 1) : 1;
    for (let j = 0; j <= Y; j++) {
      const f = j / Y * Math.PI * 2, s = Math.sin(f), q = Math.cos(f), k = (i * (Y + 1) + j) * 3;
      p[k] = P[i][0] * q; p[k + 1] = P[i][1]; p[k + 2] = P[i][0] * s; n[k] = nx * q; n[k + 1] = ny; n[k + 2] = nx * s;
      const kenar = .15 + .035 * Math.sin(f * 3 + 1) + .022 * Math.sin(f * 7), g = sir ? piş * Math.min(1, Math.max(0, (t - kenar) * 26)) : 0;
      kc.copy(kil).lerp(piskil, piş); if (g) { kc.lerp(sirRenk, g); if (t > .965 && i < N + 1) kc.lerp(piskil, .5 * g); }
      c[k] = kc.r; c[k + 1] = kc.g; c[k + 2] = kc.b;
    }
  }
  geo.attributes.position.needsUpdate = geo.attributes.normal.needsUpdate = geo.attributes.color.needsUpdate = true;
}
// --- ölçü ve künye
const kunye = document.querySelectorAll("[data-olcu]");
function olculer() { const cm = 7.2, ag = hedef[N - 1] * 2 * cm, ka = Math.max(...hedef) * 2 * cm; let v = 0; hedef.forEach(q => { v += Math.PI * Math.pow(Math.max(0, q - .075) * cm, 2) * hBoy * cm / N; }); return [ag.toFixed(0) + " cm", ka.toFixed(0) + " cm", (hBoy * cm).toFixed(0) + " cm", (v / 1000).toFixed(1).replace(".", ",") + " litre"]; }
function yazdir() { const o = olculer(); kunye.forEach((k, i) => { k.textContent = o[i]; }); silüet($(".sizinki path")); }
function silüet(yol) { if (!yol) return; const s = 100 / 3.4; let d = ""; hedef.forEach((q, i) => { d += (i ? "L" : "M") + (50 + q * s).toFixed(1) + " " + (100 - i / (N - 1) * hBoy * s).toFixed(1); }); for (let i = N - 1; i >= 0; i--) d += "L" + (50 - hedef[i] * s).toFixed(1) + " " + (100 - i / (N - 1) * hBoy * s).toFixed(1); yol.setAttribute("d", d + "Z"); }
// --- çizim
let don = 0, gor = true, W = 0, H = 0;
const alan = $(".cark");
const iki = () => { const dar = W / H < .9; return { x: W / 2 + (dar ? 0 : W * .12), y: H * (dar ? .8 : .84), u: Math.min(W * (dar ? .24 : .15), H * .25) }; };
function olc() { W = kap.clientWidth; H = kap.clientHeight; if (!ren) { kap.width = W * 2; kap.height = H * 2; return; } ren.setPixelRatio(Math.min(devicePixelRatio, W < 800 ? 2 : 1.75)); ren.setSize(W, H, false); kam.aspect = W / H; const dar = W / H < .9; kam.position.set(0, dar ? 3.1 : 2.7, dar ? 12.6 : 9.6); kam.lookAt(0, dar ? .75 : 1.12, 0); kam.setViewOffset(W, H, dar ? 0 : -W * .12, 0, W, H); kam.updateProjectionMatrix(); }
let son = 0;
function ciz(z) {
  const d = Math.min(12, (z - son) / 16.7); son = z; const q = k => 1 - Math.pow(1 - k, d);
  if (gor) {
    for (let i = 0; i < N; i++) r[i] += (hedef[i] - r[i]) * q(.12); boy += (hBoy - boy) * q(.09); piş += (hPiş - piş) * q(.035); kor *= Math.pow(.972, d);
    if (!ren) { ciz2(); requestAnimationFrame(ciz); return; }
    ör(); don += az ? 0 : (tut ? .13 : .055) * (hPiş ? .16 : 1) * Math.min(d, 3); kilMesh.rotation.y = -don; tabla.rotation.y = -don;
    const m = kilMesh.material; m.roughness = .78 - .42 * piş; m.clearcoat = .1 + .9 * piş; m.clearcoatRoughness = .5 - .44 * piş; m.emissiveIntensity = kor * .9; m.bumpScale = 1.3 - .75 * piş; ren.render(sahne, kam);
  }
  requestAnimationFrame(ciz);
}
function ciz2() {
  const { x, y, u } = iki(), g = g2, s = i => y - i / (N - 1) * boy * u; g.setTransform(2, 0, 0, 2, 0, 0); g.clearRect(0, 0, W, H);
  g.fillStyle = "#b9b2a6"; g.beginPath(); g.ellipse(x, y + u * .13, u * 1.95, u * .5, 0, 0, 7); g.fill(); g.fillStyle = "#e4dfd4"; g.beginPath(); g.ellipse(x, y, u * 1.95, u * .5, 0, 0, 7); g.fill();
  const yol = () => { g.beginPath(); for (let i = 0; i < N; i++) g.lineTo(x + r[i] * u, s(i)); for (let i = N - 1; i >= 0; i--) g.lineTo(x - r[i] * u, s(i)); g.ellipse(x, y, r[0] * u, r[0] * u * .2, 0, Math.PI, 0, true); };
  const boya = (c, a) => { const q = g.createLinearGradient(x - 1.5 * u, 0, x + 1.5 * u, 0), d = k => "#" + c.clone().multiplyScalar(k).getHexString(); q.addColorStop(0, d(.45)); q.addColorStop(.36, d(1.35)); q.addColorStop(.6, d(.9)); q.addColorStop(1, d(.28)); g.globalAlpha = a; g.fillStyle = q; yol(); g.fill(); g.globalAlpha = 1; };
  boya(kil.clone().lerp(piskil, piş), 1); if (sir) { g.save(); g.beginPath(); g.rect(0, 0, W, y - boy * u * .16); g.clip(); boya(sirRenk, piş); g.restore(); }
  g.fillStyle = "#2b1710"; g.beginPath(); g.ellipse(x, s(N - 1), r[N - 1] * u * .95, r[N - 1] * u * .17, 0, 0, 7); g.fill();
}
// --- parmak: yatay sürükleme yarıçapı değiştirir
let tut = null;
function yer(e) { const b = kap.getBoundingClientRect(); if (!ren) { const q = iki(); return (q.y - e.clientY + b.top) / q.u; } const k = (e.clientY - b.top) / b.height * 2 - 1; // ışını eksen düzleminde kes
  const tan = Math.tan(kam.fov * Math.PI / 360), dy = -k * tan, y0 = kam.position.y, bak = W / H < .9 ? .75 : 1.12, aci = Math.atan2(bak - y0, kam.position.z) + Math.atan(dy); return y0 + Math.tan(aci) * kam.position.z; }
alan.addEventListener("pointerdown", e => { if (e.target.closest("button,input,a,label")) return; const y = yer(e); if (y < -.3 || y > hBoy + .5) return; const orta = W / 2 + (W / H < .9 ? 0 : W * .12), b = alan.getBoundingClientRect(); tut = { x: e.clientX, yon: e.clientX - b.left < orta ? -1 : 1 }; alan.classList.add("tutuyor"); cig(); });
addEventListener("pointermove", e => {
  if (!tut) return; const dx = (e.clientX - tut.x) * tut.yon * (W / H < .9 ? 2.6 / W : 4.6 / W) * (W / H < .9 ? 1.5 : 1); tut.x = e.clientX; const m = Math.min(1, Math.max(0, yer(e) / hBoy)) * (N - 1);
  for (let i = 0; i < N; i++) { const g = Math.exp(-Math.pow((i - m) / (N * .13), 2)); hedef[i] = Math.min(1.66, Math.max(.2, hedef[i] + dx * g)); } bicim(); yazdir();
});
const birak = () => { tut = null; alan.classList.remove("tutuyor"); }; addEventListener("pointerup", birak); addEventListener("pointercancel", birak);
// --- düğmeler
function cig() { if (!sir) return; sir = null; hPiş = 0; renkle("#d3cbe6", "#261a2c"); sirDugme(); }
function renkle(z, y) { document.body.style.setProperty("--zemin", z); document.body.style.setProperty("--yazi", y); }
function sirDugme() { document.querySelectorAll("[data-sir]").forEach(b => b.setAttribute("aria-pressed", b.dataset.sir === sir)); }
document.querySelectorAll("[data-kap]").forEach(b => b.addEventListener("click", () => { hedef = hedef.map((_, i) => HAZIR[b.dataset.kap](i / (N - 1))); hBoy = BOY[b.dataset.kap]; $("#boy").value = hBoy; bicim(b.dataset.kap); yazdir(); }));
function bicim(k) { document.querySelectorAll("[data-kap]").forEach(b => b.setAttribute("aria-pressed", b.dataset.kap === k)); }
$("#boy").addEventListener("input", e => { hBoy = +e.target.value; yazdir(); });
document.querySelectorAll("[data-sir]").forEach(b => b.addEventListener("click", () => { sir = b.dataset.sir; const s = SIR[sir]; sirRenk = new Color(s.r); piş = 0; hPiş = 1; kor = az ? 0 : 1; renkle(s.z, s.y); sirDugme(); }));
document.querySelectorAll("[data-gel]").forEach(b => b.addEventListener("click", () => { const o = olculer(); window.ornekMesaj(`Merhaba, ${b.dataset.gel} için gelmek istiyorum. Çarkta şunu yaptım: ağzı ${o[0]}, karnı ${o[1]}, boyu ${o[2]}${sir ? ", sırı " + $(`[data-sir="${sir}"]`).textContent.toLocaleLowerCase("tr") : ""}.`); }));
new IntersectionObserver(e => { gor = e[0].isIntersecting; }).observe(alan); addEventListener("resize", olc); olc(); yazdir(); requestAnimationFrame(ciz);
