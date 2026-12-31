// membuat gambar diam halaman Jelajahi dari model 3D-nya sendiri: npm run still [-- id zirah]. Jalankan sesudah npm run build, lalu bangun lagi.
// Hasilnya assets/site/images/explore_<id>.webp, dan ukurannya di web/src/data/explore.json ("diam")
import fs from 'node:fs';import path from 'node:path';import {buka,tutup} from '../tests/browser.mjs';import {AKAR} from './serve.mjs';
const J=path.join(AKAR,'web/src/data/explore.json'),semua=Object.keys(JSON.parse(fs.readFileSync(J,'utf8'))),mau=process.argv.slice(2);if(mau.some(k=>!semua.includes(k))){console.error('PAKAI: npm run still [-- '+semua.join('|')+']');process.exit(2)}
const p=await buka(1500,1180);const bulat=x=>Math.round(x*1e4)/1e4;
for(const k of mau.length?mau:semua){await p.ke('jelajah/'+k);await p.waitForFunction(()=>self.__p.st().diam&&!document.body.classList.contains('susun'),null,{timeout:90000});
  const h=await p.evaluate(()=>{const P=self.__p,R=P.renderer,A=P.area(),{kotak,r,atas}=P.ukuranJ();R.render(P.scene,P.camera);const c=document.createElement('canvas');c.width=R.domElement.width;c.height=R.domElement.height;const x=c.getContext('2d');x.drawImage(R.domElement,0,0);
    const a=x.getImageData(0,0,c.width,c.height).data;let l=1e9,t=1e9,m=0,b=0;for(let j=0;j<c.height;j++)for(let i=0;i<c.width;i++)if(a[(j*c.width+i)*4+3]>8){l=Math.min(l,i);t=Math.min(t,j);m=Math.max(m,i+1);b=Math.max(b,j+1)}
    const o=document.createElement('canvas');o.width=m-l;o.height=b-t;o.getContext('2d').drawImage(c,-l,-t);const s=innerHeight/2/Math.tan(P.camera.fov*Math.PI/360)/r;return{kotak,petak:[(l-A.l-A.w/2)/s,(t-A.t-(A.h+atas)/2)/s,(m-l)/s,(b-t)/s],ukuran:[m-l,b-t],isi:o.toDataURL('image/webp',.8).split(',')[1]}});
  fs.writeFileSync(path.join(AKAR,`assets/site/images/explore_${k}.webp`),Buffer.from(h.isi,'base64'));
  const teks=fs.readFileSync(J,'utf8'),i=teks.indexOf(`"${k}": {`),baru=`"diam": {"kotak": [${h.kotak.map(bulat).join(', ')}], "petak": [${h.petak.map(bulat).join(', ')}]}`,sisa=teks.slice(i),lama=/"diam": \{[^}]*\}/;
  const milik=sisa.slice(0,sisa.indexOf('\n }'));fs.writeFileSync(J,teks.slice(0,i)+(lama.test(milik)?milik.replace(lama,baru):milik.replace(/\{\n/,`{\n  ${baru},\n`))+sisa.slice(milik.length));console.log(k,h.ukuran.join('×'),Math.round(h.isi.length*.75/1024)+' KB',baru)}
await tutup();process.exit()
