// node cekim.mjs <slug> : örneği sanal saatle kare kare çekip kısa sessiz videoya çevirir
import chromium from '@sparticuz/chromium'; import {chromium as pw} from 'playwright-core'; import {spawn} from 'child_process'; import fs from 'fs';
const slug=process.argv[2], sinir=+process.argv[3]||1e9, FPS=24, gl=slug=='seramik';
const e=t=>t<0?0:t>1?1:t*t*(3-2*t), ara=(t,a,b)=>e((t-a)/(b-a));
const tik=(t,o,an,s)=>an.map(([z,q])=>t>=z&&o<z?`document.querySelector(${JSON.stringify(q)}).click()`:'').join(';');
// her sahne: süre ve t anında yapılacak iş (o: önceki an)
const S={
 tekdal:{s:7,f:(t,o)=>({js:tik(t,o,[[.7,'[data-gun=car]'],[2.3,'[data-gun=cum]'],[3.9,'[data-gun=per]'],[5.5,'[data-gun=pzt]']])})},
 usta:{s:7.5,f:(t,o)=>({js:tik(t,o,[[.7,'.nokta[data-is=musluk]'],[1.6,'.nokta[data-is=fayans]'],[2.5,'.nokta[data-is=raf]'],[3.4,'.nokta[data-is=dolap]'],[4.2,'.nokta[data-is=priz]'],[5,'.nokta[data-is=klozet]'],[5.8,'.nokta[data-is=lamba]']])})},
 boks:{s:7,f:(t,o)=>({js:[.6,1.5,2,2.9,3.2,3.5,4.6,5,5.3,5.6].map((z,i)=>t>=z&&o<z?`vur(${[1,-1,1,1,-1,1,-1,1,-1,1][i]})`:'').join(';')})},
 virgul:{s:7.5,f:(t,o)=>({js:[[.7,3],[1.5,2],[2.2,3],[2.9,5]].map(([z,k])=>t>=z&&o<z?`virgulKoy(${k})`:'').join(';')+';'+tik(t,o,[[5.4,'[data-topla]']]),y:ara(t,3.7,4.7)*798})},
 dalis:{s:7,f:t=>({y:ara(t,1.2,6.6)*2150})},
 dagevi:{s:7,f:(t,o)=>({js:tik(t,o,[[1.3,'.salter'],[2.7,'.salter']]),y:ara(t,3.6,6.6)*760})},
 dondurma:{s:7,f:(t,o)=>({y:ara(t,1.2,2.4)*800+ara(t,3.4,4.5)*800+ara(t,5.4,6.4)*800,js:tik(t,o,[[2.6,'[data-top=cilek]'],[4.7,'[data-top=mersin]']])})},
 kaplama:{s:7,f:(t,o)=>({js:[0,1,2,3,4].map(i=>t>=1+i*1.15&&o<1+i*1.15?`(()=>{const r=document.querySelectorAll('input[name=renk]'),n=[1,3,5,2,0][${i}]%r.length;r[n].click()})()`:'').join(';')})},
 maket:{s:7.5,f:t=>({y:(ara(t,.9,2.2)+ara(t,2.9,4.1)+ara(t,4.8,6))*927})},
 plak:{s:7,f:(t,o)=>({js:tik(t,o,[[1.9,'[data-yuz=A] li:nth-child(4) button'],[3.1,'.cevir'],[5.6,'[data-yuz=B] li:nth-child(3) button']])})},
 pati:{s:7,f:t=>({m:[640+Math.sin(t*1.15+2.6)*-420+180,420+Math.cos(t*1.4)*150],y:ara(t,3.9,6.2)*720})},
 optik:{s:7,f:t=>({m:[640+Math.sin(t*.9-.9)*190,150+ara(t,.2,5)*430-ara(t,5.2,7)*330]})},
 seramik:{s:7,f:(t,o)=>({js:tik(t,o,[[.9,'[data-kap=surahi]'],[2.2,'[data-kap=kase]'],[3.4,'[data-kap=vazo]'],[4.5,'[data-sir=kobalt]']])})}
};
const Y=S[slug]?null:(await import(`/root/yeni/${slug}/sahne.mjs`)).default({e,ara,tik});if(Y)S[slug]=Y.masa;
const a=chromium.args.filter(x=>!/web-security|insecure-content/.test(x)).concat(gl?['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']:[]);
const b=await pw.launch({executablePath:await chromium.executablePath(),args:a,headless:true});
const c=await b.newContext({viewport:{width:1280,height:800},deviceScaleFactor:.75});const p=await c.newPage();p.on('pageerror',x=>console.log('HATA',x.message));
await p.clock.install({time:new Date(''+(Y?.saat||'2026-12-28T00:12:00Z')+'')});
await p.goto(`http://localhost:8080/ornek/katalog/${slug}/`,{waitUntil:'load'});
await p.evaluate(()=>{document.documentElement.classList.add('v-icte');document.documentElement.style.scrollBehavior='auto';window.__adim=ms=>{document.getAnimations().forEach(a=>{try{if(a.playState!=='finished'){a.pause();a.currentTime=(a.currentTime||0)+ms}
  const e=a.effect.getComputedTiming();if(a.playState==='paused'&&e.endTime!==Infinity&&a.currentTime>=e.endTime)a.finish()}catch(x){}})}});
await p.evaluate(()=>document.fonts.ready);await p.clock.pauseAt(new Date(''+(Y?.saat||'2026-12-28T00:12:00Z').replace(':00Z',':40Z')+''));const ms=1000/FPS;
for(let i=0;i<(gl?14:30);i++){await p.clock.runFor(50);await p.evaluate(m=>__adim(m),50)}
const yol=process.env.CIK||'/home/claude/web-vitrudio-site/img/katalog', n=Math.min(sinir,Math.round(S[slug].s*FPS));
const ff=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate',FPS,'-c:v','mjpeg','-i','-','-an','-vf','scale=960:600,format=yuv420p','-c:v','libx264','-preset','veryslow','-crf','27','-profile:v','high','-tune','animation','-g','48','-movflags','+faststart',`${yol}/${slug}.mp4`],{stdio:['pipe','inherit','inherit']});
let o=-1;const t0=Date.now();
for(let i=0;i<n;i++){const t=i/FPS,k=S[slug].f(t,o);o=t;
 if(k.js&&k.js.replace(/;/g,''))await p.evaluate(k.js);if(k.m)await p.mouse.move(...k.m);if(k.y!==undefined)await p.evaluate(y=>scrollTo(0,y),k.y);
 await p.clock.runFor(ms);await p.evaluate(m=>__adim(m),ms);
 const g=await p.screenshot({type:'jpeg',quality:92,animations:'allow'});if(!ff.stdin.write(g))await new Promise(r=>ff.stdin.once('drain',r))}
ff.stdin.end();await new Promise(r=>ff.on('close',r));await b.close();console.log(slug,n,'kare',((Date.now()-t0)/1000).toFixed(0)+'sn',(fs.statSync(`${yol}/${slug}.mp4`).size/1024).toFixed(0)+'KB');
