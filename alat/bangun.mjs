// menyusun ulang situs/ dari sumbernya. --mesin: susun juga page/index.html dari src/ (perlu bila src/*.js, src/*.json, atau bahasa/ diubah)
import {spawnSync} from 'node:child_process';import fs from 'node:fs';import path from 'node:path';import {AKAR} from './layani.mjs';
const env={...process.env,PYTHONUTF8:'1',PYTHONDONTWRITEBYTECODE:'1'},punya=c=>spawnSync(c,['--version'],{env}).status===0,PY=['python3','python','py'].find(punya);if(!PY){console.error('Python 3 tidak ditemukan. Pasang dari python.org, lalu: pip install -r requirements.txt');process.exit(1)}
const jalan=(c,a,e={})=>{const r=spawnSync(c,a,{cwd:AKAR,env:{...env,...e},stdio:'inherit'});if(r.status!==0)process.exit(r.status??1)};
const SEM='situs_baru',S=path.join(AKAR,SEM);fs.rmSync(S,{recursive:true,force:true});
if(process.argv.includes('--mesin'))jalan(PY,['src/bangun.py']);
jalan(PY,['bangun_uji.py'],{KELUAR:SEM});jalan(PY,['padat/gambar_glb.py',SEM+'/data/helm_salib_kuningan.json']);jalan(process.execPath,['padat/padat.mjs',SEM]);
// situs/ baru diganti setelah semua langkah berhasil
fs.rmSync(path.join(AKAR,'situs'),{recursive:true,force:true});fs.renameSync(S,path.join(AKAR,'situs'));fs.writeFileSync(path.join(AKAR,'situs/.nojekyll'),'');console.log('selesai: situs/');
