// Kaydırır: saat döner, kapağı açılır, parçalar mindere dizilir, yeniden toplanır
export default ({e,ara})=>{
 const yol='(()=>{const k=document.querySelector("[data-film]");return k.offsetHeight-document.querySelector(".fl-ic").clientHeight})()';
 const git=(t,son)=>`scrollTo(0,${yol}*${((son/5)*Math.min(1,Math.max(0,(t-.5)/6.4))).toFixed(5)})`;
 return {saat:'2026-12-29T14:12:00Z',masa:{s:7.5,f:t=>({js:git(t,4.55)})},tel:{s:7.5,f:t=>({js:git(t,4.55)})},kareler:[0,2370,5200],
  hazir:'new Promise(r=>{const b=Date.now();(function k(){document.querySelector("[data-film][data-indi]")||Date.now()-b>20000?r():setTimeout(k,100)})()})'};
};
