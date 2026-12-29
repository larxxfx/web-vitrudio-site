import os
from bas import sayfa,yaziyukle
K='/home/claude/web-vitrudio-site/ornek/katalog/'
def yz(s,css,js):
    os.makedirs(K+s,exist_ok=True); open(K+f'{s}/{s}.css','w').write(css.strip()+'\n'); open(K+f'{s}/{s}.js','w').write(js.strip()+'\n')
def ff(ad,dosya,w='400'): return ''.join(f'@font-face{{font-family:{ad};font-weight:{w};font-display:swap;src:url(../yazi/{dosya}{e}.woff2) format("woff2"){u}}}\n' for e,u in(('',''),('-tr',';unicode-range:U+011E-011F,U+0130-0131,U+015E-015F,U+20BA')))
# ================================================================ TEK DAL
G=[('pzt','Pazartesi','Güneş papatyası','Hafta sarıyla başlasın diye.',45,'pazartesi'),('sal','Salı','Cezayir menekşesi','Adı menekşe, kendisi değil. Alınmaz.',60,'salı'),('car','Çarşamba','Şakayık','Yılda altı hafta var. Bu hafta onlardan biri.',140,'çarşamba'),('per','Perşembe','Papatya','Seviyor çıkana kadar yenisini veririz.',30,'perşembe'),('cum','Cuma','Kiraz dalı','Vazoda üç gün sonra açar, pazara yetişir.',95,'cuma'),('cmt','Cumartesi','Krizantem','Misafirlik çiçeği. İki hafta dayanır.',50,'cumartesi'),('paz','Pazar','Beyaz gül','Söylenecek söz kalmadığında.',85,'pazar')]
yz('tekdal',ff('Gloock','gloock')+ff('Instrument','instrument','400 700')+'''
:root{--mur:#14231a;--ic:clamp(18px,3.4vw,56px)}
*{box-sizing:border-box;min-width:0}html{scroll-behavior:smooth;background:#fff}
body{margin:0;color:var(--mur);font:400 1.1rem/1.45 Instrument,system-ui,sans-serif}
h1,h2,h3,p,ul{margin:0;padding:0}ul{list-style:none}button{font:inherit;color:inherit;cursor:pointer;border:0;background:none;padding:0}
:focus-visible{outline:3px solid #0c7a43;outline-offset:3px}
.ust{height:66px;padding:0 var(--ic);display:flex;align-items:center;justify-content:space-between;gap:20px}
.ust h1{font:400 2rem/1 Gloock,serif}.ust a{color:inherit;font-weight:600;min-height:44px;display:grid;place-items:center;text-underline-offset:.3em}
.hafta{display:flex;height:calc(100svh - 66px - 47px);min-height:480px;overflow:hidden}
.v-icte .hafta{height:calc(100vh - 66px)}
.gun{flex:1 1 0;position:relative;overflow:hidden;text-align:left;color:#fff;transition:flex-grow .8s cubic-bezier(.3,.7,.1,1);display:block;height:100%}
.gun[aria-pressed=true]{flex-grow:8.5}
.gun img{position:absolute;left:50%;top:0;height:100%;width:max(100%,76vw);max-width:none;transform:translateX(-50%);object-fit:cover}
.gun::after{content:"";position:absolute;inset:auto 0 0;height:72%;background:linear-gradient(transparent,rgba(8,16,10,.5) 45%,rgba(8,16,10,.82))}
.gun b{position:absolute;z-index:1;left:50%;bottom:26px;font:400 clamp(1.5rem,2.3vw,2.3rem)/1 Gloock,serif;writing-mode:vertical-rl;transform:translateX(-50%) rotate(180deg);transition:opacity .3s}
.gun[aria-pressed=true] b{opacity:0}
.gun span{position:absolute;z-index:1;left:clamp(20px,3vw,48px);bottom:clamp(22px,3vw,44px);width:min(52vw,900px);opacity:0;transition:opacity .25s}
.gun[aria-pressed=true] span{opacity:1;transition:opacity .5s .35s}
.gun i{display:block;font-style:normal;font-size:1.15rem}
.gun em{display:block;font:400 clamp(3rem,6.9vw,7.8rem)/.92 Gloock,serif;letter-spacing:-.02em;margin:4px 0 12px}
.dal{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:4vw;padding:clamp(60px,9vw,150px) var(--ic);align-items:center}
.dal h2{font:400 clamp(2.6rem,5.6vw,6rem)/.95 Gloock,serif;letter-spacing:-.02em}
.sayi{display:flex;align-items:center;gap:22px;margin:30px 0 18px}
.sayi button{width:64px;height:64px;border:2px solid var(--mur);font-size:2rem;line-height:1}
@media(hover:hover){.sayi button:hover{background:var(--mur);color:#fff}}
.sayi output{font:400 clamp(6rem,13vw,13rem)/.8 Gloock,serif;min-width:1.2em;text-align:center;font-variant-numeric:lining-nums}
.dal strong{font-size:1.5rem}.dal p{max-width:30em}
.ver{margin-top:24px;background:#0c7a43;color:#fff;font-weight:600;min-height:58px;padding:0 30px}@media(hover:hover){.ver:hover{background:var(--mur)}}
.demet{height:clamp(300px,42vw,600px);width:min(100%,660px);justify-self:end;display:flex;align-items:flex-end;gap:5px;overflow:hidden}
.demet i{flex:0 1 0;min-width:0;background-size:auto 150%;transition:flex-grow .55s cubic-bezier(.3,.7,.1,1),height .55s cubic-bezier(.3,.7,.1,1)}
.bak{background:#0c7a43;color:#fff;padding:clamp(60px,8vw,130px) var(--ic)}
.bak h2{font:400 clamp(2.4rem,5vw,5.4rem)/1 Gloock,serif;margin-bottom:34px}
.bak ul{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:26px 4vw}.bak li{border-top:2px solid;padding-top:14px}.bak h3{font:400 1.8rem/1.1 Gloock,serif;margin-bottom:6px}
footer{padding:46px var(--ic) 110px;display:flex;flex-wrap:wrap;gap:12px 60px;justify-content:space-between}
@media(max-width:800px){
 .hafta{flex-direction:column}.gun{width:100%;height:auto}.gun img{width:100%;height:max(100%,64vh);top:50%;transform:translate(-50%,-50%)}
 .gun b{writing-mode:horizontal-tb;transform:translateY(-50%);left:18px;bottom:auto;top:50%;font-size:1.4rem}
 .gun::after{inset:0;height:auto;background:linear-gradient(90deg,rgba(8,16,10,.5),transparent 60%)}.gun[aria-pressed=true]::after{background:linear-gradient(transparent 22%,rgba(8,16,10,.62) 62%,rgba(8,16,10,.84))}
 .gun span{left:18px;width:calc(100vw - 36px);bottom:18px}.gun em{font-size:clamp(3rem,15vw,4.6rem)}
 .dal{grid-template-columns:minmax(0,1fr)}.demet{justify-self:center;grid-row:1}.bak ul{grid-template-columns:minmax(0,1fr)}
}
@media(prefers-reduced-motion:reduce){*{transition:none!important}html{scroll-behavior:auto}}
''','''
// Tek Dal: haftanın günleri birer şerit, seçilen gün açılır. Dal sayısı değiştikçe demet dizilir.
(function () {
  var gunler = [].slice.call(document.querySelectorAll(".gun")), n = 7, sec, demet = document.querySelector(".demet"), cik = document.querySelector("output"), tut = document.querySelector("[data-tutar]"), ver = document.querySelector(".ver"), hangi = document.querySelector("[data-hangi]");
  function ac(g) { sec = g; gunler.forEach(function (x) { x.setAttribute("aria-pressed", x === g); }); ciz(); }
  function ciz() {
    var d = sec.dataset; while (demet.children.length < n) { demet.appendChild(document.createElement("i")); }
    [].forEach.call(demet.children, function (i, k) {
      // her dal bir şerit: ortadakiler uzun, kenardakiler kısa
      var u = n > 1 ? k / (n - 1) * 2 - 1 : 0; i.hidden = k >= n; i.style.backgroundImage = "url(img/" + d.gun + "-k.webp)";
      i.style.flexGrow = 1; i.style.height = 100 - u * u * 26 - ((k * 5) % 3) * 7 + "%"; i.style.backgroundPosition = 50 + u * 9 + "% " + (44 + ((k * 7) % 5) * 3) + "%";
    });
    cik.textContent = n; hangi.textContent = d.ad.toLocaleLowerCase("tr"); tut.textContent = (n * d.fiyat).toLocaleString("tr-TR") + " TL";
    ver.setAttribute("data-mesaj", "Merhaba, " + d.gunad + " günü için " + n + " dal " + d.ad.toLocaleLowerCase("tr") + " istiyorum. Tutarı " + tut.textContent + " görünüyor, sabah alabilir miyim?");
  }
  gunler.forEach(function (g) { g.addEventListener("click", function () { ac(g); }); if (matchMedia("(hover:hover) and (min-width:801px)").matches) g.addEventListener("mouseenter", function () { ac(g); }); });
  document.querySelectorAll("[data-ekle]").forEach(function (b) { b.addEventListener("click", function () { n = Math.min(21, Math.max(1, n + +b.getAttribute("data-ekle"))); ciz(); }); });
  ac(gunler[(new Date().getDay() + 6) % 7]);
})();
''')
sayfa('tekdal','Tek Dal','Tek Dal','Çiçekçi için örnek tasarım: haftanın her günü tek bir çiçek, seçilen gün ekranı doldurur.','#ffffff','''
<a class="gizli" href="#dal">İçeriğe geç</a>
<header class="ust"><h1>Tek Dal</h1><a href="#dal">Dal seçin</a></header>
<main>
<div class="hafta" role="group" aria-label="Haftanın çiçekleri">'''+''.join(f'<button type="button" class="gun" aria-pressed="false" data-gun="{a}" data-ad="{c}" data-fiyat="{f}" data-gunad="{g}"><img src="img/{a}.webp" srcset="img/{a}-k.webp 820w, img/{a}.webp 1600w" sizes="(max-width:800px) 100vw, 76vw" alt=""><b>{b}</b><span><i>{b} günü yalnız bu var</i><em>{c}</em><i>{d} Dalı {f} TL.</i></span></button>' for a,b,c,d,f,g in G)+'''</div>
<section class="dal" id="dal"><div><h2>Kaç dal olsun?</h2><div class="sayi"><button type="button" data-ekle="-2" aria-label="İki dal azalt">−</button><output aria-live="polite">7</output><button type="button" data-ekle="2" aria-label="İki dal ekle">+</button></div><p>Çift sayı vermiyoruz, büyükannemiz uğursuz derdi. Kâğıt, ip ve el yazısı not bizden.</p><p style-yok><strong data-tutar></strong>, <span data-hangi></span></p><button type="button" class="ver">Sabaha ayırt</button></div><div class="demet" aria-hidden="true"></div></section>
<section class="bak"><h2>Eve gidince</h2><ul><li><h3>Sapını eğik kesin</h3><p>Akan suyun altında, iki parmak. Makas değil bıçak.</p></li><li><h3>Suyu her gün değiştirin</h3><p>Vazoya şeker, aspirin atmayın. Temiz su yeter.</p></li><li><h3>Meyveden uzak tutun</h3><p>Elma ve muz çiçeği bir günde yaşlandırır.</p></li></ul></section>
</main>
<footer><p>Bomonti, Birahane Sokak 9<br>Her gün 07.30, çiçek bitince kapanır</p><p>Tek dal da alınır, utanılmaz.</p></footer>
'''.replace(' style-yok',''),on=yaziyukle('gloock'))
# ================================================================ VİRGÜL
yz('virgul',ff('Familjen','familjen','400 700')+'''
:root{--kagit:#e3ecd9;--cizgi:#b9cbb0;--mur:#17251c;--kirmizi:#e0301e;--ic:clamp(18px,3.6vw,60px)}
*{box-sizing:border-box;min-width:0}html{background:var(--kagit);scroll-behavior:smooth}
body{margin:0;color:var(--mur);font:400 1.12rem/1.45 Familjen,system-ui,sans-serif;background:repeating-linear-gradient(var(--kagit) 0 47px,var(--cizgi) 47px 48px);overflow-x:hidden}
h1,h2,h3,p,ul{margin:0;padding:0}ul{list-style:none}button{font:inherit;color:inherit;cursor:pointer}
:focus-visible{outline:3px solid var(--kirmizi);outline-offset:4px}
.ust{display:flex;justify-content:space-between;gap:20px;padding:22px var(--ic) 0;font-weight:600}
.ust b{font-size:1.5rem;letter-spacing:-.02em}.ust b::after{content:",";color:var(--kirmizi)}
.kahraman{min-height:calc(100svh - 60px);display:grid;grid-template-rows:auto 1fr auto;padding:0 var(--ic) clamp(76px,9vh,110px)}
.v-icte .kahraman{padding-bottom:34px}
h1{font-size:clamp(2.2rem,5vw,5.2rem);font-weight:700;letter-spacing:-.035em;line-height:1;margin-top:clamp(18px,4vh,54px);max-width:14em}
.hesap{align-self:center;position:relative;display:flex;justify-content:center;font-size:clamp(4.2rem,19.5vw,21rem);line-height:.86;font-weight:700;letter-spacing:0;touch-action:pan-y;user-select:none;-webkit-user-select:none;margin-inline:-.04em}
.hesap span{display:block;width:.605em;text-align:center;font-variant-numeric:tabular-nums lining-nums;transition:opacity .25s;position:relative}
.hesap span.kurus{opacity:.42}.hesap span.yok{opacity:0}
.hesap span.nokta::after{content:"";position:absolute;right:-.045em;bottom:.07em;width:.075em;height:.075em;background:currentColor;border-radius:50%}
.virgul{position:absolute;left:0;bottom:-.17em;width:.5em;height:.72em;margin-left:-.25em;border:0;background:none;padding:0;cursor:grab;touch-action:pan-y;transition:transform .28s cubic-bezier(.2,1.5,.4,1)}
.virgul.tutuk{cursor:grabbing;transition:none}
.virgul svg{position:absolute;left:50%;bottom:0;width:.27em;margin-left:-.135em;overflow:visible;display:block}
.soz{display:grid;grid-template-columns:auto minmax(0,1fr);gap:6px 40px;align-items:baseline;border-top:3px solid var(--mur);padding-top:16px;background:var(--kagit)}
.soz strong{font-size:clamp(1.6rem,3vw,3rem);letter-spacing:-.02em;white-space:nowrap;font-variant-numeric:tabular-nums}.soz p{font-size:clamp(1.1rem,1.7vw,1.6rem);line-height:1.3}
.fisler{padding:clamp(50px,8vw,120px) var(--ic);background:var(--mur);color:var(--kagit)}
.fisler h2,.isler h2{font-size:clamp(2.2rem,5vw,5.2rem);line-height:1;letter-spacing:-.035em}
.fisler>div{display:flex;flex-wrap:wrap;gap:20px 40px;align-items:end;justify-content:space-between}
.fisler button,.ver{border:0;background:var(--kirmizi);color:#fff;font-weight:700;min-height:60px;padding:0 30px}@media(hover:hover){.fisler button:hover,.ver:hover{background:#fff;color:var(--mur)}}
.masa{position:relative;height:clamp(560px,48vw,720px);margin-top:36px}
.masa li{position:absolute;left:0;top:0;width:190px;padding:14px 14px 20px;background:#fbfaf4;color:#23231f;font-size:.98rem;line-height:1.3;transition:transform .9s cubic-bezier(.3,.8,.2,1);clip-path:polygon(0 0,100% 0,100% calc(100% - 7px),92% 100%,84% calc(100% - 7px),76% 100%,68% calc(100% - 7px),60% 100%,52% calc(100% - 7px),44% 100%,36% calc(100% - 7px),28% 100%,20% calc(100% - 7px),12% 100%,4% calc(100% - 7px),0 100%)}
.masa li b{display:block;font-size:1.05rem}.masa li em{font-style:normal;display:flex;justify-content:space-between;border-top:1px dashed #9a988c;margin-top:9px;padding-top:7px;font-weight:700}
.masa p{position:absolute;left:0;top:0;font-weight:700;font-size:1.15rem;opacity:0;transition:opacity .4s;white-space:nowrap}.masa.duz p{opacity:1;transition-delay:.7s}
.isler{padding:clamp(60px,8vw,130px) var(--ic);background:var(--kagit)}
.isler ul{margin:34px 0}.isler li{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.4fr) 9em;gap:6px 30px;align-items:baseline;border-top:2px solid var(--mur);padding:18px 0}.isler li b{font-size:1.5rem;letter-spacing:-.02em}.isler li em{font-style:normal;font-weight:700;white-space:nowrap;text-align:right}
footer{padding:0 var(--ic) 110px;background:var(--kagit)}
@media(max-width:900px){.masa{height:1060px}}
@media(max-width:760px){
 .hesap{font-size:min(23.4vw,19svh)}h1{font-size:clamp(2.9rem,14.4vw,5rem)}.soz{grid-template-columns:minmax(0,1fr)}
 .masa li{width:152px;font-size:.9rem;padding:11px 11px 17px}
 .isler li{grid-template-columns:minmax(0,1fr) auto}.isler li span{grid-column:1/-1;grid-row:2}
}
@media(prefers-reduced-motion:reduce){*{transition:none!important}html{scroll-behavior:auto}}
''','''
// Virgül: kırmızı virgül rakamların arasında gezer, tutar ve anlamı değişir. Altta dağınık fişler sıraya dizilir.
(function () {
  var R = "1250000".split(""), dar = matchMedia("(max-width:760px)");
  var SOZ = { 1: ["1,25 TL", "Yerde görseniz eğilmezsiniz."], 2: ["12,50 TL", "Çayın yanındaki şeker."], 3: ["125,00 TL", "Bir kahve, biraz da bahşiş."], 4: ["1.250,00 TL", "İki kişilik bir akşam yemeği."], 5: ["12.500,00 TL", "Dükkânın bu ayki elektriği."] };
  var h = document.querySelector(".hesap"), v = document.querySelector(".virgul"), tut = document.querySelector("[data-tutar]"), soz = document.querySelector("[data-soz]"), yer = 4, son = 0, H = [];
  function kur() {
    H.forEach(function (s) { s.remove(); }); H = R.slice(0, dar.matches ? 6 : 7).map(function (c) { var s = document.createElement("span"); s.textContent = c; s.setAttribute("aria-hidden", "true"); h.insertBefore(s, v); return s; });
    son = H.length - 2; v.setAttribute("aria-valuemax", son); koy(Math.min(yer, son));
  }
  function xi(k) { return H[k].offsetLeft + 0; }
  function koy(k) {
    yer = k; v.style.transform = "translateX(" + xi(k) + "px)"; var tam = k;
    H.forEach(function (s, i) { s.classList.toggle("kurus", i >= k); s.classList.toggle("yok", i > k + 1); s.classList.toggle("nokta", i < tam - 1 && (tam - 1 - i) % 3 === 0); });
    tut.textContent = SOZ[k][0]; soz.textContent = SOZ[k][1]; v.setAttribute("aria-valuenow", k); v.setAttribute("aria-valuetext", SOZ[k][0]);
  }
  function en(x) { var b = 1, f = 1e9; for (var k = 1; k <= son; k++) { var d = Math.abs(xi(k) - x); if (d < f) { f = d; b = k; } } return b; }
  var tutuk = false;
  h.addEventListener("pointerdown", function (e) { tutuk = true; v.classList.add("tutuk"); try { h.setPointerCapture(e.pointerId); } catch (x) {} oyna(e); });
  function oyna(e) { if (!tutuk) return; var x = e.clientX - h.getBoundingClientRect().left; x = Math.max(xi(1), Math.min(xi(son), x)); var k = en(x); if (k !== yer) koy(k); v.style.transform = "translateX(" + x + "px) rotate(" + (x - xi(k)) / 12 + "deg)"; }
  h.addEventListener("pointermove", oyna);
  function birak() { if (!tutuk) return; tutuk = false; v.classList.remove("tutuk"); koy(yer); } h.addEventListener("pointerup", birak); h.addEventListener("pointercancel", birak);
  v.addEventListener("keydown", function (e) { var d = e.key === "ArrowRight" || e.key === "ArrowUp" ? 1 : e.key === "ArrowLeft" || e.key === "ArrowDown" ? -1 : 0; if (d) { e.preventDefault(); koy(Math.max(1, Math.min(son, yer + d))); } });
  window.virgulKoy = koy; addEventListener("resize", kur); kur(); if (document.fonts) document.fonts.ready.then(kur);

  var masa = document.querySelector(".masa"), F = [].slice.call(masa.querySelectorAll("li")), P = [].slice.call(masa.querySelectorAll("p")), b = document.querySelector("[data-topla]"), duz = false;
  function diz() {
    var W = masa.clientWidth, H0 = masa.clientHeight, w = F[0].offsetWidth, iki = matchMedia("(max-width:900px)").matches, n = iki ? 2 : 4, ara = (W - n * w) / Math.max(1, n - 1), say = [0, 0, 0, 0], ust = iki ? 510 : 0; ara = Math.min(ara, dar.matches ? ara : 90);
    F.forEach(function (f, i) {
      var g = +f.getAttribute("data-g"), k = say[g]++;
      if (duz) f.style.transform = "translate(" + (g % n) * (w + ara) + "px," + (Math.floor(g / n) * ust + 44 + k * (iki ? 142 : 150)) + "px)";
      else { var a = Math.sin(i * 12.9) * .5 + .5, c = Math.sin(i * 7.3 + 2) * .5 + .5; f.style.transform = "translate(" + a * (W - w) + "px," + c * (H0 - 190) + "px) rotate(" + (Math.sin(i * 5.1) * 38) + "deg)"; }
    });
    P.forEach(function (p, g) { p.style.transform = "translate(" + (g % n) * (w + ara) + "px," + Math.floor(g / n) * ust + "px)"; });
    masa.classList.toggle("duz", duz); b.textContent = duz ? "Yine dağıt" : "Toparla";
  }
  b.addEventListener("click", function () { duz = !duz; diz(); }); addEventListener("resize", diz); diz();
})();
''')
FS=[(0,'Kahve ve süt','12 Mart','840,00'),(1,'Taksi','3 Mart','312,50'),(2,'Elektrik','18 Mart','2.146,00'),(3,'Toner','9 Mart','690,00'),(0,'Peçete, bardak','15 Mart','425,00'),(1,'Kargo','21 Mart','180,00'),(2,'İnternet','5 Mart','499,00'),(3,'Yazarkasa rulosu','27 Mart','150,00'),(0,'Şeker, limon','22 Mart','236,40'),(1,'Akaryakıt','11 Mart','1.500,00'),(2,'Su','25 Mart','388,20'),(3,'Klasör','2 Mart','95,00')]
sayfa('virgul','Virgül','Virgül Mali Müşavirlik','Mali müşavir için örnek tasarım: kırmızı virgülü sürükleyin, tutar değişsin.','#e3ecd9','''
<a class="gizli" href="#isler">İçeriğe geç</a>
<header class="ust"><b>Virgül</b><span>Mali müşavirlik</span></header>
<main>
<section class="kahraman"><h1>Bir virgül her şeyi değiştirir.</h1>
 <div class="hesap"><button type="button" class="virgul" role="slider" aria-label="Virgülün yeri" aria-valuemin="1" aria-valuemax="5" aria-valuenow="4"><svg viewBox="0 0 54 84" aria-hidden="true"><path d="M27 0C43 0 54 12 54 29 54 55 36 76 11 84L4 71C18 64 27 55 28 47 12 48 0 38 0 24 0 10 12 0 27 0Z" fill="#e0301e"/></svg></button></div>
 <div class="soz" aria-live="polite"><strong data-tutar></strong><p><span data-soz></span> Virgülü sürükleyin, yerine biz bakarız.</p></div></section>
<section class="fisler"><div><h2>Fişleriniz böyle mi?</h2><button type="button" data-topla>Toparla</button></div>
 <div class="masa"><p>Malzeme</p><p>Yol</p><p>Fatura</p><p>Büro</p><ul>'''+''.join(f'<li data-g="{g}"><b>{a}</b>{t}<em><span>Toplam</span><span>{f}</span></em></li>' for g,a,t,f in FS)+'''</ul></div></section>
<section class="isler" id="isler"><h2>Ne yapıyoruz?</h2><ul><li><b>Aylık defter</b><span>Fişi fotoğraflayıp gönderin, gerisi bizde.</span><em>ayda 4.500 TL</em></li><li><b>Yeni dükkân</b><span>Kuruluş işlerini sırasıyla birlikte yaparız.</span><em>9.000 TL</em></li><li><b>Bir saatlik soru</b><span>Kahve bizden, defterinizi alın gelin.</span><em>1.200 TL</em></li></ul><button type="button" class="ver" data-mesaj="Merhaba, küçük bir dükkânım var, fişlerim birikti. Bir saatlik görüşme için perşembe uygun mu?">Fişlerimi getireyim</button></section>
</main>
<footer><p>Eskişehir, Cengiz Topel Caddesi 44, kat 2. Hafta içi 09.00 ile 18.00 arası.</p></footer>
''',on=yaziyukle('familjen'))
# ================================================================ KÖŞE BOKS
yz('boks',ff('Dela','dela')+ff('Bricolage','bricolage','400 800')+'''
:root{--k:#d42018;--s:#120d0c;--b:#f4ede1;--ic:clamp(18px,3.4vw,56px)}
*{box-sizing:border-box;min-width:0}html{background:var(--k);scroll-behavior:smooth}
body{margin:0;color:var(--b);background:var(--k);font:500 1.12rem/1.42 Bricolage,system-ui,sans-serif;overflow-x:hidden}
h1,h2,h3,p,ul{margin:0;padding:0}ul{list-style:none}button{font:inherit;color:inherit;cursor:pointer;border:0;background:none;padding:0}
:focus-visible{outline:3px solid #fff;outline-offset:4px}
.ring{position:relative;height:100svh;min-height:560px;overflow:hidden;touch-action:pan-y;-webkit-tap-highlight-color:transparent;cursor:pointer;user-select:none;-webkit-user-select:none}
.ust{position:absolute;z-index:3;left:var(--ic);right:var(--ic);top:22px;display:flex;justify-content:space-between;font-weight:700}
.ust b{font:400 1.35rem/1.2 Dela,sans-serif}
.dev{position:absolute;inset:0;display:grid;place-content:center;justify-items:center;font:400 clamp(8rem,33vw,38rem)/.8 Dela,sans-serif;color:#b21711;letter-spacing:-.04em;pointer-events:none;will-change:transform}
.torba{position:absolute;z-index:2;left:50%;top:-6vh;height:88svh;width:auto;aspect-ratio:560/2180;margin-left:calc(88svh*-.1284);transform-origin:50% 0;cursor:pointer;will-change:transform;display:block}
.torba img{width:100%;height:100%;display:block;pointer-events:none}
.torba:focus-visible{outline-offset:-12px}
.saat{position:absolute;z-index:3;left:var(--ic);bottom:clamp(76px,10vh,110px);font:400 clamp(3.4rem,10vw,11rem)/.85 Dela,sans-serif;font-variant-numeric:tabular-nums}
.say{position:absolute;z-index:3;right:var(--ic);bottom:clamp(76px,10vh,110px);text-align:right;font:400 clamp(3.4rem,10vw,11rem)/.85 Dela,sans-serif}
.v-icte .saat,.v-icte .say{bottom:30px}
.saat small,.say small{display:block;font:600 1.12rem/1.3 Bricolage,sans-serif;margin-bottom:10px}
.parla{position:absolute;z-index:2;width:0;height:0;pointer-events:none}.parla i{position:absolute;width:9px;height:clamp(34px,6vw,86px);background:#ffd23c;transform-origin:50% 0;animation:pat .3s ease-out forwards}
@keyframes pat{from{scale:1 .2}to{scale:1 1;opacity:0;translate:0 26px}}
.son{position:absolute;z-index:4;inset:0;background:var(--s);display:grid;place-content:center;gap:16px;padding:var(--ic);text-align:center;clip-path:circle(0 at 50% 50%);transition:clip-path .5s;visibility:hidden}
.son h2{outline:0}.son.bekle button{pointer-events:none;opacity:.35}.son button{transition:opacity .3s}
.son.acik{clip-path:circle(120% at 50% 50%);visibility:visible}
.son h2{font:400 clamp(2.6rem,8vw,8rem)/1.12 Dela,sans-serif}.son div{display:flex;gap:12px;justify-content:center;flex-wrap:wrap;margin-top:10px}
.d{display:inline-grid;place-items:center;min-height:60px;padding:0 28px;font-weight:800;background:var(--b);color:var(--s)}@media(hover:hover){.d:hover{background:#ffd23c}}.d.c{background:none;color:var(--b);box-shadow:inset 0 0 0 3px var(--b)}@media(hover:hover){.d.c:hover{color:#ffd23c;box-shadow:inset 0 0 0 3px #ffd23c}}
.prog{background:var(--s);padding:clamp(60px,8vw,130px) var(--ic)}.prog h2,.ucret h2{font:400 clamp(2.2rem,6vw,6.4rem)/1.02 Dela,sans-serif;letter-spacing:-.02em}
.prog ul{margin-top:36px}.prog li{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.6fr) 11.5em;gap:4px 30px;align-items:baseline;border-top:3px solid #4a3a35;padding:16px 0}.prog b{font:400 clamp(1.3rem,2.4vw,2.4rem)/1.1 Dela,sans-serif}.prog em{font-style:normal;color:#ffd23c;font-weight:700;text-align:right}
.ucret{background:var(--b);color:var(--s);padding:clamp(60px,8vw,130px) var(--ic) 130px;display:grid;grid-template-columns:minmax(0,1.3fr) minmax(0,1fr);gap:30px 5vw;align-items:end}
.ucret p{font-size:1.25rem;margin-top:16px}.ucret dl{margin:0;display:grid;grid-template-columns:1fr auto;gap:0}.ucret dt,.ucret dd{margin:0;padding:14px 0;border-top:3px solid var(--s);font-weight:700}.ucret .d{background:var(--k);color:#fff;margin-top:22px;width:100%}@media(hover:hover){.ucret .d:hover{background:var(--s)}}
@media(max-width:760px){.torba{height:80svh;margin-left:calc(80svh*-.1284)}.dev{font-size:47vw}.prog li{grid-template-columns:minmax(0,1fr) auto}.prog li span{grid-column:1/-1}.ucret{grid-template-columns:minmax(0,1fr)}.saat,.say{font-size:15.5vw}}
@media(prefers-reduced-motion:reduce){.son{transition:none}.parla{display:none}}
''','''
// Köşe Boks: torba gerçekten sallanır. İlk yumrukla 30 saniyelik raunt başlar, yumruklar sayılır.
(function () {
  var t = document.querySelector(".torba"), dev = document.querySelector(".dev"), sa = document.querySelector("[data-saat]"), sy = document.querySelector("[data-say]"), son = document.querySelector(".son"), ring = document.querySelector(".ring");
  var a = .05, h = 0, e = 0, n = 0, bas = 0, once = 0, durdu = 0, acik = true, sinir = innerWidth < 760 ? .24 : .4, az = matchMedia("(prefers-reduced-motion:reduce)").matches;
  function yaz(s) { sa.textContent = "0:" + (s < 10 ? "0" : "") + s; }
  function vur(x, y) {
    if (son.classList.contains("acik")) return; var r = ring.getBoundingClientRect(), yon = x < r.left + r.width / 2 ? -1 : 1; if (x == null) yon = n % 2 ? 1 : -1;
    h += yon * Math.max(0, 1.1 - Math.max(0, a * yon) / sinir * 1.3); e = 1; n++; sy.textContent = n; if (!bas) bas = performance.now();
    if (!az && x != null) { var p = document.createElement("div"), k = ring.getBoundingClientRect(); p.className = "parla"; p.style.left = x - k.left + "px"; p.style.top = y - k.top + "px"; for (var i = 0; i < 9; i++) { var c = document.createElement("i"); c.style.transform = "rotate(" + i * 40 + "deg) translateY(16px)"; p.appendChild(c); } ring.appendChild(p); setTimeout(function () { p.remove(); }, 320); }
  }
  // torba sallanıp parmaktan kaçsa da ortadaki alana vurmak sayılır; kaydırma yumruk değildir
  var bas0 = {};
  function alan(o) { var r = ring.getBoundingClientRect(); return !o.target.closest(".son,.ust") && Math.abs(o.clientX - r.left - r.width / 2) < Math.max(130, r.width * .24); }
  ring.addEventListener("pointerdown", function (o) { if (!alan(o)) return; if (o.pointerType === "mouse") { vur(o.clientX, o.clientY); return; } bas0[o.pointerId] = [o.clientX, o.clientY]; });
  ring.addEventListener("pointerup", function (o) { var b = bas0[o.pointerId]; delete bas0[o.pointerId]; if (b && Math.abs(b[0] - o.clientX) + Math.abs(b[1] - o.clientY) < 16) vur(o.clientX, o.clientY); });
  ring.addEventListener("pointercancel", function (o) { delete bas0[o.pointerId]; });
  t.addEventListener("keydown", function (o) { if (o.key === " " || o.key === "Enter") { o.preventDefault(); if (!o.repeat) vur(null); } });
  window.vur = function (yon) { var r = t.getBoundingClientRect(); vur(r.left + r.width * (yon > 0 ? .3 : .7), r.top + r.height * .72); };
  function bitir() { bas = 0; son.querySelector("[data-sonuc]").textContent = n + " yumruk"; son.querySelector("[data-yorum]").textContent = n < 40 ? "Isınma sayılır. Gelin, kolunuzu birlikte açalım." : n < 110 ? "Fena değil. Torba sizi hatırlayacak." : "Torba şikâyetçi. Sizi ringe bekliyoruz."; son.querySelector("[data-mesaj]").setAttribute("data-mesaj", "Merhaba, sitedeki torbaya 30 saniyede " + n + " yumruk attım. Ücretsiz deneme dersine gelmek istiyorum."); son.classList.add("acik", "bekle"); son.querySelector("h2").focus({ preventScroll: true }); setTimeout(function () { son.classList.remove("bekle"); }, 1000); }
  son.querySelector("[data-yine]").addEventListener("click", function () { if (son.classList.contains("bekle")) return; son.classList.remove("acik"); n = 0; sy.textContent = 0; yaz(30); t.focus({ preventScroll: true }); });
  function kare(z) {
    requestAnimationFrame(kare); var d = Math.min(.032, (z - once) / 1000 || .016); once = z; if (!acik) return;
    if (!az) { for (var i = 0; i < 4; i++) { h += (-9.2 * a - .85 * h) * d / 4; a += h * d / 4; } a = Math.max(-sinir, Math.min(sinir, a)); e *= Math.pow(.002, d); t.style.transform = "rotate(" + a + "rad) scale(" + (1 + e * .035) + "," + (1 - e * .02) + ")"; dev.style.transform = "translate(" + -a * 120 + "px," + e * 10 + "px) rotate(" + -a * 6 + "deg)"; }
    if (bas) { var s = 30 - Math.floor((z - bas) / 1000); if (s <= 0) { yaz(0); bitir(); } else yaz(Math.min(30, s)); }
  }
  if ("IntersectionObserver" in window) new IntersectionObserver(function (l) { var g = l[0].isIntersecting; if (!g && acik) durdu = performance.now(); if (g && !acik && bas && durdu) bas += performance.now() - durdu; acik = g; }).observe(ring);
  requestAnimationFrame(kare);
})();
''')
sayfa('boks','Köşe Boks','Köşe Boks','Boks salonu için örnek tasarım: torbaya vurun, 30 saniyelik raunt başlasın.','#d42018','''
<a class="gizli" href="#program">İçeriğe geç</a>
<main>
<section class="ring"><header class="ust"><b>Köşe Boks</b><span>Dolapdere, 1994</span></header><h1 class="gizli">Köşe Boks, boks salonu</h1>
 <div class="dev" aria-hidden="true">VUR</div>
 <button type="button" class="torba" aria-label="Torbaya vurun"><img src="torba.webp" width="560" height="2180" alt=""></button>
 <p class="saat"><small>Raunt</small><span data-saat>0:30</span></p><p class="say"><small>Yumruk</small><span data-say aria-live="off">0</span></p>
 <div class="son" role="status"><h2 data-sonuc tabindex="-1"></h2><p data-yorum></p><div><button type="button" class="d" data-mesaj="">Deneme dersi alayım</button><button type="button" class="d c" data-yine>Bir raunt daha</button></div></div>
</section>
<section class="prog" id="program"><h2>Hafta böyle geçer</h2><ul><li><b>Sabahçılar</b><span>İp, gölge boksu, torba. İşe terli gidilir.</span><em>Pzt, Çar, Cum 07.00</em></li><li><b>İlk eldiven</b><span>Hiç vurmamış olanlara. Duruş, adım, düz yumruk.</span><em>Sal, Per 19.00</em></li><li><b>Kadınlar ringi</b><span>Aynı ter, daha az laf.</span><em>Pzt, Çar 20.30</em></li><li><b>Çırak sınıfı</b><span>9 ile 14 yaş. Kask takılır, kafaya vurulmaz.</span><em>Cmt 11.00</em></li></ul></section>
<section class="ucret"><div><h2>İlk ter bizden</h2><p>Eldiven ve bandaj salonda var. Su ve havlu getirin.</p></div><div><dl><dt>Deneme dersi</dt><dd>Ücretsiz</dd><dt>Haftada iki gün</dt><dd>ayda 2.400 TL</dd><dt>Her gün</dt><dd>ayda 3.600 TL</dd></dl><button type="button" class="d" data-mesaj="Merhaba, hiç boks yapmadım. İlk eldiven dersine deneme için gelebilir miyim?">Deneme dersine yaz</button></div></section>
</main>
''',on=yaziyukle('dela'))
# ================================================================ TAK TAK USTA
ISLER=[('musluk','Damlayan musluk','Conta ya da batarya değişir, altı kurulanır.',30,650,(31.4,37.4),[(31.3,34.5,5.2,7.5),(29.7,46.6,1.4,6),(27.2,57.6,8.6,5)]),('dolap','Düşen dolap kapağı','Menteşe sökülür, vidalar yeniden tutturulur.',25,450,(28.3,18.4),[(28.3,20.6,5.2,11)]),('priz','Yanan priz','Önce sigorta iner. Priz ve kasası yenilenir.',40,800,(42.1,42.5),[(42.2,40.8,3.2,7)]),('raf','Çöken raf','Alçıpana doğru dübel, terazide raf.',35,500,(48.4,27),[(50.3,27.6,9.4,10.4),(56.6,65.2,7,5)]),('lamba','Sarkan lamba','Kablo kısaltılır, buat kapanır, ışık yanar.',30,600,(54.6,41),[(54.6,41,6.4,8)]),('klozet','Akan klozet','Taharet contası, iç takım, kapak menteşesi.',45,900,(70.9,56),[(70.9,56.4,3.8,4.2),(71.6,68.4,7.4,6.2)]),('fayans','Dökülen fayans','Aynı renk bulunur, derz temizlenir.',90,1200,(83.6,36.6),[(83.8,36.6,5,6),(78.2,74.5,5.8,3.6)])]
import json
yz('usta',ff('Rammetto','rammetto')+ff('Bricolage','bricolage','400 800')+'''
:root{--sari:#f2b705;--mur:#1c1a19;--ic:clamp(18px,3.2vw,52px)}
*{box-sizing:border-box;min-width:0}html{background:var(--sari);scroll-behavior:smooth}
body{margin:0;color:var(--mur);background:var(--sari);font:500 1.1rem/1.42 Bricolage,system-ui,sans-serif}
h1,h2,h3,p,ul,ol{margin:0;padding:0}ul,ol{list-style:none}button{font:inherit;color:inherit;cursor:pointer;border:0;background:none;padding:0}
:focus-visible{outline:3px solid var(--mur);outline-offset:3px}
.kahraman{min-height:calc(100svh - 47px - 94px);display:grid;grid-template-columns:clamp(290px,27vw,430px) minmax(0,1fr);gap:0 2vw;padding:clamp(18px,3vh,36px) 0 20px var(--ic);align-items:center}
.v-icte .kahraman{min-height:100vh}.v-icte .hesap{bottom:0}
h1{font:400 clamp(3rem,6.1vw,6.8rem)/.88 Rammetto,sans-serif;letter-spacing:-.02em}
.sol p{margin:16px 0 14px;font-size:1.2rem}
.liste li button{width:100%;display:flex;gap:12px;align-items:center;min-height:44px;text-align:left;border-top:2px solid var(--mur);font-weight:600}
@media(hover:hover){.liste li button:hover{background:var(--mur);color:var(--sari)}}
.liste i{flex:none;width:20px;height:20px;border:2.5px solid;position:relative}
.liste [aria-pressed=true] i{background:var(--mur)}.liste [aria-pressed=true] i::after{content:"";position:absolute;left:4px;top:0;width:5px;height:9px;border:solid var(--sari);border-width:0 2.5px 2.5px 0;transform:rotate(42deg)}
.liste [aria-pressed=true] span{text-decoration:line-through;text-decoration-thickness:2px}
.liste em{margin-left:auto;font-style:normal;font-weight:500;white-space:nowrap}
.ev{position:relative;aspect-ratio:1700/1156;width:100%}
.ev img{position:absolute;inset:0;width:100%;height:100%;display:block}
.ev .iyi{opacity:0;transition:opacity .55s .22s}.ev .iyi.tamam{opacity:1}
.nokta{position:absolute;width:52px;height:52px;margin:-26px 0 0 -26px;border-radius:50%;background:#fff;border:4px solid var(--mur);display:grid;place-items:center;font:400 1.5rem/1 Rammetto,sans-serif;transition:scale .25s,opacity .3s}
.nokta::before{content:"";position:absolute;inset:-4px;border-radius:50%;border:4px solid var(--mur);animation:dal 2.2s infinite}
@media(hover:hover){.nokta:hover{scale:1.14;background:var(--mur);color:#fff}}.nokta[aria-pressed=true]{opacity:0;pointer-events:none;visibility:hidden;transition:scale .25s,opacity .3s,visibility 0s .3s}
@keyframes dal{0%{scale:1;opacity:.7}70%,100%{scale:1.75;opacity:0}}
.cekic{position:absolute;z-index:3;width:clamp(56px,7vw,104px);pointer-events:none;opacity:0;transform-origin:85% 92%}
.cekic.vur{animation:tak .5s}@keyframes tak{0%{opacity:1;rotate:50deg}22%{rotate:-8deg}42%{rotate:36deg}64%{rotate:-8deg}85%{opacity:1;rotate:6deg}100%{opacity:0;rotate:20deg}}
.hesap{background:var(--mur);color:#fff;padding:18px var(--ic);display:flex;align-items:center;gap:10px 34px;flex-wrap:wrap}
.hesap p{flex:1 1 20em;font-size:1.25rem}.hesap b{color:var(--sari)}
.d{display:inline-grid;place-items:center;min-height:58px;padding:0 28px;background:var(--sari);color:var(--mur);font-weight:800}@media(hover:hover){.d:hover{background:#fff}}
.nasil{background:#fff;padding:clamp(56px,8vw,120px) var(--ic)}.nasil h2{font:400 clamp(2.2rem,5.4vw,5.6rem)/.95 Rammetto,sans-serif;letter-spacing:-.02em}
.nasil ol{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:28px 4vw;margin-top:36px}.nasil li{border-top:5px solid var(--mur);padding-top:14px}.nasil h3{font:400 1.6rem/1.15 Rammetto,sans-serif;margin-bottom:6px}
footer{background:#2f63d6;color:#fff;padding:40px var(--ic) 110px;display:flex;flex-wrap:wrap;gap:10px 60px;justify-content:space-between;font-weight:600}
@media(max-width:820px){
 .kahraman{grid-template-columns:minmax(0,1fr);padding:18px var(--ic) 16px;align-content:start;gap:4px}.sol{display:contents}.sol p{order:1;margin:10px 0 0;font-size:1.1rem}.ev{order:2;width:calc(100% + 30px);margin:2px -15px}.liste{order:3}
 h1{font-size:clamp(3rem,17vw,5rem)}.nokta{width:34px;height:34px;margin:-17px 0 0 -17px;border-width:3px;font-size:1rem}.nokta::before{border-width:3px;inset:-3px}
 .nasil ol{grid-template-columns:minmax(0,1fr)}.hesap{position:sticky;z-index:5;bottom:46px;flex-wrap:nowrap;padding-block:11px;gap:14px}.hesap p{flex:1 1 0;font-size:1rem;line-height:1.25}.hesap b{font-size:1.2rem}.hesap .d{min-height:50px;padding:0 18px;white-space:nowrap}
}
@media(prefers-reduced-motion:reduce){.nokta::before,.cekic.vur{animation:none}.ev .iyi{transition:none}html{scroll-behavior:auto}}
''','''
// Tak Tak Usta: evde bozuk olana dokununca çekiç iner, o köşe tamir olmuş hâliyle değişir, hesap kendiliğinden toplanır.
(function () {
  var ev = document.querySelector(".ev"), I = JSON.parse(document.querySelector("[data-isler]").textContent), sec = {}, cekic = document.querySelector(".cekic"), oz = document.querySelector("[data-ozet]"), d = document.querySelector(".hesap .d"), tl = function (x) { return x.toLocaleString("tr-TR") + " TL"; };
  I.forEach(function (o) {
    var g = ev.querySelector('.iyi[data-is="' + o.s + '"]'), n = ev.querySelector('.nokta[data-is="' + o.s + '"]'), m = o.b.map(function (b) { return "radial-gradient(" + b[2] * 1.15 + "% " + b[3] * 1.15 + "% at " + b[0] + "% " + b[1] + "%,#000 78%,transparent)"; }).join(",");
    g.style.webkitMaskImage = m; g.style.maskImage = m; n.style.left = o.n[0] + "%"; n.style.top = o.n[1] + "%";
  });
  function yap(s) {
    var o = I.filter(function (x) { return x.s === s; })[0]; sec[s] = !sec[s]; ev.querySelector('.iyi[data-is="' + s + '"]').classList.toggle("tamam", sec[s]);
    document.querySelectorAll('button[data-is="' + s + '"]').forEach(function (b) { b.setAttribute("aria-pressed", sec[s]); });
    if (sec[s]) { cekic.style.left = "calc(" + o.n[0] + "% - 10px)"; cekic.style.top = "calc(" + o.n[1] + "% - " + cekic.getBoundingClientRect().height * .62 + "px)"; cekic.classList.remove("vur"); void cekic.getBoundingClientRect(); cekic.classList.add("vur"); }
    var L = I.filter(function (x) { return sec[x.s]; }), t = 0, k = 0; L.forEach(function (x) { t += x.f; k += x.d; });
    oz.innerHTML = ""; var b = document.createElement("b"); b.textContent = L.length ? tl(t) : "Yedi arıza var."; oz.appendChild(b);
    oz.appendChild(document.createTextNode(!L.length ? " Dokunduğunuz tamir olur, hesabı burada yazar." : L.length === I.length ? " tuttu, ev tamam. Aşağı yukarı " + Math.round(k / 60) + " saatlik iş." : ", " + L.length + " iş, " + k + " dakika. Malzeme içinde."));
    d.setAttribute("data-mesaj", L.length ? "Merhaba usta, evde şunlar var: " + L.map(function (x) { return x.a.toLocaleLowerCase("tr"); }).join(", ") + ". Sitede " + tl(t) + " görünüyor. Yarın gelebilir misiniz?" : "Merhaba usta, evde birkaç iş birikti. Yarın gelebilir misiniz?");
  }
  document.addEventListener("click", function (e) { var b = e.target.closest("button[data-is]"); if (b) yap(b.getAttribute("data-is")); });
})();
''')
J=json.dumps([{"s":s,"a":a,"d":dk,"f":f,"n":n,"b":b} for s,a,t,dk,f,n,b in ISLER],ensure_ascii=False)
bn=lambda x:f'{x:,}'.replace(',','.')
sayfa('usta','Tak Tak Usta','Tak Tak Usta','Ev tamircisi için örnek tasarım: evde bozuk olana dokunun, tamir olsun, hesabı çıksın.','#f2b705','''
<a class="gizli" href="#nasil">İçeriğe geç</a>
<main>
<section class="kahraman"><div class="sol"><h1>Tak Tak Usta</h1><p>Neresi bozuldu? Dokunun, tamir olsun.</p>
 <ul class="liste">'''+''.join(f'<li><button type="button" data-is="{s}" aria-pressed="false"><i></i><span>{a}</span><em>{bn(f)} TL</em></button></li>' for s,a,t,dk,f,n,b in ISLER)+'''</ul></div>
 <div class="ev"><img src="ev-bozuk.webp" width="1700" height="1156" alt="Kesiti alınmış küçük bir ev; musluğu damlıyor, rafı çökmüş, fayansı dökülmüş" fetchpriority="high">'''+''.join(f'<img class="iyi" data-is="{x[0]}" src="ev-saglam.webp" width="1700" height="1156" alt="">' for x in ISLER)+''.join(f'<button type="button" class="nokta" data-is="{x[0]}" aria-pressed="false" aria-label="{x[1]}, tamir et">!</button>' for x in ISLER)+'''<svg class="cekic" viewBox="0 0 100 100" aria-hidden="true"><path d="M42 30 88 86 78 95 32 38Z" fill="#c98a4a" stroke="#1c1a19" stroke-width="4"/><path d="M8 34 40 6 54 22 40 34 22 50Z" fill="#dfe3e4" stroke="#1c1a19" stroke-width="4" stroke-linejoin="round"/></svg></div></section>
<section class="hesap" aria-live="polite"><p data-ozet><b>Yedi arıza var.</b> Dokunduğunuz tamir olur, hesabı burada yazar.</p><button type="button" class="d" data-mesaj="Merhaba usta, evde birkaç iş birikti. Yarın gelebilir misiniz?">Ustayı çağırın</button></section>
<section class="nasil" id="nasil"><h2>Söz verdiğimiz üç şey</h2><ol><li><h3>Saatinde geliriz</h3><p>Yarım saat gecikirsek yol parası almayız.</p></li><li><h3>Fiyat baştan belli</h3><p>Listede ne yazıyorsa o. Duvarın içinden sürpriz çıkarsa önce sorarız.</p></li><li><h3>Yeri süpürüp çıkarız</h3><p>Galoş bizden, çöp de bizimle gider.</p></li></ol></section>
</main>
<footer><p>İzmir, Karşıyaka ve Bornova</p><p>Her gün 09.00 ile 20.00 arası</p></footer>
<script type="application/json" data-isler>'''+J+'''</script>
''',on=yaziyukle('rammetto'))
