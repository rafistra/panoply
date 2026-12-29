// mengambil dist/ dari satu titik riwayat Git sebagai acuan rupa: npm run reference [-- ref]. Hasilnya .reference/dist/
import {spawnSync} from 'node:child_process';import fs from 'node:fs';import path from 'node:path';import {AKAR} from './serve.mjs';
const ref=process.argv[2]??'visual-reference',R=path.join(AKAR,'.reference');
const jalan=(c,a,cwd)=>{const r=spawnSync(c,a,{cwd,stdio:'inherit'});if(r.status!==0)process.exit(r.status??1)};
// sampai Desember 2026 folder dist/ bernama situs/
const asal=['dist','situs'].find(d=>spawnSync('git',['cat-file','-e',`${ref}:${d}`],{cwd:AKAR}).status===0);if(!asal){console.error(`${ref} tidak ada, atau tidak memuat dist/`);process.exit(1)}
fs.rmSync(R,{recursive:true,force:true});fs.mkdirSync(R);
jalan('git',['archive','--format=tar','-o','.reference/dist.tar',ref,asal],AKAR);jalan('tar',['-xf','dist.tar'],R);fs.rmSync(path.join(R,'dist.tar'));if(asal!=='dist')fs.renameSync(path.join(R,asal),path.join(R,'dist'));console.log(`acuan dari ${ref}: .reference/dist/`);
