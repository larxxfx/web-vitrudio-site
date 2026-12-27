/* Araçlar dolabı: çekmeceler, açılan kart, arama ve karşılaştırma. Kütüphane kullanmaz.
   Sayfadaki liste ve kart düz HTML'dir; burada yalnız çekmecelerin üç boyutlu parçaları kurulur ve kart yerinde açılır. */
(() => {
const KOK = "/larxxfx/web-vitrudio-site/claude/dergi-deneme/d22", UZ = ".html";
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
  const ic = li.firstElementChild, cek = yap("div", "dl-cek", ["dl-ust", "dl-sol", "dl-sag", "dl-fis"].map(c => yap("i", c)));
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
    c.style.setProperty("--boy", f.offsetWidth * 1.45 + "px");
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
LI.slice(0, N).forEach((li, i) => ["pointerenter", "focusin"].forEach(o => li.addEventListener(o, () => getir(SL[i]).catch(() => {}), { once: true, passive: true })));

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

/* ---------- Hareket ---------- */
const yay = "cubic-bezier(.22,.8,.2,1)", kam = (x, y, a, s, cx, cy) => `translate3d(${x}px,${y}px,0) rotateX(${a}deg) scale3d(${s},${s},${s}) translate3d(${-cx}px,${-cy}px,0)`;
let durum = null; // {cx,cy,son,d}
function hedef(i) {
  const li = LI[i], u = $(".dl-gozler"), cx = u.offsetLeft + li.offsetLeft + li.offsetWidth / 2, cy = u.offsetTop + li.offsetTop + li.offsetHeight / 2, V = H.clientWidth, W = H.clientHeight, bar = $(".bar"), ub = Math.max(0, bar ? bar.getBoundingClientRect().bottom : 0);
  const s0 = sahne.getBoundingClientRect(), x0 = s0.left + dolap.offsetLeft, y0 = s0.top, genis = V >= 900 && V / W > 1.15, ge = li.offsetWidth;
  let k; // kartın yeri
  if (i === N) k = genis ? { l: V * .08, t: ub + 26, w: V * .84, h: W - ub - 56 } : { l: 10, t: ub + 12, w: V - 20, h: W - ub - 26 };
  else if (genis) { const w = Math.min(820, V * .56), h = Math.min(650, W - ub - 50); k = { l: Math.min(V * .41, V - w - 24), t: ub + (W - ub - h) / 2 - 4, w, h }; }
  else { const w = Math.min(720, V - 20), h = Math.min(W - ub - (W > 620 ? V < 560 ? 124 : 330 : 24), 660); k = { l: (V - w) / 2, t: ub + 10, w, h }; }
  const s = genis ? V * .235 / ge : Math.min(V * .74, 430) / ge, tx = i === N ? V / 2 : genis ? V * .236 : V / 2, a = genis ? -34 : -30, boy = $(".dl-cek", li).lastElementChild.offsetWidth * 1.45 * (genis ? .82 : .42);
  const D3 = boy * s, per = Math.max(900, V * 1.15), oy = (W + ub) / 2, f = per / (per - D3 * Math.cos(a * Math.PI / 180)); // dik ekranda çekmecenin önü alt kenara oturur
  const ty = i === N ? W * .5 : genis ? ub + (W - ub) * .40 : oy + (W - (V < 560 ? 46 : 84) - oy) / f + D3 * Math.sin(a * Math.PI / 180);
  return { cx, cy, k, d: i === N ? 0 : boy, son: kam(tx - x0, ty - y0, i === N ? -14 : a, i === N ? s * .7 : s, cx, cy), ilk: kam(cx, cy, 0, 1, cx, cy), px: tx / V * 100, py: genis ? 60 : 92, og: `${V / 2 - s0.left}px ${oy - s0.top}px`, per };
}
const bekle = a => a.finished.catch(() => {});
const sabitle = (e, a, v) => { e.style.transform = v; a.finished.then(() => a.cancel(), () => {}); return a; }; // bitince değer stilde kalır: tarayıcı yazıyı yeni ölçüde keskin çizer
async function ac(i, hemen) {
  const no = ++sira, tez = hemen || sakin.matches, eski = acik; let ic, b;
  try { if (i === N) { ic = await karsi(); b = "Araçları karşılaştırın | VİTRUDİO Academy"; } else { const r = await getir(SL[i]); ic = kur(r.k); b = r.b; } }
  catch { location.href = i === N ? LISTE : adres(SL[i]); return; }
  if (no !== sira) return; D.title = b; acik = i; oynat();
  const h = hedef(i), li = LI[i], cek = $(".dl-cek", li); H.classList.add("dl-kilit"); sahne.classList.add("dl-acik"); ana.classList.add("dl-acik"); ana.classList.toggle("dl-karsda", i === N);
  sahne.style.perspective = h.per + "px"; sahne.style.perspectiveOrigin = h.og; perde.style.setProperty("--px", h.px + "%"); perde.style.setProperty("--py", h.py + "%");
  LI.forEach(l => { if (l === li || !l.classList.contains("dl-secili")) return; const c = $(".dl-cek", l), t = getComputedStyle(c).transform; c.getAnimations().forEach(x => x.cancel()); c.style.transform = "";
    bekle(c.animate([{ transform: t }, { transform: "translateZ(1.2px)" }], { duration: tez ? 0 : 420, easing: "ease-in" })).then(() => { if (acik !== LI.indexOf(l)) { l.classList.remove("dl-secili"); c.style.transition = ""; } }); });
  li.classList.add("dl-secili"); const simdi = durum ? durum.son : h.ilk; durum = h;
  dolap.getAnimations().forEach(a => a.cancel());
  sabitle(dolap, dolap.animate([{ transform: eski >= 0 ? simdi : h.ilk }, { transform: h.son }], { duration: tez ? 0 : 1050, easing: "cubic-bezier(.45,.05,.15,1)" }), h.son);
  if (h.d) { cek.getAnimations().forEach(a => a.cancel()); cek.style.transition = "none"; sabitle(cek, cek.animate([{ transform: "translateZ(1.2px)" }, { transform: `translateZ(${h.d}px)` }], { duration: tez ? 0 : 900, delay: tez ? 0 : 230, easing: "cubic-bezier(.3,.9,.25,1)", fill: "backwards" }), `translateZ(${h.d}px)`); }
  const fis = $(".dl-fis", li); fis.getAnimations().forEach(a => a.cancel());
  if (h.d) fis.animate([{ translate: "0 0", opacity: 1 }, { translate: "0 -88%", opacity: 1, offset: .62 }, { translate: "0 -112%", opacity: 0 }], { duration: tez ? 0 : 620, delay: tez ? 0 : 560, easing: "ease-out", fill: "both" });
  Object.assign(yer.style, { left: h.k.l + "px", top: h.k.t + "px", width: h.k.w + "px", height: h.k.h + "px" }); yer.setAttribute("aria-labelledby", "dl-baslik");
  yer.replaceChildren(...ic); yer.hidden = false; for (const e of [sahne, $(".dl-not"), $("footer.foot")]) if (e) e.inert = true;
  const kx = h.px / 100 * H.clientWidth - (h.k.l + h.k.w / 2), ky = h.py / 100 * H.clientHeight - (h.k.t + h.k.h / 2);
  yer.getAnimations().forEach(a => a.cancel());
  yer.animate(tez ? [{ opacity: 0 }, { opacity: 1 }] : [{ opacity: 0, transform: `perspective(1400px) translate3d(${kx}px,${ky}px,0) rotateX(-38deg) scale(.3)`, offset: 0 }, { opacity: 1, offset: .18 }, { opacity: 1, transform: "perspective(1400px) translate3d(0,0,0) rotateX(0deg) scale(1)", offset: 1 }], { duration: tez ? 160 : 760, delay: tez ? 0 : eski >= 0 ? 620 : 820, easing: yay, fill: "backwards" });
  $("#dl-baslik").focus({ preventScroll: true });
}
async function kapa() {
  if (acik < 0) return; const no = ++sira, i = acik, li = LI[i], tez = sakin.matches, h = durum; acik = -1; durum = null; D.title = LBAS;
  const a = yer.animate(tez ? [{ opacity: 1 }, { opacity: 0 }] : [{ opacity: 1, transform: "none" }, { opacity: 0, transform: `translate3d(${(h.px / 100 * H.clientWidth - h.k.l - h.k.w / 2) * .5}px,120px,0) scale(.6)` }], { duration: tez ? 120 : 300, easing: "ease-in", fill: "forwards" });
  bekle(a).then(() => { if (no === sira) { yer.hidden = true; yer.replaceChildren(); } a.cancel(); });
  ana.classList.remove("dl-acik"); for (const e of [sahne, $(".dl-not"), $("footer.foot")]) if (e) e.inert = false; li.querySelector("a,button").focus({ preventScroll: true });
  const c = $(".dl-cek", li), t = { duration: tez ? 0 : 620, easing: "cubic-bezier(.5,0,.3,1)" }, cs = getComputedStyle(c).transform;
  [dolap, c].forEach(e => { e.getAnimations().forEach(x => x.cancel()); e.style.transform = ""; }); $(".dl-fis", li).getAnimations().forEach(x => x.cancel());
  if (h.d) c.animate([{ transform: cs }, { transform: "translateZ(1.2px)" }], t);
  const k = dolap.animate([{ transform: h.son }, { transform: h.ilk }], { ...t, duration: tez ? 0 : 820 }); await bekle(k); if (no !== sira) return;
  LI.forEach(l => { l.classList.remove("dl-secili"); $(".dl-cek", l).style.transition = ""; });
  sahne.classList.remove("dl-acik"); H.classList.remove("dl-kilit");
}

/* ---------- Adres ---------- */
const suzQ = () => { const q = new URLSearchParams(); if (ara.value.trim()) q.set("ara", ara.value.trim()); if (kat) q.set("kategori", kat); return q.size ? "?" + q : ""; };
const yolu = i => i < 0 ? LISTE + suzQ() : i === N ? LISTE + "?karsilastir=" + masa.join(",") : adres(SL[i]);
const tarihe = (t, i) => history[t + "State"]({ dl: 1, i, ic: history.state?.ic || t === "push" }, "", yolu(i));
async function git(i) { if (i === acik) return; const t = acik < 0 ? "push" : "replace"; await ac(i); if (acik === i) tarihe(t, i); }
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
  if (i >= 0) { ac(i, true).then(() => tarihe("replace", i)); return; }
  if (sakin.matches || ara.value || kat) return; // açılışta çekmeceler sırayla kıpırdar
  oynat(); const s = getComputedStyle($(".dl-gozler")).gridTemplateColumns.split(" ").length, u = parseFloat(getComputedStyle(LI[0]).height);
  LI.forEach((li, n) => $(".dl-cek", li).animate([{ transform: "translateZ(1.2px)" }, { transform: `translateZ(${u * .42}px)`, offset: .42 }, { transform: "translateZ(1.2px)" }], { duration: 900, delay: 250 + (n % s + Math.floor(n / s)) * 85, easing: "ease-in-out" }));
}
let rz; addEventListener("resize", () => { clearTimeout(rz); rz = setTimeout(() => { dose(); if (acik >= 0) { const h = durum = hedef(acik), li = LI[acik]; Object.assign(yer.style, { left: h.k.l + "px", top: h.k.t + "px", width: h.k.w + "px", height: h.k.h + "px" }); sahne.style.perspective = h.per + "px"; sahne.style.perspectiveOrigin = h.og; [dolap, $(".dl-cek", li)].forEach(e => e.getAnimations().forEach(a => a.cancel())); dolap.style.transform = h.son; if (h.d) $(".dl-cek", li).style.transform = `translateZ(${h.d}px)`; } }, 140); });
img.complete && img.naturalWidth ? basla() : img.addEventListener("load", basla, { once: true }); img.addEventListener("load", dose);
})();
