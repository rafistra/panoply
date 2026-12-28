// membuka semua jenis halaman di ukuran laptop dan HP, lalu melaporkan berkas yang hilang dan galat. npm run uji [-- --lebar 1280|390]
import {buka,tutup,hilang} from './browser.mjs';import {SEMUA as R,UKURAN} from './routes.mjs';
const i=process.argv.indexOf('--lebar'),lebar=i<0?0:+process.argv[i+1],U=UKURAN.filter(u=>!lebar||u[0]===lebar);if(!U.length){console.error('lebar tidak dikenal');process.exit(2)}
let buruk=0;for(const [W,H,L] of U){const p=await buka(W,H,{bahasa:L});for(const r of R){const n=p.salah.length;try{await p.ke(r)}catch{p.salah.push('tidak selesai dimuat')}if(p.salah.length>n){buruk++;console.log(W,r,p.salah.slice(n))}}console.log(`${W}×${H} ${L}: ${R.length} halaman, ${p.salah.length} galat`);await p.close()}
if(hilang.size){buruk++;console.log('berkas hilang',[...hilang])}await tutup();process.exit(buruk?1:0);
