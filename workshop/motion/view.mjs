// node gerak/lihat.mjs id out.png k N "t,az,el,y,h,x" ...   (derajat)
process.chdir('/home/claude/zirah');const {buka,tutup}=await import('/home/claude/zirah/alat.mjs');import fs from 'fs';import {execFileSync} from 'child_process';
const [id,out,k,N,...V]=process.argv.slice(2),r=Math.PI/180;const p=await buka(500,500,{hash:'#zirah/'+id,uji:true});await p.siap();const S=[];
for(const v of V){const [t,az,el,y,h,x=0]=v.split(',').map(Number);const u=await p.evaluate(a=>self.__p.lihat(...a),[t,az*r,el*r,y,h,x,{N:+N}]);const f=`/tmp/gl_${process.pid}_${S.length}.png`;fs.writeFileSync(f,Buffer.from(u.split(',')[1],'base64'));S.push(f)}
await tutup();execFileSync('python3',['-c',`import sys
from PIL import Image,ImageDraw
k,N=int(sys.argv[1]),int(sys.argv[2]);V=sys.argv[4].split('|');S=sys.argv[5:];o=Image.new('RGB',(k*N,-(-len(S)//k)*N),(70,92,132));d=ImageDraw.Draw(o)
for i,f in enumerate(S): m=Image.open(f).convert('RGBA');p=(i%k*N,i//k*N);o.paste(m,p,m);d.text((p[0]+4,p[1]+3),V[i].split(',')[0],fill=(255,255,0))
o.save(sys.argv[3])`,k,N,out,V.join('|'),...S]);S.forEach(f=>fs.unlinkSync(f));
