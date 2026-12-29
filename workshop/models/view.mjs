// Melihat paket zirah.  node /home/claude/zirah/bengkel/lihat.mjs <id> -o hasil.png -k 4 [-N 520] [--hanya regex] [--buang regex] [--bongkar] "t,az,el,y,h[,x]" ...
//   t langkah (boleh pecahan), az/el derajat (az 0 = dari depan, 90 = dari sisi kiri pemakai, 180 = belakang), y tinggi titik tengah (m, 0 = mata, lantai kira-kira -1.65), h tinggi bidang pandang (m)
//   contoh: badan utuh "9,25,5,-0.72,2.1"   kepala "9,35,8,0,0.62"
// --kecil: gambar ubin inventaris.   Tanpa daftar sudut: lembar baku (depan, serong, samping, belakang, kepala).
import {createRequire} from 'module';import fs from 'fs';import http from 'http';import path from 'path';import {execFileSync,spawnSync} from 'child_process';
const {chromium}=createRequire('/home/claude/helm/npm/')('playwright-core');const AKAR='/home/claude/zirah/';
if(!process.env.KUNCI){const r=spawnSync('flock',['/tmp/antre_gambar',process.execPath,...process.argv.slice(1)],{stdio:'inherit',env:{...process.env,KUNCI:'1'}});process.exit(r.status??1)}
const A=process.argv.slice(2),id=A.shift(),o={k:4,N:520,o:'lihat.png'},V=[];for(let i=0;i<A.length;i++){const a=A[i];if(a==='--bongkar')o.bongkar=true;else if(a==='--kecil')o.kecil=true;else if(a==='--hanya'||a==='--buang')o[a.slice(2)]=A[++i];else if(/^-[kNo]$/.test(a))o[a[1]]=A[++i];else V.push(a.split(',').map(Number))}
const T={'.html':'text/html','.json':'application/json','.js':'text/javascript','.png':'image/png','.jpg':'image/jpeg','.webp':'image/webp','.svg':'image/svg+xml'};
const s=http.createServer((r,q)=>{let u=decodeURIComponent(r.url.split('?')[0]);let f=u==='/'?AKAR+'bengkel/halaman/index.html':AKAR+'page'+path.normalize(u);if(!fs.existsSync(f)){console.log('TIDAK ADA:',f);q.writeHead(404);return q.end()}q.writeHead(200,{'content-type':T[path.extname(f)]??'application/octet-stream'});q.end(fs.readFileSync(f))}).listen(0);
const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
try{const p=await b.newPage({viewport:{width:500,height:500}});p.on('pageerror',e=>console.log('GALAT',e.stack?.slice(0,500)));p.on('console',m=>/error/.test(m.type())&&!/ERR_FAILED/.test(m.text())&&console.log('KONSOL',m.text().slice(0,500)));await p.route('https://**',r=>r.abort());
const z=JSON.parse(fs.readFileSync(`${AKAR}page/paket/${id}/zirah.json`));await p.addInitScript(z=>{self.__uji=1;self.__paketUji=[z]},z);
await p.goto(`http://localhost:${s.address().port}/#zirah/${id}`);await p.waitForFunction(()=>self.__p&&(self.__p.st().siap||/gagal/.test(document.getElementById('msg').textContent)),null,{timeout:120000});if(!await p.evaluate(()=>self.__p.st().siap))throw new Error('zirah gagal dimuat');
const n=z.langkah.length,S=[],simpan=u=>{const f=`/tmp/lihat_${process.pid}_${S.length}.png`;fs.writeFileSync(f,Buffer.from(u.split(',')[1],'base64'));S.push(f)};
if(o.kecil){for(const a of z.inventaris){const [u,uk]=await p.evaluate(a=>self.__p.kecil(a,300),{...a,zirah:id});simpan(u);console.log(S.length-1,a.id,uk)}o.N=300;o.k=5}
else for(const v of V.length?V:[[n,0,4,-.70,2.15],[n,35,6,-.70,2.15],[n,90,4,-.70,2.15],[n,180,4,-.70,2.15],[n,0,2,-.02,.66],[n,40,8,-.02,.66],[n,90,2,-.02,.66],[n,215,8,-.02,.66]]){const [t,az,el,y,h,x=0]=v;simpan(await p.evaluate(a=>self.__p.lihat(...a),[t,az*Math.PI/180,el*Math.PI/180,y,h,x,{N:+o.N,hanya:o.hanya,buang:o.buang,bongkar:o.bongkar}]))}
execFileSync('python3',['-c',`import sys
from PIL import Image,ImageDraw
k,N=int(sys.argv[1]),int(sys.argv[2]);S=sys.argv[4:];o=Image.new('RGB',(k*N,-(-len(S)//k)*N),(70,92,132));d=ImageDraw.Draw(o)
for i,f in enumerate(S): m=Image.open(f).convert('RGBA');p=(i%k*N,i//k*N);o.paste(m,p,m);d.text((p[0]+6,p[1]+4),str(i),fill=(255,255,255))
o.save(sys.argv[3])`,String(Math.min(o.k,S.length)),String(o.N),o.o,...S]);S.forEach(f=>fs.unlinkSync(f));console.log('gambar:',path.resolve(o.o),S.length,'petak')}finally{await b.close();s.close()}
