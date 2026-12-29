// memeriksa perintah bangun. npm run test:build   (sekitar satu menit, karena data disiapkan sungguhan)
// Data di web/ dipindah sementara, lalu dikembalikan. dist/ ikut dibangun ulang dari kode yang ada
import fs from 'node:fs';import os from 'node:os';import path from 'node:path';import {spawn,spawnSync} from 'node:child_process';import {createHash} from 'node:crypto';import {AKAR} from '../tools/serve.mjs';import {SUMBER,sidikData} from '../tools/fingerprint.mjs';
const P=f=>path.join(AKAR,f),DATA=['web/public','web/src/generated','web/.stamp'],SISIH=P('.trial/aside'),nama=f=>path.join(SISIH,f.replaceAll('/','_'));let buruk=0;
const cek=(apa,ok,rinci='')=>{console.log(ok?'baik ':'SALAH',apa,ok?'':rinci);if(!ok)buruk++};
const sidik=d=>{const h=createHash('sha256');for(const f of fs.readdirSync(P(d),{recursive:true}).sort()){const q=path.join(P(d),f);if(fs.statSync(q).isFile())h.update(f).update(fs.readFileSync(q))}return h.digest('hex')};
const bangun=(a=[],env={})=>{const r=spawnSync(process.execPath,[P('tools/build.mjs'),...a],{cwd:AKAR,encoding:'utf8',env:{...process.env,...env}});return {kode:r.status,teks:r.stdout+r.stderr}};
const tanpaPython={PATH:'',Path:''};
if(fs.existsSync(SISIH)){console.error('Ada data tersisih di '+SISIH+' dari uji yang terputus. Kembalikan dulu.');process.exit(2)}
const awal=sidik('dist'),ada=DATA.filter(f=>fs.existsSync(P(f)));fs.mkdirSync(SISIH,{recursive:true});for(const f of ada)fs.renameSync(P(f),nama(f));
const tiada=SUMBER.filter(f=>!fs.existsSync(P(f)));cek('semua sumber di fingerprint.mjs ada',!tiada.length,tiada);
// terjemahan dicari lewat teks Indonesianya. Nomor urut bergeser setiap kali data zirah berubah
const nomor=fs.readdirSync(P('translations')).filter(f=>f.endsWith('.txt')&&f!=='unchanged.txt').flatMap(f=>fs.readFileSync(P('translations/'+f),'utf8').trimEnd().split('\n').filter(b=>!/^[^|]*[^|\d][^|]*\|/.test(b)).map(b=>f+': '+b));cek('terjemahan memakai teks, bukan nomor',!nomor.length,[nomor.length,...nomor.slice(0,3)]);
try{
  let r=bangun([],tanpaPython);cek('tanpa data dan tanpa Python: gagal dengan pesan jelas',r.kode!==0&&r.teks.includes('Python 3 tidak ditemukan'),r);cek('dist/ tidak tersentuh saat gagal',sidik('dist')===awal);
  r=bangun();cek('tanpa data: data disiapkan sendiri lalu dibangun',r.kode===0&&DATA.every(f=>fs.existsSync(P(f))),r.teks.slice(-1500));cek('dist/ berisi kode dan data',['index.html','.nojekyll','data/en.json','armours/kirasir/model.json'].every(f=>fs.existsSync(P('dist/'+f))));
  // teks kartu tampil sebelum en.json dimuat, jadi terjemahannya harus ikut di kode
  const J=q=>JSON.parse(fs.readFileSync(P(q),'utf8')),en=J('web/public/data/en.json'),dini=J('web/src/generated/initial-dictionary.json'),R=J('web/src/generated/armours.json'),tanpa=R.flatMap(z=>[z.nama,z.tempat,z.sub,z.peta.x]).filter(t=>en[t]&&!dini[t]);
  cek(`terjemahan kartu ${R.length} zirah ikut di kode`,R.length>=15&&!tanpa.length,tanpa);
  const js=()=>fs.readdirSync(P('dist')).filter(f=>f.endsWith('.js')).map(f=>fs.readFileSync(P('dist/'+f),'utf8')).join();cek('hasil biasa tidak memuat eksporP',js().length>1e5&&!js().includes('eksporP'));cek('keterangan lisensi three.js ikut terbawa',js().includes('Three.js Authors')&&js().includes('SPDX-License-Identifier: MIT'));
  const jadi=sidik('dist');r=bangun([],tanpaPython);cek('dengan data: Python tidak diperlukan, dan hasilnya sama',r.kode===0&&sidik('dist')===jadi,r.teks.slice(-1500));
  // data basi (sumber berubah, misalnya sesudah git pull) atau terpotong (penyiapan terputus) tidak boleh dipakai diam-diam
  const cap=fs.existsSync(P('web/.stamp'))?fs.readFileSync(P('web/.stamp')):'';for(const [apa,f] of [['basi',()=>fs.writeFileSync(P('web/.stamp'),'lain')],['tanpa cap',()=>fs.rmSync(P('web/.stamp'),{force:true})]]){f();r=bangun([],tanpaPython);cek('data '+apa+' disiapkan ulang, tidak dipakai',r.kode!==0&&r.teks.includes('Python 3 tidak ditemukan')&&sidik('dist')===jadi,r.teks.slice(-800));fs.writeFileSync(P('web/.stamp'),cap)}

  const T=fs.mkdtempSync(path.join(os.tmpdir(),'panoply-'));try{
    fs.mkdirSync(path.join(T,'assets/site'),{recursive:true});const q=path.join(T,'assets/site/a.json');fs.writeFileSync(q,'1');const s1=sidikData(T);fs.utimesSync(q,1,1);const s2=sidikData(T);fs.writeFileSync(q,'2');cek('sidik mengikuti isi berkas, bukan waktunya',s1===s2&&s1!==sidikData(T));
    const s3=sidikData(T);fs.mkdirSync(path.join(T,'web/src/data'),{recursive:true});fs.writeFileSync(path.join(T,'web/src/data/armours.json'),'[]');cek('daftar zirah ikut dihitung di sidik',s3!==sidikData(T));
    // berkas yang sedang dibuka: folder lama harus utuh, atau yang baru sudah terpasang penuh
    const py=['python3','python','py'].find(c=>spawnSync(c,['--version']).status===0),kode=`import sys;from pathlib import Path;sys.path.insert(0,'tools');T=Path(sys.argv[1])
from prepare_data import tukar
for d,n in(('lama',3),('baru',2)):
    (T/d).mkdir()
    for i in range(n):(T/d/f'{i}').write_text(d)
f=open(T/'lama'/'1')
try:tukar(T/'baru',T/'lama',0)
except OSError:pass
f.close();print(sorted((p.name,p.read_text()) for p in (T/'lama').iterdir()))`;
    const K=path.join(T,'translations'),isiK=()=>fs.readdirSync(K).sort().map(f=>f+fs.readFileSync(path.join(K,f),'utf8')).join();fs.mkdirSync(K);for(const f of fs.readdirSync(P('translations')))if(fs.statSync(P('translations/'+f)).isFile())fs.copyFileSync(P('translations/'+f),path.join(K,f));
    const k1=isiK(),k=spawnSync(py,['translations/collect.py'],{cwd:T,encoding:'utf8',env:{...process.env,PYTHONDONTWRITEBYTECODE:'1',PYTHONIOENCODING:'utf-8'}});cek('collect.py tidak mengubah berkas terjemahan',k.status===0&&isiK()===k1,k.stderr);
    const o=spawnSync(py,['-c',kode,T],{cwd:AKAR,encoding:'utf8',env:{...process.env,PYTHONDONTWRITEBYTECODE:'1'}});const isi=(o.stdout.match(/lama|baru/g)??[]).join();cek('penukaran data tidak pernah menyisakan folder terpotong',['lama,lama,lama','baru,baru'].includes(isi),o);
  }finally{fs.rmSync(T,{recursive:true,force:true})}

  // server pengembangan: semua gambar dan huruf di CSS harus benar-benar terkirim, bukan index.html
  const v=spawn(process.execPath,[P('node_modules/vite/bin/vite.js'),'--port','5199','--strictPort','--host','127.0.0.1'],{cwd:AKAR,stdio:'ignore'});try{
    const u='http://127.0.0.1:5199/src/',L=[...new Set([...fs.readFileSync(P('web/src/styles.css'),'utf8').matchAll(/url\(["']?((?:pages|fonts|images)\/[^)"']+)/g)].map(m=>m[1]))];let siap=false;for(let k=0;k<100&&!siap;k++){siap=await fetch(u).then(()=>true,()=>false);if(!siap)await new Promise(r=>setTimeout(r,200))}
    const salah=[];for(const f of L){const j=(await fetch(u+f)).headers.get('content-type')??'';if(!/^(image|font)\//.test(j))salah.push(f+' '+j)}cek(`npm run dev mengirim ${L.length} gambar dan huruf CSS`,L.length>20&&!salah.length,salah.slice(0,4));
  }finally{v.kill()}
}finally{for(const f of ada){fs.rmSync(P(f),{recursive:true,force:true});fs.renameSync(nama(f),P(f))}fs.rmSync(SISIH,{recursive:true,force:true})}
console.log(buruk?buruk+' masalah':'semua baik');process.exit(buruk?1:0);
