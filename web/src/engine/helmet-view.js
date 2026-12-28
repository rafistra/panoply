import * as THREE from 'three';
import {aksi} from '../actions.js';
import {D,u_D,Z,u_Z,org,u_org,u_t,u_tuju,u_daftarSumber,kz,u_kz,u_kunciTulis,u_topengBaru,didalam,u_didalam,tanpa,u_tanpa,rute} from '../state.js';
import {$,Dw,kontrol,env,B} from './base.js';
import {dandan,ZIRAH,orang} from './wear.js';
import {tata} from './dressing.js';
import {tombol} from '../ui/collection.js';
import {dataZ,siapkan,tunggu3D,gagal,aturMode,isiTeks,hapusPilih} from './stage.js';

// ==== lihat dari dalam ====
// ---- lihat dari dalam: dunia digambar sekali, helm menjadi topeng untuk tiap mata.
// Titik yang terlihat oleh salah satu mata tetap terlihat, seperti penglihatan dua mata yang sebenarnya. ----
const LT=-1.66,lap=new THREE.Scene();lap.environment=env;lap.environmentIntensity=.75;
{const langit=new THREE.Mesh(new THREE.SphereGeometry(80,32,16),new THREE.ShaderMaterial({side:THREE.BackSide,depthWrite:false,vertexShader:'varying vec3 p;void main(){p=normalize(position);gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:'varying vec3 p;void main(){float h=clamp(p.y,0.,1.);gl_FragColor=vec4(mix(vec3(.86,.84,.76),vec3(.24,.45,.78),pow(h,.55)),1.);}'}));lap.add(langit);
  const m=(c,r=1)=>new THREE.MeshStandardMaterial({color:c,roughness:r});
  const tanah=new THREE.Mesh(new THREE.CircleGeometry(80,48),m(0x6f8a45));tanah.rotation.x=-Math.PI/2;tanah.position.y=LT;lap.add(tanah);
  const jalan=new THREE.Mesh(new THREE.PlaneGeometry(5,70),m(0xa98d62));jalan.rotation.x=-Math.PI/2;jalan.position.set(0,LT+.01,30);lap.add(jalan);
  const acak=(i=>()=>(i=(i*16807)%2147483647)/2147483647)(7);
  const pohon=new THREE.InstancedMesh(new THREE.ConeGeometry(1.5,5.5,9),m(0x355a33),90),M=new THREE.Matrix4();
  for(let i=0;i<90;i++){const a=acak()*Math.PI*2,r=30+acak()*24,s=.7+acak()*.8;M.makeScale(s,s,s).setPosition(Math.sin(a)*r,LT+2.7*s,Math.cos(a)*r);pohon.setMatrixAt(i,M)}lap.add(pohon);
  for(const [x,z,c] of [[-6,11,0xb8322e],[7,13,0x2f5597],[-10,17,0xe0b64a],[12,20,0xb8322e],[3.6,22,0xe9e2cf]]){
    const g=new THREE.Group(),b=new THREE.Mesh(new THREE.CylinderGeometry(1.5,1.7,2,14),m(0xefe6d2)),a=new THREE.Mesh(new THREE.ConeGeometry(1.8,1.6,14),m(c));b.position.y=1;a.position.y=2.8;g.add(b,a);g.position.set(x,LT,z);lap.add(g)}
  const mt=new THREE.DirectionalLight(0xfff0d0,2.6);mt.position.set(-5,8,-4);lap.add(mt)}
const topeng=new THREE.Scene();topeng.background=new THREE.Color(0xffffff);const kepala=new THREE.Group(),kepalaT=new THREE.Group(),mataT=new THREE.PerspectiveCamera(72,1,.02,200),mataK=new THREE.PerspectiveCamera(72,1,.004,200),mataR=mataK.clone();mataK.rotation.y=mataR.rotation.y=Math.PI;mataT.rotation.y=Math.PI;kepala.add(mataT);lap.add(kepala);kepalaT.add(mataK,mataR);topeng.add(kepalaT);
const gelap=new THREE.MeshBasicMaterial({color:0x000000,side:THREE.DoubleSide});
const rt=[0,1,2].map(()=>new THREE.WebGLRenderTarget(4,4,{type:THREE.HalfFloatType,samples:4}));
const gabung=new THREE.Mesh(new THREE.PlaneGeometry(2,2),new THREE.ShaderMaterial({depthTest:false,depthWrite:false,uniforms:{a:{value:rt[0].texture},b:{value:rt[1].texture},w:{value:rt[2].texture},k:{value:0}},vertexShader:'varying vec2 u;void main(){u=uv;gl_Position=vec4(position.xy,0.,1.);}',
  fragmentShader:'varying vec2 u;uniform sampler2D a,b,w;uniform float k;void main(){float m=max(k,max(texture2D(a,u).r,texture2D(b,u).r));gl_FragColor=vec4(texture2D(w,u).rgb*m+vec3(.0025,.0017,.0013)*(1.-m),1.);\n#include <tonemapping_fragment>\n#include <colorspace_fragment>\n}'})),sg=new THREE.Scene(),cg=new THREE.Camera();sg.add(gabung);gabung.frustumCulled=false;
u_topengBaru(true);u_didalam(false);let yaw=0,pitch=0,helmD=null,lawan=null;u_tanpa(false);
async function masuk(){if(!org)return;const o=org;u_didalam(true);u_tanpa(false);yaw=0;pitch=-.02;kontrol.enabled=false;
  
  if(helmD)kepalaT.remove(helmD);const e=o.j.mata;helmD=new THREE.Group();const h=o.h.clone(true);h.traverse(n=>{if(n.isMesh){n.position.set(0,0,0);if(n.morphTargetInfluences)n.morphTargetInfluences[0]=0;n.material=gelap;n.visible=/^(muka|belakang|salib|tutup)/.test(n.name);n.frustumCulled=false}});
  h.position.fromArray(o.j.helm.geser);helmD.add(h);helmD.position.set(0,-e[1],-e[2]);kepalaT.add(helmD);
  mataK.position.set(e[0],0,0);mataR.position.set(-e[0],0,0);Z.gerak(o,13);u_kunciTulis('');aksi.tulis();aksi.ukur();
  // lawan: ksatria yang sama, berzirah lengkap
  if(!lawan)try{const q=o;lawan=new THREE.Group();
    for(const n of ['manekin','celana_rantai','gambeson','baju_rantai','sarung_tangan','telapak','tudung_rantai','jubah','sabuk','sabuk_pedang','rantai','sarung','pedang','perisai']){const m=q.lap[n].clone();m.visible=true;m.position.set(0,0,0);m.scale.set(1,1,1);if(m.isMesh)m.material=B[n]();else m.traverse(k=>{if(k.isMesh){k.material=k.material.clone();k.material.alphaHash=false;k.material.opacity=1}});lawan.add(m)}
    const hh=q.h.clone(true),mh=q.lap.helm.userData.bahan[0].clone();mh.alphaHash=false;mh.opacity=1;hh.traverse(n=>{if(n.isMesh){n.position.set(0,0,0);n.material=mh;if(n.morphTargetInfluences)n.morphTargetInfluences[0]=0}});lawan.add(hh);
    lawan.position.set(.22,LT-o.j.alas+.008,2.7);lawan.rotation.y=Math.PI+.12;const bayang=new THREE.Mesh(new THREE.CircleGeometry(.42,40),new THREE.MeshBasicMaterial({color:0x2a1c0c,transparent:true,opacity:.38,depthWrite:false}));bayang.rotation.x=-Math.PI/2;bayang.position.y=o.j.alas+.006;lawan.add(bayang);lap.add(lawan)}catch(e){console.error(e)}}
function teksDalam(){const p=org.j.pandang;$('no').textContent=Dw('Geser layar untuk menoleh','Drag the screen to look around');$('jd').textContent=tanpa?Dw('Tanpa helm','Without the helm'):Dw('Dari balik celah mata','Through the eye slits');
  isiTeks(tanpa?Dw('Pandangan yang sama tanpa helm. Pakai lagi untuk merasakan bedanya.','The same view without the helm. Put it back on to feel the difference.'):Dw(`Celahnya setinggi ${Math.round(p.tinggi_mm)} mm, jadi yang terlihat hanya sekitar ${p.sudut}° dari atas ke bawah. Tanah di dekat kaki baru terlihat kalau menunduk.`,`The slit is ${Math.round(p.tinggi_mm)} mm high, so only about ${p.sudut}° is visible from top to bottom. To see the ground near your feet you have to look down.`),'perkiraan');
  tombol([tanpa?Dw('Pakai helm','Put the helm on'):Dw('Lepas helm','Take the helm off'),'gr',()=>{u_tanpa(!tanpa);aksi.tulis()}],[Dw('Selesai','Done'),'mr',()=>aksi.pergi('zirah/'+kz)])}aksi.teksDalam=teksDalam;
let tarik=null;$('gl').addEventListener('pointerdown',e=>{if(didalam&&e.isPrimary){tarik=[e.clientX,e.clientY,yaw,pitch];$('gl').setPointerCapture(e.pointerId)}});
$('gl').addEventListener('pointermove',e=>{if(!didalam||!tarik)return;const k=.0042;yaw=Math.max(-1.3,Math.min(1.3,tarik[2]+(e.clientX-tarik[0])*k));pitch=Math.max(-.9,Math.min(.6,tarik[3]+(e.clientY-tarik[1])*k))});
for(const n of ['pointerup','pointercancel'])$('gl').addEventListener(n,()=>tarik=null);
async function bukaDalam(k){const ini=rute;hapusPilih();u_tuju(null);u_kz(k);if(!org)tunggu3D(k);aturMode('dalam');$('jr').textContent=Dw('Dari dalam helm','Inside the helm');aksi.kembaliKe('zirah/'+k);
  try{const o=await siapkan(k,ini);if(!o)return;for(const q in orang)(await orang[q]).g.visible=false;if(rute!==ini)return;u_org(o);u_Z(ZIRAH[k]);u_D(dataZ(k,o));if(!Z.dalam)return aksi.pergi('zirah/'+k);u_daftarSumber(D.sumber);u_t(13);dandan(o,'ksatria');tata(o,ZIRAH.ksatria,13,false);$('tunggu').hidden=true;await masuk();dandan(o,k)}
  catch(e){if(rute===ini)gagal(e)}}
function keluarDalam(){u_didalam(false);kontrol.enabled=true}

export {lap,topeng,kepala,mataT,mataK,mataR,rt,gabung,sg,cg,yaw,pitch,lawan,bukaDalam,keluarDalam};
