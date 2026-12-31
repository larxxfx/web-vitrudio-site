// saat UTC yazılır, sayfa getHours() ile okur
const yol=(t,N)=>{for(let i=1;i<N.length;i++)if(t<=N[i][0]){const [a,x,y]=N[i-1],[b,X,Y]=N[i];let u=(t-a)/(b-a);u=u*u*(3-2*u);return [x+(X-x)*u,y+(Y-y)*u]}return N[N.length-1].slice(1)};
export default ({e,ara,tik})=>({saat:'2026-12-29T14:12:00Z',
 masa:{s:7.5,f:(t,o)=>({m:t<.35?undefined:yol(t,[[0,985,300],[.35,985,300],[1.5,700,190],[1.9,690,180],[2.9,905,185],[3.3,905,185],[4.2,790,585],[4.5,790,585],[5.1,560,590],[5.7,985,555],[7.5,1010,520]]),
  js:tik(t,o,[[4.75,'.kalem-d'],[5.85,'.kareler button:nth-child(29)']])})},
 tel:{s:7.5,f:(t,o)=>({js:`window.buyutec&&buyutec(${(()=>{const [x,y]=yol(t,[[0,195,150],[.6,195,150],[1.6,75,175],[2,75,175],[3.1,320,215],[3.5,320,215],[4.4,195,240],[4.9,195,240],[7.5,195,420]]);return x.toFixed(1)+','+y.toFixed(1)})()});`+tik(t,o,[[3.95,'[data-x-yok]']]).replace(/document.querySelector\("\[data-x-yok\]"\).click\(\)/,''),y:ara(t,5,6.8)*330})},
 kareler:[0,1110,1715],fare:[985,300],hazir:''});
