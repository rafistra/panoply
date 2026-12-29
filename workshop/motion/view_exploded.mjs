// node gerak/view_exploded.mjs out.png k W H id[:t] ...
process.chdir('/home/claude/zirah');const {buka,tutup}=await import('/home/claude/zirah/alat.mjs');import {execFileSync} from 'child_process';
const [out,k,W,H,...L]=process.argv.slice(2);const p=await buka(+W,+H);const S=[];for(const x of L){const [id,t]=x.split(':');await p.evaluate(r=>self.__p.pergi(r),'urai/'+id);await p.waitForTimeout(150);await p.siap();if(t!==undefined)await p.evaluate(t=>self.__p.setT(t),+t);await p.waitForTimeout(350);const f=`/tmp/ur_${process.pid}_${S.length}.png`;await p.screenshot({path:f});S.push(f)}await tutup();
execFileSync('python3',['-c',`import sys,cv2,numpy as np
k=int(sys.argv[2]);I=[cv2.imread(f) for f in sys.argv[3:]];z=np.zeros_like(I[0]);I+= [z]*(-len(I)%k);cv2.imwrite(sys.argv[1],np.vstack([np.hstack(I[i:i+k]) for i in range(0,len(I),k)]))`,out,k,...S]);
