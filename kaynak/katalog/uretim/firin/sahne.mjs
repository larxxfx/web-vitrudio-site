// Kaydırır: hamur kabarır, çizilir, pişer, gün ağarır, somun kesilir
export default ({e,ara})=>{
 const yol='(()=>{const k=document.querySelector("[data-film]");return k.offsetHeight-document.querySelector(".fl-ic").clientHeight})()';
 const git=(t,son)=>`scrollTo(0,${yol}*${((son/5)*Math.min(1,Math.max(0,(t-.5)/6.4))).toFixed(5)})`;
 return {saat:'2026-12-30T09:10:00Z',masa:{s:7.5,f:t=>({js:git(t,5)})},tel:{s:7.5,f:t=>({js:git(t,5)})},kareler:[0,2370,5200],
  hazir:'new Promise(r=>{const b=Date.now();(function k(){document.querySelector("[data-film][data-indi]")||Date.now()-b>20000?r():setTimeout(k,100)})()})'};
};
