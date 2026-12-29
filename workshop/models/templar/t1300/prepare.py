# tudung rantai didorong ke luar rompi (di patung St Maurice tudung dipakai di atas rompi)
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel/templar'); from common import *
M,B,_,_=lama(); R=rompi(.4); 
with antre(): D=Benda([R,M['baju_rantai']],.003,(-.36,-.60,-.30),(.36,-.05,.30))
V,n,F=M['tudung_rantai'][:3]; V=V.copy(); V0=V.copy(); E,*_=rusuk(F); A=sp.coo_matrix((np.ones(len(E)*2),(np.r_[E[:,0],E[:,1]],np.r_[E[:,1],E[:,0]])),shape=(len(V),)*2).tocsr(); g=np.maximum(np.asarray(A.sum(1)).ravel(),1)
_,gr=np.unique(np.round(V,5),axis=0,return_inverse=True); gr=gr.ravel()
luar=(D.grad(V)*n).sum(1)>0; w=V[:,1]<-.13
for _ in range(24):
    s=np.where(w,np.clip(np.where(luar,.0085,.0022)-D.at(V),0,.003),0); 
    for _ in range(3): s=np.maximum(s,(A@s)/g*.95*w)
    q=np.zeros(gr.max()+1); np.maximum.at(q,gr,s); s=q[gr]; V+=D.grad(V)*s[:,None]
G=V-V0; 
for _ in range(10): G=np.where(w[:,None],.5*G+.5*(A@G)/g[:,None],G)
G*=np.minimum(1,.0125/np.maximum(np.linalg.norm(G,axis=1),1e-9))[:,None]; V=V0+G; q_=(V0[:,1]<-.205)&(np.abs(V0[:,0])<.165)
for _ in range(14):
    s=np.where(q_,np.clip(np.where(luar,.0110,.0045)-D.at(V),0,.002),0); s=np.maximum(s,(A@s)/g*.9*w); q=np.zeros(gr.max()+1); np.maximum.at(q,gr,s); V+=D.grad(V)*q[gr][:,None]
G=V-V0; G=.4*G+.6*(A@G)/g[:,None]; V=V0+G; print('tudung didorong mm',np.linalg.norm(G,axis=1).max()*1000,'sisa',(-D.at(V[w])).max()*1000); np.savez('/home/claude/zirah/bengkel/templar/t1300/tudung.npz',v=V,n=nor(V,F),f=F)
