// cerceve.html#1440x900@.45|journal.html|R,R,D40,A:metin  R/L tuş, D: sürükleyip %'de bırakmadan dur, T:seçici tıkla, Y:yaz, E: hata yaz
const bek=t=>new Promise(r=>setTimeout(r,t));
onload=()=>{const L=decodeURIComponent(location.hash.slice(1)).split(";");L.forEach(async x=>{const m=x.match(/^(\d+)x(\d+)@([\d.]+)\|([^|]*)\|?(.*)$/);if(!m)return;const [,w,h,k,u,a]=m;
const d=document.createElement("div");d.style.cssText=`width:${w*k}px;height:${h*k}px;overflow:hidden;position:relative`;const f=document.createElement("iframe");f.width=w;f.height=h;f.style.cssText=`transform:scale(${k});transform-origin:0 0`;f.src=u;d.append(f);document.body.append(d);
await new Promise(r=>f.onload=r);const W=f.contentWindow,D=f.contentDocument;for(let i=0;i<60&&!D.querySelector(".dg-kitap,.dl-sahne");i++)await bek(100);await bek(300);
for(const s of (a||"").split(",").filter(Boolean)){const [,t,v]=s.match(/^(\w)(.*)$/);
if(t==="R"||t==="L"){D.body.dispatchEvent(new W.KeyboardEvent("keydown",{key:t==="R"?"ArrowRight":"ArrowLeft",bubbles:true}));await bek(120);D.body.dispatchEvent(new W.KeyboardEvent("keydown",{key:"Shift",bubbles:true}));await bek(1250)}
if(t==="D"){const e=D.querySelector(".dg-kenar.sag"),r=e.getBoundingClientRect(),o={bubbles:true,pointerId:9,pointerType:"touch",clientY:300,button:0},X=r.left+4,sw=parseFloat(getComputedStyle(D.querySelector(".dg-sahne")).getPropertyValue("--sw"));
e.dispatchEvent(new W.PointerEvent("pointerdown",{...o,clientX:X}));e.dispatchEvent(new W.PointerEvent("pointermove",{...o,clientX:X-14}));e.dispatchEvent(new W.PointerEvent("pointermove",{...o,clientX:X-10-sw*(D.querySelector(".cift")?1.7:1)*v/100}))}
if(t==="T"){const e=D.querySelector(v);e?e.click():console.warn("yok",v);await bek(1900)}
if(t==="Z"){const [ms,...q]=v.split("~");D.querySelector(q.join("~")).click();const t0=performance.now();while(performance.now()-t0<+ms)await new Promise(r=>requestAnimationFrame(r));W.requestAnimationFrame=()=>0;W.setTimeout=()=>0;D.getAnimations().forEach(a=>a.pause())}
if(t==="K")W.scrollTo(0,+v<0?1e6:+v);
if(t==="B")await bek(+v);
if(t==="Y"){const e=D.activeElement;e.value=v;e.dispatchEvent(new W.Event("input",{bubbles:true}));await bek(300)}}
})}
