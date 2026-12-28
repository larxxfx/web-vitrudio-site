/* Araçlar dolabı: çekmeceler, açılan kart, arama ve karşılaştırma. Kütüphane kullanmaz.
   Sayfadaki liste ve kart düz HTML'dir. Çekmecenin açılışı Blender'da çizilmiş karelerdir (img/dolap/cekmece/*.bin); kamera, yazı ve kart
   aynı izdüşümle hesaplanır, bu yüzden çizim ile sayfa üst üste oturur. Ölçüler kaynak/dolap/cekmece.py ile ortaktır. */
(() => {
const KOK = "/larxxfx/web-vitrudio-site/claude/dergi-deneme/d33", UZ = ".html";
const D = document, H = D.documentElement, ana = D.querySelector(".dl"), sahne = D.querySelector(".dl-sahne"), dolap = D.querySelector(".dl-dolap");
if (!sahne || !dolap.animate) return;
const $ = (s, k = D) => k.querySelector(s), $$ = (s, k = D) => [...k.querySelectorAll(s)];
const sakin = matchMedia("(prefers-reduced-motion:reduce)"), LI = $$(".dl-gozler li"), N = LI.length - 1;
const yap = (t, c, i) => { const e = D.createElement(t); if (c) e.className = c; if (i) e.append(...[].concat(i)); return e; };
const IK = { kapat: "M5 5l14 14M19 5L5 19", geri: "M14.5 5.5L8 12l6.5 6.5", ileri: "M9.5 5.5L16 12l-6.5 6.5" };
const ikon = (ad, etiket, c = "") => { const b = yap("button", c); b.type = "button"; b.setAttribute("aria-label", etiket); b.innerHTML = `<svg viewBox="0 0 24 24" aria-hidden="true"><path d="${IK[ad]}"/></svg>`; return b; };
const sadele = s => s.toLocaleLowerCase("tr").normalize("NFD").replace(/[\u0300-\u036f]/g, "").replace(/ı/g, "i");
const slugu = li => { const a = $("a", li); return a ? a.getAttribute("href").replace(/\.html$/, "").split("/").pop() : ""; };
const adi = i => $("span", LI[i]).textContent, SL = LI.map(slugu), LISTE = KOK + "/toolbox" + UZ, adres = s => KOK + "/toolbox/" + s + UZ;
const LBAS = $(".dl-kart") ? "Yapay Zekâ Araç Kutusu: yapay zekâ araçları rehberi | VİTRUDİO Academy" : D.title;

/* ---------- Çekmecelerin parçaları ---------- */
const bos = yap("i", "dl-delik").cloneNode(), img = $("picture img", dolap);
LI.forEach(li => {
  const ic = li.firstElementChild, cek = yap("div", "dl-cek");
  cek.append(ic); li.append(bos.cloneNode(), yap("i", "dl-golge"), cek);
});
$("[data-karsilastir]").hidden = false; $(".dl-suz").hidden = false;
const duzen = () => /yatay/.test(img.currentSrc) ? "yatay" : /tablet/.test(img.currentSrc) ? "tablet" : "dikey";
let yuklu = "";
function dose() {
  const d = duzen(), W = dolap.offsetWidth, Y = dolap.offsetHeight, u = $(".dl-gozler"), src = `url("${img.currentSrc}")`, arka = `url("${KOK}/img/dolap/${d}-bos.webp")`;
  LI.forEach(li => {
    const x = u.offsetLeft + li.offsetLeft, y = u.offsetTop + li.offsetTop, c = $(".dl-cek", li), f = c.lastElementChild, dl = $(".dl-delik", li);
    for (const [e, k, r] of [[f, c, src], [dl, dl, arka]]) { e.style.backgroundImage = r; e.style.backgroundSize = `${W}px ${Y}px`; e.style.backgroundPosition = `${-(x + k.offsetLeft)}px ${-(y + k.offsetTop)}px`; }
  });
  if (yuklu !== d) { yuklu = d; new Image().src = `${KOK}/img/dolap/${d}-bos.webp`; }
}
const oynat = () => LI.forEach(li => li.classList.add("dl-oynar"));

/* ---------- Açılan kartın çerçevesi ---------- */
const perde = yap("div", "dl-perde"), yer = yap("div", "dl-yer"); yer.hidden = true;
yer.setAttribute("role", "dialog"); yer.setAttribute("aria-modal", "true"); ana.append(perde, yer);
let acik = -1, sira = 0, kaynak = new Map(), masa = []; // acik: çekmece no, N: karşılaştırma
const ilk = $(".dl-kart"); if (ilk) { kaynak.set(ilk.dataset.slug, Promise.resolve({ k: ilk, b: D.title })); ilk.remove(); }
const getir = s => { if (!kaynak.has(s)) kaynak.set(s, fetch(adres(s)).then(r => { if (!r.ok) throw r.status; return r.text(); }).then(t => { const d = new DOMParser().parseFromString(t, "text/html"); return { k: D.importNode($(".dl-kart", d), true), b: d.title }; }).catch(h => { kaynak.delete(s); throw h; })); return kaynak.get(s); };
LI.slice(0, N).forEach((li, i) => ["pointerenter", "focusin"].forEach(o => li.addEventListener(o, () => { getir(SL[i]).catch(() => {}); if (sahne.classList.contains("dl-hazir")) { paket(); fon(i); } }, { once: true, passive: true })));

function kur(k) { // kartın yüzlerini sekmelere çevirir
  const c = k.cloneNode(true), sec = $$("section[data-yuz]", c), bar = yap("div", "dl-sekme"); bar.setAttribute("role", "tablist"); bar.setAttribute("aria-label", "Kartın yüzleri");
  const goster = (n, odak) => { sec.forEach((s, i) => { s.hidden = i !== n; const b = bar.children[i]; b.setAttribute("aria-selected", i === n); b.tabIndex = i === n ? 0 : -1; if (i === n && odak) b.focus(); }); sec[n].scrollTop = 0; };
  sec.forEach((s, i) => { const b = yap("button", "", s.dataset.yuz); b.type = "button"; b.id = "dl-s" + i; b.setAttribute("role", "tab"); b.setAttribute("aria-controls", s.id = "dl-y" + i); s.setAttribute("role", "tabpanel"); s.setAttribute("aria-labelledby", b.id); s.tabIndex = 0; b.onclick = () => goster(i); bar.append(b); });
  bar.onkeydown = e => { const n = sec.findIndex(s => !s.hidden), y = { ArrowRight: n + 1, ArrowLeft: n - 1, Home: 0, End: sec.length - 1 }[e.key]; if (y === undefined) return; e.preventDefault(); e.stopPropagation(); goster((y + sec.length) % sec.length, true); };
  const h = $("h1", c); h.id = "dl-baslik"; h.tabIndex = -1; const f = $("footer", c), s = c.dataset.slug;
  const o = $("[data-kopya]", c); if (o && navigator.clipboard) { const b = yap("button", "dl-ince", "Kopyala"); b.type = "button"; b.onclick = async () => { try { await navigator.clipboard.writeText(o.textContent); b.textContent = "Kopyalandı"; } catch { b.textContent = "Kopyalanamadı"; } setTimeout(() => b.textContent = "Kopyala", 1800); }; o.after(b); }
  const m = yap("button", "dl-ince", "Karşılaştır"); m.type = "button"; m.onclick = () => { masa = [s, ...masa.filter(x => x !== s)].slice(0, 3); git(N); };
  const g = ikon("geri", "Önceki çekmece"), i = ikon("ileri", "Sonraki çekmece"); g.onclick = () => komsu(-1); i.onclick = () => komsu(1);
  f.append(m, yap("div", "dl-gec", [g, i]));
  const x = ikon("kapat", "Kartı kapat", "dl-kapat"); x.onclick = kapat; goster(0);
  return [bar, c, x];
}
const komsu = y => { const g = LI.map((l, i) => i).filter(i => i < N && !LI[i].classList.contains("dl-sonuk")), L = g.length > 1 ? g : [...Array(N).keys()]; git(L[(L.indexOf(acik) + y + L.length) % L.length]); };

/* ---------- Karşılaştırma ---------- */
async function karsi() {
  const A = LI[N - 0] && SL.slice(0, N), v = masa.filter(s => A.includes(s)); for (const s of ["claude", "chatgpt", "gemini", ...A]) if (v.length < 2 && !v.includes(s)) v.push(s);
  masa = v; const K = yap("div", "dl-kars"), h = yap("h2", "", "Yan yana"); h.id = "dl-baslik"; h.tabIndex = -1;
  const t = yap("table", "dl-kisa"), dv = yap("button", "dl-ince", "Hepsini göster"); dv.type = "button"; dv.onclick = () => { dv.textContent = t.classList.toggle("dl-kisa") ? "Hepsini göster" : "Kısalt"; }; K.append(h, t, dv); const x = ikon("kapat", "Karşılaştırmayı kapat", "dl-kapat"); x.onclick = kapat;
  const ciz = async odak => {
    const P = await Promise.all(masa.map(s => getir(s))), uc = masa.length < 3; t.textContent = "";
    t.innerHTML = `<colgroup><col>${"<col>".repeat(3)}</colgroup>`; const bas = t.createTHead().insertRow(); bas.append(yap("td"));
    for (let i = 0; i < 3; i++) { const th = yap("th", i === 2 ? "uc" : ""), s = yap("select"); th.scope = "col"; s.setAttribute("aria-label", `${i + 1}. araç`); if (i === 2) s.append(new Option("Bir araç daha", ""));
      A.forEach((a, n) => { const o = new Option(adi(n), a); o.disabled = masa.includes(a) && masa[i] !== a; s.append(o); }); s.value = masa[i] || "";
      s.onchange = () => { if (s.value) masa[i] = s.value; else masa.splice(i, 1); tarihe("replace", N); ciz(i); }; th.append(s); bas.append(th); }
    const g = t.createTBody(); for (const [b, ad] of [["ucretsiz", "Ücretsiz"], ["ucretli", "Ücretli"], ["is", "Ne için"], ["guclu", "Güçlü yanı"], ["sinir", "Sınırı"]]) { const r = g.insertRow(), th = yap("th", "", ad); th.scope = "row"; r.append(th);
      for (let i = 0; i < 3; i++) { const td = r.insertCell(); if (i === 2) td.className = "uc"; const e = P[i] && $(`[data-b="${b}"]`, P[i].k); if (e) td.append(e.matches("ul") ? yap("ul", "", [...e.children].map(l => l.cloneNode(true))) : yap("div", "", [...e.childNodes].map(n => n.cloneNode(true)))); } }
    if (odak !== undefined) $$("select", t)[odak].focus();
  };
  await ciz(); return [K, x];
}

/* ---------- Yakın plan: çizilmiş çekmece ---------- */
// birim: yatayda ekran eni, dik düzende çekmece gözünün ekrandaki eni. k: kare çerçevesi, f: fon çerçevesi (ufuk noktasına göre), cw: dolap biriminde göz eni,
// q: çekmece ölçeği, yz/ln/lh/ly: etiket yazısı, fw/fh/fy: yükselen fişin eni, boyu, orta yüksekliği (kaynak/dolap/cekmece.py)
const OL = {
  yatay: { k: [-.5, -.02, -.33, .30], f: [-.5, .5, -.39, .39], cw: .26333, q: 1, yz: .0255, ln: .16, lh: .055, ly: -.030, fw: .2056, fh: .142, fy: .139 },
  tablet: { k: [-.72, .72, -.56, 1.16], f: [-.98, .98, -2, 1.24], cw: .30133, q: 1, yz: .0245, ln: .2, lh: .055, ly: -.027, fw: .2436, fh: .1104, fy: .107 },
  dikey: { k: [-.72, .72, -.56, 1.16], f: [-.70, .70, -2, 1.24], cw: .462, q: 1.5332, yz: .054, ln: .33, lh: .104, ly: -.040, fw: .24, fh: .1079, fy: .1044 }
};
const KLS = KOK + "/img/dolap/cekmece/", SUR = "?v=3", FIS = 1.315, SON = 58, PAY = .292; // FIS: fişin elden çıktığı an (sn)
const zaman = n => n < 34 ? n / 45 : 34 / 45 + (n - 34) / 30, kareNo = t => Math.max(0, Math.min(SON, Math.round(t < 34 / 45 ? t * 45 : 34 + (t - 34 / 45) * 30)));
function konum(t) { // çekmecenin yolu: önce takılır, kayar, durdurucuya vurup azıcık teper
  if (t <= 0) return 0; if (t < .07) return .0035 * (t / .07) ** 2;
  const u = Math.min(1, (t - .07) / .66), g = u < 1 ? u * u * (3 - 2 * u) * .35 + (1 - (1 - u) ** 3) * .65 : 1;
  return u < 1 ? PAY * (.012 + .988 * g) : PAY * (1 - .020 * Math.exp(-11 * (t - .73)) * Math.abs(Math.sin(23 * (t - .73))));
}
const yakin = yap("div", "dl-yakin"), tuval = yap("canvas"), yazi = yap("span", "dl-yazi"), cz = tuval.getContext("2d"); yakin.setAttribute("aria-hidden", "true"); yakin.append(tuval, yazi); ana.insertBefore(yakin, perde);
const PK = {}, FN = {}, bmp = new Map(); let pk = null, cizili = -1;
function paket() { // bütün kareler tek dosyada: kare sayısı, boyları, sonra resimler
  const d = duzen(); return PK[d] = PK[d] || fetch(KLS + d + ".bin" + SUR).then(r => { if (!r.ok) throw r.status; return r.arrayBuffer(); }).then(b => { const v = new DataView(b), n = v.getUint32(0, true), K = []; let y = 4 + n * 4; for (let i = 0; i < n; i++) { const u = v.getUint32(4 + i * 4, true); K.push(new Blob([new Uint8Array(b, y, u)], { type: "image/webp" })); y += u; } return { d, K }; }).then(async p => { if (d === duzen()) { sec(p); for (let i = 0; i < 8; i++) coz(i); await bmp.get(0)?.s; } return p; }).catch(() => { delete PK[d]; return null; });
}
const coz = n => { if (!pk || n < 0 || n > SON + 1 || bmp.has(n)) return bmp.get(n)?.s; const e = { b: null }, p = pk; bmp.set(n, e); return e.s = createImageBitmap(p.K[n]).then(b => { if (bmp.get(n) === e) e.b = b; else b.close(); }, () => { e.f = 1; }); };
const sec = p => { if (pk !== p) { pk = p; cizili = -1; bosalt(1, 0); } };
const bosalt = (a, b) => bmp.forEach((e, n) => { if (n < a || n > b) { bmp.delete(n); e.b?.close(); } });
const iri = () => H.clientWidth * (window.devicePixelRatio || 1) > { yatay: 1750, tablet: 1250, dikey: 960 }[duzen()]; // büyük fon yalnız büyük ya da keskin ekrana iner
const fon = i => { const y = duzen() + "-" + i; if (!FN[y]) { const g = new Image(); g.className = "dl-fon"; g.alt = ""; g.src = KLS + y + (iri() ? "-b" : "") + ".webp" + SUR; FN[y] = { g, s: g.decode().then(() => g, () => null) }; } return FN[y].s; };
function ciz(n) { const e = bmp.get(n)?.b; if (!e) return false; if (tuval.width !== e.width || tuval.height !== e.height) { tuval.width = e.width; tuval.height = e.height; } else cz.clearRect(0, 0, e.width, e.height); cz.drawImage(e, 0, 0); cizili = n; return true; }
const etiket = (h, t) => { const b = h.birim, o = h.o, w = o.ln * b, y = o.lh * b; yazi.style.transform = `translate(${h.ox}px,${h.oy}px) perspective(${h.per}px) translate3d(${h.tx - h.ox}px,${h.ty - h.oy}px,0) rotateX(${h.a}deg) translate3d(${-w / 2}px,${o.ly * b - y / 2}px,${(konum(t) + .0055) * o.q * b}px)`; };
function kurYakin(h, i, g) {
  const kutu = (e, k) => Object.assign(e.style, { left: h.ox + k[0] * h.U + "px", top: h.oy + k[2] * h.U + "px", width: (k[1] - k[0]) * h.U + "px", height: (k[3] - k[2]) * h.U + "px" });
  $(".dl-fon", yakin)?.remove(); if (g) { kutu(g, h.o.f); yakin.prepend(g); } kutu(tuval, h.o.k); yakin.style.clipPath = `inset(${h.ub}px 0 0 0)`;
  Object.assign(yazi.style, { width: h.o.ln * h.birim + "px", height: h.o.lh * h.birim + "px", fontSize: h.o.yz * h.birim + "px" }); yazi.textContent = adi(i);
}
function oynatKare(no, h, bas, bit, hiz, an, is) { // bas..bit saniye; hiz eksi ise geri. an saniyesinde is() çağrılır
  return new Promise(ok => { let t0 = 0, oldu = false; const y = bit > bas ? 1 : -1, a = y < 0 ? 3 : 1; // geri oynarken üç karede bir
    const adim = s => { if (no !== sira) return ok(false); t0 = t0 || s; const t = y > 0 ? Math.min(bit, bas + (s - t0) / 1000 * hiz) : Math.max(bit, bas - (s - t0) / 1000 * hiz), n = Math.floor(kareNo(t) / a) * a;
      for (let i = 0; i < 9; i++) coz(n + i * y * a); y > 0 ? bosalt(n - 2, n + 12) : bosalt(n - 9 * a, n + 2 * a);
      for (let m = n; m !== cizili && Math.abs(m - n) < 6 * a; m -= y * a) if (ciz(m)) break;
      etiket(h, zaman(Math.max(0, cizili))); if (!oldu && is && t >= an) { oldu = true; is(); }
      t === bit && (cizili === n || bmp.get(n)?.f) ? ok(true) : requestAnimationFrame(adim); };
    requestAnimationFrame(adim); });
}
const keskin = async (no, h) => { // duran çekmecenin büyük çizimi, küçük karenin üstüne yumuşakça gelir
  await coz(SON + 1); if (no !== sira) return; const a = cizili === SON && bmp.get(SON)?.b, b = bmp.get(SON + 1)?.b;
  if (a && b) { tuval.width = b.width; tuval.height = b.height; const t0 = performance.now(); let k = 0;
    while (k < 1) { k = Math.min(1, (performance.now() - t0) / 160); cz.globalCompositeOperation = "source-over"; cz.clearRect(0, 0, b.width, b.height); cz.globalAlpha = 1 - k; cz.drawImage(a, 0, 0, b.width, b.height); cz.globalCompositeOperation = "lighter"; cz.globalAlpha = k; cz.drawImage(b, 0, 0); cz.globalAlpha = 1; cz.globalCompositeOperation = "source-over"; if (k < 1) await new Promise(r => requestAnimationFrame(r)); if (no !== sira) return; } }
  if (ciz(SON + 1)) etiket(h, 9); bosalt(SON + 1, SON + 1);
};

/* ---------- Hareket ---------- */
const kam = (x, y, a, s, cx, cy) => `translate3d(${x}px,${y}px,0) rotateX(${a}deg) scale3d(${s},${s},${s}) translate3d(${-cx}px,${-cy}px,0)`;
let durum = null; // açık çekmecenin hedef() sonucu
function hedef(i) {
  const li = LI[i], d = duzen(), o = OL[d], genis = d === "yatay", u = $(".dl-gozler"), cx = u.offsetLeft + li.offsetLeft + li.offsetWidth / 2, cy = u.offsetTop + li.offsetTop + li.offsetHeight / 2, V = H.clientWidth, W = H.clientHeight, bar = $(".bar"), ub = Math.max(0, bar ? bar.getBoundingClientRect().bottom : 0);
  const s0 = sahne.getBoundingClientRect(), x0 = s0.left + dolap.offsetLeft, y0 = s0.top, ge = li.offsetWidth;
  let k; // kartın yeri
  if (i === N) k = genis ? { l: V * .08, t: ub + 26, w: V * .84, h: W - ub - 56 } : { l: 10, t: ub + 12, w: V - 20, h: W - ub - 26 };
  else if (genis) { const w = Math.min(820, V * .56), h = Math.min(650, W - ub - 50); k = { l: Math.min(V * .41, V - w - 24), t: ub + (W - ub - h) / 2 - 4, w, h }; }
  else { const w = Math.min(720, V - 20), h = Math.min(W - ub - (W > 620 ? V < 560 ? 124 : 330 : 24), 660); k = { l: (V - w) / 2, t: ub + 10, w, h }; }
  const w = V * (genis ? .235 : d === "tablet" ? .52 : .74), s = w / ge, U = genis ? V : w, per = U * (genis ? 1.15 : 3.1), a = i === N ? -14 : genis ? -34 : -30;
  const ox = V / 2, oy = genis || i === N ? (W + ub) / 2 : W - (V < 560 ? 46 : 84) - .93 * w, tx = genis && i !== N ? V * .236 : V / 2, ty = i === N ? W * .5 : genis ? oy - .06 * V : oy + .0407 * w; // dik ekranda çekmecenin önü alt kenara oturur
  return { k, o, U, per, a, ox, oy, tx, ty, ub, birim: w / o.cw, son: kam(tx - x0, ty - y0, a, i === N ? s * .7 : s, cx, cy), ilk: kam(cx, cy, 0, 1, cx, cy), px: tx / V * 100, py: genis ? 60 : 92, og: `${ox - s0.left}px ${oy - s0.top}px` };
}
const bekle = a => a.finished.catch(() => {}), sure = ms => new Promise(r => setTimeout(r, ms));
const sabitle = (e, a, v) => { e.style.transform = v; a.finished.then(() => a.cancel(), () => {}); return a; }; // bitince değer stilde kalır: tarayıcı yazıyı yeni ölçüde keskin çizer
const kamera = (h, ms, bas) => { const t = bas || getComputedStyle(dolap).transform; dolap.getAnimations().forEach(a => a.cancel()); return sabitle(dolap, dolap.animate([{ transform: t === "none" ? h.ilk : t }, { transform: h.son }], { duration: ms, easing: "cubic-bezier(.5,.02,.12,1)" }), h.son); };
const sol = (v, ms, gec = 0) => { const o = getComputedStyle(yakin).opacity; yakin.getAnimations().forEach(a => a.cancel()); yakin.style.opacity = v; return yakin.animate([{ opacity: o }, { opacity: v }], { duration: ms, delay: gec, fill: "backwards", easing: "linear" }); };
// kart, çekmeceden yükselen fişin tam yerinden kalkar
const fisten = h => { const o = h.o, b = h.birim * o.q, k = h.k; return `translate(${h.ox - k.l - k.w / 2}px,${h.oy - k.t - k.h / 2}px) perspective(${h.per}px) translate3d(${h.tx - h.ox}px,${h.ty - h.oy}px,0) rotateX(${h.a}deg) translate3d(0,${-o.fy * b}px,${(PAY - .207) * b}px) scale(${o.fw * b / k.w},${o.fh * b / k.h})`; };
const yerde = h => `translate(0,0) perspective(${h.per}px) translate3d(0,0,0) rotateX(0deg) translate3d(0,0,0) scale(1,1)`;
const icleri = () => [...yer.children].flatMap(e => e.matches(".dl-kart,.dl-kars") ? [...e.children] : [e]);
function kartGel(h, fisli, ms) {
  yer.getAnimations({ subtree: true }).forEach(a => a.cancel()); yer.style.opacity = "";
  if (!fisli) { yer.animate([{ opacity: 0 }, { opacity: 1 }], { duration: ms, easing: "ease-out" }); return; }
  yer.animate([{ transform: fisten(h), filter: "brightness(.84)" }, { transform: yerde(h), filter: "brightness(1)" }], { duration: ms, easing: "cubic-bezier(.45,.05,.12,1)" });
  icleri().forEach(e => e.animate([{ opacity: 0 }, { opacity: 0, offset: .38 }, { opacity: 1, offset: .8 }, { opacity: 1 }], { duration: ms }));
}
function kartGit(h, fisli, ms) {
  const t = getComputedStyle(yer).transform;
  yer.getAnimations({ subtree: true }).forEach(a => a.cancel()); if (yer.hidden || yer.style.opacity === "0") return Promise.resolve();
  if (fisli) icleri().forEach(e => e.animate([{ opacity: 1 }, { opacity: 0, offset: .45 }, { opacity: 0 }], { duration: ms, fill: "forwards" }));
  const a = yer.animate(fisli ? [{ transform: t === "none" ? yerde(h) : t }, { transform: fisten(h) }] : [{ opacity: 1 }, { opacity: 0 }], { duration: ms, easing: fisli ? "cubic-bezier(.5,0,.6,1)" : "ease-in", fill: "forwards" });
  return bekle(a);
}
const geriHazir = () => { const n = Math.floor(kareNo(FIS) / 3) * 3; for (let i = 0; i < 5; i++) coz(n - i * 3); return bmp.get(n)?.s; };
const kapaliKare = async (no, h, hiz) => { if (!(cizili > 0 && yakin.style.opacity === "1")) return; if (cizili > SON) await geriHazir(); if (no === sira) await oynatKare(no, h, cizili > SON ? FIS : Math.min(FIS, zaman(cizili)), 0, hiz); }; // kareler geriye: fiş iner, çekmece kapanır
async function ac(i, hemen, yaz) { // yaz: adres çubuğuna nasıl işlenecek
  const no = ++sira, tez = hemen || sakin.matches, eski = acik, once = durum; let ic, b;
  const P = i === N ? null : paket(), F = i === N ? null : fon(i);
  try { if (i === N) { ic = await karsi(); b = "Araçları karşılaştırın | VİTRUDİO Academy"; } else { const r = await getir(SL[i]); ic = kur(r.k); b = r.b; } }
  catch { if (no !== sira) return; location.href = i === N ? LISTE : adres(SL[i]); return; }
  if (no !== sira) return; D.title = b; acik = i; if (yaz) tarihe(yaz, i); oynat(); const h = hedef(i), acikti = sahne.classList.contains("dl-acik");
  H.classList.add("dl-kilit"); sahne.classList.add("dl-acik"); ana.classList.add("dl-acik"); ana.classList.toggle("dl-karsda", i === N); perde.style.setProperty("--px", h.px + "%"); perde.style.setProperty("--py", h.py + "%");
  for (const e of [sahne, $(".dl-not"), $("footer.foot")]) if (e) e.inert = true;
  const koy = () => { Object.assign(yer.style, { left: h.k.l + "px", top: h.k.t + "px", width: h.k.w + "px", height: h.k.h + "px", opacity: "0" }); yer.setAttribute("aria-labelledby", "dl-baslik"); yer.replaceChildren(...ic); yer.hidden = false; $("#dl-baslik").focus({ preventScroll: true }); };
  durum = h; LI.forEach((l, n) => l.classList.toggle("dl-secili", n === i));
  if (tez) { // hareketsiz: son hâl
    koy(); sahne.style.perspective = h.per + "px"; sahne.style.perspectiveOrigin = h.og; dolap.getAnimations().forEach(a => a.cancel()); dolap.style.transform = h.son; yakin.style.opacity = 0; kartGel(h, false, 160);
    if (i === N) return; Promise.all([P, F]).then(async ([p, g]) => { if (no !== sira || !p) return; sec(p); kurYakin(h, i, g); await keskin(no, h); if (no === sira) sol(1, 160); }); return;
  }
  if (once && eski >= 0) { await Promise.all([kartGit(once, false, 150), eski < N ? kapaliKare(no, once, 4.2) : 0]); if (no !== sira) return; sol(0, 110); }
  else if (yakin.style.opacity === "1") sol(0, 110);
  koy(); sahne.style.perspective = h.per + "px"; sahne.style.perspectiveOrigin = h.og;
  const seri = eski >= 0, ms = seri ? 440 : 720, k = kamera(h, ms, acikti ? "" : h.ilk);
  if (i === N) { await sure(ms * .45); if (no === sira) kartGel(h, false, 320); return; }
  const [p, g] = await Promise.race([Promise.all([P, F, sure(ms - 230)]), sure(ms + 1100).then(() => [])]); if (no !== sira) return;
  if (!p) { kartGel(h, false, 260); P.then(async p => { const g = await F; if (!p || no !== sira) return; sec(p); kurYakin(h, i, g); await keskin(no, h); if (no === sira) sol(1, 240); }); return; } // yavaş bağlantı: kart beklemez
  sec(p); await coz(0); if (no !== sira) return; kurYakin(h, i, g); cizili = -1; if (!ciz(0)) cz.clearRect(0, 0, tuval.width, tuval.height); etiket(h, 0); sol(1, 170); await sure(130); if (no !== sira) return;
  const hiz = seri ? 1.7 : 1.12;
  if (await oynatKare(no, h, 0, zaman(SON), hiz, FIS - .02, () => kartGel(h, true, seri ? 420 : 600))) keskin(no, h);
}
async function kapa() {
  if (acik < 0) return; const no = ++sira, i = acik, li = LI[i], h = durum; acik = -1; durum = null; D.title = LBAS;
  const bitir = () => { yer.hidden = true; yer.replaceChildren(); yer.getAnimations({ subtree: true }).forEach(a => a.cancel()); };
  ana.classList.remove("dl-acik"); for (const e of [sahne, $(".dl-not"), $("footer.foot")]) if (e) e.inert = false; li.querySelector("a,button").focus({ preventScroll: true });
  const cizimli = i < N && yakin.style.opacity === "1", son = () => { dolap.getAnimations().forEach(a => a.cancel()); dolap.style.transform = ""; yakin.getAnimations().forEach(a => a.cancel()); yakin.style.opacity = 0; LI[i].classList.remove("dl-secili"); sahne.classList.remove("dl-acik"); H.classList.remove("dl-kilit"); bosalt(0, 8); for (let n = 0; n < 8; n++) coz(n); };
  if (sakin.matches) { bitir(); son(); return; }
  if (cizimli) { geriHazir(); await kartGit(h, true, 300); if (no !== sira) return; bitir(); await kapaliKare(no, h, 2.6); if (no !== sira) return; sol(0, 120); }
  else { await kartGit(h, false, 180); if (no !== sira) return; bitir(); }
  const t = getComputedStyle(dolap).transform; dolap.getAnimations().forEach(a => a.cancel()); dolap.style.transform = "";
  await bekle(dolap.animate([{ transform: t }, { transform: h.ilk }], { duration: 560, easing: "cubic-bezier(.4,0,.15,1)" })); if (no === sira) son();
}

/* ---------- Adres ---------- */
const suzQ = () => { const q = new URLSearchParams(); if (ara.value.trim()) q.set("ara", ara.value.trim()); if (kat) q.set("kategori", kat); return q.size ? "?" + q : ""; };
const yolu = i => i < 0 ? LISTE + suzQ() : i === N ? LISTE + "?karsilastir=" + masa.join(",") : adres(SL[i]);
const tarihe = (t, i) => history[t + "State"]({ dl: 1, i, ic: history.state?.ic || t === "push" }, "", yolu(i));
async function git(i) { if (i === acik) return; await ac(i, false, acik < 0 ? "push" : "replace"); }
function kapat() { if (history.state?.ic) history.back(); else { kapa(); tarihe("replace", -1); } }
const oku = () => { const p = new URLSearchParams(location.search), s = location.pathname.replace(/\.html$/, "").split("/toolbox/")[1]; if (p.has("karsilastir")) { masa = p.get("karsilastir").split(",").filter(x => SL.includes(x)).slice(0, 3); return N; } return s ? SL.indexOf(s) : -1; };
addEventListener("popstate", () => { const i = oku(); i < 0 ? kapa() : i !== acik && ac(i); });
$(".dl-gozler").addEventListener("click", e => { if (e.ctrlKey || e.metaKey || e.shiftKey) return; const li = e.target.closest("li"); if (!li || !e.target.closest("a,button")) return; e.preventDefault(); if (acik < 0) git(LI.indexOf(li)); });
yer.addEventListener("click", e => { const a = e.target.closest("a"); if (!a || e.ctrlKey || e.metaKey || a.target) return; const i = SL.indexOf(new URL(a.href).pathname.replace(/\.html$/, "").split("/toolbox/")[1] || "-"); if (i >= 0) { e.preventDefault(); git(i); } });
perde.addEventListener("click", kapat);
addEventListener("keydown", e => {
  if (acik >= 0) { if (e.key === "Escape") { e.preventDefault(); kapat(); } else if (acik < N && !e.target.closest("[role=tablist],select,input") && (e.key === "ArrowRight" || e.key === "ArrowLeft")) { e.preventDefault(); komsu(e.key === "ArrowRight" ? 1 : -1); }
    else if (e.key === "Tab") { const f = $$("a[href],button,select,[tabindex='0']", yer).filter(x => x.offsetParent && x.tabIndex >= 0), s = D.activeElement, b = $(".bar"); if (!f.length) return; if (e.shiftKey && (s === f[0] || !yer.contains(s) || s.id === "dl-baslik")) { e.preventDefault(); f.at(-1).focus(); } else if (!e.shiftKey && (s === f.at(-1) || !yer.contains(s))) { e.preventDefault(); f[0].focus(); } }
    return; }
  const i = LI.findIndex(l => l.contains(D.activeElement)); if (i < 0) return; const c = getComputedStyle($(".dl-gozler")).gridTemplateColumns.split(" ").length, y = { ArrowRight: i + 1, ArrowLeft: i - 1, ArrowDown: i + c, ArrowUp: i - c }[e.key]; if (LI[y]) { e.preventDefault(); $("a,button", LI[y]).focus(); }
});

/* ---------- Arama ve kategori ---------- */
const ara = $(".dl-ara input"), sayac = $("[data-sayac]"), yok = $(".dl-bos"), KB = $$(".dl-katlar button"); let kat = "";
const VERI = LI.slice(0, N).map(li => sadele(li.dataset.ara));
function suz(yaz = true) {
  const q = sadele(ara.value.trim()).split(/\s+/).filter(Boolean), acikmi = !!(q.length || kat); let n = 0, ilkI = -1; if (acikmi) oynat();
  LI.slice(0, N).forEach((li, i) => { const v = (!kat || li.dataset.kategori === kat) && q.every(w => VERI[i].includes(w)); if (v) { n++; if (ilkI < 0) ilkI = i; } li.classList.toggle("dl-cik", acikmi && v); li.classList.toggle("dl-sonuk", acikmi && !v); });
  sahne.classList.toggle("dl-suzuyor", acikmi); KB.forEach(b => b.setAttribute("aria-pressed", b.dataset.kat === kat)); sayac.textContent = acikmi ? `${n} araç bulundu` : ""; yok.hidden = !!n || !acikmi;
  sahne.style.perspective = "1600px"; const s = sahne.getBoundingClientRect(); sahne.style.perspectiveOrigin = `50% ${H.clientHeight / 2 - s.top}px`; if (yaz) history.replaceState(history.state, "", yolu(-1)); return ilkI;
}
let bek; ara.addEventListener("input", () => { clearTimeout(bek); bek = setTimeout(suz, 120); });
ara.addEventListener("keydown", e => { if (e.key === "Enter") { e.preventDefault(); const i = suz(); if (i >= 0) { ara.blur(); git(i); } } });
KB.forEach(b => b.onclick = () => { kat = b.dataset.kat === kat ? "" : b.dataset.kat; const i = suz(); b.scrollIntoView({ inline: "center", block: "nearest", behavior: sakin.matches ? "auto" : "smooth" }); if (i >= 0 && kat) { const r = LI[i].getBoundingClientRect(); if (r.bottom > H.clientHeight - 20) scrollBy({ top: r.top - H.clientHeight * .45, behavior: sakin.matches ? "auto" : "smooth" }); } });
$("[data-temizle]").onclick = () => { ara.value = ""; kat = ""; suz(); ara.focus(); };

/* ---------- Başlangıç ---------- */
function basla() {
  dose(); sahne.classList.add("dl-hazir"); sahne.style.perspective = "1600px";
  const p = new URLSearchParams(location.search), i = oku(), kc = p.get("kategori") || location.hash.slice(1); ara.value = p.get("ara") || ""; if (KB.some(b => b.dataset.kat && b.dataset.kat === kc)) kat = kc; if (ara.value || kat) suz(false);
  const c = navigator.connection; if (!c?.saveData) window.requestIdleCallback ? requestIdleCallback(paket, { timeout: 2500 }) : setTimeout(paket, 900);
  if (i >= 0) { ac(i, true, "replace"); return; }
  if (sakin.matches || ara.value || kat) return; // açılışta çekmeceler sırayla kıpırdar
  oynat(); const s = getComputedStyle($(".dl-gozler")).gridTemplateColumns.split(" ").length, u = parseFloat(getComputedStyle(LI[0]).height);
  LI.forEach((li, n) => $(".dl-cek", li).animate([{ transform: "translateZ(1.2px)" }, { transform: `translateZ(${u * .42}px)`, offset: .42 }, { transform: "translateZ(1.2px)" }], { duration: 900, delay: 250 + (n % s + Math.floor(n / s)) * 85, easing: "ease-in-out" }));
}
let rz; addEventListener("resize", () => { clearTimeout(rz); rz = setTimeout(() => { dose(); if (acik >= 0) { const once = durum, h = durum = hedef(acik); if (once && once.o !== h.o) { yakin.getAnimations().forEach(a => a.cancel()); yakin.style.opacity = 0; } Object.assign(yer.style, { left: h.k.l + "px", top: h.k.t + "px", width: h.k.w + "px", height: h.k.h + "px", opacity: "" }); yer.getAnimations({ subtree: true }).forEach(a => a.cancel()); sahne.style.perspective = h.per + "px"; sahne.style.perspectiveOrigin = h.og; dolap.getAnimations().forEach(a => a.cancel()); dolap.style.transform = h.son; const no = ++sira, i = acik; if (i < N) Promise.all([paket(), fon(i)]).then(async ([p, g]) => { if (!p || no !== sira) return; sec(p); kurYakin(h, i, g); await keskin(no, h); if (no === sira) { yakin.getAnimations().forEach(a => a.cancel()); yakin.style.opacity = 1; } }); } }, 140); });
img.complete && img.naturalWidth ? basla() : img.addEventListener("load", basla, { once: true }); img.addEventListener("load", dose);
})();
