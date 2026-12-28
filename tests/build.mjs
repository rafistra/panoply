// memeriksa perintah bangun. node tests/build.mjs   (sekitar dua menit, karena data disiapkan sungguhan)
// web/public/ dan web/src/generated/ dipindah sementara, lalu selalu dikembalikan
import fs from 'node:fs';import path from 'node:path';import {spawnSync} from 'node:child_process';import {createHash} from 'node:crypto';import {AKAR} from '../tools/serve.mjs';
const P=f=>path.join(AKAR,f),DATA=['web/public','web/src/generated'],SISIH=P('.trial/aside'),nama=f=>path.join(SISIH,f.replaceAll('/','_'));let buruk=0;
const cek=(apa,ok,rinci='')=>{console.log(ok?'baik ':'SALAH',apa,ok?'':rinci);if(!ok)buruk++};
const sidik=d=>{const h=createHash('sha256');for(const f of fs.readdirSync(P(d),{recursive:true}).sort()){const q=path.join(P(d),f);if(fs.statSync(q).isFile())h.update(f).update(fs.readFileSync(q))}return h.digest('hex')};
const bangun=(a=[],env={})=>{const r=spawnSync(process.execPath,[P('tools/build.mjs'),...a],{cwd:AKAR,encoding:'utf8',env:{...process.env,...env}});return {kode:r.status,teks:r.stdout+r.stderr}};
const tanpaPython={PATH:'',Path:''};
if(fs.existsSync(SISIH)){console.error('Ada data tersisih di '+SISIH+' dari uji yang terputus. Kembalikan dulu.');process.exit(2)}
const awal=sidik('situs'),ada=DATA.filter(f=>fs.existsSync(P(f)));fs.mkdirSync(SISIH,{recursive:true});for(const f of ada)fs.renameSync(P(f),nama(f));
try{
  let r=bangun([],tanpaPython);cek('tanpa data dan tanpa Python: gagal dengan pesan jelas',r.kode!==0&&r.teks.includes('Python 3 tidak ditemukan'),r);cek('situs/ tidak tersentuh saat gagal',sidik('situs')===awal);
  r=bangun();cek('tanpa data: data disiapkan sendiri lalu dibangun',r.kode===0&&DATA.every(f=>fs.existsSync(P(f))),r.teks.slice(-1500));cek('situs/ berisi kode dan data',['index.html','.nojekyll','data/en.json','paket/kirasir/model.json'].every(f=>fs.existsSync(P('situs/'+f))));
  const js=()=>fs.readdirSync(P('situs')).filter(f=>f.endsWith('.js')).map(f=>fs.readFileSync(P('situs/'+f),'utf8')).join();cek('hasil biasa tidak memuat eksporP',js().length>1e5&&!js().includes('eksporP'));cek('keterangan lisensi three.js ikut terbawa',js().includes('Three.js Authors')&&js().includes('SPDX-License-Identifier: MIT'));
  const jadi=sidik('situs');r=bangun([],tanpaPython);cek('dengan data: Python tidak diperlukan, dan hasilnya sama',r.kode===0&&sidik('situs')===jadi,r.teks.slice(-1500));
}finally{for(const f of ada){fs.rmSync(P(f),{recursive:true,force:true});fs.renameSync(nama(f),P(f))}fs.rmSync(SISIH,{recursive:true,force:true})}
console.log(buruk?buruk+' masalah':'semua baik');process.exit(buruk?1:0);
