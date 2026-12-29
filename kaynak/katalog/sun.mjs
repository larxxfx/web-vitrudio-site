// yerel sunucu: Cloudflare gibi uzantısız adres + _headers kuralları
import http from 'http'; import fs from 'fs'; import path from 'path';
const kok=process.argv[2]||'/home/claude/web-vitrudio-site', port=+(process.argv[3]||8080);
const T={html:'text/html; charset=utf-8',css:'text/css',js:'text/javascript',mjs:'text/javascript',webp:'image/webp',avif:'image/avif',jpg:'image/jpeg',png:'image/png',svg:'image/svg+xml',woff2:'font/woff2',mp4:'video/mp4',webm:'video/webm',glb:'model/gltf-binary',json:'application/json',xml:'text/xml',txt:'text/plain'};
function kurallar(){const s=fs.readFileSync(kok+'/_headers','utf8').split('\n');const r=[];let c;for(const l of s){if(!l.trim()||l.trim()[0]=='#')continue;if(!/^\s/.test(l)){c={y:l.trim(),h:[]};r.push(c)}else c.h.push(l.trim())}return r}
http.createServer((q,a)=>{let y=decodeURIComponent(q.url.split('?')[0]);let f=path.join(kok,y);
 if(!f.startsWith(kok)){a.writeHead(403);return a.end()}
 if(fs.existsSync(f)&&fs.statSync(f).isDirectory()&&fs.existsSync(path.join(f,'index.html')))f=path.join(f,'index.html'); if((!fs.existsSync(f)||fs.statSync(f).isDirectory())&&fs.existsSync(f.replace(/[/]$/,'')+'.html'))f=f.replace(/[/]$/,'')+'.html'; if(fs.existsSync(f)&&fs.statSync(f).isDirectory())f=f+'/__yok';
 const h={};for(const k of kurallar()){const re=new RegExp('^'+k.y.replace(/[.+?^${}()|[\]\\]/g,'\\$&').replace(/\*/g,'.*')+'$');if(re.test(y))for(const l of k.h){if(l[0]=='!'){delete h[l.slice(1).trim().toLowerCase()];continue}const i=l.indexOf(':'),n=l.slice(0,i).trim().toLowerCase(),v=l.slice(i+1).trim();h[n]=h[n]?h[n]+', '+v:v}}
 delete h['strict-transport-security'];if(h['content-security-policy'])h['content-security-policy']=h['content-security-policy'].replace(/;?\s*upgrade-insecure-requests/g,'');
 let kod=200;if(!fs.existsSync(f)){f=kok+'/404.html';kod=404}
 const st=fs.statSync(f);h['content-type']=T[f.split('.').pop()]||'application/octet-stream';h['accept-ranges']='bytes';
 const r=/bytes=(\d*)-(\d*)/.exec(q.headers.range||'');if(r&&kod==200){const b=+r[1]||0,e=r[2]?+r[2]:st.size-1;h['content-range']=`bytes ${b}-${e}/${st.size}`;h['content-length']=e-b+1;a.writeHead(206,h);return fs.createReadStream(f,{start:b,end:e}).pipe(a)}
 h['content-length']=st.size;a.writeHead(kod,h);fs.createReadStream(f).pipe(a)}).listen(port,()=>console.log('hazır',port));
