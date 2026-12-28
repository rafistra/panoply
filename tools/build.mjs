// menyusun situs/ dari web/.  --data: siapkan ulang dulu web/public/ dan web/src/generated/.  --dev: jalankan server pengembangan
import {spawnSync} from 'node:child_process';import fs from 'node:fs';import path from 'node:path';import {AKAR} from './serve.mjs';
const A=process.argv.slice(2),ada=n=>A.includes(n),P=f=>path.join(AKAR,f);
const jalan=(c,a,env=process.env)=>{const r=spawnSync(c,a,{cwd:AKAR,env,stdio:'inherit'});if(r.status!==0)process.exit(r.status??1)},vite=a=>jalan(process.execPath,[P('node_modules/vite/bin/vite.js'),...a]);

// data tidak masuk Git, jadi salinan baru harus menyiapkannya sekali
const DATA=['web/public/data/en.json',...['merged-parts','empty-poses','initial-dictionary'].map(n=>`web/src/generated/${n}.json`)];
if(ada('--data')||!DATA.every(f=>fs.existsSync(P(f)))){
  const env={...process.env,PYTHONUTF8:'1',PYTHONDONTWRITEBYTECODE:'1'},PY=['python3','python','py'].find(c=>spawnSync(c,['--version'],{env}).status===0);
  if(!PY){console.error('Python 3 tidak ditemukan. Pasang dari python.org, lalu: pip install -r requirements.txt');process.exit(1)}
  console.log('menyiapkan data, sekitar satu menit...');jalan(PY,['tools/prepare_data.py'],env)}

if(ada('--dev'))vite(A.filter(a=>a!=='--dev'&&a!=='--data'));
else{
  // situs/ baru diganti setelah semua langkah berhasil
  const S=P('.build');fs.rmSync(S,{recursive:true,force:true});vite(['build','--outDir','../.build','--emptyOutDir','--logLevel','warn']);
  fs.rmSync(P('situs'),{recursive:true,force:true});fs.renameSync(S,P('situs'));console.log('selesai: situs/')}
