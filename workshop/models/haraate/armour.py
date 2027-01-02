# kosode, celana pendek, pembebat betis, sandal setengah telapak, hara-ate bertali merah jarang, tali silang di punggung -> kain.npy, badan.npy
from toolkit import *
KN,_=kain_dasar(); baju_lengan(KN); rata_bawah(KN); m0=KN['hakama__kain_hakama']; K=Kaku()
# celana pendek: kaki celana dipotong di atas lutut, ujungnya melebar
v=np.asarray(m0[0]).copy(); f=np.asarray(m0[2]); YC=-1.105; n=np.asarray(m0[1]); u=ss((-.72-v[:,1])/.35); ka=titik({'m':MANEKIN['manekin']},.006); kn=u_(n*[1,0,1]); v=v+kn*(u*.016)[:,None]; KN['hakama__kain_hakama']=potong((v,n,f),v[f][:,:,1].min(1)>YC-.014); _h=KN['hakama__kain_hakama']; hv=np.asarray(_h[0])
for sg in(1,-1):
    q=hv[(hv[:,0]*sg>0)&(hv[:,1]<YC+.030)]; c=(q.max(0)+q.min(0))/2; t=np.arctan2(q[:,0]-c[0],q[:,2]-c[2]); R=np.hypot(q[:,0]-c[0],q[:,2]-c[2]); a=np.linspace(0,2*np.pi,49)[:-1]; r=g1(np.array([R[np.abs((t-b+np.pi)%(2*np.pi)-np.pi)<.22].max() for b in a]),1.5,mode='wrap')+.0015
    S=lambda b,w:np.stack([c[0]+np.interp(np.asarray(b)%(2*np.pi),np.r_[a,2*np.pi],np.r_[r,r[0]])*np.sin(b),YC+.022-.040*np.asarray(w,float)+0*np.asarray(b),c[2]+np.interp(np.asarray(b)%(2*np.pi),np.r_[a,2*np.pi],np.r_[r,r[0]])*np.cos(b)],-1); K.lembar('hakama__kain_hakama',S,np.linspace(0,2*np.pi,49),np.linspace(0,1,4),0.,.0020,lambda Q:(Q-c)*[1,0,1])
KN|={n_:sambung([KN[n_],m[:3]]) if n_ in KN else m[:3] for n_,m in K.hasil().items()}; K=Kaku()
# pembebat betis tetap, kaus kaki dibuang; sandal setengah telapak dengan tali jepit
_ky=sambung([m for n_,m in KN.items() if n_.startswith('kyahan')]); _ky=geser(_ky,.0032*ss((-1.30-np.asarray(_ky[0])[:,1])/.1)+.0012); KN={n_:m for n_,m in KN.items() if not n_.startswith(('tabi','kyahan'))}; KN['kyahan__kain_kyahan']=potong(_ky,np.asarray(_ky[0])[_ky[2]][:,:,1].min(1)>-1.524)
_s=titik({'m':MANEKIN['manekin']},.0025); _a=np.linspace(0,2*np.pi,57); _y=np.linspace(-1.235,-1.522,30); Kk=Kaku()      # kain dasarnya berlubang di tempat kaus kaki; pembebat dibuat ulang sebagai tabung utuh
for sg in(1,-1):
    R=np.zeros((30,56)); C=[]
    for i,y in enumerate(_y):
        q=_s[(_s[:,0]*sg>0)&(np.abs(_s[:,1]-y)<.006)]; o=(q.max(0)+q.min(0))/2; C.append(o[[0,2]]); t_=np.arctan2(q[:,0]-o[0],q[:,2]-o[2]); h=np.hypot(q[:,0]-o[0],q[:,2]-o[2]); R[i]=[h[np.abs((t_-b+np.pi)%(2*np.pi)-np.pi)<.11].max(initial=.03) for b in _a[:-1]]
    R=N.gaussian_filter(np.maximum(R,N.gaussian_filter(R,(1.2,1.2),mode=('nearest','wrap'))),(.8,.8),mode=('nearest','wrap'))+.0034; C=N.gaussian_filter1d(np.array(C),1.5,axis=0,mode='nearest'); G=np.stack([C[:,None,0]+R*np.sin(_a[:-1]),np.broadcast_to(_y[:,None],R.shape),C[:,None,1]+R*np.cos(_a[:-1])],-1); G=np.concatenate([G,G[:,:2]],1); _b=np.r_[_a,_a[-1]+_a[1]]; S=(lambda F:lambda a,v:np.stack([f_(a,v) for f_ in F],-1))([tabel(_b,np.linspace(0,1,30),G[...,c_].T) for c_ in range(3)]); Kk.lembar('kyahan__kain_kyahan',S,_b,np.linspace(0,1,30),0.,.0018,lambda Q,o=C.mean(0):(Q-[o[0],0,o[1]])*[1,0,1])
KN['kyahan__kain_kyahan']=sambung([m[:3] for m in Kk.hasil().values()])
for y,nm,r in((-1.262,'kyahan__tali_hitam',.0026),(-1.490,'kyahan__tali_hitam',.0026),(-1.518,'kyahan__kain_kyahan',.0042),(-1.239,'kyahan__kain_kyahan',.0042)): cincin_kaki(K,nm,rapatkan(rapatkan(KN['kyahan__kain_kyahan'])),y,r,-.0012,w=.005)
V=np.asarray(MANEKIN['manekin'][0]); kk=cKDTree(titik({'m':MANEKIN['manekin']},.0025)); Tk=Tempel(tuple(np.asarray(x) for x in MANEKIN['manekin'][:3]))
for sg in(1,-1):
    F=V[(V[:,0]*sg>0)&(V[:,1]<-1.600)]; z1=F[:,2].max(); z0=F[:,2].min(); zg=np.linspace(z0+(z1-z0)*.30,z1+.004,16); L=[];Rr=[]
    for z in zg: p=F[np.abs(F[:,2]-min(z,z1-.006))<.010]; L.append(p[:,0].min()); Rr.append(p[:,0].max())
    L,Rr=g1(np.array(L),1.2)-.006,g1(np.array(Rr),1.2)+.006; md=(L+Rr)/2; hw=(Rr-L)/2*np.sqrt(np.clip(1-np.clip((np.abs(np.linspace(-1,1,16))-.72)/.30,0,1)**2,.08,1)); S=lambda a,w:np.stack([np.interp(w,np.linspace(0,1,16),md)+np.asarray(a,float)*np.interp(w,np.linspace(0,1,16),hw),-1.6385+0*np.asarray(a,float)+0*np.asarray(w,float),zg[0]+(zg[-1]-zg[0])*np.asarray(w,float)],-1); up=lambda Q:np.array([0,1.,0])+0*Q; us=np.linspace(-1,1,9); vs=np.linspace(0,1,22); K.lembar('waraji__jerami',S,us,vs,-.0055,.0075,up); A_,V_=tepian(S,us,vs); q,_=tata(S,A_,V_,-.0005,up); utas(K,'waraji__jerami',q,.0046,.016,3,5,True)
    jp=S(np.array(-.28*sg),np.array(.86)); J=jp+[0,.030,0]; J=Tk(J,.0035)
    for s_ in(1,-1):
        e=S(np.array(.93*s_),np.array(.10)); w=np.linspace(0,1,15)[:,None]; p=J*(1-w)+(e+[0,.006,0])*w+np.sin(w*np.pi)*[0,.050,0]
        for _i in range(10): p[1:-1]=Tk(p[1:-1],.0034); p[1:-1]=(p[1:-1]*2+p[:-2]+p[2:])/4
        K.pipa('waraji__jerami',p,.0036,ns=6)
    K.pipa('waraji__jerami',np.array([J+[0,.001,0],(J+jp)/2,jp]),.0032,ns=6)
KN|={n_:sambung([KN[n_],m[:3]]) if n_ in KN else m[:3] for n_,m in K.hasil().items()}; simpan('kain.npy',KN)
# ---------------- hara-ate
Q=titik(saring(KN,'shitagi','hakama')); T=Badan(Q,.0042); K=Kaku(); TL='tali_jarang'; pp=lambda nm,S,n,r,kol,nu=25,**o:papan(K,nm,S,n,r,tali=TL,kolom=kol,nu=nu,tumpuk=.0042,rt=.0032,jarak=.0052,**o)
MU=T.lebar(True,-.292,-.352,([.29,.35],[.100,.122])); S2=lambda a,v:MU(a,(np.asarray(v,float)-1)+1)+np.array([0,1.,0])*(.022*ss((np.abs(a)-.66)/.16)*(1-np.asarray(v,float)))[...,None]; us=np.linspace(-1,1,35); vs=np.linspace(0,1,7); K.lembar('do__lak',S2,us,vs,.0026,.0030,rd); A_,V_=tepian(S2,us,vs); q,_=tata(S2,A_,V_,.0045,rd); K.pipa('do__tepi_lak',q,.0028,True,ns=7)
S1=T.lebar(True,-.345,-.402,([.345,.402],[.122,.135])); pp('do',S1,1,rd,np.linspace(-.78,.78,5))
SP=T.keliling(W(-112),W(112),-.396,-.566); pp('do',SP,3,rd,np.linspace(-.90,.90,10),57)
for sg in(1,-1):      # pelat sisi kecil, satu tonjolan di tepi depan
    SW=lambda a,v,sg=sg:T(W(sg*(90+20*np.asarray(a,float))),-.352-.016*np.exp(-((np.asarray(a,float)+.55)/.3)**2)*-1*(1-np.asarray(v,float))-.050*np.asarray(v,float),.0058); us=np.linspace(-1,1,17); vs=np.linspace(0,1,5); K.lembar('do__lak',SW,us,vs,0.,.0026,rd); A_,V_=tepian(SW,us,vs); q,_=tata(SW,A_,V_,.0013,rd); K.pipa('do__tepi_lak',q,.0024,True,ns=6)
hl=titik(saring(KN,'hakama'),.006); kw=dict(tali=TL,kolom_tali=(-.7,0,.7),rt=.0034,yt=-.562)
rok(K,'do',T,[0],-.592,-.712,.084,.090,hl,lambda S,r,j:pp('do',S,2,r,(-.62,0,.62),17,hishi=('tali_jarang',2)),**kw); rok(K,'do',T,[62,-62],-.592,-.655,.074,.080,hl,lambda S,r,j:pp('do',S,1,r,(-.55,.55),15,hishi=('tali_jarang',2)),**kw)
# tali bahu kulit: dari dada, lewat bahu, bersilang di punggung, dikait ke pelat sisi yang berlawanan
TT=Tempel(KN['shitagi__kain_baju'],KN['lengandalam__kain_baju'])
for sg in(1,-1):
    J=np.array([[.086,-.292,.110],[.088,-.245,.085],[.085,-.190,.030],[.080,-.168,-.035],[.066,-.190,-.090],[.030,-.260,-.130],[-.030,-.330,-.145],[-.095,-.385,-.120],[-.140,-.395,-.075]])*[sg,1,1]; c,nn,_=pita_badan(K,'do__kulit_tali',TT,J,.0125,lambda s,sg=sg:.0045+.0062*np.exp(-((s-.70)/.10)**2)*(sg>0)+.0060*ss((s-.90)/.08)+.0050*ss((.08-s)/.06),.0026,n=70)
    a=T.titik(.088*sg,-.318,.0120); b=c[3]+nn[3]*.006
    for x in(-.006,.006): K.pipa('do__tali_belang',np.array([a+[x,0,0],(a+b)/2+[x,0,.006],b+[x,0,0]]),.0034,ns=6)
    K.pipa('do__tali_belang',np.array([b-[.014,0,0],b,b+[.014,0,0]])+nn[3]*.004,[.0034,.0052,.0034],ns=7); e=c[-3]+nn[-3]*.005; K.pipa('do__besi_gelap',np.array([e-[0,.011,0],e,e+[0,.011,0]]),[.0030,.0052,.0030],ns=7)
# tali bawah: dari kedua ujung pelat, diikat di belakang pinggang
for y in(-.545,): a=np.linspace(W(108),W(252),41); K.pipa('do__tali_belang',T(a,y,.0060),.0038,ns=7); simpul(K,'do__tali_belang',T(np.pi,y,.0100),[0,0,-1.],[0,1,0],.032,.0032,1.5,6); [K.bola('do__tali_belang',T(W(x),y,.0065),.0062,(1,1,1),1) for x in(108,252)]
sabuk_kain(K,'obi__kain_sabuk',T,-.500,-.532,.0112,0,.110,.0085)
D=K.hasil(); simpan('badan.npy',D); jumlah(D)
