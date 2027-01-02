import * as THREE from 'three';
import {KELUARGA} from '../data/content.js';
import {aksi} from '../actions.js';
import {Z,org,mode,u_mode,t,tuju,u_tuju,zum,u_zum,kotor,u_kotor,u_dariS,u_slotKe,u_kunciTulis,tMau,u_tMau,otomatis,u_otomatis,terpilih,kam,u_kam,u_duo,benda,u_benda,topengBaru,u_topengBaru,didalam,tanpa,rute,u_rute,u_sebelum,rkO} from '../state.js';
import {$,daftarkan,statis,renderer,scene,camera,kontrol} from './base.js';
import {ZIRAH} from './wear.js';
import {utama,lajuPakai} from './dressing.js';
import {lebar,KET,WIL,GE,gambarOrdo,gambarDaftar,pilihan,gambarRak} from '../ui/collection.js';
import {henti,area,sembunyi,terap,zumT,letakLantai,setT,menuju,laju,hapusPilih,letakTitik,bukaTur,keHenti,majuKam,titikTur,sisiB,majuB,lebarB,bukaAlat} from './stage.js';
import {bukaUrai} from './explode.js';
import {DG,keluarG,bukaPose} from '../pose/pose.js';
import {TKA,bukaTukar,gambarSusunan} from '../swap/swap.js';
import {lap,topeng,kepala,mataT,mataK,mataR,rt,gabung,sg,cg,yaw,pitch,lawan,bukaDalam,keluarDalam} from './helmet-view.js';

// ==== ukuran, gambar, rute ====
function ukur(){const w=innerWidth,h=innerHeight;if(!w||!h||mode==='layar')return;u_kotor(true);renderer.setSize(w,h,false);const pr=renderer.getPixelRatio();rt.forEach(r=>r.setSize(w*pr,h*pr));u_topengBaru(true);const A=area(),x=w/2-(A.l+A.w/2),y=h/2-(A.t+A.h/2);
  for(const k of [camera,mataK,mataR,mataT]){k.aspect=w/h;k.setViewOffset(w,h,x,y,w,h);k.updateProjectionMatrix()}
  if(mode==='tur'){const r=Math.min(A.w,A.h)*.96;$('bulat').style.cssText=`left:${A.l+A.w/2-r/2}px;top:${A.t+A.h/2-r/2}px;width:${r}px;height:${r}px`}
  if(mode==='banding'){const b=$('belah').style;b.left=b.top=0;b.width=lebarB()+'px';b.height=(lebar()||w>h?h:A.t+A.h+24)+'px'}
  if(!didalam&&org){if(mode==='tur')keHenti(henti,true);else terap()}}aksi.ukur=ukur;
camera.position.set(.42,.10,.95);addEventListener('resize',()=>{u_kunciTulis('');u_slotKe(-1);aksi.ukur()});new ResizeObserver(()=>aksi.ukur()).observe($('panggung'));
let lalu=0,akhir='';
function gambar(kini){const lama=Math.min(.45,(kini-lalu)/1000),dt=Math.min(.12,lama);lalu=kini;if(mode==='layar')return;
  if(didalam){const q=[yaw,pitch,tanpa,!!lawan].join();if(q===akhir&&!topengBaru)return;akhir=q;kepala.rotation.set(-pitch,yaw,0,'YXZ');gabung.material.uniforms.k.value=tanpa?1:0;renderer.toneMapping=THREE.NoToneMapping;
    if(topengBaru){u_topengBaru(false);[mataK,mataR].forEach((k,i)=>{renderer.setRenderTarget(rt[i]);renderer.render(topeng,k)})}
    renderer.setRenderTarget(rt[2]);renderer.render(lap,mataT);renderer.toneMapping=THREE.ACESFilmicToneMapping;renderer.setRenderTarget(null);renderer.render(sg,cg);return}
  if(!org){if(kotor){u_kotor(false);renderer.clear()}return}
  if(tuju!==null&&(mode==='pakai'||mode==='bongkar'||mode==='urai')&&(mode!=='urai'||benda)){const s=tuju-t,l=(otomatis?dt*1.3:lama*laju)*(mode==='bongkar'?1.1:mode==='urai'?1.3:mode==='pakai'&&laju<1.2&&s>0&&t%1<.9999&&utama(org,Z,Math.floor(t+1e-4))?lajuPakai(org,Z,t):(Z.ks&&t>10.99&&t<12||Z===ZIRAH.mamluk&&t>8.99&&t<10||Z.lambat&&t>Z.lambat[0]&&t<Z.lambat[1])?.45:.9);if(Math.abs(s)<=l){const v=tuju;u_tuju(null);u_otomatis(false);u_kunciTulis('');setT(v)}else setT(t+Math.sign(s)*l)}
  if(mode==='banding'){if(!sisiB)return;let u=kontrol.update();if(sisiB.p<1){majuB(dt);u=true}if(u||kotor){u_kotor(false);aksi.gambarB()}return}
  if(mode==='pakai'){const z=zumT();if(z!==zum){const l=dt*1.5;u_zum(Math.abs(z-zum)<=l?z:zum+Math.sign(z-zum)*l);terap()}}
  if(mode==='tur'&&kam)majuKam(dt);
  if(kontrol.update()||kotor){u_kotor(false);if(!aksi.gambarJ())renderer.render(scene,camera);if(mode==='pakai')letakLantai();if(terpilih)letakTitik(camera,0,innerWidth);else titikTur()}}aksi.gambar=gambar;
u_rute('');u_sebelum('');const kembaliKe=r=>{$('kb').href='#'+r;$('kb').dataset.ke=r};aksi.kembaliKe=kembaliKe;
function pergi(r,ganti){if(r===rute)return;try{history[ganti?'replaceState':'pushState'](null,'','#'+r)}catch{}aksi.tampil(r)}aksi.pergi=pergi;
const LAMA={samurai:'zirah/samurai',mamluk:'zirah/mamluk',ksatria:'zirah/ksatria'};
function tampil(r){r=(LAMA[r]??r).replace(/^gerak\//,'pose/');let [a,b]=r.split('/');if(!['peta','eropa','afrika','ordo-templar','susunan','tokoh','daftar','inventaris','bandingkan','zirah','bongkar','tur','dalam','benda','urai','pose','tukar','kuda','rakit','bergerak'].includes(a)||a==='bergerak'&&!aksi.GRZ[b]||a==='rakit'&&!aksi.RKA[b]||a==='pose'&&!DG[b]?.pose||a==='kuda'&&!DG[b+'_mounted']?.pose||a==='tukar'&&!TKA[b]||['zirah','bongkar','tur','dalam'].includes(a)&&!ZIRAH[b]||a==='bongkar'&&ZIRAH[b].helm===false){a=r='peta'}
  if(mode==='pose')keluarG();if(rkO)aksi.keluarR(1);aksi.keluarGr();u_sebelum(rute);u_rute(r);if(benda&&a!=='benda'&&a!=='urai'){benda.G.visible=false;u_benda(null)}if(didalam)keluarDalam();u_kam(null);u_otomatis(false);const id={'ordo-templar':'ordo',inventaris:'rak'}[a]??a,tiga=['bandingkan','zirah','bongkar','tur','dalam','benda','urai','pose','tukar','kuda','rakit','bergerak'].includes(a);
  for(const s of document.querySelectorAll('.layar'))s.hidden=s.id!==(tiga?'ruang':id);$('gl').hidden=!tiga;document.body.toggleAttribute('data-gl',tiga);document.body.dataset.layar=id;$('bawah').hidden=!['peta','daftar','rak','bandingkan'].includes(id);
  for(const n of document.querySelectorAll('nav a'))n.dataset.ke===({eropa:'peta',afrika:'peta','ordo-templar':'peta',susunan:'peta',tokoh:'peta',zirah:'peta',tukar:'peta',tur:'peta',bongkar:'peta',dalam:'peta',benda:'inventaris',urai:'inventaris'}[a]??a)?n.setAttribute('aria-current','page'):n.removeAttribute('aria-current');
  if(a==='ordo-templar'){u_dariS(false);gambarOrdo()}if(a==='susunan')gambarSusunan();
  if(!tiga){hapusPilih();sembunyi();u_mode('layar');u_tuju(null);document.body.dataset.mode='layar';$('titik').hidden=$('lantai').hidden=$('belah').hidden=$('bulat').hidden=true}
  if(a==='peta')aksi.gambarPeta();if(a==='eropa')aksi.gambarEropa();if(a==='daftar')gambarDaftar();if(a==='inventaris')gambarRak();
  if(a==='zirah'){const m=tMau;u_tMau(null);aksi.bukaZirah(b,'pakai').then(()=>{if(m&&rute===r&&org){setT(m-1);menuju(m)}})}if(a==='bongkar')aksi.bukaZirah(b,'bongkar');if(a==='tur')bukaTur(b);if(a==='dalam')bukaDalam(b);if(a==='benda')bukaAlat(b);if(a==='urai')bukaUrai(b);if(a==='pose')bukaPose(b);if(a==='tukar')bukaTukar(b);if(a==='rakit')aksi.bukaRakit(b);if(a==='bergerak')aksi.bukaGr(b);if(a==='kuda')bukaPose(b,'_mounted');if(a==='bandingkan')aksi.banding()}aksi.tampil=tampil;
document.addEventListener('click',e=>{const a=e.target.closest('[data-ke]');if(!a||e.ctrlKey||e.metaKey||e.shiftKey)return;e.preventDefault();if(a.dataset.duo){u_duo(a.dataset.duo.split(','))}aksi.pergi(a.dataset.ke)});
const dariAlamat=()=>{const r=aksi.alamatR();if(r!==rute)aksi.tampil(r)};addEventListener('popstate',dariAlamat);addEventListener('hashchange',dariAlamat);
daftarkan('KET',{KET:Object.values(KET).map(o=>o)});daftarkan('WIL',{isi:WIL});daftarkan('GE',{isi:Object.values(GE)});statis();
pilihan($('zs'));
const UJI=false;
// ---- bab di halaman tiap zirah ----
const BABB=[['siapa',['Siapa dia','Who he was']],['jelajah',['Jelajahi','Explore']],['zirah',['Memakai zirahnya','Putting it on']],['pose',['Bertempur','In battle']],['sumber',['Dari mana kita tahu','How we know']]];
const FAM=[KELUARGA,['hospitaller1250','hospitaller'],['samurai','masamune','tadakatsu']];

export {dariAlamat,UJI,BABB,FAM};
