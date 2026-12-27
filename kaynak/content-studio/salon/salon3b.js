/* Kubbeli kütüphane, canlı hali. Görüntü Blender'ın kendi çizimidir; aynı salonun sade ağına (salon_web.py) kameradan geri yansıtılır, böylece kamera yürüyebilir, ışıklar ayrı ayrı yanıp söner, raftaki kitaplar yerinden çıkar.
   kur(kap, { kok, surum, dar, sakin }) -> { git(k), don(), fare(x, y), kaydir(p), yer(k) -> [x%, y%], basla(), dur() } */
import { WebGLRenderer, Scene, PerspectiveCamera, Mesh, Points, BufferGeometry, BufferAttribute, InstancedBufferGeometry, InstancedBufferAttribute, BoxGeometry, SphereGeometry, ShaderMaterial, Matrix4, Vector2, Vector3, Vector4, Texture, LinearMipmapLinearFilter, LinearFilter, DoubleSide, AdditiveBlending, NoToneMapping, LinearSRGBColorSpace } from "three";
const kis = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), yum = (t) => t * t * (3 - 2 * t), ara = (a, b, t) => a + (b - a) * t, M4 = (r) => new Matrix4().set(...r[0], ...r[1], ...r[2], ...r[3]);
const ORTAK = `uniform sampler2D t0,t1,pay; uniform mat4 vp0,vp1; uniform vec4 W; uniform float m,karart; varying vec3 vP;
vec3 al(){ vec4 q=vp0*vec4(vP,1.); vec2 u=clamp(q.xy/q.w*.5+.5,.001,.999); vec4 s=texture2D(pay,u); float f=dot(s,W)/max(.001,s.r+s.g+s.b+s.a); vec3 c=texture2D(t0,u).rgb*pow(max(f,.002),.4545);
 if(m>.001){ vec4 z=vp1*vec4(vP,1.); vec2 v=z.xy/z.w*.5+.5; vec2 e=smoothstep(vec2(0.),vec2(.04),v)*smoothstep(vec2(0.),vec2(.04),1.-v); float g=z.w>0.?e.x*e.y:0.; c=mix(c,texture2D(t1,clamp(v,0.,1.)).rgb*pow(max(dot(W,vec4(.25)),.002),.4545),m*g); }
 return c*karart; }`;
export async function kur(kap, { kok, surum = "", dar = false, sakin = false, hafif = false }) {
  const sr = "?v=" + surum, ek = dar ? "-dar" : "", cizer = new WebGLRenderer({ antialias: true, alpha: false, powerPreference: "high-performance" }); cizer.toneMapping = NoToneMapping; cizer.outputColorSpace = LinearSRGBColorSpace; cizer.setClearColor(0x120406, 1);
  const S = new Scene(), K = new PerspectiveCamera(48, 2, .05, 60); K.up.set(0, 0, 1);
  const resim = (y) => new Promise((t, r) => { const g = new Image(); g.crossOrigin = "anonymous"; g.onload = () => t(g); g.onerror = r; g.src = kok + y + sr; });
  const doku = async (y) => { const x = new Texture(await resim(y)); x.anisotropy = 8; x.minFilter = LinearMipmapLinearFilter; x.needsUpdate = true; return x; };
  const ag = async () => { const y = await fetch(kok + "orgu.bin" + sr); if (!y.ok) throw new Error("orgu " + y.status); let a = await y.arrayBuffer(); const b = new Uint8Array(a, 0, 2); if (b[0] === 31 && b[1] === 139) a = await new Response(new Blob([a]).stream().pipeThrough(new DecompressionStream("gzip"))).arrayBuffer(); return a; };
  const [J, bin, tOn, tArka, pOn, pArka, hrt] = await Promise.all([fetch(kok + "orgu" + ek + ".json" + sr).then((r) => r.json()), ag(), doku(dar ? "../salon-dar.webp" : "../salon.webp"), doku("arka" + ek + ".webp"), doku("pay" + ek + ".webp"), doku("payarka" + ek + ".webp"), doku("../../../kampus3b/dunya-bordo.webp")]);
  const vp0 = M4(J.kamera.vp), T = [0, 1, 2, 3, 4].map((k) => M4(J.T[k])), TT = T.map((q) => q.clone().invert()), bos = new Texture(tArka.image), W = new Vector4(1, 1, 1, 1), O = { vp0: { value: vp0 }, vp1: { value: new Matrix4() }, t1: { value: tArka }, W: { value: W }, m: { value: 0 }, karart: { value: 1 }, sa: { value: 0 }, T: { value: T }, fare: { value: new Vector4(-1, 0, 0, 0) }, dal: { value: new Vector4(-1, 0, 0, 0) }, tek: { value: new Vector4(-1, 0, 0, 0) } };
  /* salonun ağı: arka duvarlar ve öndekiler ayrı dokudan */
  let bas = 0; const kat = (ad) => { const [n, i, mn, ol] = J.kat[ad], g = new BufferGeometry(), P = new Uint16Array(bin, bas, n * 3); bas += n * 6 + (n * 3 % 2 ? 2 : 0); g.setAttribute("position", new BufferAttribute(P, 3, true)); g.setIndex(new BufferAttribute(new Uint32Array(bin, bas, i), 1)); bas += i * 4;
    const ko = new Float32Array(n), v = new Vector3(), q = new Vector3(); if (ad === "arka") for (let j = 0; j < n; j++) { v.set(P[3 * j] / 65535 * ol + mn[0], P[3 * j + 1] / 65535 * ol + mn[1], P[3 * j + 2] / 65535 * ol + mn[2]); for (let k = 0; k < 5; k++) { q.copy(v).applyMatrix4(TT[k]); if (Math.abs(q.x) < 1.16 && q.y > .40 && q.y < .47 && q.z > .3 && q.z < 3.36) ko[j] = 1; } } g.setAttribute("ko", new BufferAttribute(ko, 1));
    const on = ad === "on", m = new ShaderMaterial({ side: DoubleSide, transparent: on, uniforms: { ...O, t0: { value: on ? tOn : tArka }, pay: { value: on ? pOn : pArka }, sol: { value: 1 } }, vertexShader: "attribute float ko; varying vec3 vP; varying float vK; void main(){ vec4 w=modelMatrix*vec4(position,1.); vP=w.xyz; vK=ko; gl_Position=projectionMatrix*viewMatrix*w; }", fragmentShader: ORTAK + "varying float vK; uniform float sol; void main(){ vec3 c=al(); if(vK>.5) c*=min(1.,.10/max(.001,dot(c,vec3(.3,.6,.1)))); gl_FragColor=vec4(c,sol); }" });
    const o = new Mesh(g, m); o.scale.setScalar(ol); o.position.set(...mn); o.frustumCulled = false; S.add(o); return o; };
  const arka = kat("arka"), on = kat("on"); on.renderOrder = 2;
  /* raftaki ciltler: her biri kendi yerinden çıkabilen kutu; rengi durduğu yerdeki görüntüden gelir */
  { const L = J.cilt, g = new InstancedBufferGeometry(), b = new BoxGeometry(1, 1, 1); b.translate(.5, .5, .5); g.index = b.index; g.setAttribute("position", b.attributes.position); g.setAttribute("normal", b.attributes.normal); const A = new Float32Array(L.length * 4), C = new Float32Array(L.length * 4); L.forEach((q, i) => { A.set([q[1], q[2], q[3], q[0]], 4 * i); C.set([q[4], q[5], Math.random(), Math.random()], 4 * i); }); g.setAttribute("iY", new InstancedBufferAttribute(A, 4)); g.setAttribute("iB", new InstancedBufferAttribute(C, 4)); g.instanceCount = L.length;
    const m = new ShaderMaterial({ uniforms: { ...O, t0: { value: tArka }, pay: { value: pArka } }, vertexShader: `attribute vec4 iY,iB; uniform mat4 T[5]; uniform vec4 fare,dal,tek; uniform float sa; varying vec3 vP; varying float vG;
void main(){ vec3 b=vec3(iY.x+position.x*iB.x, iY.y+position.y*.20, iY.z+position.z*iB.y); vec2 o=vec2(iY.x+iB.x*.5, iY.z); float k=iY.w, d=0.;
 if(abs(k-fare.x)<.5){ vec2 e=o-fare.yz; d+=.15*fare.w*exp(-dot(e,e)*9.); }
 if(abs(k-dal.x)<.5){ float r=length(o-vec2(0.,1.7)), z=dal.y*2.6-r; d+=.17*smoothstep(0.,.18,z)*(1.-smoothstep(.18,.85,z)); }
 if(abs(k-tek.x)<.5){ d+=.13*smoothstep(.0,.2,1.-abs((iY.x+1.1)/2.2+iY.z*.12-tek.y)*5.); }
 d*=.75+.5*iB.z; mat4 M=k<.5?T[0]:k<1.5?T[1]:k<2.5?T[2]:k<3.5?T[3]:T[4]; vec3 on=vec3(b.x,iY.y,b.z); vP=(M*vec4(on,1.)).xyz; vG=normal.y<-.5?1.+d*.9:(normal.z>.5?.8:.42); vec4 w=M*vec4(b.x,b.y-d,b.z,1.); gl_Position=projectionMatrix*viewMatrix*w; }`, fragmentShader: ORTAK + "varying float vG; void main(){ gl_FragColor=vec4(al()*vG,1.); }" });
    const o = new Mesh(g, m); o.frustumCulled = false; S.add(o); }
  /* yerküre kendi ekseninde döner */
  const kure = new Mesh(new SphereGeometry(J.kure[1] * 1.002, 64, 40), new ShaderMaterial({ transparent: true, uniforms: { h: { value: hrt }, W: O.W, sol: on.material.uniforms.sol }, vertexShader: "varying vec2 vU; varying vec3 vN,vV; void main(){ vU=uv; vec4 w=modelMatrix*vec4(position,1.); vN=normalize(mat3(modelMatrix)*normal); vV=normalize(cameraPosition-w.xyz); gl_Position=projectionMatrix*viewMatrix*w; }", fragmentShader: "uniform sampler2D h; uniform vec4 W; uniform float sol; varying vec2 vU; varying vec3 vN,vV; void main(){ vec3 c=pow(texture2D(h,vU).rgb,vec3(2.2)); float t=max(0.,dot(vN,normalize(vec3(-.25,-.35,.9)))), y=max(0.,dot(vN,normalize(vec3(-.8,-.5,.15)))); vec3 l=vec3(1.,.80,.58)*(.10+.62*t)*W.x+vec3(1.,.70,.42)*.30*y*W.y; float p=pow(max(0.,dot(reflect(-normalize(vec3(-.2,-.5,.85)),vN),vV)),40.)*.35*W.x; vec3 o=c*l+vec3(1.,.85,.65)*p; o=o/(o+.55)*1.25; gl_FragColor=vec4(pow(o,vec3(.4545)),sol); }" })); kure.position.set(...J.kure[0]); kure.renderOrder = 3; S.add(kure); const eg = 23.4 * Math.PI / 180;
  /* ışık huzmesinde toz */
  const NT = hafif ? 90 : 170, tz = new BufferGeometry(), tp = new Float32Array(NT * 4); for (let i = 0; i < NT; i++) { const a = Math.random() * 6.283, r = Math.sqrt(Math.random()) * 3.1; tp.set([Math.cos(a) * r, .4 + Math.sin(a) * r, Math.random() * 6.2, Math.random()], 4 * i); } tz.setAttribute("position", new BufferAttribute(new Float32Array(NT * 3), 3)); tz.setAttribute("y", new BufferAttribute(tp, 4));
  const toz = new Points(tz, new ShaderMaterial({ transparent: true, depthWrite: false, blending: AdditiveBlending, uniforms: { sa: O.sa, W: O.W, b: { value: 1 } }, vertexShader: "attribute vec4 y; uniform float sa,b; varying float vA; void main(){ vec3 p=y.xyz; p.z=mod(p.z-sa*.05*(.5+y.w),6.2)+.2; p.x+=.25*sin(sa*.21+y.w*40.); p.y+=.25*cos(sa*.17+y.w*70.); vec4 e=viewMatrix*vec4(p,1.); vA=(.35+.65*sin(sa*.8+y.w*50.))*smoothstep(.2,1.2,p.z)*smoothstep(6.4,4.6,p.z)*smoothstep(.4,2.2,-e.z); gl_PointSize=b*(5.+9.*y.w)/max(.7,-e.z); gl_Position=projectionMatrix*e; }", fragmentShader: "uniform vec4 W; varying float vA; void main(){ float r=length(gl_PointCoord-.5)*2.; gl_FragColor=vec4(vec3(1.,.86,.62)*.5*W.x*max(0.,vA)*exp(-r*r*4.)*(1.-smoothstep(.8,1.,r)),1.); }" })); toz.frustumCulled = false; toz.renderOrder = 4; S.add(toz);
  kap.append(cizer.domElement);

  const Y0 = new Vector3(...J.kamera.yer), D0 = new Vector3(...J.kamera.yon), F0 = J.kamera.vfov, yer = new Vector3(), bak = new Vector3(), v = new Vector3(), u = new Vector3(); const yakin = [];
  let en = 0, boy = 0, calis = false, son = 0, t = 0, m = 0, hm = 0, k = -1, bit = null, fx = 0, fy = 0, hx = 0, hy = 0, ky = 0, hk = 0, isik = -1, dalT = 9, tekT = 0, tekK = 2, fareT = -9, ilk = 0;
  const yukle = (i) => yakin[i] || (yakin[i] = Promise.all([doku("yakin" + i + ".webp"), fetch(kok + "yakin" + i + ".json" + sr).then((r) => r.json())]).then(([d, j]) => ({ d, vp: M4(j.vp), yer: new Vector3(...j.yer), yon: new Vector3(...j.yon), fov: j.vfov })));
  function olc() { en = kap.clientWidth; boy = kap.clientHeight; if (!en || !boy) return; cizer.setPixelRatio(Math.min(devicePixelRatio, hafif ? 1.6 : 2, Math.sqrt(2.6e6 / (en * boy)))); cizer.setSize(en, boy, false); K.aspect = en / boy; toz.material.uniforms.b.value = boy * cizer.getPixelRatio() / 300; }
  let N = null;
  function kare(z) {
    if (!calis) return; requestAnimationFrame(kare); const dt = Math.min(.05, (z - son) / 1000 || 0); son = z; t += dt; const e = Math.min(1, dt * 3.2); hx += (fx - hx) * e; hy += (fy - hy) * e; hk += (ky - hk) * Math.min(1, dt * 6);
    if (m !== hm) { m = hm > m ? Math.min(hm, m + dt / 1.7) : Math.max(hm, m - dt / 1.35); if (m === hm) { if (!m) k = -1; const f = bit; bit = null; f && f(); } }
    const g = yum(m), s = sakin ? 0 : 1, kx = s * (hx * .34 + .10 * Math.sin(t * .23)) * (1 - g * .72), kz = s * (-hy * .13 + .05 * Math.sin(t * .31 + 1)) * (1 - g * .6);
    yer.copy(Y0); yer.x += kx; yer.z += kz + hk * .5; yer.y += .30 + hk * 1.1; bak.copy(Y0).addScaledVector(D0, 9); bak.x += kx * .25; bak.z += hk * -.6;
    let fov = F0 * .965; if (N && m > 0) { u.copy(N.yer); u.x += kx * .5; u.z += kz * .5; v.copy(yer).lerp(u, g); v.z += .32 * Math.sin(Math.PI * g); yer.copy(v); v.copy(N.yer).addScaledVector(N.yon, 3.4); bak.lerp(v, yum(kis(m * 1.25))); const nf = N.fov * .94; fov = ara(fov, nf, g); }
    K.fov = fov; K.position.copy(yer); K.lookAt(bak); K.updateProjectionMatrix(); K.updateMatrixWorld();
    O.sa.value = t; O.m.value = yum(kis((m - .42) / .5)); on.material.uniforms.sol.value = 1 - yum(kis((m - .22) / .3)); on.visible = kure.visible = on.material.uniforms.sol.value > .01;
    /* ışık: önce kısılır, sonra sırayla yanar */
    if (isik >= 0) { isik += dt; const a = kis(isik / .7), y = (b0, q) => { const r = kis((isik - b0) / q); return r <= 0 ? 0 : yum(r) * (1 + .5 * Math.sin(r * Math.PI) * (1 - r)); }; W.set(ara(1, .30, yum(a)) + .70 * y(1.0, 1.5), ara(1, .02, yum(a)) + .98 * y(.8, .35), ara(1, .03, yum(a)) + .97 * y(1.25, .7), ara(1, .02, yum(a)) + .98 * y(1.7, .8)); if (isik > 2.8) isik = -1; }
    else if (s) { const n = (q) => Math.sin(t * q) * Math.sin(t * q * 1.7 + 2); W.set(1 + .09 * Math.sin(t * .27), 1 + .05 * n(3.1), 1 + .035 * n(2.3), 1 + .03 * n(1.9)); }
    O.karart.value = 1 - .46 * yum(kis((m - .8) / .2));
    if (dalT < 2) { dalT += dt * .8; O.dal.value.y = dalT; } else O.dal.value.x = -1;
    if (s) { tekT += dt * .42; if (tekT > 2.4) { tekT = -.2; tekK = [2, 0, 3, 1, 4][(ilk = ilk + 1) % 5]; } O.tek.value.set(m > .5 ? -1 : tekK, tekT, 0, 0); }
    O.fare.value.w += ((t - fareT < .25 ? 1 : 0) - O.fare.value.w) * Math.min(1, dt * 7);
    kure.rotation.set(0, 0, 0); kure.rotateOnAxis(v.set(0, 1, 0), eg); kure.rotateZ(t * .16 * s + 2); kure.rotateX(Math.PI / 2);
    cizer.render(S, K); cizdi && cizdi();
  }
  let cizdi = null;
  return {
    basla() { if (!calis) { olc(); calis = true; son = performance.now(); requestAnimationFrame(kare); } }, dur() { calis = false; }, olc, yak() { if (!sakin) isik = 0; }, onYukle() { [2, 1, 3, 0, 4].reduce((p, i) => p.then(() => yukle(i)), Promise.resolve()).catch(() => {}); },
    async git(i) { N = await yukle(i); O.vp1.value = N.vp; O.t1.value = N.d; k = i; return new Promise((r) => { hm = 1; if (sakin) m = .999; bit = () => { O.dal.value.set(i, 0, 0, 0); dalT = 0; r(); }; }); },
    don() { return new Promise((r) => { hm = 0; if (sakin) m = .001; bit = r; }); },
    fare(x, y) {                                                         // -1..1; raftaki ciltler imlecin altında öne çıkar
      fx = x; fy = y; v.set(x, -y, .5).unproject(K).sub(K.position).normalize(); for (let i = 0; i < 5; i++) { const o = u.copy(K.position).applyMatrix4(TT[i]), d = new Vector3().copy(v).transformDirection(TT[i]), q = (.17 - o.y) / d.y, X = o.x + d.x * q, Z = o.z + d.z * q; if (q > 0 && Math.abs(X) < 1.14 && Z > .3 && Z < 3.3) { O.fare.value.set(i, X, Z - .12, O.fare.value.x === i ? O.fare.value.w : 0); fareT = t; return i; } } return -1;
    },
    kaydir(p) { ky = kis(p); }, yer(i) { v.set(0, -.05, 1.80).applyMatrix4(T[i]).project(K); return [(v.x + 1) * 50, (1 - v.y) * 50]; }, her(f) { cizdi = f; }, tuval: cizer.domElement
  };
}
