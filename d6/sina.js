const bek=t=>new Promise(r=>setTimeout(r,t)),o=document.getElementById("o"),f=document.getElementById("f");let iyi=0,kotu=0;
const yaz=(ad,d,ek="")=>{d?iyi++:kotu++;o.textContent+=(d?"  tamam  ":"  HATA   ")+ad+(ek?"  ["+ek+"]":"")+"\n"};
async function ac(u,w=1280,h=800){f.style.width=w+"px";f.style.height=h+"px";const p=new Promise(r=>f.onload=r);f.src=u;await p;const W=f.contentWindow;W.hatalar=[];W.addEventListener("error",e=>W.hatalar.push(e.message));W.addEventListener("unhandledrejection",e=>W.hatalar.push(String(e.reason)));for(let i=0;i<80&&!W.document.querySelector(".dg-kitap,.dl-hazir");i++)await bek(100);await bek(300);return W}
const yol=W=>W.location.pathname.replace(/^.*\/d\d+/,"").replace(".html",""),no=W=>W.document.querySelector(".dg-cubuk output").textContent;
const tus=(W,k,e)=>W.document.body.dispatchEvent(new W.KeyboardEvent("keydown",{key:k,bubbles:true,...e}));
async function dergi(){
 let W=await ac("journal.html"),D=W.document;
 yaz("kapakta açılıyor",no(W).startsWith("1 /"),no(W)); yaz("menü kapakta görünür",!D.documentElement.classList.contains("dg-okur"));
 D.querySelector(".dg-sahne .dg-kapak .satir a").click();await bek(1500);yaz("kapaktan yazıya gidiyor",yol(W)==="/journal/onay-insanda",yol(W)+" "+no(W));yaz("sayfa başlığı değişiyor",D.title.startsWith("Onay neden"),D.title);
 W.history.back();await bek(700);yaz("geri tuşu kapağa dönüyor",no(W).startsWith("1 /"),yol(W)+" "+no(W));
 tus(W,"End");await bek(1500);yaz("End arka kapakta",/^(\d+) \/ \1$/.test(no(W)),no(W));tus(W,"Home");await bek(1500);yaz("Home kapakta",no(W).startsWith("1 /"));
 for(let i=0;i<5;i++)tus(W,"ArrowRight");await bek(1700);yaz("hızlı beş basış atlamıyor",no(W).startsWith("10"),no(W));
 D.querySelector("[data-is=ara]").click();const g=D.querySelector(".dg-ara input");yaz("arama açılıyor",D.querySelector(".dg-ara").open);
 g.value="filigran";g.dispatchEvent(new W.Event("input",{bubbles:true}));let l=[...D.querySelectorAll(".dg-ara li")];yaz("metinde arıyor",l.length===1&&/filigran/i.test(l[0].querySelector("mark")?.textContent),l.map(x=>x.textContent).join(" | ").slice(0,140));
 const hs=+l[0].querySelector("[data-sayfa]").dataset.sayfa+1;l[0].querySelector("button").click();await bek(1500);const gor=[...D.querySelectorAll(".dg-kitap>.dg-s:not([hidden])")].map(x=>x.textContent.replace(/\u00ad/g,"")).join(" ");yaz("sonuç doğru sayfada",gor.includes("filigran"),"s."+hs+" "+no(W));
 D.querySelector("[data-is=ara]").click();D.querySelector('.dg-ara [data-kat="tasarim"]').click();g.value="";g.dispatchEvent(new W.Event("input",{bubbles:true}));yaz("kategori süzüyor",D.querySelectorAll(".dg-ara li").length===1);g.value="xqzw";g.dispatchEvent(new W.Event("input",{bubbles:true}));yaz("boş sonuç yazısı",!D.querySelector(".dg-ara .yok").hidden);D.querySelector(".dg-ara").close();
 D.querySelector("[data-is=ic]").click();await bek(1500);yaz("İçindekiler",no(W).startsWith("2"),no(W));
 const nolar=[...D.querySelectorAll(".dg-icler a")].map(a=>[a.querySelector("i").textContent,a.querySelector("b").textContent]);let dogru=0;for(const[n,a]of nolar){const p=[...D.querySelectorAll(".dg-kitap>.dg-s")][+n-1];if(p.textContent.includes(a))dogru++}yaz("içindekiler numaraları doğru",dogru===6,nolar.map(x=>x[0]).join(","));
 const tas=[...D.querySelectorAll(".dg-kitap>.dg-s")].filter(p=>{const h=p.hidden;p.hidden=false;const k=p.querySelector(".dg-kutu"),t=p.querySelector(".dg-tam ul,.dg-tam pre");const r=k&&k.scrollHeight>k.clientHeight+2||t&&t.scrollHeight>t.clientHeight+4;p.hidden=h;return r}).map(p=>p.getAttribute("aria-label"));yaz("taşan sayfa yok (geniş)",!tas.length,tas.join());
 // bütün metin duruyor mu
 for(const s of ["onay-insanda","yapay-zeka-icerigini-etiketlemek","dort-saniyeden-bire","isletmeyi-aramada-gostermek","bordo-ustunde-okunur-yazi","tanitim-sitesinde-guvenlik"]){const t=await(await fetch("journal/"+s+".html")).text(),b=new DOMParser().parseFromString(t,"text/html");const sad=x=>x.replace(/\u00ad/g,"").replace(/\s+/g,"");const hep=sad([...D.querySelectorAll(".dg-kitap>.dg-s")].map(x=>x.textContent).join(""));const eks=[...b.querySelectorAll(".dg-metin p,.dg-metin li,.dg-metin h2,.dg-son li,.dg-son p")].filter(x=>!hep.includes(sad(x.textContent)));
 // sayfa sınırında bölünen paragraflar: baş ve son parçaları ayrı ara
 const ger=eks.filter(x=>{const m=sad(x.textContent);let k=0;while(k<m.length&&hep.includes(m.slice(0,k+20)))k+=20;return !hep.includes(m.slice(k+20))});yaz("metin eksiksiz: "+s,!ger.length,ger.map(x=>x.textContent.slice(0,50)).join("|"))}
 yaz("hata yok",!W.hatalar.length,W.hatalar.join());
 f.style.width="390px";f.style.height="740px";await bek(1200);yaz("ekran dönünce yeniden diziliyor",!!D.querySelector(".dg-sahne.tek"),no(W));
 W=await ac("journal/bordo-ustunde-okunur-yazi.html",390,740);D=W.document;const t2=[...D.querySelectorAll(".dg-kitap>.dg-s")].filter(p=>{const h=p.hidden;p.hidden=false;const k=p.querySelector(".dg-kutu"),t=p.querySelector(".dg-tam:not(.dg-detay)");let r=k&&(k.scrollHeight>k.clientHeight+2||k.scrollWidth>k.clientWidth+2);if(t)for(const e of t.querySelectorAll("li,ul,p,figcaption,pre"))if(e.scrollHeight>e.clientHeight+3&&getComputedStyle(e).display!=="inline"&&!e.closest(".dg-alinti,.dg-rakam"))r=true;p.hidden=h;return r}).map(p=>p.getAttribute("aria-label")+" "+p.textContent.slice(0,24));yaz("taşan sayfa yok (telefon)",!t2.length,t2.join("; "));
 yaz("yazı kendi adresinde açılıyor",D.querySelector(".dg-s:not([hidden])").textContent.includes("Bordo üstünde"),no(W));
 const s0=D.querySelector(".dg-sahne"),ol={bubbles:true,pointerId:3,pointerType:"touch",clientY:300,button:0},hd=D.querySelector(".dg-s:not([hidden])");const n0=no(W);hd.dispatchEvent(new W.PointerEvent("pointerdown",{...ol,clientX:320}));for(let x=310;x>120;x-=20){hd.dispatchEvent(new W.PointerEvent("pointermove",{...ol,clientX:x}));await bek(12)}hd.dispatchEvent(new W.PointerEvent("pointerup",{...ol,clientX:120}));await bek(1000);yaz("parmakla çevriliyor",parseInt(no(W))===parseInt(n0)+1,n0+" -> "+no(W));
 yaz("yatay taşma yok",D.documentElement.scrollWidth<=390+16,D.documentElement.scrollWidth+"");
 W=await ac("journal.html?duz",390,740).catch(()=>null);yaz("Düz oku düz sayfa veriyor",W&&!W.document.querySelector(".dg-sahne"));
 o.textContent+=`\n${iyi} tamam, ${kotu} hata\n`}
dergi().catch(e=>o.textContent+="DURDU "+e.stack);
