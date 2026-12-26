// Cam küre: içinde şeftali ve turkuaz duman dönen, tek bir parça gölgelendiriciyle çizilen hacim.
window.kureKur = function (tuval, sakin) {
  "use strict";
  var g = tuval.getContext("webgl", { alpha: true, premultipliedAlpha: true, antialias: false, powerPreference: "low-power" });
  if (!g) return null;
  var VS = "attribute vec2 p;varying vec2 v;void main(){v=p;gl_Position=vec4(p,0.,1.);}";
  var FS = ["precision highp float;varying vec2 v;uniform float t,dag,ses;uniform vec2 im;",
    "float h(vec3 p){p=fract(p*.3183099+.1);p*=17.;return fract(p.x*p.y*p.z*(p.x+p.y+p.z));}",
    "float n(vec3 x){vec3 i=floor(x),f=fract(x);f=f*f*(3.-2.*f);return mix(mix(mix(h(i),h(i+vec3(1,0,0)),f.x),mix(h(i+vec3(0,1,0)),h(i+vec3(1,1,0)),f.x),f.y),mix(mix(h(i+vec3(0,0,1)),h(i+vec3(1,0,1)),f.x),mix(h(i+vec3(0,1,1)),h(i+vec3(1,1,1)),f.x),f.y),f.z);}",
    "float fb(vec3 p){float a=.5,s=0.;for(int i=0;i<3;i++){s+=a*n(p);p=p*2.03+vec3(1.7,-2.3,3.1);a*=.5;}return s;}",
    "mat2 r2(float a){float c=cos(a),s=sin(a);return mat2(c,-s,s,c);}",
    "void main(){vec2 p=v*1.5;float R=1.+.008*sin(t*1.3)+.012*ses*sin(t*9.);float r2_=dot(p,p),d=sqrt(r2_);vec3 col=vec3(0);float al=0.;",
    "vec3 sef=vec3(1.,.55,.32),tur=vec3(.22,.86,.80),ley=vec3(.42,.42,.95);",
    // duman hacmi: küre içinde, dağılınca dışarı taşar
    "float RR=mix(R*.97,1.46,dag);if(d<RR){float z0=sqrt(max(0.,RR*RR-r2_));vec3 nn=normalize(vec3(p,sqrt(max(.0,R*R-r2_))+.001));vec3 rd=normalize(vec3(-nn.xy*.30*(1.-dag),-1.));",
    "vec3 q=vec3(p,z0);float st=2.*z0/16.;float T=1.;vec3 ac=vec3(0);",
    "for(int i=0;i<16;i++){vec3 w=q;w.xz*=r2(t*.16+im.x*.8);w.yz*=r2(-t*.07+im.y*.6);float rr=length(w)/RR;w.xy*=r2(1.6*(1.-rr)+t*.1);vec3 u=w*1.7;float f=fb(u+vec3(0.,-t*.12,t*.05)+1.3*fb(u*1.1+t*.06));float f2=fb(u*1.25+vec3(4.2,t*.1,-2.)+1.1*f);",
    "float kab=smoothstep(1.,.45,rr);float de=smoothstep(.47,.83,f+.10*ses)*kab*mix(1.,.36,dag);float ta=smoothstep(.40,.62,f2+.22*w.x);vec3 c=mix(tur,sef,ta);c=mix(c,ley,.28*smoothstep(.2,.9,-w.y+.2));",
    "float isik=.45+.85*smoothstep(-.6,1.,dot(normalize(w+.001),normalize(vec3(-.4,.7,.6))));float a=1.-exp(-de*st*6.5);ac+=T*a*c*isik;T*=1.-a;q+=rd*st;}",
    "col+=ac*1.25;al=max(al,(1.-T));}",
    // cam yüzey
    "if(d<R){float z=sqrt(R*R-r2_);vec3 nn=vec3(p,z)/R;float fr=pow(1.-nn.z,3.2);float k=1.-.85*dag;",
    "vec3 iri=.5+.5*cos(6.283*(vec3(.0,.33,.67)+fr*.55+nn.y*.18+.05*t));vec3 cam=mix(vec3(.70,.82,1.),iri,.35);",
    "vec3 rf=reflect(vec3(0,0,-1),nn);vec2 pq=(nn.xy-vec2(-.40,.50))*mat2(.86,-.51,.51,.86);float pen=smoothstep(.085,.0,abs(pq.x)-.125)*smoothstep(.085,.0,abs(pq.y)-.085);pen*=.55+.45*smoothstep(-.12,.12,pq.y);vec2 p2=nn.xy-vec2(.52,-.56);float nok=exp(-dot(p2,p2)*180.);",
    "float alt=smoothstep(.25,.0,abs(length(nn.xy-vec2(.16,-.20))-.70))*smoothstep(.1,-.7,nn.y);float ust=smoothstep(.75,1.,nn.y)*.35;",
    "col+=k*(cam*fr*.95+vec3(1.)*(pen*.62+nok*.5)+vec3(1.,.78,.55)*alt*.22+cam*ust*.25);al=max(al,k*(fr*.8+pen*.55+nok*.5+alt*.16+.06));col*=1.-.0*al;",
    "float ke=smoothstep(R+.004,R-.012,d);col*=ke;al*=mix(ke,1.,dag);}",
    "float ha=exp(-max(0.,d-R)*7.)*smoothstep(R-.02,R,d)*(1.-smoothstep(1.2,1.48,d))*(.16+.2*ses);col+=mix(tur,sef,.5+.5*sin(atan(p.y,p.x)+t*.3))*ha*(1.-dag);al=max(al,ha*.5);",
    "col=1.-exp(-col*1.35);gl_FragColor=vec4(col*1.,clamp(max(al,max(col.r,max(col.g,col.b))),0.,1.));}"].join("\n");
  function der(tip, kod) { var s = g.createShader(tip); g.shaderSource(s, kod); g.compileShader(s); if (!g.getShaderParameter(s, g.COMPILE_STATUS)) throw new Error(g.getShaderInfoLog(s)); return s; }
  var U = {};
  function kur() {
    var pr = g.createProgram(); g.attachShader(pr, der(g.VERTEX_SHADER, VS)); g.attachShader(pr, der(g.FRAGMENT_SHADER, FS)); g.linkProgram(pr);
    if (!g.getProgramParameter(pr, g.LINK_STATUS)) throw new Error("bağlanamadı");
    g.useProgram(pr); g.bindBuffer(g.ARRAY_BUFFER, g.createBuffer()); g.bufferData(g.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), g.STATIC_DRAW);
    var a = g.getAttribLocation(pr, "p"); g.enableVertexAttribArray(a); g.vertexAttribPointer(a, 2, g.FLOAT, false, 0, 0);
    ["t", "dag", "ses", "im"].forEach(function (n) { U[n] = g.getUniformLocation(pr, n); });
  }
  try { kur(); } catch (e) { console.error("Küre çizilemedi:", e.message); return null; }
  var d = { dag: 0, dagH: 0, ses: 0, sesH: 0, x: 0, y: 0, hx: 0, hy: 0 }, T = 3, son = 0, acik = false, id = 0, olcek = 1, yavas = 0, sayi = 0;
  function boy() { var q = Math.round(olcek * Math.min(640, tuval.clientWidth * Math.min(1.6, devicePixelRatio || 1))); if (q && tuval.width !== q) { tuval.width = tuval.height = q; g.viewport(0, 0, q, q); } }
  function ciz(t) {
    id = 0; var ara = son ? t - son : 16, dt = Math.min(.05, ara / 1000); son = t;
    // Yavaş cihazda çözünürlük kendiliğinden düşer
    if (ara < 400) { yavas += ara; if (++sayi === 30) { if (yavas / 30 > 26 && olcek > .5) olcek -= .18; yavas = sayi = 0; } }
    T += dt * (sakin ? 0 : 1); boy();
    d.dag += (d.dagH - d.dag) * Math.min(1, dt * (d.dagH > d.dag ? 7 : 2.3)); d.ses += (d.sesH - d.ses) * Math.min(1, dt * 5); d.x += (d.hx - d.x) * Math.min(1, dt * 3); d.y += (d.hy - d.y) * Math.min(1, dt * 3);
    g.uniform1f(U.t, T); g.uniform1f(U.dag, d.dag); g.uniform1f(U.ses, d.ses); g.uniform2f(U.im, d.x, d.y); g.drawArrays(g.TRIANGLES, 0, 3);
    if (acik && !sakin) id = requestAnimationFrame(ciz);
  }
  var kayip = false;
  tuval.addEventListener("webglcontextlost", function (e) { e.preventDefault(); kayip = true; if (id) cancelAnimationFrame(id); id = 0; });
  tuval.addEventListener("webglcontextrestored", function () { kayip = false; try { kur(); } catch (e) { return; } g.viewport(0, 0, tuval.width, tuval.height); if (acik) id = requestAnimationFrame(ciz); });
  return {
    calis: function (e) { acik = e; if (e && !id && !kayip) son = 0; if (e && !id && !kayip) id = requestAnimationFrame(ciz); },
    dagil: function () { if (sakin) return; d.dagH = 1; setTimeout(function () { d.dagH = 0; }, 620); },
    konus: function (e) { d.sesH = e ? 1 : 0; }, bak: function (x, y) { d.hx = x; d.hy = y; }
  };
};
