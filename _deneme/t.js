// ?w=390,320&az=1&s=/index.html ölç; ?bak=paketler&w=390 yalnızca göster
const q=new URLSearchParams(location.search), o=document.getElementById("o"), k=document.getElementById("k");
const bekle=ms=>new Promise(r=>setTimeout(r,ms)), az=q.get("az")==="1", yol=q.get("s")||"index.html";
async function ac(w,h){
  const f=document.createElement("iframe"); f.width=w; f.height=h; if(!q.get("bak"))k.replaceChildren();k.append(f);f.style.scrollbarWidth="none";
  if(az){
    let t=await(await fetch("../"+yol)).text(), c=await(await fetch("../stil.css")).text();
    c=c.replace(/@media\(prefers-reduced-motion:reduce\)/g,"@media all");
    t=t.replace("<head>",'<head><base href="'+new URL("../"+yol,location.href)+'"><script>var _m=window.matchMedia;window.matchMedia=function(q){return /reduced-motion/.test(q)?{matches:true,addEventListener(){}}:_m.call(window,q)}<\/script>')
       .replace(/<link rel="stylesheet" href="stil[^>]+>/,()=>"<style>"+c+"</style>");
    await new Promise(r=>{f.onload=r;f.srcdoc=t});
  } else await new Promise(r=>{f.onload=r;f.src="../"+yol+(q.get("h")?"#"+q.get("h"):"")});
  await f.contentDocument.fonts.ready; await bekle(900); return f;
}
const ad=e=>e.tagName.toLowerCase()+"."+(e.className.baseVal??e.className)+" '"+(e.getAttribute("aria-label")||e.textContent||"").trim().replace(/\s+/g," ").slice(0,32)+"'";
async function olc(w){
  const f=await ac(w,780), W=f.contentWindow, D=f.contentDocument, R={w};
  {const st=D.createElement("style");st.textContent="html{scrollbar-width:none}";D.head.append(st);await bekle(400)} const E=D.documentElement; R.tasma=E.scrollWidth-E.clientWidth; R.ekran=+(E.scrollHeight/780).toFixed(1);
  R.yer={}; D.querySelectorAll("section[id],#kucuk-paketler").forEach(s=>R.yer[s.id]=+((s.getBoundingClientRect().top+W.scrollY)/780).toFixed(1));
  D.querySelectorAll(".bekle").forEach(e=>{e.classList.remove("bekle");e.classList.add("belir")}); await bekle(900);
  const ic=e=>e.closest(".akis-ray,.kaydir,.tel-ekran,.is-liste,.cizgiler,.kadife,.gizli,.atla,.links");
  R.disari=[...D.querySelectorAll("body *")].filter(e=>!ic(e)&&e.offsetParent&&(()=>{const r=e.getBoundingClientRect();return r.width&&(r.right>w+1||r.left<-1)})()).map(ad).slice(0,8);
  R.kucukHedef=[...D.querySelectorAll("a,button,summary")].filter(e=>e.offsetParent&&!e.closest(".links")).map(e=>[e,e.getBoundingClientRect()]).filter(([e,r])=>r.width&&(r.height<40||r.width<40)).map(([e,r])=>ad(e)+" "+Math.round(r.width)+"x"+Math.round(r.height));
  R.kucukYazi=[...new Set([...D.querySelectorAll("body *")].filter(e=>e.offsetParent&&[...e.childNodes].some(n=>n.nodeType==3&&n.data.trim())&&parseFloat(W.getComputedStyle(e).fontSize)<12).map(e=>ad(e)+" "+W.getComputedStyle(e).fontSize))].slice(0,10);
  const v=D.querySelector(".vitrin-kontrol"); if(v)R.vitrinKontrol=Math.round(v.getBoundingClientRect().height)+"y "+[...v.querySelectorAll("button")].map(b=>Math.round(b.getBoundingClientRect().left)+"-"+Math.round(b.getBoundingClientRect().right)).join(" ");
  const l=D.querySelector(".is-liste"); if(l)R.isListe={gorunen:l.clientWidth,toplam:l.scrollWidth,dugme:[...l.children].map(b=>Math.round(b.getBoundingClientRect().left)+"-"+Math.round(b.getBoundingClientRect().right))};
  R.isPanel=[...D.querySelectorAll(".is-panel")].map(p=>Math.round(p.getBoundingClientRect().height)+"/"+Math.round(p.querySelector(".is-metin")?.getBoundingClientRect().bottom-p.getBoundingClientRect().top));
  R.akis=[];
  for(const a of D.querySelectorAll("[data-akis]")){
    const y=a.querySelector(".akis-ray"), K=[...a.querySelectorAll(".akis-kart")], g=a.querySelector(".geri"), i=a.querySelector(".ileri"), b=a.querySelector(".akis-secim b");
    const s={ic:y.clientHeight+"/"+y.scrollHeight, kart:K.map(c=>c.offsetWidth+"x"+c.offsetHeight).join(" "), ilk:b.textContent, orta:K.map(c=>Math.round(c.offsetLeft+c.offsetWidth/2-y.clientWidth/2-y.scrollLeft)).join(" "), adim:[]};
    y.scrollTop=50; await bekle(50); s.dikeyKayar=y.scrollTop; y.scrollTop=0;
    y.scrollIntoView({block:"center",behavior:"instant"});
    for(let n=0;n<K.length;n++){g.click();await bekle(az?80:450)} s.adim.push(b.textContent);
    for(let n=1;n<K.length;n++){i.click();await bekle(az?80:650);s.adim.push(b.textContent+"|"+a.querySelector("[data-secim]").textContent)}
    s.sondaIleri=i.disabled; for(let n=0;n<K.length;n++){g.click();await bekle(az?80:450)}
    i.click();i.click(); await bekle(1100); s.hizliIki=b.textContent;
    f.width=820; await bekle(500); s.yatay=b.textContent+" "+K.map(c=>Math.round(c.offsetLeft+c.offsetWidth/2-y.clientWidth/2-y.scrollLeft)).join(" "); f.width=w; await bekle(500); s.geriDik=b.textContent+" "+K.map(c=>Math.round(c.offsetLeft+c.offsetWidth/2-y.clientWidth/2-y.scrollLeft)).join(" ");
    R.akis.push(s);
  }
  const kd=D.querySelector(".kaydir"); if(kd){ D.querySelector(".vitrin-kontrol .ileri").click(); await bekle(900); R.vitrin=D.querySelector(".slayt-ad").textContent+" "+kd.scrollLeft+"/"+kd.clientWidth+" tel "+D.querySelector(".tel-serit").style.transform; f.width=820; await bekle(500); R.vitrinDonunce=kd.scrollLeft+"/"+kd.clientWidth+" tel "+D.querySelector(".tel-serit").style.transform+" ekran "+D.querySelector(".tel-ekran").clientWidth; f.width=w; await bekle(300);}
  R.anim=D.getAnimations().length; return R;
}
(async()=>{ await bekle(2500); try{
  const ws=(q.get("w")||"390").split(",").map(Number);
  if(q.get("bak")){ for(const b of q.get("bak").split(",")){ const f=await ac(ws[0],+(q.get("y")||920)); f.contentDocument.querySelectorAll(".bekle").forEach(e=>{e.classList.remove("bekle");e.classList.add("belir")}); await bekle(300);
    {const st=f.contentDocument.createElement("style");st.textContent="html{scrollbar-width:none}";f.contentDocument.head.append(st);f.contentWindow.dispatchEvent(new Event("resize"));await bekle(300)} const e=f.contentDocument.querySelector(b); if(e)f.contentWindow.scrollTo({top:e.getBoundingClientRect().top+f.contentWindow.scrollY-(+(q.get("ust")||60)),behavior:"instant"}); } o.textContent="hazir"; return; }
  const S=[]; for(const w of ws){S.push(await olc(w)); o.textContent=w} k.replaceChildren(); o.textContent=JSON.stringify(S)+"\nBITTI";
}catch(e){o.textContent="HATA "+e.stack} })();
