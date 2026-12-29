// node bengkel/capture.mjs <folder> : merekam sembilan zirah pustaka dari beberapa langkah, juga urai helm dan pose, untuk dibandingkan sebelum dan sesudah perubahan
process.chdir('/home/claude/zirah');const {buka,tutup}=await import('/home/claude/zirah/alat.mjs');import fs from 'fs';const D=process.argv[2];fs.mkdirSync(D,{recursive:true});const p=await buka(500,500,{uji:true});p.on('pageerror',e=>console.log('PE',e.message));const s=(n,u)=>fs.writeFileSync(`${D}/${n}.png`,Buffer.from(u.split(',')[1],'base64'));
for(const id of ['ksatria','templar','sersan','templar1170','templar1300','templar1283','turkopol','hospitaller1250','hospitaller','teutonik']){await p.ke('zirah/'+id);const n=await p.evaluate(()=>self.__p.D().langkah.length-1);
 for(const [i,t] of [0,2,3.5,5,7,8.6,n].entries())s(`${id}_t${i}`,await p.evaluate(a=>self.__p.lihat(...a),[Math.min(t,n),.35,.05,-.75,2.1,0,{N:480,M:480}]));
 s(`${id}_b`,await p.evaluate(a=>self.__p.lihat(...a),[n,3.6,.05,-.75,2.1,0,{N:480,M:480}]));s(`${id}_k`,await p.evaluate(a=>self.__p.lihat(...a),[n,.6,.05,-.05,.6,0,{N:480,M:480}]));
 s(`${id}_h`,await p.evaluate(a=>self.__p.lihat(...a),[n,.6,.05,-.05,.8,0,{N:480,M:480,bongkar:true}]))}
await tutup();
