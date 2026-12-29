// tiap zirah bergerak: gambarnya berubah saat jalan, dan diam setelah tombol jeda ditekan. Lalu pindah cepat saat bahannya masih disusun. npm run test:motion
import {buka,tutup} from './browser.mjs';let buruk=0;const p=await buka(1280,800,{tenang:false});
const beda=async()=>{const r=await p.evaluate(()=>{const r=document.getElementById('bkF').getBoundingClientRect();return{x:r.x+40,y:r.y+40,width:r.width-220,height:r.height-80}}),a=await p.screenshot({clip:r});await p.waitForTimeout(900);return !a.equals(await p.screenshot({clip:r}))};
for(const z of ['templar','sersan','hospitaller1250','hospitaller','teutonik']){await p.ke('bergerak/'+z);await p.waitForTimeout(1500);const tekan=()=>p.evaluate(()=>document.querySelector('[data-x=grmain]').click()),jalan=await beda();await tekan();await p.waitForTimeout(1500);const diam=!await beda();await tekan();const ok=jalan&&diam;if(!ok)buruk++;console.log(z,ok?'baik':'BURUK',{jalan,diam})}
if(p.salah.length){buruk++;console.log(p.salah)}await p.close();
// pindah lagi saat bahan zirah sebelumnya masih disusun: tidak boleh ada galat, dan gambarnya tampil begitu bahan siap, tidak menunggu batas 9 detik.
// Peramban uji tidak punya penyusunan bahan di latar belakang seperti komputer sungguhan, jadi ditirukan, dan jawaban "siap" ditahan
{const p=await buka(900,600,{awal:()=>{const P=WebGL2RenderingContext.prototype,e=P.getExtension,g=P.getProgramParameter,SIAP=0x91B1;self.tahan=false;P.getExtension=function(n){return e.call(this,n)??(n==='KHR_parallel_shader_compile'?{COMPLETION_STATUS_KHR:SIAP}:null)};P.getProgramParameter=function(p,n){return n===SIAP?!self.tahan:g.call(this,p,n)}}});
const tampil=disusun=>p.waitForFunction(d=>document.getElementById('tunggu').hidden&&document.body.classList.contains('susun')===d,disusun,{timeout:30000});
await p.ke('bergerak/templar');await tampil(false);await p.evaluate(()=>{self.tahan=true;self.__p.pergi('bergerak/sersan')});await tampil(true);
await p.evaluate(()=>self.__p.pergi('bergerak/hospitaller'));await p.waitForTimeout(300);await tampil(true);
// waktunya dicatat di dalam halaman: tanpa kartu grafis, menggambar bisa menahan halaman beberapa detik, dan pemeriksa dari luar baru melihatnya sesudah itu
await p.evaluate(()=>{const l=performance.now();new MutationObserver((_,o)=>{if(document.body.classList.contains('susun'))return;self.lama=Math.round(performance.now()-l);o.disconnect()}).observe(document.body,{attributes:true,attributeFilter:['class']});self.tahan=false});
await tampil(false);const ms=await p.evaluate(()=>self.lama),ok=!p.salah.length&&ms<3000;if(!ok)buruk++;console.log('pindah cepat',ok?'baik':'BURUK',{ms,salah:p.salah})}
await tutup();process.exit(buruk?1:0);
