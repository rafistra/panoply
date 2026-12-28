// mengambil situs/ dari satu titik riwayat Git sebagai acuan rupa: npm run acuan [-- ref]. Hasilnya .reference/situs/
import {spawnSync} from 'node:child_process';import fs from 'node:fs';import path from 'node:path';import {AKAR} from './serve.mjs';
const ref=process.argv[2]??'visual-reference',R=path.join(AKAR,'.reference');fs.rmSync(R,{recursive:true,force:true});fs.mkdirSync(R);
const jalan=(c,a,cwd)=>{const r=spawnSync(c,a,{cwd,stdio:'inherit'});if(r.status!==0)process.exit(r.status??1)};
jalan('git',['archive','--format=tar','-o','.reference/situs.tar',ref,'situs'],AKAR);jalan('tar',['-xf','situs.tar'],R);fs.rmSync(path.join(R,'situs.tar'));console.log(`acuan dari ${ref}: .reference/situs/`);
