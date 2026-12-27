// cerceve.html#390x780:journal.html,390x780:journal/x.html
onload=()=>{decodeURIComponent(location.hash.slice(1)).split(",").forEach(x=>{const m=x.match(/^(\d+)x(\d+):(.*)$/);if(!m)return;const f=document.createElement("iframe");f.width=m[1];f.height=m[2];f.src=m[3];f.title=m[3];document.body.append(f)})}
