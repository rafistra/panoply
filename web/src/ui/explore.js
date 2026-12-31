import * as THREE from 'three';
import JL from '../data/explore.json';
import {aksi} from '../actions.js';
import {D,Z,org,kotor,u_kotor,jarak,u_zum,IV,kz,zB,bab,bkR,kunciB_,u_kunciB_} from '../state.js';
import {$,V3,BHS,Dw,pinB,tenang,renderer,camera,kontrol} from '../engine/base.js';
import {halus} from '../engine/wear.js';
import {lebar,el,letak} from './collection.js';
import {area,terap,zumT,cariJala} from '../engine/stage.js';
import {alatDari} from '../engine/explode.js';
import {tata} from '../engine/dressing.js';
import {gambarX,aturX,majuX,siapkanX,panaskanX,lepasX,denganLapis,jala,diamX,tundaX} from '../engine/xray.js';
import {Tb,esc,ikB,KIRIB,KANANB,SILANG,prkB,tbB,letakB,isiH,lanjutB,AKS} from './atlas.js';

// ==== Jelajahi: pilih satu bagian, atau lihat lapisan di dalamnya. Hanya untuk zirah yang ada di data/explore.json ====
let iJ=0,lapJ=0,turJ=null,kamJ=null,letakK=null,utuhJ=null,sudutJ=null,laluJ=0,tersusun='';
const SUDUT={depan:[12,['Depan','Front']],samping:[-82,['Samping','Side']],belakang:[168,['Belakang','Back']]},rad=THREE.MathUtils.degToRad,cepat=()=>tenang||!!self.__uji;
const LX={},LL=()=>LX[zB]??=JL[zB].lapis.map(l=>({...l,lepas:new RegExp(l.lepas)})),lapisJ=()=>lapJ?LL()[lapJ-1]:null,JB=()=>JL[zB].titik.length;
const alatJ=i=>alatDari(kz,i),polaJ=i=>{const a=alatJ(i);return a?a.jala==='helm'?/^kabuto_/:new RegExp(a.jala):/^$/},namaJ=i=>alatJ(i)?.nama??D.langkah[i].nama;
const tembusJ=(i,L=lapisJ())=>{if(!L)return false;const p=polaJ(i);return jala().some(n=>p.test(n.name)&&L.lepas.test(n.name))};
aksi.keadaanJ=()=>({i:iJ,l:lapisJ()});
// ---- kamera ----
let petiJ=new Map();const petiN=n=>{let b=petiJ.get(n);if(!b){if(n.isSkinnedMesh)n.computeBoundingBox();else n.geometry.boundingBox??n.geometry.computeBoundingBox();petiJ.set(n,b=(n.isSkinnedMesh?n:n.geometry).boundingBox.clone().applyMatrix4(n.matrixWorld))}return b};
const kotakJ=i=>{const p=i?polaJ(i):/__/,k=new THREE.Box3();for(const n of jala())if(p.test(n.name))k.union(petiN(n));const t=i&&JL[zB].titik[i-1].tinggi;if(t){k.min.y=t[0];k.max.y=t[1]}return k};
/** tempat kamera untuk bagian yang dipilih, atau untuk zirah utuh. th: arah mendatar, f: kemiringan */
function tujuanJ(th,f){if(!iJ)return{t:utuhJ.t.clone(),r:utuhJ.r,f,th};const b=kotakJ(iJ),s=b.getSize(new V3()),A=area(),tn=Math.tan(camera.fov*Math.PI/360),L=Math.abs(s.x*Math.cos(th))+Math.abs(s.z*Math.sin(th)),d=Math.abs(s.x*Math.sin(th))+Math.abs(s.z*Math.cos(th));
  const H=innerHeight,r=Math.min(utuhJ.r,Math.max(.5,Math.max(s.y*.5/tn/((A.h-atasJ())/H),L*.5/tn/(A.w/H))*(lebar()?1.28:1.14)+d*.4)),t=b.getCenter(new V3());t.y+=atasJ()/H*r*tn;return{t,r,f,th}}
// di HP disisakan tempat untuk tombol di atasnya
const atasJ=()=>lebar()?0:56;
const tnJ=()=>Math.tan(camera.fov*Math.PI/360);
/** tempat kamera untuk zirah utuh dari ukurannya dalam meter: [bawah, atas, lebar terjauh] */
function bingkaiJ([y0,y1,L]){const A=area(),H=innerHeight,tn=tnJ(),atas=atasJ(),r=Math.max((y1-y0)*.5/tn/((A.h-atas)/H),L*.5/tn/(A.w/H))*1.06+.12;return{t:new V3(0,(y0+y1)/2+atas/H*r*tn,0),r}}
const ukuranJ=()=>{const b=kotakJ(0);return[b.min.y,b.max.y,Math.max(-b.min.x,b.max.x,-b.min.z,b.max.z)*2]};
function ukurUtuh(){utuhJ=bingkaiJ(ukuranJ())}
// ---- gambar diam: mengisi bingkai selama modelnya dimuat, tepat di tempat model 3D akan muncul. Dibuat dengan npm run still ----
function pasangD(){const q=JL[zB]?.diam;if(!q||$('dmJ')||iJ||lapJ||org&&kz===zB)return;const e=el('div'),g=el('img');e.id='dmJ';g.alt='';g.src=`images/explore_${zB}.webp`;e.append(g);$('panggung').prepend(e);letakD()}
function letakD(){const g=$('dmJ')?.firstChild;if(!g)return;const q=JL[zB].diam,A=area(),s=innerHeight/2/tnJ()/bingkaiJ(q.kotak).r,[x,y,w,h]=q.petak;Object.assign(g.style,{left:A.w/2+x*s+'px',top:(A.h+atasJ())/2+y*s+'px',width:w*s+'px',height:h*s+'px'})}
function lepasD(langsung){const e=$('dmJ');if(!e||e.className&&!langsung)return;if(langsung||tenang)return e.remove();e.className='pergi';setTimeout(()=>e.remove(),260)}
// dipakai npm run still
aksi.ukuranJ=()=>({kotak:ukuranJ(),r:utuhJ.r,atas:atasJ()});
const kiniK=()=>{const s=new THREE.Spherical().setFromVector3(camera.position.clone().sub(kontrol.target));return{t:kontrol.target.clone(),r:s.radius,f:s.phi,th:s.theta}};
function pasangK(k){kontrol.minDistance=.12;kontrol.maxDistance=utuhJ.r*1.8;letakK=k;kontrol.target.copy(k.t);camera.position.setFromSphericalCoords(k.r,k.f,k.th).add(k.t);u_kotor(true)}
function keK(b,langsung){if(langsung||cepat()){kamJ=null;return pasangK(b)}const a=kiniK();b.th=a.th+(b.th-a.th)-Math.round((b.th-a.th)/Math.PI/2)*Math.PI*2;kamJ={w:0,a,b}}
function majuKJ(dt){const k=kamJ;k.w=Math.min(1,k.w+dt/.8);if(k.w>=1){kamJ=null;return pasangK(k.b)}const w=halus(k.w),c=q=>k.a[q]+(k.b[q]-k.a[q])*w;pasangK({t:k.a.t.clone().lerp(k.b.t,w),r:c('r'),f:c('f'),th:c('th')})}
kontrol.addEventListener('start',()=>{if(bab!=='jelajah')return;kamJ=letakK=null;if(turJ)turJ.diam=true});
const F0=rad(84),arahJ=i=>rad(JL[zB].titik[i-1].arah);
// ---- keadaan ----
function terapJ(langsung){const L=lapisJ();aturX(L,L?.sisa,iJ?polaJ(iJ):null,langsung||cepat());u_kunciB_('');aksi.tulisJ()}
function pilihJ(i,langsung){if(!org||i<0||i>JB())return;if(i&&!iJ){const k=kamJ?.b??letakK??kiniK();sudutJ=[k.th,k.f]}iJ=i;if(turJ)turJ.t=0;if(i&&tembusJ(i))lapJ=0;terapJ(langsung);const [th,f]=i?[arahJ(i),F0]:sudutJ??[rad(SUDUT.depan[0]),F0];keK(tujuanJ(th,f),langsung)}
function pilihLapis(l){if(!org||l===lapJ)return;lapJ=l;turJ=null;if(iJ){const h=tembusJ(iJ);if(h||l===0)return pilihJ(0)}terapJ()}
function bukaJ(){u_zum(zumT());
  // lapisan yang tertutup tidak ikut disusun saat langsung melompat ke zirah utuh, jadi disusun dulu pada saat ia baru selesai dipakai
  for(const n of new Set(LL().flatMap(l=>l.buka)))if(Z.sembunyi?.[n])tata(org,Z,Z.sembunyi[n][0]-.01,false);
  terap();org.g.updateMatrixWorld(true);petiJ=new Map();ukurUtuh();terapJ(true);const [th,f]=iJ?[arahJ(iJ),F0]:pinB&&tersusun===zB?[kiniK().th,F0]:[rad(SUDUT.depan[0]),F0];if(iJ)sudutJ??=[rad(SUDUT.depan[0]),F0];tersusun=zB;keK(tujuanJ(th,f),true)}aksi.bukaJ=bukaJ;
const ukur1=aksi.ukur;aksi.ukur=()=>{if(bab!=='jelajah'||!org||!utuhJ){ukur1();return letakD()}const k=kiniK();ukur1();ukurUtuh();if(kamJ){pasangK(k);kamJ.b=tujuanJ(kamJ.b.th,kamJ.b.f)}else{const s=letakK??k;pasangK(tujuanJ(s.th,s.f))}};
const tampil1=aksi.tampil;aksi.tampil=r=>{const dari=bkR;
  // halaman lain meneruskan jarak kamera yang sekarang, jadi kembalikan dulu ke jarak zirah utuh
  if(!pinB&&bab==='jelajah'&&org&&utuhJ){const k=kiniK();kamJ=null;pasangK({t:utuhJ.t,r:jarak,f:k.f,th:k.th})}tampil1(r);if(pinB)return;if(bab!=='jelajah'){lepasD(true);document.body.classList.remove('tundaX');if(dari.startsWith('jelajah/')){lepasX();kamJ=turJ=utuhJ=null;if(!/^(urai|bongkar)\//.test(bkR))iJ=lapJ=0}}else if(!/^(urai|bongkar)\//.test(dari)&&dari!==bkR){iJ=lapJ=0;sudutJ=null}if(bab==='jelajah'){aksi.tulisJ();pasangD()}};
// dipakai uji: gambarnya sudah selesai berubah
aksi.diamJ=()=>!!utuhJ&&!kotor&&!kamJ&&diamX();
aksi.gambarJ=()=>bab==='jelajah'&&gambarX();
const gambar2=aksi.gambar;aksi.gambar=k=>{if(bab!=='jelajah'||!org||!utuhJ){letakD();return gambar2(k)}const lama=(k-laluJ)/1000,dt=Math.min(.1,lama);laluJ=k;const gerak=!!kamJ;if(gerak)majuKJ(dt);if(!document.body.classList.contains('susun'))panaskanX();majuX(cepat()?9:dt);document.body.classList.toggle('tundaX',tundaX());if(turJ&&!turJ.diam&&!gerak&&!tenang&&!document.body.classList.contains('susun')&&(turJ.t+=Math.min(1,lama))>turJ.lama)turKe(iJ+1);
  const f=renderer.info.render.frame;gambar2(k);if(renderer.info.render.frame!==f){siapkanX(LL());lepasD();lantaiJ();titikJ()}};
// bayangan lantai: lebih kecil daripada di halaman lain, dan dipotong di tepi bingkai karena kamera bisa sangat dekat
function lantaiJ(){const e=$('lantai').style,r=$('bkF').getBoundingClientRect(),[l,t,w,h]=[e.left,e.top,e.width,e.height].map(parseFloat),k=.66,w1=w*k,h1=h*k,l1=l+(w-w1)/2,t1=t+(h-h1)/2;Object.assign(e,{left:l1+'px',top:t1+'px',width:w1+'px',height:h1+'px',clipPath:`inset(${r.top+1.5-t1}px ${l1+w1-r.right+1.5}px ${t1+h1-r.bottom+1.5}px ${r.left+1.5-l1}px)`})}
aksi.ketukJ=(x,y)=>{if(!org||!utuhJ)return null;camera.updateMatrixWorld();const h=denganLapis(lapisJ(),()=>cariJala(camera,org.g,x,y));u_kotor(true);if(!h)return null;for(let i=1;i<=JB();i++)if(polaJ(i).test(h.n.name)){turJ=null;if(i!==iJ)pilihJ(i);return namaJ(i)}return'-'+h.n.name};
// ---- titik bernomor ----
const vJ=new V3(),nJ=new V3(),mJ=new V3();function titikJ(){const W=$('ttkB');if(!W)return;const on=!iJ&&!lapJ;W.hidden=!on;for(const b of document.querySelectorAll('[data-x=jsudut]')){const th=kamJ?.b.th??kiniK().th,x=(th-rad(SUDUT[b.dataset.i][0]))/Math.PI/2;b.setAttribute('aria-pressed',String(Math.abs(x-Math.round(x))<.09))}if(!on)return;
  const k='j'+zB+BHS;if(W._i!==k){W._i=k;W.replaceChildren(...JL[zB].titik.map((q,j)=>{const b=el('button','ttk nmJ');b.append(el('i','',String(j+1)));b.setAttribute('aria-label',namaJ(j+1));b.onclick=()=>{turJ=null;pilihJ(j+1)};b._q=q;return b}))}
  const r=$('panggung').getBoundingClientRect();for(const b of W.children){vJ.fromArray(b._q.p);nJ.copy(camera.position).sub(vJ).normalize();const s=nJ.dot(mJ.fromArray(b._q.n).normalize());vJ.project(camera);const x=(vJ.x+1)/2*innerWidth,y=(1-vJ.y)/2*innerHeight;b.style.visibility=s>.2&&x>r.left&&x<r.right&&y>r.top&&y<r.bottom?'visible':'hidden';b.style.transform=`translate(${x}px,${y}px)`}}
// ---- tur ----
function turKe(i){if(i>JB()){turJ=null;return pilihJ(0)}if(lapJ)lapJ=0;turJ={t:0,lama:4+D.langkah[i].teks.length*.05,diam:false};pilihJ(i)}
// ---- tulisan ----
const gbr=i=>`<span class="at at-${D.atlas}" style="background-position:${letak(D.langkah[i].petak)}"></span>`;
const nomorL=()=>[Dw('Utuh','Whole'),...LL().map(l=>Tb(l.n))];
const mistarJ=hp=>{const N=nomorL(),n=N.length;return`<div class="mis misJ">${N.map((x,j)=>`<button data-x="jlapis" data-i="${j}" aria-label="${x}"${j===lapJ?' aria-current="step"':''}><i></i></button>`).join('')}<svg viewBox="0 0 26 34" aria-hidden="true" style="left:${(lapJ+.5)/n*100}%"><path d="M2 2h22v17L13 32 2 19z" fill="#8f2718" stroke="#2b2018" stroke-width="1.600"/></svg></div><div class="misk miskJ" aria-hidden="true">${N.map((x,j)=>hp&&j!==lapJ&&j&&j<n-1?'':j===lapJ?`<b>${x}</b>`:`<span>${x}</span>`).join('')}</div>`};
const bongkarJ=()=>{const a=alatJ(iJ);return a?tbB(a.jala==='helm'?Dw('Bongkar helmnya','Take the helmet apart'):Dw('Bongkar bagian ini','Take this apart'),a.jala==='helm'?'r:bongkar/'+zB:'r:urai/'+a.id):''};
const turT=()=>`<div class="brs2">${tbB(Dw('Hentikan tur','Stop the tour'),'jhenti')}${tbB(iJ<JB()?Dw('Berikutnya','Next'):Dw('Selesai','Finish'),'jmaju',1)}</div>`;
const sudutT=()=>`<div class="sdtJ" role="group" aria-label="${Dw('Sudut pandang','Viewpoint')}">${Object.entries(SUDUT).map(([i,q])=>`<button data-x="jsudut" data-i="${i}" aria-pressed="false">${Tb(q[1])}</button>`).join('')}</div>`,tombolT=()=>tbB(Dw('Tur','Tour'),'jtur',1);
const pembukaJ=()=>`<h1>${Dw('Jelajahi zirahnya','Explore his armour')}</h1>`,ajakJ=()=>`<p>${Dw('Pilih satu bagian, atau geser penanda di bawah untuk melihat lapisan di dalamnya.','Choose a part, or move the marker below to see the layers inside.')}</p>`;
// sebelum modelnya ada: susunannya sudah seperti halaman jadi, supaya bingkainya tidak berubah ukuran saat daftarnya muncul
function kerangkaJ(){const hp=!lebar(),k='kerangka|'+[zB,BHS,hp].join('|');if(k===kunciB_)return;u_kunciB_(k);const N=JL[zB].titik,d=$('hal').dataset;d.bagian=d.lapis=0;isiH('bkF',sudutT()+(hp?tombolT():''));isiH('bkB',mistarJ(hp));
  isiH('bkT',hp?`<div class="ptJ" aria-hidden="true">${N.map(()=>'<button disabled tabindex="-1"></button>').join('')}</div>`:pembukaJ()+ajakJ()+`<div class="dftJ" aria-hidden="true">${N.map((_,j)=>`<div class="brJ"><i>${j+1}</i></div>`).join('')}</div>`);isiH('bkA','');letakB();letakD()}
aksi.tulisJ=()=>{if(!$('bkT'))return;if(!org||!utuhJ){if(!iJ&&!lapJ)kerangkaJ();return}const hp=!lebar(),k=['jelajah',zB,iJ,lapJ,!!turJ,BHS,hp,!!IV].join('|');if(k===kunciB_)return;u_kunciB_(k);const L=lapisJ(),l=iJ?D.langkah[iJ]:null,H=$('hal'),n=JB();H.dataset.bagian=iJ;H.dataset.lapis=lapJ;
  const fk=document.activeElement?.closest?.('#hal [data-x]'),fx=fk&&[fk.dataset.x,fk.dataset.i];
  const sm=Dw('Lihat sumbernya','See the sources'),lihat=L?tbB(Dw('Lihat ','See: ')+namaJ(L.lihat).toLowerCase(),'jlihat'):'';
  isiH('bkF',sudutT()+(hp&&!turJ?tombolT():''));
  isiH('bkB',hp&&iJ?'':mistarJ(hp));let T,A='';
  if(hp)T=iJ?`<div class="segaris atsJ"><span>${Dw(`Bagian ${iJ} dari ${n}`,`Part ${iJ} of ${n}`)}</span><span class="pnhJ"><button data-x="jmundur" aria-label="${Dw('Bagian sebelumnya','Previous part')}"${iJ>1?'':' disabled'}>${ikB(KIRIB)}</button><button data-x="jmaju" aria-label="${Dw('Bagian berikutnya','Next part')}"${iJ<n||turJ?'':' disabled'}>${ikB(KANANB)}</button><button data-x="jtutup" aria-label="${Dw('Tutup','Close')}">${ikB(SILANG)}</button></span></div><h2>${esc(namaJ(iJ))}</h2><p class="jwb">${esc(l.teks)}</p>${prkB(l.keyakinan,sm)}${turJ?turT():bongkarJ()}`
    :L?`<p class="jwb">${esc(Tb(L.t))}</p>${prkB(L.y,sm)}${lihat}`:`<div class="ptJ">${JL[zB].titik.map((_,j)=>`<button data-x="jbagian" data-i="${j+1}" aria-pressed="false">${gbr(j+1)}${esc(namaJ(j+1))}</button>`).join('')}</div>`;
  else{const br=i=>{const tb=tembusJ(i),b=`<button class="brJ${tb?' pudarJ':''}" data-x="jbagian" data-i="${i}" aria-pressed="${i===iJ}"><i>${i}</i>${gbr(i)}<b>${esc(namaJ(i))}</b>${tb?`<em class="tbs">${L.sisa?Dw('tembus','see-through'):Dw('dilepas','taken off')}</em>`:''}</button>`;return i===iJ?`<section class="bukaJ"><h2>${b}</h2><button class="tutupB" data-x="jtutup" aria-label="${Dw('Tutup','Close')}">${ikB(SILANG)}</button><p>${esc(l.teks)}</p>${prkB(l.keyakinan,sm)}${bongkarJ()}</section>`:b};
    T=`${pembukaJ()}${iJ?'':L?`<p>${esc(Tb(L.t))}</p>${prkB(L.y,sm)}`:ajakJ()}<div class="dftJ${iJ||L?' rapatJ':''}">${JL[zB].titik.map((_,j)=>br(j+1)).join('')}</div>`;
    A=turJ?turT():L&&!iJ?lihat:tbB(Dw(`Mulai tur ${n} bagian`,`Start the ${n}-part tour`),'jtur',1)}
  const e=$('bkT'),lama=e._x;isiH('bkT',T);isiH('bkA',A);if(lama!==T){e.scrollTop=0;if(iJ&&!hp)e.querySelector('.bukaJ')?.scrollIntoView({block:'nearest'})}letakB();lanjutB();titikJ();
  if(fx&&!document.activeElement?.closest('#hal [data-x]'))(document.querySelector(`#hal [data-x="${fx[0]}"]${fx[1]!=null?`[data-i="${fx[1]}"]`:''}:not([disabled])`)??e).focus({preventScroll:true})};
Object.assign(AKS,{jbagian:e=>{const i=+e.dataset.i;turJ=null;pilihJ(i===iJ?0:i)},jtutup:()=>{turJ=null;pilihJ(0)},jlapis:e=>pilihLapis(+e.dataset.i),jlihat:()=>{const l=lapisJ();if(!l)return;turJ=null;if(tembusJ(l.lihat))return;if(l.sisa&&lapJ<LL().length&&!tembusJ(l.lihat,LL().at(-1)))lapJ=LL().length;pilihJ(l.lihat)},
 jsudut:e=>{const th=rad(SUDUT[e.dataset.i][0]);if(!org||!utuhJ)return;if(turJ)turJ.diam=true;keK(tujuanJ(th,F0));titikJ();u_kotor(true)},jtur:()=>{if(org)turKe(1)},jhenti:()=>{turJ=null;pilihJ(0)},jmaju:()=>turJ?turKe(iJ+1):pilihJ(Math.min(JB(),iJ+1)),jmundur:()=>pilihJ(Math.max(1,iJ-1))});
// penanda penggaris bisa digeser
let geserJ=false;const keRuas=e=>{const m=document.querySelector('.misJ');if(!m)return;const r=m.getBoundingClientRect(),n=nomorL().length;pilihLapis(Math.min(n-1,Math.max(0,Math.floor((e.clientX-r.left)/r.width*n))))};
document.addEventListener('pointerdown',e=>{geserJ=!!e.target.closest?.('.misJ');});document.addEventListener('pointermove',e=>{if(geserJ&&e.buttons)keRuas(e)});for(const n of ['pointerup','pointercancel'])document.addEventListener(n,()=>{geserJ=false});
addEventListener('keydown',e=>{if(e.key==='Escape'&&bab==='jelajah'&&iJ&&!$('bkP').open){turJ=null;pilihJ(0)}});
