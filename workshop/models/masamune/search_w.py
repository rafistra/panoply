# cari letak wakizashi: kedalaman titik badan/tangan/katana di dalam batang wakizashi harus negatif
from toolkit import *
import itertools
s=open(SINI+'weapons.py').read(); s=s[:s.index("WK=json.load")].replace('from alat import *','',1); exec(s)
G=np.load(SINI+'titik_gerak.npy'); L_,LT_,so=SP['wakizashi']; tkw=lengkung(L_**2/(8*so),L_)
ss_=np.linspace(-.012-LT_,L_+.028,150); c=tkw(ss_); wr=np.where(np.abs(ss_+.006)<.012,.033,.0215); tr=np.where(np.abs(ss_+.006)<.012,.031,.0145)
Z_=np.load(SINI+'titik_gerak.npz'); ks=sorted(Z_.files); nh=12*6; rp=lambda P_:np.unique(np.round(P_[(P_[:,1]>-.75)&(P_[:,1]<-.36)&(P_[:,2]>-.15)]/.003).astype(int),axis=0)*.003
GR=dict(badan=rp(Q),tangan0=rp(np.concatenate([Z_[k] for k in ks[:6]])),tangan=rp(np.concatenate([Z_[k] for k in ks[6:nh]])),sarung0=rp(Z_[ks[nh]]),sarung=rp(np.concatenate([Z_[k] for k in ks[nh+1:nh+5]])),katana0=rp(np.concatenate([Z_[k] for k in ks[nh+5:nh+10]])),katana=rp(np.concatenate([Z_[k] for k in ks[nh+10:]]))); print({k:len(x) for k,x in GR.items()}); hs=[]
tb=np.load(SINI+'do_tabel.npz')
def badan(Q_):
    y=Q_[:,1]; f=lambda n:np.interp(-y,-tb['yo'],tb[n]); s,c_=Q_[:,0],Q_[:,2]+.02; z=np.where(c_>=0,f('ZF'),f('ZB')); e=((np.abs(s)/f('AX'))**2.7+(np.abs(c_)/z)**2.7)**(1/2.7); return np.where((y<-.38)&(y>-.61),(e-1)*np.hypot(s,c_)/np.maximum(e,.1),1)
kc=cKDTree(c)
def dalam(Pt,R,T):
    p=(Pt-T)@R; p=p[(np.abs(p[:,2])<.04)&(np.abs(p[:,0])<.07)]; 
    if not len(p): return .02
    d,i=kc.query(p); r=p-c[i]; e=np.sqrt((r[:,0]/wr[i])**2+(r[:,2]/tr[i])**2+(np.maximum(np.abs(r[:,1])-.004,0)/.004)**2); return float(min(.02,((e-1)*tr[i]).min()))
bb=dict(badan=2.,tangan0=2.,tangan=2.,sarung0=2.,sarung=1.2,katana0=2.,katana=1.2)
import random; rn=random.Random(1)
def nilai(x):
    R,T,A,_=letak_w(list(x[:3]),x[3],x[4],.09); b_=badan(A@R.T+T).min(); m={'dada':b_}|{k:dalam(P_,R,T) for k,P_ in GR.items()}; return sum(bb.get(k,2.)*max(0,.0015-v_) for k,v_ in m.items())*1000+max(0,b_-.003)*350+0+max(0,abs(x[3]-65)-25)*.3+max(0,-x[4])*.2,m

hsl=[]
for x0 in([.008,-.553,.146,91,26],[-.02,-.54,.142,93,20],[.03,-.555,.14,85,10],[-.04,-.55,.142,85,8],[-.006,-.554,.160,75,18]):
    x=np.array(x0,float); f0=nilai(x)[0]; st=np.array([.015,.012,.010,8,8])
    for it in range(260):
        y=x+np.array([rn.gauss(0,1) for _ in st])*st*(.985**it+.04); f=nilai(y)[0]
        if f<f0: x,f0=y,f
    hsl.append((f0,x)); print(round(f0,1),x.round(3).tolist(),{k:round(float(v_)*1000,1) for k,v_ in nilai(x)[1].items()},flush=True)
hsl.sort(key=lambda q:q[0]); x=hsl[0][1]; json.dump([x[:3].tolist(),float(x[3]),float(x[4]),.09],open(SINI+'placement_w.json','w'))
