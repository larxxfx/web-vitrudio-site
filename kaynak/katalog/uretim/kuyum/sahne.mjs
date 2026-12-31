// Alyans döner, mühür yüzüğe geçilir, roze olur, çekiçli alyansla biter
export default ({e,tik})=>{
 const sec=(a,v)=>`document.querySelector('[name=${a}][value="${v}"]').click()`;
 const don=(t,o)=>`(()=>{const y=document.querySelector('.yuzuk'),k=Math.floor(${(t*7).toFixed(3)}),e=Math.floor(${(o*7).toFixed(3)});for(let i=e;i<k;i++)y.dispatchEvent(new KeyboardEvent('keydown',{key:'ArrowRight',bubbles:true}))})()`;
 const f=(t,o)=>({js:[don(t,o),t>=2.4&&o<2.4?sec('model','sovalye'):'',t>=4.0&&o<4.0?sec('renk','roze'):'',t>=5.1&&o<5.1?sec('model','cekic'):'',t>=5.6&&o<5.6?sec('renk','sari'):'',t>=6.2&&o<6.2?sec('ayar','750'):''].join(';')});
 return {saat:'2026-12-30T11:10:00Z',masa:{s:7.4,f},tel:{s:7.4,f},kareler:[0,800,1650],kart:"document.querySelector('.cevir').style.opacity=0",
  hazir:"new Promise(r=>{document.querySelector('.cevir').style.opacity=0;const g=m=>document.querySelector('[name=model][value='+m+']').click();g('sovalye');setTimeout(()=>g('cekic'),900);setTimeout(()=>g('alyans'),1800);setTimeout(r,3200)})"};
};
