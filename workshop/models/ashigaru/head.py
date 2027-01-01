# topi jingasa kerucut: lak hitam, dalamnya merah, tanda cincin emas, bantalan kepala, kain belakang, tali dagu -> helm.npy
from toolkit import *
V=np.asarray(MANEKIN['manekin'][0]); R_,Ht=.178,.132; prof=lambda r:Ht*(1-np.clip(r/R_,0,1)**1.30)-.006*np.exp(-(r/.022)**2); C=np.array([0,0,-.012]); h=V[V[:,1]>.02]; rh=np.hypot(h[:,0],h[:,2]-C[2]); yr=float((h[:,1]-prof(rh)).max()+.0095); yr=max(yr,.042); print('tepi topi y',round(yr,3))
H=Helm(ax=.105,azf=.12,azb=.12,yb=yr+prof(.099)-.010); k=H.K; a=np.linspace(0,2*np.pi,73); v=np.linspace(0,1,18); up=lambda Q:(Q-C-[0,yr-.10,0])
S=lambda a,v:np.stack(np.broadcast_arrays(R_*np.asarray(v,float)*np.sin(a),yr+prof(R_*np.asarray(v,float)),C[2]+R_*np.asarray(v,float)*np.cos(a)),-1); L=list(lembar(S,a,v,0.,.0024,up)); k.isi('kabuto_batok__lak',[m for i,m in enumerate(L) if i!=1]); k.isi('kabuto_batok__lak_dalam',[L[1]]); q,_=tata(S,a[:-1],1.,.0012,up); k.pipa('kabuto_batok__lak',q,.0034,True,ns=7)
def cincin_(r0,r1,v0): p=lambda u,w:S((r0+(r1-r0)*np.asarray(w,float))*np.sin(u)/(R_*v0),v0+(r0+(r1-r0)*np.asarray(w,float))*-np.cos(u)/R_*1.15); m=list(lembar(p,np.linspace(0,2*np.pi,41),np.linspace(0,1,4),.0026,.0006,up)); k.isi('kabuto_batok__emas_kusam',m[:1])
cincin_(.021,.029,.60)
# bantalan kain yang benar-benar menyentuh kepala
yk=yr+.018; b=V[np.abs(V[:,1]-yk)<.010]; tt=np.arctan2(b[:,0],b[:,2]-C[2]); rr=np.hypot(b[:,0],b[:,2]-C[2]); g=np.linspace(-np.pi,np.pi,49)[:-1]; r0=np.array([rr[np.abs((tt-x+np.pi)%(2*np.pi)-np.pi)<.22].max() for x in g]); r0=g1(r0,1.5,mode='wrap'); k.pipa('kabuto_dalam__kain_putih',np.stack([(r0+.0090)*np.sin(g),0*g+yk,C[2]+(r0+.0090)*np.cos(g)],1),.0100,True,ns=10)
for x in np.linspace(0,2*np.pi,7)[:-1]: i=int(round(((x+np.pi)%(2*np.pi))/(2*np.pi)*48))%48; p0=np.array([(r0[i]+.014)*np.sin(x),yk+.006,C[2]+(r0[i]+.014)*np.cos(x)]); p1=S(x,.80)-[0,.002,0]; k.pipa('kabuto_dalam__kain_putih',np.array([p0,(p0+p1)/2+[0,.004,0],p1]),.0034,ns=6)
# kain putih dari tepi dalam ke tengkuk
B=muat('badan.npy'); K0=muat('kain.npy'); hl=cKDTree(titik(saring(B,'do__','bekal')|saring(K0,'shitagi','bahukain')|{'m':MANEKIN['manekin']},.005))
us=np.linspace(-1,1,61); vs=np.linspace(0,1,22); A_,V_=np.meshgrid(us,vs,indexing='ij'); t=np.pi+A_*W(98); y=yr+prof(.150)-.0035-V_*(.235-.055*np.abs(A_)**1.5); r=.150+.010*V_+(.0028+.0075*V_)*np.sin(A_*26+.8*np.sin(V_*3))
G=np.stack([r*np.sin(t),y,C[2]+r*np.cos(t)],-1); c0=np.array([0,-.06,-.01])
for _ in range(40):
    d,i=hl.query(G); o=u_((G-c0)*[1,.0,1]); g_=np.maximum(0,.0055-d); g_=N.gaussian_filter(g_,1.2)*1.3; G=G+o*g_[...,None]
    if d.min()>.0042: break
print('kain belakang: jarak mm',round(hl.query(G)[0].min()*1000,1)); m=kisi(G); s=np.sign((m[1]*(m[0]-c0)*[1,0,1]).sum()); n=m[1]*s; f=m[2] if s>0 else m[2][:,::-1]; k.tambah('kabuto_shikoro__kain_putih',(m[0]+n*.0006,n,f)); k.tambah('kabuto_shikoro__kain_putih',(m[0]-n*.0006,-n,f[:,::-1])); k.pipa('kabuto_shikoro__kain_putih',np.concatenate([G[0,::-1][::-1],G[1:,-1],G[-1,::-1][1:]]),.0014,ns=5)
H.dagu(titik({'m':MANEKIN['manekin']},.003),'kain_putih',.0036)
D=H.hasil(); simpan('helm.npy',D); jumlah(D)
