import numpy as np,cv2,sys
from lihat2 import render
W={'kain':(110,70,50),'kerah':(225,232,238),'tali':(60,60,190),'bulu':(40,55,75),'kulit':(50,80,120),'besi':(45,42,42),'emas':(90,180,225),'sutra':(40,38,40),'putih':(235,238,240),'sane':(90,130,95),'egawa':(110,160,190),'bambu':(110,170,200),'bulu_panah':(210,215,220),'rotan':(150,200,220),'baja':(200,200,200)}
L=np.load('sam_kain.npy',allow_pickle=True).item(); M=np.load('lapis2_male.npy',allow_pickle=True)[0]; Z,EX=np.load('sam_zirah.npy',allow_pickle=True)
buang=sys.argv[1].split(',') if len(sys.argv)>1 else []
P=[(M['manekin'],(190,200,210))]+[(m,W[n.split('__')[1]]) for n,m in L.items()]
for n,m in Z.items():
    c,mat=n.split('__')
    if c in('yumi','panah') or c in buang: continue
    if mat=='sane':
        g=np.clip(m[4].mean(1),0,1)**.45; q=np.digitize(g,[.35,.5,.65,.8,.92]); k=q[m[2][:,0]]
        for i in range(6):
            if (k==i).any(): P.append(((m[0],m[1],m[2][k==i]),tuple(int(x*(.55+.09*i)) for x in (120,190,140))))
    else: P.append((m[:3],W[mat]))
if __name__=='__main__': cv2.imwrite('t.jpg',np.hstack([render(P,z,560,1160,590,-.70) for z in(0,-.7,1.0,3.14)]))
