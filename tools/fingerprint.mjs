// sidik isi semua sumber data. tools/build.mjs membandingkannya dengan web/.stamp untuk tahu apakah data perlu disiapkan ulang
import fs from 'node:fs';import path from 'node:path';import {createHash} from 'node:crypto';
export const SUMBER=['page','aset','bahasa','src/buku','web/src/data/armours.json','rakit/hasil19','gerak/hasil/situs','padat','bengkel/kirasir/en_kirasir.json','tools/prepare_data.py'];
export function sidikData(akar){const h=createHash('sha1');for(const s of SUMBER){const d=path.join(akar,s);if(!fs.existsSync(d))continue;
  const L=fs.statSync(d).isFile()?['']:fs.readdirSync(d,{recursive:true}).map(f=>f.replaceAll('\\','/')).filter(f=>!f.includes('__pycache__')).sort();
  for(const f of L){const q=path.join(d,f);if(fs.statSync(q).isFile())h.update(`${s}/${f}\0`).update(fs.readFileSync(q))}}return h.digest('hex')}
