// memeriksa susunan modul di web/src/: npm run test:modules   (beberapa detik, tanpa peramban)
// Batasnya: urutan antarpembungkus fungsi yang sama, dan fungsi yang dipanggil tidak langsung saat dimuat, tidak diperiksa. Sesudah memindah modul di main.js, jalankan juga test dan test:visual
// Urutan impor di main.js adalah urutan jalannya. Modul hanya boleh mengimpor modul yang lebih awal; arah sebaliknya lewat aksi dan state.js
import fs from 'node:fs';import os from 'node:os';import path from 'node:path';import {parse} from 'acorn';import {analyze} from 'eslint-scope';import {AKAR} from '../tools/serve.mjs';
const PERAMBAN=new Set(`Array ArrayBuffer Blob Boolean DataView Date Error Float32Array Image Infinity Int16Array Int32Array Int8Array Intl JSON Map Math NaN NodeFilter Number Object Option Promise Reflect RegExp ResizeObserver Set String Symbol
 TextDecoder TextEncoder URL URLSearchParams Uint16Array Uint32Array Uint8Array WeakMap WeakSet addEventListener atob btoa cancelAnimationFrame clearInterval clearTimeout console decodeURIComponent devicePixelRatio document encodeURIComponent
 fetch getComputedStyle history innerHeight innerWidth isNaN localStorage location matchMedia navigator parseFloat parseInt performance queueMicrotask removeEventListener requestAnimationFrame self setInterval setTimeout structuredClone undefined`.split(/\s+/));
// Fungsi yang memang diganti seluruhnya, bukan dibungkus: modul yang mengisinya, harus persis menurut urutan ini
const GANTI={gambarPeta:['ui/collection.js','ui/atlas.js','ui/mobile.js'],gambarEropa:['ui/collection.js','ui/atlas.js','ui/mobile.js'],pergi:['engine/router.js','ui/atlas.js'],gambarB:['engine/stage.js','ui/lists.js']};

/** -> daftar masalah; kosong berarti baik */
export function periksa(folder,ganti={}){
  const berkas=fs.readdirSync(folder,{recursive:true}).map(f=>f.replaceAll('\\','/')).filter(f=>f.endsWith('.js')).sort(),M=new Map(),salah=[],pohon=new Map(),didaftar=new Set(),dipakai=[];
  for(const f of berkas){const k=fs.readFileSync(path.join(folder,f),'utf8'),O={ecmaVersion:2025,sourceType:'module',ranges:true,locations:true};let p;try{p=parse(k,O)}catch(e){salah.push(`${f}: ${e.message}`);continue}
    const impor=[];for(const s of p.body)if(/^(Import|Export(Named|All))Declaration$/.test(s.type)&&s.source?.value.startsWith('.')&&s.source.value.endsWith('.js')){const t=path.posix.join(path.posix.dirname(f),s.source.value);impor.push(t);if(!berkas.includes(t))salah.push(`${f}: ${s.source.value} tidak ada`)}
    if(f==='main.js'&&p.body.some(s=>s.type!=='ImportDeclaration'))salah.push('main.js harus berisi impor saja; kodenya di modul bagian');
    M.set(f,impor);pohon.set(f,p.body);const lingkup=analyze(p,{ecmaVersion:2025,sourceType:'module'}).globalScope;
    for(const n of new Set(lingkup.through.map(r=>r.identifier.name)))if(!PERAMBAN.has(n))salah.push(`${f}: ${n} dipakai tanpa diimpor (kalau bawaan peramban, tambahkan ke PERAMBAN di tests/modules.mjs)`);
    (function cari(n,induk){if(!n||typeof n!=='object')return;if(Array.isArray(n))return n.forEach(x=>cari(x,induk));if(n.type==='MemberExpression'&&n.object.name==='aksi'&&!n.computed){if(induk?.type==='AssignmentExpression'&&induk.left===n)didaftar.add(n.property.name);else dipakai.push([f,n.property.name])}for(const q in n)if(q!=='loc'&&q!=='range')cari(n[q],n.type?n:induk)})(p.body)}
  for(const [f,n] of new Map(dipakai.map(x=>[x.join(),x])).values())if(!didaftar.has(n))salah.push(`${f}: aksi.${n} tidak pernah didaftarkan`);
  const urut=M.get('main.js')??[];if(!urut.length)salah.push('main.js tidak mengimpor modul apa pun');
  for(const [f,L] of M){if(f==='main.js')continue;const i=urut.indexOf(f);for(const t of L){const j=urut.indexOf(t);if(t==='main.js'||j>=0&&(i<0||j>i))salah.push(`${f} mengimpor ${t}, yang lebih akhir di main.js`)}}
  // yang berjalan saat dimuat (di luar badan fungsi), menurut urutan main.js: aksi harus sudah ada saat dibaca, dan versi lama harus dibaca dulu sebelum diganti
  const ada=new Set(),isi={};for(const f of urut){const dibaca=new Set();(function jalan(n){if(!n||typeof n!=='object')return;if(Array.isArray(n))return n.forEach(jalan);if(/Function/.test(n.type))return;
    if(n.type==='AssignmentExpression'&&n.left.object?.name==='aksi'&&!n.left.computed){jalan(n.right);const x=n.left.property.name;(isi[x]??=[]).push(f);if(ada.has(x)&&!dibaca.has(x)&&!ganti[x])salah.push(`${f}: aksi.${x} menimpa versi sebelumnya tanpa membungkusnya`);ada.add(x);return}
    if(n.type==='MemberExpression'&&n.object.name==='aksi'&&!n.computed){const x=n.property.name;dibaca.add(x);if(!ada.has(x))salah.push(`${f}: aksi.${x} dibaca saat dimuat, sebelum didaftarkan`)}
    for(const q in n)if(q!=='loc'&&q!=='range')jalan(n[q])})(pohon.get(f))}
  for(const x in ganti)if(ganti[x].join()!==(isi[x]??[]).join())salah.push(`aksi.${x} diisi oleh ${isi[x]?.join(', ')}; menurut GANTI seharusnya ${ganti[x].join(', ')}`);
  const keadaan={},jalur=[];(function telusur(f){if(keadaan[f]===2)return;if(keadaan[f]===1){salah.push('impor melingkar: '+[...jalur.slice(jalur.indexOf(f)),f].join(' -> '));return}keadaan[f]=1;jalur.push(f);for(const t of M.get(f)??[])telusur(t);jalur.pop();keadaan[f]=2})('main.js');
  for(const f of berkas)if(!keadaan[f]&&M.has(f))salah.push(`${f} tidak diimpor dari mana pun`);
  return salah}

// contoh kecil yang harus ditolak, supaya pemeriksaannya sendiri terbukti bekerja
const CONTOH=[
  ['susunan yang benar',{'main.js':"import './a.js';import './b.js';",'a.js':"import {aksi} from './x.js';export const a=()=>aksi.b();",'b.js':"import {a} from './a.js';import {aksi} from './x.js';aksi.b=()=>1;a();",'x.js':'export const aksi={};'},null],
  ['dua modul saling mengimpor',{'main.js':"import './a.js';import './b.js';",'a.js':"import {b} from './b.js';export const a=()=>b;",'b.js':"import {a} from './a.js';export const b=()=>a;"},/melingkar: a\.js -> b\.js -> a\.js/],
  ['mengimpor modul yang lebih akhir',{'main.js':"import './a.js';import './b.js';",'a.js':"import {b} from './b.js';b();",'b.js':'export const b=()=>1;'},/a\.js mengimpor b\.js, yang lebih akhir/],
  ['pustaka mengimpor bagian',{'main.js':"import './a.js';",'a.js':"import {x} from './x.js';export const a=x;",'x.js':"import {a} from './a.js';export const x=()=>a;"},/x\.js mengimpor a\.js/],
  ['nama tanpa impor',{'main.js':"import './a.js';",'a.js':'const f=()=>lupa;'},/a\.js: lupa dipakai tanpa diimpor/],
  ['aksi yang tidak didaftarkan',{'main.js':"import './a.js';",'a.js':"import {aksi} from './x.js';aksi.hilang();",'x.js':'export const aksi={};'},/aksi\.hilang tidak pernah didaftarkan/],
  ['aksi dibaca sebelum didaftarkan',{'main.js':"import './b.js';import './a.js';",'a.js':"import {aksi} from './x.js';aksi.f=()=>1;",'b.js':"import {aksi} from './x.js';const f0=aksi.f;aksi.f=()=>f0();",'x.js':'export const aksi={};'},/b\.js: aksi\.f dibaca saat dimuat, sebelum didaftarkan/],
  ['aksi ditimpa tanpa dibungkus',{'main.js':"import './a.js';import './b.js';",'a.js':"import {aksi} from './x.js';aksi.f=()=>1;",'b.js':"import {aksi} from './x.js';aksi.f=()=>2;",'x.js':'export const aksi={};'},/b\.js: aksi\.f menimpa versi sebelumnya/],
  ['aksi diganti dengan urutan yang salah',{'main.js':"import './b.js';import './a.js';",'a.js':"import {aksi} from './x.js';aksi.f=()=>1;",'b.js':"import {aksi} from './x.js';aksi.f=()=>2;",'x.js':'export const aksi={};'},/aksi\.f diisi oleh b\.js, a\.js/,{f:['a.js','b.js']}],
  ['aksi dibungkus dengan benar',{'main.js':"import './a.js';import './b.js';",'a.js':"import {aksi} from './x.js';const g=()=>aksi.f();aksi.f=()=>1;",'b.js':"import {aksi} from './x.js';const f0=aksi.f;aksi.f=()=>f0();",'x.js':'export const aksi={};'},null],
  ['modul yang terlupakan',{'main.js':"import './a.js';",'a.js':'','z.js':''},/z\.js tidak diimpor/],
  ['kode di main.js',{'main.js':"import './a.js';const a=1;",'a.js':''},/main\.js harus berisi impor saja/]];
let buruk=0;const T=fs.mkdtempSync(path.join(os.tmpdir(),'panoply-modul-'));
try{for(const [i,[n,F,pola,ganti]] of CONTOH.entries()){const d=path.join(T,String(i));fs.mkdirSync(d);for(const f in F)fs.writeFileSync(path.join(d,f),F[f]);const s=periksa(d,ganti),ok=pola?s.some(x=>pola.test(x)):!s.length;console.log(ok?'baik ':'SALAH','contoh:',n,ok?'':s);if(!ok)buruk++}}finally{fs.rmSync(T,{recursive:true,force:true})}
const s=periksa(path.join(AKAR,'web/src'),GANTI);for(const x of s)console.log('SALAH',x);buruk+=s.length;console.log(buruk?buruk+' masalah':'semua baik');process.exit(buruk?1:0);
