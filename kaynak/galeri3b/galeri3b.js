/* VİTRUDİO 3B sergi: arayüz. Sayfadaki fotoğraf listesini okur, sahneyi (sahne3b.js) yalnız görününce yükler.
   Kullanım: <section class="g3b" data-g3b><ol class="g3b-liste"><li data-kategori data-kunye data-tarih data-orta><a href="büyük"><img src="küçük" width height alt></a><h3>Ad</h3><p>Açıklama</p><a class="g3b-bag" href>…</a></li></ol></section>
   Listeye <li class="g3b-salon"><h2><span>01</span> Ad</h2><p>Açıklama</p></li> konursa ondan sonraki en çok altı eser ayrı bir salona asılır.
   data-g3b="muze": bütün sayfa gezinti olarak açılır. JS ya da WebGL yoksa liste düz galeri olarak kalır. */
const SURUM = "3";
const TABAN = new URL("./", import.meta.url).href;
const az = () => matchMedia("(prefers-reduced-motion: reduce)").matches, kaba = matchMedia("(pointer: coarse)");
const kis = (x, a, b) => Math.min(b, Math.max(a, x));
const el = (tur, sinif, yazi, oz) => { const e = document.createElement(tur); if (sinif) e.className = sinif; if (yazi != null) e.textContent = yazi; for (const k in oz || {}) e.setAttribute(k, oz[k]); return e; };
const dugme = (sinif, yazi, etiket) => { const b = el("button", sinif, yazi, { type: "button" }); if (etiket) { b.setAttribute("aria-label", etiket); b.title = etiket; } return b; };
const SVG = { sol: "M14.5 5 8 12l6.5 7", sag: "M9.5 5 16 12l-6.5 7", kapa: "M6 6l12 12M18 6 6 18", harita: "M4 6l5-2 6 2 5-2v14l-5 2-6-2-5 2zM9 4v14M15 6v14", tam: "M4 9V4h5M20 9V4h-5M4 15v5h5M20 15v5h-5" };
function simge(b, ad) { const s = document.createElementNS("http://www.w3.org/2000/svg", "svg"), p = document.createElementNS("http://www.w3.org/2000/svg", "path"); s.setAttribute("viewBox", "0 0 24 24"); s.setAttribute("aria-hidden", "true"); p.setAttribute("d", SVG[ad]); s.append(p); b.append(s); return b; }

function oku(kutu) {
  let s = -1; const salonlar = [];
  const eserler = [...kutu.querySelectorAll(".g3b-liste > li")].map((li) => {
    if (li.classList.contains("g3b-salon")) { const h = li.querySelector("h2"), n = h.querySelector("span"), no = n ? n.textContent.trim() : ""; s = salonlar.push({ no, ad: h.textContent.trim().slice(no.length).trim(), yazi: (li.querySelector("p") || {}).textContent || "" }) - 1; return null; }
    const im = li.querySelector("img"), a = im && im.closest("a"), h = li.querySelector("h3"), p = li.querySelector("p"), b = li.querySelector("a.g3b-bag"), m = (e) => e ? e.textContent.trim() : "";
    if (!im) return null; const w = +im.getAttribute("width") || 3, hh = +im.getAttribute("height") || 2;
    return { li, salon: s, kucuk: im.src, buyuk: a ? a.href : im.src, orta: li.dataset.orta ? new URL(li.dataset.orta, location.href).href : "", w, h: hh, alt: im.alt, baslik: m(h), aciklama: m(p), kategori: li.dataset.kategori || "", kunye: li.dataset.kunye || "", tarih: li.dataset.tarih || "", butun: "butun" in li.dataset, bag: b ? { href: b.href, yazi: m(b) } : null };
  }).filter(Boolean);
  return { eserler, salonlar };
}

export function galeriKur(kutu) {
  if (kutu._g3b) return kutu._g3b;
  const { eserler, salonlar } = oku(kutu), liste = kutu.querySelector(".g3b-liste"), muze = kutu.dataset.g3b === "muze"; if (!eserler.length) return null;
  const buyuk = buyukKur(eserler, { ac: () => { sahne && sahne.durdur(true); }, degis: (i) => { sahne && sahne.git(i, true); simdi = i; }, kapan: () => { if (sahne) sahne.durdur(false); if (kilitVardi) kilitle(); else kap.focus({ preventScroll: true }); } });
  eserler.forEach((e, i) => { const a = e.li.querySelector("a:not(.g3b-bag)"); a && a.addEventListener("click", (o) => { if (o.metaKey || o.ctrlKey || o.shiftKey || o.button) return; o.preventDefault(); kilitVardi = false; buyuk.goster(i, a); }); });
  let sahne = null, durum = "bekle", simdi = -1, tam = false, kilitVardi = false, ipucuGitti = false;
  kutu.classList.add("g3b-hazir"); if (muze) kutu.classList.add("g3b-muze");

  // ── Sahne kabı ──
  const kap = el("div", "g3b-sahne", null, { tabindex: "0", role: "application", "aria-label": `Üç boyutlu sergi, ${salonlar.length ? salonlar.length + 1 + " salon, " : ""}${eserler.length} eser. W A S D ya da ok tuşlarıyla yürüyün, Enter ile yakındaki eseri açın, N ve P ile sıradaki esere geçin.${salonlar.length ? " 1 ile " + salonlar.length + " arası tuşlar o salona götürür." : ""}` });
  const tuval = el("canvas", "g3b-tuval", null, { "aria-hidden": "true" });
  const perde = el("div", "g3b-perde"), pYazi = el("p", "g3b-perde-yazi", "Salon hazırlanıyor"), pBar = el("progress", "", null, { max: "100", value: "0", "aria-label": "Yükleniyor" }), pAc = dugme("g3b-dugme", "3B salonu aç"); perde.append(pYazi, pBar, pAc); pAc.hidden = true;
  const plaket = el("div", "g3b-plaket"), pK = el("p", "g3b-kat"), pB = el("h3"), pA = el("p", "g3b-acik"), pI = dugme("g3b-dugme g3b-kucuk", "İncele"); { const y = el("div"); y.append(pK, pB, pA); plaket.append(y, pI); }
  const canli = el("p", "g3b-gizli", "", { "aria-live": "polite" });
  const ipucu = el("p", "g3b-ipucu");
  const arac = el("div", "g3b-arac"), bOnce = simge(dugme("g3b-ok", "", "Önceki eser"), "sol"), bSonra = simge(dugme("g3b-ok", "", "Sonraki eser"), "sag"), bTam = simge(dugme("g3b-ok g3b-tamd", "", "Tam ekran gez"), "tam"), b2 = dugme("g3b-metin", "2B görünüm"); arac.append(b2, bTam, bOnce, bSonra);
  // ── Salon haritası ve salon adı ──
  const harita = el("div", "g3b-harita"), bHar = simge(dugme("g3b-ok g3b-hb", "", "Salonlar"), "harita"), oda = el("p", "g3b-oda"), hNo = el("span", "g3b-kat"), hAd = el("b"), hYz = el("small"); oda.append(hNo, hAd, hYz); harita.hidden = true; let odaZ = 0;
  if (salonlar.length) {
    arac.prepend(bHar); bHar.setAttribute("aria-expanded", "false"); const ac = (a) => { harita.hidden = !a; bHar.setAttribute("aria-expanded", String(a)); kap.classList.toggle("g3b-haritali", a); };
    const git = (i, b) => { const x = dugme("", "", null); x.append(el("span", "", i < 0 ? "" : salonlar[i].no), el("b", "", i < 0 ? "Ana salon" : salonlar[i].ad)); x.addEventListener("click", () => { ac(false); simdi = -1; ipucuSil(); sahne && sahne.salonaGit(i); kap.focus({ preventScroll: true }); }); x.dataset.oda = i; harita.append(x); return b; };
    git(-1); salonlar.forEach((_, i) => git(i)); bHar.addEventListener("click", () => { ac(harita.hidden); if (!harita.hidden) (harita.querySelector("[aria-current]") || harita.firstChild).focus({ preventScroll: true }); }); harita.addEventListener("keydown", (e) => { if (e.code === "Escape") { e.stopPropagation(); ac(false); bHar.focus({ preventScroll: true }); } });
  }
  function odaYaz(i) {
    harita.querySelectorAll("button").forEach((b) => { +b.dataset.oda === i ? b.setAttribute("aria-current", "true") : b.removeAttribute("aria-current"); }); if (ilkOda) { ilkOda = false; return; }
    hNo.textContent = i < 0 ? "" : salonlar[i].no; hAd.textContent = i < 0 ? "Ana salon" : salonlar[i].ad; hYz.textContent = i < 0 ? "" : salonlar[i].yazi; oda.classList.add("acik"); clearTimeout(odaZ); odaZ = setTimeout(() => oda.classList.remove("acik"), 4600); canli.textContent = hAd.textContent; ipucuSil();
  }
  let ilkOda = true;
  const nisan = el("i", "g3b-nisan"), cubuk = el("div", "g3b-cubuk", null, { "aria-hidden": "true" }), topuz = el("i"); cubuk.append(topuz);
  const cik = simge(dugme("g3b-ok g3b-cik", "", "Salondan çık"), "kapa");
  const giris = el("div", "g3b-giris"); giris.hidden = true;
  kap.append(tuval, nisan, oda, plaket, ipucu, harita, arac, cubuk, cik, giris, perde, canli); liste.before(kap); liste.hidden = true;
  const geri3 = dugme("g3b-dugme g3b-geri3", "3B salona dön"); geri3.hidden = true; liste.before(geri3);

  function giriseYaz(tur) {
    giris.replaceChildren(); const ic = el("div", "g3b-giris-ic"); const dok = kaba.matches;
    ic.append(el("p", "g3b-kat", tur === "duraklat" ? "Duraklatıldı" : kutu.dataset.ust || "3B sergi salonu"), el("h2", "", tur === "duraklat" ? "Kaldığınız yerden devam edin" : kutu.dataset.baslik || "Salona hoş geldiniz"));
    const dl = el("dl"), sat = dok ? [["Sol alttaki çubuk", "yürür"], ["Parmakla sürüklemek", "etrafa bakar"], ["Esere dokunmak", "büyük halini açar"]] : [["W A S D", "yürür"], ["Fare", "etrafa bakar"], ["Tık ya da E", "eseri açar"], ["R ve F", "bakış yüksekliği"], ["N ve P", "sıradaki eser"], ...(salonlar.length ? [[`1 – ${salonlar.length}`, "salona gider"]] : []), ["Esc", "duraklatır"]];
    sat.forEach(([a, b]) => { dl.append(el("dt", "", a), el("dd", "", b)); });
    const s = el("div", "g3b-giris-d"), g = dugme("g3b-dugme", tur === "duraklat" ? "Devam et" : "Salona gir"), l = dugme("g3b-metin", "Fotoğrafları listede gör"); s.append(g, l); ic.append(dl, s);
    g.addEventListener("click", () => { giris.hidden = true; kap.classList.add("g3b-icerde"); if (muze && !tam) tamAc(true); sahne && sahne.durdur(false); if (!dok) kilitle(); kap.focus({ preventScroll: true }); if (tur !== "duraklat" && simdi < 0) ipucuYaz(dok ? "Çubukla yürüyün, parmağınızla etrafa bakın" : "W A S D ile yürüyün"); }); l.addEventListener("click", () => gorunum2(true));
    giris.append(ic); giris.hidden = false; kap.classList.remove("g3b-icerde"); sahne && sahne.durdur(true); g.focus({ preventScroll: true });
  }
  function ipucuYaz(t) { ipucu.textContent = t; ipucu.classList.add("acik"); ipucuGitti = false; } function ipucuSil() { if (!ipucuGitti) { ipucuGitti = true; ipucu.classList.remove("acik"); } }
  function plaketYaz(i) {
    if (i < 0) { plaket.classList.remove("acik"); return; } const e = eserler[i]; simdi = i; pK.textContent = [e.kategori, e.tarih].filter(Boolean).join(" · "); pB.textContent = e.baslik; pA.textContent = e.aciklama; plaket.classList.add("acik"); oda.classList.remove("acik"); canli.textContent = `${i + 1} / ${eserler.length}: ${e.baslik}`; if (tam) ipucuSil();
  }
  pI.addEventListener("click", () => esAc(simdi));
  function esAc(i) { if (i < 0) return; if (document.pointerLockElement === kap) { kilitVardi = true; dialogIcin = true; document.exitPointerLock(); } else kilitVardi = false; if (sahne) sahne.git(i, true); buyuk.goster(i, kap); }
  const sira = (d) => { if (!sahne) return; const ilk = eserler.findIndex((e) => e.salon === sahne.oda); simdi = (simdi < 0 ? (d > 0 ? Math.max(0, ilk) : (Math.max(0, ilk) + eserler.length - 1) % eserler.length) : simdi + d + eserler.length) % eserler.length; sahne.git(simdi); ipucuSil(); };
  bOnce.addEventListener("click", () => sira(-1)); bSonra.addEventListener("click", () => sira(1));
  bTam.addEventListener("click", () => { if (tam) tamKapat(); else { tamAc(); giriseYaz("gir"); } }); cik.addEventListener("click", () => { if (muze) { tamKapat(); giriseYaz("gir"); } else tamKapat(); });
  function gorunum2(a) { if (tam) tamKapat(); giris.hidden = true; kap.hidden = a; liste.hidden = !a; geri3.hidden = !a; if (sahne) sahne.durdur(a); kutu.classList.toggle("g3b-ikib", a); (a ? geri3 : kap).focus({ preventScroll: true }); if (!a && muze) giriseYaz("gir"); if (!a && !sahne && durum !== "yukleniyor") basla(); }
  b2.addEventListener("click", () => gorunum2(true)); geri3.addEventListener("click", () => gorunum2(false));

  // ── Tam ekran gezinti ──
  let disari = [];
  function tamAc() {
    if (tam) return; tam = true; kap.classList.add("g3b-tam"); document.documentElement.classList.add("g3b-kilit"); bTam.title = "Küçült"; bTam.setAttribute("aria-label", "Küçült");
    let e = kap; disari = []; while (e && e !== document.body) { for (const k of e.parentElement.children) if (k !== e && !k.inert && k.tagName !== "DIALOG" && k.tagName !== "SCRIPT") { k.inert = true; disari.push(k); } e = e.parentElement; }
    kap.focus({ preventScroll: true }); boy();
  }
  function tamKapat() { if (!tam) return; tam = false; if (document.pointerLockElement === kap) { dialogIcin = true; document.exitPointerLock(); } kap.classList.remove("g3b-tam", "g3b-icerde"); document.documentElement.classList.remove("g3b-kilit"); disari.forEach((k) => k.inert = false); disari = []; giris.hidden = true; bTam.title = "Tam ekran gez"; bTam.setAttribute("aria-label", "Tam ekran gez"); sahne && (sahne.durdur(false), sahne.istek(0, 0)); boy(); bTam.focus({ preventScroll: true }); }

  // ── Fare kilidi ──
  let dialogIcin = false; const kilitli = () => document.pointerLockElement === kap;
  function kilitle() { if (kaba.matches || !tam || !kap.requestPointerLock) return; try { const s = kap.requestPointerLock(); s && s.catch && s.catch(() => {}); } catch (_) {} }
  document.addEventListener("pointerlockchange", () => { kap.classList.toggle("g3b-kilitli", kilitli()); if (!kilitli() && tam && !dialogIcin && !buyuk.acik()) { tuslar.clear(); hareket(); giriseYaz("duraklat"); } dialogIcin = false; });

  // ── Fare ve dokunma: sürükle bak, dokun aç ya da yürü ──
  let par = null; const HIZ = () => 2.1 / Math.max(320, kap.clientHeight) * (kaba.matches ? 1.25 : 1);
  kap.addEventListener("pointerdown", (e) => { if (e.target !== tuval && e.target !== kap || !sahne) return; if (!harita.hidden) bHar.click(); if (kilitli()) return; if (par) return; par = { id: e.pointerId, x: e.clientX, y: e.clientY, x0: e.clientX, y0: e.clientY, t: performance.now(), sur: false }; if (e.pointerType === "mouse") kap.setPointerCapture(e.pointerId); });
  kap.addEventListener("pointermove", (e) => {
    if (kilitli()) { sahne.bak(-kis(e.movementX, -140, 140) * .0021, -kis(e.movementY, -140, 140) * .0021); return; } if (!par || e.pointerId !== par.id) return;
    const dx = e.clientX - par.x, dy = e.clientY - par.y; if (!par.sur && Math.hypot(e.clientX - par.x0, e.clientY - par.y0) < 6) return; if (!par.sur) { par.sur = true; kap.classList.add("g3b-tutuyor"); ipucuSil(); } par.x = e.clientX; par.y = e.clientY; sahne.bak(dx * HIZ(), tam || e.pointerType === "mouse" ? dy * HIZ() * .8 : 0);
  });
  const birak = (e) => { if (!par || e.pointerId !== par.id) return; const p = par; par = null; kap.classList.remove("g3b-tutuyor"); if (e.type === "pointercancel" || p.sur || performance.now() - p.t > 600) return; dokun(e.clientX, e.clientY); };
  kap.addEventListener("pointerup", birak); kap.addEventListener("pointercancel", birak);
  function dokun(x, y) { const r = tuval.getBoundingClientRect(), a = (x - r.left) / r.width * 2 - 1, b = 1 - (y - r.top) / r.height * 2, h = sahne.hangisi(a, b); ipucuSil(); if (h) { esAc(h.i); return; } const z = sahne.zemin(a, b); if (z) sahne.yuru(z); }
  kap.addEventListener("click", (e) => { if (!kilitli()) return; e.preventDefault(); const h = sahne.hangisi(0, 0); if (h && h.d < 9) esAc(h.i); else if (sahne.yakin >= 0) esAc(sahne.yakin); });

  // ── Klavye ──
  const tuslar = new Set(), YON = { KeyW: [0, 1], ArrowUp: [0, 1], KeyS: [0, -1], ArrowDown: [0, -1], KeyA: [-1, 0], KeyD: [1, 0] }; let don = 0, cx = 0, cy = 0;
  function hareket() { let x = cx, y = cy; tuslar.forEach((k) => { const v = YON[k]; if (v) { x += v[0]; y += v[1]; } }); const l = Math.hypot(x, y); if (l > 1) { x /= l; y /= l; } if (tuslar.has("ShiftLeft") || tuslar.has("ShiftRight")) { x *= 1.6; y *= 1.6; } sahne && sahne.istek(x, y); }
  function donus() { const d = (tuslar.has("ArrowLeft") ? 1 : 0) - (tuslar.has("ArrowRight") ? 1 : 0); if (!d || !sahne) { don = 0; return; } sahne.bak(d * .034, 0); don = requestAnimationFrame(donus); }
  kap.addEventListener("keydown", (e) => {
    if (e.target !== kap || !sahne || !giris.hidden || e.metaKey || e.ctrlKey || e.altKey) return; const k = e.code;
    if (YON[k] || k.startsWith("Shift")) { tuslar.add(k); hareket(); if (YON[k]) { e.preventDefault(); ipucuSil(); } }
    else if (k === "ArrowLeft" || k === "ArrowRight") { e.preventDefault(); tuslar.add(k); if (!don) donus(); }
    else if (k === "KeyN" || k === "KeyP") sira(k === "KeyN" ? 1 : -1); else if (/^Digit\d$/.test(k) && +k[5] <= salonlar.length) { simdi = -1; ipucuSil(); sahne.salonaGit(+k[5] - 1); } else if (k === "KeyR" || k === "PageUp") { e.preventDefault(); sahne.yukselt(.12); } else if (k === "KeyF" || k === "PageDown") { e.preventDefault(); sahne.yukselt(-.12); }
    else if (k === "Enter" || k === "KeyE" || k === "Space") { e.preventDefault(); const i = sahne.yakin >= 0 ? sahne.yakin : -1; if (i >= 0) esAc(i); }
    else if (k === "Escape" && tam) { e.preventDefault(); if (muze) giriseYaz("duraklat"); else tamKapat(); }
  });
  kap.addEventListener("keyup", (e) => { tuslar.delete(e.code); hareket(); }); const birakTus = () => { tuslar.clear(); hareket(); }; kap.addEventListener("blur", birakTus); addEventListener("blur", birakTus);
  giris.addEventListener("keydown", (e) => { if (e.code === "Escape" && !muze) { e.stopPropagation(); tamKapat(); } });

  // ── Dokunmatik çubuk ──
  let cp = null; cubuk.addEventListener("pointerdown", (e) => { e.stopPropagation(); cp = e.pointerId; cubuk.setPointerCapture(cp); cubukla(e); ipucuSil(); }); cubuk.addEventListener("pointermove", (e) => { if (e.pointerId === cp) cubukla(e); });
  const cubukBirak = (e) => { if (e.pointerId !== cp) return; cp = null; cx = cy = 0; topuz.style.transform = ""; hareket(); }; cubuk.addEventListener("pointerup", cubukBirak); cubuk.addEventListener("pointercancel", cubukBirak);
  function cubukla(e) { const r = cubuk.getBoundingClientRect(), m = r.width * .34; let x = e.clientX - r.left - r.width / 2, y = e.clientY - r.top - r.height / 2; const l = Math.hypot(x, y); if (l > m) { x *= m / l; y *= m / l; } topuz.style.transform = `translate(${x}px,${y}px)`; const g = Math.min(1, l / m), u = g < .16 ? 0 : (g - .16) / .84; cx = l ? x / Math.min(l, m) * u : 0; cy = l ? -y / Math.min(l, m) * u : 0; hareket(); }

  // ── Yükleme ──
  const boy = () => { if (sahne) { const r = kap.getBoundingClientRect(); sahne.boyutla(Math.max(1, r.width), Math.max(1, r.height)); } };
  function olmadi(h) { if (h) console.info("3B salon açılamadı, düz galeri gösteriliyor:", h.message || h); durum = "yok"; if (h && new URLSearchParams(location.search).has("tani")) kutu.prepend(el("p", "g3b-tani", "Tanı: " + (h.message || h))); if (tam) tamKapat(); if (sahne) { try { sahne.kapat(); } catch (_) {} sahne = null; } kap.remove(); geri3.remove(); liste.hidden = false; kutu.classList.add("g3b-duz"); kutu.classList.remove("g3b-muze"); }
  async function basla() {
    if (durum !== "bekle") return; durum = "yukleniyor"; pAc.hidden = true; pBar.hidden = false; perde.classList.remove("bitti");
    try {
      if (!window.WebGL2RenderingContext) throw new Error("webgl2 yok");
      const { sahneKur } = await import(/* @vite-ignore */ `${TABAN}sahne3b.js?v=${SURUM}`), r = kap.getBoundingClientRect(), q = new URLSearchParams(location.search).get("kalite");
      sahne = await sahneKur({ tuval, eserler, salonlar, taban: TABAN, az: az(), mobil: kaba.matches || Math.min(screen.width, screen.height) < 700, w: r.width, h: r.height, kademe: q ? kis(+q || 0, 0, 4) : null, kapi: 1, altPay: () => kap.clientWidth < 700 ? .07 : .055, olay: { yukleme: (x) => { pBar.value = Math.round(x * 100); }, yakin: plaketYaz, salon: odaYaz } });
      durum = "acik"; boy(); perde.classList.add("bitti"); setTimeout(() => { perde.hidden = true; }, 700); kutu.g3bSahne = sahne;
      if (muze) giriseYaz("gir"); else ipucuYaz(kaba.matches ? "Sürükleyerek bakın, esere dokunun" : "Sürükleyerek bakın, esere tıklayın");
      kutu.dispatchEvent(new CustomEvent("g3b:hazir", { bubbles: true }));
    } catch (h) { olmadi(h); }
  }
  tuval.addEventListener("webglcontextlost", (e) => { e.preventDefault(); if (durum === "acik") olmadi(new Error("ekran kartı bağlantısı koptu")); });
  const boyGoz = new ResizeObserver(() => boy()); boyGoz.observe(kap);
  const goz = new IntersectionObserver((k) => { const g = k[k.length - 1].isIntersecting; if (sahne) sahne.gorun(g && !document.hidden); if (g && durum === "bekle") { if (navigator.connection && navigator.connection.saveData) { pAc.hidden = false; pBar.hidden = true; pYazi.textContent = "3B salon"; } else basla(); } }, { rootMargin: "200px" }); goz.observe(kap);
  pAc.addEventListener("click", basla); document.addEventListener("visibilitychange", () => sahne && sahne.gorun(!document.hidden));
  return (kutu._g3b = { ac: basla, git: (i) => sahne && sahne.git(i), kapat() { goz.disconnect(); boyGoz.disconnect(); olmadi(); } });
}

/* Büyük görsel ve açıklama: tarayıcının kendi <dialog> öğesi, odak ve Esc davranışı hazır gelir. */
function buyukKur(eserler, olay) {
  const d = el("dialog", "g3b-buyuk", null, { "aria-labelledby": "g3b-buyuk-ad" }), sh = el("div", "g3b-bg"), im = el("img", "", null, { decoding: "async" }), y = el("div", "g3b-bm"), k = el("p", "g3b-kat"), h = el("h2", "", "", { id: "g3b-buyuk-ad" }), a = el("p", "g3b-ba"), bag = el("a", "g3b-dugme"), ku = el("p", "g3b-kunye"), say = el("p", "g3b-say"), c = simge(dugme("g3b-ok g3b-bk", "", "Kapat"), "kapa"), o = simge(dugme("g3b-ok", "", "Önceki eser"), "sol"), s = simge(dugme("g3b-ok", "", "Sonraki eser"), "sag"), alt = el("div", "g3b-bs");
  alt.append(o, say, s); y.append(k, h, a, bag, ku, alt); sh.append(im); d.append(sh, y, c); document.body.append(d); let i = 0, donus = null;
  function yaz(n) {
    i = (n + eserler.length) % eserler.length; const e = eserler[i]; im.classList.remove("net"); im.src = e.kucuk; im.alt = e.alt || e.baslik; im.width = e.w; im.height = e.h; const b = new Image(); b.onload = () => { if (eserler[i] === e) { im.src = e.buyuk; im.classList.add("net"); } }; b.src = e.buyuk;
    k.textContent = [e.kategori, e.tarih].filter(Boolean).join(" · "); k.hidden = !k.textContent; h.textContent = e.baslik; a.textContent = e.aciklama; ku.textContent = e.kunye; ku.hidden = !e.kunye; bag.hidden = !e.bag; if (e.bag) { bag.href = e.bag.href; bag.textContent = e.bag.yazi || "Ayrıntılar"; } say.textContent = `${i + 1} / ${eserler.length}`; y.scrollTop = 0;
  }
  const git = (n) => { yaz(i + n); olay.degis(i); }; o.addEventListener("click", () => git(-1)); s.addEventListener("click", () => git(1)); c.addEventListener("click", () => d.close());
  d.addEventListener("click", (e) => { if (e.target === d) d.close(); }); d.addEventListener("keydown", (e) => { if (e.key === "ArrowLeft") git(-1); else if (e.key === "ArrowRight") git(1); });
  d.addEventListener("close", () => { document.documentElement.classList.remove("g3b-dkilit"); if (donus && donus.isConnected && !donus.closest("[hidden]") && !donus.classList.contains("g3b-sahne")) donus.focus({ preventScroll: true }); olay.kapan(); });
  let bx = null; sh.addEventListener("pointerdown", (e) => { bx = [e.clientX, e.clientY]; }); sh.addEventListener("pointerup", (e) => { if (!bx) return; const x = e.clientX - bx[0], yy = e.clientY - bx[1]; bx = null; if (Math.abs(x) > 48 && Math.abs(x) > Math.abs(yy) * 1.4) git(x < 0 ? 1 : -1); });
  return { goster(n, kaynak) { donus = kaynak; yaz(n); olay.ac(); document.documentElement.classList.add("g3b-dkilit"); if (!d.open) d.showModal(); c.focus({ preventScroll: true }); }, acik: () => d.open };
}
const kurHepsi = () => document.querySelectorAll("[data-g3b]").forEach((k) => galeriKur(k));
if (document.readyState === "loading") addEventListener("DOMContentLoaded", kurHepsi); else kurHepsi();
