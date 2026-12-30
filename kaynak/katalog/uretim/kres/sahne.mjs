// Atölye saatinden akşama, sonra sabahtan yine atölyeye; video döngüsü ek yeri belli olmadan döner
export default ({e,ara})=>{
 const git=t=>`(()=>{const c=document.querySelector('#gunes');const v=Math.round(${(t<.7?14:t<5.4?14+42*(t-.7)/4.7:t<5.7?56:2+12*Math.min(1,(t-5.7)/1.5)).toFixed(3)});if(+c.value!==v){c.value=v;c.dispatchEvent(new Event('input',{bubbles:true}))}})()`;
 return {saat:'2026-12-30T09:10:00Z',masa:{s:7.5,f:t=>({js:git(t)})},tel:{s:7.5,f:t=>({js:git(t)})},kareler:[0,820,1700],kart:"document.querySelectorAll('.saatler button')[3].click()",
  hazir:"(document.querySelector('[data-simdi]').hidden=true,document.querySelectorAll('.saatler button')[1].click(),new Promise(r=>{const b=Date.now();(function k(){document.querySelector('[data-film][data-indi]')||Date.now()-b>20000?setTimeout(r,900):setTimeout(k,100)})()}))"};
};
