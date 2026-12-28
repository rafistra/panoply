"""segitiga lapisan dalam yang tertutup rapat oleh jubah tidak dibawa"""
import numpy as np
NAx,NYx=72,160; CYL=lambda q:(np.arctan2(q[...,0],q[...,2]+.03),q[...,1],np.hypot(q[...,0],q[...,2]+.03)); sel=lambda a,y:((np.round(a/(2*np.pi)*NAx).astype(int))%NAx,np.clip(np.round(-y/.01).astype(int),0,NYx-1))
def tutup(SIM):
    F=np.zeros((NAx,NYx),bool); RJ=np.zeros((NAx,NYx)); jp,jt=next((s[2],np.asarray(s[4]).reshape(-1,3)) for s in SIM if s[0]=='jubah')
    for i in range(7):
        for j in range(7-i): a,y,r=CYL(jp[jt[:,0]]*i/6+jp[jt[:,1]]*j/6+jp[jt[:,2]]*(6-i-j)/6); k=sel(a,y); F[k]=1; np.maximum.at(RJ,k,r)
    for _ in range(2): F=F|(np.roll(F,1,0)&np.roll(F,-1,0)); F[:,1:-1]|=F[:,:-2]&F[:,2:]
    E=F&np.roll(F,1,0)&np.roll(F,-1,0); G=E.copy()
    for k in range(1,3): G[:,k:]&=E[:,:-k]; G[:,:-k]&=E[:,k:]
    o={}
    for l,n,p,w,t in SIM:
        if n not in('gambeson','baju_rantai','tudung_rantai'): continue
        a,y,r=CYL(p); k=sel(a,y); q=G[k]&(r<RJ[k]+.003); q&=~((y<-.62)&(np.abs(np.sin(a))<.62)) if n=='baju_rantai' else True; 
        # di sekitar lubang lengan rantainya tetap dibawa: celahnya terbuka saat lengan menyilang ke depan
        if n=='baju_rantai': q&=np.minimum(*[np.linalg.norm((p-[sx*.17,-.31,-.03])*[1,.85,1],axis=1) for sx in(1,-1)])>.15
        t=np.asarray(t).reshape(-1,3); o[n]=~q[t].all(1)
    return o
