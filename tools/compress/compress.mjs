// memadatkan data biner di berkas JSON situs tanpa mengubah bentuknya: node compress.mjs <folder> ; tiap blob yang untung ditulis "*[segmen]|base64"
import fs from 'fs';import path from 'path';import zlib from 'zlib';import {createRequire} from 'module';import {MeshoptDecoder as D} from './meshopt_decoder_reference.js';
import {MeshoptEncoder as E} from 'meshoptimizer';await E.ready;
const gz=b=>zlib.gzipSync(b,{level:6}).length;E.encodeVertexVersion?.(0);
function titik(u,out,st){const n=u.length/out;if(!Number.isInteger(n)||n<16)return null;let s=u;if(st!==out){s=new Uint8Array(n*st);for(let i=0;i<n;i++)s.set(u.subarray(i*out,i*out+out),i*st)}return[1,n,st,out,E.encodeVertexBuffer(s,n,st)]}
function indeks(u,sz){const n=u.length/sz;if(!Number.isInteger(n)||n%3||n<30)return null;return[2,n,sz,sz,E.encodeIndexBuffer(new Uint8Array(u),n,sz)]}
const terbaik=(u,L)=>{let b=[0,u.length,1,1,u],g=gz(u)*.97;for(const c of L){if(!c)continue;const k=gz(c[4]);if(k<g){g=k;b=c}}return b};
export function buka(segs){let n=0;for(const s of segs)n+=s[1]*s[3];const o=new Uint8Array(n);let p=0;for(const [k,c,st,out,d] of segs){const L=c*out;if(!k)o.set(d,p);else if(k===2){const t=new Uint8Array(L);D.decodeIndexBuffer(t,c,st,d);o.set(t,p)}else if(st===out)D.decodeVertexBuffer(o.subarray(p,p+L),c,st,d);else{const t=new Uint8Array(c*st);D.decodeVertexBuffer(t,c,st,d);for(let i=0;i<c;i++)for(let j=0;j<out;j++)o[p+i*out+j]=t[i*st+j]}p+=L}return o}
const stat={a:0,b:0,ga:0,gb:0,bulat:0};
function bulat(u,o,n,K){const v=new DataView(u.buffer,u.byteOffset);for(let i=0;i<n;i++){const x=v.getFloat32(o+i*4,true),y=Math.round(x*K)/K;v.setFloat32(o+i*4,y,true)}}
const LB={5120:1,5121:1,5122:2,5123:2,5125:4,5126:4},NK={SCALAR:1,VEC2:2,VEC3:3,VEC4:4,MAT4:16};
function pandangan(u,V){          // V: [awal, panjang, jenis komponen, jenis, indeks?]
  V=[...new Map(V.map(v=>[v[0],v])).values()].sort((a,b)=>a[0]-b[0]);const S=[];let p=0;const mentah=(a,b)=>{if(b>a)S.push([0,b-a,1,1,u.subarray(a,b)])};
  for(const [o,n,c,t,ix,nr] of V){if(o<p)throw new Error('tumpang tindih');mentah(p,o);const s=u.slice(o,o+n),sz=LB[c]*NK[t];let L=[];if(c===5126&&t!=='MAT4')bulat(s,0,n/4,nr?2048:t==='VEC2'?16384:65536);if(ix)L=[indeks(s,LB[c])];else if(t!=='MAT4'){const st=n%4||sz%4===0?sz:4*Math.ceil(sz/4);L=[sz%4?null:titik(s,sz,sz),sz%4?titik(s,sz,4*Math.ceil(sz/4)):null,titik(s,4*Math.ceil(sz/4),4*Math.ceil(sz/4))]}S.push(terbaik(s,L));p=o+n}mentah(p,u.length);return S}
function tulis(S){return '*'+JSON.stringify(S.map(s=>[...s.slice(0,4),s[4].length]))+'|'+Buffer.concat(S.map(s=>Buffer.from(s[4]))).toString('base64')}
const sama=(a,b,S)=>{let p=0;for(const [k,c,st,out] of S){const L=c*out;if(k===2){const T=st===2?Uint16Array:Uint32Array,x=new T(a.slice(p,p+L).buffer),y=new T(b.slice(p,p+L).buffer);for(let i=0;i<c;i+=3){const q=[x[i],x[i+1],x[i+2]],r=y.indexOf(x[i],i)-i;if(r<0||r>2||y[i+(r+1)%3]!==q[1]||y[i+(r+2)%3]!==q[2])return false}}else for(let i=p;i<p+L;i++)if(a[i]!==b[i])return false;p+=L}return true};
function blob(s,k,ayah){const u=new Uint8Array(Buffer.from(s,'base64'));let S,asal=u;
  if(k==='glb'){const v=new DataView(u.buffer,u.byteOffset),jl=v.getUint32(12,true),g=JSON.parse(Buffer.from(u.subarray(20,20+jl)).toString()),B=28+jl,nr=new Set(g.meshes.flatMap(m=>m.primitives.map(p=>p.attributes.NORMAL))),ix=new Set(g.meshes.flatMap(m=>m.primitives.map(p=>p.indices)));if(g.accessors.some(a=>a.sparse))return null;const pk={};g.accessors.forEach(a=>pk[a.bufferView]=(pk[a.bufferView]??0)+1);
    S=pandangan(u,g.accessors.map((a,i)=>[a,i]).filter(([a])=>a.bufferView!==undefined&&pk[a.bufferView]===1&&!a.byteOffset).map(([a,i])=>{const w=g.bufferViews[a.bufferView];return[B+(w.byteOffset??0),w.byteLength,a.componentType,a.type,ix.has(i),nr.has(i)]}))}
  else if(k==='b'&&ayah.jala){S=pandangan(u,Object.values(ayah.jala).flatMap(m=>Object.entries(m.a).map(([n,[a,w]])=>[w.byteOffset??0,w.byteLength,a.componentType,a.type,n==='I',n==='NORMAL'])))}
  else{const L=[];if(k==='i')L.push(indeks(u,2),indeks(u,4));else for(const o of [2,3,4,6,8,12])if(u.length%o===0)L.push(titik(u,o,4*Math.ceil(o/4)));S=[terbaik(u,L)]}
  if(S.every(x=>!x[0]))return null;const t=tulis(S);if(t.length>s.length*.95)return null;
  const kb=buka(baca(t));let c=u;if(S.some(x=>x[0]!==0)&&(k==='glb'||k==='b'&&ayah.jala)){c=u.slice();let p=0;for(const x of S){p+=x[1]*x[3]}if(p!==u.length)throw new Error('panjang');}
  // nilai float dibulatkan 15 mikrometer; bandingkan dengan toleransi itu
  if(c===u){if(!sama(u,kb,S))throw new Error('beda '+k)}else{let p=0;for(const x of S){const L=x[1]*x[3],a=u.slice(p,p+L),b=kb.slice(p,p+L);if(!sama(a,b,[x])){if(L%4)throw new Error('beda '+k);const f=new Float32Array(a.buffer),g=new Float32Array(b.buffer);for(let i=0;i<f.length;i++)if(!(Math.abs(f[i]-g[i])<2.5e-4))throw new Error('beda float '+k+' '+f[i]+' '+g[i])}p+=L}}
  return t}
export function baca(t){const q=t.indexOf('|'),H=JSON.parse(t.slice(1,q)),b=new Uint8Array(Buffer.from(t.slice(q+1),'base64'));let p=0;return H.map(([k,c,st,out,n])=>{const s=[k,c,st,out,b.subarray(p,p+n)];p+=n;return s})}
function jalan(o){for(const k in o){const v=o[k];if(typeof v==='string'){if(v.length>600&&v.length%4===0&&!/[^A-Za-z0-9+/=]/.test(v)){const t=blob(v,k,o);if(t)o[k]=t}}else if(v&&typeof v==='object')jalan(v)}}
const R=process.argv[2],L=[];(function cari(d){for(const n of fs.readdirSync(d,{withFileTypes:true})){const f=path.join(d,n.name);if(n.isDirectory())cari(f);else if(/\.json$/.test(n.name)&&fs.statSync(f).size>4000)L.push(f)}})(R);
const saring=process.argv[3]?new RegExp(process.argv[3]):/./;for(const f of L){if(!saring.test(f))continue;const s=fs.readFileSync(f),o=JSON.parse(s);jalan(o);const t=Buffer.from(JSON.stringify(o));if(t.length<s.length*.97){fs.writeFileSync(f,t);stat.a+=s.length;stat.b+=t.length;const ga=gz(s),gb=gz(t);stat.ga+=ga;stat.gb+=gb;if(process.argv[4])console.log(path.relative(R,f),s.length>>10,'->',t.length>>10,'| gz',ga>>10,'->',gb>>10)}}
console.log('padat',JSON.stringify(Object.fromEntries(Object.entries(stat).map(([k,v])=>[k,k==='bulat'?v:(v/1e6).toFixed(1)]))));
