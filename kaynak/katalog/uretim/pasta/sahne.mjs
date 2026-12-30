// 11.20, dükkân açık. Pasta iki kattan üçe çıkar, kaplama değişir, yazı yazılır, dilim açılır.
export default ({e,ara,tik})=>{
 const an=(t,o,L)=>L.map(([z,k])=>t>=z&&o<z?k:'').join(';'), kisi=n=>`(()=>{const k=document.querySelector('#kisi');k.value=${n};k.dispatchEvent(new Event('input',{bubbles:true}))})()`, sec=(a,v)=>`document.querySelector('[name=${a}][value=${v}]').click()`,
  yaz=v=>`(()=>{const k=document.querySelector('#metin');k.value=${JSON.stringify(v)};k.dispatchEvent(new Event('input',{bubbles:true}))})()`, on=m=>`['3-vanilya-meyve','3-fistik-meyve','2-cikolata-cikolata','2-cikolata-cikolata-k','2-mersin-meyve','1-mersin-meyve','2-fistik-meyve'].forEach(a=>{const i=new Image();i.src='kare/${m}'+a+'.webp';(window.__on=window.__on||[]).push(i)})`;
 const harf=(z,m)=>[...m].map((_,i)=>[z+i*.085,yaz(m.slice(0,i+1))]);
 const L=m=>[[0.02,on(m)],[.7,kisi(17)],[.8,kisi(19)],[.9,kisi(22)],[1.0,kisi(25)],[1.9,sec('kaplama','fistik')],[2.9,kisi(20)],[3.0,kisi(17)],[3.1,kisi(15)],[3.2,sec('kaplama','cikolata')],[3.3,sec('ust','cikolata')],...harf(4.0,'Nice yıllara'),[5.6,"document.querySelector('.kes').click()"]];
 return {saat:'2026-12-29T11:20:00Z', masa:{s:7.4,f:(t,o)=>({js:an(t,o,L(''))})}, tel:{s:7.4,f:(t,o)=>({js:an(t,o,L('m-'))})}, kareler:[0,900,1800], hazir:sec('kaplama','vanilya')};
};
