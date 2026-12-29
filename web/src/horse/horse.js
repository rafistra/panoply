import * as THREE from 'three';
import {aksi} from '../actions.js';
import {scene,kunci,bayang} from '../engine/base.js';
import {usangKuda} from '../engine/wear.js';

// ==== kuda perang: jala siap pakai per pose, dipasang di sekitar ksatria ====
const kasKd={},bhnK={lis_alas:[.8,0],bantal:[.5,0],tali_ekor:[.6,0],kuningan:[.36,.75],sarung_pistol:[.55,0],kerah_sarung:[.55,0],tali_pistol:[.6,0],pistol_ki:[.42,.25],pistol_ka:[.42,.25],kuda:[.62,0],kuku:[.55,0],tapal:[.45,.8],mata:[.08,0],rambut:[.58,0],alas:[.95,0],dudukan:[.52,0],busur:[.48,0],perut:[.7,0],dada:[.6,0],besi:[.42,.85],tali_kaki:[.6,0],sanggurdi:[.38,.88],kekang:[.55,0],besi_kekang:[.34,.9],kendali:[.6,0],tali_n:[.6,0],sanggurdi_n:[.38,.88],kendali_n:[.6,0]},TUBUHK=['kuda','kuku','tapal','mata','rambut'];
const muatKd=n=>kasKd[n]??=fetch(`horses/${n}.json`).then(r=>{if(!r.ok)throw Error(n);return r.json()}).then(j=>{const G=new THREE.Group();for(const [k,b] of Object.entries(j.bagian)){const g=new THREE.BufferGeometry(),P=aksi.urai64(b.p,Int16Array);g.setAttribute('position',new THREE.BufferAttribute(Float32Array.from(P,x=>x/j.skala),3));g.setAttribute('normal',new THREE.BufferAttribute(aksi.urai64(b.n,Int8Array),3,true));const C=aksi.urai64(b.c,Uint8Array),c=new Float32Array(C.length);for(let i=0;i<C.length;i++){const x=C[i]/255;c[i]=x<=.04045?x/12.92:((x+.055)/1.055)**2.4}g.setAttribute('color',new THREE.BufferAttribute(c,3));g.setIndex(new THREE.BufferAttribute(b.b===4?aksi.urai64(b.i,Uint32Array):aksi.urai64(b.i,Uint16Array),1));
    const [r,mt]=bhnK[k]??[.6,0],bulu=k==='kuda'||k==='rambut',m=new (bulu?THREE.MeshPhysicalMaterial:THREE.MeshStandardMaterial)({vertexColors:true,roughness:r,metalness:mt,side:['alas','kendali','kekang','perut','dada','tali_kaki','tali_n','kendali_n'].includes(k)?THREE.DoubleSide:THREE.FrontSide});if(k==='kuda'){m.sheen=.30;m.sheenRoughness=.5;m.sheenColor=new THREE.Color(.5,.32,.2);buluK(m)}
    const x=new THREE.Mesh(g,m);x.name=k;x.castShadow=x.receiveShadow=true;x.frustumCulled=false;G.add(x)}
  return usangKuda(G).then(()=>G)}).catch(e=>{delete kasKd[n];throw e});
// bulu pendek: guratan halus searah rebahnya bulu pada warna dan arah permukaan
function buluK(m){m.onBeforeCompile=s=>{s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\nvarying vec3 vBl;').replace('#include <begin_vertex>','#include <begin_vertex>\nvBl=position;');
  s.fragmentShader=s.fragmentShader.replace('#include <common>',`#include <common>
varying vec3 vBl;float hB(vec3 p){p=fract(p*.3183099+.1);p*=17.;return fract(p.x*p.y*p.z*(p.x+p.y+p.z));}
float nB(vec3 x){vec3 i=floor(x),f=fract(x);f=f*f*(3.-2.*f);return mix(mix(mix(hB(i),hB(i+vec3(1,0,0)),f.x),mix(hB(i+vec3(0,1,0)),hB(i+vec3(1,1,0)),f.x),f.y),mix(mix(hB(i+vec3(0,0,1)),hB(i+vec3(1,0,1)),f.x),mix(hB(i+vec3(0,1,1)),hB(i+vec3(1,1,1)),f.x),f.y),f.z);}
float bB(vec3 p){vec2 d=normalize(vec2(-.62,-.78));vec2 q=p.zy;float a=dot(q,d),b=dot(q,vec2(-d.y,d.x));return nB(vec3(p.x*700.,a*95.,b*900.))*.6+nB(vec3(p.x*330.+9.,a*60.,b*420.))*.4;}`)
   .replace('#include <color_fragment>',`#include <color_fragment>
float jB=1.-smoothstep(1.2,4.5,length(vViewPosition)),gB=bB(vBl),lB=nB(vBl*26.)*.6+nB(vBl*61.)*.4;diffuseColor.rgb*=1.+(gB-.5)*.42*jB+(lB-.5)*.16;`)
   .replace('#include <normal_fragment_maps>',`#include <normal_fragment_maps>
{vec3 dx=dFdx(vViewPosition),dy=dFdy(vViewPosition);float hx=dFdx(gB),hy=dFdy(gB);vec3 r1=cross(dy,normal),r2=cross(normal,dx);float dt=dot(dx,r1);vec3 g=sign(dt)*(hx*r1+hy*r2);normal=normalize(abs(dt)*normal-.00042*jB*g);}`)};m.customProgramCacheKey=()=>'bulu'}
// tongkat ukur: tiap belang 10 cm
const tongkatK=()=>{const G=new THREE.Group();for(let i=0;i<15;i++){const m=new THREE.Mesh(new THREE.CylinderGeometry(.011,.011,.1,16),new THREE.MeshStandardMaterial({color:i%2?0xf4f1e8:0xc8322a,roughness:.6}));m.position.y=.05+i*.1;m.castShadow=true;m.name='tongkat';G.add(m)}const a=new THREE.Mesh(new THREE.BoxGeometry(.42,.014,.026),new THREE.MeshStandardMaterial({color:0xf2c230,roughness:.5}));a.position.set(.2,1.507,0);a.castShadow=true;a.name='tongkat';G.add(a);return G};
let kudaA=null,ukurK=null;
function lepasK(o){if(kudaA)kudaA.visible=false;if(ukurK)ukurK.visible=false;if(!o)return;o.d.position.set(0,o.d0??o.d.position.y,0);if(o.sembK){for(const [n,x] of o.sembK)n.visible=x;o.sembK=null}const c=kunci.shadow.camera;if(c.right!==1.25){Object.assign(c,{left:-1.25,right:1.25,top:1.25,bottom:-1.25,far:6});c.updateProjectionMatrix();kunci.shadow.map?.dispose();kunci.shadow.map=null}}
async function pasangK(o,q,masih){const G=await muatKd(q.kuda.m);if(!masih())return;if(kudaA&&kudaA!==G)kudaA.visible=false;if(G.parent!==scene)scene.add(G);kudaA=G;G.visible=true;aksi.pelanaKs(G);const L=q.kuda.angkat??0,[x=0,z=0]=q.kuda.di??[],A=o.j.alas;for(const m of G.children)m.visible=TUBUHK.includes(m.name)||(q.kuda.pakai??[]).includes(m.name);G.position.set(x,A-L,z);
  o.d0??=o.d.position.y;o.d.visible=true;o.d.position.set(q.kuda.alasX??x,o.d0-L,z-.09);o.d.scale.set(3.35,1,3.35);
  if(q.kuda.sendiri){o.sembK=[];for(const n in o.lap)if(o.lap[n].visible){o.sembK.push([o.lap[n],true]);o.lap[n].visible=false}if(o.janggut?.visible){o.sembK.push([o.janggut,true]);o.janggut.visible=false}}
  if(q.kuda.ukur){ukurK??=tongkatK();if(ukurK.parent!==scene)scene.add(ukurK);ukurK.visible=true;ukurK.position.set(x-.40,A,z);ukurK.children.at(-1).position.y=(q.kuda.ukur===true?1.5:q.kuda.ukur)+.007}
  const c=kunci.shadow.camera;Object.assign(c,{left:-1.9,right:1.9,top:1.9,bottom:-1.9,far:8});c.updateProjectionMatrix();await aksi.pasangZk(G,q,masih);bayang()}

export {muatKd,kudaA,ukurK,lepasK,pasangK};
