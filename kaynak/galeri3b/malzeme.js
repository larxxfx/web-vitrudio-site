/* Kadife, mermer, altın ve fotoğraf malzemeleri. Işık değerleri isik.py ile önceden hesaplanan haritalardan gelir. */
import { ShaderMaterial, MeshStandardMaterial, Vector2, Vector3, Matrix4, Color, DoubleSide, FrontSide } from "three";
import { ENCOK } from "./isikler.js";

const ORTAK = `
#define PI 3.14159265
vec3 ac(vec3 a, float m){ vec3 e=a*a*m; return mix(e, vec3(dot(e,vec3(.35,.5,.15))), .30); }   // lambaların turuncusu şampanyaya çekilir
float ign(vec2 p){ return fract(52.9829189*fract(dot(p,vec2(.06711056,.00583715)))); }
float hash(vec2 p){ return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453); }`;
const SON = `
  #include <tonemapping_fragment>
  #include <colorspace_fragment>
  gl_FragColor.rgb += (ign(gl_FragCoord.xy)-.5)/255.;`;
const f = (x) => Number(x).toFixed(4);

/* Kadife: tüyün yönü ışığı böler. Bakış yatıklaştıkça tüy uçları parlar, dik bakışta kumaş koyulaşır. */
const KADIFE = `
uniform sampler2D kadife;
vec3 kadifeRenk(vec3 E, vec2 m, float NoV, vec3 oge){
  vec3 k = texture2D(kadife, m*.42).rgb, k2 = texture2D(kadife, m*.115+.37).rgb;
  float genis = .58 + .55*k2.r + .32*k.r, ince = .62 + .76*k.g;
  float ucu = pow(1.-NoV, 2.2);
  vec3 taban = vec3(.128,.0125,.030), tuy = vec3(.36,.080,.125);
  float isikli = dot(E, vec3(.3,.5,.2));
  E = E*.95/(1.+.20*E.r) + vec3(.13,.10,.09);          // salonun yumuşak dolgu ışığı
  vec3 c = taban*E*genis*ince;
  c += tuy*E*(.10 + .55*ucu)*genis*ince*ince*.62;
  c += vec3(1.,.50,.50)*E*k.b*(.05+.22*ucu)*genis;
  return c*oge;
}`;

export function duvarMat(doku, isik) {
  return new ShaderMaterial({
    side: DoubleSide,
    uniforms: { kadife: { value: doku.kadife }, isik: { value: isik.duvar } },
    vertexShader: `
      attribute float aTur, aVurgu, aNo; varying vec2 vUv, vM; varying vec3 vW, vN; varying float vT, vV;
      void main(){ vUv=uv; vT=aTur; vV=aVurgu; mat4 M=modelMatrix; 
      #ifdef USE_INSTANCING
        M = M*instanceMatrix;
      #endif
        vec4 w=M*vec4(position,1.); vW=w.xyz; vN=normalize(mat3(M)*normal); vM=vec2(uv.x*4.19+aNo*2.73, uv.y*5.); gl_Position=projectionMatrix*viewMatrix*w; }`,
    fragmentShader: `${ORTAK}${KADIFE}
      uniform sampler2D isik; varying vec2 vUv, vM; varying vec3 vW, vN; varying float vT, vV;
      void main(){
        vec2 q=clamp(vUv,vec2(.004),vec2(.996)); float t=floor(vT+.5);
        vec2 a=(q+vec2(mod(t,2.),floor(t/2.)))*.5;
        vec3 E=ac(texture2D(isik,a).rgb, ${f(ENCOK.duvar)})*(1.+vV*.35);
        vec3 V=normalize(cameraPosition-vW); float NoV=clamp(abs(dot(normalize(vN),V)),0.,1.);
        float dikis=smoothstep(0.,.006,vUv.x)*smoothstep(1.,.994,vUv.x);
        float kabar=1.-.18*exp(-min(vUv.x,1.-vUv.x)*42.);
        vec3 c=kadifeRenk(E,vM,NoV,vec3(kabar*(.35+.65*dikis)));
        gl_FragColor=vec4(c,1.); ${SON} }`
  });
}
/* Köşe ışıklı kadife: örtü, perde, puf. */
export function kumasMat(doku) {
  return new ShaderMaterial({
    side: DoubleSide, uniforms: { kadife: { value: doku.kadife } },
    vertexShader: `attribute vec3 aIsik; varying vec3 vI,vW,vN; varying vec2 vM; void main(){ vI=aIsik; vM=uv; vec4 w=modelMatrix*vec4(position,1.); vW=w.xyz; vN=normalize(mat3(modelMatrix)*normal); gl_Position=projectionMatrix*viewMatrix*w; }`,
    fragmentShader: `${ORTAK}${KADIFE} varying vec3 vI,vW,vN; varying vec2 vM;
      void main(){ vec3 V=normalize(cameraPosition-vW), N=normalize(vN); if(!gl_FrontFacing) N=-N; float NoV=clamp(dot(N,V),0.,1.);
        vec3 c=kadifeRenk(vI,vM,NoV,vec3(1.1)); gl_FragColor=vec4(c,1.); ${SON} }`
  });
}
const MERMER = `
uniform sampler2D mermer;
vec3 mermerRenk(vec2 m, out float puruz){
  vec3 t=texture2D(mermer,m).rgb; float s=clamp((t.r-.5)*2.1+.5,0.,1.);
  vec3 c=mix(vec3(.25,.188,.152),vec3(.52,.42,.345),s);
  c=mix(c,vec3(.90,.80,.68),t.g*.7); puruz=t.b; return c; }`;
/* Zemin: gerçek düzlem yansıması + cila farkı + pirinç kakma halkalar. */
export function zeminMat(doku, isik, oda) {
  return new ShaderMaterial({
    defines: { ORNEK: 12, ...(oda.kapi ? { KAPILI: 1, KAPI: oda.kapi.toFixed(1) } : {}), [oda.tip === "yuvarlak" ? "YUVARLAK" : "DIKDORTGEN"]: 1 },
    uniforms: { mermer: { value: doku.mermer }, isik: { value: oda.tip === "yuvarlak" ? isik.zemin : isik.szemin }, yansi: { value: null }, yM: { value: new Matrix4() }, R: { value: oda.R || 0 }, N: { value: oda.N || 0 }, guc: { value: 1 }, boy: { value: new Vector2(1, 1) } },
    vertexShader: `uniform mat4 yM; varying vec4 vY; varying vec3 vW; varying vec4 vL; void main(){ mat4 M=modelMatrix;
      #ifdef USE_INSTANCING
        M=M*instanceMatrix;
      #endif
        vec4 w=M*vec4(position,1.); vL=vec4(position.x,-(position.z+4.19),M[3][0],M[3][2]); vW=w.xyz; vY=yM*w; gl_Position=projectionMatrix*viewMatrix*w; }`,
    fragmentShader: `${ORTAK}${MERMER}
      uniform sampler2D isik,yansi; uniform float R,N,guc; uniform vec2 boy; varying vec4 vY,vL; varying vec3 vW;
      vec2 ust(float r,float a){ return vec2(.5+r*cos(a)/16., .5+r*sin(a)/16.); }
      void main(){
        vec2 p=vec2(vW.x,-vW.z); float r=length(p), a=atan(p.y,p.x);
        #ifdef YUVARLAK
          vec3 dis=texture2D(isik,ust(clamp(8.-(R-r),0.,7.96),a*N/12.)).rgb, ic=texture2D(isik,ust(min(r,7.9),a)).rgb;
          vec3 E=ac(mix(ic,dis,smoothstep(3.2,4.6,r)),${f(ENCOK.zemin)});
          float uz0=distance(cameraPosition,vW), pay=uz0*.0011/max(.06,(cameraPosition.y-vW.y)/uz0); float kakma=0.; kakma=max(kakma,(1.-smoothstep(.016-pay,.021+pay,abs(r-2.75)))*min(1.,.03/(pay+.01))); kakma=max(kakma,(1.-smoothstep(.024-pay,.030+pay,abs(r-(R-1.15))))*min(1.,.045/(pay+.01)));
          float dilim=N>0.?a/(2.*PI/N)+.5:0.;
          vec2 kare; float derz;
          if(r>2.75&&r<R-1.15){ float hal=floor((r-2.75)/((R-1.15-2.75)/2.)); float kay=hal*.5; float s=dilim+kay; kare=vec2(floor(s),hal+3.); float w=fract(s); derz=min(min(w,1.-w)*r*2.*PI/N, abs(r-(2.75+(R-3.9)/2.))); }
          else { float s=dilim*(r<2.75?.5:1.); kare=vec2(floor(s),r<2.75?1.:9.); float w=fract(s); derz=min(w,1.-w)*r*2.*PI/N*(r<2.75?2.:1.); }
        #else
          p=vL.xy; vec3 E=ac(texture2D(isik,p/8.38+.5).rgb,${f(ENCOK.szemin || 1)}); float uz0=distance(cameraPosition,vW), pay=uz0*.0011/max(.06,(cameraPosition.y-vW.y)/uz0);
          vec2 kn=4.19-abs(p); float dv=min(kn.x,kn.y), kakma=(1.-smoothstep(.022-pay,.028+pay,abs(dv-.95)))*min(1.,.045/(pay+.01));
          vec2 kq=dv>.95?p/1.62+.5:vec2(kn.x<kn.y?p.y:p.x,0.)/1.62; vec2 kare=floor(kq)+vec2(dv>.95?0.:kn.x<kn.y?20.*sign(p.x):50.*sign(p.y))+floor(vL.zw); vec2 w=fract(kq); float derz=min(min(w.x,1.-w.x),dv>.95?min(w.y,1.-w.y):9.)*1.62;
        #endif
        float h=hash(kare); float d=floor(h*4.)*PI*.5; vec2 m=mat2(cos(d),-sin(d),sin(d),cos(d))*p*.19+vec2(h*7.3,h*3.1);
        float puruz; vec3 alb=mermerRenk(m,puruz)*(.86+.28*hash(kare+3.));
        alb*=1.-.5*(1.-smoothstep(.002,.006+pay,derz))*min(1.,.008/(pay+.004));
        vec3 V=cameraPosition-vW; float uz=length(V); V/=uz; float NoV=clamp(V.y,0.,1.);
        vec2 y=vY.xy/vY.w; float jit=ign(gl_FragCoord.xy);
        vec3 S=vec3(0.); float top=0.;
        float yay=(.006+.030*puruz)*mix(1.,.45,clamp(uz/14.,0.,1.)), lod=.4+puruz*1.8;
        for(int i=0;i<ORNEK;i++){ float t=(float(i)+jit)/float(ORNEK)*2.-1.; float ag=exp(-t*t*2.2);
          vec2 o=vec2((hash(vec2(float(i),jit))-.5)*.32, t)*yay*vec2(boy.y/boy.x,1.)*1.6;
          S+=min(textureLod(yansi,y+o,lod).rgb,vec3(3.2))*ag; top+=ag; }
        S/=top;
        float fr=mix(.07,.78,pow(1.-NoV,3.4))*(1.-.35*puruz)*guc;
        vec3 c=alb*(E+vec3(.10,.07,.05))/PI*2.7*(1.-fr*.5)+S*fr*vec3(1.,.95,.9);
        #ifdef YUVARLAK
          float k1=exp(-max(R-.05-r,0.)*(5.+9.*NoV)), k2=r>1.5?exp(-max(r-1.5,0.)*(5.+9.*NoV)):0.; 
          #ifdef KAPILI
            float kq2=abs(fract((a+PI*.5)/(2.*PI)*KAPI+.5)-.5)*2.*PI/KAPI*r; k1*=smoothstep(1.2,1.5,kq2);   // açık kapıda ışık şeridi yok
          #endif
          c+=vec3(1.,.80,.58)*(k1*.75+k2*.6)*(.35+.65*fr)*guc;   // yere yakın ışık şeritlerinin parlaması
        #else
          float on=p.y<0.&&abs(p.x)<1.4?9.:kn.y, k1=exp(-max(min(kn.x,on)-.05,0.)*(5.+9.*NoV)); c+=vec3(1.,.80,.58)*k1*.75*(.35+.65*fr)*guc;
        #endif
        vec3 altin=vec3(.93,.72,.46); c=mix(c,altin*(S*.55+E*.16+.045),kakma);
        gl_FragColor=vec4(c,1.); ${SON} }`
  });
}
/* Sıva ve tavan: düz renk x ışık haritası (üstten görünüş). */
export function tavanMat(isik, oda, kubbe) {
  return new ShaderMaterial({
    side: DoubleSide, uniforms: { isik: { value: oda.tip === "kare" ? (kubbe ? isik.shavuz : isik.stavan) : kubbe ? isik.kubbe : isik.tavan }, R: { value: oda.R }, N: { value: oda.N } },
    vertexShader: `varying vec3 vW; varying vec2 vU; void main(){ mat4 M=modelMatrix;
      #ifdef USE_INSTANCING
        M=M*instanceMatrix;
      #endif
        vec4 w=M*vec4(position,1.); vW=w.xyz; vU=${oda.tip === "kare" ? `vec2(position.x,-(position.z+4.19))/${kubbe ? "5.7" : "8.38"}+.5` : "uv"}; gl_Position=projectionMatrix*viewMatrix*w; }`,
    fragmentShader: `${ORTAK} uniform sampler2D isik; uniform float R,N; varying vec3 vW; varying vec2 vU;
      void main(){ ${oda.tip === "kare" ? `vec3 E=ac(texture2D(isik,vU).rgb,${f((kubbe ? ENCOK.shavuz : ENCOK.stavan) || 1)}); vec3 alb=vec3(.44,.315,.225);` : kubbe ? `vec3 E=ac(texture2D(isik,vU).rgb,${f(ENCOK.kubbe)}); vec3 alb=vec3(.40,.275,.195);` : `
        vec2 p=vec2(vW.x,-vW.z); float r=length(p), a=atan(p.y,p.x)*N/12.; r=clamp(8.-(R-r),5.40,7.96);
        vec3 E=ac(texture2D(isik,vec2(.5+r*cos(a)/16.,.5+r*sin(a)/16.)).rgb,${f(ENCOK.tavan)}); vec3 alb=vec3(.44,.315,.225);`}
        gl_FragColor=vec4(alb*E/PI*2.1,1.); ${SON} }`
  });
}
/* Duvardaki altın harfler. */
export function yaziMat(doku) {
  return new ShaderMaterial({
    transparent: true, depthWrite: false, uniforms: { yazi: { value: doku } },
    vertexShader: `varying vec2 vU; varying vec3 vW; void main(){ vU=uv; vec4 w=modelMatrix*vec4(position,1.); vW=w.xyz; gl_Position=projectionMatrix*viewMatrix*w; }`,
    fragmentShader: `${ORTAK} uniform sampler2D yazi; varying vec2 vU; varying vec3 vW;
      void main(){ float a=texture2D(yazi,vU).a; if(a<.01) discard; float y=(vW.y-4.)/.34; gl_FragColor=vec4(mix(vec3(.46,.29,.13),vec3(.98,.72,.42),clamp(y,0.,1.)),a); ${SON} }`
  });
}
/* Altın: ortam yansıması + eserin üstündeki lambadan gelen gerçek yönlü ışık (aLamba: lambanın dünya konumu). */
export function altinMat(renk, puruz, cevre) {
  const m = new MeshStandardMaterial({ color: new Color(renk), metalness: 1, roughness: puruz, envMap: cevre, envMapIntensity: 1.25, side: FrontSide });
  m.onBeforeCompile = (s) => {
    s.vertexShader = s.vertexShader.replace("#include <common>", "#include <common>\nattribute vec4 aLamba; varying vec4 vLamba; varying vec3 vDunya;")
      .replace("#include <project_vertex>", "#include <project_vertex>\nvLamba=aLamba; vDunya=(modelMatrix*vec4(transformed,1.)).xyz;");
    s.fragmentShader = s.fragmentShader.replace("#include <common>", "#include <common>\nvarying vec4 vLamba; varying vec3 vDunya;")
      .replace("#include <roughnessmap_fragment>", "#include <roughnessmap_fragment>\nroughnessFactor*=.95+.10*fract(sin(dot(floor(vDunya*vec3(140.,700.,140.)),vec3(12.9,78.2,37.7)))*4375.5);")
      .replace("#include <lights_fragment_begin>", `#include <lights_fragment_begin>
        if(vLamba.w>0.){ vec3 l=vLamba.xyz-vDunya; float d2=max(dot(l,l),.02); IncidentLight il; il.color=vec3(1.,.84,.64)*vLamba.w/d2; il.visible=true; il.direction=normalize((viewMatrix*vec4(l,0.)).xyz);
          RE_Direct(il,geometryPosition,geometryNormal,geometryViewDir,geometryClearcoatNormal,material,reflectedLight); }`);
  };
  return m;
}
/* Kaide mermeri: ışık haritası üst yüzde, yanlarda alttaki şerit ışığın sönümü. */
export function kaideMat(doku, isik, cevre, yaricap, tepe) {
  const m = new MeshStandardMaterial({ color: 0xffffff, metalness: 0, roughness: .22, envMap: cevre, envMapIntensity: 1 });
  m.onBeforeCompile = (s) => {
    s.uniforms.mermer = { value: doku.mermer }; s.uniforms.kIsik = { value: isik.kaide };
    s.vertexShader = s.vertexShader.replace("#include <common>", "#include <common>\nvarying vec3 vDunya, vDN;").replace("#include <project_vertex>", "#include <project_vertex>\nvDunya=(modelMatrix*vec4(transformed,1.)).xyz; vDN=normalize(mat3(modelMatrix)*normal);");
    s.fragmentShader = s.fragmentShader.replace("#include <common>", `#include <common>\nvarying vec3 vDunya, vDN; uniform sampler2D kIsik;\n${MERMER}\nvec3 kE;`)
      .replace("#include <map_fragment>", `float kp; bool ustu=vDN.y>.6; float aci=atan(vDunya.z,vDunya.x);
        diffuseColor.rgb=mermerRenk(ustu?vDunya.xz*.23+.31:vec2(aci*${f(yaricap)}*.23,vDunya.y*.23+.6),kp)*1.25;
        vec3 kt=texture2D(kIsik,vec2(.5+vDunya.x/${f(yaricap * 2)},.5-vDunya.z/${f(yaricap * 2)})).rgb;
        kE=ustu?mix(vec3(dot(kt*kt,vec3(.35,.5,.15))),kt*kt,.7)*${f(ENCOK.kaide)}:vec3(1.,.82,.64)*(.34+.42*smoothstep(0.,${f(tepe)},vDunya.y)+1.9*exp(-max(vDunya.y-.07,0.)*13.));`)
      .replace("#include <lights_fragment_end>", "#include <lights_fragment_end>\nreflectedLight.directDiffuse=vec3(0.); reflectedLight.indirectDiffuse=kE*BRDF_Lambert(material.diffuseColor)*2.1;");
  };
  return m;
}
/* Eser: fotoğrafın rengi bozulmaz; yalnızca lambadan aşağı doğru hafifçe söner. */
export function eserMat(oran, cerceveOran, butun) {
  const u = { harita: { value: null }, oran: { value: oran }, cer: { value: cerceveOran }, acilma: { value: 0 }, vurgu: { value: 0 }, butun: { value: butun ? 1 : 0 } };
  return new ShaderMaterial({
    uniforms: u, toneMapped: false,
    vertexShader: `varying vec2 vUv; varying vec3 vW,vN; void main(){ vUv=uv; vec4 w=modelMatrix*vec4(position,1.); vW=w.xyz; vN=normalize(mat3(modelMatrix)*normal); gl_Position=projectionMatrix*viewMatrix*w; }`,
    fragmentShader: `${ORTAK} uniform sampler2D harita; uniform float oran,cer,acilma,vurgu,butun; varying vec2 vUv; varying vec3 vW,vN;
      void main(){ float k=oran/cer; vec2 o=vec2(1.); bool sig=butun>.5||k>1.28||k<.78;
        if(sig) o=k>1.?vec2(1.,k):vec2(1./k,1.); else o=k>1.?vec2(1./k,1.):vec2(1.,k);
        vec2 q=(vUv-.5)*o+.5; vec2 kn=step(vec2(0.),q)*step(q,vec2(1.)); float ic=kn.x*kn.y;
        vec3 c=mix(vec3(.018,.009,.010), texture2D(harita,q).rgb, ic*acilma);
        float yakin=1.-vUv.y; float g=mix(1.10,.70,smoothstep(0.,1.,yakin))*(1.-.10*pow(abs(vUv.x-.5)*2.,3.));
        c*=g*(1.+.12*vurgu)*vec3(1.,.972,.935);
        vec2 kk=min(vUv,1.-vUv)*vec2(cer,1.); c*=.55+.45*smoothstep(0.,.018,min(kk.x,kk.y));
        vec3 V=normalize(cameraPosition-vW); float fr=pow(1.-clamp(dot(vN,V),0.,1.),5.); c+=vec3(.10,.055,.035)*fr;
        gl_FragColor=vec4(c,1.); #include <colorspace_fragment>
        gl_FragColor.rgb+=(ign(gl_FragCoord.xy)-.5)/255.; }`.replace("; #include", ";\n#include")
  });
}
