/* VİTRUDİO Academy kampüsü: sahnenin kendisi. Işık ve gölge Blender'da hesaplandı, burada yalnız gösterilir.
   kur(kap, secenek) -> { git(ad|null), dur(), olc() } */
import { WebGLRenderer, Scene, PerspectiveCamera, Mesh, BufferGeometry, BufferAttribute, InstancedBufferGeometry, InstancedBufferAttribute, PlaneGeometry, ShaderMaterial, Texture, Vector3, Vector2, Vector4, Raycaster, BoxGeometry, MeshBasicMaterial, RepeatWrapping, ClampToEdgeWrapping, NoColorSpace, DoubleSide, FrontSide, GLSL3, ColorManagement, Color, LinearMipmapLinearFilter } from "three";
import { GLTFLoader } from "three/addons/loaders/GLTFLoader.js";
import gsap from "gsap";
ColorManagement.enabled = false;

const TAU = Math.PI * 2, kis = (x, a, b) => Math.min(b, Math.max(a, x));
const HAVA = `uniform vec2 sis; uniform vec4 kenar; vec3 hava(vec3 c,float d,float g){float f=.30*pow(clamp((d-sis.x)/(sis.y-sis.x),0.,1.),1.5)*g;c=mix(c,vec3(.290,.149,.173),f);vec2 k=gl_FragCoord.xy*kenar.xy;return mix(vec3(.129,.031,.051),c,max(kenar.z,smoothstep(0.,.06,min(k.x,1.-k.x))*smoothstep(0.,.16,k.y)*smoothstep(0.,.05,1.-k.y)));}`;
/* Bölüm -> bina, bakış açısı (hedef, açı, yükseklik, uzaklık), tabela noktası */
export const BOLUM = {
  rehber: { bina: ["ana_bina"], tabela: [0, 41, 0], bak: { x: 0, y: 14, z: 4, az: -.10, el: .24, uz: 118 } },
  arac: { bina: ["arac_kutuphanesi"], tabela: [40, 20, 13], bak: { x: 56, y: 6, z: 18, az: -.42, el: .27, uz: 108 } },
  yazi: { bina: ["dergi_evi", "dergi_eki"], tabela: [62, 19.5, 52], bak: { x: 55, y: 5, z: 54, az: -.34, el: .30, uz: 92 } },
  lab: { bina: ["cam_galeri"], tabela: [-65, 14.5, 41], bak: { x: -62, y: 4, z: 42, az: -.36, el: .34, uz: 88 } },
  deney: { bina: ["deney_merkezi"], tabela: [-51, 18.5, 18], bak: { x: -49, y: 7, z: 20, az: .16, el: .26, uz: 92 } }
};
const BOY = { ana_bina: 34, bati_kanat: 14, dogu_kanat: 14, deney_merkezi: 17, arac_kutuphanesi: 17, arka_bina_bati: 16, arka_bina_dogu: 16, cam_galeri: 12, arastirma_evi: 15, dergi_evi: 16, dergi_eki: 11 };

async function getir(yol, ilerle) {
  const y = await fetch(yol); if (!y.ok) throw new Error(yol + " " + y.status);
  if (!y.body) return y.arrayBuffer();
  const o = y.body.getReader(), p = []; let n = 0;
  for (;;) { const { done, value } = await o.read(); if (done) break; p.push(value); n += value.length; ilerle(value.length); }
  const a = new Uint8Array(n); let k = 0; for (const x of p) { a.set(x, k); k += x.length; } return a.buffer;
}
async function glb(yol, ilerle) {                                  // dosya gzip'li durur; sunucu açtıysa olduğu gibi okunur
  let a = await getir(yol, ilerle); const b = new Uint8Array(a, 0, 2);
  if (b[0] === 31 && b[1] === 139) a = await new Response(new Blob([a]).stream().pipeThrough(new DecompressionStream("gzip"))).arrayBuffer();
  coz(a); return new Promise((t, r) => new GLTFLoader().parse(a, "", (g) => t(g.scene), r));
}
function coz(a) {                                                  // paketle.py'nin fark ve bayt düzlemi dönüşümünü geri alır
  const w = new DataView(a), n = w.getUint32(12, true), j = JSON.parse(new TextDecoder().decode(new Uint8Array(a, 20, n))), t0 = 28 + n;
  for (const e of j.accessors) {
    const v = j.bufferViews[e.bufferView], bt = { 5121: 1, 5123: 2, 5125: 4 }[e.componentType], st = v.byteStride || { SCALAR: 1, VEC2: 2, VEC3: 3, VEC4: 4 }[e.type] * bt, k = st / bt, m = e.count, bas = t0 + v.byteOffset, d = new Uint8Array(a, bas, m * st), x = d.slice(), y = new Uint8Array(m * st);
    for (let b = 0; b < st; b++) for (let i = 0, p = b * m, q = b; i < m; i++, p++, q += st) y[q] = x[p];
    const T = bt === 1 ? Uint8Array : bt === 2 ? Uint16Array : Uint32Array, z = new T(y.buffer), o = new T(k);
    for (let i = 0, p = 0; i < m; i++) for (let c = 0; c < k; c++, p++) { const h = bt === 1 ? z[p] : (z[p] >>> 1) ^ -(z[p] & 1); z[p] = o[c] = o[c] + h; }
    d.set(y);
  }
}
function doku(yol, ilerle, tekrar) {
  return getir(yol, ilerle).then((a) => new Promise((t, r) => {
    createImageBitmap(new Blob([a], { type: "image/webp" }), { imageOrientation: "flipY", premultiplyAlpha: "none", colorSpaceConversion: "none" }).then((g) => { const d = new Texture(g); d.flipY = false; d.needsUpdate = true; d.colorSpace = NoColorSpace; d.wrapS = d.wrapT = tekrar ? RepeatWrapping : ClampToEdgeWrapping; d.minFilter = LinearMipmapLinearFilter; t(d); }, r);
  }));
}

export async function kur(kap, { kok = "", hafif = false, sakin = false, boyutlar = {}, ilerleme = () => {}, tabela = () => {}, ustunde = () => {}, basildi = () => {}, oynadi = () => {}, gomulu = false, ucus = false, surum = "", bolumler = Object.keys(BOLUM) } = {}) {
  const ek = hafif ? "-k" : "", dosya = ["kampus.bin", `isik${ek}.webp`, `zemin${ek}.webp`, `agac${ek}.webp`, "desen.webp", "logo.webp"]; if (!hafif) dosya.push("ince.bin");
  const toplam = dosya.reduce((s, d) => s + (boyutlar[d] || 0), 0); let inen = 0; const il = (n) => { inen += n; ilerleme(toplam ? Math.min(1, inen / toplam) : 0, inen); };
  const cizer = new WebGLRenderer({ antialias: true, alpha: false, powerPreference: "high-performance" });
  cizer.setClearColor(new Color(0x21080d), 1); const tuval = cizer.domElement; const enb = cizer.capabilities.getMaxAnisotropy();
  const sr = surum ? "?v=" + surum : "";
  const [bina, isik, zemin, agac, desen, logo, yer, ince] = await Promise.all([glb(kok + "kampus.bin" + sr, il), doku(kok + `isik${ek}.webp` + sr, il), doku(kok + `zemin${ek}.webp` + sr, il), doku(kok + `agac${ek}.webp` + sr, il), doku(kok + "desen.webp" + sr, il, true), doku(kok + "logo.webp" + sr, il), fetch(kok + "yerler.json" + sr).then((r) => r.json()), hafif ? null : glb(kok + "ince.bin" + sr, il)]);
  zemin.anisotropy = Math.min(4, enb); desen.anisotropy = Math.min(4, enb); isik.anisotropy = Math.min(2, enb);
  const S = new Scene(), K = new PerspectiveCamera(18, 1, 20, 700), sis = { value: new Vector2(200, 460) }, kenar = { value: new Vector4(1, 1, gomulu ? 0 : 1, 0) }, U = {};

  /* --- binalar */
  const binaMat = (v, o) => new ShaderMaterial({ glslVersion: GLSL3, side: FrontSide, uniforms: { isik: { value: isik }, desen: { value: desen }, sis, kenar, vurgu: v, olcek: { value: o } },
    vertexShader: `in vec4 color; in vec2 uv1; uniform float olcek; out vec2 a; out vec2 b; out vec3 r; out float d; flat out float k;
      void main(){k=floor(color.a*255./32.+.5);float m=mod(k,4.);vec2 s=m<1.5?vec2(3.8,3.36):m<2.5?vec2(2.88,1.92):vec2(2.);a=uv*olcek/s;b=uv1;r=color.rgb;vec4 p=modelViewMatrix*vec4(position,1.);d=length(p.xyz);gl_Position=projectionMatrix*p;}`,
    fragmentShader: `precision highp float; in vec2 a; in vec2 b; in vec3 r; in float d; flat in float k; out vec4 cik; uniform sampler2D isik; uniform sampler2D desen; uniform float vurgu; ${HAVA}
      void main(){vec3 t=texture(desen,a).rgb,l=texture(isik,b).rgb;vec3 c=k>3.5?l:r;float m=mod(k,4.);float g=m<.5?.5:m<1.5?t.r:m<2.5?t.g:t.b;c*=mix(1.,g*2.,.9);c=c*(1.+.34*vurgu)+vec3(.030,.019,.010)*vurgu;cik=vec4(hava(c,d,1.),1.);}` });
  const kume = {}; for (const [b, t] of Object.entries(BOLUM)) if (bolumler.includes(b)) for (const n of t.bina) kume[n] = b;
  for (const b of Object.keys(BOLUM)) U[b] = { value: 0 };
  const sifir = { value: 0 }; let ucgen = 0;
  for (const g of [bina, ince]) if (g) g.traverse((m) => { if (!m.isMesh) return; m.material = binaMat(kume[m.name] ? U[kume[m.name]] : sifir, m.userData.uvOlcek || 1); ucgen += m.geometry.index.count / 3; m.matrixAutoUpdate = false; m.updateMatrix(); });
  S.add(bina); if (ince) S.add(ince);

  /* --- zemin: tepeden pişmiş tek doku, kenarı sayfa rengine erir */
  const zg = new PlaneGeometry(240, 240).rotateX(-Math.PI / 2);
  S.add(new Mesh(zg, new ShaderMaterial({ glslVersion: GLSL3, uniforms: { zemin: { value: zemin }, desen: { value: desen }, sis, kenar }, vertexShader: `out vec2 a; out float d; void main(){a=uv;vec4 p=modelViewMatrix*vec4(position,1.);d=length(p.xyz);gl_Position=projectionMatrix*p;}`,
    fragmentShader: `precision highp float; in vec2 a; in float d; out vec4 cik; uniform sampler2D zemin; uniform sampler2D desen; ${HAVA} void main(){float r=length(a-.5)*2.;float e=1.-smoothstep(.78,1.,r);vec3 c=texture(zemin,a).rgb;float g=texture(desen,a*170.).b*2.;c*=mix(1.,g,.55*e);cik=vec4(hava(c,d,e),1.);}` })));

  /* --- ağaçlar: her ağaç bakılan yöne göre değişen tek kart */
  const n = yer.agac.length, kg = new InstancedBufferGeometry(); kg.setAttribute("position", new BufferAttribute(new Float32Array([-.5, -.5, 0, .5, -.5, 0, .5, .5, 0, -.5, .5, 0]), 3)); kg.setIndex([0, 1, 2, 0, 2, 3]);
  const y0 = new Float32Array(n * 3), y1 = new Float32Array(n * 3); yer.agac.forEach((q, i) => { y0.set([q[1], q[5], q[2]], i * 3); y1.set([q[0], q[3], q[4]], i * 3); });
  kg.setAttribute("yer", new InstancedBufferAttribute(y0, 3)); kg.setAttribute("ozl", new InstancedBufferAttribute(y1, 3)); kg.instanceCount = n; const nt = yer.tur.length;
  const agacMat = new ShaderMaterial({ glslVersion: GLSL3, side: DoubleSide, alphaToCoverage: true, uniforms: { agac: { value: agac }, sis, kenar, A: { value: yer.tur.map((t) => new Vector4(t.w, t.h, t.orta, t.n)) }, B: { value: yer.tur.map((t) => new Vector4(t.x, t.y, t.tw, t.th)) }, C: { value: yer.tur.map((t) => t.sat) } },
    vertexShader: `in vec3 yer; in vec3 ozl; uniform vec4 A[${nt}]; uniform vec4 B[${nt}]; uniform float C[${nt}]; out vec2 a; out vec2 b; out float d; flat out float f; flat out float g; flat out float e;
      vec2 kare(vec4 q,float s,float i,vec2 u){vec2 h=vec2(mod(i,s),floor(i/s));vec2 p=q.xy+(h+vec2(u.x,1.-u.y))*q.zw;return vec2(p.x,1.-p.y);}
      void main(){int t=int(ozl.x+.5);vec4 q=A[t];vec3 m=yer+vec3(0.,q.z*ozl.y,0.);vec3 y=normalize(cameraPosition-m);vec3 s=normalize(vec3(y.z,0.,-y.x));vec3 u=cross(y,s);
        float i=mod(atan(-y.z,y.x)/6.2831853*q.w+q.w,q.w);float i0=floor(i);f=smoothstep(.22,.78,i-i0);g=ozl.z;e=1.-.5*smoothstep(98.,120.,length(yer.xz));vec2 k=position.xy+.5;k=mix(vec2(.006),vec2(.994),k);a=kare(B[t],C[t],mod(i0,q.w),k);b=kare(B[t],C[t],mod(i0+1.,q.w),k);
        vec3 w=m+s*position.x*q.x*ozl.y+u*position.y*q.y*ozl.y;vec4 p=viewMatrix*vec4(w,1.);d=length(p.xyz);gl_Position=projectionMatrix*p;}`,
    fragmentShader: `precision highp float; in vec2 a; in vec2 b; in float d; flat in float f; flat in float g; flat in float e; out vec4 cik; uniform sampler2D agac; ${HAVA}
      void main(){vec4 x=texture(agac,a),y=texture(agac,b);float l=mix(x.a,y.a,f);if(l<.12)discard;vec3 c=(x.rgb*x.a*(1.-f)+y.rgb*y.a*f)/max(l,1e-3);c*=mix(vec3(.46,.44,.54),vec3(1.),g);cik=vec4(mix(vec3(.129,.031,.051),hava(c,d,1.),e),clamp((l-.42)/max(fwidth(l),.08)+.5,0.,1.));}` });
  const agaclar = new Mesh(kg, agacMat); agaclar.frustumCulled = false; S.add(agaclar); ucgen += n * 2;

  /* --- çitler */
  { const p = [], r = [], u = [], ix = []; for (const yol of yer.cit) { let L = 0; const bas = p.length / 3; yol.forEach((q, i) => { const o = yol[Math.max(0, i - 1)], s = yol[Math.min(yol.length - 1, i + 1)], dx = s[0] - o[0], dz = s[1] - o[1], m = Math.hypot(dx, dz) || 1, nx = -dz / m * .43, nz = dx / m * .43; if (i) L += Math.hypot(q[0] - yol[i - 1][0], q[1] - yol[i - 1][1]);
      for (const [k, h, v] of [[-1, 0, 0], [-1, 1, .5], [-1, 1, .5], [1, 1, .95], [1, 1, .95], [1, 0, 1.4]]) { p.push(q[0] + nx * k, h, q[1] + nz * k); u.push(L, v); } const g = .3 + .7 * q[2]; for (const c of [[14, 12, 4], [29, 26, 9], [58, 52, 18], [58, 52, 18], [29, 26, 9], [14, 12, 4]]) r.push(...c.map((x) => x / 255 * g));
      if (i) { const a = bas + (i - 1) * 6, b = bas + i * 6; for (const e of [0, 2, 4]) ix.push(a + e, a + e + 1, b + e + 1, a + e, b + e + 1, b + e); } }); }
    const g = new BufferGeometry(); g.setAttribute("position", new BufferAttribute(new Float32Array(p), 3)); g.setAttribute("renk", new BufferAttribute(new Float32Array(r), 3)); g.setAttribute("uv", new BufferAttribute(new Float32Array(u), 2)); g.setIndex(ix); ucgen += ix.length / 3;
    S.add(new Mesh(g, new ShaderMaterial({ glslVersion: GLSL3, side: DoubleSide, uniforms: { desen: { value: desen }, sis, kenar }, vertexShader: `in vec3 renk; out vec3 r; out vec2 a; out float d; void main(){r=renk;a=uv*.55;vec4 p=modelViewMatrix*vec4(position,1.);d=length(p.xyz);gl_Position=projectionMatrix*p;}`, fragmentShader: `precision highp float; in vec3 r; in vec2 a; in float d; out vec4 cik; uniform sampler2D desen; ${HAVA} void main(){float g=texture(desen,a).b*2.;cik=vec4(hava(r*clamp(1.+(g-1.)*3.2,.35,1.9),d,1.),1.);}` }))); }

  /* --- cam galeri ve sancak arması */
  { const g = new BufferGeometry(); g.setAttribute("position", new BufferAttribute(new Float32Array(yer.cam), 3)); const m = new Mesh(g, new MeshBasicMaterial({ color: 0x8d868c, transparent: true, opacity: .13, depthWrite: false, side: DoubleSide })); m.renderOrder = 2; S.add(m); ucgen += yer.cam.length / 9;
    const l = new BufferGeometry(); l.setAttribute("position", new BufferAttribute(new Float32Array(yer.logo.p), 3)); l.setAttribute("uv", new BufferAttribute(new Float32Array(yer.logo.u), 2)); S.add(new Mesh(l, new MeshBasicMaterial({ map: logo, transparent: true, side: DoubleSide, color: 0xcfcfcf }))); }

  /* --- basılacak alanlar */
  const kutular = Object.entries(yer.bina).map(([ad, [x, z, a, L, D]]) => { const h = BOY[ad], m = new Mesh(new BoxGeometry(L, h, D)); m.position.set(x, h / 2, z); m.rotation.y = a * Math.PI / 180; m.userData.ad = ad; m.updateMatrixWorld(); return m; });

  /* --- kamera */
  const ANA = { x: 1.5, y: 6, z: 11, az: .0963, el: .3132, uz: 311, }, c = { ...ANA }, hiz = { az: 0, el: 0 }; let secili = null, kirli = 3, oyna = 0, surukle = 0;
  const son = new Vector3(), hed = new Vector3(), v = new Vector3();
  const ek = { az: 0, el: 0, uz: 1, p: 0, h: 0 };                                // açılıştaki kuş bakışı ve kaydırmaya bağlı kamera: asıl açının üstüne eklenir
  function kameraKoy() { const p = ek.p * ek.p * (3 - 2 * ek.p), az = c.az + ek.az + .42 * p, el = Math.min(1.2, c.el + ek.el + .20 * p), uz = c.uz * ek.uz * (1 - .26 * p), k = Math.cos(el) * uz; hed.set(c.x, c.y, c.z); K.position.set(c.x + Math.sin(az) * k, c.y + Math.sin(el) * uz, c.z + Math.cos(az) * k); K.lookAt(hed); K.updateMatrixWorld(); sis.value.set(Math.max(20, c.uz - 110), c.uz + 150); }
  const NET = Math.min(devicePixelRatio || 1, hafif ? 1.75 : 2); let en = 1, boy = 1, akis = Math.min(NET, hafif ? 1.5 : 1.4), kalite = NET, yavas = 0, agir = 0, dur0 = 0;            // akis: hareket ederkenki çözünürlük, NET: durunca
  let once = null, tavan = false, kps = 0;                                      // yavaşsa çözünürlük iner; inince hızlanmıyorsa sınır ekrandadır, eski netliğe dönülür
  function uyarla() { if (tavan) return; if (once && kps < once.kps * 1.12) { akis = once.akis; tavan = true; return; } if (akis <= 1.01) { tavan = true; return; } once = { akis, kps }; akis = Math.max(1, akis * .8); }
  function boyutla() { cizer.setPixelRatio(kalite); cizer.setSize(en, boy); kenar.value.x = 1 / tuval.width; kenar.value.y = 1 / tuval.height; }
  function olcul() { en = kap.clientWidth || 1; boy = kap.clientHeight || 1; boyutla(); const o = en / boy; K.aspect = o; ANA.el = o < .8 ? .41 : .3132; const yatay = o > 1.45 ? .2835 : o > 1 ? .262 : o > .7 ? .22 : .165; K.fov = 2 * Math.atan(yatay / o) * 180 / Math.PI; if (o > 1.78) K.fov = 2 * Math.atan(.2835 / 1.78) * 180 / Math.PI; K.updateProjectionMatrix(); kirli = 3; }
  const goz = new ResizeObserver(olcul); goz.observe(kap); olcul(); kameraKoy();
  const sinir = () => { c.el = kis(c.el, .19, .78); c.uz = kis(c.uz, 72, 350); };

  /* --- dokunma ve fare */
  const par = new Map(); let ilk = null, acik = 0, uz0 = 0; tuval.style.touchAction = gomulu ? "pan-y pinch-zoom" : "none"; tuval.style.cursor = "grab"; tuval.style.display = "block";
  const dokundu = () => { gsap.killTweensOf(c); oynadi(); oyna = -1; };
  tuval.addEventListener("pointerdown", (e) => { try { tuval.setPointerCapture(e.pointerId); } catch {} par.set(e.pointerId, [e.clientX, e.clientY]); ilk = par.size === 1 ? [e.clientX, e.clientY, performance.now()] : null; hiz.az = hiz.el = 0; surukle = 0; if (par.size === 2) { const [a, b] = [...par.values()]; acik = Math.hypot(a[0] - b[0], a[1] - b[1]); uz0 = c.uz; } });
  tuval.addEventListener("pointermove", (e) => {
    const p = par.get(e.pointerId); if (!p) { if (e.pointerType === "mouse") uzerinde(e); return; }
    const dx = e.clientX - p[0], dy = e.clientY - p[1]; par.set(e.pointerId, [e.clientX, e.clientY]);
    if (par.size === 1) { surukle += Math.abs(dx) + Math.abs(dy); if (surukle < 6) return; dokundu(); tuval.style.cursor = "grabbing"; const k = 2.3 / Math.max(en, 520); hiz.az = -dx * k; hiz.el = gomulu && e.pointerType !== "mouse" ? 0 : dy * k; c.az += hiz.az; c.el += hiz.el; sinir(); kirli = 3; }
    else if (par.size === 2) { dokundu(); surukle = 99; const [a, b] = [...par.values()], m = Math.hypot(a[0] - b[0], a[1] - b[1]); if (acik) c.uz = uz0 * acik / m; c.az -= dx / 2 * 2.3 / Math.max(en, 520); sinir(); kirli = 3; }
  });
  const birak = (e) => { if (!par.delete(e.pointerId)) return; tuval.style.cursor = "grab"; if (e.type === "pointerup" && ilk && surukle < 8 && performance.now() - ilk[2] < 600) { const b = isabet(e); if (b) basildi(b); } if (sakin) hiz.az = hiz.el = 0; ilk = null; };
  tuval.addEventListener("pointerup", birak); tuval.addEventListener("pointercancel", birak);
  tuval.addEventListener("wheel", (e) => { if (gomulu && !e.ctrlKey) return; e.preventDefault(); dokundu(); c.uz *= Math.exp(kis(e.deltaY, -120, 120) * .0011); sinir(); kirli = 3; }, { passive: false });
  const isn = new Raycaster(), fr = new Vector2(); let ust = null;
  function isabet(e) { const r = tuval.getBoundingClientRect(); fr.set((e.clientX - r.left) / r.width * 2 - 1, 1 - (e.clientY - r.top) / r.height * 2); isn.setFromCamera(fr, K); const i = isn.intersectObjects(kutular)[0]; return i ? kume[i.object.userData.ad] || null : null; }
  function uzerinde(e) { const b = isabet(e); if (b !== ust) { ustGoster(b); ustunde(b); } tuval.style.cursor = b ? "pointer" : "grab"; }
  function ustGoster(b) { ust = b; for (const k in U) gsap.to(U[k], { value: k === ust || k === secili ? 1 : 0, duration: .35, overwrite: true, onUpdate: () => { kirli = 2; } }); }

  function git(ad, sure = 1.7) {
    secili = ad; const h = ad ? { ...BOLUM[ad].bak } : { ...ANA }; if (ad && en / boy < 1) h.uz *= 1.12; if (!ad) h.az += TAU * Math.round((c.az - h.az) / TAU); else h.az += TAU * Math.round((c.az - h.az) / TAU);
    hiz.az = hiz.el = 0; oyna = -1; gsap.killTweensOf(c); ustGoster(ust); if (sakin) { Object.assign(c, h); kirli = 3; return; } gsap.to(c, { ...h, duration: sure, ease: "power3.inOut", onUpdate: () => { kirli = 3; } });
  }
  /* --- çizim döngüsü: bir şey değişmiyorsa çizmez */
  let salin = 0, gor = true, bitti = false, sonT = 0, kare = 0, kareT = 0; const go = new IntersectionObserver((e) => { gor = e[0].isIntersecting; kirli = 3; }); go.observe(kap); const nok = Object.entries(BOLUM);
  function dongu(t) {
    if (bitti) return; requestAnimationFrame(dongu); const dt = Math.min(.05, (t - sonT) / 1000 || 0); sonT = t; if (!gor || document.hidden) return;
    if (!par.size && (Math.abs(hiz.az) + Math.abs(hiz.el) > 1e-5)) { c.az += hiz.az; c.el += hiz.el; hiz.az *= Math.exp(-4.2 * dt); hiz.el *= Math.exp(-6 * dt); sinir(); kirli = 2; }
    if (gomulu && !sakin) { const r = kap.getBoundingClientRect(); ek.h = secili ? 0 : kis((innerHeight * .12 - r.top) / (r.height * .95), 0, 1); const d = ek.h - ek.p; if (Math.abs(d) > .0006) { ek.p += d * (1 - Math.exp(-7 * dt)); kirli = 2; } }
    if (oyna > 0) { salin += dt; if (gomulu) { c.az = ANA.az + .16 * Math.sin(salin * .21); if (salin > 59.8) oyna = -1; } else c.az += dt * .022; kirli = 2; }
    if (!kirli) { kareT = 0; if (kalite !== NET && agir < 3 && t - dur0 > 260) { kalite = NET; boyutla(); cizer.render(S, K); } return; } dur0 = t; if (kalite !== akis) { kalite = akis; boyutla(); } kirli--; kameraKoy(); cizer.render(S, K);
    if (kareT) { kare++; if (t - kareT > 700) { kps = Math.round(kare * 1000 / (t - kareT)); kare = 0; kareT = t; if (kps < 20) agir++; if (kps < 48) { if (++yavas > 1) { yavas = 0; uyarla(); if (agir > 6) oyna = -1; } } else yavas = 0; } } else { kareT = t; kare = 0; }
    for (const [b, q] of nok) { v.fromArray(q.tabela).project(K); if (bolumler.includes(b)) tabela(b, (v.x + 1) / 2 * en, (1 - v.y) / 2 * boy, v.z < 1, secili, en, boy); }
  }
  function basla() { kap.appendChild(tuval); if (gomulu) { oyna = sakin ? 0 : 1; if (ucus && !sakin) { Object.assign(ek, { az: -.62, el: .52, uz: 1.16 }); gsap.to(ek, { az: 0, el: 0, uz: 1, duration: 3.6, ease: "power3.inOut", onUpdate: () => { kirli = 3; } }); } } else if (!sakin) { Object.assign(c, { ...ANA, az: ANA.az - .34, el: .5, uz: 346 }); gsap.to(c, { ...ANA, duration: 3.2, ease: "power2.inOut", onUpdate: () => { kirli = 3; }, onComplete: () => { if (oyna === 0) oyna = 1; } }); } kameraKoy(); requestAnimationFrame(dongu); }
  cizer.compile(S, K);
  return { basla, git, ustGoster, tuval, olc: () => ({ kps, ucgen: Math.round(ucgen), cagri: cizer.info.render.calls, inen, kalite: +kalite.toFixed(2), akis: +akis.toFixed(2) }), kamera: c, yenile: () => { kirli = 3; }, dur() { bitti = true; goz.disconnect(); go.disconnect(); cizer.dispose(); tuval.remove(); } };
}
