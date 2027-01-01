// memeriksa pustaka bahan dan lambang: npm run test:materials   (sekitar setengah menit; memakai dist/, jadi bangun dulu)
import fs from 'node:fs';import path from 'node:path';import {buka,tutup} from './browser.mjs';import {AKAR} from '../tools/serve.mjs';
const baca=f=>JSON.parse(fs.readFileSync(path.join(AKAR,f),'utf8')),P=baca('web/src/data/materials.json'),kode=fs.readFileSync(path.join(AKAR,'web/src/builder/share.js'),'utf8');let buruk=0;
const cek=(n,ok,x='')=>{console.log(ok?'baik ':'SALAH',n,ok?'':x);if(!ok)buruk++},daftar=n=>new RegExp(`${n}='([^']+)'`).exec(kode)[1].split(' ');
// isi pustaka
for(const [j,L] of Object.entries(P))cek(`${j}: namanya dua bahasa`,Object.values(L).every(q=>q.n?.length===2&&q.n.every(Boolean)),Object.keys(L).filter(k=>L[k].n?.length!==2));
cek('kain bawaan tiap lambang ada di pustaka',Object.values(P.lambang).every(q=>P.bahan[q.kain]?.rakit==='kain'));
// nomor di tautan bagikan: satu angka basis 36, dan semua pilihan di Rakit harus punya nomor
const KDW=daftar('KDW'),KDB=daftar('KDB'),pil=Object.keys(P.bahan).filter(k=>P.bahan[k].rakit);
cek('semua bahan di Rakit punya nomor tautan',pil.every(k=>KDW.includes(k)),pil.filter(k=>!KDW.includes(k)));cek('semua lambang punya nomor tautan',Object.keys(P.lambang).every(k=>KDB.includes(k)));
cek('nomor tautan muat dan tidak ganda',[KDW,KDB].every(L=>L.length<=36&&new Set(L).size===L.length));
// data zirah hanya merujuk isi pustaka yang ada
const salah=[];for(const z of fs.readdirSync(path.join(AKAR,'assets/site/armours'))){const f=`assets/site/armours/${z}/armour.json`;if(!fs.existsSync(path.join(AKAR,f)))continue;for(const [n,b] of Object.entries(baca(f).bahan??{})){if(b.pakai&&!P.bahan[b.pakai])salah.push(`${z} ${n}: ${b.pakai}`);for(const q of b.tanda??[])if(q.lambang&&!P.lambang[q.lambang]?.bentuk)salah.push(`${z} ${n}: ${q.lambang}`);if(b.muka&&!P.lambang[b.muka]?.perisai)salah.push(`${z} ${n}: ${b.muka}`)}}
cek('zirah merujuk bahan yang ada',!salah.length,salah);
// di peramban: [tautan, tautan sesudah dibuka]. yang tidak berlaku dibuang, dan tautan lama tetap sama
const C=[['rakit-templar-h09','rakit-templar-h09'],['rakit-templar-nk2vk2','rakit-templar-nk2vk2'],['rakit-milan-nhcnpc','rakit-milan-npcnhc'],['rakit-templar-nh2nkavkz','rakit-templar'],['rakit-mamluk-nhe','rakit-mamluk-nhe'],['rakit-norman-vt4','rakit-norman-vt4'],['rakit-mamluk-vt2','rakit-mamluk']];
const hasil=await Promise.all(C.map(async([a,b])=>{const p=await buka(1000,760,{hash:'#'+a});await p.siap();const h=await p.evaluate(()=>location.hash.slice(1)),urut=x=>x.split('-').map(k=>(k.match(/.{3}/g)??[k]).sort().join()).join();const r=[`tautan ${a}`,urut(h)===urut(b)&&!p.salah.length,`menjadi ${h} ${p.salah}`];await p.context().close();return r}));for(const r of hasil)cek(...r);
// lewat tombol: lambang Hospitaller di baju Templar ikut memerahkan kainnya; kembali ke aslinya membersihkan semuanya
{const p=await buka(1280,800,{hash:'#rakit-templar'});await p.siap();const klik=async s=>{await p.evaluate(s=>document.querySelector(s).click(),s);await p.siap();return p.evaluate(()=>location.hash.slice(1))};await klik('[data-x=rkt][data-i=badan]');
 let h=await klik('[data-x=rkb][data-i=hospitaller]');cek('lambang putih memakai kain merah, dan perisainya ikut',h==='rakit-templar-nk2vk2vt2',h);await klik('[data-x=rkt][data-i=perisai]');h=await klik('[data-x=rkb][data-i=teutonik]');cek('perisai bisa diganti sendiri',h==='rakit-templar-nk2vk2vt3',h);await klik('[data-x=rkt][data-i=kepala]');await klik('[data-x=rkw][data-i=besi_hitam]');h=await klik('[data-x=rkws]');cek('satu besi untuk semua bagian',/nhc/.test(h)&&/nrc/.test(h)&&/nuc/.test(h),h);
 h=await klik('[data-x=rkulang]');cek('kembali ke aslinya',h==='rakit-templar',h);cek('tanpa galat',!p.salah.length,p.salah);await p.context().close()}
console.log(buruk?buruk+' masalah':'semua baik');await tutup();process.exit(buruk?1:0);
