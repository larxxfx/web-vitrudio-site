const bek=t=>new Promise(r=>setTimeout(r,t)),o=document.getElementById("o"),f=document.getElementById("f");let iyi=0,kotu=0;
const yaz=(ad,d,ek="")=>{d?iyi++:kotu++;const e=document.createElement("p");e.textContent=(d?"tamam ":"HATA ")+ad+(ek?" ["+ek+"]":"");if(!d)document.body.prepend(e);o.append(e.cloneNode(true))};
async function ac(u,w=1280,h=800){f.style.width=w+"px";f.style.height=h+"px";const p=new Promise(r=>f.onload=r);f.src=u;await p;const W=f.contentWindow;W.hatalar=[];W.addEventListener("error",e=>W.hatalar.push(e.message));W.addEventListener("unhandledrejection",e=>W.hatalar.push(String(e.reason)));for(let i=0;i<80&&!W.document.querySelector(".dl-hazir");i++)await bek(100);await bek(1500);return W}
const yol=W=>(W.location.pathname.replace(/^.*\/d\d+/,"")+W.location.search).replace(".html",""),tus=(W,k,e,x)=>(x||W.document.activeElement).dispatchEvent(new W.KeyboardEvent("keydown",{key:k,bubbles:true,cancelable:true,...e}));
const acikmi=D=>!D.querySelector(".dl-yer").hidden,ad=D=>D.querySelector(".dl-yer h1")?.textContent;
(async()=>{
 let W=await ac("toolbox.html"),D=W.document;const $=s=>D.querySelector(s);
 yaz("17 çekmece ve karşılaştırma",D.querySelectorAll(".dl-gozler li").length===18);
 const S=[...D.querySelectorAll(".dl-gozler a")].map(a=>a.getAttribute("href").split("/").pop().replace(".html",""));
 const tas=[...D.querySelectorAll(".dl-gozler span")].filter(s=>s.scrollHeight>s.clientHeight+3||s.scrollWidth>s.clientWidth+1).map(s=>s.textContent);yaz("etiketler taşmıyor (geniş)",!tas.length,tas.join());
 $(".dl-gozler li:nth-child(3) a").click();await bek(2200);yaz("çekmece açılıyor",acikmi(D)&&ad(D)==="Gemini",yol(W));yaz("adres değişiyor",yol(W)==="/toolbox/gemini",yol(W));yaz("başlık değişiyor",D.title.startsWith("Gemini"),D.title);yaz("odak kartta",D.activeElement.id==="dl-baslik");yaz("arka kapalı",$(".dl-sahne").inert);
 tus(W,"ArrowRight");await bek(2000);yaz("sağ ok sonraki araca geçiyor",ad(D)==="Midjourney",yol(W));yaz("tek çekmece açık",D.querySelectorAll(".dl-secili").length===1);
 for(let i=0;i<4;i++)tus(W,"ArrowRight");await bek(2600);yaz("hızlı basışta karışmıyor",acikmi(D)&&D.querySelectorAll(".dl-secili").length===1&&yol(W)==="/toolbox/"+S[[...D.querySelectorAll(".dl-gozler li")].findIndex(l=>l.classList.contains("dl-secili"))],ad(D)+" "+yol(W));
 W.history.back();await bek(1500);yaz("geri tuşu dolaba dönüyor",!acikmi(D)&&yol(W)==="/toolbox",yol(W));yaz("dolap eski yerinde",!$(".dl-dolap").style.transform&&!D.querySelector(".dl-secili")&&!D.documentElement.classList.contains("dl-kilit"));
 W.history.forward();await bek(2200);yaz("ileri tuşu kartı açıyor",acikmi(D));tus(W,"Escape");await bek(1500);yaz("Esc kapatıyor",!acikmi(D)&&yol(W)==="/toolbox",yol(W));yaz("odak çekmecede",!!D.activeElement.closest(".dl-gozler"),D.activeElement.textContent);
 $(".dl-gozler li:nth-child(1) a").focus();tus(W,"ArrowDown");yaz("oklarla çekmece gezme",D.activeElement.textContent===D.querySelectorAll(".dl-gozler li")[6].textContent.trim(),D.activeElement.textContent);
 // sekmeler
 $(".dl-gozler li:nth-child(1) a").click();await bek(2000);const sek=[...D.querySelectorAll(".dl-sekme button")];sek[2].click();yaz("sekme değişiyor",!$("#dl-y2").hidden&&$("#dl-y0").hidden);sek[2].focus();tus(W,"ArrowRight");yaz("sekmede ok tuşu",D.activeElement===sek[3]&&!$("#dl-y3").hidden);
 [...D.querySelectorAll(".dl-yer .dl-ince")].find(b=>b.textContent==="Karşılaştır").click();await bek(2200);yaz("karşılaştırma açılıyor",!!$(".dl-kars")&&/karsilastir=claude/.test(yol(W)),yol(W));
 const s3=D.querySelectorAll(".dl-kars select")[2];s3.value="n8n";s3.dispatchEvent(new W.Event("change"));await bek(700);yaz("üçüncü araç ekleniyor",/n8n/.test(yol(W))&&D.querySelectorAll(".dl-kars tbody tr")[4].cells[3].textContent.length>20,yol(W));
 tus(W,"Escape");await bek(1400);yaz("karşılaştırma kapanıyor",!acikmi(D)&&yol(W)==="/toolbox",yol(W));
 // arama
 const a=$(".dl-ara input"),ara=async q=>{a.value=q;a.dispatchEvent(new W.Event("input",{bubbles:true}));await bek(250);return [...D.querySelectorAll(".dl-cik")].map(l=>l.textContent.trim())};
 let r=await ara("video");yaz("arama buluyor",r.length>=2,r.join());yaz("arama adreste",yol(W)==="/toolbox?ara=video",yol(W));r=await ara("GORSEL");yaz("Türkçe harfsiz arama",r.length>0,r.join());r=await ara("xqzw");yaz("boş sonuç yazısı",!$(".dl-bos").hidden&&!r.length);$("[data-temizle]").click();yaz("temizleniyor",!D.querySelector(".dl-sonuk"));
 for(const b of D.querySelectorAll(".dl-katlar button")){if(!b.dataset.kat)continue;b.click();const n=D.querySelectorAll(".dl-cik").length;if(!n)yaz("kategori "+b.textContent,false)}yaz("kategoriler süzüyor",yol(W)==="/toolbox?kategori=arastirma",yol(W));D.querySelector("[data-kat='']").click();
 yaz("hata yok",!W.hatalar.length,W.hatalar.join());
 // her araç: kart açık adreste geliyor, bütün metin düz sayfada
 const P=await Promise.all(S.map(async s=>{const t=await(await fetch("toolbox/"+s+".html")).text(),d=new DOMParser().parseFromString(t,"text/html");return d.querySelectorAll(".dl-kart section").length===4&&d.querySelectorAll(".dl-gozler a").length===17&&d.querySelector("h1").closest(".dl-kart")?"":s}));yaz("17 aracın düz sayfası tam",!P.filter(Boolean).length,P.join(""));
 W=await ac("toolbox/whisper.html",390,740);D=W.document;await bek(600);yaz("kendi adresinde kart açık (telefon)",acikmi(D)&&ad(D)==="Whisper");yaz("yatay taşma yok",D.documentElement.scrollWidth<=390);
 const kt=[];for(let i=0;i<4;i++){D.querySelectorAll(".dl-sekme button")[i].click();const s=D.querySelector("#dl-y"+i);if(s.scrollWidth>s.clientWidth+1)kt.push(i)}yaz("kart yana taşmıyor",!kt.length,kt.join());
 D.querySelector(".dl-kapat").click();await bek(1400);yaz("kapatınca dolaba",!acikmi(D)&&yol(W)==="/toolbox",yol(W));const t2=[...D.querySelectorAll(".dl-gozler span")].filter(s=>s.scrollHeight>s.clientHeight+3||s.scrollWidth>s.clientWidth+1).map(s=>s.textContent);yaz("etiketler taşmıyor (telefon)",!t2.length,t2.join());
 W=await ac("toolbox.html?kategori=ses",820,1100);D=W.document;yaz("eski süzgeç adresi çalışıyor",D.querySelectorAll(".dl-cik").length===2);const t3=[...D.querySelectorAll(".dl-gozler span")].filter(s=>s.scrollHeight>s.clientHeight+3||s.scrollWidth>s.clientWidth+1).map(s=>s.textContent);yaz("etiketler taşmıyor (tablet)",!t3.length,t3.join());
 W=await ac("toolbox.html?karsilastir=runway,google-flow",390,740);D=W.document;await bek(600);yaz("karşılaştırma adresi (telefon)",[...D.querySelectorAll(".dl-kars select")].slice(0,2).map(s=>s.value).join()==="runway,google-flow");yaz("hata yok 2",!W.hatalar.length,W.hatalar.join());
 const e=document.createElement("h2");e.textContent=`SONUÇ ${iyi} tamam, ${kotu} hata`;document.body.prepend(e)
})().catch(e=>{const p=document.createElement("h2");p.textContent="DURDU "+e.stack;document.body.prepend(p)});
