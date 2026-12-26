// ?w=390,820&h=844&y=0,700&bolge=rehber&ara=figma&az=1&test=1
const q=new URLSearchParams(location.search),o=document.getElementById("o"),k=document.getElementById("k"),bekle=ms=>new Promise(r=>setTimeout(r,ms));
const L=(a,v)=>(q.get(a)||v).split(","),az=q.get("az")==="1";
async function ac(w,h,y){
  const f=document.createElement("iframe");f.width=w;f.height=h;k.append(f);
  await new Promise(r=>{f.onload=r;f.src="index.html"+(q.get("q")?"?"+q.get("q").replaceAll("~","&").replaceAll(":","="):"")});
  const W=f.contentWindow,D=f.contentDocument;await D.fonts.ready;
  const s=D.createElement("style");s.textContent="html{scrollbar-width:none;scroll-behavior:auto!important}"+(az?"":".at *,.at *::before{animation-duration:.01s!important;animation-delay:0s!important}");D.head.append(s);
  if(q.get("bolge")){const a=D.querySelector('.bolgeler a[data-b='+q.get("bolge")+']');a.dispatchEvent(new W.PointerEvent("pointerover",{bubbles:true,pointerType:"mouse"}))}
  if(q.get("ara")){const i=D.getElementById("hr-q");i.value=q.get("ara");i.dispatchEvent(new W.Event("input",{bubbles:true}))}
  if(q.get("kat")){D.querySelector('[data-kat='+q.get("kat")+']').click()}
  D.querySelectorAll("img[loading=lazy]").forEach(i=>i.loading="eager");
  const yy=isNaN(y)?D.querySelector(y).getBoundingClientRect().top+W.scrollY-61:+y;W.scrollTo(0,yy);await bekle(500);W.scrollTo(0,yy);return f;
}
const ad=e=>e.tagName.toLowerCase()+"."+(e.className.baseVal??e.className)+" '"+(e.getAttribute("aria-label")||e.textContent||"").trim().replace(/\s+/g," ").slice(0,28)+"'";
function lum(c){const v=c.match(/[\d.]+/g).slice(0,3).map(x=>{x/=255;return x<=.03928?x/12.92:((x+.055)/1.055)**2.4});return .2126*v[0]+.7152*v[1]+.0722*v[2]}
async function test(w){
  const f=await ac(w,800,0),W=f.contentWindow,D=f.contentDocument,R={w},E=D.documentElement,g=e=>e.getClientRects().length>0;
  R.tasma=E.scrollWidth-E.clientWidth;R.boy=E.scrollHeight;
  R.disari=[...D.querySelectorAll("main *")].filter(e=>g(e)&&!e.closest(".at-sahne,.gizli,.ar-kat,svg")).filter(e=>{const r=e.getBoundingClientRect();return r.width&&(r.right>w+1||r.left<-1)}).map(ad).slice(0,6);
  R.kucuk=[...D.querySelectorAll("main a,main button,main input")].filter(e=>g(e)&&!e.closest(".tepeler,.lb-alt p")&&W.getComputedStyle(e).visibility!=="hidden").map(e=>[e,e.getBoundingClientRect()]).filter(([e,r])=>r.height<40||r.width<40).map(([e,r])=>ad(e)+" "+Math.round(r.width)+"x"+Math.round(r.height)).slice(0,12);
  R.karsitlik=[];D.querySelectorAll("main p,main span,main b,main a,main h1,main h2,main h3,main h4,main i,main dt,main dd,main small,main button,main figcaption,main li,main time").forEach(e=>{
    if(!g(e)||![...e.childNodes].some(n=>n.nodeType===3&&n.textContent.trim())||e.closest(".bolgeler,.ar-sayi"))return;let b=e,bg="rgba(0, 0, 0, 0)";while(b&&/, 0\)$|transparent/.test(bg)){bg=W.getComputedStyle(b).backgroundColor;b=b.parentElement}
    const s=W.getComputedStyle(e),a=lum(s.color),z=lum(bg),c=(Math.max(a,z)+.05)/(Math.min(a,z)+.05),px=parseFloat(s.fontSize);if(c<(px>=24?3:4.5))R.karsitlik.push(ad(e)+" "+c.toFixed(1))});R.karsitlik=[...new Set(R.karsitlik)].slice(0,8);
  R.kirikResim=[];await bekle(2500);D.querySelectorAll("img").forEach(i=>{if(!i.hidden&&i.src&&!(i.complete&&i.naturalWidth))R.kirikResim.push(i.src.split("/").pop())});
  R.kesikYazi=[...D.querySelectorAll("main h1,main h2,main h3,main h4,main b,main a,main span,main button")].filter(e=>g(e)&&e.scrollWidth>e.clientWidth+2&&e.clientWidth&&W.getComputedStyle(e).display!=="inline").map(ad).slice(0,8);
  const h=[...D.querySelectorAll("h1,h2,h3,h4")].map(x=>+x.tagName[1]);R.baslikAtlama=h.filter((x,i)=>i&&x-h[i-1]>1).length;R.h1=h.filter(x=>x===1).length;
  if(w>1000){ // işlev denemeleri
    const S=(m,x)=>{R[m]=x},hr=D.querySelector("[data-atlas]"),over=(e,t="mouse")=>e.dispatchEvent(new W.PointerEvent("pointerover",{bubbles:true,pointerType:t})),etk=()=>D.querySelector(".bilgi.acik").getAttribute("data-bilgi");
    const gor=()=>D.querySelectorAll(".ar-liste li").length&&[...D.querySelectorAll(".ar-liste li")].filter(g).length;
    let gitti=null;D.addEventListener("click",e=>{const a=e.target.closest("a");if(a){gitti=a.getAttribute("href");if(!e.defaultPrevented)e.preventDefault();else gitti="durdu"}});
    S("bolgeUstune",["rehber","deney","arac","yazi","lab"].map(b=>{over(D.querySelector(".yz path."+b));return etk()===b}).join());
    S("alanTik",["rehber","deney","arac","yazi","lab"].map(b=>{gitti=null;const p=D.querySelector(".yz path."+b);p.dispatchEvent(new W.PointerEvent("pointerdown",{bubbles:true,pointerType:"mouse"}));p.dispatchEvent(new W.MouseEvent("click",{bubbles:true,cancelable:true,detail:1}));return gitti}).join());
    hr.dispatchEvent(new W.KeyboardEvent("keydown",{key:"Escape",bubbles:true}));S("escSonra",etk());
    S("isabet",["rehber","deney","arac","yazi","lab"].map(b=>{const l=D.querySelector(".bolgeler ."+b).getBoundingClientRect(),X=l.left+l.width/2;let n=0;for(const [dx,dy] of [[-90,-70],[90,-70],[-90,80],[90,80],[0,95]]){const e=D.elementFromPoint(X+dx,l.top+l.height/2+dy);if(e&&e.closest("[data-b]")&&e.closest("[data-b]").getAttribute("data-b")===b)n++}return b+n+"/5"}).join());
    const p=D.querySelector(".yz path.rehber");p.dispatchEvent(new W.PointerEvent("pointerdown",{bubbles:true,pointerType:"touch"}));gitti=null;p.dispatchEvent(new W.MouseEvent("click",{bubbles:true,cancelable:true,detail:1}));S("dokun1",[gitti,etk()].join());p.dispatchEvent(new W.MouseEvent("click",{bubbles:true,cancelable:true,detail:1}));S("dokun2",gitti);
    const t=D.querySelector(".tp.arac");over(t);S("tepe",[etk(),D.querySelector(".bilgi.acik [data-tepe]").textContent].join(": "));hr.dispatchEvent(new W.KeyboardEvent("keydown",{key:"Escape",bubbles:true}));
    S("ilkGorunen",gor());const i=D.getElementById("hr-q"),yaz=v=>{i.value=v;i.dispatchEvent(new W.Event("input",{bubbles:true}))};
    S("arama",["figma","istem","İŞLETME","müze","ana salon","zzz",""].map(v=>{yaz(v);return v+"="+gor()+"/"+D.querySelectorAll(".tp.bulundu").length+"/"+D.querySelector("[data-hr-sayac]").textContent}).join(" | "));
    S("suzgec",["rehber","deney","arac","yazi",""].map(v=>{const d=D.querySelector('[data-kat="'+v+'"]');if(!d)return v+"=yok";d.click();return v+"="+gor()}).join());S("adres",W.location.search);
    D.querySelector('[data-kat="yazi"]').click();yaz("claude");S("kategoriSonraUstArama",gor()+"/"+D.querySelector("[data-hr-sayac]").textContent);yaz("");D.querySelector("[data-dahasi]").click();S("hepsi",gor());S("odakSonra",ad(D.activeElement));
    S("sekmeDurak",[...D.querySelectorAll(".hr a,.hr button,.hr input")].filter(e=>e.tabIndex>=0&&W.getComputedStyle(e).visibility!=="hidden").length);
    S("adsizBag",[...D.querySelectorAll("main a:not([aria-hidden])")].filter(a=>!a.textContent.trim()&&!a.getAttribute("aria-label")).map(ad));
    S("dom",D.querySelectorAll("*").length);const n=W.performance.getEntriesByType("largest-contentful-paint");
  }
  k.replaceChildren();return R;
}
(async()=>{await bekle(1500);o.textContent="";
  if(q.get("test")){for(const w of L("w","1440,1180,820,390,320"))o.textContent+=JSON.stringify(await test(+w),null,1)+"\n";o.textContent+="BITTI";return}
  const ws=L("w","1440"),ys=L("y","0");for(const w of ws)for(const y of ys)await ac(+w,+q.get("h")||840,y);
  await bekle(+q.get("bekle")||1200);document.title="hazir";
})();
