// node gerak/view_swing.mjs id out.png k N "t,az,el,y,h[,x]" ...   kunci dari gerak/swing-keys.json
process.chdir('/home/claude/zirah');const {buka,tutup}=await import('/home/claude/zirah/alat.mjs');import fs from 'fs';import {execFileSync} from 'child_process';
const [id,out,k,N,...L]=process.argv.slice(2);const q=JSON.parse(fs.readFileSync('gerak/swing-keys.json'))[id],K=Array.isArray(q)?q:q.kunci;const p=await buka(900,700);p.on('console',m=>m.type()==='error'&&console.log('E',m.text().slice(0,900)));await p.ke('zirah/'+id);await p.siap();await p.evaluate(()=>self.__p.setT(99));await p.waitForTimeout(300);const S=[];let lt=null;
for(const [i,x] of L.entries()){const [t,az,e,y,h,xx]=x.split(',').map(Number);const [u,l]=await p.evaluate(a=>self.__p.ayun(...a),[K,t,az,e,y,h,+N,+N,xx||0]);if(t!==lt)console.log(t,'[kurang mm, tekuk, puntir]',JSON.stringify(l));lt=t;const f=`/tmp/ay_${process.pid}_${i}.png`;fs.writeFileSync(f,Buffer.from(u.split(',')[1],'base64'));S.push(f)}await tutup();
execFileSync('python3',['-c',`import sys,cv2,numpy as np
k=int(sys.argv[2]);I=[]
for f in sys.argv[3:]:
    a=cv2.imread(f,-1).astype(np.float32);b=np.array([122,70,36],np.float32);I.append((a[...,:3]*(a[...,3:]/255)+b*(1-a[...,3:]/255)).astype(np.uint8))
z=np.zeros_like(I[0]);I+=[z]*(-len(I)%k);cv2.imwrite(sys.argv[1],np.vstack([np.hstack(I[i:i+k]) for i in range(0,len(I),k)]))`,out,k,...S]);
