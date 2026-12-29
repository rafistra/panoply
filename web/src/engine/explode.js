import * as THREE from 'three';
import {aksi} from '../actions.js';
import {D,u_D,u_Z,u_org,t,u_t,u_tuju,jarak,u_daftarSumber,IV,u_IV,alat,u_alat,kz,u_kz,u_kunciTulis,terpilih,benda,u_benda,rute,sebelum} from '../state.js';
import {$,V3,Dw,pinB,scene,camera,kontrol,bayang,berbayang,tunggu,B} from './base.js';
import {usangBenda,BV,dandan,ambil,ZIRAH,halus,bahanP,orang,va} from './wear.js';
import {NOL,tambal,potongan} from './dressing.js';
import {dataZ,muatan,siapkan,gagal,aturMode,menuju,hapusPilih} from './stage.js';

// ==== urai: tiap benda dipisah sampai bagian terkecil ====
let UR=null;const jadiU={},SY=/^(c?)(ax|x|y|z|d)([<>])(-?[\d.]+)$/;aksi.jadiU=jadiU;
// jala kerja: titik bisa bertambah saat dipotong
function jalaKerja(n,T){const g=n.geometry,A=g.attributes,c=A.position.count,{id,K}=potongan(g),M={n,K,k:Array.from(id),p:[],u:A.uv?[]:null,w:new Float32Array(c),c:A.color?[]:null,q:[]},v=new V3(),nm=T?new THREE.Matrix3().getNormalMatrix(T):null;
  for(let i=0;i<c;i++){v.fromBufferAttribute(A.position,i);if(T)v.applyMatrix4(T);M.p.push(v.x,v.y,v.z);v.fromBufferAttribute(A.normal,i);if(nm)v.applyMatrix3(nm);M.q.push(v.x,v.y,v.z);if(M.u)M.u.push(A.uv.getX(i),A.uv.getY(i));if(M.c)M.c.push(A.color.getX(i),A.color.getY(i),A.color.getZ(i));if(A.skinIndex)for(let j=0;j<4;j++)if(A.skinIndex.getComponent(i,j)>0)M.w[i]+=A.skinWeight.getComponent(i,j)}
  M.w=Array.from(M.w);if(T)M.K=K.map(k=>({...k,c:k.c.clone().applyMatrix4(T)}));M.T=Array.from(g.index.array);return M}
function potongJ(M,T,f){const a=[],b=[],F=new Map(),nilai=i=>{let x=F.get(i);if(x===undefined)F.set(i,x=f(M,i)||1e-9);return x},E=new Map();
  const tengah=(i,j)=>{const k=i<j?i+'_'+j:j+'_'+i;let m=E.get(k);if(m!==undefined)return m;const s=nilai(i)/(nilai(i)-nilai(j)),L=(X,d)=>{if(X)for(let q=0;q<d;q++)X.push(X[i*d+q]*(1-s)+X[j*d+q]*s)};m=M.k.length;L(M.p,3);L(M.q,3);L(M.u,2);L(M.c,3);L(M.w,1);M.k.push(M.k[i]);F.set(m,0);E.set(k,m);return m};
  for(let t=0;t<T.length;t+=3){const V=[T[t],T[t+1],T[t+2]],s=V.map(i=>nilai(i)>0),n=s[0]+s[1]+s[2];if(n===3)a.push(...V);else if(!n)b.push(...V);else{const o=s.findIndex(x=>x===(n===1)),[i,j,k]=[V[o],V[(o+1)%3],V[(o+2)%3]],p=tengah(i,j),q=tengah(i,k),[S,D]=n===1?[a,b]:[b,a];S.push(i,p,q);D.push(p,j,k,p,k,q)}}
  return[a,b]}
function pilahU(M,T,L){let isi=T,sisa=[];for(const s of L){if(!isi.length)break;if(s==='w'||s==='W'){const [a,b]=potongJ(M,isi,(M,i)=>(M.w[i]-.5)*(s==='w'?1:-1));isi=a;sisa=sisa.concat(b);continue}
    const [,c,x,o,n]=s.match(SY),v=+n,t=o==='>'?1:-1;if(c||x==='d'){const h=M.K.map(k=>((x==='d'?k.d:x==='ax'?Math.abs(k.c.x):k.c[x])-v)*t>0),a=[],b=[];for(let i=0;i<isi.length;i+=3)(h[M.k[isi[i]]]?a:b).push(isi[i],isi[i+1],isi[i+2]);isi=a;sisa=sisa.concat(b)}
    else{const j={x:0,ax:0,y:1,z:2}[x],[a,b]=potongJ(M,isi,(M,i)=>((x==='ax'?Math.abs(M.p[i*3]):M.p[i*3+j])-v)*t);isi=a;sisa=sisa.concat(b)}}
  return[isi,sisa]}
function padat(M,T,pus,e){const no=new Map(),I=[],P=[],Q=[],U=[],C=[],A=[];for(const i of T){let k=no.get(i);if(k===undefined){k=no.size;no.set(i,k);for(let d=0;d<3;d++){P.push(M.p[i*3+d]);Q.push(M.q[i*3+d]);if(M.c)C.push(M.c[i*3+d])}if(M.u)U.push(M.u[i*2],M.u[i*2+1]);const c=M.K[M.k[i]].c;A.push((c.x-pus.x)*e,(c.y-pus.y)*e,(c.z-pus.z)*e,0)}I.push(k)}
  const g=new THREE.BufferGeometry(),F=(n,a,d)=>g.setAttribute(n,new THREE.BufferAttribute(new Float32Array(a),d));F('position',P,3);F('normal',Q,3);if(M.u)F('uv',U,2);if(M.c)F('color',C,3);F('aPus',A,4);g.setIndex(I);return g}
// ---- contoh yang diperbesar ----
const besiC=(c=0xb9bdc4)=>new THREE.MeshStandardMaterial({color:c,metalness:1,roughness:.32}),kulitC=(c,r=.7)=>new THREE.MeshStandardMaterial({color:c,roughness:r});
function contoh(j,s){const G=new THREE.Group(),T=(g,m,x,y,z,rx=0,ry=0,rz=0)=>{const q=new THREE.Mesh(g,m);q.position.set(x,y,z);q.rotation.set(rx,ry,rz);G.add(q);return q};
  if(j==='cincin'){const g=new THREE.TorusGeometry(1,.17,10,36),p=new THREE.SphereGeometry(.17,10,8),pp=new THREE.SphereGeometry(.24,12,8);pp.scale(1.25,.8,.8);const m=besiC();for(let r=0;r<6;r++)for(let c=0;c<4;c++){const x=(c+(r%2)*.5-1.75)*1.86,y=(r-2.5)*.98,q=T(g,m,x,y,0,r%2?.62:-.62,0,0);const l=new THREE.Mesh(pp,m);l.position.y=1;q.add(l);const k=new THREE.Mesh(p,m);k.scale.setScalar(.6);k.position.set(0,1,.2);q.add(k)}G.scale.setScalar(s/8.6)}
  else if(j==='isi'){const lap=(h,z,b,warna,tk,y)=>{const g=new THREE.BoxGeometry(6,h,tk,96,24,1),P=g.attributes.position;for(let i=0;i<P.count;i++){const x=P.getX(i);P.setZ(i,P.getZ(i)+b*Math.abs(Math.sin(x*Math.PI/1.2))*(z>0?1:-1))}g.computeVertexNormals();const m=T(g,kulitC(warna,.95),0,y,z);return m};lap(3,.34,.34,0xcdb78c,.05,-1.5);lap(4.6,0,.12,0xf2ead6,.42,-.7);lap(6.2,-.30,.10,0xb9a27a,.05,.1);for(let i=-2;i<=2;i++)for(let k=0;k<9;k++)T(new THREE.CapsuleGeometry(.035,.17,3,6),kulitC(0x6b4a26),i*1.2,-2.85+k*.33,.40);G.scale.setScalar(s/7)}
  else{const kz=j==='kozane',w=kz?1:1.5,h=kz?3.4:3.0,S=new THREE.Shape(),r=.28,H=(x,y)=>{const p=new THREE.Path();p.absarc(x,y,.105,0,Math.PI*2);S.holes.push(p)};S.moveTo(-w/2,-h/2+r);S.lineTo(-w/2,h/2-r*1.6);S.quadraticCurveTo(-w/2,h/2,-w/2+r,h/2);S.lineTo(w/2-r,h/2);S.quadraticCurveTo(w/2,h/2,w/2,h/2-r*1.6);S.lineTo(w/2,-h/2+r);S.quadraticCurveTo(w/2,-h/2,w/2-r,-h/2);S.lineTo(-w/2+r,-h/2);S.quadraticCurveTo(-w/2,-h/2,-w/2,-h/2+r);
    if(kz)for(let i=0;i<7;i++)for(const x of[-.22,.22])H(x,1.35-i*.44);else{for(const x of[-.5,.5])for(const y of[1.1,.75,-.1,-.45])H(x,y);H(0,-1.15);H(0,1.15)}
    const g=new THREE.ExtrudeGeometry(S,{depth:.09,bevelEnabled:true,bevelSize:.04,bevelThickness:.04,bevelSegments:2,curveSegments:10}),m=kz?new THREE.MeshStandardMaterial({color:0x1a1b1f,metalness:.35,roughness:.28}):besiC(0xaeb3ba),t=kulitC(kz?0xa5281f:0x7c2b1c),d=kz?.52:1.12,N=kz?6:4;
    for(let i=0;i<N;i++){const x=(i-(N-1)/2)*d;T(g,m,x,0,i*.03,0,-.13);if(kz)for(const y of[-.41,-.85])T(new THREE.CapsuleGeometry(.075,.36,4,8),t,x-.22+.26,y,i*.03+.24,0,0,1.15);else for(const y of[.92,-.28])T(new THREE.CapsuleGeometry(.07,.26,4,8),t,x-.5,y,i*.03+.24)}
    G.scale.setScalar(s/(kz?4.2:5.2))}
  return G}
function susunU(o,a){if(jadiU[a.id])return jadiU[a.id];const R=UR[a.id],G=new THREE.Group(),pola=new RegExp(a.jala),src=[];o.g.traverse(n=>{if(n.isMesh&&pola.test(n.name)&&!o.h.getObjectById(n.id))src.push(n)});if(a.jala.startsWith('^(busur|lepas)')){}
  const TS=a.id==='sarung_k'?new THREE.Matrix4().compose(new V3().fromArray(o.j.sarung.p),new THREE.Quaternion().fromArray(o.j.sarung.q),new V3(1,1,1)):null,TB=a.balik?new THREE.Matrix4().makeRotationX(Math.PI):R.putar?new THREE.Matrix4().makeRotationX(R.putar*Math.PI/2):null;
  const W=src.map(n=>{const M=jalaKerja(n,TS&&!n.name.startsWith('sabuk')?TS:TB);if(R.satu)M.T=potongJ(M,M.T,(M,i)=>M.p[i*3])[0];return M});
  const B=[];let besar=0;R.p.forEach((q,i)=>{const L=[],pus=new THREE.Box3();for(const r of q.r){if(r[0]==='=')continue;const [re,...sy]=r.split(';'),X=new RegExp(re);for(const M of W){if(!M.T.length||!X.test(M.n.name))continue;const [isi,sisa]=pilahU(M,M.T,sy);M.T=sisa;if(isi.length){L.push([M,isi]);for(const t of isi)pus.expandByPoint(va.set(M.p[t*3],M.p[t*3+1],M.p[t*3+2]))}}}B.push({q,L,pus})});
  // sisa yang belum bernama ikut bagian terakhir yang bukan contoh
  const akhir=B.filter(b=>b.L.length).at(-1),lewat=W.filter(M=>M.T.length).map(M=>M.n.name+':'+M.T.length/3);for(const M of W)if(M.T.length&&akhir){akhir.L.push([M,M.T]);for(const t of M.T)akhir.pus.expandByPoint(va.set(M.p[t*3],M.p[t*3+1],M.p[t*3+2]));M.T=[]}
  for(const b of B)if(!b.pus.isEmpty()){const s=b.pus.getSize(new V3());besar=Math.max(besar,s.x,s.y)}
  const D=[];B.forEach((b,i)=>{const g=new THREE.Group(),e=b.q.e??0,u={gM:{value:0},gP:{value:0},gG:{value:0},gE:{value:0},gA:{value:NOL}},k=new THREE.Box3();let t=null;
    if(b.q.r[0][0]==='='){const c=contoh(b.q.r[0].slice(1),besar*.36);t=c;g.add(c);c.updateMatrixWorld(true);k.setFromObject(c)}
    else{if(!b.L.length)return;const pus=b.pus.getCenter(new V3());for(const [M,T] of b.L){const [x,m]=M.n.name.split('__'),mt=m?bahanP(ZIRAH[a.zirah],x,m):(BV[a.zirah]?.[M.n.name]??B_(M.n.name))();mt.side=THREE.DoubleSide;usangBenda(mt,M.n,a.zirah);const gg=padat(M,T,pus,e),me=new THREE.Mesh(gg,tambal(mt,u));me.name=M.n.name;me.frustumCulled=false;me.userData.bg=D.length;g.add(me);const P=gg.attributes.position,A=gg.attributes.aPus;for(let j=0;j<P.count;j++)k.expandByPoint(va.set(P.getX(j)+A.getX(j),P.getY(j)+A.getY(j),P.getZ(j)+A.getZ(j)))}}
    g.traverse(n=>{n.userData.bg=D.length});G.add(g);D.push({g,u,e,k,contoh:!!t,q:b.q,asal:b.L.length?b.pus:k})});
  tataU(D);berbayang(G);G.visible=false;scene.add(G);const n=D.length;return jadiU[a.id]={zirah:ZIRAH[a.zirah].dasar??a.zirah,G,D,n,kotak:new THREE.Box3(),satu:!!R.satu,lewat,hilang:B.filter(b=>!b.L.length&&b.q.r[0][0]!=='=').map(b=>b.q.n)}}
const B_=n=>B[n];
// tata letak akhir: tiap bagian digeser secukupnya sampai tidak saling menutupi, bagian terbesar tetap di tempat
function tataU(D){const K=D.map((d,i)=>{const c=d.k.getCenter(new V3()),z=d.k.getSize(new V3());return{i,x0:c.x,y0:c.y,x:c.x,y:c.y,w:z.x,h:z.y,c}}),inti=K.filter(k=>!D[k.i].contoh).reduce((a,b)=>b.w*b.h>a.w*a.h?b:a),L=Math.max(inti.w,inti.h),m=L*.035,A=.86,P=[inti];
  const sisa=K.filter(k=>k!==inti).sort((a,b)=>(D[a.i].contoh-D[b.i].contoh)||b.w*b.h-a.w*a.h),bentur=(k,x,y)=>P.some(q=>Math.abs(q.x-x)<(q.w+k.w)/2+m*.98&&Math.abs(q.y-y)<(q.h+k.h)/2+m*.98);
  const kotakP=()=>P.reduce((r,q)=>[Math.min(r[0],q.x-q.w/2),Math.max(r[1],q.x+q.w/2),Math.min(r[2],q.y-q.h/2),Math.max(r[3],q.y+q.h/2)],[1e9,-1e9,1e9,-1e9]);
  for(const k of sisa){const [a,b,c,d]=kotakP();let baik=null;const sx=Math.sign(k.x0-inti.x0),sy=Math.sign(k.y0-inti.y0),coba=(x,y)=>{if(bentur(k,x,y))return;const W=Math.max(b,x+k.w/2)-Math.min(a,x-k.w/2),H=Math.max(d,y+k.h/2)-Math.min(c,y-k.h/2);let n=Math.max(W/A,H)+.12*Math.min(W/A,H)+.30*Math.hypot(x-k.x0,y-k.y0);if(inti.h>inti.w*4&&Math.abs(k.y0-inti.y0)>.40*inti.h&&Math.abs(k.x0-inti.x0)<.1*L)n+=3*Math.abs(x-k.x0);if(Math.abs(k.x0-inti.x0)>.12*L&&Math.sign(x-inti.x)!==sx)n+=L;if(Math.abs(k.y0-inti.y0)>.30*L&&Math.sign(y-inti.y)!==sy)n+=.4*L;if(!baik||n<baik.n)baik={n,x,y}};
    for(const q of P){const X=[k.x0,q.x,q.x-q.w/2+k.w/2,q.x+q.w/2-k.w/2],Y=[k.y0,q.y,q.y-q.h/2+k.h/2,q.y+q.h/2-k.h/2];for(const s of[1,-1]){for(const y of Y)coba(q.x+s*((q.w+k.w)/2+m),y);for(const x of X)coba(x,q.y+s*((q.h+k.h)/2+m))}}
    if(!baik)baik={x:b+k.w/2+m,y:k.y0};k.x=baik.x;k.y=baik.y;P.push(k)}
  for(const k of K){const d=D[k.i];d.geser=new V3(k.x-k.c.x,k.y-k.c.y,d.contoh?inti.c.z-k.c.z:(k===inti?0:.02))}}
const kU=new THREE.Box3();
function aturU(b,t){b.kotak.makeEmpty();const kini=Math.ceil(t-.03)-1;b.D.forEach((d,i)=>{const f=halus(t-i);d.g.position.copy(d.geser).multiplyScalar(d.contoh?1:f);d.g.visible=!d.contoh||f>0;if(d.sorot!==(i===kini)){d.sorot=i===kini;d.g.traverse(n=>{if(n.isMesh&&n.material.emissive)n.material.emissive.setRGB(...(d.sorot?[.08,.047,.006]:[0,0,0]))})}if(d.contoh)d.g.scale.setScalar(Math.max(.001,f));d.u.gM.value=d.e&&f>0?11:0;d.u.gP.value=f;if(!d.g.visible)return;kU.copy(d.asal);if(!d.contoh){kU.min.lerp(d.k.min,f);kU.max.lerp(d.k.max,f)}else kU.copy(d.k);kU.translate(d.g.position);b.kotak.union(kU)});bayang()}aksi.aturU=aturU;
async function bukaUrai(id){const tp=pinB?t:null,ini=rute,dari=sebelum;hapusPilih();u_tuju(null);aturMode('urai');$('jr').textContent=Dw('Urai bagian','Take apart');$('tunggu').hidden=false;$('tg').removeAttribute('src');muatan(Dw('Memisahkan bagian…','Separating the parts…'));if(benda){benda.G.visible=false;u_benda(null)}
  try{IV??u_IV(await ambil('inventory.json'));UR??=await ambil('exploded.json');const a=IV.alat.find(x=>x.id===id);if(!a)return aksi.pergi('inventaris',true);if(a.jala==='helm')return aksi.pergi('bongkar/'+a.zirah,true);u_alat(a);if(!dari.startsWith('urai/'))runtut=dari.startsWith('zirah/')&&a.langkah?IV.alat.filter(x=>x!==a&&x.zirah===a.zirah&&x.langkah===a.langkah&&x.jala!=='helm'):[];else runtut=runtut.filter(x=>x!==a);if(!(dari.startsWith('urai/')&&$('kb').dataset.ke?.startsWith('zirah/')))aksi.kembaliKe(dari.startsWith('zirah/')?dari:'benda/'+id);const o=await siapkan(a.zirah,ini);if(!o)return;for(const q in orang)(await orang[q]).g.visible=false;if(rute!==ini)return;u_org(o);u_kz(a.zirah);u_Z(ZIRAH[kz]);u_D(dataZ(kz,o));u_daftarSumber(D.sumber);dandan(o,kz);
    for(const n in o.tulang)o.tulang[n].quaternion.set(0,0,0,1);u_benda(susunU(o,a));await Promise.all(tunggu);if(rute!==ini)return;benda.G.visible=true;u_t(tp??0);$('t').max=benda.n;aturU(benda,0);$('tunggu').hidden=true;camera.position.setFromSphericalCoords(jarak,Math.PI/2-.06,.22).add(kontrol.target);u_kunciTulis('');aksi.ukur();menuju(tp??benda.n)}
  catch(e){delete orang[ZIRAH[alat?.zirah]?.dasar??alat?.zirah];if(rute===ini)gagal(e)}}
const alatDari=(k,i)=>{const L=D?.langkah[i],q=ZIRAH[k].dasar??k;return L&&IV?[k,q].map(z=>IV.alat.find(a=>a.zirah===z&&a.petak===L.petak)).find(Boolean):null};aksi.alatDari=alatDari;
// sumber untuk bagian yang sedang dibaca, lalu sumber umum zirahnya
function sumberU(){const n=benda?.n??0,i=Math.min(n,Math.max(0,Math.ceil(t-.03))),q=terpilih?benda.D[+terpilih.b.id.slice(1)]?.q:i?benda.D[i-1]?.q:null,L=(q?.s??[]).map(k=>UR._sumber[k]);
  return[...(q?[{judul2:q.n},...(L.length?L:[{klaim:Dw('Belum ada sumber khusus untuk kalimat ini. Isinya perkiraan dari pembuat model.','There is no specific source for this sentence yet. It is the modeller\'s estimate.')}]),{judul2:Dw('Sumber zirah ini secara umum','General sources for this armour')}]:[]),...D.sumber.filter(s=>!L.some(x=>x.url===s.url&&x.klaim===s.klaim))]}aksi.sumberU=sumberU;
// benda lain yang dipasang pada langkah yang sama
let runtut=[];const seLangkah=()=>runtut[0];aksi.seLangkah=seLangkah;

export {bukaUrai,alatDari,sumberU};
