// sekali pakai: menulis ulang web/src/main.js supaya siap dipecah menjadi modul.  node tools/convert-state.mjs   (dihapus setelah kode dipecah)
// Modul ES tidak bisa menulis variabel milik modul lain, dan modul yang lebih awal tidak bisa mengimpor yang lebih akhir. Karena itu:
// - variabel yang ditulis atau dibaca lintas arah pindah ke state.js, dan ditulis lewat u_<nama>(nilai)
// - fungsi yang dibungkus, dan nama yang dipakai sebelum bagiannya, dipanggil lewat aksi.<nama>
import fs from 'node:fs';import path from 'node:path';import {fileURLToPath} from 'node:url';import {parse} from 'acorn';import {analyze} from 'eslint-scope';
const OPSI={ecmaVersion:2025,sourceType:'module',ranges:true,locations:true},POLOS=new Set(['Literal','Identifier','CallExpression','MemberExpression','TemplateLiteral']);

export function ubah(k){
  const pohon=parse(k,OPSI),M=analyze(pohon,{ecmaVersion:2025,sourceType:'module'}).globalScope.childScopes[0];
  const induk=new Map(),nama=new Set();(function jalan(n,p){if(!n||typeof n!=='object')return;if(Array.isArray(n))return n.forEach(x=>jalan(x,p));if(n.type)induk.set(n,p);if(n.type==='Identifier')nama.add(n.name);for(const q in n)if(q!=='loc'&&q!=='range')jalan(n[q],n.type?n:p)})(pohon.body,pohon);
  const batas=[0,...[...k.matchAll(/^\/\/ ==== /gm)].map(m=>m.index)],bagian=i=>batas.findLastIndex(b=>b<=i),gagal=(n,s)=>{throw new Error(`baris ${n.loc.start.line}: ${s}`)};
  const S=[],ubahan=[],ganti=(a,b,s,tutup=0)=>ubahan.push({a,b,s,tutup}),lewat=[];let sisa=0;

  for(const v of M.variables){const d=v.defs[0];if(d.type==='ImportBinding')continue;const bd=bagian(d.name.range[0]),di=r=>bagian(r.identifier.range[0]);
    const tulis=v.references.filter(r=>r.isWrite()&&!r.init),luar=tulis.filter(r=>di(r)!==bd),maju=v.references.filter(r=>di(r)<bd);if(!luar.length&&!maju.length)continue;sisa+=luar.length+maju.length;
    if(d.parent?.kind==='let')S.push({v,d,bd,tulis});
    else if(d.type==='FunctionName'&&tulis.length)lewat.push({v,d,rujukan:v.references});
    else if(tulis.length)gagal(d.name,`${v.name} ditulis ulang, tetapi bukan let atau fungsi`);
    else lewat.push({v,d,rujukan:maju})}
  if(lewat.length&&nama.has('aksi')&&!/import \{aksi\}/.test(k))throw new Error('nama aksi sudah dipakai');
  for(const {v} of S)if(nama.has('u_'+v.name))throw new Error(`nama u_${v.name} sudah dipakai`);

  // variabel bersama: semua penulisan lewat pengubahnya
  const milik=new Set(S.map(x=>x.d.node));
  for(const {v,d,tulis} of S){const n=v.name,u='u_'+n;if(d.node.id.type!=='Identifier')gagal(d.name,`${n} dideklarasikan lewat pola`);
    for(const r of tulis){const id=r.identifier,p=induk.get(id);
      if(p.type==='UpdateExpression'){const o=p.operator[0],g=induk.get(p),dibuang=g.type==='ExpressionStatement'||g.type==='ForStatement'&&(g.update===p||g.init===p);ganti(p.start,p.end,p.prefix||dibuang?`${u}(${n}${o}1)`:`(${u}(${n}${o}1)${o==='+'?'-':'+'}1)`);continue}
      if(p.type!=='AssignmentExpression'||p.left!==id)gagal(id,`${n} ditulis lewat pola atau perulangan; tangani dengan tangan`);
      const o=p.operator,akhir=k.indexOf(o,id.end)+o.length,logis=/^(\?\?|\|\||&&)=$/.test(o),kurung=!POLOS.has(p.right.type);
      if(o==='=')ganti(p.start,akhir,u+'(');else if(logis)ganti(p.start,akhir,`${n}${o.slice(0,-1)}${u}(`);else ganti(p.start,akhir,`${u}(${n}${o.slice(0,-1)}${kurung?'(':''}`);
      ganti(p.end,p.end,o==='='||logis||!kurung?')':'))',1)}}
  // deklarasinya menjadi pengisian awal di tempat yang sama; sisa deklarator tetap let, dengan urutan yang sama
  for(const s of pohon.body){if(s.type!=='VariableDeclaration'||!s.declarations.some(d=>milik.has(d)))continue;let lalu=s.start,sebelum=null;
    for(const d of s.declarations){const sela=k.slice(sebelum===null&&lalu===s.start?s.start+3:lalu,d.start);if(sela.replace(/[\s,]/g,''))gagal(d,'ada komentar di antara deklarator');
      if(!milik.has(d)){if(sebelum==='biasa')ganti(lalu,d.start,k.slice(lalu,d.start));else ganti(lalu,d.start,(sebelum?';':'')+'let ');sebelum='biasa'}
      else if(!d.init)ganti(lalu,d.end,'');
      else{ganti(lalu,d.start,sebelum?';':'');ganti(d.start,k.indexOf('=',d.id.end)+1,`u_${d.id.name}(`);ganti(d.end,d.end,')',1);sebelum='bersama'}
      lalu=d.end}
    if(!sebelum)ganti(lalu,s.end,'')}
  // aksi: didaftarkan tepat setelah didefinisikan
  for(const {v,d,rujukan} of lewat){const n=v.name,s=d.type==='FunctionName'?d.node:d.parent;if(induk.get(s)!==pohon)gagal(d.name,`${n} tidak didefinisikan di tingkat atas`);
    if(d.type==='FunctionName')(function cari(x){if(!x||typeof x!=='object')return;if(Array.isArray(x))return x.forEach(cari);if(x.type==='ThisExpression')gagal(x,`${n} memakai this`);if(/^Function/.test(x.type)&&x!==s)return;for(const q in x)if(q!=='loc'&&q!=='range')cari(x[q])})(s);
    ganti(s.end,s.end,`${s.type==='FunctionDeclaration'||k[s.end-1]===';'?'':';'}aksi.${n}=${n};`,2);
    for(const r of rujukan){if(r.init)continue;const id=r.identifier,p=induk.get(id);if(r.isWrite()&&(p.type!=='AssignmentExpression'||p.operator!=='='))gagal(id,`${n} ditulis dengan cara yang tidak didukung`);
      if(p.type==='Property'&&p.shorthand)ganti(id.start,id.end,`${n}:aksi.${n}`);else ganti(id.start,id.end,`aksi.${n}`)}}

  ubahan.sort((x,y)=>x.a-y.a||(y.tutup===1)-(x.tutup===1)||x.b-y.b);let h='',i=0;for(const {a,b,s} of ubahan){if(a<i)throw new Error('ubahan bertumpuk di '+k.slice(a-30,a+40));h+=k.slice(i,a)+s;i=b}h+=k.slice(i);
  const judul=b=>b?k.slice(batas[b]+8,k.indexOf('\n',batas[b])).split(/:| ====/)[0].trim():'mesin 3D';let kini=-1;
  const modulKeadaan=S.map(({v,bd})=>(bd!==kini?(kini=bd,`// ${judul(bd)}\n`):'')+`export let ${v.name};export const u_${v.name}=v=>${v.name}=v;\n`).join('');
  return{kode:h,keadaan:S.map(x=>x.v.name),aksi:lewat.map(x=>x.v.name),modulKeadaan,sisa}}

if(process.argv[1]&&path.resolve(process.argv[1])===fileURLToPath(import.meta.url)){
  const W=f=>path.join(path.dirname(fileURLToPath(import.meta.url)),'../web/src',f),r=ubah(fs.readFileSync(W('main.js'),'utf8'));
  if(!r.sisa){console.log('tidak ada yang perlu diubah');process.exit()}
  const pakai=r.keadaan.flatMap(n=>[n,'u_'+n]).filter(n=>new RegExp(`\\b${n}\\b`).test(r.kode)),impor=`import {aksi} from './actions.js';\nimport {${pakai.join(',')}} from './state.js';\n`;
  const akhir=[...r.kode.matchAll(/^import .*\n/gm)].at(-1),i=akhir.index+akhir[0].length,kode=r.kode.slice(0,i)+impor+r.kode.slice(i);
  if(ubah(kode).sisa)throw new Error('masih ada tulisan langsung atau rujukan maju');
  fs.writeFileSync(W('main.js'),kode);
  fs.writeFileSync(W('state.js'),`// Keadaan yang dipakai bersama. Bacalah langsung, tetapi tulislah lewat u_<nama>(nilai): modul lain tidak bisa mengisi variabel yang diimpor.\n// Nilai awalnya diisi oleh bagian yang memilikinya\n`+r.modulKeadaan);
  fs.writeFileSync(W('actions.js'),`// Fungsi dan data yang dipakai sebelum bagiannya dimuat, atau yang dibungkus oleh bagian lain. Didaftarkan tepat setelah didefinisikan.\n// Baca saat dipakai, jangan disalin di tingkat atas modul, supaya pembungkusnya ikut terpanggil\nexport const aksi={};\n`);
  console.log(r.keadaan.length,'variabel ke state.js:',r.keadaan.join(' '));console.log(r.aksi.length,'nama lewat aksi:',r.aksi.join(' '))}
