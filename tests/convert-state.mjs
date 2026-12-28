// uji tools/convert-state.mjs dengan potongan kecil: node tests/convert-state.mjs   (dihapus bersama alatnya setelah kode dipecah)
import assert from 'node:assert';import vm from 'node:vm';import {ubah} from '../tools/convert-state.mjs';
let buruk=0;const uji=(n,f)=>{try{f();console.log('baik ',n)}catch(e){buruk++;console.log('SALAH',n,String(e.message).slice(0,400))}};
// x dan y ditulis dari bagian kedua, jadi harus pindah ke state.js
const awal='let x=0,y=0;\n// ==== dua ====\n',isi=s=>ubah(awal+s).kode.split('// ==== dua ====\n')[1],sama=(a,b)=>uji(a,()=>assert.equal(isi(a),b));
sama('x=1;y=2;','u_x(1);u_y(2);');
sama('x+=y?1:2;y=0;','u_x(x+(y?1:2));u_y(0);');
sama('x-=1;y=0;','u_x(x-1);u_y(0);');
sama('const f=async()=>x??=await g();y=0;','const f=async()=>x??u_x(await g());u_y(0);');
sama('x||=1;y&&=2;','x||u_x(1);y&&u_y(2);');
sama('++x;--y;','u_x(x+1);u_y(y-1);');
sama('x++;y--;','u_x(x+1);u_y(y-1);');
sama('const a=x++,b=-y--;','const a=(u_x(x+1)-1),b=-(u_y(y-1)+1);');
sama('x=(1,2);y=(3);','u_x((1,2));u_y((3));');
sama('x=y=3;','u_x(u_y(3));');
sama('x=y+=x++;','u_x(u_y(y+((u_x(x+1)-1))));');
sama('for(x=0;x<3;x++)y+=x;','for(u_x(0);x<3;u_x(x+1))u_y(y+x);');
sama('const f=x=>{x=2;return x},g=y=>y++;x=y=1;','const f=x=>{x=2;return x},g=y=>y++;u_x(u_y(1));');
sama('{let x=1;x++}x=1;y=1;','{let x=1;x++}u_x(1);u_y(1);');
sama('const o={x,y};x=1;y=1;','const o={x,y};u_x(1);u_y(1);');
uji('contoh rencana: nama yang dibayangi parameter',()=>assert.match(ubah('let t=0;const f=t=>{t=2;return t}\n// ==== b\nt=1;').kode,/const f=t=>\{t=2;return t\}/));
uji('deklarasi campuran tetap berurutan',()=>{const r=ubah('let a=1,x=a+1,b=x+1,z;\n// ==== b\nx=9;z=1;');assert.match(r.kode,/let a=1;u_x\(a\+1\);let b=x\+1;\n/);assert.deepEqual(r.keadaan,['x','z'])});
uji('let yang dibaca bagian sebelumnya ikut ke state.js',()=>{const r=ubah('const f=()=>v;\n// ==== b\nlet v=1;v=2;');assert.deepEqual(r.keadaan,['v']);assert.match(r.kode,/u_v\(1\);u_v\(2\);/)});
uji('fungsi yang dibungkus selalu lewat aksi',()=>{const r=ubah('function g(){return 1}\nconst o={g},p=g();\n// ==== b\nconst g0=g;g=()=>g0()+1;');assert.match(r.kode,/function g\(\)\{return 1\}aksi\.g=g;\nconst o=\{g:aksi\.g\},p=aksi\.g\(\);/);assert.match(r.kode,/const g0=aksi\.g;aksi\.g=\(\)=>g0\(\)\+1;/)});
uji('rujukan maju lewat aksi, rujukan sesudahnya langsung',()=>{const r=ubah('const f=()=>c+h();\n// ==== b\nconst c=1,d=2;function h(){return c}\n// ==== c\nconst q=c+h();');assert.match(r.kode,/const f=\(\)=>aksi\.c\+aksi\.h\(\);/);assert.match(r.kode,/const c=1,d=2;aksi\.c=c;function h\(\)\{return c\}aksi\.h=h;/);assert.match(r.kode,/const q=c\+h\(\);/)});
uji('nama lokal di bagian awal tidak ikut diganti',()=>assert.match(ubah('const f=c=>c+1,k=()=>c;\n// ==== b\nconst c=1;').kode,/const f=c=>c\+1,k=\(\)=>aksi\.c;/));
for(const [n,s] of [['pola larik','[x,y]=[1,2];'],['pola objek','({x}={x:1});y=1;'],['for of','for(x of [1])y=1;']])uji('berhenti pada '+n+' dan menyebut barisnya',()=>assert.throws(()=>ubah(awal+s),/baris 3/));
uji('berhenti bila nama aksi atau u_x sudah dipakai',()=>{assert.throws(()=>ubah('const f=aksi=>c;\n// ==== b\nconst c=1;'),/aksi/);assert.throws(()=>ubah(awal+'x=y=1;const u_x=1;'),/u_x/)});
uji('hasil tidak menyisakan tulisan langsung atau rujukan maju, dan berjalan sama',()=>{
  const asal='let n=0,log=[];const lihat=()=>log.push(n,nama(),TETAP);function jalan(){n+=1;return n}\n// ==== b\nconst TETAP=7;let sisa=3;function nama(){return "a"+sisa--}\nconst jalan0=jalan;jalan=()=>{n??=5;n*=2;return jalan0()+n++};\n// ==== c\njalan();lihat();jalan();lihat();n=null;jalan();lihat();log=[...log,n];hasil=JSON.stringify(log);';
  const r=ubah(asal);assert.equal(ubah(r.kode).sisa,0);const a={},b={};vm.runInNewContext(asal,a);
  vm.runInNewContext(r.modulKeadaan.replaceAll('export ','')+'const aksi={};'+r.kode.replace(/^import .*\n/gm,''),b);assert.ok(a.hasil.length>10);assert.equal(b.hasil,a.hasil)});
console.log(buruk?buruk+' masalah':'semua baik');process.exit(buruk?1:0);
