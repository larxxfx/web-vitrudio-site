// Koltuğu çevirir, ustayı değiştirir, işi ve saati seçer, fiyata iner
export default ({e,ara,tik})=>{
 const cevir=(t,a,b,d)=>t>=a&&t<=b+.06?`koltukCevir(${(4+36*ara(t,a,b)*d).toFixed(2)})`:'';
 const f=(son)=>(t,o)=>({js:[cevir(t,.7,2.2,-1),tik(t,o,[[2.7,'.ustalar button:nth-child(2)'],[4.3,'.isler button:nth-child(3)']])].filter(Boolean).join(';'),y:ara(t,son[0],son[1])*son[2]});
 return {saat:'2026-12-29T10:12:00Z',masa:{s:7,f:f([5.6,6.8,0])},tel:{s:7,f:f([4.9,5.9,330])},kareler:[0,560,1330]};
};
