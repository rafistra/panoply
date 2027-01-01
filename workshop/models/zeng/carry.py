# ji tiga bilah 3,43 m (ji.npy, ujung bawah di titik nol, bilah menghadap +z), pedang perunggu di pinggang kiri (bawaan.npy), perisai lak (perisai.npy, muka menghadap +z, pusat di titik nol)
from toolkit import *
K=Kaku(); pi=np.pi; L=3.22; y=np.r_[0,.004,np.linspace(.03,L,40)]; r=lambda y:.0138-.0016*y/L; balok(K,'ji__lak_hitam',y,np.r_[.006,r(0),r(y[2:])],np.r_[.008,r(0)*1.22,r(y[2:])*1.22],2.1,nn=14)
for y0 in(.10,.62,1.06,1.46,1.90,2.30,2.66): balok(K,'ji__pita_merah',y0+np.array([-.016,-.015,.015,.016]),r(y0)+np.array([0,.0012,.0012,0]),(r(y0)*1.22)+np.array([0,.0012,.0012,0]),2.1,nn=14)
def lempeng(nm,G,tb):      # bilah pipih pada bidang yz: garis luar G (z,y), tipis di tepi
    import cv2; from scipy.spatial import Delaunay; G=np.asarray(G,float); G=G[np.r_[True,np.linalg.norm(np.diff(G,axis=0),axis=1)>1e-6]]; G=G[:-1] if np.linalg.norm(G[0]-G[-1])<1e-6 else G; gg=np.vstack([G,G[:1]]); l=np.r_[0,np.cumsum(np.linalg.norm(np.diff(gg,axis=0),axis=1))]; pt=np.concatenate([np.linspace(gg[i],gg[i+1],max(1,int(np.ceil((l[i+1]-l[i])/.006)))+1)[:-1] for i in range(len(G))]); C_=(pt*1000).astype(np.float32).reshape(-1,1,2); jr=lambda q:np.array([cv2.pointPolygonTest(C_,(float(a*1000),float(b*1000)),True) for a,b in q])/1000
    q=np.stack(np.meshgrid(np.arange(G[:,0].min(),G[:,0].max(),.0055),np.arange(G[:,1].min(),G[:,1].max(),.0055),indexing='ij'),-1).reshape(-1,2); q=q[jr(q)>.0035]; V=np.vstack([pt,q]); T_=Delaunay(V).simplices; T_=T_[jr(V[T_].mean(1))>1e-5]; e=np.r_[np.zeros(len(pt)),jr(q)]; t=.0004+(tb-.0004)*np.clip(e/.010,0,1)**.8
    for sg in(1,-1):
        v=np.stack([sg*t,V[:,1],V[:,0]],1); f=T_.copy(); n=np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]]); b=n[:,0]*sg<0; f[b]=f[b][:,::-1]; n=np.zeros_like(v); nn=np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]])
        for j in range(3): np.add.at(n,f[:,j],nn)
        K.tambah(nm,(v,u_(n),f))
def kurva(P_,n=8): P_=np.asarray(P_,float); return Cs(np.arange(len(P_)),P_)(np.linspace(0,len(P_)-1,(len(P_)-1)*n+1))
def ge(y0,pj,sirip):      # bilah ge: yuan melengkung ke depan, hu turun di sepanjang gagang, nei ke belakang bila sirip
    atas=kurva([[.012,y0+.016],[.06,y0+.020],[pj*.62,y0+.016],[pj,y0-.016]]); bawah=kurva([[pj,y0-.016],[pj*.66,y0-.012],[.060,y0-.014],[.034,y0-.034],[.028,y0-.075],[.026,y0-.112]]); blk=[[.012,y0-.112]]
    G=np.vstack([atas,bawah[1:],blk]); lempeng('ji__perunggu',G,.0032)
    if sirip: lempeng('ji__perunggu',np.vstack([kurva([[-.012,y0+.014],[-.05,y0+.015],[-.085,y0+.006]]),kurva([[-.080,y0-.016],[-.045,y0-.014],[-.012,y0-.013]])]),.0028)
    for dy in(-.100,-.060,-.018,.010):      # ikatan
        for s_ in(-.004,0,.004): w=np.linspace(0,2*pi,15)[:-1]; K.pipa('ji__pita_merah',np.stack([np.cos(w)*(r(y0)+.0014),y0+dy+s_+0*w,np.sin(w)*(r(y0)*1.22+.0014)+.006*(np.sin(w)>0)*np.sin(w)**2],1),.0022,True,ns=5)
ge(3.125,.244,True); ge(2.945,.205,False); ge(2.790,.165,False)
balok(K,'ji__perunggu',np.array([L-.055,L-.053,L-.010,L+.020]),np.array([.0130,.0150,.0140,.0085]),np.array([.0150,.0172,.0150,.0085]),2.,nn=14); z=np.linspace(0,1,12); wd=.0165*np.sin(pi*np.clip(.18+.82*z,0,1))**.7; lempeng('ji__perunggu',np.vstack([np.stack([wd,L+.015+.195*z],1),np.stack([-wd,L+.015+.195*z],1)[::-1][1:]]),.0052)
o={n:m[:3] for n,m in K.hasil().items()}; simpan('ji.npy',o); jumlah(o); print('ji m',round(max(m[0][:,1].max() for m in o.values()),3))
# ---------------- perisai: 92,5 x 55 cm, bahu bersusun khas Chu ----------------
K=Kaku(); HT_,LB=.925,.55; q=np.array([[0,.4625],[.060,.4625],[.085,.445],[.100,.415],[.125,.402],[.160,.398],[.180,.375],[.190,.330],[.215,.300],[.255,.285],[.272,.255],[.262,.16],[.258,.05],[.262,-.06],[.272,-.18],[.275,-.34],[.275,-.4625],[0,-.4625]]); ht=np.linspace(-.4625,.4625,75); hw=np.interp(ht,q[:0:-1,1],q[:0:-1,0]); hw=N.gaussian_filter1d(hw,.8,mode='nearest')
def SP_(a,b): a,b=np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float)); w=np.interp(b,ht,hw); x=a*w; return np.stack([x,b,.030*(1-(x/.275)**2)-.012*(b/.4625)**2],-1)
NP_=arah_luar(SP_,lambda Q:0*Q+[0,0,1.],.01,.002); relief_(K,'perisai__papan_lak',SP_,NP_,np.linspace(-1,1,33),ht[::-1],0.,.0040)
m=K.hasil()['perisai__papan_lak']; uv=np.stack([m[0][:,0]/.56+.5,.5-m[0][:,1]/.94],1); K=Kaku(); K.tambah('perisai__papan_lak',(m[0],m[1],m[2],uv))
t=np.r_[ht,ht[::-1][1:-1]]; g=np.concatenate([SP_(1.,ht),SP_(np.linspace(1,-1,15)[1:-1],ht[-1]),SP_(-1.,ht[::-1]),SP_(np.linspace(-1,1,21)[1:-1],ht[0])])+[0,0,.0020]; K.pipa('perisai__lak_tepi',N.gaussian_filter1d(g,.6,axis=0,mode='wrap'),.0060,True,ns=7)
y=np.linspace(-.46,.46,41); w_=.0100*np.ones(41); G=np.stack([0*y,y,.030-.012*(y/.4625)**2-.008],1); K.pipa('perisai__kayu',G,.0095,ns=8)      # bilah tegak di belakang dengan pegangan
y=np.linspace(-.085,.085,15); K.pipa('perisai__kayu',np.stack([0*y,y,.022-.052*np.sqrt(np.clip(1-(y/.088)**4,0,1))],1),.0105,ns=10)
o={n:m[:4] if 'papan' in n else m[:3] for n,m in K.hasil().items()}; simpan('perisai.npy',o); jumlah(o)
# ---------------- pedang perunggu di pinggang kiri, di dalam sarung ----------------
K=Kaku(); T_=lambda nm,y,w,t,p=2.4,nn=16:balok(K,nm,np.asarray(y,float),np.asarray(w,float),np.asarray(t,float),p,nn=nn)
T_('pedang__lak_hitam',[-.50,-.498,-.47,-.02,-.004,0],[.0150,.0180,.0195,.0235,.0240,.0230],[.0060,.0080,.0090,.0105,.0108,.0100],3.)
T_('pedang__perunggu',[-.004,0,.012,.020],[.0250,.0270,.0240,.0140],[.0110,.0120,.0110,.0090],2.6); T_('pedang__pita_merah',[.014,.018,.05,.085,.100],[.0110,.0125,.0120,.0115,.0105],[.0090,.0105,.0102,.0098,.0090],2.)
T_('pedang__perunggu',[.096,.100,.106,.112,.1135],[.0120,.0180,.0210,.0205,.018],[.0110,.0170,.0205,.0200,.0175],2.); 
for yy in(.040,.066): T_('pedang__perunggu',[yy-.005,yy-.003,yy+.003,yy+.005],[.0125,.0152,.0152,.0125],[.0105,.0132,.0132,.0105],2.)
T_('pedang__giok',[-.150,-.146,-.100,-.096],[.0085,.0100,.0100,.0085],[.0165,.0180,.0180,.0165],3.)
o={n:m[:3] for n,m in K.hasil().items()}
MM=muat('rok.npy'); Mz=muat('zirah.npy'); z=cKDTree(np.concatenate([titik_permukaan(m[0],m[2],.005) for m in list(MM.values())+list(Mz.values())])); best=None
ar=u_(np.array([.22,-.93,-.30])); up=-ar; d0=u_(np.array([1.,.10,.35])); x_=u_(np.cross(up,d0)); z_=np.cross(x_,up); Rm=np.stack([x_,up,z_],1); pv=np.concatenate([m[0] for m in o.values()])
for g in np.arange(.14,.34,.003):
    c=np.array([g,-.560,.060]); dm=z.query(pv@Rm.T+c)[0].min()
    if g>.17 and dm>.0045 and all((pv@Rm.T+c)[:,0]>.05): best=(g,dm); break
print('pedang',best); c=np.array([best[0],-.560,.060]); o={n:(m[0]@Rm.T+c,m[1]@Rm.T,m[2]) for n,m in o.items()}
# sabuk sutra di pinggang dan dua tali ke gantungan sarung
K=Kaku(); R_=np.load(SINI+'luar_zirah.npz'); yb=-.556; a=np.linspace(0,2*pi,73); d=np.stack([np.sin(a),0*a,np.cos(a)],1); allv=np.concatenate([titik_permukaan(m[0],m[2],.004) for n,m in list(MM.items())+list(Mz.items())]); k=np.abs(allv[:,1]-yb)<.016; an=np.arctan2(allv[k,0],allv[k,2]+.015); rr=np.hypot(allv[k,0],allv[k,2]+.015); rb=np.array([rr[np.abs(np.angle(np.exp(1j*(an-t))))<.10].max() for t in a]); rb=N.gaussian_filter1d(N.maximum_filter1d(rb,3,mode='wrap'),1.2,mode='wrap')+.0022
fs=lambda t,v:(lambda t,v:np.stack([np.interp(np.mod(t,2*pi),a,rb)*np.sin(t),yb+v,-.015+np.interp(np.mod(t,2*pi),a,rb)*np.cos(t)],-1))(*np.broadcast_arrays(np.asarray(t,float),np.asarray(v,float))); ns=lambda t,v:(lambda t:np.stack([np.sin(t),0*t,np.cos(t)],-1))(np.broadcast_arrays(np.asarray(t,float),np.asarray(v,float))[0]); relief_(K,'sabuk__tali_sutra',fs,ns,a,np.linspace(-.016,.016,5),.0,.0026)
for dy in(-.110,-.135):
    w=Rm@np.array([0,dy,-.018])+c; t=np.arctan2(w[0],w[2]+.015)+(.16 if dy>-.12 else -.10); s0=fs(t,-.006)+ns(t,0.)*.004; K.pipa('sabuk__tali_sutra',Cs(np.arange(3),np.stack([s0,(s0+w)/2+ns(t,0.)*.006,w]))(np.linspace(0,2,9)),.0028,ns=6)
o|={n:m[:3] for n,m in K.hasil().items()}; simpan('bawaan.npy',o); jumlah(o)
