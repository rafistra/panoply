import sys; sys.path.insert(0,'/home/claude/zirah/bengkel/templar'); from common import *
def cek(f,med,kunci):
    d=np.load(f); Dz=np.load(med); D=Dz[kunci]; X,F,U=d['X'],d['F'],d['U']; E,*_=rusuk(F)
    q=N.map_coordinates(D,((X-Dz['lo'])/float(Dz['h'])).T,order=1,mode='nearest'); m=q<-.002; print(f,'titik tembus',m.sum()); 
    if m.any(): c=X[m]; H,e=np.histogramdd(c,bins=[np.arange(-.45,.5,.1),np.arange(-1.7,.1,.1),np.arange(-.4,.4,.2)]); [print('   dekat',[round(e[k][i[k]]+(e[k][1]-e[k][0])/2,2) for k in range(3)],int(H[tuple(i)])) for i in np.argwhere(H>4)[:12]]
    l=np.linalg.norm(X[E[:,0]]-X[E[:,1]],axis=1)/np.maximum(np.linalg.norm(U[E[:,0]]-U[E[:,1]],axis=1),1e-6); sm=(d['s'][E[:,0]]==d['s'][E[:,1]]) if 's' in d else np.ones(len(E),bool); m=(l>1.3)&sm&(U[E].mean(1)[:,1]<.5); c=X[E[m]].mean(1); print('  regang>1.3',m.sum(),'y',np.percentile(c[:,1],[5,50,95]).round(2) if m.any() else '','x',np.percentile(np.abs(c[:,0]),[5,50,95]).round(2) if m.any() else '')
if __name__=='__main__': cek('t1300/jubah.npz',T0_+'D13.npz','b'); cek('t1300/jubah2.npz',T0_+'D13.npz','b')
