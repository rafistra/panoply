// membandingkan rupa dua hasil bangun piksel demi piksel: node tests/visual.mjs <acuan> <baru> [--semua] [--lebar 1280|390] [--bagian i/n]
import fs from 'node:fs';import path from 'node:path';import pixelmatch from 'pixelmatch';import {PNG} from 'pngjs';import {server,AKAR} from '../tools/serve.mjs';import {luncurkan} from './launch.mjs';import {SEMUA,RINGKAS,UKURAN} from './routes.mjs';
const A=process.argv.slice(2),opsi=n=>{const i=A.indexOf(n);return i<0?null:A.splice(i,2)[1]},ada=n=>{const i=A.indexOf(n);return i>=0&&!!A.splice(i,1)};
const semua=ada('--semua'),lebar=+(opsi('--lebar')??0),[bi,bn]=(opsi('--bagian')??'1/1').split('/').map(Number),F=A.map(f=>path.resolve(f));
if(F.length!==2||F.some(f=>!fs.existsSync(path.join(f,'index.html')))){console.error('PAKAI: node tests/visual.mjs <acuan> <baru>. Keduanya harus berisi index.html. Acuan dibuat dengan: npm run acuan');process.exit(2)}
const BEDA=path.join(AKAR,'.reference/diff'),lama=ms=>new Promise(r=>setTimeout(r,ms));let buruk=0,jumlah=0,ulang=0;const b=await luncurkan();

// tiap sisi dilayani dari folder induknya, jadi situs selalu dibuka di subfolder seperti di GitHub Pages
async function sisi(folder,[W,H,bahasa]){const hilang=new Set(),galat=[],s=server(path.dirname(folder),hilang);await new Promise(r=>s.listen(0,'127.0.0.1',r));const nama=encodeURIComponent(path.basename(folder)),url=`http://localhost:${s.address().port}/${nama}/`;
  const konteks=async bhs=>{const c=await b.newContext({viewport:{width:W,height:H},hasTouch:W<900,isMobile:W<900,reducedMotion:'reduce'});if(bhs)await c.addInitScript(x=>{localStorage.getItem('bahasa')??localStorage.setItem('bahasa',x)},bhs);const p=await c.newPage();p.on('pageerror',e=>galat.push(e.message));p.on('console',m=>m.type()==='error'&&!/404/.test(m.text())&&galat.push(m.text().slice(0,200).replaceAll(url,'')));return p};
  return{url,konteks,galat,hilang:()=>[...hilang].map(u=>u.replace(`/${nama}/`,'')),tutup:()=>s.close()}}
// siap: tidak memuat lagi, huruf dan gambar lengkap, dan tiga tangkapan berturut-turut sama
async function potret(p){await p.waitForFunction(()=>self.__p,null,{timeout:60000});await lama(400);await p.waitForFunction(()=>document.getElementById('tunggu').hidden,null,{timeout:90000});
  await p.waitForFunction(()=>document.fonts.status==='loaded'&&[...document.images].every(i=>i.loading==='lazy'||i.complete),null,{timeout:30000});
  let g=await p.screenshot({animations:'disabled',timeout:90000}),sama=1;for(let n=0;n<20;n++){await lama(400);const s=await p.screenshot({animations:'disabled',timeout:90000});sama=s.equals(g)?sama+1:1;g=s;if(sama===3)return PNG.sync.read(g)}throw new Error('tidak pernah diam')}
// Beda diperiksa lagi, paling banyak tiga kali. bukaBaru membuka halaman itu sebagai kunjungan pertama di konteks baru, karena situs lama sendiri kadang menggambar
// kunjungan pertama bergerak/hospitaller sedikit berbeda. Cacat yang selalu muncul di kunjungan pertama tetap gagal. Setiap pengulangan dicetak dan dihitung
async function bandingkan(nama,P,bukaBaru){jumlah++;let x,y;const f=path.join(BEDA,nama.replace(/[^\w-]+/g,'_'));for(const s of ['a','b','beda'])fs.rmSync(`${f}.${s}.png`,{force:true});for(let k=0;k<4;k++){let Q=P;if(k)await lama(3000);
  try{if(k&&bukaBaru)Q=await bukaBaru();[x,y]=await Promise.all(Q.map(potret))}catch(e){if(k<3)continue;buruk++;console.log('BEDA',nama,e.message.split('\n')[0]);return}finally{if(Q!==P)await Promise.all(Q.map(p=>p.context().close()))}
  if(x.data.equals(y.data)){if(k){ulang++;console.log('ULANG',nama,'sama pada percobaan ke-'+(k+1))}return}}
  const d=new PNG({width:x.width,height:x.height}),n=pixelmatch(x.data,y.data,d.data,x.width,x.height,{threshold:0,includeAA:true});buruk++;fs.mkdirSync(BEDA,{recursive:true});for(const [q,s] of [[x,'a'],[y,'b'],[d,'beda']])fs.writeFileSync(`${f}.${s}.png`,PNG.sync.write(q));console.log('BEDA',nama,n,'piksel')}
const harus=async(nama,P,f,mau)=>{for(const [i,p] of P.entries()){const v=await p.evaluate(f);if(v!==mau){buruk++;console.log('SALAH',nama,i?'baru':'acuan',{dapat:v,harus:mau})}}};
const HASH=()=>location.hash,BHS=()=>document.documentElement.lang;

for(const u of UKURAN.filter(u=>!lebar||u[0]===lebar)){const [W,,bhs]=u,S=await Promise.all(F.map(f=>sisi(f,u))),tiap=f=>Promise.all(S.map(f)),semuaP=(P,f)=>Promise.all(P.map(f)),t0=Date.now();
  const R=(semua?SEMUA:RINGKAS).filter((_,i)=>i%bn===bi-1);const awal=()=>tiap(async s=>{const p=await s.konteks(bhs);await p.goto(s.url);await p.waitForFunction(()=>self.__p,null,{timeout:60000});return p}),pergi=(P,r)=>semuaP(P,p=>p.evaluate(r=>self.__p.pergi(r),r));let P=await awal();
  for(const r of R){await pergi(P,r);await bandingkan(W+' '+r,P,async()=>{const Q=await awal();await pergi(Q,r);return Q})}
  await semuaP(P,p=>p.context().close());
  if(bi===1){   // tautan lama, susunan tersimpan, ganti bahasa, dan tombol kembali
    P=await tiap(async s=>{const p=await s.konteks();await p.goto(s.url+'#rakit-templar-h09');await potret(p);
      await p.evaluate(()=>dispatchEvent(new Event('resize')));return p});   // situs kadang menghitung bingkai sebelum huruf termuat (selisih 1 piksel); hitung ulang di kedua sisi
    await bandingkan(W+' skenario tautan',P);await harus('tautan',P,HASH,'#rakit-templar-h09');await semuaP(P,p=>p.context().close());
    P=await tiap(async s=>{const p=await s.konteks();await p.goto(s.url);await p.evaluate(()=>localStorage.setItem('panoply_rakit','"rakit-milan-h03"'));await p.reload();await potret(p);await p.evaluate(()=>self.__p.pergi('rakit'));return p});await bandingkan(W+' skenario tersimpan',P);await harus('tersimpan',P,HASH,'#rakit-milan-h03');
    await semuaP(P,async p=>{await p.evaluate(()=>self.__p.pergi('siapa/templar'));await potret(p);await p.evaluate(()=>document.querySelector('[data-b=id]').click())});await bandingkan(W+' skenario bahasa',P);await harus('bahasa',P,BHS,'id');
    await semuaP(P,p=>p.goBack());await bandingkan(W+' skenario kembali',P);await harus('kembali',P,HASH,'#rakit-milan-h03');await harus('kembali',P,BHS,'id');await semuaP(P,p=>p.context().close())}
  const baru=(a,b)=>b.filter(x=>!a.includes(x)),g=baru(S[0].galat,S[1].galat),h=baru(S[0].hilang(),S[1].hilang());if(g.length||h.length){buruk++;console.log('GALAT BARU',W,g,'BERKAS HILANG BARU',h)}S.forEach(s=>s.tutup());console.log(`${W}: selesai dalam ${Math.round((Date.now()-t0)/1000)} detik`)}
console.log(`${jumlah} tangkapan dibandingkan, ${buruk} masalah, ${ulang} diulang`);await b.close();process.exit(buruk?1:0);
