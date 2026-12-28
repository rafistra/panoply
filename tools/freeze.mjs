// sekali pakai: membekukan hasil semua tambalan lama (.reference/situs/) menjadi sumber di web/
import fs from 'node:fs';import path from 'node:path';import {AKAR} from './serve.mjs';
const S=path.join(AKAR,'.reference/situs'),W=path.join(AKAR,'web');let t=fs.readFileSync(path.join(S,'index.html'),'utf8');
const a=t.lastIndexOf('<script type="module">'),b=t.lastIndexOf('</script>');if(a<0||b<a)throw new Error('modul tidak ditemukan');
let js=t.slice(a+'<script type="module">'.length,b).trimStart();
for(const [x,y] of [["'./lib/three.module.min.js'","'three'"],["'./lib/OrbitControls.js'","'three/addons/controls/OrbitControls.js'"],["'./lib/GLTFLoader.js'","'three/addons/loaders/GLTFLoader.js'"]]){if(js.split(x).length!==2)throw new Error('impor: '+x);js=js.replace(x,y)}
if(/['"`]\.?\/?lib\//.test(js))throw new Error('masih ada rujukan lib/');
const css=[];let h=(t.slice(0,a)+'<script type="module" src="./src/main.js"></script>'+t.slice(b+'</script>'.length)).replace(/<style[^>]*>([\s\S]*?)<\/style>/g,(_,c)=>{css.push(c.trim());return''});
if(h.split('</head>').length!==2)throw new Error('</head> tidak tunggal');h=h.replace('</head>','<link rel="stylesheet" href="./src/styles.css"></head>').replace(/\n{2,}/g,'\n');
fs.rmSync(path.join(W,'public'),{recursive:true,force:true});fs.mkdirSync(path.join(W,'src'),{recursive:true});fs.writeFileSync(path.join(W,'src/main.js'),js);fs.writeFileSync(path.join(W,'src/styles.css'),css.join('\n')+'\n');fs.writeFileSync(path.join(W,'index.html'),h);
fs.cpSync(S,path.join(W,'public'),{recursive:true,filter:f=>f!==path.join(S,'index.html')&&f!==path.join(S,'lib')});console.log('beku:',js.length,'huruf JS,',css.length,'blok CSS');
