// 14.12: dükkân açık, "bugün" teslim saati çıkar
export default ({e,ara,tik})=>({saat:'2026-12-29T14:12:00Z',
 masa:{s:7,f:(t,o)=>({js:tik(t,o,[[.6,'[data-c=tel][data-p=ekran]'],[1.6,'[data-c=tel][data-p=batarya]'],[2.6,'[data-tip="batarya,o"]'],[3.5,'[data-cihaz=biz]'],[5.1,'[data-c=biz][data-p=klavye]'],[5.9,'[data-c=biz][data-p=fan]']])})},
 tel:{s:7,f:(t,o)=>({js:tik(t,o,[[.6,'[data-c=tel][data-p=ekran]'],[1.4,'[data-c=tel][data-p=arkacam]'],[4.6,'[data-cihaz=biz]'],[5.9,'[data-c=biz][data-p=klavye]']]),y:ara(t,2,2.9)*830-ara(t,4,4.7)*830})},
 kareler:[0,3560,4700], hazir:"document.querySelector('[data-c=tel][data-p=ekran]').click();document.querySelector('[data-c=tel][data-p=batarya]').click()"})
