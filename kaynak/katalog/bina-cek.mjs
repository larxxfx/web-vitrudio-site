// Binanın kendisini saydam zeminle çeker: ana sayfadaki tanıtım ve paylaşım görseli
import fs from 'fs'; import chromium from '@sparticuz/chromium'; import {chromium as pw} from 'playwright-core';
const b=await pw.launch({executablePath:await chromium.executablePath(),args:chromium.args.filter(x=>!/web-security|insecure-content/.test(x)),headless:true});
const K={};
for(const [ad,w,h,o] of [['bina',1500,1000,1.7],['bina-dar',390,844,2.6]]){const c=await b.newContext({viewport:{width:w,height:h},deviceScaleFactor:o,reducedMotion:'reduce'});const p=await c.newPage();await p.goto('http://localhost:8080/katalog');await p.waitForTimeout(1500);
const k=await p.evaluate(()=>{for(const e of [document.documentElement,document.body,...document.querySelectorAll('main,main *')])if(!e.closest('.bn-bina'))e.style.background='transparent';document.querySelector('header.bar,.bar')?.style.setProperty('display','none');document.querySelectorAll('body>*:not(main)').forEach(e=>e.style.display='none');const r=document.querySelector('.bn-bina').getBoundingClientRect();return [r.left,r.top+scrollY,r.width,r.height]});
const X=Math.max(0,k[0]-(w>900?40:10)),Gn=Math.min(w,k[2]+(w>900?80:20));K[ad]=await p.evaluate(([X,Y,G,Yk])=>[...document.querySelectorAll('[data-bina] .bn-d[data-slug]')].map(d=>{const r=d.querySelector('a').getBoundingClientRect();return [d.dataset.slug,d.querySelector('a').getAttribute('aria-label'),...[(r.left-X)/G,(r.top+scrollY-Y)/Yk,r.width/G,r.height/Yk].map(v=>+(v*100).toFixed(2))]}),[X,k[1],Gn,k[3]]);
await p.screenshot({path:`/tmp/s/${ad}.png`,omitBackground:true,fullPage:true,clip:{x:Math.max(0,k[0]-(w>900?40:10)),y:k[1],width:Math.min(w,k[2]+(w>900?80:20)),height:k[3]}});await c.close()}
fs.writeFileSync('/tmp/s/bina.json',JSON.stringify(K));await b.close()
