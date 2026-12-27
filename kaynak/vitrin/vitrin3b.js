/* VİTRUDİO 3B vitrin: elle çevrilen, yaklaşılan, parçalarına ayrılan eserler. Modeller kaynak/vitrin/eser.py ile Blender'da kuruldu.
   kur(kap, { kok, eserler, tam }) -> { ac(ad), gorunus(i), ayir(bool), yakin(oran), bak(not), dur(), basla(), tuval } */
import { WebGLRenderer, Scene, PerspectiveCamera, Mesh, Group, BufferGeometry, BufferAttribute, MeshPhysicalMaterial, MeshBasicMaterial, CylinderGeometry, LatheGeometry, PlaneGeometry, SphereGeometry, Vector2, Vector3, Color, DirectionalLight, PMREMGenerator, Texture, SRGBColorSpace, AgXToneMapping, PCFSoftShadowMap, DoubleSide, LinearMipmapLinearFilter, Quaternion, Box3 } from "three";
/* Kampüs sahnesiyle aynı three parçasını paylaşır; o sahne renk yönetimini kapattığı için renkler burada elle doğrusala çevrilir. */
const R = (h) => { const n = parseInt(h.slice(1), 16), f = (v) => (v /= 255) <= .04045 ? v / 12.92 : ((v + .055) / 1.055) ** 2.4; return new Color().setRGB(f(n >> 16), f((n >> 8) & 255), f(n & 255)); };
const kis = (x, a, b) => Math.min(b, Math.max(a, x)), yum = (t) => t * t * (3 - 2 * t), TAU = Math.PI * 2;

/* Blender'dan gelen paket (eser.py, paketle): fark ve bayt düzlemlerinden geri çözülür */
async function paket(yol) {
  const y = await fetch(yol); if (!y.ok) throw new Error(yol + " " + y.status); let a = await y.arrayBuffer(); const b = new Uint8Array(a, 0, 2);
  if (b[0] === 31 && b[1] === 139) a = await new Response(new Blob([a]).stream().pipeThrough(new DecompressionStream("gzip"))).arrayBuffer();
  const n = new DataView(a).getUint32(0, true), j = JSON.parse(new TextDecoder().decode(new Uint8Array(a, 4, n))), B = new Uint8Array(a, 4 + n); let k = 0;
  const oku = (m, bt, T) => { const d = new T(m); let o = 0; if (bt === 1) { for (let i = 0; i < m; i++) d[i] = o = o + B[k + i]; } else for (let i = 0; i < m; i++) { let z = 0; for (let q = 0; q < bt; q++) z |= B[k + q * m + i] << (8 * q); o += (z >>> 1) ^ -(z & 1); d[i] = o = bt === 2 ? o & 65535 : o; } k += m * bt; return d; };
  for (const p of j.p) {
    const x = oku(p.n, 2, Int32Array), yy = oku(p.n, 2, Int32Array), z = oku(p.n, 2, Int32Array), nx = oku(p.n, 1, Int8Array), ny = oku(p.n, 1, Int8Array), ao = oku(p.n, 1, Uint8Array), P = new Float32Array(p.n * 3), N = new Float32Array(p.n * 3), s = 1 / 65535;
    for (let i = 0; i < p.n; i++) {                                   // Blender (z yukarı) -> three (y yukarı); boyu 1'e indirilir
      P[3 * i] = x[i] * s + (j.mn[0] + 0) / j.ol; P[3 * i + 1] = z[i] * s; P[3 * i + 2] = -(yy[i] * s + j.mn[1] / j.ol); let a1 = nx[i] / 127, b1 = ny[i] / 127, c = 1 - Math.abs(a1) - Math.abs(b1); if (c < 0) { const t = a1; a1 = (1 - Math.abs(b1)) * (t >= 0 ? 1 : -1); b1 = (1 - Math.abs(t)) * (b1 >= 0 ? 1 : -1); }
      const l = Math.hypot(a1, b1, c) || 1; N[3 * i] = a1 / l; N[3 * i + 1] = c / l; N[3 * i + 2] = -b1 / l;
    }
    const g = new BufferGeometry(); g.setAttribute("position", new BufferAttribute(P, 3)); g.setAttribute("normal", new BufferAttribute(N, 3)); g.setAttribute("ao", new BufferAttribute(ao, 1, true));
    if (p.uv) { const u = oku(p.n, 2, Int32Array), v = oku(p.n, 2, Int32Array), U = new Float32Array(p.n * 2); for (let i = 0; i < p.n; i++) { U[2 * i] = u[i] * s; U[2 * i + 1] = v[i] * s; } g.setAttribute("uv", new BufferAttribute(U, 2)); }
    g.setIndex(new BufferAttribute(p.n > 65535 ? new Uint32Array(oku(p.i, 3, Int32Array)) : new Uint16Array(oku(p.i, 3, Int32Array)), 1)); p.g = g;
  }
  return j;
}

/* Malzemeler: renk, metal, pürüz, çukurlardaki koyuluk (kir) ve desen (1 mermer damarı, 2 traverten, 3 ahşap, 4 dövme metal) */
const RECETE = {
  pirinc: { c: "#dcae55", m: 1, r: .25, k: "#4a3010", d: 4 }, bakir: { c: "#cc7a50", m: 1, r: .30, k: "#2a1008", d: 4 }, gumus: { c: "#d6d4cf", m: 1, r: .22, k: "#17161a", d: 4 }, altin: { c: "#f0c668", m: 1, r: .18, k: "#4a2c0a", d: 4 }, bronz: { c: "#8a6440", m: 1, r: .40, k: "#24463c", d: 4 }, celik: { c: "#4a4744", m: 1, r: .34, k: "#0c0a0a", d: 4 },
  mermer: { c: "#ece6da", m: 0, r: .34, k: "#8a7460", d: 1, e: "#9a8f86" }, traverten: { c: "#d9bf98", m: 0, r: .62, k: "#6e4a2c", d: 2, e: "#b08a5c" }, porfir: { c: "#470d17", m: 0, r: .24, k: "#240608", d: 1, e: "#8a564d" }, kum: { c: "#dcc7a2", m: 0, r: .7, k: "#6a4c30", d: 2, e: "#c2a070" },
  ceviz: { c: "#6b3a1e", m: 0, r: .30, k: "#1c0a04", d: 3, e: "#2e140a", l: .6 }, gurgen: { c: "#a4713c", m: 0, r: .42, k: "#5a3516", d: 3, e: "#7a4a22", l: .3 }, abanoz: { c: "#1d1310", m: 0, r: .26, k: "#050302", d: 3, e: "#0b0605", l: .7 },
  kaide: { c: "#14090c", m: 0, r: .3, k: "#050203", d: 1, e: "#54342f" },
  mine: { c: "#f1e8d6", m: 0, r: .22, k: "#8c7a60", l: .8 }, gece: { c: "#191114", m: 0, r: .2, k: "#000000", l: .9 }, bordo: { c: "#38050f", m: 0, r: .3, k: "#1c0207", l: .5 }, murekkep: { c: "#1a0e0c", m: 0, r: .5, k: "#000000" }, yaldiz: { c: "#d9ac56", m: 1, r: .3, k: "#6a4414" }, yakut: { c: "#8a0a20", m: 0, r: .06, k: "#300008", l: 1 }, kursun: { c: "#3a3a3e", m: .6, r: .5, k: "#121214", d: 4 }, pencere: { c: "#1a0f0c", m: 0, r: .12, k: "#000000", l: 1 }, isikli: { c: "#1a0f0c", m: 0, r: .4, k: "#000000", isi: "#ffb860" }
};
const GURULTU = `varying vec3 vY; varying float vAo; uniform vec3 kir,ikinci; uniform float olc;
float hs(vec3 p){p=fract(p*.3183099+.1);p*=17.;return fract(p.x*p.y*p.z*(p.x+p.y+p.z));}
float gu(vec3 x){vec3 i=floor(x),f=fract(x);f=f*f*(3.-2.*f);return mix(mix(mix(hs(i),hs(i+vec3(1,0,0)),f.x),mix(hs(i+vec3(0,1,0)),hs(i+vec3(1,1,0)),f.x),f.y),mix(mix(hs(i+vec3(0,0,1)),hs(i+vec3(1,0,1)),f.x),mix(hs(i+vec3(0,1,1)),hs(i+vec3(1,1,1)),f.x),f.y),f.z);}
float fb(vec3 p){return .5*gu(p)+.25*gu(p*2.03+7.)+.125*gu(p*4.1+3.)+.0625*gu(p*8.3);}
`;
function malzeme(ad) {
  const q = RECETE[ad], M = new MeshPhysicalMaterial({ color: R(q.c), metalness: q.m, roughness: q.r, clearcoat: q.l || 0, clearcoatRoughness: .12, side: DoubleSide, envMapIntensity: q.m ? 1.35 : .95 }); if (q.isi) { M.emissive = R(q.isi); M.emissiveIntensity = 1.1; }
  const U = { kir: { value: R(q.k) }, ikinci: { value: R(q.e || q.c) }, olc: { value: 1 } };
  M.onBeforeCompile = (s) => {
    Object.assign(s.uniforms, U); s.vertexShader = s.vertexShader.replace("#include <common>", "#include <common>\nattribute float ao; varying vec3 vY; varying float vAo;").replace("#include <begin_vertex>", "#include <begin_vertex>\nvY=position; vAo=ao;");
    const desen = { 1: "vec3 w=vY*2.2+vec3(fb(vY*3.),fb(vY*3.+9.),fb(vY*3.+4.))*2.6; float v=1.-abs(2.*fb(w)-.94); v=smoothstep(.80,1.,v)*(.35+.65*gu(vY*5.)); diffuseColor.rgb=mix(diffuseColor.rgb*(.93+.12*fb(vY*4.)),ikinci,v*.75);",
      2: "float v=fb(vec3(vY.x*2.5,vY.y*26.,vY.z*2.5)); float g=smoothstep(.62,.72,fb(vec3(vY.x*20.,vY.y*70.,vY.z*20.))); diffuseColor.rgb=mix(diffuseColor.rgb,ikinci,smoothstep(.3,.65,v)*.75)*(1.-g*.55);",
      3: "vec3 w=vY*vec3(3.,1.,3.); float h=length(vY.xz*vec2(1.,.6)+.35+.05*fb(vY*3.))*34.+fb(w*4.)*3.; float v=.5+.5*sin(h); v=v*.55+.45*gu(vec3(vY.x*90.,vY.y*6.,vY.z*90.)); diffuseColor.rgb=mix(diffuseColor.rgb,ikinci,v*.8);",
      4: "float v=fb(vY*9.); diffuseColor.rgb*=.93+.13*v;" }[q.d] || "";
    s.fragmentShader = s.fragmentShader.replace("#include <common>", "#include <common>\n" + GURULTU).replace("#include <color_fragment>", `#include <color_fragment>\n{${desen} diffuseColor.rgb=mix(kir,diffuseColor.rgb,smoothstep(.02,.62,vAo));}`)
      .replace("#include <roughnessmap_fragment>", `#include <roughnessmap_fragment>\nroughnessFactor=clamp(roughnessFactor*(${q.d === 4 ? ".80+.42*fb(vY*26.)+.22*smoothstep(.5,.75,fb(vY*7.+3.))" : ".85+.35*fb(vY*12.)"})+(1.-vAo)*.25,.04,1.);`)
      .replace("#include <aomap_fragment>", "#include <aomap_fragment>\nreflectedLight.indirectDiffuse*=vAo; reflectedLight.indirectSpecular*=mix(vAo,1.,.15);\n#ifdef USE_CLEARCOAT\nclearcoatSpecularIndirect*=mix(vAo,1.,.2);\n#endif");
  }; M.customProgramCacheKey = () => "v" + (q.d || 0) + (q.l ? "l" : ""); return M;
}
function studyo(cizer) {                                             // yansıyan ışıklar: yumuşak kutular, sıcak pencere, altta bordo zemin
  const S = new Scene(), kutu = (x, y, z, w, h, c, g) => { const m = new Mesh(new PlaneGeometry(w, h), new MeshBasicMaterial({ color: R(c).multiplyScalar(g), side: DoubleSide })); m.position.set(x, y, z); m.lookAt(0, 0, 0); S.add(m); };
  const k = new Mesh(new SphereGeometry(20, 32, 16), new MeshBasicMaterial({ color: R("#2e1a1c"), side: DoubleSide })); S.add(k);
  kutu(-6, 5, 4, 6, 7, "#fff0da", 10); kutu(7, 3, 2, 1.6, 8, "#ffd2a0", 10); kutu(0, 9, -1, 9, 2.4, "#fff0dc", 7); kutu(5, 4, -7, 4, 5, "#ffb488", 5); kutu(-8, 1, -5, 2, 7, "#ff9a7a", 3.4); kutu(0, -6, 0, 16, 16, "#3a161c", 1.4); kutu(1, 1, 10, 7, .7, "#fff2e0", 4); kutu(-4, 5, 8, 7, 3.4, "#ffeed4", 5.2); kutu(5, -1.5, 9, 3, 5, "#ffcfa4", 1.1);
  const p = new PMREMGenerator(cizer), t = p.fromScene(S, .035).texture; p.dispose(); return t;
}

export async function kur(kap, { kok = "", surum = "", eserler, tam = false, sakin = false, hafif = false, isaret = () => {}, oynadi = () => {} }) {
  const cizer = new WebGLRenderer({ antialias: true, alpha: true, powerPreference: "high-performance" }); cizer.toneMapping = AgXToneMapping; cizer.toneMappingExposure = 1.42; cizer.shadowMap.enabled = true; cizer.shadowMap.type = PCFSoftShadowMap; cizer.shadowMap.autoUpdate = false;
  const tuval = cizer.domElement, S = new Scene(), K = new PerspectiveCamera(22, 1, .05, 60), sr = surum ? "?v=" + surum : ""; S.environment = studyo(cizer); kap.append(tuval);
  const L = new DirectionalLight(R("#ffe0b8"), 2.1); L.position.set(-1.6, 3.2, 1.9); L.target.position.set(0, .4, 0); L.castShadow = true; L.shadow.mapSize.setScalar(hafif ? 1024 : 2048); L.shadow.radius = 7; L.shadow.bias = -.0004; L.shadow.normalBias = .004; Object.assign(L.shadow.camera, { left: -1.1, right: 1.1, top: 1.3, bottom: -1.1, near: 1, far: 7 }); S.add(L, L.target);
  const masa = new Group(), mm = malzeme("kaide"), my = malzeme("pirinc"), dolu = (g) => { g.setAttribute("ao", new BufferAttribute(new Float32Array(g.attributes.position.count).fill(1), 1)); return g; };
  const kaide = new Mesh(dolu(new LatheGeometry([[0, 0], [.70, 0], [.715, -.012], [.715, -.05], [.70, -.062], [.70, -.075], [.76, -.085], [.775, -.10], [.775, -.17], [0, -.17]].map(([x, y]) => new Vector2(x, y)), 128)), mm), halka = new Mesh(dolu(new LatheGeometry([[.7005, -.0625], [.708, -.064], [.708, -.073], [.7005, -.0745]].map(([x, y]) => new Vector2(x, y)), 128)), my); kaide.receiveShadow = true; masa.add(kaide, halka); S.add(masa);
  const ip = new Mesh(dolu(new CylinderGeometry(.0035, .0035, 6, 8)), malzeme("murekkep")); S.add(ip);
  const don = new Group(); S.add(don); const hazir = {}, dokular = {}, mal = {}; const M = (ad) => mal[ad] || (mal[ad] = malzeme(ad));
  let E = null, ad = "", ga = 0, gb = 0, ac = 0, acH = 0, gun = -1, dirty = true, gor = true, calis = false, son = 0, bekle = 0;
  const c = { az: .5, el: .14, uz: 1, x: 0, y: 0, z: 0 }, h = { ...c }, ilk = { ...c }; let hiz = 0, sal = null, salK = 0, oto = !sakin, en = 1, boy = 1;

  const doku = (yol) => dokular[yol] || (dokular[yol] = fetch(kok + yol + sr).then((r) => r.blob()).then((b) => createImageBitmap(b, { imageOrientation: "flipY" })).then((g) => { const t = new Texture(g); t.flipY = false; t.colorSpace = SRGBColorSpace; t.anisotropy = 8; t.minFilter = LinearMipmapLinearFilter; t.needsUpdate = true; return t; }));
  async function yukle(a) {
    if (hazir[a]) return hazir[a]; const e = eserler[a]; return (hazir[a] = (async () => {
      const j = await paket(kok + a + ".bin" + sr), g = new Group(), par = {}; for (const p of j.p) { const m = new Mesh(p.g, M("mermer")); m.castShadow = p.m !== "cam"; m.receiveShadow = p.m !== "cam"; m.userData.m = p.m; if (!par[p.ad]) { par[p.ad] = new Group(); g.add(par[p.ad]); } par[p.ad].add(m); }
      const b = j.boy.map((x) => x / j.ol), o = e.olcek || 1; g.scale.setScalar(o); const kt = {}; for (const q in par) { par[q].updateMatrixWorld(true); kt[q] = new Box3().setFromObject(par[q]); } g.userData = { par, kt, mk: j.mk || {}, boy: b[1 + 1] * o, en: Math.hypot(b[0], b[1]) * o, duz: b[0] * o }; g.position.y = e.asili ? .20 : 0; return g;
    })());
  }
  async function giydir(g, e, i) {
    const r = e.gorunus[i].m, is = []; g.traverse((m) => { if (!m.isMesh) return; const q = r[m.userData.m] ?? e.gorunus[0].m[m.userData.m];
      if (m.userData.m === "cam") { m.material = mal._cam || (mal._cam = new MeshPhysicalMaterial({ color: R("#ffffff"), metalness: 0, roughness: .03, transparent: true, opacity: .075, envMapIntensity: 2.2, depthWrite: false })); m.renderOrder = 2; return; }
      if (q.endsWith?.(".webp")) { is.push(doku(q).then((t) => { const M2 = mal[q] || (mal[q] = malzeme("mine")); M2.map = t; M2.color.setRGB(1, 1, 1); M2.needsUpdate = true; m.material = M2; })); return; } m.material = M(q); });
    await Promise.all(is); cizer.shadowMap.needsUpdate = dirty = true;
  }
  const mer = () => { const e = eserler[ad]; return E.position.y + E.userData.boy * (e.orta || .5); };
  function sigdir() { const e = eserler[ad], dar = en / boy, t = Math.tan(K.fov * Math.PI / 360), a = .5 * E.userData.boy + (e.asili ? .16 : .13), b = .5 * Math.max(E.userData.en * .93, .4) + .05; return Math.max(a / t, b / (t * Math.min(dar, alan ? alan / boy : 1.6))) * (e.uz || 1.12); }
  async function sec(a, i = 0) {
    const g = await yukle(a), e = eserler[a]; await giydir(g, e, i); gun = i; if (ad === a) return; const once = E; ad = a; E = g; ac = acH = 0; for (const q in donus) delete donus[q]; gece = geceH = kureA = kureH = 0; istGor = false; ist = null; sn = -1; aktif = -1; if (a === "cepsaati") saat(0); ayarla();
    if (once) don.remove(once); don.add(g); ip.visible = !!e.asili; if (e.asili) ip.position.y = g.position.y + g.userData.boy + 3 - (e.ip || .006);
    masa.scale.setScalar(kis(g.userData.en * .74, .5, .94)); Object.assign(h, { az: e.az ?? .5, el: e.el ?? .12, uz: 1, x: 0, y: 0, z: 0 }); Object.assign(ilk, h); if (once && !sakin) { c.az = h.az - 1.5; c.uz = 1.25; } else Object.assign(c, h); hiz = 0; bekle = performance.now() + 2500; cizer.shadowMap.needsUpdate = dirty = true;
  }
  /* parçaların yeri: ayrılma kaydırması ve kendi ekseninde dönüş */
  const donus = {}, ek0 = new Vector3(0, 0, 1), dq = new Quaternion(), dv = new Vector3(), dm = new Vector3(), EG = 23.44 * Math.PI / 180, eksen = new Vector3(Math.sin(EG), Math.cos(EG), 0);
  function ayarla() {
    if (!E) return; const A = eserler[ad].ayir || {}, sira = [...new Set(Object.values(A).map(String))];
    for (const p in E.userData.par) {
      const v = A[p] || [0, 0, 0], n = sira.indexOf(String(v)) / Math.max(1, sira.length), t = yum(kis(ac * 1.45 - n * .45, 0, 1)), g = E.userData.par[p], a = donus[p] || 0; g.position.set(v[0] * t, v[1] * t, v[2] * t);
      if (a) { const m = E.userData.mk[p]; if (p === "kure") E.userData.kt.kure.getCenter(dm); else m ? dm.set(m[0], m[1], 0) : dm.set(0, 0, 0); dq.setFromAxisAngle(p === "kure" ? eksen : ek0, a); g.quaternion.copy(dq); g.position.add(dm).sub(dv.copy(dm).applyQuaternion(dq)); } else g.quaternion.identity();
      if (p === eserler[ad].ipP) ip.position.z = v[2] * t * E.scale.z;
    }
    cizer.shadowMap.needsUpdate = true;
  }
  /* canlı parçalar: saat şimdiyi gösterir, çarklar kasa açıkken döner, küre İstanbul'u bulur */
  let gece = 0, geceH = 0, kureA = 0, kureH = 0, ist = null, istGor = false, sn = -1, carkA = 0, aktif = -1, alan = 0, isO = 0;
  function saat(dt) {
    const z = new Date(), s = z.getSeconds(); let f = false; if (s !== sn) { sn = s; f = true; const D = z.getMinutes() + s / 60, r = (x) => -x * Math.PI / 180; donus.akrep = r((z.getHours() % 12) * 30 + D / 2 - 305); donus.yelkovan = r(D * 6 - 48); donus.saniye = r(s * 6 - 150); }
    if (ac > .05 && !sakin) { carkA += dt * .55; donus.cark1 = carkA; donus.cark2 = -carkA * 60 / 40; donus.cark3 = carkA * 60 / 34; donus.cark4 = -carkA * 60 / 30; donus.denge = Math.sin(performance.now() / 1000 * 8) * .9; f = true; } return f;
  }
  function istBul() {                                                  // haritadaki yerinden (uv) küre üstündeki noktayı bulur
    const g = E.userData.par.kure.children[0].geometry, u = g.attributes.uv, p = g.attributes.position; let en1 = 9; ist = new Vector3(); const U = (28.98 + 180) / 360, W = (41.01 + 90) / 180; for (let i = 0; i < u.count; i++) { const q = (u.getX(i) - U) ** 2 + (u.getY(i) - W) ** 2; if (q < en1) { en1 = q; ist.fromBufferAttribute(p, i); } }
    E.userData.kt.kure.getCenter(dm); const r = dv.copy(ist).sub(dm), a = new Vector3(); let iyi = -9, ac0 = 0; for (let i = 0; i < 360; i++) { a.copy(r).applyAxisAngle(eksen, i * Math.PI / 180); if (a.z > iyi) { iyi = a.z; ac0 = i * Math.PI / 180; } } return ac0;
  }

  /* el: yana sürükle döndür, yukarı aşağı eğ (küçük ekranda sayfa kaysın diye yalnız tam ekranda), iki parmak yaklaştır ve kaydır */
  const P = new Map(); let iki = null; tuval.style.touchAction = tam ? "none" : "pan-y"; tuval.style.cursor = "grab";
  const el = (e) => { oto = false; bekle = performance.now() + 9000; oynadi(e); };
  tuval.addEventListener("pointerdown", (e) => { P.set(e.pointerId, [e.clientX, e.clientY]); tuval.setPointerCapture(e.pointerId); tuval.style.cursor = "grabbing"; iki = null; hiz = 0; });
  tuval.addEventListener("pointermove", (e) => {
    const p = P.get(e.pointerId); if (!p) return; const dx = e.clientX - p[0], dy = e.clientY - p[1]; P.set(e.pointerId, [e.clientX, e.clientY]);
    if (P.size === 2) { const [a, b] = [...P.values()], u = Math.hypot(a[0] - b[0], a[1] - b[1]), ox = (a[0] + b[0]) / 2, oy = (a[1] + b[1]) / 2; if (iki) { h.uz = kis(h.uz * iki[0] / u, .28, 1.5); kay(ox - iki[1], oy - iki[2]); } iki = [u, ox, oy]; el(1); return; }
    if (e.buttons === 2 || e.shiftKey) kay(dx, dy); else { h.az -= dx * .0085; hiz = -dx * .0085; if (tam || e.pointerType === "mouse") h.el = kis(h.el + dy * .006, -.25, 1.35); } if (Math.abs(dx) + Math.abs(dy) > 1) el(0); dirty = true;
  });
  const kay = (dx, dy) => { const s = uzak() * Math.tan(K.fov * Math.PI / 360) * 2 / boy; h.x = kis(h.x - dx * s, -.7, .7); h.y = kis(h.y + dy * s, -.7, .7); dirty = true; };
  for (const o of ["pointerup", "pointercancel"]) tuval.addEventListener(o, (e) => { P.delete(e.pointerId); iki = null; if (!P.size) { tuval.style.cursor = "grab"; if (o === "pointerup" && !sakin) h.az += hiz * 9; hiz = 0; } });
  tuval.addEventListener("contextmenu", (e) => e.preventDefault());
  tuval.addEventListener("wheel", (e) => { if (!tam && !e.ctrlKey) return; e.preventDefault(); h.uz = kis(h.uz * Math.exp(e.deltaY * .0011), .28, 1.5); el(1); dirty = true; }, { passive: false });
  let taban = 3; const uzak = () => taban * c.uz;
  const olc = () => { en = kap.clientWidth || 1; boy = kap.clientHeight || 1; cizer.setPixelRatio(Math.min(devicePixelRatio || 1, hafif ? 2 : 2, Math.sqrt((hafif ? 2.2e6 : 4.2e6) / (en * boy)))); cizer.setSize(en, boy, false); K.aspect = en / boy; K.updateProjectionMatrix(); dirty = true; }; new ResizeObserver(olc).observe(kap); olc();
  new IntersectionObserver((g) => { gor = g[0].isIntersecting; if (gor) basla(); }).observe(kap);
  const v = new Vector3(), v2 = new Vector3(), sag = new Vector3(), yuk = new Vector3(0, 1, 0);
  function kare(t) {
    if (!calis) return; if (!gor || document.hidden) { calis = false; return; } requestAnimationFrame(kare); const dt = Math.min(.05, (t - son) / 1000 || .016); son = t; if (!E) return;
    if (!sakin && t > bekle && !P.size && h.uz > .9 && acH === 0 && aktif < 0) { const on = Math.round(h.az / TAU) * TAU; if (sal === null) { sal = Math.asin(kis((h.az - on) / .61, -1, 1)); salK = 0; } sal += dt * .42; salK = Math.min(1, salK + dt / 2.5); h.az += (on + .61 * Math.sin(sal) - h.az) * Math.min(1, dt * 1.6 * salK + (salK >= 1 ? .06 : 0)); } else sal = null;
    const k = 1 - Math.exp(-dt * 6.5); let f = 0; for (const q in c) { const d = h[q] - c[q]; f += Math.abs(d); c[q] += d * k; }
    if (Math.abs(acH - ac) > .0004) { ac += Math.sign(acH - ac) * Math.min(Math.abs(acH - ac), dt / 1.5); ayarla(); f = 1; }
    if (ad === "cepsaati" && saat(dt)) { ayarla(); f = 1; }
    if (Math.abs(geceH - gece) > .0005) { gece += (geceH - gece) * (sakin ? 1 : 1 - Math.exp(-dt * 9)); donus.ag = donus.cetvel = -gece * Math.PI / 12; ayarla(); f = 1; }
    if (Math.abs(kureH - kureA) > .0008) { const fk = kureH - kureA; kureA += sakin ? fk : Math.sign(fk) * Math.min(Math.abs(fk), Math.max(.12, Math.min(3.4, Math.abs(fk) * 1.7)) * dt); donus.kure = kureA; ayarla(); f = 1; if (Math.abs(kureH - kureA) <= .0008) istGor = true; }
    if (f < .00006 && !dirty) return; dirty = false; taban = sigdir(); const u = uzak() * (1 + .32 * yum(ac) * (eserler[ad].acUz ?? 1));
    const isA = c.az - .42; S.environmentRotation.y = isA; if (Math.abs(isA - isO) > .012) { isO = isA; L.position.set(-1.6, 3.2, 1.9).applyAxisAngle(yuk, isA); cizer.shadowMap.needsUpdate = true; } v.set(Math.sin(c.az) * Math.cos(c.el), Math.sin(c.el), Math.cos(c.az) * Math.cos(c.el)); sag.crossVectors(yuk, v).normalize(); v2.set(0, mer() + c.z, 0).addScaledVector(sag, c.x); v2.y += c.y + (eserler[ad].acY || 0) * yum(ac); K.position.copy(v2).addScaledVector(v, u); K.lookAt(v2); if (kaydir) K.setViewOffset(en, boy, en * kaydir[0], boy * kaydir[1], en, boy); K.near = u * .1; K.far = u * 6; K.updateProjectionMatrix(); cizer.render(S, K);
    const N = eserler[ad].notlar || [], AD = eserler[ad].ayirAd || {}, bir = boy / (2 * u * Math.tan(K.fov * Math.PI / 360)), li = [], ek = (id, p, o = {}) => { p.project(K); li.push({ id, x: (p.x + 1) / 2 * en, y: (1 - p.y) / 2 * boy, on: false, ...o }); return li[li.length - 1]; }, dunya = (p, q) => { q.updateWorldMatrix(true, false); return p.applyMatrix4(q.matrixWorld); };
    const mx = ek("m", v2.set(0, mer(), 0)), kenar = mx.x + E.userData.en * .5 * bir + 24; li.length = 0; const yatay = !eserler[ad].acY || ad === "yerkure";
    N.forEach((n, i) => { const q = E.userData.par[n.p], on = sag.set(...n.n).normalize().dot(v) > .3; ek("n" + i, dunya(v2.set(...n.y), q), { on: ac < .02 && !istGor && !(n.p === "ag" && geceH > 0 && aktif < 0) && (aktif < 0 ? on && h.uz > .85 : aktif === i), lx: aktif === i ? 0 : kenar }); });
    Object.keys(AD).forEach((p, i) => { const b = E.userData.kt[p], q = E.userData.par[p], g = ac > .82 && acH === 1; b.getCenter(v2); if (yatay) v2.y = b.min.y; else v2.x = Math.max(0, 0); const k = ek("p" + p, dunya(v2, q), { on: g, alt: yatay ? 1 + i % 2 : 0, lx: kenar }); if (!yatay) k.x += b.getSize(sag).x * .5 * bir * .9; });
    if (ad === "usturlap") ek("okuma", dunya(v2.set(.062 / .262, .1 / .262, .03), E.userData.par.cetvel), { on: ac < .02 && v.z > .35 && aktif < 0 && geceH > 0, uste: 1 }); if (ist) ek("ist", dunya(v2.copy(ist), E.userData.par.kure), { on: istGor && ac < .02 && v.z > .2, lx: kenar }); isaret(li);
  }
  let kaydir = null; const basla = () => { if (!calis) { calis = true; son = performance.now(); dirty = true; requestAnimationFrame(kare); } };
  document.addEventListener("visibilitychange", () => { if (!document.hidden) basla(); });
  return { tuval, basla, sec, dur: () => { calis = false; cizer.dispose(); }, gorunus: (i) => giydir(E, eserler[ad], (gun = i)), ayir: (b) => { acH = b ? 1 : 0; aktif = -1; istGor = false; bekle = performance.now() + 4000; if (b) { h.az = eserler[ad].ayirAz ?? .95; h.el = eserler[ad].ayirEl ?? .2; h.uz = 1; h.x = h.y = 0; } else Object.assign(h, { az: ilk.az, el: ilk.el }); if (sakin) { ac = acH; Object.assign(c, h); ayarla(); } dirty = true; },
    basAyrik: () => { ac = 1; acH = 0; ayarla(); h.az = ilk.az; c.az = (eserler[ad].ayirAz ?? .95) + .6; c.el = .3; dirty = true; bekle = performance.now() + 3500; },
    yakin: (k) => { h.uz = kis(h.uz * k, .28, 1.5); if (k > 1 && h.uz > .95) { h.uz = 1; h.x = h.y = 0; } bekle = performance.now() + 6000; dirty = true; }, bak: (i) => { aktif = i; const n = eserler[ad].notlar[i]; const p = v.set(...n.y).multiplyScalar(E.scale.x); h.az = Math.atan2(n.n[0], n.n[2]) + .35; h.el = n.el ?? .18; h.uz = en < 500 ? .82 : tam ? n.uz || .5 : .62; h.x = 0; h.y = p.y + E.position.y - mer(); bekle = performance.now() + 20000; if (sakin) Object.assign(c, h); dirty = true; },
    cevir: (a, b) => { h.az += a; h.el = kis(h.el + b, -.25, 1.35); bekle = performance.now() + 6000; dirty = true; },
    sifirla: () => { aktif = -1; const tr = Math.round(h.az / TAU) * TAU, ar = Math.cos(h.az) < 0; Object.assign(h, ilk); h.az = ar ? c.az : tr + ilk.az; acH = 0; dirty = true; bekle = performance.now() + 2500; }, kaydir: (a) => { kaydir = a; dirty = true; }, bilgi: () => ({ ucgen: cizer.info.render.triangles, ad, gun }), gece: (x) => { geceH = x; h.uz = 1; aktif = -1; const tr = Math.round(h.az / TAU) * TAU; h.az = tr + kis(h.az - tr, -.25, .25); if (Math.cos(h.az) < .9) h.az = tr; bekle = performance.now() + 7000; dirty = true; }, istanbul: () => { const a = istBul(); istGor = false; const tam_ = Math.ceil((kureA - a) / TAU + .55); kureH = a + TAU * tam_; h.az = Math.round(h.az / TAU) * TAU; h.el = .16; h.uz = 1; aktif = -1; if (ac) acH = 0; bekle = performance.now() + 12000; dirty = true; }, alan: (px) => { alan = px; dirty = true; }, kare: async () => { dirty = true; } };
}
