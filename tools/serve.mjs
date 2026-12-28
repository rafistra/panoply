// server kecil untuk membuka situs di komputer sendiri: npm run layani [-- folder port]
import http from 'node:http';import fs from 'node:fs';import path from 'node:path';import {fileURLToPath} from 'node:url';
export const AKAR=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
const T={'.html':'text/html; charset=utf-8','.json':'application/json','.js':'text/javascript','.css':'text/css; charset=utf-8','.png':'image/png','.jpg':'image/jpeg','.webp':'image/webp','.woff2':'font/woff2','.svg':'image/svg+xml'};
export function server(folder,hilang=new Set()){const D=path.resolve(folder);return http.createServer((r,o)=>{const u=decodeURIComponent(r.url.split('?')[0]),f=path.join(D,u.endsWith('/')?u+'index.html':u);
  if(!(f+path.sep).startsWith(D+path.sep)||!fs.existsSync(f)||!fs.statSync(f).isFile()){hilang.add(u);o.writeHead(404);return o.end('tidak ada')}o.writeHead(200,{'content-type':T[path.extname(f)]??'application/octet-stream','cache-control':'no-cache'});fs.createReadStream(f).pipe(o)})}
if(process.argv[1]&&path.resolve(process.argv[1])===fileURLToPath(import.meta.url)){const [,,folder=path.join(AKAR,'situs'),port='8080']=process.argv;server(folder).listen(+port,'127.0.0.1',()=>console.log(`Panoply: http://localhost:${port}/`))}
