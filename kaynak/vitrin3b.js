/* VİTRUDİO açılış vitrini: gerçek üç boyutlu dizüstü ve telefon.
   Derlenmiş hali kök dizindeki vitrin3b.js dosyasıdır; değiştirince kaynak/README.md'deki komutla yeniden derleyin.
   Yalnızca bir şey hareket ederken çizer; dururken ekran kartını yormaz. */
import {
  WebGLRenderer, Scene, PerspectiveCamera, Group, Mesh, InstancedMesh, Object3D, Shape, ExtrudeGeometry, PlaneGeometry,
  CylinderGeometry, TorusGeometry, BoxGeometry, SphereGeometry, ShapeGeometry, MeshPhysicalMaterial, MeshStandardMaterial, MeshBasicMaterial,
  ShaderMaterial, TextureLoader, SRGBColorSpace, ACESFilmicToneMapping, PMREMGenerator, Color, DirectionalLight,
  LinearMipmapLinearFilter, LinearFilter, BackSide, Vector2, MathUtils
} from "three";

const D = Math.PI / 180;
const yumusak = (t) => t < .5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2;
const cik = (t) => 1 - Math.pow(1 - t, 3);
const kis = (x, a, b) => Math.min(b, Math.max(a, x));

function yuvarlak(w, h, r) {
  const s = new Shape(), x = -w / 2, y = -h / 2;
  s.moveTo(x + r, y); s.lineTo(x + w - r, y); s.absarc(x + w - r, y + r, r, -Math.PI / 2, 0);
  s.lineTo(x + w, y + h - r); s.absarc(x + w - r, y + h - r, r, 0, Math.PI / 2);
  s.lineTo(x + r, y + h); s.absarc(x + r, y + h - r, r, Math.PI / 2, Math.PI);
  s.lineTo(x, y + r); s.absarc(x + r, y + r, r, Math.PI, Math.PI * 1.5);
  return s;
}
// Kenarları pahlı, yuvarlak köşeli levha. Kalınlık z ekseninde, ortası sıfırda.
function levha(w, h, r, kalin, pah, dilim = 10) {
  const g = new ExtrudeGeometry(yuvarlak(w - pah * 2, h - pah * 2, Math.max(.001, r - pah)), {
    depth: Math.max(.0001, kalin - pah * 2), bevelEnabled: true, bevelThickness: pah, bevelSize: pah, bevelSegments: 5, curveSegments: dilim
  });
  g.translate(0, 0, -(kalin - pah * 2) / 2);
  return g;
}
// Ekran yüzü: köşeleri yuvarlak, görsel tam oturacak biçimde uv'lenmiş.
function ekranGeo(w, h, r) {
  const g = new ShapeGeometry(yuvarlak(w, h, r), 12), p = g.attributes.position, uv = g.attributes.uv;
  for (let i = 0; i < p.count; i++) uv.setXY(i, p.getX(i) / w + .5, p.getY(i) / h + .5);
  return g;
}

const EKRAN_V = "varying vec2 vUv;varying vec3 vN;varying vec3 vG;void main(){vUv=uv;vec4 m=modelViewMatrix*vec4(position,1.);vN=normalize(normalMatrix*normal);vG=normalize(-m.xyz);gl_Position=projectionMatrix*m;}";
// a: eski iş, b: yeni iş, t: geçiş. Yeni ekran, kenarında ince bir ışıkla cam boyunca süpürülerek gelir.
const EKRAN_F = `
uniform sampler2D a,b;uniform float t,yon,isik,parla;varying vec2 vUv;varying vec3 vN;varying vec3 vG;
void main(){
  float x=yon>0.?vUv.x:1.-vUv.x;
  float k=x+(vUv.y-.5)*.22;
  float e=mix(1.35,-.35,t);
  float m=smoothstep(e-.10,e+.10,k);
  float kay=(1.-t)*.10*yon;
  vec2 ub=(vUv-.5)*(1.-(1.-t)*.10)+.5; ub.x=clamp(ub.x-kay*.5,0.,1.);
  vec2 ua=(vUv-.5)*(1.-t*.06)+.5; ua.x=clamp(ua.x+t*.05*yon,0.,1.);
  vec3 c=mix(texture2D(a,ua).rgb*(1.-t*.35),texture2D(b,ub).rgb,m);
  float kenar=exp(-pow((k-e)*24.,2.))*sin(3.14159*clamp(t,0.,1.));
  c+=vec3(1.,.80,.52)*kenar*.38;
  float f=pow(1.-max(dot(normalize(vN),normalize(vG)),0.),3.);
  float serit=smoothstep(.0,.5,vUv.x*.7+vUv.y-parla)*(1.-smoothstep(.5,.52,vUv.x*.7+vUv.y-parla));
  c*=isik; c+=vec3(1.,.97,.92)*(serit*.0045+f*.05);
  gl_FragColor=vec4(c,1.);
  #include <colorspace_fragment>
}`;
// Yuvarlak dikdörtgenin yumuşak gölgesi, doku kullanmadan hesaplanır.
const GOLGE_F = `
uniform vec2 yari;uniform float yumus,guc;uniform vec3 renk;varying vec2 vP;
float er(float x){float s=sign(x),y=abs(x);y=1.+(.278393+(.230389+.078108*y*y)*y)*y;y*=y;return s-s/(y*y);}
void main(){vec2 q=vP;float k=.7071/yumus;
float sx=.5*(er((q.x+yari.x)*k)-er((q.x-yari.x)*k)),sy=.5*(er((q.y+yari.y)*k)-er((q.y-yari.y)*k));
gl_FragColor=vec4(renk,sx*sy*guc);
#include <colorspace_fragment>
}`;
function golge(w, d, yumus, guc) {
  const p = yumus * 3.2;
  const m = new ShaderMaterial({
    uniforms: { yari: { value: new Vector2(w / 2, d / 2) }, yumus: { value: yumus }, guc: { value: guc }, renk: { value: new Color("#2a0610") } },
    vertexShader: "varying vec2 vP;void main(){vP=position.xy;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}",
    fragmentShader: GOLGE_F, transparent: true, depthWrite: false
  });
  const o = new Mesh(new PlaneGeometry(w + p * 2, d + p * 2), m);
  o.rotation.x = -Math.PI / 2;
  return o;
}

// Metallerin yansıttığı stüdyo: krem duvar, tepede ve yanlarda ışık panoları.
function studyo(renderer) {
  const s = new Scene();
  const duvar = new Mesh(new SphereGeometry(20, 32, 16), new ShaderMaterial({
    side: BackSide, vertexShader: "varying vec3 p;void main(){p=normalize(position);gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}",
    fragmentShader: "varying vec3 p;void main(){float y=p.y*.5+.5;vec3 c=mix(vec3(.10,.055,.05),vec3(.62,.55,.48),smoothstep(.25,.75,y));gl_FragColor=vec4(c,1.);}"
  }));
  s.add(duvar);
  const pano = (x, y, z, w, h, g, renk = "#fff4e4") => {
    const m = new Mesh(new BoxGeometry(w, h, .1), new MeshBasicMaterial({ color: new Color(renk).multiplyScalar(g) }));
    m.position.set(x, y, z); m.lookAt(0, 0, 0); s.add(m);
  };
  pano(1, 11, 5, 10, 2.4, 6); pano(-11, 4, 5, 3, 11, 9); pano(11, 5, 2, 2.2, 12, 6, "#ffe2b8"); pano(5, 3, 12, 6, 1.4, 5); pano(-4, 5, -11, 9, 3, 4, "#ffd9c0");
  const pm = new PMREMGenerator(renderer), rt = pm.fromScene(s, .035);
  pm.dispose();
  return rt.texture;
}

export function kur({ kutu, isler, logo, sabit = false, hazir }) {
  const tuval = document.createElement("canvas");
  tuval.setAttribute("aria-hidden", "true");
  let renderer;
  try { renderer = new WebGLRenderer({ canvas: tuval, antialias: true, alpha: true, powerPreference: "high-performance", failIfMajorPerformanceCaveat: !sabit }); }
  catch (e) { return null; }
  renderer.toneMapping = ACESFilmicToneMapping;
  renderer.toneMappingExposure = 1.02;
  kutu.appendChild(tuval);

  const sahne = new Scene(), kamera = new PerspectiveCamera(24, 1.6, .1, 60);
  sahne.environment = studyo(renderer);
  const gunes = new DirectionalLight("#fff1dc", 1.15); gunes.position.set(-3, 6, 5); sahne.add(gunes);

  const bordo = new MeshPhysicalMaterial({ color: "#54071a", metalness: .18, roughness: .44, specularIntensity: .16, envMapIntensity: .78 });
  const bordoKoyu = new MeshPhysicalMaterial({ color: "#22040c", metalness: .2, roughness: .5, specularIntensity: .3 });
  const altin = new MeshStandardMaterial({ color: "#d3ab66", metalness: 1, roughness: .24 });
  const cam = new MeshPhysicalMaterial({ color: "#040203", metalness: 0, roughness: .30, specularIntensity: .5, envMapIntensity: .3 });
  const tus = new MeshPhysicalMaterial({ color: "#12060a", metalness: 0, roughness: .6, specularIntensity: .4, envMapIntensity: .7 });
  const fildisi = new MeshPhysicalMaterial({ color: "#efe4d2", metalness: 0, roughness: .42, clearcoat: .35, clearcoatRoughness: .35 });

  const hepsi = new Group(); sahne.add(hepsi);

  // Kaide: alçak fildişi tabla, çevresinde şampanya halka
  const kaide = new Group(); hepsi.add(kaide);
  const R = 2.48;
  const tabla = new Mesh(new CylinderGeometry(R, R, .15, 128), fildisi); tabla.position.y = -.075; kaide.add(tabla);
  const halka = new Mesh(new TorusGeometry(R, .013, 12, 160), altin); halka.rotation.x = Math.PI / 2; halka.position.y = -.004; kaide.add(halka);
  const halka2 = halka.clone(); halka2.position.y = -.15; kaide.add(halka2);
  const yer = golge(R * 1.56, R * 1.42, .34, .5); yer.position.y = -.16; kaide.add(yer);

  // Dizüstü
  const W = 3.12, H = 2.13, DIZ = new Group(); hepsi.add(DIZ);
  const taban = new Mesh(levha(W, H, .12, .085, .018), bordo); taban.rotation.x = -Math.PI / 2; taban.position.y = .07; DIZ.add(taban);
  const cizgi = new Mesh(levha(W + .004, H + .004, .122, .010, .003), altin); cizgi.rotation.x = -Math.PI / 2; cizgi.position.y = .076; DIZ.add(cizgi);
  const yuva = new Mesh(new ShapeGeometry(yuvarlak(2.76, .98, .04)), bordoKoyu); yuva.rotation.x = -Math.PI / 2; yuva.position.set(0, .1132, -.36); DIZ.add(yuva);
  const siralar = [[14, .10], [14, .15], [14, .15], [13, .15], [12, .15]], tusGeo = levha(1, 1, .16, .02, .006, 3);
  const toplam = siralar.reduce((n, s) => n + s[0], 0) + 7, tuslar = new InstancedMesh(tusGeo, tus, toplam), o = new Object3D();
  let n = 0, z = -.80; o.rotation.x = -Math.PI / 2;
  const koy = (x, w, zz, d) => { o.position.set(x, .118, zz); o.scale.set(w, d, 1); o.updateMatrix(); tuslar.setMatrixAt(n++, o.matrix); };
  siralar.forEach(([adet, d]) => {
    const g = 2.68 / adet; for (let i = 0; i < adet; i++) koy(-1.34 + g * (i + .5), g - .028, z + d / 2, d - .022); z += d + .008;
  });
  [[-1.245, .19], [-1.04, .19], [-.80, .26], [0, 1.30], [.80, .26], [1.04, .19], [1.245, .19]].forEach(([x, w]) => koy(x, w - .028, z + .075, .128));
  DIZ.add(tuslar);
  const ped = new Mesh(levha(1.18, .70, .05, .006, .002), new MeshPhysicalMaterial({ color: "#470615", metalness: .2, roughness: .36, specularIntensity: .2, envMapIntensity: .8 })); ped.rotation.x = -Math.PI / 2; ped.position.set(0, .1135, .60); DIZ.add(ped);
  const kapak = new Group(); kapak.position.set(0, .118, -H / 2 + .045); DIZ.add(kapak);
  const sirt = new Mesh(levha(W, H, .12, .05, .016), bordo); sirt.position.set(0, H / 2 - .01, 0); kapak.add(sirt);
  const cerceve = new Mesh(new ShapeGeometry(yuvarlak(W - .035, H - .035, .105), 12), cam); cerceve.position.set(0, H / 2 - .01, .0256); kapak.add(cerceve);
  const mentese = new Mesh(new CylinderGeometry(.034, .034, W * .72, 20), bordoKoyu); mentese.rotation.z = Math.PI / 2; mentese.position.set(0, -.012, .004); kapak.add(mentese);
  const ortak = () => new ShaderMaterial({ vertexShader: EKRAN_V, fragmentShader: EKRAN_F, uniforms: { a: { value: null }, b: { value: null }, t: { value: 1 }, yon: { value: 1 }, isik: { value: 1 }, parla: { value: .55 } } });
  const pcMat = ortak(), pcEkran = new Mesh(ekranGeo(2.94, 1.96, .045), pcMat); pcEkran.position.set(0, H / 2 + .005, .0275); kapak.add(pcEkran);
  const g1 = golge(W * .97, H * .95, .07, .62); g1.position.y = .006; DIZ.add(g1);
  const g2 = golge(W * .95, H * .9, .30, .34); g2.position.set(.05, .004, .10); DIZ.add(g2);

  // Telefon
  const TW = .86, TH = 1.745, TEL = new Group(); hepsi.add(TEL);
  const donen = new Group(); TEL.add(donen);
  donen.add(new Mesh(levha(TW, TH, .135, .088, .022, 16), altin));
  const on = new Mesh(new ShapeGeometry(yuvarlak(TW - .026, TH - .026, .124), 16), cam); on.position.z = .0446; donen.add(on);
  const arka = new Mesh(new ShapeGeometry(yuvarlak(TW - .03, TH - .03, .12), 16), new MeshPhysicalMaterial({ color: "#5d0c1f", metalness: .35, roughness: .34, clearcoat: 1, clearcoatRoughness: .2 })); arka.rotation.y = Math.PI; arka.position.z = -.0446; donen.add(arka);
  [[.235, .66], [.235, .43]].forEach(([x, y]) => {
    const h = new Mesh(new CylinderGeometry(.088, .088, .03, 40), altin); h.rotation.x = Math.PI / 2; h.position.set(x, y, -.056); donen.add(h);
    const c = new Mesh(new CylinderGeometry(.07, .07, .034, 40), cam); c.rotation.x = Math.PI / 2; c.position.set(x, y, -.057); donen.add(c);
  });
  [[.18, .30], [.18, -.02]].forEach(([b, y]) => { const d = new Mesh(levha(.02, b, .008, .03, .004, 4), altin); d.position.set(TW / 2 + .002, y, 0); donen.add(d); });
  const telMat = ortak(), telEkran = new Mesh(ekranGeo(TW - .062, TH - .062, .108), telMat); telEkran.position.z = .0458; donen.add(telEkran);
  const ada = new Mesh(new ShapeGeometry(yuvarlak(.20, .052, .026), 10), new MeshBasicMaterial({ color: "#000" })); ada.position.set(0, TH / 2 - .085, .0466); donen.add(ada);
  const tg = golge(.80, .16, .075, .55); hepsi.add(tg);

  const yukleyici = new TextureLoader(), dokular = {};
  yukleyici.setCrossOrigin(undefined); // sayfadaki görsellerle aynı önbelleği kullanır
  const enFazla = Math.min(8, renderer.capabilities.getMaxAnisotropy());
  const doku = (yol) => dokular[yol] || (dokular[yol] = yukleyici.loadAsync(yol).then((d) => {
    d.colorSpace = SRGBColorSpace; d.anisotropy = enFazla; d.minFilter = LinearMipmapLinearFilter; d.magFilter = LinearFilter; d.generateMipmaps = true;
    renderer.initTexture(d); return d;
  }));
  const isDoku = (i) => Promise.all([doku(isler[i].pc), doku(isler[i].tel)]);
  if (logo) doku(logo).then((d) => {
    const l = new Mesh(new PlaneGeometry(.34, .34 * .95), new MeshStandardMaterial({ map: d, transparent: true, metalness: .3, roughness: .4, color: "#fff" }));
    l.rotation.y = Math.PI; l.position.set(0, -.12, -.0462); donen.add(l); iste();
  }).catch(() => {});

  // Durum: her değer hedefine yumuşak bir yayla gider.
  const yay = (d, sert = 90, son = 17) => ({ d, h: d, v: 0, sert, son });
  const s = { ac: yay(sabit ? 1 : 0, 42, 12.5), yaw: yay(0, 70, 14), bakX: yay(0, 40, 13), bakY: yay(0, 40, 13), tas: yay(0, 120, 16) };
  let gecis = null, simdi = 0, kare = 0, son = 0, gorunur = true, dar = false, sira = null, bitti = false, agir = 0, oran = Math.min(window.devicePixelRatio || 1, sabit ? 3 : 2);

  function yerlestir() {
    const w = kutu.clientWidth, h = kutu.clientHeight; if (!w || !h) return;
    renderer.setPixelRatio(oran);
    renderer.setSize(w, h, false);
    kamera.aspect = w / h; dar = w / h < 1.25;
    // Dar ekranda telefon öne ve ortaya gelir; dizüstü arkasında durur.
    const en = dar ? 4.5 : 6.1, boy = dar ? 3.5 : 3.62;
    const tanY = Math.tan(kamera.fov * D / 2);
    const uz = Math.max(en / (2 * tanY * kamera.aspect), boy / (2 * tanY));
    const egim = (dar ? 13 : 11.5) * D, hedefY = dar ? .70 : .60;
    kamera.position.set(0, hedefY + Math.sin(egim) * uz, Math.cos(egim) * uz); kamera.lookAt(0, hedefY, 0); kamera.updateProjectionMatrix();
    DIZ.position.set(dar ? -.16 : -.42, 0, dar ? -.42 : -.12); DIZ.rotation.y = (dar ? 13 : 15) * D;
    TEL.position.set(dar ? 1.02 : 1.62, 0, dar ? 1.02 : .92);
    TEL.userData.y = (dar ? -16 : -19) * D;
    if (telMat.uniforms.b.value) { ayarla(); renderer.render(sahne, kamera); } // boyut değişince tuval boş kalmasın
    iste();
  }
  function ayarla() {
    const a = s.ac.d, k = kis(a, 0, 1.08);
    const g = gecis ? gecis.t : 1, orta = Math.sin(Math.PI * kis(g, 0, 1));
    const ge = yumusak(kis(g, 0, 1)), yon = gecis ? gecis.yon : 1;
    kapak.rotation.x = MathUtils.lerp(88, -17, k) * D + orta * 13 * D;
    const isik = kis((k - .28) / .5, 0, 1);
    pcMat.uniforms.isik.value = .04 + .96 * isik; pcMat.uniforms.t.value = kis((g - .16) / .66, 0, 1); pcMat.uniforms.yon.value = yon;
    pcMat.uniforms.parla.value = .55 + (s.yaw.d + s.bakX.d) * 1.6;
    hepsi.rotation.y = s.yaw.d + s.bakX.d + (1 - kis(k, 0, 1)) * -.34 - orta * .05 * yon;
    hepsi.rotation.x = s.bakY.d;
    // Telefon: açılışta yükselir, iş değişince kendi ekseninde bir tur döner ve arkası görünürken ekranı değişir.
    const cikis = cik(kis((k - .15) / .85, 0, 1));
    const ty = TH / 2 + .115 + orta * .12;
    TEL.position.y = ty - (1 - cikis) * .30;
    donen.rotation.set(-5 * D, TEL.userData.y + ge * Math.PI * 2 * yon + (1 - cikis) * 2.4, 0);
    donen.scale.setScalar(.86 + .14 * cikis);
    telMat.uniforms.parla.value = .5 + (s.yaw.d + s.bakX.d) * 1.4; telMat.uniforms.isik.value = .15 + .85 * cikis;
    if (gecis && g >= .5 && !gecis.tel) { gecis.tel = true; telMat.uniforms.a.value = telMat.uniforms.b.value = gecis.d[1]; }
    tg.position.set(TEL.position.x, .008, TEL.position.z + .02); tg.rotation.z = donen.rotation.y;
    tg.material.uniforms.guc.value = (.55 - orta * .22) * cikis;
  }
  function adim(zaman) {
    kare = 0; if (bitti) return;
    // Yavaş cihazda çözünürlük kademeyle iner; hareket akıcı kalır.
    if (son && !sabit) { agir = zaman - son > 45 ? agir + 1 : Math.max(0, agir - 1); if (agir > 14 && oran > 1) { agir = 0; oran = Math.max(1, oran * .75); renderer.setPixelRatio(oran); } }
    const dt = Math.min(.034, son ? (zaman - son) / 1000 : .016); son = zaman;
    let suruyor = false;
    for (const ad in s) {
      const y = s[ad];
      for (let i = 0; i < 2; i++) { y.v += ((y.h - y.d) * y.sert - y.v * y.son) * dt / 2; y.d += y.v * dt / 2; }
      if (Math.abs(y.h - y.d) > .0004 || Math.abs(y.v) > .0008) suruyor = true; else { y.d = y.h; y.v = 0; }
    }
    if (gecis) {
      gecis.t += dt / 1.35; suruyor = true;
      if (gecis.t >= 1) { ayarla(); pcMat.uniforms.a.value = pcMat.uniforms.b.value; gecis = null; if (sira !== null) { const x = sira; sira = null; git(x[0], x[1]); } }
    }
    ayarla(); renderer.render(sahne, kamera);
    if (suruyor && gorunur) iste(); else son = 0;
  }
  function iste() { if (!kare && !bitti && gorunur) kare = requestAnimationFrame(adim); }

  function git(i, yon) {
    if (i === simdi && !gecis) return;
    if (gecis) { sira = [i, yon]; return; }
    simdi = i;
    isDoku(i).then((d) => {
      if (bitti || simdi !== i) return;
      if (gecis) { sira = [i, yon]; return; }
      pcMat.uniforms.b.value = d[0]; gecis = { t: 0, yon: yon || 1, d, tel: false }; iste();
    }).catch(() => {});
  }

  const olcum = new ResizeObserver(yerlestir); olcum.observe(kutu);
  tuval.addEventListener("webglcontextlost", (e) => { e.preventDefault(); bitti = true; if (api.kayip) api.kayip(); });
  const api = {
    git, tuval,
    kapak(p) { p = kis(p, 0, 1); if (Math.abs(p - s.ac.h) > .002) { s.ac.h = p; iste(); } },
    cevir(aci) { s.yaw.h = aci; iste(); },
    bak(x, y) { s.bakX.h = x * .085; s.bakY.h = y * .022; iste(); },
    gorun(v) { gorunur = v; if (v) { son = 0; iste(); } },
    gerisi() { let z = Promise.resolve(); isler.forEach((_, i) => { z = z.then(() => isDoku(i)).catch(() => {}); }); return z; },
    // Yedek görsellerin çizimi için: geçişsiz, tek kare
    kareCiz(i, yaw = 0) { return isDoku(i).then((d) => { [pcMat, telMat].forEach((m, k) => { m.uniforms.a.value = m.uniforms.b.value = d[k]; }); s.ac.d = s.ac.h = 1; s.yaw.d = s.yaw.h = yaw; ayarla(); renderer.render(sahne, kamera); }); },
    sahne, kamera, renderer, parcalar: { DIZ, TEL, kaide, tg, donen, hepsi, kapak, fildisi, yer }
  };
  isDoku(0).then((d) => {
    pcMat.uniforms.a.value = pcMat.uniforms.b.value = d[0]; telMat.uniforms.a.value = telMat.uniforms.b.value = d[1];
    yerlestir(); renderer.compile(sahne, kamera); iste();
    requestAnimationFrame(() => requestAnimationFrame(() => hazir && hazir(api)));
  }).catch(() => { bitti = true; if (api.kayip) api.kayip(); });
  return api;
}
