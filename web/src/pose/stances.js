import * as THREE from 'three';
import {V3} from '../engine/base.js';
import {vs_} from '../engine/wear.js';
import {DG,uA,satu,ikLengan,kerangka,RAD,perisaiJ,pasangSikap} from './pose.js';

// ==== mesin pose umum: senjata di tangan kanan, perisai atau tangan kedua di kiri, gantungan pinggang bebas dari rok ====
const satuR=r=>new THREE.Matrix4().makeRotationY(r*RAD),geserY=y=>new THREE.Matrix4().makeTranslation(0,y,0),balikX=()=>new THREE.Matrix4().makeRotationX(Math.PI);
const cerminG=O=>{const p=new V3(),k=new THREE.Quaternion();O.decompose(p,k,vs_);return new THREE.Matrix4().compose(p.set(-p.x,p.y,p.z),k.set(k.x,-k.y,-k.z,k.w),satu)};
function cariG(o,s,buat,kutub,L){let b0=null;for(const r of L){const l=ikLengan(o,s,buat(r),kutub),b=l.tekuk+Math.max(0,Math.abs(l.puntir)-70)*.8+l.kurang*2000+Math.abs(((r%180)+270)%180-90)*.15;if(!b0||b<b0[0])b0=[b,r]}const l=ikLengan(o,s,buat(b0[1]),kutub);l.r=b0[1];return l}
const Lkecil=[-30,-20,-10,0,10,20,30],Ldua=[...Lkecil,...Lkecil.map(r=>r+180)],Lpenuh=Array.from({length:36},(_,i)=>i*10);
// U: {benda:utama di tangan pada akhir, tangan kanan; gantung:{srg:[...]}; dasar:{nama:matriks letak asli bila jala tidak berpusat di gagang}; lepas:[nama yang disembunyikan]}
const G9=new THREE.Matrix4().fromArray([.208,.935,-.288,0,.166,.256,.952,0,.964,-.246,-.102,0,.017,-.092,.037,1]); // kepalan yang menggenggam tangkai bulat
const DGU=(U,D)=>({baku:true,sumbu:'x',susut:{manekin:.02,tangan:0},...D,
  jalan(o,a){const {q,W,taruh,lap,arah,jari,Di}=a,L=o.lap,Pi=uA.uP.value.clone().invert(),Wd=new THREE.Matrix4().fromArray(lap.dunia),G0=o.ug0??={},dasar=n=>U.dasar?.[n]?new THREE.Matrix4().fromArray(U.dasar[n]).invert():new THREE.Matrix4();
    const semua=[...new Set([U.benda,...Object.values(U.gantung??{}).flat(),...(U.simpan??[])])].filter(n=>o.kel[n]);for(const n of semua){G0[n]??=[o.kel[n].position.clone(),o.kel[n].quaternion.clone()];o.kel[n].position.copy(G0[n][0]);o.kel[n].quaternion.copy(G0[n][1]);L[n].position.set(0,0,0);L[n].quaternion.identity()}
    const gantung=()=>{for(const k in U.gantung??{})for(const n of U.gantung[k]){if(!o.kel[n])continue;const m=new THREE.Matrix4().compose(...G0[n],satu);if(q[k])m.premultiply(uA.uP.value).premultiply(new THREE.Matrix4().fromArray(q[k])).premultiply(Pi);taruh(n,m)}};
    for(const n of U.sembunyi??[])if(L[n])L[n].visible=false;for(const n of q.sembunyi??[])if(L[n])L[n].visible=false;
    const s=q.senjata??U.benda,O=o.pegang[U.benda],Oi=O.clone().invert(),OLi=cerminG(O).invert(),dunia=(n,M,ke)=>taruh(n,(ke?Pi.clone().multiply(new THREE.Matrix4().fromArray(lap.dunia)).multiply(M):W.clone().multiply(M)).multiply(dasar(n)));
    gantung();for(const n of semua)L[n].traverse(m=>{if(m.isMesh&&m.material.opacity<1&&!m.material.transparent){m.material.opacity=1}});
    if(U.pinggang&&s!==U.benda){ // senjata utama kembali ke sarungnya
      const k=U.pinggang,m=new THREE.Matrix4().compose(o.kel[k].position,o.kel[k].quaternion,satu);taruh(U.benda,m)}
    const G=g=>geserY(g??0),bl=b=>b?balikX():new THREE.Matrix4(),L_=q.r_ka!=null?[q.r_ka]:q.putar==='bebas'?Lpenuh:Ldua;
    if(U.rakit){const V=q.asli?new THREE.Matrix4().compose(...G0.busur,satu):W;if(q.asli)lap.dunia=a.D.clone().multiply(V).elements.slice();for(const n of U.rakit)taruh(n,V);
      if(q.tali){L.baut.visible=false;jari('_ki','_ka');const K=(s,O,pl)=>lap[s]=cariG(o,s,r=>V.clone().multiply(kerangka([s==='ka'?q.tali[3]:-q.tali[3],0,0],[0,1,0]).setPosition(s==='ka'?-q.tali[0]:q.tali[0],q.tali[1],q.tali[2])).multiply(satuR(r)).multiply(O),pl,q['r_'+s]!=null?[q['r_'+s]]:Lpenuh);K('ka',G9.clone().invert(),arah(q.ka));K('ki',cerminG(G9).invert(),arah(q.ki));return}
      lap.ka=ikLengan(o,'ka',V.clone().multiply(o.pegang.busur.clone().invert()),arah(q.ka));lap.ki=ikLengan(o,'ki',V.clone().multiply(o.pegang.tarik.clone().invert()),arah(q.ki));return}
    if(U.satu){ // pedang dan perisai kecil yang jalanya masih di letak pinggang
      const Oa=G9.clone().invert(),Ob=cerminG(G9).invert();lap.ka=cariG(o,'ka',r=>W.clone().multiply(satuR(r)).multiply(Oa),arah(q.ka),L_);dunia('pedang',satuR(lap.ka.r),true);jari('_ki','_ka');
      const K=Di.clone().multiply(kerangka(q.per.y,q.per.x).setPosition(...q.per.p));taruh('buckler',Pi.clone().multiply(kerangka(q.per.y,q.per.x).setPosition(...q.per.p)).multiply(dasar('buckler')));lap.ki=cariG(o,'ki',r=>K.clone().multiply(kerangka([1,0,0],[0,1,0]).setPosition(...(q.per.g??[0,0,.012]))).multiply(satuR(r)).multiply(Ob),arah(q.ki),Lpenuh);return}
    lap.ka=cariG(o,'ka',r=>W.clone().multiply(satuR(r)).multiply(G(q.g_ka)).multiply(bl(q.balik)).multiply(Oi),arah(q.ka),L_);
    if(U.kaku1?.includes(s))dunia(s,satuR(s===U.benda?lap.ka.r:0).multiply(geserY(-(q.pegang??0))));else dunia(s,satuR(lap.ka.r).multiply(geserY(-(q.pegang??0))),true);
    if(q.dua){jari('_ki','_ka');lap.ki=cariG(o,'ki',r=>W.clone().multiply(satuR(lap.ka.r)).multiply(G(q.g_ki)).multiply(satuR(r)).multiply(OLi),arah(q.ki),Lpenuh)}
    else if(U.perisai){const x=L.sarung,t=[x?.position.clone(),x?.quaternion.clone()];if(!x)L.sarung=new THREE.Object3D();perisaiJ(o,a);if(x){x.position.copy(t[0]);x.quaternion.copy(t[1])}else delete L.sarung}},
  bersih(o){for(const n in o.ug0??{}){o.kel[n].position.copy(o.ug0[n][0]);o.kel[n].quaternion.copy(o.ug0[n][1])}for(const n of [...(U.sembunyi??[]),...(U.pulih??[])])if(o.lap[n])o.lap[n].visible=true}});
const Mx=(x,y,p)=>{const X=new V3(...x).normalize(),Y=new V3(...y).normalize(),Z=X.clone().cross(Y);return new THREE.Matrix4().makeBasis(X,Y,Z).setPosition(...p).toArray()};
DG.panah=DGU({benda:'pedang',gantung:{srg:['sarung'],trg:['tabung']},rakit:null},{pegang:{busur:'tangan_ka',tarik:'tangan_ki'},kaku:{busur:1,tarik:1,lepas:1,baut:1,pedang:0,buckler:0,sarung:0,tabung:0,sabuk:0},rok:['aketon','kemeja']});
{const U1={benda:'busur',gantung:{srg:['sarung','pedang','buckler'],trg:['tabung']},rakit:['busur','tarik','baut'],sembunyi:['lepas'],simpan:['busur','tarik','baut']},U2={benda:'busur',gantung:{srg:['sarung'],trg:['tabung']},satu:'busur',simpan:['pedang','buckler'],sembunyi:['lepas','busur','tarik','baut'],pulih:[],dasar:{pedang:Mx([.611,.309,-.729],[.31,-.941,-.139],[.151,-.613,.075]),buckler:Mx([.611,.309,-.729],[.31,-.941,-.139],[.165,-.610,.087])}};
 const A=DGU(U1,{}),B=DGU(U2,{});DG.panah.jalan=(o,a)=>(a.q.pedang?B:A).jalan(o,a);DG.panah.bersih=o=>{A.bersih(o);B.bersih(o)}}
DG.norman=DGU({benda:'pedang',kaku1:['tombak'],pinggang:'sarung',perisai:true,gantung:{srg:['sarung']},simpan:['tombak'],pulih:['tombak']},{pegang:{pedang:'tangan_ka',perisai:'hasta_ki'},kaku:{pedang:0,perisai:1,tombak:1,sarung:0,sabuk:0},rok:['baju','tunik','kemeja','empuk']});
DG.richard=DGU({benda:'pedang',perisai:true,gantung:{srg:['sarung']},sembunyi:['mantel']},{pegang:{pedang:'tangan_ka',perisai:'hasta_ki'},kaku:{pedang:0,perisai:1,sarung:0,sabuk:0},rok:['baju','tunik','tunikatas','gambeson']});
DG.masamune=DGU({benda:'katana',gantung:{srg:['sarung','wakizashi']}},{pegang:{katana:'tangan_ka'},kaku:{katana:0,sarung:0,wakizashi:0,obi:0,selempang:0},rok:['do','shitagi']});
DG.teutonik=DGU({benda:'pedang',perisai:true,gantung:{srg:['sarung']},sembunyi:['mantel']},{pegang:{pedang:'tangan_ka',perisai:'hasta_ki'},kaku:{pedang:0,perisai:1,sarung:0},rok:['gambeson','baju','jubah'],susut:{manekin:.05,tangan:0,gambeson:.034,baju:.02}});
DG.ksatria={...DG.templar}; // dasar modelnya sama, jadi kain yang sudah dijatuhkan dipakai bersama
DG.ksatria_mounted={...DG.templar_mounted};
pasangSikap('panah','norman','richard','masamune','ksatria','teutonik','ksatria_mounted');
