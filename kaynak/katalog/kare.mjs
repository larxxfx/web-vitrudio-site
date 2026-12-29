// node kare.mjs <slug...>: kart görseli (1600x1000) ve üç telefon karesi
import chromium from '@sparticuz/chromium'; import {chromium as pw} from 'playwright-core';
const T={tekdal:[0,800,1500],usta:[0,560,1100],boks:[0,850,1500],virgul:[0,845,1900],dalis:[0,1900,3300],dagevi:[0,1500,2900],dondurma:[0,820,2460],kaplama:[0,760,1500],maket:[0,1740,2610],plak:[0,1560,2100],pati:[660,1560,2700],optik:[0,860,2560],seramik:[0,360,1250]};
const S={pati:[900,430],optik:[600,560]};
for(const s of process.argv.slice(2)){const gl=s=='seramik';
const b=await pw.launch({executablePath:await chromium.executablePath(),args:chromium.args.filter(x=>!/web-security|insecure-content/.test(x)).concat(gl?['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']:[]),headless:true});
const hazir=async(o,m)=>{const c=await b.newContext(o),p=await c.newPage();await p.clock.install({time:new Date('2026-12-28T00:12:00Z')});await p.goto(`http://localhost:8080/ornek/katalog/${s}/`);await p.evaluate(()=>{document.documentElement.classList.add('v-icte');document.documentElement.style.scrollBehavior='auto'});await p.evaluate(async()=>{await document.fonts.ready;await Promise.all([...document.images].filter(i=>i.loading!='lazy').map(i=>i.decode().catch(()=>{})))});await p.clock.pauseAt(new Date('2026-12-28T00:12:40Z'));if(m)await p.mouse.move(...m);await p.clock.runFor(gl?900:2200);return p};
if(!process.env.TEL){const p=await hazir({viewport:{width:1280,height:800},deviceScaleFactor:1.25},S[s]);if(s=='seramik'){await p.evaluate(()=>document.querySelector('[data-sir=kobalt]').click());await p.clock.runFor(2500)}await p.screenshot({path:`/tmp/v/${s}.png`});await p.context().close()}
const q=await hazir({viewport:{width:390,height:844},deviceScaleFactor:1.5,isMobile:true,hasTouch:true});let i=1;
for(const y of T[s]){await q.evaluate(y=>scrollTo(0,y),y);await q.clock.runFor(gl?300:1800);await q.screenshot({path:`/tmp/v/${s}-t${i++}.png`})}
await b.close();console.log(s)}
