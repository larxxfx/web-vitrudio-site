// node denet.mjs <mod> <en> <boy> [T,T..]: film duraklarını ya da tam sayfayı çeker -> /tmp/sa/s-*.png
import {createRequire} from 'module'; const rq=createRequire('/root/is/x.js'); const chromium=(await import('/root/is/node_modules/@sparticuz/chromium/build/index.js')).default; const {chromium:pw}=rq('playwright-core');
const [mod,w,h,Ts='0,1,2,3,4,5']=process.argv.slice(2); const W=+w,H=+h;
const b=await pw.launch({executablePath:await chromium.executablePath(),args:chromium.args.filter(x=>!/web-security|insecure-content/.test(x)),headless:true});
const c=await b.newContext({viewport:{width:W,height:H},isMobile:W<700,hasTouch:W<1000,reducedMotion:mod=='az'?'reduce':'no-preference',javaScriptEnabled:mod!='js0',deviceScaleFactor:W<700?2:1});
const p=await c.newPage(); p.on('console',m=>m.type()=='error'&&console.log('KONSOL',m.text().slice(0,200))); p.on('pageerror',x=>console.log('HATA',x.message));
await p.goto('http://localhost:8080/ornek/katalog/saat/',{waitUntil:'load'}); await p.waitForTimeout(800);
if(mod=='film'){ await p.waitForSelector('[data-indi]',{state:'attached',timeout:20000}).catch(()=>console.log('paket inmedi'));
 for(const t of Ts.split(',').map(Number)){ await p.evaluate(t=>{const k=document.querySelector('[data-film]'),y=k.offsetHeight-document.querySelector('.fl-ic').clientHeight;const i=Math.floor(t),q=t==i?t:i+.14+(t-i)*.72;document.documentElement.style.scrollBehavior='auto';scrollTo(0,y*q/5)},t); await p.waitForTimeout(1500); await p.screenshot({path:`/tmp/sa/s-${W}-${t}.png`}); } }
else { const H2=await p.evaluate(()=>[document.documentElement.scrollWidth-innerWidth,document.documentElement.scrollHeight]); console.log('taşma',H2); for(let y=0;y<H2[1];y+=600){await p.evaluate(y=>scrollTo(0,y),y).catch(()=>{});await p.waitForTimeout(80)} 
 if(mod=='alt'){ await p.evaluate(()=>{document.querySelector('[data-film]').style.display='none';scrollTo(0,0)}); await p.waitForTimeout(400);} await p.screenshot({path:`/tmp/sa/${mod}-${W}.png`,fullPage:true}); }
await b.close();
