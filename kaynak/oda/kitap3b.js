/* Raftan gelen gerçek kitap: sırtı raftaki görüntünün kendisidir; kitap öne çıkar, döner, kapağı açılır, yaprakları kıvrılarak düşer.
   kur(kap, { doku }) -> { ac(b, bitince), kapat(bitince), atla(), sur(x,y) }   b: { yer: DOMRect, sirt: tuval, kapak: tuval, sayfa: tuval, sol: tuval, ic, tek } */
import { WebGLRenderer, Scene, PerspectiveCamera, Mesh, Group, BufferGeometry, BufferAttribute, MeshPhysicalMaterial, MeshBasicMaterial, ShadowMaterial, PlaneGeometry, BoxGeometry, SphereGeometry, Color, DirectionalLight, PMREMGenerator, CanvasTexture, SRGBColorSpace, VSMShadowMap, DoubleSide, NoToneMapping } from "three";
const R = (h) => { const n = parseInt(h.slice(1), 16), f = (v) => (v /= 255) <= .04045 ? v / 12.92 : ((v + .055) / 1.055) ** 2.4; return new Color().setRGB(f(n >> 16), f((n >> 8) & 255), f(n & 255)); };
const kis = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), yum = (t) => t * t * (3 - 2 * t), PI = Math.PI, ara = (a, b, t) => a + (b - a) * t, dilim = (t, a, b) => yum(kis((t - a) / (b - a)));
function studyo(cizer) {
  const S = new Scene(), kutu = (x, y, z, w, h, c, g) => { const m = new Mesh(new PlaneGeometry(w, h), new MeshBasicMaterial({ color: R(c).multiplyScalar(g), side: DoubleSide })); m.position.set(x, y, z); m.lookAt(0, 0, 0); S.add(m); };
  S.add(new Mesh(new SphereGeometry(20, 24, 12), new MeshBasicMaterial({ color: R("#4a3028"), side: DoubleSide }))); kutu(-6, 5, 5, 5, 6, "#ffe6c4", 5); kutu(6, 4, 3, 2, 7, "#ffcf9c", 4); kutu(0, 9, 0, 9, 3, "#fff0dc", 3); kutu(0, -6, 0, 16, 16, "#3a161c", 1); kutu(-2, 2, 10, 8, 5, "#ffeed4", 1.6);
  const p = new PMREMGenerator(cizer), t = p.fromScene(S, .04).texture; p.dispose(); return t;
}
function izgara(ny, nx, f, uv) {                                         // (ny+1)x(nx+1) nokta; normali three hesaplar
  const P = new Float32Array((ny + 1) * (nx + 1) * 3), U = new Float32Array((ny + 1) * (nx + 1) * 2), I = []; let k = 0;
  for (let j = 0; j <= ny; j++) for (let i = 0; i <= nx; i++, k++) { P.set(f(i / nx, j / ny), 3 * k); U.set(uv(i / nx, j / ny), 2 * k); if (i < nx && j < ny) I.push(k, k + 1, k + nx + 1, k + 1, k + nx + 2, k + nx + 1); }
  const g = new BufferGeometry(); g.setAttribute("position", new BufferAttribute(P, 3)); g.setAttribute("uv", new BufferAttribute(U, 2)); g.setIndex(I); g.computeVertexNormals(); return g;
}
const kabar = (u) => .030 * (1 - Math.exp(-13 * u)) * (1 - .55 * Math.pow(u, 1.6));          // açık sayfanın sırttan kabarması
const DER = .68, KB = .011, PAY = .013;                                  // cildin boyuna oranla: derinlik, kapak kalınlığı, kapağın sayfadan taşması
export function kur(kap) {
  const cizer = new WebGLRenderer({ antialias: true, alpha: true, powerPreference: "high-performance" }); cizer.toneMapping = NoToneMapping; cizer.localClippingEnabled = true; cizer.shadowMap.enabled = true; cizer.shadowMap.type = VSMShadowMap; kap.append(cizer.domElement);
  const S = new Scene(), K = new PerspectiveCamera(26, 1, 10, 9000), L = new DirectionalLight(R("#fff0dc"), 1.9); S.environment = studyo(cizer); S.environmentIntensity = .78; L.castShadow = true; L.shadow.mapSize.setScalar(matchMedia("(pointer: coarse)").matches ? 1024 : 2048); L.shadow.radius = 14; L.shadow.blurSamples = 20; L.shadow.normalBias = .6; L.shadow.bias = -.0016; S.add(L, L.target);
  const duvar = new Mesh(new PlaneGeometry(1, 1), new ShadowMaterial({ opacity: .5, transparent: true })); duvar.receiveShadow = true; S.add(duvar);
  let en = 0, boy = 0, G = null, B = null, t = 0, yon = 0, son = 0, bit = null, ex = 0, ey = 0, hx = 0, hy = 0, calis = false;
  const doku = (c) => { const x = new CanvasTexture(c); x.colorSpace = SRGBColorSpace; x.anisotropy = 8; return x; }, RAF = { normal: { x: 0, y: 0, z: 1 }, constant: 0 }, MF = (o) => new MeshPhysicalMaterial({ roughness: .55, side: DoubleSide, clippingPlanes: [RAF], ...o });   // RAF: kitap çekilirken rafta kalan kısmı görünmez, komşu ciltlerin arasından çıkar
  function olc() { en = innerWidth; boy = innerHeight; const u = boy / 2 / Math.tan(K.fov * PI / 360); cizer.setPixelRatio(Math.min(devicePixelRatio, en * boy > 1.6e6 ? 1.5 : 2)); cizer.setSize(en, boy, false); K.aspect = en / boy; K.position.z = u; K.updateProjectionMatrix(); duvar.scale.set(en * 1.4, boy * 1.4, 1); duvar.position.z = -30; const m = Math.max(en, boy) * .62; Object.assign(L.shadow.camera, { left: -m, right: m, top: m, bottom: -m, near: Math.max(20, boy * .999 - en * .15), far: boy * 2.72 + en * .15 }); L.shadow.camera.updateProjectionMatrix(); L.position.set(-boy * .55, boy * .95, boy * 1.5); if (B) hedef(); }
  function hedef() {                                                     // açık kitabın son boyu ve yeri
    const alan = boy - 150; if (B.tek) { B.H = Math.min(alan * .92, (en - 44) / DER); B.sx = -DER * B.H / 2; } else { B.H = Math.min(alan * .90, en * .80 / (2 * DER)); B.sx = 0; } B.sy = 40;
  }
  function yap(b) {
    const g = new Group(), w = b.yer.width / b.yer.height, bel = w * .17, bant = [.055, .15, .85, .945], x0 = w / 2, renk = R(b.renk);
    const sirtD = doku(b.sirt), kapD = doku(b.kapak), sayD = doku(b.sayfa), solD = doku(b.sol), deri = MF({ color: renk, roughness: .6, clearcoat: .12 }), icK = MF({ color: R(b.ic), roughness: .8 }), kd = doku(b.kenar), kenar = MF({ map: kd, emissiveMap: kd, emissive: new Color(.34, .30, .24), roughness: .9 });
    const ms = MF({ map: sirtD, emissiveMap: sirtD, emissive: new Color(1, 1, 1), color: new Color(0, 0, 0), roughness: .6 });
    const sirt = new Mesh(izgara(120, 24, (u, v) => { const a = PI * u, q = bant.reduce((s, f) => s + .0075 * Math.exp(-(((v - f) / .0085) ** 4)), 0); return [-(x0 + q * .3) * Math.cos(a), v - .5, (bel + q) * Math.sin(a)]; }, (u, v) => [.5 - .5 * Math.cos(PI * u), v]), ms); g.add(sirt);
    const tahta = (mat) => { const m = new Mesh(new BoxGeometry(KB, 1, DER, 1, 1, 1), mat); m.position.z = -DER / 2; return m; };
    const mk = MF({ map: kapD, bumpMap: kapD, bumpScale: 1.1, roughness: .5, clearcoat: .22, clearcoatRoughness: .35 }), arka = tahta([deri, deri, deri, deri, deri, deri]); arka.position.x = -x0 + KB / 2; g.add(arka);
    const on = new Group(), onT = tahta([mk, icK, deri, deri, deri, deri]); on.position.x = x0 - KB / 2; on.add(onT); g.add(on);
    { const uv = onT.geometry.attributes.uv; for (let i = 0; i < 4; i++) uv.setXY(i, i % 2 ? .985 : .015, i < 2 ? .982 : .018); }
    const kal = w - 2 * KB - .002, blok = new Mesh(new BoxGeometry(kal, 1 - 2 * PAY, DER - PAY - .004), [MF({ map: sayD, roughness: .92 }), kenar, kenar, kenar, kenar, kenar]); blok.position.set(0, 0, -(DER - PAY) / 2 - .002); g.add(blok);
    const st = new Mesh(izgara(1, 18, (u, v) => [0, 0, 0], (u, v) => [u, v]), MF({ map: sayD, roughness: .92 })), et1 = new Mesh(izgara(1, 18, () => [0, 0, 0], (u, v) => [u, v]), kenar), et2 = new Mesh(izgara(1, 18, () => [0, 0, 0], (u, v) => [u, v]), kenar); g.add(st, et1, et2);
    const yap2 = [], YN = 4, NS = 18, sw = DER - PAY - .006, kg = MF({ map: doku(b.bos), roughness: .92 }), sl = MF({ map: solD, roughness: .92 });
    for (let i = 0; i < YN; i++) { const m = new Mesh(izgara(1, NS, (u, v) => [0, (v - .5) * (1 - 2 * PAY), -u * sw], (u, v) => [i === YN - 1 ? u : u, v]), i === YN - 1 ? sl : kg); m.castShadow = m.receiveShadow = true; m.position.set(kal / 2 + .0012 - i * .0004, 0, -.002); g.add(m); yap2.push(m); }
    g.traverse((m) => { if (m.isMesh) m.castShadow = m.receiveShadow = true; }); Object.assign(g.userData, { on, ms, st, et1, et2, yap: yap2, w, kal, sw, NS, renk }); return g;
  }
  function yaprak(m, p, sira, kal) {                                       // p 0 sağda, 1 solda; uç kısmı geriden gelir
    const P = m.geometry.attributes.position, N = 18, ds = 1 / N, top = 1 - 2 * PAY; let x = 0, z = 0; const A = (s) => { const L = .55; return PI * .985 * yum(kis(p * (1 + L) - L * s)); };
    for (let i = 0; i <= N; i++) { if (i) { const a = A((i - .5) * ds), l = m.parent.userData.sw * ds; x += Math.sin(a) * l; z += -Math.cos(a) * l; } for (let j = 0; j < 2; j++) P.setXYZ(j * (N + 1) + i, x + kis(p * 1.6 - .6) * (KB + .0035) + p * sira * .0009 + kabar(i * ds) * kis(p * 3 - 2), (j - .5) * top, z); } P.needsUpdate = true; m.geometry.computeVertexNormals();
  }
  function yuzler(u, a, b) {                                             // sağdaki açık sayfa kabarır; alt kenarda kâğıt kalınlığı
    const y0 = .5 - PAY, bas = u.kal / 2 + .0006, ser = (m, f) => { const P = m.geometry.attributes.position; for (let i = 0; i <= 18; i++) for (let j = 0; j < 2; j++) P.setXYZ(j * 19 + i, ...f(i / 18, j)); P.needsUpdate = true; m.geometry.computeVertexNormals(); };
    ser(u.st, (q, j) => [bas + kabar(q) * a, (j - .5) * 2 * y0, -.002 - q * u.sw]); ser(u.et1, (q, j) => [bas + kabar(q) * a * j, -y0, -.002 - q * u.sw]); ser(u.et2, (q, j) => [bas + (KB + .002 + kabar(q)) * b * j, -y0, .002 + q * u.sw]); u.et2.visible = b > .02;
  }
  function koy() {
    const Y = B.yer, u = G.userData, h0 = Y.height, cx = Y.left + Y.width / 2 - en / 2, cy = boy / 2 - Y.top - h0 / 2, T = t;
    const cik = dilim(T, 0, .26), don = dilim(T, .17, .56), git = dilim(T, .10, .58), ac = dilim(T, .52, .86), kay = dilim(T, .50, .86), H = ara(h0, B.H, git), d = DER * H;
    const aci = -PI / 2 * don; G.scale.setScalar(H); G.rotation.set(.10 * Math.sin(PI * kis(cik * 1.0)) * (1 - don) + hy * don * .10 - .20 * ac, aci + .30 * don * (1 - ac) + hx * .12 * don, 0);
    const mx = ara(-d / 2, B.sx, kay), sag = don * mx; G.position.set(ara(cx, 0, git) + sag, ara(cy, B.sy, git) + 14 * Math.sin(PI * git), ara(-u.w * .17 * h0, 0, cik) + d * .55 * cik * (1 - git) + 40 * git);
    u.on.rotation.y = -PI * .985 * ac; u.on.position.x = u.w / 2 - KB / 2 + ac * .002; u.yap.forEach((m, i) => yaprak(m, dilim(T, .60 + i * .045, .88 + i * .04), i, u.kal)); yuzler(u, ac, dilim(T, .86, 1));
    RAF.constant = u.w * .17 * h0 + 1 + d * 1.6 * dilim(T, .10, .27); u.ms.color.setRGB(don * .60, don * .62, don * .66); u.ms.specularIntensity = don; u.ms.emissiveIntensity = .08 + .92 * (1 - don) ** 1.5; duvar.material.opacity = .5 * dilim(T, .02, .3); duvar.position.z = -Math.max(30, Math.min(RAF.constant, d * Math.cos(G.rotation.y) + u.w * H * .5 - G.position.z + 12));   // gölge düzlemi hep kitabın arkasında kalır
  }
  function kare(z) { if (!calis) return; const dt = Math.min(.05, (z - son) / 1000 || 0); son = z; hx += (ex - hx) * Math.min(1, dt * 5); hy += (ey - hy) * Math.min(1, dt * 5); if (yon) { t = kis(t + yon * dt / (yon > 0 ? 2.35 : 1.35)); if ((yon > 0 && t >= 1) || (yon < 0 && t <= 0)) { yon = 0; const f = bit; bit = null; koy(); cizer.render(S, K); f && f(); if (!calis) return; } } koy(); cizer.render(S, K); requestAnimationFrame(kare); }
  const sil = () => { if (!G) return; S.remove(G); G.traverse((m) => { if (m.isMesh) { m.geometry.dispose(); [].concat(m.material).forEach((q) => { q.map && q.map.dispose(); q.dispose(); }); } }); G = null; };
  addEventListener("resize", () => { if (calis) olc(); });
  return {
    ac(b, f, hemen) { sil(); B = b; olc(); G = yap(b); S.add(G); t = hemen ? 1 : 0; yon = hemen ? 0 : 1; bit = f; koy(); cizer.render(S, K); calis = true; son = performance.now(); requestAnimationFrame(kare); if (hemen) { bit = null; f && f(); } },
    kapat(f) { yon = -1; bit = () => { calis = false; cizer.clear(); sil(); f && f(); }; }, atla() { if (yon > 0) t = Math.max(t, .999); }, dur() { calis = false; sil(); }, sur(x, y) { ex = x; ey = y; }, yer(r) { if (B) B.yer = r; },
    sayfa() { if (!G) return null; const H = B.H; return { x: en / 2 + (B.tek ? B.sx : B.sx), y: boy / 2 - B.sy - H / 2, w: DER * H, h: H }; }, tuval: cizer.domElement
  };
}
