// membuka Chrome atau Edge yang terpasang tanpa jendela. PAKAI: CHROME=/alamat/chrome bila tidak ditemukan sendiri
import {chromium} from 'playwright';
// tiga setelan terakhir: tanpa itu latar kertas kadang digambar sedikit berbeda tiap kali halaman dibuka, walau isi kanvasnya sama
const args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--disable-gpu-rasterization','--disable-partial-raster','--disable-checker-imaging'],coba=[process.env.CHROME&&{executablePath:process.env.CHROME},{channel:'chrome'},{channel:'msedge'},{}].filter(Boolean);
export async function luncurkan(){for(const o of coba)try{return await chromium.launch({...o,args})}catch{}console.error('Chrome tidak ditemukan. Jalankan: npx playwright install chromium');process.exit(1)}
