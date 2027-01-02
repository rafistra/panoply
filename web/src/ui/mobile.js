import {aksi} from '../actions.js';
import {org,mode,kotor,u_kotor,kz,didalam,bkR} from '../state.js';
import {renderer,scene,camera,susunBahan,kontrol,kunci,HPr} from '../engine/base.js';
import {kamB,sisiB} from '../engine/stage.js';
import {rt} from '../engine/helmet-view.js';

// ==== ringan di HP: bahan disusun tanpa membekukan layar, ketajaman turun hanya saat bergerak di HP yang lambat ====
renderer.debug.checkShaderErrors=false;
if(HPr){kunci.shadow.mapSize.set(1024,1024);for(const r of rt)r.samples=2}
const prB=renderer.getPixelRatio(),matS=new WeakMap();let prK=prB,prN=prB,laluR=0,emaR=0,nR=0,runR=0,diamR=0,susunB=null,lihatR='';
const aturPr=v=>{if(v!==prN){prN=v;renderer.setPixelRatio(v);u_kotor(true)}};
const bahanBaru=()=>{const L=[];scene.traverse(n=>{if(n.isMesh)for(const m of [].concat(n.material))if(matS.get(m)!==m.version)L.push(m)});return L};
// lapisan luar digambar lebih dulu, jadi bagian yang tertutup tidak ikut dihitung
const URL_=['gada','tombak','perisai','helm','kabuto','sode_ki','sode_ka','rompiatas','jubah','mantel','sarung_sabuk','pedang','sarung','yumi','panah','ebira','tachi','dada','do','waidate','kering','lutut','tudungb','tudungr','tudung','rompi','mitten','kote','suneate','baju','topi','gambeson','hitatare','celana','sepatu','eboshi','tangan','manekin','braies'],URM_={zirah:17,sabuk:15,lidah_wadah:14,lidah_tabung:14,deel:26,deelketiak:26,selempang:25,gutul:27,bahu_ki:9,bahu_ka:9,busur:10,wadah:11,tabung:11,hiyasa:14,gantungan:14,jawshan:17,qaba:26,tirazlengan:25,khuff:27,zirh:29,qamis:33,qamisketiak:33,sirwal:34,aketon:18,aketonatas:19,coif:24,hose:30,kemeja:33,talihose:31,buckler:8,tarik:5,lepas:5,baut:6,tunik:27,tunikatas:26,empuk:24,bajuatas:17,ventail:14,winingas:28,taji:20,shitagi:33,hakama:32,kyahan:31,tabi:30,waraji:20,lengandalam:33,haidate:17,obi:13,bahukain:28,katana:8,wakizashi:11,selempang:16,hachimaki:24,menpo:13},urutS=new WeakSet();
const urutkanR=()=>{for(const o of [org,...(sisiB??[]).map(s=>s.o)])if(o?.lap&&!urutS.has(o)){urutS.add(o);for(const n in o.lap){const i=URL_.indexOf(n),r=i<0?URM_[n]??22:i;o.lap[n].traverse?.(m=>{if(m.isMesh&&!m.material.transparent&&!m.renderOrder)m.renderOrder=/^(braies|tubuh|telapak_kaki)/.test(m.name)?40:r+1})}}};
const gambar1=aksi.gambar;aksi.gambar=k=>{
  if(susunB)return;
  if(kotor&&org&&!didalam&&mode!=='layar'){urutkanR();const L=bahanBaru();if(L.length){const s=bkR+'|'+(org===null?'':kz);if(s!==lihatR){renderer.setScissorTest(false);renderer.clear();document.body.classList.add('susun')}
    susunB=Promise.race([susunBahan(mode==='banding'?kamB:camera),new Promise(r=>setTimeout(r,9000))]).catch(()=>{}).then(()=>{for(const m of L)matS.set(m,m.version);susunB=null;u_kotor(true);document.body.classList.remove('susun')});return}lihatR=bkR+'|'+kz}
  if(runR>1&&prN!==prK&&!didalam)aturPr(prK);else if(!runR&&prN!==prB&&k-laluR>200&&!didalam)aturPr(prB);
  for(const o of [org,...(sisiB??[]).map(s=>s.o)])if(o?.lap?.tarik05)for(const n in o.lap)if(n.startsWith('tarik')){const t=o.kel[n].position.y>-50;for(const m of o.lap[n].children)m.visible=t}
  const f=renderer.info.render.frame;gambar1(k);if(renderer.info.render.frame===f){if(++diamR>3)runR=0;return}
  if(runR>1){const d=Math.min(250,k-laluR);emaR=nR++?emaR*.8+d*.2:d;if(nR>7&&emaR>25&&prK>1.25){prK=Math.max(1.25,prK-.4);if(prK<prB)kontrol.enableDamping=false;nR=0}}runR++;diamR=0;laluR=k};
aksi.gambarPeta=()=>{};aksi.gambarEropa=()=>{};
kontrol.addEventListener('change',()=>{u_kotor(true)});

export {susunB};
