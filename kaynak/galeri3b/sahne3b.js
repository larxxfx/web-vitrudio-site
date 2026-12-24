/* VİTRUDİO 3B sergi salonu: sahnenin kendisi. Arayüz galeri3b.js içindedir ve bu dosyayı yalnız gerektiğinde yükler. */
import {
  WebGLRenderer, Scene, PerspectiveCamera, Mesh, InstancedMesh, InstancedBufferAttribute, BufferGeometry, BufferAttribute, PlaneGeometry, CylinderGeometry,
  CircleGeometry, RingGeometry, TorusGeometry, SphereGeometry, BoxGeometry, MeshBasicMaterial, TextureLoader, Texture, CanvasTexture, SRGBColorSpace, NoColorSpace, RepeatWrapping, ClampToEdgeWrapping,
  ACESFilmicToneMapping, PMREMGenerator, CubeCamera, WebGLCubeRenderTarget, WebGLRenderTarget, HalfFloatType, LinearMipmapLinearFilter, LinearFilter,
  SpotLight, Matrix4, Vector3, Vector4, Vector2, Plane, Raycaster, Color, Shape, Path, ShapeGeometry, DoubleSide, Quaternion, CatmullRomCurve3
} from "three";
import { duvarMat, kumasMat, zeminMat, tavanMat, altinMat, kaideMat, eserMat, yaziMat } from "./malzeme.js";
import { ENCOK } from "./isikler.js";

export const PANEL = 4.19, YUKSEK = 5, GOZ = 1.62, MERKEZ = 2.12, ESER_GOZ = 2.02, KAIDE = 1.55, KAIDE_Y = .42;
const OLCU = { yatay: [2.55, 1.70, 0], genis: [2.88, 1.62, 1], dikey: [1.80, 2.25, 2] };
const TAU = Math.PI * 2;
const kis = (x, a, b) => Math.min(b, Math.max(a, x));
const yum = (t) => t * t * t * (t * (t * 6 - 15) + 10);
const aciFark = (a, b) => { let d = (b - a) % TAU; if (d > Math.PI) d -= TAU; if (d < -Math.PI) d += TAU; return d; };
const olcuSec = (o) => o > 1.63 ? OLCU.genis : o > 1 ? OLCU.yatay : OLCU.dikey;

/* Birçok küçük parçayı tek çizimde toplayan yığın. */
class Yigin {
  constructor() { this.k = []; this.n = []; this.l = []; }
  ekle(geo, M, lamba) {
    const g = geo.index ? geo.toNonIndexed() : geo, p = g.attributes.position, n = g.attributes.normal, v = new Vector3(), N = new Matrix4().copy(M).invert().transpose();
    const L = lamba || [0, 0, 0, 0];
    for (let i = 0; i < p.count; i++) {
      v.fromBufferAttribute(p, i).applyMatrix4(M); this.k.push(v.x, v.y, v.z);
      v.fromBufferAttribute(n, i).transformDirection(N); this.n.push(v.x, v.y, v.z); this.l.push(L[0], L[1], L[2], L[3]);
    }
    if (g !== geo) g.dispose(); geo.dispose();
  }
  geo() {
    const g = new BufferGeometry();
    g.setAttribute("position", new BufferAttribute(new Float32Array(this.k), 3)); g.setAttribute("normal", new BufferAttribute(new Float32Array(this.n), 3)); g.setAttribute("aLamba", new BufferAttribute(new Float32Array(this.l), 4));
    return g;
  }
}
/* Köşeleri gönyeli, profilli çerçeve. o: fotoğraf kenarından dışa, z: duvardan öne. */
const PROFIL = [[-.004, .030], [.004, .066], [.012, .070], [.020, .092], [.040, .104], [.052, .100], [.060, .088], [.070, .088], [.080, .098], [.100, .090], [.106, .078], [.106, -.16]];
function cerceveGeo(w, h) {
  const p = [], n = [], a = new Vector3(), b = new Vector3(), c = new Vector3(), d = new Vector3(), u = new Vector3(), v = new Vector3();
  const kose = [[-1, -1], [1, -1], [1, 1], [-1, 1]];
  for (let k = 0; k < 4; k++) for (let i = 0; i < PROFIL.length - 1; i++) {
    const [o0, z0] = PROFIL[i], [o1, z1] = PROFIL[i + 1], A = kose[k], B = kose[(k + 1) % 4];
    const nokta = (K, o, z, t) => t.set(K[0] * (w / 2 + o), K[1] * (h / 2 + o), z);
    nokta(A, o0, z0, a); nokta(A, o1, z1, b); nokta(B, o1, z1, c); nokta(B, o0, z0, d);
    u.subVectors(b, a); v.subVectors(d, a).cross(u).normalize().negate(); if (v.z < 0 && i < PROFIL.length - 2) v.negate();
    const ters = new Vector3().subVectors(b, a).cross(new Vector3().subVectors(c, a)).dot(v) < 0;
    for (const q of (ters ? [a, c, b, a, d, c] : [a, b, c, a, c, d])) { p.push(q.x, q.y, q.z); n.push(v.x, v.y, v.z); }
  }
  const g = new BufferGeometry(); g.setAttribute("position", new BufferAttribute(new Float32Array(p), 3)); g.setAttribute("normal", new BufferAttribute(new Float32Array(n), 3)); return g;
}
/* Kemerli açıklığı olan duvar parçası (düz çizilir, sonra salonun eğrisine bükülür). */
const KEMER = { w: 1.18, y: 2.35 };   // yarı genişlik ve kemerin başladığı yükseklik
function kemerSekli() { // açıklık, altın kasanın arkasında kalsın diye üç santim geniş
  const w = KEMER.w + .03;
  const s = new Shape(); s.moveTo(-PANEL / 2, 0); s.lineTo(-w, 0); s.lineTo(-w, KEMER.y); s.absarc(0, KEMER.y, w, Math.PI, 0, true); s.lineTo(w, 0); s.lineTo(PANEL / 2, 0); s.lineTo(PANEL / 2, YUKSEK); s.lineTo(-PANEL / 2, YUKSEK); return s;
}
function bol(geo, adim) { // üçgenleri x boyunca ince dilimlere böler ki bükülünce kırılmasın
  let g = geo.toNonIndexed(), p = Array.from(g.attributes.position.array);
  for (let t = 0; t < 12; t++) {
    const q = []; let bolundu = false;
    for (let i = 0; i < p.length; i += 9) {
      const V = [p.slice(i, i + 3), p.slice(i + 3, i + 6), p.slice(i + 6, i + 9)]; let e = 0, m = 0;
      for (let k = 0; k < 3; k++) { const l = Math.abs(V[k][0] - V[(k + 1) % 3][0]); if (l > m) { m = l; e = k; } }
      if (m <= adim) { q.push(...V.flat()); continue; }
      bolundu = true; const A = V[e], B = V[(e + 1) % 3], C = V[(e + 2) % 3], M = A.map((x, k) => (x + B[k]) / 2); q.push(...A, ...M, ...C, ...M, ...B, ...C);
    }
    p = q; if (!bolundu) break;
  }
  const r = new BufferGeometry(); r.setAttribute("position", new BufferAttribute(new Float32Array(p), 3)); return r;
}
/* Panel uzayı: x duvar boyunca (karşıdan bakınca sağa), y yukarı, z duvardan salona. Yuvarlak salonda x yayın üstünde ölçülür. */
function buk(geo, R) {
  const p = geo.attributes.position, n = p.count, N = new Float32Array(n * 3), U = new Float32Array(n * 2);
  for (let i = 0; i < n; i++) {
    const x = p.getX(i), y = p.getY(i), z = p.getZ(i); U[i * 2] = x / PANEL + .5; U[i * 2 + 1] = y / YUKSEK;
    if (R) { const a = x / R; p.setXYZ(i, Math.sin(a) * (R - z), y, R - Math.cos(a) * (R - z)); N[i * 3] = -Math.sin(a); N[i * 3 + 2] = Math.cos(a); } else N[i * 3 + 2] = 1;
  }
  geo.setAttribute("normal", new BufferAttribute(N, 3)); geo.setAttribute("uv", new BufferAttribute(U, 2)); return geo;
}

export async function sahneKur(sec) {
  const { tuval, eserler, az, taban, olay } = sec, mobil = sec.mobil;
  const cizer = new WebGLRenderer({ canvas: tuval, antialias: !mobil || devicePixelRatio < 2.5, powerPreference: "high-performance", stencil: false });
  if (!cizer.capabilities.isWebGL2) throw new Error("webgl2 yok");
  cizer.toneMapping = ACESFilmicToneMapping; cizer.toneMappingExposure = 1.2; cizer.outputColorSpace = SRGBColorSpace; cizer.setClearColor(0x080204);
  const anizo = Math.min(8, cizer.capabilities.getMaxAnisotropy()), at = [];   // at: kapanınca bırakılacaklar
  const yukleyici = new TextureLoader(); let toplam = 0, biten = 0;
  const ilerle = () => olay.yukleme && olay.yukleme(biten / Math.max(1, toplam));
  const doku = (ad, tekrar) => { toplam++; return yukleyici.loadAsync(taban + ad).then((t) => { t.colorSpace = NoColorSpace; if (tekrar) { t.wrapS = t.wrapT = RepeatWrapping; t.anisotropy = anizo; } at.push(t); biten++; ilerle(); return t; }); };
  toplam++; const cisimSoz = fetch(taban + "doku/cisim.bin").then((r) => { if (!r.ok) throw new Error("cisim"); return r.arrayBuffer(); }).then((b) => { biten++; ilerle(); return b; });
  const [dK, dM, iD, iZ, iT, iKu, iKa, bin, sZ, sT, sH] = await Promise.all([doku("doku/kadife.webp", 1), doku("doku/mermer.webp", 1), doku("doku/isik-duvar.webp"), doku("doku/isik-zemin.webp"), doku("doku/isik-tavan.webp"), doku("doku/isik-kubbe.webp"), doku("doku/isik-kaide.webp"), cisimSoz, ...(sec.salonlar && sec.salonlar.length ? ["szemin", "stavan", "shavuz"].map((a) => doku(`doku/isik-${a}.webp`)) : [])]);
  const D = { kadife: dK, mermer: dM }, I = { duvar: iD, zemin: iZ, tavan: iT, kubbe: iKu, kaide: iKa, szemin: sZ, stavan: sT, shavuz: sH };

  const sahne = new Scene(), kam = new PerspectiveCamera(60, 1, .08, 60); kam.rotation.order = "YXZ";
  const mat = (m) => { at.push(m); return m; }, koy = (g, m) => { const o = new Mesh(g, m); at.push(g); sahne.add(o); return o; };

  // ── Yuvarlak salon ──
  const salonlar = sec.salonlar || [], muze = salonlar.length > 0, ortada = eserler.map((e, i) => [e, i]).filter(([e]) => !muze || !(e.salon >= 0)).map((x) => x[1]);   // ortada: ana salondaki eserler
  const kapiSayisi = muze ? salonlar.length : Math.max(1, sec.kapi || 1), N = muze ? Math.max(12, kapiSayisi * 2, ortada.length + kapiSayisi) : Math.max(10, eserler.length + kapiSayisi), R = N * PANEL / TAU, ADIM = TAU / N;
  const oda = { tip: "yuvarlak", R, N, kapi: muze ? kapiSayisi : 0 };
  // Paneller: kapılar eşit aralıkla, kalan yerlere sırayla eserler, artarsa perde.
  const plan = new Array(N).fill(null); for (let i = 0; i < kapiSayisi; i++) plan[(Math.round(i * N / kapiSayisi) + (muze ? 2 : 0)) % N] = { kapi: i };   // müzede 01 solda başlar, sonuncusu girişin arkasındadır
  { const bos = plan.map((p, i) => p ? -1 : i).filter((i) => i >= 0); ortada.forEach((e, i) => { plan[bos[Math.floor((i + .5) * bos.length / ortada.length)]] = { eser: e }; }); }
  const panelM = (k, R_ = R) => { // panel uzayından dünyaya; panel 0 girişte (+z tarafında), numara içeriden bakınca sağa doğru artar
    const a = k * ADIM, p = new Vector3(Math.sin(a) * R_, 0, Math.cos(a) * R_); return new Matrix4().makeRotationY(a + Math.PI).setPosition(p);
  };
  const altinlar = [new Yigin()]; let altin = altinlar[0]; const ledG = new Yigin(), seritG = new Yigin(), duvarlar = [], duzler = [], kapilar = [], E = [];
  const donus = new Matrix4(), T = (x, y, z) => new Matrix4().makeTranslation(x, y, z);
  const sagitta = (x) => R - Math.sqrt(R * R - x * x);
  function tavanSpot(M, uzak) { // tavandaki raylı spot ve duvarı yalayan küçük lamba
    const sp = new Vector3(0, YUKSEK - .28, uzak), hd = new Vector3(0, 2.25, 0), q = new Quaternion().setFromUnitVectors(new Vector3(0, 1, 0), hd.clone().sub(sp).normalize());
    const S = M.clone().multiply(new Matrix4().compose(sp, q, new Vector3(1, 1, 1)));
    altin.ekle(new CylinderGeometry(.062, .055, .24, 20), S.clone().multiply(T(0, .02, 0))); altin.ekle(new CylinderGeometry(.012, .012, .24, 8), M.clone().multiply(T(0, YUKSEK - .14, uzak)));
    ledG.ekle(new CircleGeometry(.05, 20).rotateX(-Math.PI / 2), S.clone().multiply(T(0, .1405, 0)));
    ledG.ekle(new CircleGeometry(.042, 18).rotateX(Math.PI / 2), M.clone().multiply(T(0, YUKSEK - .004, .62)));
  }
  function eserAs(M, n, k, egri) {
    const e = eserler[n], [w, h, tur] = olcuSec(e.w / e.h), gr = (egri ? sagitta(w / 2 + .1) : 0) + .012;
    (egri ? duvarlar : duzler).push({ M, tur, k });
    const F = M.clone().multiply(T(0, MERKEZ, gr)), ly = gr + .33, lz = MERKEZ + h / 2 + .34;
    const lam = new Vector3(0, lz, ly).applyMatrix4(M), L = [lam.x, lam.y, lam.z, 1.15];
    altin.ekle(cerceveGeo(w, h), F, L);
    // lamba: pirinç gövde, iki ince kol, duvar tabağı, altında ışıyan şerit
    const Lm = M.clone().multiply(T(0, lz + .028, ly)); altin.ekle(new CylinderGeometry(.024, .024, 1.18, 18, 1).rotateZ(Math.PI / 2), Lm); altin.ekle(new SphereGeometry(.024, 9, 6), Lm.clone().multiply(T(.59, 0, 0))); altin.ekle(new SphereGeometry(.024, 9, 6), Lm.clone().multiply(T(-.59, 0, 0)));
    altin.ekle(new BoxGeometry(.016, .016, ly), M.clone().multiply(T(0, lz + .036, ly / 2))); altin.ekle(new CylinderGeometry(.05, .05, .018, 24).rotateX(Math.PI / 2), M.clone().multiply(T(0, lz + .036, .012)));
    ledG.ekle(new BoxGeometry(1.10, .010, .022), M.clone().multiply(T(0, lz + .001, ly - .004)));
    const m = mat(eserMat(e.w / e.h, w / h, e.butun)), ob = koy(new PlaneGeometry(w, h), m); ob.applyMatrix4(F.clone().multiply(T(0, 0, .032)));
    const on = new Vector3(0, 0, 1).transformDirection(M), yer = new Vector3(0, MERKEZ, gr).applyMatrix4(M);
    ob.userData.eser = n; E[n] = { ob, m, w, h, on, yer, k, salon: e.salon >= 0 && muze ? e.salon : -1, duzey: -1, bekle: -1, vurgu: 0, hedefVurgu: 0 };
  }
  plan.forEach((p, k) => {
    const M = panelM(k);
    // panel aralarındaki ince pirinç fitil
    const s = new Matrix4().makeRotationY((k + .5) * ADIM + Math.PI).setPosition(Math.sin((k + .5) * ADIM) * (R - .008), 0, Math.cos((k + .5) * ADIM) * (R - .008));
    altin.ekle(new BoxGeometry(.022, YUKSEK, .02), s.multiply(T(0, YUKSEK / 2, 0)));
    tavanSpot(M, 2.75);
    if (!p || p.kapi !== undefined) { kapilar.push({ k, M, kapi: p ? p.kapi : -1 }); return; }
    eserAs(M, p.eser, k, 1);
  });
  // Duvar panelleri (tek çizim)
  function panelCiz(liste, R_) {
    const g = buk(new PlaneGeometry(PANEL, YUKSEK, R_ ? 14 : 1, 1).translate(0, YUKSEK / 2, 0), R_), n = liste.length, o = new InstancedMesh(g, dM_, n), t = new Float32Array(n), no = new Float32Array(n), v = new Float32Array(n);
    liste.forEach((d, i) => { o.setMatrixAt(i, d.M); t[i] = d.tur; no[i] = d.k; }); g.setAttribute("aTur", new InstancedBufferAttribute(t, 1)); g.setAttribute("aNo", new InstancedBufferAttribute(no, 1));
    const va = new InstancedBufferAttribute(v, 1); g.setAttribute("aVurgu", va); o.frustumCulled = false; at.push(g, o); sahne.add(o);
    liste.forEach((d, i) => { const e = E.find((x) => x && x.k === d.k); if (e) e.duvar = (x) => { va.setX(i, x); va.needsUpdate = true; }; });
  }
  const dM_ = mat(duvarMat(D, I)); panelCiz(duvarlar, R);
  // Kemerli giriş ve kadife perde
  if (kapilar.length) {
    const g = buk(bol(new ShapeGeometry(kemerSekli(), 20), .4), R), n = kapilar.length, o = new InstancedMesh(g, dM_, n);
    g.setAttribute("aTur", new InstancedBufferAttribute(new Float32Array(n).fill(3), 1)); g.setAttribute("aNo", new InstancedBufferAttribute(new Float32Array(kapilar.map((k) => k.k)), 1)); g.setAttribute("aVurgu", new InstancedBufferAttribute(new Float32Array(n), 1));
    kapilar.forEach((k, i) => o.setMatrixAt(i, k.M)); o.frustumCulled = false; at.push(g, o); sahne.add(o);
    const perde = muze ? yanPerdeGeo() : perdeGeo(), pm = mat(kumasMat(D));
    kapilar.forEach((k) => {
      const gr = sagitta(KEMER.w + .1);
      altin.ekle(kemerKasa(gr), k.M);
      if (muze) { for (const y of [-1, 1]) { const p = new Mesh(perde, pm); p.applyMatrix4(k.M.clone().multiply(T(y * (KEMER.w - .15), 0, -.30))); sahne.add(p); altin.ekle(new TorusGeometry(.105, .014, 8, 28).rotateX(Math.PI / 2).scale(1, 1, .62), k.M.clone().multiply(T(y * (KEMER.w - .15) , 1.12, -.30))); } return; }
      const p = new Mesh(perde, pm); p.applyMatrix4(k.M.clone().multiply(T(0, 0, -.42))); sahne.add(p);
    }); at.push(perde);
  }
  // Süpürgelik, zemin şeridi, tavan halkası, kubbe
  const yaylar = [];   // süpürgelik ve ışık şeridi, açık kapılarda kesilir
  if (muze) { const bos = Math.asin((KEMER.w + .165) / R), A = kapilar.filter((k) => k.kapi >= 0).map((k) => k.k * ADIM).sort((x, y) => x - y); A.forEach((x, i) => yaylar.push([x + bos, (i + 1 < A.length ? A[i + 1] : A[0] + TAU) - bos])); } else yaylar.push([0, TAU]);
  for (const [a, b] of yaylar) {
    const u = b - a, n = Math.ceil(128 * u / TAU);
    altin.ekle(new CylinderGeometry(R - .045, R - .045, .19, n, 1, true, -b, u).scale(-1, 1, 1), T(0, .125, 0)); altin.ekle(new RingGeometry(R - .046, R, n, 1, a - Math.PI / 2, u).rotateX(-Math.PI / 2), T(0, .22, 0));
    for (const y of [.215, .165, .04]) altin.ekle(new TorusGeometry(R - .05, y > .2 ? .014 : .006, 8, n + 8, u).rotateZ(Math.PI / 2 - b).rotateX(Math.PI / 2), T(0, y, 0));
    seritG.ekle(new CylinderGeometry(R - .05, R - .05, .022, n, 1, true, -b, u).scale(-1, 1, 1), T(0, .016, 0));
  }
  const TI = R - 2.65;
  koy(new RingGeometry(TI, R + .02, 128, 1).rotateX(Math.PI / 2).translate(0, YUKSEK, 0), mat(tavanMat(I, oda, false)));
  altin.ekle(new CylinderGeometry(TI, TI, .34, 128, 1, true).scale(-1, 1, 1), T(0, YUKSEK + .165, 0)); altin.ekle(new TorusGeometry(TI, .022, 10, 160).rotateX(Math.PI / 2), T(0, YUKSEK + .004, 0));
  altin.ekle(new TorusGeometry(R - 2.75, .016, 8, 128).rotateX(Math.PI / 2), T(0, YUKSEK - .02, 0));
  ledG.ekle(new CylinderGeometry(TI + .12, TI + .12, .04, 128, 1, true).scale(-1, 1, 1), T(0, YUKSEK + .31, 0));
  {
    const kr = TI + .35, g = new BufferGeometry(), n = 96, m = 20, p = [], u = [], ix = [];
    for (let j = 0; j <= m; j++) { const q = Math.min(1, j / (m - 1)), y = j === m ? YUKSEK + .30 : YUKSEK + .5 + 1.5 * Math.sqrt(Math.max(0, 1 - q * q)); for (let i = 0; i <= n; i++) { const a = i / n * TAU; p.push(kr * q * Math.cos(a), y, -kr * q * Math.sin(a)); u.push(.5 + .5 * q * Math.cos(a), .5 + .5 * q * Math.sin(a)); } }
    for (let j = 0; j < m; j++) for (let i = 0; i < n; i++) { const a = j * (n + 1) + i, b = a + n + 1; ix.push(a, b, a + 1, b, b + 1, a + 1); }
    g.setAttribute("position", new BufferAttribute(new Float32Array(p), 3)); g.setAttribute("uv", new BufferAttribute(new Float32Array(u), 2)); g.setIndex(ix); koy(g, mat(tavanMat(I, oda, true)));
  }
  // Ortadaki halka avize ve üç askı teli
  { const g = new CylinderGeometry(1.93, 1.93, .12, 128, 1, true); altin.ekle(g, T(0, 3.92, 0)); altin.ekle(new CylinderGeometry(1.86, 1.86, .12, 128, 1, true).scale(-1, 1, 1), T(0, 3.92, 0)); altin.ekle(new RingGeometry(1.86, 1.93, 128).rotateX(-Math.PI / 2), T(0, 3.98, 0)); altin.ekle(new RingGeometry(1.905, 1.93, 128).rotateX(Math.PI / 2), T(0, 3.86, 0)); ledG.ekle(new RingGeometry(1.862, 1.903, 128).rotateX(Math.PI / 2), T(0, 3.862, 0));
    for (let k = 0; k < 3; k++) { const a = k * TAU / 3 + .4; altin.ekle(new CylinderGeometry(.005, .005, 2.7, 6), T(1.895 * Math.cos(a), 5.3, 1.895 * Math.sin(a))); } }
  // Orta kaide, örtü, heykel
  const parca = cisimOku(bin);
  const kaideM = mat(kaideMat(D, I, null, KAIDE, KAIDE_Y)), heykelM = mat(altinMat(0xf3dfbd, .17, null)), altinM = mat(altinMat(0xecd3a8, .34, null));
  koy(new CylinderGeometry(KAIDE, KAIDE, KAIDE_Y - .07 - .012, 128, 1, true).translate(0, (KAIDE_Y + .07 - .012) / 2, 0), kaideM); koy(new CircleGeometry(KAIDE - .012, 128).rotateX(-Math.PI / 2).translate(0, KAIDE_Y, 0), kaideM);
  { const g = new CylinderGeometry(KAIDE - .012, KAIDE, .012, 128, 1, true).translate(0, KAIDE_Y - .006, 0); koy(g, kaideM); }
  seritG.ekle(new CylinderGeometry(1.46, 1.46, .05, 96, 1, true), T(0, .042, 0));
  { const [ob, hk] = parca; koy(ob, mat(kumasMat(D))); hk.setAttribute("aLamba", new BufferAttribute(new Float32Array(hk.attributes.position.count * 4), 4)); koy(hk, heykelM); }
  altin.ekle(new CylinderGeometry(.17, .19, .045, 48), T(-.42, KAIDE_Y + .0225, -.34)); altin.ekle(new CylinderGeometry(.035, .05, .06, 24), T(-.42, KAIDE_Y + .07, -.34));
  for (let k = 0; k < 3; k++) { const a = k * TAU / 3 + .5, l = new SpotLight(0xffd9ac, 150, 0, .33, .7, 2); l.position.set(3.4 * Math.cos(a), YUKSEK + .35, -3.4 * Math.sin(a)); l.target.position.set(0, .9, 0); sahne.add(l, l.target); }
  const SALON = []; if (muze) kapilar.forEach((k) => { if (k.kapi >= 0) salonKur(k); });
  let zM2 = null, zemin2 = null; if (muze) { panelCiz(duzler, 0); salonOrtak(); await levhalar(); }
  altin = altinlar[0]; const altinO = altinlar.map((y) => { const o = koy(y.geo(), altinM); o.geometry.computeBoundingSphere(); return o; }); const ledM = mat(new MeshBasicMaterial({ color: new Color(6, 4.5, 3) })); koy(ledG.geo(), ledM); const serit = koy(seritG.geo(), ledM);
  const zM = mat(zeminMat(D, I, oda)), zemin = koy(new CircleGeometry(R + .01, 128).rotateX(-Math.PI / 2), zM); zemin.renderOrder = 2;
  if (kapilar.length) { /* perdenin önündeki eşik */ const g = new PlaneGeometry(KEMER.w * 2, 1.2).rotateX(-Math.PI / 2); kapilar.forEach((k) => { const o = new Mesh(g, zM); o.applyMatrix4(k.M.clone().multiply(T(0, -.001, -.3))); o.userData.zemin = 1; sahne.add(o); kapilar.zemin = (kapilar.zemin || []).concat(o); }); at.push(g); }

  /* Kemerin arkasındaki kare salon. Yerel eksen: x sağa, z ana salona doğru; ön duvar z=0, arka duvar z=-BOY. */
  function salonKur(k) {
    altin = altinlar[k.kapi + 1] = new Yigin();   // her salonun altını ayrı parça: görünmeyen salon çizilmez
    const H = k.M.clone().multiply(T(0, 0, -.55)), P = PANEL, no = k.kapi, don = (a, x, z) => H.clone().multiply(new Matrix4().makeRotationY(a).setPosition(x, 0, z));
    const Y = [don(Math.PI / 2, -P, -P / 2), don(Math.PI / 2, -P, -P * 1.5), don(0, -P / 2, -2 * P), don(0, P / 2, -2 * P), don(-Math.PI / 2, P, -P * 1.5), don(-Math.PI / 2, P, -P / 2)];
    const is = eserler.map((e, i) => i).filter((i) => eserler[i].salon === no).slice(0, Y.length);
    Y.forEach((M, i) => { const e = is[i], kk = 100 + no * 10 + i; tavanSpot(M, 1.35); if (e == null) duzler.push({ M, tur: 3, k: kk }); else eserAs(M, e, kk, 0); });
    const kutu = (w, h, d, x, y, z) => altin.ekle(new BoxGeometry(w, h, d), H.clone().multiply(T(x, y, z))), G = 2 * P;
    for (const [x, z] of [[-P, 0], [P, 0], [-P, -G], [P, -G], [-P, -P], [P, -P], [0, -G]]) kutu(.024, YUKSEK, .024, x, YUKSEK / 2, z);
    // süpürgelik ve dipteki ışık
    const yan = P - KEMER.w - .165, ox = KEMER.w + .165 + yan / 2;
    for (const [w, d, x, z] of [[.045, G, -P + .022, -P], [.045, G, P - .022, -P], [G, .045, 0, -G + .022], [yan, .045, -ox, -.022], [yan, .045, ox, -.022]]) {
      kutu(w, .19, d, x, .125, z); kutu(w + .012, .014, d + .012, x, .215, z); seritG.ekle(new BoxGeometry(w + .008, .022, d + .008), H.clone().multiply(T(x, .016, z)));
    }
    // tavan havuzu
    const TK = 2.55, t = .05; for (const [w, d, x, z] of [[2 * TK + t, t, 0, TK], [2 * TK + t, t, 0, -TK], [t, 2 * TK, TK, 0], [t, 2 * TK, -TK, 0]]) { kutu(w, .34, d, x, YUKSEK + .165, z - P); const s = 1 + .13 / TK; ledG.ekle(new BoxGeometry(w > .1 ? w + .26 : .02, .04, d > .1 ? d + .26 : .02), H.clone().multiply(T(x * s, YUKSEK + .31, z * s - P))); }
    altin.ekle(kemerKasa(0, .04), H.clone().multiply(new Matrix4().makeRotationY(Math.PI)));
    const a = k.k * ADIM; SALON[no] = { H, a, s: Math.sin(a), c: Math.cos(a), k: k.k };
    // ortadaki kadife oturak
    altin.ekle(new CylinderGeometry(.79, .79, .07, 72), H.clone().multiply(T(0, .035, -P)));
    if (!salonKur.puf) { const m = (g, mt) => { at.push(g); return [g, mt]; }; salonKur.puf = m(pufGeo(), mat(kumasMat(D))); const on = m(onDuvarGeo(), dM_); salonKur.on = on; }
    altin = altinlar[0]; const pf = new Mesh(...salonKur.puf); SALON[no].ek = [pf]; pf.applyMatrix4(H.clone().multiply(T(0, .07, -P))); sahne.add(pf);
  }
  function salonOrtak() { // altı salonun zemini, tavanı ve ön duvarı birer çizimde
    const S = SALON.filter(Boolean), P = PANEL, cogalt = (g, m) => { const o = new InstancedMesh(g, m, S.length); S.forEach((s, i) => o.setMatrixAt(i, s.H)); o.frustumCulled = false; at.push(g, o); sahne.add(o); return o; };
    const on = salonKur.on[0], n = S.length; on.setAttribute("aTur", new InstancedBufferAttribute(new Float32Array(n).fill(3), 1)); on.setAttribute("aNo", new InstancedBufferAttribute(new Float32Array(S.map((s) => s.k * 3)), 1)); on.setAttribute("aVurgu", new InstancedBufferAttribute(new Float32Array(n), 1)); cogalt(on, dM_);
    const sekil = new Shape(); sekil.moveTo(-P, 0); sekil.lineTo(P, 0); sekil.lineTo(P, 2 * P); sekil.lineTo(-P, 2 * P); const d = new Path(), k = 2.55; d.moveTo(-k, P - k); d.lineTo(-k, P + k); d.lineTo(k, P + k); d.lineTo(k, P - k); sekil.holes.push(d);
    cogalt(new ShapeGeometry(sekil).rotateX(-Math.PI / 2).translate(0, YUKSEK, 0), mat(tavanMat(I, { tip: "kare" }, false)));
    cogalt(new PlaneGeometry(2 * k + .6, 2 * k + .6).rotateX(Math.PI / 2).translate(0, YUKSEK + .42, -P), mat(tavanMat(I, { tip: "kare" }, true)));
    zM2 = mat(zeminMat(D, I, { tip: "kare" })); zemin2 = cogalt(new PlaneGeometry(2 * P, 2 * P).rotateX(-Math.PI / 2).translate(0, 0, -P), zM2); zemin2.renderOrder = 2;
  }
  /* Kemerlerin üstündeki altın harfler: hepsi tek dokuda, tek çizimde. */
  async function levhalar() {
    const W = 1024, S = 128, c = document.createElement("canvas"), n = salonlar.length; c.width = W; c.height = S * (n + 1); const x = c.getContext("2d"), aile = '"Instrument Serif",Georgia,serif';
    try { await Promise.race([document.fonts.load(`90px ${aile}`, "AIÇŞğı01"), new Promise((r) => setTimeout(r, 1500))]); } catch (_) {}
    x.textAlign = "center"; x.textBaseline = "middle"; x.fillStyle = "#fff";
    const yaz = (s, i) => { let p = 92; x.letterSpacing = "6px"; do { x.font = `${p}px ${aile}`; p -= 4; } while (x.measureText(s).width > W - 40 && p > 30); x.fillText(s, W / 2 + 3, S * (i + .54)); };
    salonlar.forEach((s, i) => yaz([s.no, s.ad].filter(Boolean).join("   "), i)); yaz("Ana salon", n);
    const d = new CanvasTexture(c); d.anisotropy = anizo; at.push(d); const p = [], u = [], w = 2.7, h = w * S / W, v = new Vector3();
    const ekle = (M, i, gr) => { for (const [a, b] of [[0, 0], [1, 0], [1, 1], [0, 0], [1, 1], [0, 1]]) { v.set((a - .5) * w, 4.16 + (b - .5) * h, gr).applyMatrix4(M); p.push(v.x, v.y, v.z); u.push(a, 1 - (i + 1 - b) / (n + 1)); } };
    kapilar.forEach((k) => { if (k.kapi < 0) return; ekle(k.M, k.kapi, sagitta(w / 2) + .02); ekle(SALON[k.kapi].H.clone().multiply(new Matrix4().makeRotationY(Math.PI)), n, .02); });
    const g = new BufferGeometry(); g.setAttribute("position", new BufferAttribute(new Float32Array(p), 3)); g.setAttribute("uv", new BufferAttribute(new Float32Array(u), 2)); koy(g, mat(yaziMat(d))).renderOrder = 1;
  }

  // ── Zemin yansıması: sahne aynadaki kameradan ayrıca çizilir ──
  const yh = new WebGLRenderTarget(4, 4, { type: HalfFloatType, generateMipmaps: true, minFilter: LinearMipmapLinearFilter, magFilter: LinearFilter, samples: 0 }); at.push(yh); const zemMat = [zM, zM2].filter(Boolean); zemMat.forEach((m) => { m.uniforms.yansi.value = yh.texture; });
  const ayna = new PerspectiveCamera(); ayna.matrixAutoUpdate = false; const duzlem = new Plane(), dz4 = new Vector4(), q4 = new Vector4(), Y0 = new Matrix4().makeScale(1, -1, 1), yanM = new Matrix4().set(.5, 0, 0, .5, 0, .5, 0, .5, 0, 0, .5, .5, 0, 0, 0, 1);
  function yansit() {
    kam.updateMatrixWorld();
    // aynadaki kamera: konum ve yön y=0 düzlemine göre çevrilir
    const p = kam.position, b = new Vector3(0, 0, -1).applyQuaternion(kam.quaternion), u = new Vector3(0, 1, 0).applyQuaternion(kam.quaternion);
    ayna.position.set(p.x, -p.y, p.z); ayna.up.set(u.x, -u.y, u.z); const h = new Vector3(p.x + b.x, -p.y - b.y, p.z + b.z); ayna.up.negate(); ayna.up.set(-u.x, u.y, -u.z).negate(); ayna.up.set(u.x, -u.y, u.z);
    ayna.matrixAutoUpdate = true; ayna.lookAt(h); ayna.updateMatrixWorld(); ayna.projectionMatrix.copy(kam.projectionMatrix);
    zM.uniforms.yM.value.copy(yanM).multiply(ayna.projectionMatrix).multiply(ayna.matrixWorldInverse); if (zM2) zM2.uniforms.yM.value.copy(zM.uniforms.yM.value);
    // eğik yakın düzlem: zeminin altında kalan hiçbir şey yansımaya girmesin
    duzlem.setComponents(0, 1, 0, -.002).applyMatrix4(ayna.matrixWorldInverse); dz4.set(duzlem.normal.x, duzlem.normal.y, duzlem.normal.z, duzlem.constant);
    const e = ayna.projectionMatrix.elements; q4.set((Math.sign(dz4.x) + e[8]) / e[0], (Math.sign(dz4.y) + e[9]) / e[5], -1, (1 + e[10]) / e[14]); dz4.multiplyScalar(2 / dz4.dot(q4)); e[2] = dz4.x; e[6] = dz4.y; e[10] = dz4.z + 1; e[14] = dz4.w;
    ayna.projectionMatrixInverse.copy(ayna.projectionMatrix).invert();
    const zz = [zemin, serit, zemin2, ...(kapilar.zemin || [])].filter(Boolean); zz.forEach((o) => { o.visible = false; });
    cizer.setRenderTarget(yh); cizer.clear(); cizer.render(sahne, ayna); cizer.setRenderTarget(null);
    zz.forEach((o) => { o.visible = true; });
  }
  // ── Altının yansıttığı ortam: salonun kendi görüntüsü ──
  let cevre = null;
  function cevreCek() {
    const rt = new WebGLCubeRenderTarget(mobil ? 128 : 256, { type: HalfFloatType, generateMipmaps: true, minFilter: LinearMipmapLinearFilter }), kk = new CubeCamera(.1, 40, rt); kk.position.set(0, 1.9, 0);
    const gizle = sahne.children.filter((o) => o.geometry && (o.material === heykelM || o.material === kaideM)); gizle.forEach((o) => o.visible = false);
    const g = zM.uniforms.guc.value; zemMat.forEach((m) => { m.uniforms.guc.value = 0; }); sahne.add(kk); kk.update(cizer, sahne); sahne.remove(kk); zemMat.forEach((m) => { m.uniforms.guc.value = g; }); gizle.forEach((o) => o.visible = true);
    const pm = new PMREMGenerator(cizer), yeni = pm.fromCubemap(rt.texture); pm.dispose(); rt.dispose();
    if (cevre) cevre.dispose(); cevre = yeni; [kaideM, heykelM, altinM].forEach((m) => { if (!m.envMap) m.needsUpdate = true; m.envMap = cevre.texture; }); kirli = true;
  }

  // ── Fotoğraflar: önce küçüğü, sonra yakındakinin ve görünenin netini yükler ──
  const kuyruk = []; let yuklenen = 0;
  function resimYukle(url) { return new Promise((ok, no) => { const i = new Image(); i.decoding = "async"; i.onload = () => (i.decode ? i.decode().catch(() => {}) : Promise.resolve()).then(() => ok(i)); i.onerror = no; i.src = url; }); }
  async function eserDoku(i, duzey) {
    const e = E[i], v = eserler[i]; if (!e || e.duzey >= duzey || e.bekle >= duzey) return; e.bekle = duzey;
    try {
      const im = await resimYukle(duzey ? v.orta || v.buyuk : v.kucuk); if (kapandi || e.duzey >= duzey) return;
      const t = new Texture(im); t.colorSpace = SRGBColorSpace; t.anisotropy = anizo; t.minFilter = LinearMipmapLinearFilter; t.needsUpdate = true;
      const eski = e.m.uniforms.harita.value; e.m.uniforms.harita.value = t; e.m.uniforms.oran.value = im.naturalWidth / im.naturalHeight; if (duzey) e.net = t; else e.kucuk = t; if (eski && eski !== e.kucuk) eski.dispose(); e.duzey = duzey; if (!e.ac) e.ac = performance.now(); kirli = true;
    } catch (_) { e.bekle = -1; }
  }
  const kaynakSira = () => E.map((e, i) => [i, e ? e.yer.distanceTo(kam.position) + (bakisDisi(e) ? 8 : 0) : 99]).sort((a, b) => a[1] - b[1]).map((x) => x[0]);
  const bakisDisi = (e) => { const d = e.yer.clone().sub(kam.position); return d.dot(new Vector3(-Math.sin(yon), 0, -Math.cos(yon))) < 0; };
  let netCalisiyor = false;
  async function netlestir() { // aynı anda en çok iki yükleme; telefonda yalnızca yakındakiler
    if (netCalisiyor || kapandi) return; netCalisiyor = true;
    const s = kaynakSira().filter((i) => E[i] && E[i].duzey < 1 && E[i].yer.distanceTo(kam.position) < (mobil ? 6.5 : muze ? 11 : 40)).slice(0, mobil ? 3 : muze ? 8 : 24);
    for (let i = 0; i < s.length && !kapandi; i += 2) await Promise.all(s.slice(i, i + 2).map((x) => eserDoku(x, 1)));
    if (muze) E.forEach((e, i) => { if (e.duzey === 1 && e.kucuk && i !== yakin && e.yer.distanceTo(kam.position) > (mobil ? 9 : 17)) { e.m.uniforms.harita.value = e.kucuk; e.net.dispose(); e.net = null; e.duzey = 0; e.bekle = 0; } });   // uzaktakinin büyüğü bellekten çıkar
    netCalisiyor = false;
  }

  // ── Ziyaretçi ──
  const poz = new Vector3(0, GOZ, R - 1.7); let yon = 0, egim = .02, hYon = 0, hEgim = .02, goz = GOZ, hGoz = GOZ;
  const hiz = new Vector2(), istek = new Vector2(); let tur = null, kirli = true, kapandi = false, duraklat = false, hazir = false, gorunur = true, fov = 60, enBoy = 1.6;
  const YARI = .38;
  /* Yürünebilir alan: işaretli uzaklık. Artı değer dışarıda demek. Salonlar ve geçitler birleşir, kaide ve oturaklar çıkarılır. */
  const kutuUzak = (x, y, a, b) => { const dx = Math.abs(x) - a, dy = Math.abs(y) - b; return Math.min(Math.max(dx, dy), 0) + Math.hypot(Math.max(dx, 0), Math.max(dy, 0)); }, DR = R + .55 + PANEL;   // DR: kare salonun ortası
  const alan = (x, z) => {
    const r = Math.hypot(x, z); let d = r - (R - .62), engel = Math.max(KAIDE + YARI - r, ortuDis(x, z));
    if (muze && r > R - 1.4) for (const s of SALON) { if (!s) continue; const u = x * s.s + z * s.c, v = x * s.c - z * s.s; if (u < 0) continue; d = Math.min(d, kutuUzak(u - R, v, 1.5, KEMER.w - .42), kutuUzak(u - DR, v, PANEL - .55, PANEL - .55)); engel = Math.max(engel, .82 + YARI - Math.hypot(u - DR, v)); }
    return Math.max(d, engel);
  };
  const ortuDis = (x, z) => .95 - Math.hypot(x - 1.35, z - 1.25);       // örtünün yere sarkan kısmı
  /* Noktanın bulunduğu salon: -1 ana salon. */
  const odaBul = (x, z) => { if (muze) for (let i = 0; i < SALON.length; i++) { const s = SALON[i]; if (s && x * s.s + z * s.c > R + .28 && Math.abs(x * s.c - z * s.s) < PANEL + .1) return i; } return -1; };
  const icMi = (x, z) => { if (Math.hypot(x, z) < R) return true; for (const s of SALON) { if (!s) continue; const u = x * s.s + z * s.c, v = Math.abs(x * s.c - z * s.s); if (u > R - .3 && ((u < R + .6 && v < KEMER.w) || (u >= R + .54 && u < R + .56 + 2 * PANEL && v < PANEL + .02))) return true; } return false; };
  const gorurMu = (a, b) => { if (!muze) return true; for (let i = 1; i < 60; i++) { const k = i / 60; if (!icMi(a.x + (b.x - a.x) * k, a.z + (b.z - a.z) * k)) return false; } return true; };
  const yerel = (i, u, v) => { const s = SALON[i]; return new Vector3(s.s * u + s.c * v, GOZ, s.c * u - s.s * v); };
  function it(p) { for (let k = 0; k < 6; k++) { const d = alan(p.x, p.z); if (d <= 0) return; const h = .01, gx = (alan(p.x + h, p.z) - alan(p.x - h, p.z)) / (2 * h), gz = (alan(p.x, p.z + h) - alan(p.x, p.z - h)) / (2 * h), l = Math.hypot(gx, gz); if (l < 1e-6) { p.x += .01; p.z += .01; continue; } p.x -= gx / l * d; p.z -= gz / l * d; } }
  function bakisNoktasi(i) {
    const e = E[i], tv = Math.tan(fov * Math.PI / 360), th = tv * enBoy, d = kis(Math.max((e.h / 2 + .14) / tv * (enBoy < .8 ? 1.2 : 1.34), (e.w / 2 + .16) / th * 1.12), 1.7, e.salon >= 0 ? 5.2 : R - KAIDE - .7);
    const p = e.yer.clone().addScaledVector(e.on, d); p.y = ESER_GOZ; it(p); const f = e.yer.clone().sub(p); return { p, yon: Math.atan2(-f.x, -f.z), egim: Math.atan2(MERKEZ - ESER_GOZ - (sec.altPay ? sec.altPay() : 0) * 2 * d * tv, Math.hypot(f.x, f.z)) };
  }
  function git(i, hemen) {
    const h = bakisNoktasi(i); hedefNet(i); if (az || hemen) { poz.copy(h.p); yon = hYon = h.yon; egim = hEgim = h.egim; hGoz = goz = ESER_GOZ; tur = null; kirli = true; return; }
    if (muze && (e_(i).salon >= 0 || odaBul(poz.x, poz.z) >= 0)) { yolaCik(h, i); return; }
    const r0 = Math.hypot(poz.x, poz.z), r1 = Math.hypot(h.p.x, h.p.z), a0 = Math.atan2(poz.x, poz.z), da = aciFark(a0, Math.atan2(h.p.x, h.p.z)), uz = Math.abs(da) * (r0 + r1) / 2 + Math.abs(r1 - r0);
    tur = { t: 0, s: kis(uz / 2.6, 1.0, 4.2), r0, r1, a0, da, y0: yon, dy: aciFark(yon, h.yon), e0: egim, e1: h.egim, ic: Math.min(r0, r1) - kis(Math.abs(da) * 1.1, 0, 1.6), i }; kirli = true;
  }
  const e_ = (i) => E[i];
  /* Salonlar arasında yürüyüş: kapılardan geçen, ortadaki kaidenin çevresini dolanan yumuşak bir yol. */
  function yolaCik(h, i) {
    const n = [poz.clone().setY(GOZ)], o0 = odaBul(poz.x, poz.z), o1 = odaBul(h.p.x, h.p.z), son = () => n[n.length - 1], puf = (a, b, o) => { const m = yerel(o, DR, 0), y = b.clone().sub(a), l = y.length(); if (l < .5) return; y.divideScalar(l); const k = kis(m.clone().sub(a).dot(y), 0, l), q = a.clone().addScaledVector(y, k), f = q.clone().sub(m); f.y = 0; if (k > .3 && k < l - .3 && f.length() < 1.5) { if (f.length() < .05) f.set(y.z, 0, -y.x); n.push(m.add(f.setLength(1.75)).setY(GOZ)); } };
    if (o0 === o1 && o0 >= 0) puf(n[0], h.p, o0);
    else {
      if (o0 >= 0) { const c = yerel(o0, R + 1.5, 0); puf(n[0], c, o0); if (son().distanceTo(c) > .6) n.push(c); n.push(yerel(o0, R - 1.5, 0)); }
      const hd = o1 >= 0 ? yerel(o1, R - 1.5, 0) : h.p, s = son(), a0 = Math.atan2(s.x, s.z), r0 = Math.hypot(s.x, s.z), r1 = Math.hypot(hd.x, hd.z), da = aciFark(a0, Math.atan2(hd.x, hd.z)), k = Math.floor(Math.abs(da) / .5);
      for (let j = 1; j <= k; j++) { const t = j / (k + 1), r = Math.max(3.5, r0 + (r1 - r0) * t - Math.sin(t * Math.PI) * Math.min(1.6, Math.abs(da))), a = a0 + da * t; n.push(new Vector3(Math.sin(a) * r, GOZ, Math.cos(a) * r)); }
      if (o1 >= 0) { if (son().distanceTo(hd) > .6) n.push(hd); const c = yerel(o1, R + 1.5, 0); n.push(c); puf(c, h.p, o1); }
    }
    if (son().distanceTo(h.p) > .15 || n.length < 2) n.push(h.p.clone().setY(GOZ));
    const egri = new CatmullRomCurve3(n, false, "centripetal"), boy = egri.getLength(); tur = { yol: egri, t: 0, s: kis(boy / 3, .9, 7.5), i, h, e0: egim, dur: h.gozle ? 0 : 1 }; kirli = true;
  }
  /* Hızlanma, sabit yürüyüş, yavaşlama. */
  const yuruT = (t) => { const a = .16, b = .30, v = 1 / (1 - a / 2 - b / 2); return t < a ? v * t * t / (2 * a) : t < 1 - b ? v * (t - a / 2) : 1 - v * (1 - t) * (1 - t) / (2 * b); };
  function yolAdim(dt) {
    tur.t = Math.min(1, tur.t + dt / tur.s); const p = tur.yol.getPointAt(kis(yuruT(tur.t), 0, 1)); poz.x = p.x; poz.z = p.z; it(poz);
    const v = tur.yol.getTangentAt(kis(yuruT(Math.min(1, tur.t + .05)), 0, 1)), don = tur.t < .70 && tur.s > 1.2, hy = don ? Math.atan2(-v.x, -v.z) : tur.h.yon, f = aciFark(yon, hy); tur.w = (tur.w || 0) + (kis(f * 2.6, -1.9, 1.9) - (tur.w || 0)) * (1 - Math.exp(-dt * 5)); yon += tur.w * dt; hYon = yon;   // baş en çok saniyede 110 derece döner
    egim += ((don ? 0 : tur.h.egim) - egim) * (1 - Math.exp(-dt * 3.2)); hEgim = egim; hGoz = tur.i >= 0 && tur.t > .7 ? ESER_GOZ : GOZ;
    if (tur.t >= 1 && Math.abs(f) < .012 && Math.abs(tur.w) < .05) { tur = null; netlestir(); }
  }
  const hedefNet = (i) => { eserDoku(i, 1); };
  function turAdim(dt) {
    if (tur.yol) { yolAdim(dt); return; }
    tur.t = Math.min(1, tur.t + dt / tur.s); const t = yum(tur.t), a = tur.a0 + tur.da * t, r = Math.max(KAIDE + .75, tur.r0 + (tur.r1 - tur.r0) * t - (Math.min(tur.r0, tur.r1) - tur.ic) * Math.sin(t * Math.PI));
    poz.x = Math.sin(a) * r; poz.z = Math.cos(a) * r; it(poz); yon = hYon = tur.y0 + tur.dy * yum(kis(tur.t * 1.12, 0, 1)); egim = hEgim = tur.e0 + (tur.e1 - tur.e0) * t; hGoz = tur.i >= 0 && tur.t > .35 ? ESER_GOZ : tur.i < 0 ? GOZ : hGoz;
    if (tur.t >= 1) { tur = null; netlestir(); }
  }
  let yakin = -1;
  function yakinBul() {
    let en = -1, puan = 9; const b = new Vector3(-Math.sin(yon), 0, -Math.cos(yon));
    E.forEach((e, i) => { if (!e || (tur && (tur.i >= 0 || tur.yol) && (i !== tur.i || tur.t < .6))) return; const d = e.yer.clone().sub(poz); d.y = 0; const u = d.length(); if (d.dot(e.on) > 0 || u > Math.max(enBoy < .8 ? 5.4 : 4.1, e.w * 1.55)) return; const c = d.divideScalar(u).dot(b); if (c < .80) return; const s = u * .5 + (1 - c) * 9; if (s < puan) { puan = s; en = i; } });
    if (en !== yakin) { yakin = en; E.forEach((e, i) => { if (e) e.hedefVurgu = i === en ? 1 : 0; }); if (en >= 0) hedefNet(en); olay.yakin && olay.yakin(en); kirli = true; }
  }

  let oda_ = -2; const odaBak = () => { const o = odaBul(poz.x, poz.z); if (o !== oda_) { oda_ = o; olay.salon && olay.salon(o); netlestir(); } };

  // ── Kalite: kare süresine göre çözünürlük ve yansıma boyu ──
  const KADEME = [[.75, .22], [1, .28], [1.25, .34], [1.5, .42], [2, .5]]; let kademe = sec.kademe != null ? sec.kademe : mobil ? 3 : 4, gen = 1, yuk = 1; const sureler = []; let iyi = 0;
  function boyutla(w, h) { if (w) { gen = w; yuk = h; } const [pr, yr] = KADEME[kademe], p = Math.min(devicePixelRatio || 1, pr); cizer.setPixelRatio(p); cizer.setSize(gen, yuk, false); yh.setSize(Math.max(64, Math.round(gen * p * yr / Math.min(1, p / pr + .0001) * Math.min(1, p / pr))), Math.max(64, Math.round(yuk * p * yr))); enBoy = gen / yuk; fov = enBoy < .7 ? 74 : enBoy < 1.1 ? 66 : enBoy > 2.1 ? 50 : 58; kam.fov = fov; kam.aspect = enBoy; kam.updateProjectionMatrix(); zemMat.forEach((m) => { m.uniforms.boy.value.set(gen, yuk); }); kirli = true; if (duraklat && hazir) ciz(); }
  function olc(ms) {
    if (sec.kademe != null || ms > 400) return; sureler.push(ms); if (sureler.length < 24) return; const s = sureler.sort((a, b) => a - b)[12]; sureler.length = 0;
    if (s > 25 && kademe > 0) { kademe--; iyi = -6; boyutla(); } else if (s < 11 && kademe < (mobil ? 3 : 4)) { if (++iyi > 5) { kademe++; iyi = -30; boyutla(); } } else iyi = Math.min(iyi, 0);
  }
  // ── Döngü: yalnızca bir şey kımıldarken çizer ──
  let son = 0, kare = 0, hareketli = false, cizim = 0;
  function dongu(an) {
    if (kapandi) return; kare = requestAnimationFrame(dongu); if (duraklat || !gorunur) { son = an; return; }
    const ham = an - son; son = an; const dt = Math.min(.12, ham / 1000); if (hareketli) olc(ham);
    let har = false;
    if (tur) { turAdim(dt); har = true; }
    else {
      const f = 1 - Math.exp(-dt * 9), hx = istek.x, hy = istek.y; hiz.x += (hx - hiz.x) * f; hiz.y += (hy - hiz.y) * f;
      if (hiz.lengthSq() > 1e-5) { if (hGoz === ESER_GOZ) hGoz = GOZ; const s = Math.sin(yon), c = Math.cos(yon), v = 2.5 * dt; poz.x += (hiz.x * c - hiz.y * s) * v; poz.z += (-hiz.x * s - hiz.y * c) * v; it(poz); har = true; }
      const g = 1 - Math.exp(-dt * 14), dy = hYon - yon, de = hEgim - egim; if (Math.abs(dy) + Math.abs(de) > 1e-4) { yon += dy * g; egim += de * g; har = true; }
      if (Math.abs(hGoz - goz) > .001) har = true;
    }
    goz += (hGoz - goz) * (1 - Math.exp(-dt * 8));
    E.forEach((e) => { if (!e) return; if (e.ac) { const k = e.m.uniforms.acilma; if (k.value < 1) { k.value = Math.min(1, (an - e.ac) / (az ? 1 : 900)); har = true; } } if (Math.abs(e.hedefVurgu - e.vurgu) > .004) { e.vurgu += (e.hedefVurgu - e.vurgu) * (az ? 1 : 1 - Math.exp(-dt * 5)); e.m.uniforms.vurgu.value = e.vurgu; e.duvar && e.duvar(e.vurgu); har = true; } });
    if (har || kirli) { if (muze) odaBak(); yakinBul(); kirli = false; ciz(); if (har && Math.random() < .03) netlestir(); }
    hareketli = har;
  }
  /* Bir salonun içindeyken bitişik iki salon kapıdan görünmez: çizilmez. */
  let gosterilen = -9; function salonGoster() {
    const o = odaBul(poz.x, poz.z); if (o === gosterilen) return; gosterilen = o; const n = salonlar.length;
    for (let i = 0; i < n; i++) { const u = Math.abs(i - o), a = o < 0 || i === o || Math.min(u, n - u) > 1; if (altinO[i + 1]) altinO[i + 1].visible = a; (SALON[i] && SALON[i].ek || []).forEach((x) => { x.visible = a; }); E.forEach((e) => { if (e && e.salon === i) e.ob.visible = a; }); }
  }
  function ciz() { if (muze) salonGoster(); kam.position.set(poz.x, goz, poz.z); kam.rotation.set(egim, yon, 0); yansit(); cizer.render(sahne, kam); cizim++; }

  // ── İlk açılış ──
  boyutla(sec.w || tuval.clientWidth || 800, sec.h || tuval.clientHeight || 450);
  kam.position.copy(poz); toplam += ortada.length; ilerle();
  await Promise.all(ortada.map((i) => eserDoku(i, 0).then(() => { biten++; ilerle(); })));
  ortada.forEach((i) => { E[i].m.uniforms.acilma.value = 1; }); cevreCek(); cevreCek(); ciz(); hazir = true;
  kare = requestAnimationFrame((t) => { son = t; dongu(t); });
  (async () => { // ana salon açıldıktan sonra öteki salonların küçük görselleri sırayla gelir
    const s = E.map((e, i) => i).filter((i) => E[i] && E[i].duzey < 0); while (s.length && !kapandi) { s.sort((a, b) => E[a].yer.distanceTo(poz) - E[b].yer.distanceTo(poz)); await Promise.all(s.splice(0, 3).map((i) => eserDoku(i, 0))); }
  })().then(netlestir);

  const isinci = new Raycaster(), imlec = new Vector2(), hedefler = E.filter(Boolean).map((e) => e.ob);
  return {
    R, N, kapilar: kapilar.length, git, boyutla, istek: (x, y) => { istek.set(x, y); if (x || y) tur = null; kirli = true; }, yer: () => ({ x: poz.x, z: poz.z, yon, egim, goz }),
    bak(dx, dy) { if (tur) { tur.itme = (tur.itme || 0) + Math.abs(dx) + Math.abs(dy); if (tur.itme < .16) return; tur = null; } hYon += dx; hEgim = kis(hEgim + dy, -.95, .85); kirli = true; }, yukselt(d) { hGoz = kis(hGoz + d, 1.05, 2.3); kirli = true; },
    hangisi(x, y) { imlec.set(x, y); isinci.setFromCamera(imlec, kam); const h = isinci.intersectObjects(hedefler, false)[0]; return h && gorurMu(kam.position, h.point.clone().addScaledVector(E[h.object.userData.eser].on, .1)) ? { i: h.object.userData.eser, d: h.distance } : null; },
    zemin(x, y) { imlec.set(x, y); isinci.setFromCamera(imlec, kam); const d = isinci.ray.direction, o = isinci.ray.origin; if (d.y > -.04) return null; let t = -o.y / d.y; if (muze) { const n = 80; for (let i = 1; i <= n; i++) if (!icMi(o.x + d.x * t * i / n, o.z + d.z * t * i / n)) { t *= (i - 1) / n; break; } } return new Vector3(o.x + d.x * t, GOZ, o.z + d.z * t); },
    yuru(p) { const h = p.clone(); it(h); const r0 = Math.hypot(poz.x, poz.z), r1 = Math.hypot(h.x, h.z), a0 = Math.atan2(poz.x, poz.z), da = aciFark(a0, Math.atan2(h.x, h.z)), uz = Math.abs(da) * (r0 + r1) / 2 + Math.abs(r1 - r0); if (az) { poz.copy(h); kirli = true; return; } if (muze && (odaBul(poz.x, poz.z) >= 0 || odaBul(h.x, h.z) >= 0)) { const f = h.clone().sub(poz); yolaCik({ p: h, yon: f.length() > .8 ? Math.atan2(-f.x, -f.z) : yon, egim: egim * .4 }, -1); return; } tur = { t: 0, s: kis(uz / 2.4, .6, 4), r0, r1, a0, da, y0: yon, dy: 0, e0: egim, e1: egim * .4, ic: Math.min(r0, r1), i: -1 }; kirli = true; },
    salonaGit(i, hemen) { const p = i >= 0 ? yerel(i, R + 1.9, 0) : new Vector3(0, GOZ, 4.6), b = i >= 0 ? yerel(i, R + 6, 0) : new Vector3(0, GOZ, 0), y = Math.atan2(p.x - b.x, p.z - b.z); it(p); if (az || hemen) { poz.copy(p); yon = hYon = y; egim = hEgim = 0; goz = hGoz = GOZ; tur = null; kirli = true; } else yolaCik({ p, yon: y, egim: 0 }, -1); },
    get oda() { return odaBul(poz.x, poz.z); }, gorurMu, alan,
    ayarla(o) { if (o.x != null) poz.x = o.x; if (o.z != null) poz.z = o.z; if (o.yon != null) yon = hYon = o.yon; if (o.egim != null) egim = hEgim = o.egim; if (o.goz != null) goz = hGoz = o.goz; tur = null; it(poz); kirli = true; ciz(); },
    durdur(d) { duraklat = d; if (!d) kirli = true; }, gorun(g) { gorunur = g; if (g) kirli = true; }, get yakin() { return yakin; }, get turda() { return !!tur; },
    adim: (sn) => { if (tur) turAdim(sn); },
    bilgi: () => ({ cizim, kademe, cagri: cizer.info.render.calls, ucgen: cizer.info.render.triangles, doku: cizer.info.memory.textures, geo: cizer.info.memory.geometries }), ciz, netlestir, cizer,
    kapat() { kapandi = true; cancelAnimationFrame(kare); E.forEach((e) => { if (e) { [e.net, e.kucuk].forEach((t) => t && t.dispose()); } }); at.forEach((x) => x.dispose && x.dispose()); if (cevre) cevre.dispose(); cizer.dispose(); cizer.forceContextLoss(); }
  };
}

/* Kemerin altın kasası: açıklığın çevresini dolaşan profil ve derin yan yüz. */
function kemerKasa(gr, derin = .55) {
  const yol = [], n = 28; yol.push([-KEMER.w, 0], [-KEMER.w, KEMER.y]); for (let i = 1; i < n; i++) { const a = Math.PI - i / n * Math.PI; yol.push([Math.cos(a) * KEMER.w, KEMER.y + Math.sin(a) * KEMER.w]); } yol.push([KEMER.w, KEMER.y], [KEMER.w, 0]);
  const pr = [[0, -derin], [0, gr + .05], [.02, gr + .075], [.05, gr + .08], [.075, gr + .062], [.10, gr + .062], [.12, gr + .085], [.155, gr + .08], [.17, gr + .06], [.17, -.05]], p = [], no = [];
  const dis = yol.map((q, i) => { const a = yol[Math.max(0, i - 1)], b = yol[Math.min(yol.length - 1, i + 1)], dx = b[0] - a[0], dy = b[1] - a[1], l = Math.hypot(dx, dy); return [-dy / l, dx / l]; });
  dis[0] = [-1, 0]; dis[1] = [-1, 0]; dis[yol.length - 1] = [1, 0]; dis[yol.length - 2] = [1, 0];
  const V = (i, j) => new Vector3(yol[i][0] + dis[i][0] * pr[j][0], yol[i][1] + dis[i][1] * pr[j][0], pr[j][1]);
  for (let j = 0; j < pr.length - 1; j++) { // kesitin yüz yönü, kemer boyunca yumuşak döner
    let nd = -(pr[j + 1][1] - pr[j][1]), nz = pr[j + 1][0] - pr[j][0]; const l = Math.hypot(nd, nz) || 1, s = j === 0 ? (nd < 0 ? 1 : -1) : j === pr.length - 2 ? (nd > 0 ? 1 : -1) : (nz >= 0 ? 1 : -1); nd *= s / l; nz *= s / l;
    const Y = (i) => new Vector3(dis[i][0] * nd, dis[i][1] * nd, nz);
    for (let i = 0; i < yol.length - 1; i++) {
      const a = V(i, j), b = V(i + 1, j), c = V(i + 1, j + 1), e = V(i, j + 1), n0 = Y(i), n1 = Y(i + 1), ters = b.clone().sub(a).cross(e.clone().sub(a)).dot(n0) < 0;
      for (const [q, m] of (ters ? [[a, n0], [c, n1], [b, n1], [a, n0], [e, n0], [c, n1]] : [[a, n0], [b, n1], [c, n1], [a, n0], [c, n1], [e, n0]])) { p.push(q.x, q.y, q.z); no.push(m.x, m.y, m.z); }
    }
  }
  const g = new BufferGeometry(); g.setAttribute("position", new BufferAttribute(new Float32Array(p), 3)); g.setAttribute("normal", new BufferAttribute(new Float32Array(no), 3)); return g;
}
/* Kapalı kadife perde: boğumlu pililer, tepeden vuran ışık. */
function perdeGeo() {
  const n = 220, m = 24, w = KEMER.w + .12, y1 = KEMER.y + KEMER.w + .1, p = [], u = [], l = [], ix = [];
  const z = (s, t) => { const x = s * 2 - 1, k = 1 - t; return .075 * (.55 + .45 * k) * Math.sin(x * 34 + .9 * Math.sin(x * 5) + .5 * k) + .03 * Math.sin(x * 81 + 1.3 * k) * k + .05 * Math.exp(-Math.pow(x * 26, 2)); };
  for (let j = 0; j <= m; j++) for (let i = 0; i <= n; i++) {
    const s = i / n, t = j / m, x = (s * 2 - 1) * w, y = t * y1, d = .002, eg = (z(s + d, t) - z(s - d, t)) / (2 * d * 2 * w), zz = z(s, t);
    p.push(x, y, zz); u.push(s * 3.4, y);
    const cukur = kis((zz + .10) / .19, 0, 1), I = (.32 + 1.9 * Math.pow(t, 2.2) + .75 * Math.exp(-t * 7)) * (.22 + .78 * cukur * cukur) * (.8 + .2 / (1 + eg * eg)); l.push(I, I * .72, I * .46);
  }
  for (let j = 0; j < m; j++) for (let i = 0; i < n; i++) { const a = j * (n + 1) + i, b = a + n + 1; ix.push(a, a + 1, b, a + 1, b + 1, b); }
  const g = new BufferGeometry(); g.setAttribute("position", new BufferAttribute(new Float32Array(p), 3)); g.setAttribute("uv", new BufferAttribute(new Float32Array(u), 2)); g.setAttribute("aIsik", new BufferAttribute(new Float32Array(l), 3)); g.setIndex(ix); g.computeVertexNormals(); return g;
}
/* Açık kemerin iki yanında, altın halkayla toplanmış dar perde. */
function yanPerdeGeo() {
  const n = 72, m = 40, y1 = KEMER.y + KEMER.w * .98, p = [], u = [], l = [], ix = [];
  const en = (y) => .195 * (1 - .52 * Math.exp(-Math.pow((y - 1.12) / .20, 2)) - .12 * Math.exp(-Math.pow((y - 1.12) / .62, 2))), z = (s, y) => (.050 * Math.sin(s * 25 + .5 * Math.sin(y * 2.1)) + .016 * Math.sin(s * 61 + y)) * (en(y) / .195) * (1 - .9 * kis((y - 2.45) / .55, 0, 1));
  for (let j = 0; j <= m; j++) for (let i = 0; i <= n; i++) {
    const s = i / n * 2 - 1, y = j / m * y1, w = en(y), zz = z(s, y); p.push(s * w, y, zz + (1 - s * s) * .035); u.push(i / n * .5, y);
    const c = kis((zz / (w / .195) + .066) / .132, 0, 1), I = (.55 + .9 * Math.pow(y / y1, 2) + .8 * Math.exp(-y * 4.5)) * (.18 + .82 * c * c) * (1 - .45 * Math.exp(-Math.pow((y - 1.12) / .07, 2))); l.push(I, I * .72, I * .47);
  }
  for (let j = 0; j < m; j++) for (let i = 0; i < n; i++) { const a = j * (n + 1) + i, b = a + n + 1; ix.push(a, a + 1, b, a + 1, b + 1, b); }
  return cisimYap(p, u, l, ix);
}
function cisimYap(p, u, l, ix) { const g = new BufferGeometry(); g.setAttribute("position", new BufferAttribute(new Float32Array(p), 3)); g.setAttribute("uv", new BufferAttribute(new Float32Array(u), 2)); g.setAttribute("aIsik", new BufferAttribute(new Float32Array(l), 3)); g.setIndex(ix); g.computeVertexNormals(); return g; }
/* Salonun ortasındaki dilimli yuvarlak oturak. */
function pufGeo() {
  const n = 144, D = 12, yol = [], p = [], u = [], l = [], ix = [], R = .82, H = .40, k = .075;
  for (let i = 0; i <= 6; i++) yol.push([R - .012 + .012 * Math.sin(i / 6 * Math.PI), i / 6 * (H - k), 0]); for (let i = 1; i <= 7; i++) { const a = i / 7 * Math.PI / 2; yol.push([R - .012 - k + k * Math.cos(a), H - k + k * Math.sin(a), i / 7]); } for (let i = 1; i <= 9; i++) yol.push([(R - .012 - k) * (1 - i / 9), H + .012 * Math.sin(i / 9 * Math.PI), 1]);
  let boy = 0; yol.forEach(([r, y, ust], j) => { if (j) boy += Math.hypot(r - yol[j - 1][0], y - yol[j - 1][1]); for (let i = 0; i <= n; i++) {
    const a = i / n * TAU, q = Math.abs(((a / TAU * D) % 1) - .5), uz = (.5 - q) * TAU / D * Math.max(r, .05), dk = Math.exp(-Math.pow(uz / .022, 2)), or = Math.exp(-Math.pow(r / .05, 2)) * ust, e = 1 - .024 * dk * (r / R);
    p.push(Math.cos(a) * r * e, y - ust * (.016 * dk + .03 * or), Math.sin(a) * r * e); u.push(a * R / 2, boy); const I = (.30 + .62 * ust + .35 * Math.exp(-y * 14)) * (1 - .55 * dk) * (1 - .6 * or); l.push(I, I * .73, I * .5);
  } });
  for (let j = 0; j < yol.length - 1; j++) for (let i = 0; i < n; i++) { const a = j * (n + 1) + i, b = a + n + 1; ix.push(a, b, a + 1, a + 1, b, b + 1); }
  return cisimYap(p, u, l, ix);
}
/* Kare salonun kapılı ön duvarı: ortada kemerli panel, iki yanda yarım panel. */
function onDuvarGeo() {
  const g = buk(bol(new ShapeGeometry(kemerSekli(), 20), 3), 0), P = PANEL, k = Array.from(g.attributes.position.array), n = Array.from(g.attributes.normal.array), u = Array.from(g.attributes.uv.array);
  for (const [x0, u0] of [[-P, .5], [P / 2, 0]]) for (const [a, b] of [[0, 0], [1, 0], [1, 1], [0, 0], [1, 1], [0, 1]]) { k.push(x0 + a * P / 2, b * YUKSEK, 0); n.push(0, 0, 1); u.push(u0 + a / 2, b); }
  g.setAttribute("position", new BufferAttribute(new Float32Array(k), 3)); g.setAttribute("normal", new BufferAttribute(new Float32Array(n), 3)); g.setAttribute("uv", new BufferAttribute(new Float32Array(u), 2)); return g.rotateY(Math.PI);
}
function cisimOku(b) {
  const d = new DataView(b), n = d.getUint32(0, true), r = []; let o = 4;
  for (let k = 0; k < n; k++) {
    const v = d.getUint32(o, true), t = d.getUint32(o + 4, true), a = [0, 1, 2].map((i) => d.getFloat32(o + 8 + i * 4, true)), c = [0, 1, 2].map((i) => d.getFloat32(o + 20 + i * 4, true)); o += 32;
    const q = new Uint16Array(b, o, v * 3), P = new Float32Array(v * 3), U = new Float32Array(v * 2); for (let i = 0; i < v * 3; i++) P[i] = a[i % 3] + q[i] / 65535 * (c[i % 3] - a[i % 3]); o += v * 6;
    const e = new Uint8Array(b, o, v * 3), L = new Float32Array(v * 3); for (let i = 0; i < v * 3; i++) L[i] = Math.pow(e[i] / 255, 2) * (ENCOK.ortu || 1); o += v * 3; o += (4 - (o & 3)) & 3;
    const g = new BufferGeometry(), ix = new Uint16Array(b, o, t * 3); o += t * 6; o += (4 - (o & 3)) & 3;
    if (k === 0) for (let i = 0; i < v; i++) { U[i * 2] = (i % 73) / 72 * 2.7; U[i * 2 + 1] = Math.floor(i / 73) / 62 * 2.2; }
    g.setAttribute("position", new BufferAttribute(P, 3)); g.setAttribute("uv", new BufferAttribute(U, 2)); g.setAttribute("aIsik", new BufferAttribute(L, 3)); g.setIndex(new BufferAttribute(ix.slice(), 1)); g.computeVertexNormals(); r.push(g);
  }
  return r;
}
