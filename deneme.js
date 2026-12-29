// ?g=1440x900,390x844&p=2,3  ya da &y=0 (sayfanın başı) ; s=ölçek
setTimeout(function(){var q=new URLSearchParams(location.search),k=document.getElementById("k"),ps=(q.get("p")||"0").split(","),s=+(q.get("s")||1);
(q.get("g")||"1440x900").split(",").forEach(function(g){ps.forEach(function(p){var a=g.split("x"),f=document.createElement("iframe"),w=document.createElement("div");f.width=a[0];f.height=a[1];f.src="/"+(q.get("h")||"");w.style.cssText="flex:none;overflow:hidden;width:"+a[0]*s+"px;height:"+a[1]*s+"px";f.style.transform="scale("+s+")";f.style.transformOrigin="0 0";w.appendChild(f);k.appendChild(w);
f.onload=function(){setTimeout(function(){if(q.get("h"))return;var d=f.contentDocument,e=d.getElementById("nasil"),y=e.getBoundingClientRect().top+f.contentWindow.scrollY;f.contentWindow.scrollTo({top:q.get("y")!==null?+q.get("y"):y+(e.offsetHeight-f.clientHeight)*p/5,behavior:"instant"})},500)}})});
},3500);
