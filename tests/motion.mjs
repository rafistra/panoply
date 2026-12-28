// tiap zirah bergerak: gambarnya berubah saat jalan, dan diam setelah tombol jeda ditekan. npm run uji:gerak
import {buka,tutup} from './browser.mjs';let buruk=0;const p=await buka(1280,800,{tenang:false});
const beda=async()=>{const r=await p.evaluate(()=>{const r=document.getElementById('bkF').getBoundingClientRect();return{x:r.x+40,y:r.y+40,width:r.width-220,height:r.height-80}}),a=await p.screenshot({clip:r});await p.waitForTimeout(900);return !a.equals(await p.screenshot({clip:r}))};
for(const z of ['templar','sersan','hospitaller1250','hospitaller','teutonik']){await p.ke('bergerak/'+z);await p.waitForTimeout(1500);const tekan=()=>p.evaluate(()=>document.querySelector('[data-x=grmain]').click()),jalan=await beda();await tekan();await p.waitForTimeout(1500);const diam=!await beda();await tekan();const ok=jalan&&diam;if(!ok)buruk++;console.log(z,ok?'baik':'BURUK',{jalan,diam})}
if(p.salah.length){buruk++;console.log(p.salah)}await tutup();process.exit(buruk?1:0);
