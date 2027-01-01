import {bahan as PBH,lambang as PLB} from '../data/materials.json';
import {ttK,rkS} from '../state.js';
import {Dw,tex,B,buangBahan} from '../engine/base.js';
import {BV,ZIRAH,resepB,capKain,capLambang} from '../engine/wear.js';
import {Tb} from '../ui/atlas.js';

// ==== kain, besi, dan lambang pilihan sendiri. bentuk bendanya tetap; yang diganti hanya bahannya, dan semuanya diambil dari data/materials.json ====
// rkS.w = {slot: kunci bahan}, rkS.l = kunci lambang di baju luar ('polos' = tanpa lambang)
const LOGAMW=new Set(['helm','pelat','rantai','lengan','tangan','pkaki','rkaki','tudung']),KAINW=new Set(['kain','mantel','pelat','bantal','dalam','kaus','tudung']);
// benda yang bahannya berupa gambar, kulit, atau sisik berlapis warna: bahannya belum bisa diganti
const TETAPW=new Set(['richard.mantel','richard.tunik','kirasir.jaket','samurai.helm','masamune.helm','mongol.helm']),KAINB=new Set(['panah.tudung','templar1300.rompi']);
const jenisW=(s,i)=>!i||i==='tanpa'||TETAPW.has(i)?null:KAINB.has(i)?'kain':LOGAMW.has(s)?'logam':KAINW.has(s)?'kain':null;
const pilihanW=j=>Object.keys(PBH).filter(k=>PBH[k].rakit===j),adaLb=(s,i)=>s==='kain'&&!!i&&i!=='tanpa'&&i!=='templar1283.jubah';
const sahW=(s,i,w)=>!!PBH[w]?.rakit&&PBH[w].rakit===jenisW(s,i),sahLb=l=>l==='polos'||!!PLB[l];
// pilihan yang masih berlaku untuk susunan S
const aktifW=(S=rkS)=>Object.entries(S.w??{}).filter(([s,w])=>sahW(s,S[s],w)),lambangW=(S=rkS)=>S.l&&sahLb(S.l)&&adaLb('kain',S.kain)?S.l:null,adaW=(S=rkS)=>aktifW(S).length>0||!!lambangW(S);

// ---- memasang: bahan asli disalin, lalu dikembalikan sebelum badan ditata lagi ----
let pasangW=[];const salinanW=new WeakMap();
function lepasW(){for(const [m,a] of pasangW)m.material=a;pasangW=[]}
const bukanKain=/lambang|pinggir|__bis|__lis|lipit|lipat|pita|tali|sabuk|kulit|lilit/,bukanBaja=/kuningan|emas|perunggu|perak|pita|jambul|paku|logam|tepi|salib|lamelar|taji/;
// gambar helm sudah berwarna baja, jadi warnanya dihitung terhadap abu-abu rata-rata gambar itu
const BAJAW=.33,KASARW=.41;
function salinW(asli,f,l,logam){const k=(f??'')+'|'+(l??'');let K=salinanW.get(asli);if(!K)salinanW.set(asli,K={});if(K[k])return K[k];const m=asli.clone(),q=PBH[f],lama=asli.onBeforeCompile,kunci=asli.customProgramCacheKey.call(asli);
  const ganti=q&&!logam&&asli.userData.tk&&q.tekstur?{uN:{value:tex(q.tekstur+'_n.webp')},uW:{value:tex(q.tekstur+'_w.jpg')},uS:{value:1/q.ubin},uK:{value:q.kuat}}:q&&logam&&asli.userData.tk==='steel'?{uS:{value:1/q.ubin},uK:{value:q.kuat}}:null;
  if(q){m.color.set(q.warna);if(logam&&asli.map){m.color.multiplyScalar(1/BAJAW);m.roughness=q.kasar/KASARW}else m.roughness=logam&&asli.userData.tk==='mail'?Math.max(q.kasar,.34):q.kasar}
  m.onBeforeCompile=(s,r)=>{lama.call(asli,s,r);if(ganti)Object.assign(s.uniforms,ganti);if(l)s.fragmentShader=s.fragmentShader.replace(/\/\*salib\*\/[^]*?\/\*akhir\*\//,'')};m.customProgramCacheKey=()=>kunci+(l?'|polos':'');
  if(l&&l!=='polos')capKain(m,[capLambang(l)]);
  asli.addEventListener('dispose',()=>{salinanW.delete(asli);buangBahan(m)});return K[k]=m}
// G: [[slot, kelompok jala]] yang sedang terlihat
function hiasW(G){const W=Object.fromEntries(aktifW()),l=lambangW();for(const [s,g] of G){const f=W[s],lb=s==='kain'?l:null;if(!g||!f&&!lb)continue;const logam=jenisW(s,rkS[s])==='logam';g.traverse(m=>{if(!m.isMesh||Array.isArray(m.material))return;const a=m.material,n=m.name;
    if(lb&&/__lambang/.test(n)){m.visible=false;return}
    const kena=logam?a.metalness>.5&&!bukanBaja.test(n):!!a.userData.tk&&a.metalness<.5&&!bukanKain.test(n),utama=lb&&/^jubah(__wol)?~*$/.test(n);if(!(kena&&f)&&!utama)return;
    pasangW.push([m,a]);m.material=salinW(a,kena?f:null,utama?lb:null,logam)})}}

// ---- pilihan di panel ----
const terang=h=>{const [r,g,b]=[1,3,5].map(i=>parseInt(h.slice(i,i+2),16)/255);return .3*r+.59*g+.11*b};
// lambang yang warnanya hampir sama dengan kainnya tidak terlihat, jadi kainnya ikut diganti ke kain ordonya
const warnaKain=i=>{const z=i.split('.')[0];return resepB(ZIRAH[z]?.bahan?.wol)?.warna??'#'+(BV[z]?.jubah??B.jubah)().color.getHexString()};
function gantiLb(l){if(!l)return{l:undefined};const q=PLB[l],w=rkS.w?.kain,h=w?PBH[w].warna:warnaKain(rkS.kain);return q&&h&&Math.abs(terang(q.bentuk[0].warna)-terang(h))<.25?{l,w:{...rkS.w,kain:q.kain}}:{l}}
function gantiW(s,f){const w={...rkS.w};if(f)w[s]=f;else delete w[s];return{w:Object.keys(w).length?w:undefined}}
// satu jenis besi untuk semua bagian besi yang sedang dipakai. ada: masih ada bagian yang berbeda
function semuaW(f){const L=[...LOGAMW].filter(s=>jenisW(s,rkS[s])==='logam');return{ada:L.some(s=>rkS.w?.[s]!==f),q:{w:{...rkS.w,...Object.fromEntries(L.map(s=>[s,f]))}}}}
// benda di satu slot diganti: bahan pilihan untuk benda lama tidak ikut
const tanpaW=L=>{const w={...rkS.w};for(const s of L)delete w[s];return{w:Object.keys(w).length?w:undefined,...(L.includes('kain')?{l:undefined}:{})}};
const gbrLb=q=>{const P=q.bentuk.flatMap(b=>b.poli),r=Math.max(...P.map(p=>Math.max(Math.abs(p[0]),Math.abs(p[1]))))*1.15;return`<svg viewBox="${-r} ${-r} ${2*r} ${2*r}" width="40" height="40" aria-hidden="true" style="background:${PBH[q.kain].warna}">${q.bentuk.map(b=>`<path d="M${b.poli.map(([x,y])=>x+' '+-y).join('L')}z" fill="${b.warna}"/>`).join('')}</svg>`};
const cntW=(f)=>{const q=PBH[f];return`<i style="background:${q.logam?`linear-gradient(135deg,color-mix(in srgb,${q.warna} 55%,#fff),${q.warna} 45%,color-mix(in srgb,${q.warna} 60%,#000))`:q.warna}"></i>`},asliW=`<i class="asl"></i>`;
const barW=(j,x)=>`<p class="bhJ">${j}</p><div class="bhW" role="group" aria-label="${j}">${x}</div>`,tbW=(x,i,on,g,n)=>`<button data-x="${x}" data-i="${i}" aria-pressed="${on}">${g}<span>${n}</span></button>`;
function panelW(s){if(ttK)return'';const i=rkS[s],j=jenisW(s,i),f=rkS.w?.[s];let h='';
  if(j)h+=barW(j==='kain'?Dw('Kain','Cloth'):Dw('Besi','Metal'),tbW('rkw','',!f,asliW,Dw('Asli','Original'))+pilihanW(j).map(k=>tbW('rkw',k,f===k,cntW(k),Tb(PBH[k].n))).join(''))+(f&&j==='logam'&&semuaW(f).ada?`<button class="bhS" data-x="rkws">${Dw('Pakai di semua besi','Use on all metal')}</button>`:'');
  if(adaLb(s,i))h+=barW(Dw('Lambang','Emblem'),tbW('rkb','',!rkS.l,asliW,Dw('Asli','Original'))+tbW('rkb','polos',rkS.l==='polos',`<i class="pls"></i>`,Dw('Polos','Plain'))+Object.entries(PLB).map(([k,q])=>tbW('rkb',k,rkS.l===k,gbrLb(q),Tb(q.n))).join(''));
  return h}

export {sahW,sahLb,aktifW,lambangW,adaW,lepasW,hiasW,gantiLb,gantiW,semuaW,tanpaW,panelW};
