// menyusun situs/ dari web/.  --data: siapkan ulang dulu web/public/ dan web/src/generated/.  --dev: jalankan server pengembangan
import {spawnSync} from 'node:child_process';import fs from 'node:fs';import path from 'node:path';import {AKAR} from './serve.mjs';import {sidikData} from './fingerprint.mjs';
const A=process.argv.slice(2),ada=n=>A.includes(n),P=f=>path.join(AKAR,f);
const jalan=(c,a,env=process.env)=>{const r=spawnSync(c,a,{cwd:AKAR,env,stdio:'inherit'});if(r.status!==0)process.exit(r.status??1)},vite=a=>jalan(process.execPath,[P('node_modules/vite/bin/vite.js'),...a]);

// Windows kadang masih mengunci folder sesaat setelah isinya ditulis (antivirus, pengindeks), jadi dicoba lagi sampai 15 detik
const pindah=(a,b)=>{for(let n=0;;n++)try{return fs.renameSync(a,b)}catch(e){if(n>=60||!['EPERM','EACCES','EBUSY'].includes(e.code))throw e;Atomics.wait(new Int32Array(new SharedArrayBuffer(4)),0,0,250)}};

// data tidak masuk Git. Disiapkan ulang bila belum ada, belum selesai, atau sumbernya berubah (juga sesudah git pull atau ganti cabang)
const DATA=['web/public/data/en.json',...['merged-parts','empty-poses','armours','initial-dictionary'].map(n=>`web/src/generated/${n}.json`)];
const CAP=P('web/.stamp'),sidik=sidikData(AKAR),cap=fs.existsSync(CAP)?fs.readFileSync(CAP,'utf8'):'';
if(ada('--data')||cap!==sidik||!DATA.every(f=>fs.existsSync(P(f)))){
  const env={...process.env,PYTHONUTF8:'1',PYTHONDONTWRITEBYTECODE:'1'},PY=['python3','python','py'].find(c=>spawnSync(c,['--version'],{env}).status===0);
  if(!PY){console.error('Python 3 tidak ditemukan. Pasang dari python.org, lalu: pip install -r requirements.txt');process.exit(1)}
  console.log('menyiapkan data, sekitar satu menit...');jalan(PY,['tools/prepare_data.py'],env);fs.writeFileSync(CAP,sidik)}

if(ada('--dev'))vite(A.filter(a=>a!=='--dev'&&a!=='--data'));
else{
  // situs/ baru diganti setelah semua langkah berhasil
  const S=P('.build');fs.rmSync(S,{recursive:true,force:true});vite(['build','--outDir','../.build','--emptyOutDir','--logLevel','warn']);
  const tua=P('.build-old');fs.rmSync(tua,{recursive:true,force:true});
  try{if(fs.existsSync(P('situs')))pindah(P('situs'),tua);pindah(S,P('situs'))}
  catch(e){if(!fs.existsSync(P('situs'))&&fs.existsSync(tua))pindah(tua,P('situs'));console.error(`situs/ tidak bisa diganti (${e.code}), mungkin sedang dibuka program lain. Isinya tidak berubah. Tutup program itu, lalu ulangi.`);process.exit(1)}
  fs.rmSync(tua,{recursive:true,force:true});console.log('selesai: situs/')}
