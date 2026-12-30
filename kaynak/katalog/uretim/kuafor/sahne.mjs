// Tutam: açılışta uzun tutam kesilir, renk değişir, kısalır, yeniden uzar. saat UTC yazılır, sayfa getHours() ile okur
export default ({e,ara,tik})=>{const boy=(t,o,L)=>L.map(([z,b])=>t>=z&&o<z?`tutamBoy(${b})`:'').join(';');return {saat:'2026-12-29T11:20:00Z',
 masa:{s:7.5,f:(t,o)=>({js:tik(t,o,[[1.0,'[name=renk][value=bal]'],[2.2,'[name=renk][value=kizil]'],[4.9,'[name=renk][value=bakir]'],[5.0,'[name=islem][value=balyaj]']])+';'+boy(t,o,[[3.3,30],[5.8,58]])})},
 tel:{s:7.5,f:(t,o)=>({js:tik(t,o,[[.9,'[name=renk][value=bal]'],[2.0,'[name=renk][value=kizil]'],[4.3,'[name=renk][value=bakir]']])+';'+boy(t,o,[[3.0,30],[4.9,52]]),y:ara(t,6,7.3)*300})},
 kareler:[0,1090,2150],hazir:''}};
