import * as THREE from 'three';
// Urutan di `semua` penting: yang pertama cocok yang dipakai. Kotak x,y,z memakai letak pada kuda (meter, y = tinggi dari lantai, z = ke arah kepala).
// Kuda turkopol, ksatria, dan kirasir memakai jala yang sama, tetapi sebagian penjelasannya lain
import {semua as BGK,turkopol as BGT,ksatria as BGS,kirasir as BGR} from '../data/horse-parts.json';
import {aksi} from '../actions.js';
import {D,org,u_kotor,kz,u_terpilih,u_pernahKetuk,subK} from '../state.js';
import {$,V3,renderer,scene,camera} from '../engine/base.js';
import {RJ,rtK,kena,hapusPilih} from '../engine/stage.js';
import {kudaA,ukurK} from '../horse/horse.js';

// ==== ketuk bagian saat berpose: ksatria yang badannya dilenturkan di program titik, juga kuda dan perlengkapannya ====
// tiap jala digambar dengan program titiknya sendiri; warna = nomor jala dan kedalaman, atau letak titik pada bentuk asalnya
const modeNo={value:0},FRAG_NO=`uniform float uNo;uniform int uMd;varying vec3 vNo;vec2 pk2(float z){z=floor(clamp(z,0.,1.)*65535.+.5);return vec2(floor(z/256.),mod(z,256.))/255.;}
void main(){gl_FragColor=uMd==0?vec4(uNo/255.,pk2(gl_FragCoord.z),1.):vec4(pk2((uMd==1?vNo.x:uMd==2?vNo.y:vNo.z)/8.+.5),0.,1.);}`;
function matKt(m){const a=m.material,K=m.userData.kt??=new Map();let c=K.get(a);if(!c){const f=a.onBeforeCompile,k=a.customProgramCacheKey.call(a),no={value:0};c=a.clone();c.side=THREE.DoubleSide;c.transparent=false;c.blending=THREE.NoBlending;c.toneMapped=false;c.userData={...a.userData,no};
  c.onBeforeCompile=(s,r)=>{s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\nvarying vec3 vNo;').replace('#include <begin_vertex>','#include <begin_vertex>\nvNo=position;');f.call(a,s,r);s.uniforms.uNo=no;s.uniforms.uMd=modeNo;s.fragmentShader=FRAG_NO};c.customProgramCacheKey=()=>'kt|'+k;K.set(a,c)}return c}
function ketukP(cx,cy){if(!org||$('tunggu').hidden===false)return null;const cam=camera,N=RJ*2+1,L=[],asli=[],v={...cam.view},A=[org.g];if(subK&&kudaA?.visible)A.push(kudaA);if(ukurK?.visible)A.push(ukurK);
  const jalan=n=>{if(!n.visible||n===org.d)return;if(n.isMesh&&L.length<254){L.push(n);asli.push(n.material);const c=matKt(n);c.userData.no.value=L.length;n.material=c}n.children.forEach(jalan)};A.forEach(jalan);
  const env0=scene.environment,bg=scene.background,sb=renderer.shadowMap.autoUpdate;scene.environment=null;scene.background=null;renderer.shadowMap.autoUpdate=false;const dv=org.d.visible;org.d.visible=false;cam.updateMatrixWorld();cam.setViewOffset(v.fullWidth,v.fullHeight,v.offsetX+cx-RJ,v.offsetY+cy-RJ,N,N);renderer.setRenderTarget(rtK);
  const foto=md=>{modeNo.value=md;renderer.clear();renderer.render(scene,cam);const p=new Uint8Array(N*N*4);renderer.readRenderTargetPixels(rtK,0,0,N,N,p);return p},P=foto(0);let c=null;for(let j=0;j<N;j++)for(let i=0;i<N;i++){const o=(j*N+i)*4,d=(i-RJ)**2+(j-RJ)**2;if(P[o]&&d<=RJ*RJ&&(!c||d<c.d))c={d,o,id:P[o],x:cx+i-RJ+.5,y:cy-(j-RJ)+.5}}
  const u2=(p,o)=>(p[o]*256+p[o+1])/65535,letak=c&&[1,2,3].map(m=>(u2(foto(m),c.o)-.5)*8);
  modeNo.value=0;renderer.setRenderTarget(null);cam.setViewOffset(v.fullWidth,v.fullHeight,v.offsetX,v.offsetY,v.width,v.height);L.forEach((n,i)=>n.material=asli[i]);org.d.visible=dv;scene.environment=env0;scene.background=bg;renderer.shadowMap.autoUpdate=sb;u_kotor(true);if(!c)return hapusPilih();
  const n=L[c.id-1],q=new V3(...letak),p=new V3(c.x/innerWidth*2-1,1-c.y/innerHeight*2,u2(P,c.o+1)*2-1).unproject(cam),kd=A.includes(n.parent)&&n.parent!==org.g||n.parent?.name?.startsWith('zk_');
  if(n.name==='zk_kain'){const J=n.geometry.attributes.position,R=n.geometry.attributes.aR;let d0=9;const t=q.clone();for(let i=0;i<J.count;i++){const d=(J.getX(i)-t.x)**2+(J.getY(i)-t.y)**2+(J.getZ(i)-t.z)**2;if(d<d0){d0=d;q.fromBufferAttribute(R,i)}}}
  const nama=n.name==='gerak_tali'?'yumi__putih':n.name.replace(/^baku_/,''),x=(kd?BGK:D.bagian).find(b=>kena(b,nama,q));if(!x)return hapusPilih(n.name);const y=kd&&kz==='turkopol'?{...x,...BGT[x.id]}:kd&&kz==='ksatria'?{...x,...BGS[x.id]}:kd&&kz==='kirasir'?{...x,...BGR[x.id]}:x,b=kd?{id:'k_'+x.id,nama:aksi.Dg(y.n),teks:aksi.Dg(y.t),keyakinan:y.k,s:y.s}:x;
  u_terpilih({b,p,n:null,sisi:0,siapa:''});u_pernahKetuk(true);$('petunjuk').hidden=true;aksi.tampilPilih();return b.id}aksi.ketukP=ketukP;
