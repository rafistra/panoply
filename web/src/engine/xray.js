import * as THREE from 'three';
import {org,u_kotor} from '../state.js';
import {renderer,scene,camera,kunci} from './base.js';

// ==== tembus pandang dan sorotan, untuk halaman Jelajahi ====
// Bahannya sendiri tidak dibuat bening, karena sisi dalam dan bagian belakangnya akan ikut terlihat. Adegannya digambar dua kali, lengkap (A) dan dengan lapisan
// luar dilepas (B), lalu keduanya dicampur di layar. Sorotan memakai gambar ketiga: topeng merah untuk bagian yang dipilih, hijau untuk yang sebelumnya.
// Hanya petak yang terlihat yang digambar, supaya hemat memori
const LAMA=.5,halusX=x=>x*x*(3-2*x),merah=new THREE.Color(1,0,0),hijau=new THREE.Color(0,1,0),hitam=new THREE.Color(0,0,0);
const matX=[hitam,merah,hijau].map(color=>new THREE.MeshBasicMaterial({color,side:THREE.DoubleSide,toneMapped:false}));
let RT=null,ukX='',siapO=null,siapX=false,nomorX=0,antreX=[],jalaX=null,jalaO=null;
// T: seberapa pekat lapisan luar. s: pindah dari lapisan lama ke yang baru. g: kuatnya sorotan. m: pindah dari sorotan lama ke yang baru
const KX={T:1,s:1,g:0,m:1},M0={...KX},M1={...KX};let wX=1,kini=null,lalu=null,pilih=null,pilih0=null;
const bidang=new THREE.Mesh(new THREE.PlaneGeometry(2,2),new THREE.ShaderMaterial({depthTest:false,depthWrite:false,blending:THREE.NoBlending,transparent:true,toneMapped:false,
  uniforms:{a:{value:null},b:{value:null},c:{value:null},k:{value:null},T:{value:1},s:{value:1},g:{value:0},m:{value:1}},vertexShader:'varying vec2 u;void main(){u=uv;gl_Position=vec4(position.xy,0.,1.);}',
  fragmentShader:`varying vec2 u;uniform sampler2D a,b,c,k;uniform float T,s,g,m;
void main(){vec4 x=vec4(0.);if(T>0.)x+=texture2D(a,u)*T;if(T<1.)x+=(s<1.?mix(texture2D(b,u),texture2D(c,u),s):texture2D(c,u))*(1.-T);
if(g>0.){vec2 q=texture2D(k,u).rg;float w=clamp(q.r*m+q.g*(1.-m),0.,1.);vec4 y=vec4(vec3(dot(x.rgb,vec3(.3,.59,.11))*.45)+vec3(.84,.76,.59)*.62*x.a,x.a)*.5;x=mix(x,y,g*(1.-w));}
gl_FragColor=x;}`})),panggungX=new THREE.Scene(),kamX=new THREE.OrthographicCamera(-1,1,1,-1,0,1);bidang.frustumCulled=false;panggungX.add(bidang);

const petakX=()=>{const r=document.getElementById('bkF')?.getBoundingClientRect(),W=innerWidth,H=innerHeight;if(!r||r.width<8||r.height<8)return[0,0,W,H];const l=Math.max(0,Math.floor(r.left)),t=Math.max(0,Math.floor(r.top));return[l,t,Math.min(W,Math.ceil(r.right))-l,Math.min(H,Math.ceil(r.bottom))-t]};
// a, b, c digambar dengan pengaturan warna yang sama seperti layar. isXRRenderTarget adalah tanda Three.js untuk itu; tanpa tanda itu Three.js memakai pengaturan lain dan semua
// program bahan harus disusun dua kali, yang membekukan layar lebih dari satu detik. internalFormat mencegah kartu grafis mengubah warnanya sekali lagi
function siapkanRT(w,h){const pr=renderer.getPixelRatio(),W=Math.round(w*pr),H=Math.round(h*pr),k=W+'x'+H;if(!RT){const o={samples:pr>1.4?2:4},layarX=()=>{const r=new THREE.WebGLRenderTarget(W,H,{...o,colorSpace:THREE.SRGBColorSpace,internalFormat:'RGBA8'});r.isXRRenderTarget=true;return r};RT={a:layarX(),b:layarX(),c:layarX(),k:new THREE.WebGLRenderTarget(W,H,o)}}else if(k!==ukX)for(const n in RT)RT[n].setSize(W,H);ukX=k}
const jala=()=>{if(jalaO!==org){jalaO=org;jalaX=[];org.g.traverse(n=>{if(n.isMesh)jalaX.push(n)})}return jalaX};
/** menjalankan f dengan lapisan luar L dilepas, lalu mengembalikan semuanya. L: {lepas:RegExp, buka:[nama lapisan yang biasanya tersembunyi]} */
function denganLapis(L,f){if(!L)return f();const ubah=[],atur=(n,v)=>{if(n.visible!==v){ubah.push([n,n.visible]);n.visible=v}};for(const n of jala())if(L.lepas.test(n.name))atur(n,false);for(const n of L.buka)if(org.lap[n])atur(org.lap[n],true);try{return f()}finally{for(const [n,v] of ubah)n.visible=v}}
// tiap susunan lapisan punya bayangannya sendiri: bayangan pelat tidak boleh jatuh pada kain yang pelatnya dilepas
const petaB=new Map();let bayangA=false;
function potretX(L,rt){const S=kunci.shadow,asli=S.map;if(L){const q=petaB.get(L)??petaB.set(L,{map:null,baru:true}).get(L);S.map=q.map;renderer.shadowMap.needsUpdate=q.baru||!q.map;denganLapis(L,()=>{renderer.setRenderTarget(rt);renderer.render(scene,camera)});q.map=S.map;q.baru=false;S.map=asli}
  else{renderer.shadowMap.needsUpdate=bayangA;bayangA=false;renderer.setRenderTarget(rt);renderer.render(scene,camera)}renderer.shadowMap.needsUpdate=false}
function topengX(L){denganLapis(L,()=>{const asli=[];for(const n of jala()){asli.push(n.material);n.material=matX[pilih?.test(n.name)?1:pilih0?.test(n.name)?2:0]}try{renderer.setRenderTarget(RT.k);renderer.render(scene,camera)}finally{jala().forEach((n,i)=>{n.material=asli[i]})}})}
// kedua gambar yang sama: tidak perlu jalan memutar, pakai cara biasa
const biasa=()=>KX.T>=1&&KX.g<=0;
/** menjalankan f dengan kamera yang hanya melihat petaknya */
function denganPetak([x,y,w,h],f){const v={...camera.view};camera.setViewOffset(v.fullWidth,v.fullHeight,v.offsetX+x,v.offsetY+y,w,h);try{f()}finally{renderer.setRenderTarget(null);camera.setViewOffset(v.fullWidth,v.fullHeight,v.offsetX,v.offsetY,v.width,v.height)}}
/** menggambar adegannya; false bila cara biasa sudah cukup */
function gambarX(){if(!org)return false;if(renderer.shadowMap.needsUpdate)for(const q of petaB.values())q.baru=true;if(biasa()){if(bayangA)renderer.shadowMap.needsUpdate=true;bayangA=false;return false}const P=petakX(),[x,y,w,h]=P,W=innerWidth,H=innerHeight;siapkanRT(w,h);if(renderer.shadowMap.needsUpdate)bayangA=true;
  denganPetak(P,()=>{if(KX.T>0)potretX(null,RT.a);if(KX.T<1){potretX(kini,RT.c);if(KX.s<1)potretX(lalu,RT.b)}if(KX.g>0)topengX(KX.T<1?kini:null)});
  const U=bidang.material.uniforms;for(const n of ['a','b','c','k'])U[n].value=RT[n].texture;for(const n of ['T','s','g','m'])U[n].value=KX[n];
  renderer.clear();renderer.setViewport(x,H-y-h,w,h);renderer.render(panggungX,kamX);renderer.setViewport(0,0,W,H);return true}
/** L: lapisan yang dilepas atau null, sisa: seberapa pekat ia masih terlihat, P: RegExp bagian yang disorot atau null */
function aturX(L,sisa,P,langsung){Object.assign(M0,KX);if(L&&L!==kini){if(kini&&KX.T<1){lalu=kini;M0.s=0}kini=L}else M0.s=1;
  if(String(P)!==String(pilih)){if(P&&pilih&&KX.g>0){pilih0=pilih;M0.m=0}else{pilih0=null;M0.m=1}if(P)pilih=P}
  Object.assign(M1,{T:L?sisa:1,s:1,g:P?1:0,m:1});wX=0;if(langsung)majuX(9);u_kotor(true)}
/** true selama masih bergerak */
function majuX(dt){if(wX>=1)return false;if(!siapX)return true;wX=Math.min(1,wX+dt/LAMA);const w=halusX(wX);for(const n in KX)KX[n]=wX>=1?M1[n]:M0[n]+(M1[n]-M0[n])*w;if(wX>=1&&KX.g<=0)pilih=pilih0=null;u_kotor(true);return true}
// Program topeng dan pencampurnya, juga bayangan tiap lapisan, disiapkan di latar belakang supaya klik pertama tidak membekukan layar. Sesudah programnya jadi, tiap gambar
// dicoba sekali, satu per bingkai (panaskanX), karena kartu grafis baru menyelesaikan persiapannya saat pertama dipakai
const programSiap=async()=>{while(!renderer.info.programs.every(p=>p.isReady()))await new Promise(r=>setTimeout(r,20))};
function siapkanX(lapis){if(siapO===org||!org)return;siapO=org;siapX=false;const n=++nomorX;siapkanRT(...petakX().slice(2));
  const asli=jala().map(m=>m.material);for(const m of jala())m.material=matX[0];try{renderer.setRenderTarget(RT.k);renderer.compile(scene,camera)}finally{renderer.setRenderTarget(null);jala().forEach((m,i)=>{m.material=asli[i]})}
  renderer.compile(panggungX,kamX);
  Promise.race([programSiap(),new Promise(r=>setTimeout(r,9000))]).catch(()=>{}).then(()=>{if(n===nomorX)antreX=[...[null,...lapis].map((L,i)=>()=>potretX(L,RT['abc'[i%3]])),()=>topengX(null),campurX]})}
// pencampurnya dicoba pada satu piksel di pojok saja, jadi tidak terlihat
function campurX(){const U=bidang.material.uniforms;for(const n of ['a','b','c','k'])U[n].value=RT[n].texture;renderer.setRenderTarget(null);renderer.setScissor(0,0,1,1);renderer.setScissorTest(true);renderer.render(panggungX,kamX);renderer.setScissorTest(false)}
/** satu langkah persiapan, dipanggil sekali per bingkai sebelum menggambar */
function panaskanX(){const f=antreX.shift();if(!f)return;const s=renderer.shadowMap,bayangan=s.needsUpdate;siapkanRT(...petakX().slice(2));denganPetak(petakX(),f);s.needsUpdate=bayangan;if(!antreX.length)siapX=true;u_kotor(true)}
/** kembali ke cara biasa, dan memori kartu grafisnya dilepas */
function lepasX(){nomorX++;antreX=[];siapO=null;siapX=false;wX=1;kini=lalu=pilih=pilih0=jalaO=jalaX=null;Object.assign(KX,{T:1,s:1,g:0,m:1});if(bayangA)renderer.shadowMap.needsUpdate=true;bayangA=false;for(const q of petaB.values())q.map?.dispose();petaB.clear();if(RT){for(const n in RT)RT[n].dispose();RT=null}}
const diamX=()=>siapX&&wX>=1;
// pengunjung sudah memilih sesuatu, tetapi persiapannya belum selesai
const tundaX=()=>!siapX&&wX<1&&(M1.T<1||M1.g>0);

export {gambarX,aturX,majuX,siapkanX,panaskanX,lepasX,denganLapis,jala,diamX,tundaX};
