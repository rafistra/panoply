import * as THREE from 'three';
import CARA from '../data/dressing.json';
import {aksi} from '../actions.js';
import {V3,tarikan,bayang,buka64,aturTambahan} from './base.js';
import {ZIRAH,halus,pudar,va} from './wear.js';

// ==== memakai: tiap lapisan bergerak seperti dipakai orang ====
// A lewat kepala, J jaket dari belakang, K ditarik naik dari kaki, T dari ujung tangan, P turun ke kepala, L dililitkan, M lempeng merapat dari arahnya, B mantel dari belakang, W lilitan dari bawah, N muncul di tempat. Tanpa huruf: digeser utuh (senjata, helm)
const gUmum={gS:{value:null},gKi:{value:[new V3(),new V3(),new V3(),new V3()]},gKa:{value:[new V3(),new V3(),new V3(),new V3()]}},NOL=new THREE.Vector4();
const medanBadan=fetch('data/badan.json').then(r=>r.json()).then(j=>{const b=buka64(j.d);const x=new THREE.Data3DTexture(b,...j.n);x.format=THREE.RedFormat;x.type=THREE.UnsignedByteType;x.minFilter=x.magFilter=THREE.LinearFilter;x.unpackAlignment=1;x.needsUpdate=true;gUmum.gS.value=x}).catch(()=>{});aksi.medanBadan=medanBadan;
const KEPALA_G=`
uniform int gM;uniform float gP,gG,gE;uniform vec4 gA;uniform vec3 gKi[4],gKa[4];uniform highp sampler3D gS;attribute vec4 aPus;varying float vG;varying vec2 vJ;
float gd(vec3 p){vec3 u=(p-vec3(-.315,-1.665,-.21))/.015,n=vec3(43.,121.,31.),c=clamp(u,vec3(0.),n-1.);return texture(gS,(c+.5)/n).r*.16-.06+length(u-c)*.015;}
vec3 gN;
void gB(inout vec3 p,float k){for(int i=0;i<3;i++){float d=gd(p);if(d>gG+gE+.008)return;float e=.012;vec3 g=vec3(gd(p+vec3(e,0.,0.))-gd(p-vec3(e,0.,0.)),gd(p+vec3(0.,e,0.))-gd(p-vec3(0.,e,0.)),gd(p+vec3(0.,0.,e))-gd(p-vec3(0.,0.,e)));g/=max(length(g),1e-4);p+=g*max(0.,gG+gE+.008*smoothstep(-.15,.15,dot(g,gN))-d)*k;}}
void gT(inout vec3 p,vec3 a,vec3 b,float r0,float r1,float k){vec3 d=b-a;float h=clamp(dot(p-a,d)/dot(d,d),0.,1.);vec3 q=p-a-d*h;float l=length(q),r=mix(r0,r1,h)+gG*.7+gE+.006*step(0.,dot(q,gN));if(l<r)p+=q/max(l,1e-4)*(r-l)*k;}
void gL(inout vec3 p,float k){gT(p,gKi[0],gKi[1],.055,.045,k);gT(p,gKi[1],gKi[2],.045,.034,k);gT(p,gKi[2],gKi[3],.040,.030,k);gT(p,gKa[0],gKa[1],.055,.045,k);gT(p,gKa[1],gKa[2],.045,.034,k);gT(p,gKa[2],gKa[3],.040,.030,k);}
vec2 gX(float y){return y>-1.139?mix(vec2(.151,-.024),vec2(.108,-.058),clamp((y+1.139)/.414,0.,1.)):mix(vec2(.198,-.035),vec2(.151,-.024),clamp((y+1.573)/.434,0.,1.));}
float gH(float a,float b,float x){return smoothstep(a,b,x);}
`,BADAN_G=`
vG=0.;vJ=vec2(0.);
if(gM>0){vec3 p=transformed;float w=0.,ki=step(0.,position.x);
#ifdef USE_SKINNING
w=dot(skinWeight,vec4(greaterThan(skinIndex,vec4(.5))));gN=mat3(boneMatX*skinWeight.x+boneMatY*skinWeight.y+boneMatZ*skinWeight.z+boneMatW*skinWeight.w)*normal;
#else
gN=normal;
#endif
vec3 S=mix(gKa[0],gKi[0],ki),H=mix(gKa[2],gKi[2],ki),T=mix(gKa[1],gKi[1],ki),ar=normalize(H-S);
float lepas=1.-gH(.84,1.,gP);
if(gM==1){float a=gH(0.,.60,gP),u=gH(.42,.86,gP),d=1.02*(1.-a),s=mix(.36,1.,u);
 vec3 b=p;b.y=-.2+(p.y+.2)*s+d;float l=dot(p-S,ar);vec3 c=p-ar*l*(1.-mix(.45,1.,gH(.35,.75,gP)))+ar*d;p=mix(b,c,w);gB(p,lepas);gL(p,lepas*(1.-w*.6));}
else if(gM==2){float o=1.-gH(.40,.90,gP),d=.62*(1.-gH(0.,.62,gP));vec2 c=vec2(0.,-.03),q=p.xz-c;float r=length(q),t=atan(q.x,-q.y);if(o>.015&&w<.5)vJ=vec2(sign(t),1.)*clamp(abs(t)/1.5,0.,1.);t*=1.-.64*o;vec3 b=vec3(c.x+sin(t)*(r+.07*o),p.y,c.y-cos(t)*(r+.07*o));b+=vec3(0.,-.42,-.62)*d;lepas=1.-gH(.90,1.,gP);p=mix(b,p+ar*d*.9,w);gB(p,lepas);gL(p,lepas*(1.-w*.6));}
else if(gM==3){float sd=smoothstep(-.03,.03,p.x),k=clamp(gP*1.55-(1.-sd)*.55,0.,1.),e=gH(0.,1.,k),y=-1.645+(p.y+1.645)*mix(.05,1.,e);vec2 A=gX(y)-gX(p.y);float m=min(1.,abs(p.x)/.09)*gA.y;p.x+=A.x*sign(p.x)*m;p.z+=A.y*m;p.y=y;gB(p,1.-gH(.90,1.,k));if(k<=.001||gP<.86&&abs(position.x)<.045)vG=1.;}
else if(gM==4){float k=clamp(gP*1.5-(1.-ki)*.5,0.,1.),d=gA.x*(1.-gH(0.,.92,k));vec3 v=gA.y>.5?ar:normalize(H-T);p+=v*d;gT(p,S,T,.050,.042,(1.-gH(.8,1.,k))*gA.y);if(k<=.001)vG=1.;}
else if(gM==5){float d=.34*(1.-gH(0.,.78,gP));p.y+=d;gB(p,lepas);}
else if(gM==6){float o=1.-gH(.22,.95,gP),d=1.-gH(0.,.55,gP);vec2 c=gA.y>1.5?vec2(0.,.0):gA.y>.5?gX(p.y)*vec2(sign(p.x),1.):vec2(0.,-.03);vec2 q=p.xz-c;float r=length(q),a=gA.x+3.14159265,t=atan(q.x,q.y)-a;t=mod(t+3.14159265,6.2831853)-3.14159265;if(o>.015)vJ=vec2(sign(t),1.)*clamp(abs(t)/1.5,0.,1.);t=t*(1.-.60*o)+a;float n=r+gA.z*o;p.xz=c+vec2(sin(t),cos(t))*n+vec2(sin(a),cos(a))*d*gA.z*2.2;gB(p,lepas);gL(p,lepas);}
else if(gM==7){float k=clamp((gP-aPus.w*.55)/.45,0.,1.),e=1.-gH(0.,1.,k);vec3 v=aPus.xyz;
#ifdef USE_SKINNING
v=mat3(boneMatX*skinWeight.x+boneMatY*skinWeight.y+boneMatZ*skinWeight.z+boneMatW*skinWeight.w)*v;
#endif
p+=v*e;if(k<=.001)vG=1.;}
else if(gM==8){float e=gH(0.,.85,gP);p.x*=mix(.62,1.,e);p.z-=.42*(1.-e);p.y+=.10*(1.-e);gB(p,1.-gH(.7,1.,gP));}
else if(gM==11){p+=aPus.xyz*gP;}
else if(gM==9){float b=mix(gA.x,gA.y,gP*1.04);float s=atan(position.x*sign(position.x)-.15,position.z)*.03;if(position.y+s>b)vG=1.;}
transformed=p;}
`;
const MODE={A:1,J:2,K:3,T:4,P:5,L:6,M:7,B:8,W:9,N:10};
// tiap bahan yang bergerak mendapat tambahan kecil di program titiknya; bayangannya memakai gerak yang sama
function tambal(m,u){if(m.userData.gerak)return m;m.userData.gerak=u;const asal=m.onBeforeCompile,kunci=m.customProgramCacheKey.call(m);m.onBeforeCompile=(s,r)=>{asal.call(m,s,r);Object.assign(s.uniforms,gUmum,u);
  s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>'+KEPALA_G).replace('#include <skinning_vertex>','#include <skinning_vertex>'+BADAN_G);
  s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\nvarying float vG;varying vec2 vJ;').replace('#include <clipping_planes_fragment>','#include <clipping_planes_fragment>\nif(vG>.5||vJ.y>.95&&abs(vJ.x)<.93)discard;')};
  m.customProgramCacheKey=()=>'g|'+kunci;return m}
// potongan lepas pada sebuah jala: titik yang berimpit disatukan, lalu tetangga lewat segitiga dikumpulkan
function potongan(g){if(g.userData.pot)return g.userData.pot;const P=g.attributes.position,n=P.count,I=g.index.array,ak=new Int32Array(n),M=new Map(),cari=i=>{while(ak[i]!==i)i=ak[i]=ak[ak[i]];return i};
  for(let i=0;i<n;i++){const k=Math.round(P.getX(i)*2e4)+','+Math.round(P.getY(i)*2e4)+','+Math.round(P.getZ(i)*2e4),j=M.get(k);if(j===undefined){M.set(k,i);ak[i]=i}else ak[i]=j}
  for(let i=0;i<I.length;i+=3){const a=cari(I[i]),b=cari(I[i+1]),c=cari(I[i+2]);if(a!==b)ak[b]=a;const d=cari(c);if(d!==cari(a))ak[d]=cari(a)}
  const no=new Map(),id=new Int32Array(n),K=[];for(let i=0;i<n;i++){const a=cari(i);let q=no.get(a);if(q===undefined){q=K.length;no.set(a,q);K.push({b:new THREE.Box3(),n:0})}id[i]=q;K[q].n++;K[q].b.expandByPoint(va.fromBufferAttribute(P,i))}
  for(const k of K){k.c=k.b.getCenter(new V3());k.d=k.b.getSize(new V3()).length()}return g.userData.pot={id,K}}
const sumbuKaki=y=>y>-1.139?[.151+(.108-.151)*Math.min(1,(y+1.139)/.414),-.024-.034*Math.min(1,(y+1.139)/.414)]:[.198-.047*Math.max(0,(y+1.573)/.434),-.035+.011*Math.max(0,(y+1.573)/.434)];
// lempeng: potongan kecil (paku, gesper) ikut potongan besar terdekat, lalu semuanya merapat dari luar ke badan
function siapLempeng(L,kpl){const besar=[],semua=[];for(const n of L){const {K}=potongan(n.geometry);for(const k of K)semua.push(k)}const dm=Math.max(...semua.map(k=>k.d));for(const k of semua)if(k.d>dm*.33&&k.d>.05)besar.push(k);
  const arah=k=>{const c=k.c,s=Math.sign(c.x)||1;let a,y=0,j=.20;if(kpl)a=new V3(0,-.2,1);else if(c.y<-.80||c.y<-.62&&Math.abs(c.x)>.05&&k.b.min.y<-.85){const [x,z]=sumbuKaki(c.y);a=new V3(c.x-x*s,0,c.z-z);if(k.b.min.x<x*s-.03&&k.b.max.x>x*s+.03)a.x*=.3;if(k.b.min.y<-1.60&&k.b.max.z>.05){a.set(0,.5,1);j=.16}else j=.20}
    else if(Math.abs(c.x)>.17){const f=Math.max(0,Math.min(1,(c.y+.275)/-.481)),x=.186+.13*f,z=-.033+.10*f*f;a=new V3((c.x-x*s)*1.2+s*.04,.02,c.z-z);j=.18;if(c.y>-.36)a.set(s,.7,c.z*2)}
    else{a=new V3(c.x*.8,0,c.z+.03);if(Math.abs(c.z+.03)<.03)a.set(s,0,0);j=.30}
    return a.normalize().multiplyScalar(j)};
  const y0=Math.min(...besar.map(k=>k.c.y)),y1=Math.max(...besar.map(k=>k.c.y));for(const k of besar){k.v=arah(k);const s=k.c.x<-.03?.45:0,f=(k.c.y-y0)/Math.max(.02,y1-y0);k.t=Math.min(1,Math.abs(k.c.x)>.05&&!(Math.abs(k.v.x)<.01)||k.c.y<-.8?s+f*.5:f*.8+(k.v.z>0?.2:0))}
  for(const k of semua)if(!k.v){let m=1e9,q=besar[0];for(const b of besar){const d=b.b.distanceToPoint(k.c)+b.c.distanceTo(k.c)*.15;if(d<m){m=d;q=b}}k.v=q.v;k.t=q.t}
  for(const n of L){const {id,K}=potongan(n.geometry),A=new Float32Array(id.length*4);for(let i=0;i<id.length;i++){const k=K[id[i]];A[i*4]=k.v.x;A[i*4+1]=k.v.y;A[i*4+2]=k.v.z;A[i*4+3]=k.t}n.geometry.setAttribute('aPus',new THREE.BufferAttribute(A,4))}}
function siapGerak(o,k){const C=CARA[k];o.cara={};if(!C)return;const nLapis=ZIRAH[k].URUT;
  for(const [n,s] of Object.entries(C)){const x=o.lap[n];if(!x)continue;const L=[];x.traverse(q=>q.isMesh&&L.push(q));const m=s[0],ang=s.split(',').slice(1).map(Number),ke=+s[1]||0,i=nLapis.indexOf(ZIRAH[k].IKUT[n]??n);let y0=9,y1=-9;for(const q of L){q.geometry.boundingBox??q.geometry.computeBoundingBox();y0=Math.min(y0,q.geometry.boundingBox.min.y);y1=Math.max(y1,q.geometry.boundingBox.max.y)}
    const u={gM:{value:0},gP:{value:1},gG:{value:m==='K'?.010:m==='P'?.012:Math.min(.052,.020+.009*Object.entries(C).filter(([q,v])=>/^[AJ]/.test(v)&&nLapis.indexOf(ZIRAH[k].IKUT[q]??q)<i&&nLapis.includes(q)).length+(m==='L'?.012:0))},gA:{value:new THREE.Vector4()}};
    if(m==='L')u.gA.value.set(ang[0]??0,ke,ke===1?.05:ke===2?.07:.13,0);if(m==='T')u.gA.value.set(ke===2?.66:.30,ke===2?1:0,0,0);if(m==='W')u.gA.value.set(y0-.03,y1+.05,0,0);if(m==='K')u.gA.value.set(0,1,0,0);
    o.cara[n]={m,ke,u,i,tunda:!!ZIRAH[k].TUNDA[n]||m==='L'&&nLapis[i]!==n&&/^[AJK]/.test(C[nLapis[i]]??'')};if(m==='M')siapLempeng(L,ke===2);
    const besar=L.reduce((a,b)=>b.geometry.index.count>a.geometry.index.count?b:a,L[0]),luar=q=>q===besar?.003:/lapisan|dalam/.test(q.name)?0:.008,ug=q=>({...u,gE:{value:L.length>1?luar(q):0}});const depth=tambal(new THREE.MeshDepthMaterial({depthPacking:THREE.RGBADepthPacking}),ug(besar));for(const q of L){tambal(q.material,ug(q));q.customDepthMaterial=depth}}
  o.tambal=(q,m)=>{let p=q;while(p&&!o.cara[p.name]&&!Object.keys(o.cara).some(n=>o.lap[n]===p))p=p.parent;const n=p&&Object.keys(o.cara).find(n=>o.lap[n]===p);return n?tambal(m,{...o.cara[n].u,gE:{value:0}}):m}}aksi.siapGerak=siapGerak;
// ---- lengan ikut membantu: terangkat, ke belakang, lurus ke depan, atau merentang ----
const PS=(()=>{const Q=(x,z,s)=>new THREE.Quaternion().setFromEuler(new THREE.Euler(x,0,z*s,'ZXY')),f=(x,z,e=0,ez=0)=>[1,-1].map(s=>[Q(x,z,s),Q(e,ez,s)]);return{A:f(-2.80,.34),J:f(.62,.16),T:f(-1.12,-.02,.12),L:f(-.10,.62),M:f(-.10,.55)}})(),IDN=new THREE.Quaternion();
const benjol=(p,a,b)=>halus(p/a)*(1-halus((p-b)/(1-b)));
function lenganBantu(o,Z,t){const i=Math.floor(t),p=t-i;if(p<=0||!o.cara)return;const n=Z.URUT[i],L=Object.entries(o.cara).filter(([q])=>(Z.IKUT[q]??q)===n).map(([,c])=>c);if(!L.length)return;
  const c=L.find(c=>c.m==='A')??L.find(c=>c.m==='J')??L.find(c=>c.m==='T')??L.find(c=>c.m==='L'&&c.ke===0)??L.find(c=>c.m==='M');const h=c?.m;if(!PS[h]||c.ke===2&&h==='M')return;const w=h==='A'?benjol(p,.12,.62):h==='J'?benjol(p,.14,.60):benjol(p,.16,.84);
  ['ki','ka'].forEach((s,j)=>{const [a,b]=PS[h][j];for(const [n,q] of [['lengan_',a],['siku_',b]]){const B=o.tulang[n+s];B&&B.quaternion.slerp(q,w)}})}
function titikLengan(o){o.tulang.badan.updateMatrixWorld(true);for(const [s,K] of [['ki',gUmum.gKi.value],['ka',gUmum.gKa.value]]){['lengan_','siku_','tangan_'].forEach((n,i)=>K[i].setFromMatrixPosition(o.tulang[n+s].matrixWorld));K[3].copy(K[2]).sub(K[1]).setLength(.17).add(K[2])}}
// ruang tambahan di atas kepala dan di samping selama lengan terangkat atau merentang
const utama=(o,Z,i)=>o.cara?.[Z.URUT[i]]?.m;
function lega(o,Z,t){const i=Math.floor(t),p=t-i,m=utama(o,Z,i);if(!p||!m)return[0,0];return m==='A'?[0,.60*benjol(p,.10,.50)]:m==='L'&&!o.cara[Z.URUT[i]].ke||m==='M'&&PS.M?[.20*benjol(p,.2,.8),0]:m==='J'?[.10*benjol(p,.2,.7),0]:m==='T'?[.14*benjol(p,.2,.8),0]:[0,0]}
const lajuPakai=(o,Z,t)=>({A:.36,J:.38,K:.46,T:.46,L:.50,M:.46,P:.62,W:.5,B:.5})[utama(o,Z,Math.min(Z.URUT.length-1,Math.floor(t+1e-4)))]??.8;
const LAPIS=new Set(['taji_emas','taji_kulit','topi_besi','helm','rantai','perisai','lutut','sarung_tangan','telapak']);
function tata(o,Z,t,br){
  const {URUT,IKUT,TUNDA,DATANG}=Z;
  for(const [n,x] of Object.entries(o.lap)){const i=URUT.indexOf(IKUT[n]??n);
    if(br){x.visible=n==='helm';if(n==='helm'){x.position.set(0,0,0);x.scale.setScalar(1);for(const m of x.userData.bahan)pudar(m,1)}continue}
    if(Z.sembunyi?.[n]&&t>=Z.sembunyi[n][0]&&t<=Z.sembunyi[n][1]){x.visible=false;continue}
    if(i<0){x.visible=!Z.ks||!(n==='tangan'&&t>=4&&!Z.tanpaTangan||n==='tubuh'&&t>=3||LAPIS.has(n));continue}
    if(Z.ks&&n==='gambeson'&&t>(Z.habis??11.01)){x.visible=false;continue}   // tertutup penuh, supaya tidak menembus siku yang menekuk
    if(n==='perisai'&&!Z.paket){const p=halus((t-i-.3)/.7),v=o.j.perisai.arah;x.visible=p>0;x.position.set(v[0]*.5*(1-p),v[1]-.05*(1-p),v[2]*.5*(1-p));for(const m of x.userData.bahan)pudar(m,Math.min(1,p*3));continue}
    const cr=o.cara?.[n];if(cr){const q=Math.min(1,Math.max(0,cr.tunda&&cr.m!=='N'?(n==='lutut'&&Z.ks?(t-i-.82)/.18:(t-i-.45)/.55):cr.m==='N'?(t-i-.75)/.25:t-i)),g=q>0&&q<1;x.visible=q>0;x.position.set(0,0,0);x.scale.setScalar(1);cr.u.gM.value=g&&gUmum.gS.value?MODE[cr.m]%10:0;cr.u.gP.value=q;for(const m of x.userData.bahan?.length?x.userData.bahan:[x.material])pudar(m,cr.m==='N'?q:Math.min(1,q*9));continue}
    const p=halus(TUNDA[n]?(t-i-.6)/.4:t-i),a=DATANG[n],s=1+(a[3]-1)*(1-p);x.visible=p>0;x.position.set(a[0]*(1-p),a[1]*(1-p),a[2]*(1-p));x.scale.set(s,1,s);
    if(n==='celana_rantai'&&Z.ks){x.position.set(0,0,0);x.scale.setScalar(1);tarikan.constant=o.j.alas-.03+1.12*p;const c=p<1?1:0;if((x.material.clippingPlanes?.length??0)!==c){x.material.clippingPlanes=c?[tarikan]:[];x.material.side=c?THREE.DoubleSide:THREE.FrontSide;x.material.needsUpdate=true}continue}
    for(const m of x.userData.bahan??[x.material])pudar(m,Math.min(1,p*3))}
  aturTambahan(o,Z,t,br);if(!br){Z.gerak(o,t);lenganBantu(o,Z,t);titikLengan(o)}
  o.d.visible=!br;bayang();
  for(const p of o.bag){const u=p.userData,k=br?halus((t-o.ada.indexOf(u.tahap)-u.mulai)/(u.selesai-u.mulai)):0,g=u.geser;p.position.set(g[0]*k,g[1]*k,g[2]*k);if(p.morphTargetInfluences)p.morphTargetInfluences[0]=k}
}

export {NOL,tambal,potongan,titikLengan,utama,lega,lajuPakai,tata};
