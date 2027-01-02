// Gambar situs untuk zirah yang sudah terdaftar: badan utuh, kepala, dan lembar inventaris. Memakai dist/ yang sudah dibangun.
// PAKAI: node workshop/models/eastern/pictures.mjs <folder mentah> <id> ...   lalu python3 workshop/models/eastern/pictures.py <folder mentah> <id> ...
import fs from 'node:fs';import {buka,tutup} from '../../../tests/browser.mjs';
const [,,F,...L]=process.argv;fs.mkdirSync(F,{recursive:true});const p=await buka(1000,800),s=(n,u)=>fs.writeFileSync(`${F}/${n}.png`,Buffer.from(u.split(',')[1],'base64'));
const AZ={hussit:-.2,sn42:.12};
// panji tinggi: bingkai [y, tinggi, geser x, lebar piksel] sendiri, dan tidak dipotong di pictures.py
const PANJI={draconarius:[-.30,3.0,.14,2000],flavinus:[-.30,3.0,0,1700]};
for(const id of L){await p.ke('zirah/'+id);const Z=JSON.parse(fs.readFileSync(`assets/site/armours/${id}/armour.json`)),n=Z.langkah.length;
 const f=(az,e,y,h,x,o)=>p.evaluate(a=>self.__p.lihat(...a),[n,az,e,y,h,x,o]);
 const [py,ph,px,pn]=PANJI[id]??[-.47,2.60,0,1700];s(id+'_badan',await f(AZ[id]??.22,.03,py,ph,px,{N:pn,M:2210,fov:16,tanpaAlas:true}));
 const H=Math.max(.60,(Z.atas_dekat??.2)-.08+.385);s(id+'_dada',await f(.42,.04,H/2-.385,H,0,{N:900,M:900,fov:20,tanpaAlas:true}));
 s(id+'_kepala',await f(.42,.04,.09,.72,0,{N:1440,M:1440,fov:20,tanpaAlas:true,hanya:'^(manekin|tubuh|kabuto|rambut|janggut|tudung|cadar|kerudung)'}));
 for(const [i,a] of Z.inventaris.entries()){const [u]=await p.evaluate(a=>self.__p.kecil(a,600),{...a,zirah:id});s(`${id}_i${i}`,u)}
 console.log(id,n,p.salah.length?p.salah.slice(0,3):'');p.salah.length=0}
await tutup();
