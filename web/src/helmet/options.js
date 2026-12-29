import * as THREE from 'three';
import {pilihan as HTT,bagian as HTB,catatan as HTC} from '../data/helmets.json';
import {aksi} from '../actions.js';
import {org,mode,t,u_tuju,u_kotor,kz,u_kunciTulis,iP,rute,zB,bab,u_kunciB_} from '../state.js';
import {Dw,bayang,HPr,tl,tunggu} from '../engine/base.js';
import {usU,US_,jenisP,jenisUsang,usang,ambil,ZIRAH,bahanP} from '../engine/wear.js';
import {terap,maks,setT,hapusPilih} from '../engine/stage.js';
import {DG,uA,siapA,ikLengan,kerangka,urai64,DK,pilihP,pasangSikap} from '../pose/pose.js';

// ==== pilihan helm (Teutonik dan Kirasir): dipasang bergantian dengan helm bawaan paketnya, yang kuncinya selalu 'baja' ====
const htM={},hP={get v(){return htM[zB]??'baja'},set v(x){htM[zB]=x}},HTTOP={lengkung:.40,bola:.41,sirip:.415,kipas:.53,ular:.355};aksi.HTTOP=HTTOP;
const htAda=o=>o?.ht&&o.ht!=='baja'?o.ht:null,htSini=()=>!!HTT[zB]&&['siapa','pakai','tempur'].includes(bab)&&!rute.startsWith('urai');aksi.htAda=htAda;
const bongkarHt=o=>[{nama:Dw('Helm utuh','Whole helmet'),teks:Dw('Geser untuk melihat susunan helm ini dari luar ke dalam.','Slide to see how this helmet is built, from the outside in.')},...o.ada.map(i=>{const [a,b,t,y]=(HTT[o.htZ]?.b?.[o.ht]??HTB)[i],e=i===1&&o.ht==='emas';return{nama:e?Dw('Salib emas','Gold cross'):Dw(a,b),teks:e?Dw('Pelat berbentuk salib menutup sambungan muka dan menguatkan tepi celah mata.','A cross-shaped plate covers the joins of the face and strengthens the edges of the eye slit.'):aksi.Tb(t),keyakinan:y}})];aksi.bongkarHt=bongkarHt;
const bagianHt=o=>{if(HTT[o.htZ]?.t)return HTT[o.htZ].t[o.ht].map(([id,k,n,t,y])=>({id,kena:[[k]],nama:Dw(...n),teks:Dw(...t),keyakinan:y}));const A=(id,k,n,t,y)=>({id,kena:[[k]],nama:Dw(...n),teks:Dw(...t),keyakinan:y}),L=[A('ht_hias','^kabuto_(hiasan|gelungan|dudukan)',['Hiasan helm','Helmet crest'],['Hiasan seperti ini milik bangsawan di turnamen. Kami belum menemukan bukti bahwa anggota ordo memakainya.','Crests like this belonged to noblemen at tournaments. We have found no proof that members of the order wore them.'],'perkiraan'),A('ht_tali','^kabuto_tali',['Tali hiasan','Crest laces'],['Tali kulit yang masuk lewat lubang di pelat. Kalau putus, hiasannya jatuh, tetapi helmnya tetap utuh.','Leather laces that pass through holes in the plates. If one snaps the crest falls off, but the helmet stays whole.'],'ditafsirkan'),A('ht_mata','^kabuto_(bingkai_mata|strip_tegak)',HTB[1].slice(0,2),HTB[1][2],'ditafsirkan'),A('ht_kuat','^kabuto_(pelat_penguat|paku_penguat)',HTB[2].slice(0,2),HTB[2][2],'ditafsirkan'),A('ht_tutup','^kabuto_(tutup|paku_tutup|bibir)',['Tutup helm','Top of the helmet'],HTB[3][2],'terbukti')];if(o.ht==='emas')L.unshift(A('ht_salib','^kabuto_(salib|paku_list)',['Salib emas','Gold cross'],['Menutup sambungan pelat muka dan menguatkan celah mata. Warna emasnya lebih mewah daripada yang diminta aturan ordo.','It covers the joins of the face plates and strengthens the eye slit. The gold is richer than the order’s rule asked for.'],'perkiraan'));return L};aksi.bagianHt=bagianHt;
const htX=()=>HTT[zB]&&hP.v!=='baja'?HTT[zB].h[hP.v]:null,LSt=i=>i===10&&htX()?{...htX()}:aksi.IS().L?.[i],LNt=(L,i)=>i===10&&htX()?{...L,nama:aksi.Tb(htX().n),keyakinan:htX().b??'perkiraan'}:L;
const catHt=()=>htX()?`<p class="catHt"><b>${aksi.Tb(htX().n)}.</b> ${aksi.Tb(HTC[htX().y])}.</p>`:'';
const pilHt=(x='')=>`<div class="fam ht ${HTT[zB].u.length<4?'tiga':''} ${x}" role="group" aria-label="${Dw('Pilih helmnya','Choose his helmet')}">${HTT[zB].u.map(k=>`<button data-x="ht" data-i="${k}" aria-pressed="${k===hP.v}"><img src="pages/${HTT[zB].g}${HTT[zB].f[k]}.webp" alt="">${aksi.Tb(HTT[zB].h[k].c)}</button>`).join('')}</div>`;
const judHt=()=>`<h2 class="hanyaH judulV">${Dw('Pilih helmnya','Choose his helmet')}</h2><div class="hanyaH">${pilHt()}</div>`;
// bahan per jenis: baja, emas, tanduk, kain, kulit, linen, cat; bekas pakainya mengikuti zirah Teutonik
async function muatHtP(o,z,k){const j=await ambil(`../helmets/${HTT[z].f[k]}.json`),v0=o.usang??usU(z),vH={value:v0.value,karat:{value:.16},kain:v0.kain??{value:.5}},h=new THREE.Group(),M={},b=[];for(const n in j.jala){const q=j.jala[n],c=n.split('__')[1],g=new THREE.BufferGeometry(),P=urai64(q.p,Int16Array),n4=urai64(q.n,Int8Array),n3=new Float32Array(P.length);for(let i=0;i<P.length/3;i++)for(let a=0;a<3;a++)n3[i*3+a]=n4[i*4+a]/127;g.setAttribute('position',new THREE.BufferAttribute(Float32Array.from(P,x=>x/j.skala),3));g.setAttribute('normal',new THREE.BufferAttribute(n3,3));g.setIndex(new THREE.BufferAttribute(urai64(q.i,Uint16Array),1));g.computeBoundingBox();
  let m=M[c];const baru=!m;if(baru){m=bahanP(ZIRAH[z],'kabuto',c);b.push(m)}const x=new THREE.Mesh(g,m);x.name=n;x.frustumCulled=false;x.castShadow=x.receiveShadow=true;if(baru){const y=usang(m,jenisP(jenisUsang(m,n),n,z),{v:vH});M[c]=m=y??m}const [tahap,geser,mulai,selesai]=q.x;x.userData={tahap,geser,mulai,selesai};h.add(x)}
  await Promise.all(tunggu);const bag=[...h.children];return{h,b,bag,ada:[...new Set(bag.map(p=>p.userData.tahap))].sort((a,b)=>a-b)}}
async function muatHt(o,k,z){o.htK??={};if(HTT[z]?.t)return o.htK[k]??=muatHtP(o,z,k).catch(e=>{delete o.htK[k];throw e});return o.htK[k]??=(async()=>{const j=await ambil(`../helmets/${HTT[z].f[k]}.json`),img=(s,w)=>new Promise((r,x)=>{const t=tl.load('data:image/webp;base64,'+s,()=>r(t),undefined,x);t.flipY=false;t.wrapS=t.wrapT=THREE.RepeatWrapping;t.anisotropy=HPr?2:8;if(w)t.colorSpace=THREE.SRGBColorSpace}),[W,R,N]=await Promise.all(j.tex.map((s,i)=>img(s,!i)));
  const v=o.usang??usU('teutonik'),vE={value:v.value,karat:{value:0},kain:{value:.9}},vK={value:v.value,karat:v.karat,kain:{value:.59}},M={},mt=c=>M[c]??=(()=>{const L=c==='besih'||c==='emas',m=new THREE.MeshStandardMaterial({map:W,normalMap:N,color:{besih:0xffffff,emas:0xdcc48c,tanduk:0xffffff,kain:0xe9dfcd,kulit:0xffffff,linen:0xe2d3b4,cat:0xe8e1d0}[c],roughness:{besih:.92,emas:1.15,tanduk:.62,kain:.95,kulit:.72,linen:.95,cat:.66}[c],metalness:L?1:0,side:c==='kain'||c==='linen'?THREE.DoubleSide:THREE.FrontSide});if(c==='besih')m.color.setRGB(1.12,1.12,1.13);if(L){m.roughnessMap=m.metalnessMap=R}
    usang(m,{besih:'besi',emas:'emasHt',tanduk:'tandukHt',kain:'kain',kulit:'kulit',linen:'kain',cat:'catHt'}[c],{v:c==='emas'||c==='tanduk'?vE:c==='kain'||c==='linen'?vK:v});return m})();
  const h=new THREE.Group(),b=[];for(const n in j.jala){const q=j.jala[n],g=new THREE.BufferGeometry(),P=urai64(q.p,Int16Array),c=n.split('__')[1];g.setAttribute('position',new THREE.BufferAttribute(Float32Array.from(P,x=>x/j.skala),3));const n4=urai64(q.n,Int8Array),n3=new Int8Array(P.length);for(let i=0;i<P.length/3;i++)for(let a=0;a<3;a++)n3[i*3+a]=n4[i*4+a];g.setAttribute('normal',new THREE.BufferAttribute(Float32Array.from(n3,x=>x/127),3));g.setAttribute('uv',new THREE.BufferAttribute(urai64(q.u,Uint16Array),2,true));g.setIndex(new THREE.BufferAttribute(urai64(q.i,Uint16Array),1));g.computeBoundingBox();
    const m=mt(c==='helm'?'besih':c),x=new THREE.Mesh(g,m);x.name=n.replace(/__helm$/,'__besih');x.frustumCulled=false;x.castShadow=x.receiveShadow=true;const [tahap,geser,mulai,selesai]=q.x;x.userData={tahap,geser,mulai,selesai};h.add(x);if(!b.includes(m))b.push(m)}
  await Promise.all(tunggu);const bag=[...h.children];return{h,b,bag,ada:[...new Set(bag.map(p=>p.userData.tahap))].sort((a,b)=>a-b)}})().catch(e=>{delete o.htK[k];throw e})}
async function pasangHt(o,k){if(!HTT[k]||!o)return;o.htZ=k;const v=htSini()?hP.v:'baja';if((o.ht??'baja')===v)return;const H=o.lap.helm;o.ht0??={h:o.h,b:H.userData.bahan,bag:o.bag,ada:o.ada};let q=o.ht0;if(v!=='baja')try{q=await muatHt(o,v,k)}catch(e){console.warn('helm',e);hP.v=o.ht??'baja';return}
  if((htSini()?hP.v:'baja')!==v)return pasangHt(o,k);H.remove(o.h);H.add(q.h);o.h=q.h;o.bag=q.bag;o.ada=q.ada;H.userData.bahan=q.b;o.ht=v;if(o.kel?.bayang)o.kel.bayang.visible=v!=='lobster';o.jalaA=null;for(const p of o.bag)p.position.set(0,0,0);bayang();u_kotor(true)}aksi.pasangHt=pasangHt;
async function pilihHt(k){if(k===hP.v)return;hP.v=k;const o=org,r=rute;for(const b of document.querySelectorAll('[data-x=ht]'))b.ariaPressed=String(b.dataset.i===k);if(!o||!HTT[kz])return;await pasangHt(o,kz);if(org!==o||rute!==r)return;hapusPilih();u_kunciB_('');u_kunciTulis('');
  if(mode==='pose'){siapA(o,DK());await pilihP(iP)}else if(mode==='bongkar'){u_tuju(null);setT(t>.5?maks():0)}else{if(bab==='pakai'&&t<9.98){u_tuju(null);setT(10)}else terap()}aksi.tulisB()}
US_.emasHt=`
 vec3 s=usA(b,vU*vec3(9.,2.,9.)+.21),h=usA(b,vU*11.7+.53);float gr=max(k.b,h.b*.8),gd=usH(.34,.82,l.r*.4+k.r*.35+s.r*.25);
 c*=mix(vec3(.93,.90,.84),vec3(.50,.40,.27),gd);c=mix(c,vec3(.105,.070,.036),usH(.62,.92,k.g*.55+h.g*.45)*.62);
 float as=usH(.70,.82,h.r*.5+k.r*.5);c=mix(c,vec3(.36,.345,.32),as*.55);usM=-.22*gd;usR=.05+.24*gd;c=mix(c,min(c*1.6+.04,vec3(.9)),gr*.42);usR-=gr*.10;usN=usP(b,vU*5.3,3.)*.5;`;
US_.tandukHt=`
 vec3 s=usA(b,vU*vec3(18.,2.2,18.)+.13),h=usA(b,vU*12.);c*=mix(1.35,.60,usH(.30,.85,s.r));c=mix(c,vec3(.205,.160,.110),usH(.52,.90,s.g*.5+k.r*.5)*.42);
 c=mix(c,vec3(.34,.30,.24),max(k.b,h.b*.7)*.40);c*=1.-.35*usH(.6,.95,k.g)*l.r;usR=.05+.20*k.g;usN=usP(b,vU*vec3(16.,3.,16.),1.)*.55;`;
US_.catHt=`
 vec3 h=usA(b,vU*9.1+.31),m=usA(b,vU*2.6+.17);float gr=max(k.b,max(h.b*.8,m.b)),kt=usH(.34,.82,l.r*.45+k.r*.30+m.r*.25);c*=mix(vec3(.96,.93,.87),vec3(.62,.54,.43),kt);
 float kl=max(usH(.68,.735,k.g*.45+h.g*.30+m.g*.25),usH(.80,.86,h.g)*usH(.45,.75,k.r));c=mix(c,mix(vec3(.23,.235,.245),vec3(.17,.080,.038),usH(.4,.8,h.r)),kl*.9);c=mix(c,vec3(.24,.24,.245),gr*.55);usM=.55*kl;usR=.06+.16*kt-.18*kl;usN=usP(b,vU*4.3,2.)*.35;`;
const htPs=new Map();function htPose(q){if(zB!=='teutonik'||q?.id!=='raised'||!HTTOP[hP.v])return q;if(!htPs.has(q))htPs.set(q,{...q,p:[-.33,.24,.06],d:[.12,.3,.95]});return htPs.get(q)}aksi.htPose=htPose;
// ---- Kirasir: pistol di tiap tangan, atau pedang; kaki tetap berdiri tegak ----
{const PB=(o,n)=>o.pegang[n].clone().invert(),Kf=k=>kerangka(k.d,k.e).setPosition(...k.p);
DG.kirasir={baku:false,pegang:{pistol:'tangan_ka',pistolkiri:'tangan_ki'},kaku:{pistol:1,pistolkiri:1,pedang:0,sarung:0,gantungan:0,dada:1,punggung:1,gorget:1,paha:0,bahu:1,lengan:1},rok:['celana','jaket'],susut:{manekin:.02,tangan:0},sumbu:'x',
  jalan(o,a){const {q,taruh,lap,arah,Di,jari}=a,Pi=uA.uP.value.clone().invert(),R=Di.clone().multiply(Kf(q)),L=o.lap;
    lap.ka=ikLengan(o,'ka',R.clone().multiply(PB(o,'pistol')),arah(q.ka));
    if(q.pedang){L.pistol.visible=false;L.pedang.visible=true;taruh('pedang',Pi.clone().multiply(Kf(q)))}else taruh('pistol',R);
    const K=Di.clone().multiply(Kf(q.kiri));lap.ki=ikLengan(o,'ki',K.clone().multiply(PB(o,'pistolkiri')),arah(q.ki));
    if(q.kiri.kosong)L.pistolkiri.visible=false;else taruh('pistolkiri',K)},
  bersih(o){for(const n of ['pistol','pistolkiri','pedang'])o.lap[n].visible=true}}}
pasangSikap('kirasir');
DG.kirasir_mounted={...DG.kirasir,baku:true};pasangSikap('kirasir_mounted');

export {hP,htX,LSt,LNt,catHt,pilHt,judHt,muatHt,pasangHt,pilihHt};
