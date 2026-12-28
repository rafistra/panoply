_t=open('sam_ekspor.py').read().replace('sam_kain.npy','mam_kain.npy').replace('sam_zirah.npy','mam_zirah.npy')
_h=_t[:_t.index("out={n:lapis_[n]")].replace("at=lambda p:np.full(np.asarray(p).reshape(-1,3).shape[0],.2)","""MH=np.load('mam_medan.npz'); hz=MH['hit'].copy(); _x=MH['lo'][0]+np.arange(hz.shape[0])*float(MH['h']); _y=MH['lo'][1]+np.arange(hz.shape[1])*float(MH['h']); hz[np.abs(_x)>.180]=np.where((_y>-.66)[None,:,None],.2,hz[np.abs(_x)>.180]); hz=N.gaussian_filter(hz,1.)-.012
at=lambda p:N.map_coordinates(hz,((np.asarray(p)-MH['lo'])/float(MH['h'])).reshape(-1,3).T,order=1,mode='constant',cval=.2)""")
_h=_h.replace('exec(ps_[i:j])','exec(ps_[i:j].replace("abs(mw@u(mata))<.9","mw@u(mata)<.985"))'); exec(_h); import senjata as Sj
out={n:lapis_[n] for n in('manekin','tangan','braies')}
K_['kabuto_tirai__rantai']=np.load('mam_tirai.npy',allow_pickle=True)[0]
for n,m in K_.items(): out[n]=m; lapis_[n]=m
for n,m in Zr_.items(): out[n]=m; lapis_[n]=m[:3]
def ambil(m,k):   # potong segitiga terpilih menjadi jala sendiri
    f=m[2][k]; u_i,f2=np.unique(f,return_inverse=True); return (m[0][u_i],m[1][u_i],f2.reshape(-1,3))+tuple(None if q is None else q[u_i] for q in m[3:])
_c=out['qamis__linen'][0][out['qamis__linen'][2]].mean(1); _k=(np.abs(_c[:,0])>.10)&(np.abs(_c[:,0])<.26)&(_c[:,1]<-.27)&(_c[:,1]>-.56); _q=out['qamis__linen']
for _n,_kk in(('qamis__linen',~_k),('qamisketiak__linen',_k)): out[_n]=ambil(_q,_kk); lapis_[_n]=out[_n][:3]; K_[_n]=out[_n]
for n in K_:
    if n.startswith(('qamis','zirh','qaba')): bobot[n]=bobotkan(n,'lengan')
_n='qaba__tiraz'; _m=out[_n]; _c=_m[0][_m[2]].mean(1); _S0,_E0=np.array([.186,-.275,-.033]),np.array([.252,-.518,-.035]); _L=np.linalg.norm(_E0-_S0); _su=(np.stack([np.abs(_c[:,0]),_c[:,1],_c[:,2]],1)-_S0)@((_E0-_S0)/_L)/_L; _k=~((_su>.50)&(_su<.74)&(np.abs(_c[:,0])>.14)&(_c[:,1]>-.60)); print('tiraz dibuang',int((~_k).sum())); out[_n]=ambil(_m,_k); lapis_[_n]=out[_n][:3]; K_[_n]=out[_n]; bobot[_n]=bobotkan(_n,'lengan')
_m=out['qaba__lapis']; _V,_N,_F,_W=_m[0],_m[1],_m[2],bobot['qaba__lapis']
def _belah(V,N_,F,W_,f,c):   # belah segitiga tepat pada f=c
    a=f[F]>c; n=a.sum(1); keep=F[(n==0)|(n==3)]; X=F[(n==1)|(n==2)]; V,N_,W_,f=map(list,(V,N_,W_,f)); T=[]; ch={}
    def mid(i,j):
        k=(min(i,j),max(i,j))
        if k not in ch: t=(c-f[i])/(f[j]-f[i]); ch[k]=len(V); V.append(V[i]+t*(V[j]-V[i])); N_.append(N_[i]+t*(N_[j]-N_[i])); W_.append(W_[i]+t*(W_[j]-W_[i])); f.append(c)
        return ch[k]
    for t in X:
        b=[f[q]>c for q in t]; o=b.index(True) if sum(b)==1 else b.index(False); p,q,r_=t[o],t[(o+1)%3],t[(o+2)%3]; u1,u2=mid(p,q),mid(p,r_); T+=[[p,u1,u2],[u1,q,r_],[u1,r_,u2]]
    return np.array(V),np.array(N_),np.concatenate([keep,np.array(T,int).reshape(-1,3)]),np.array(W_),np.array(f)
_sx=lambda V:(np.stack([np.abs(V[:,0]),V[:,1],V[:,2]],1)-_S0)@((_E0-_S0)/_L)/_L
_f=_sx(_V); 
for _c0 in(.50,.635): _V,_N,_F,_W,_f=_belah(_V,_N,_F,_W,_f,_c0)
_c=_V[_F].mean(1); _q=np.stack([np.abs(_c[:,0]),_c[:,1],_c[:,2]],1); _s=_sx(_c); _rd=np.linalg.norm(_q-(_S0+(_E0-_S0)*_s[:,None]),axis=1); _wa=1-_W[_F].mean(1)[:,0]; _k=(_s>.50)&(_s<.635)&(_rd<.10)&(_wa>.60); print('pita lengan',int(_k.sum()))
for _n,_kk in(('qaba__lapis',~_k),('tirazlengan__tiraz',_k)): _a=ambil((_V,_N/np.linalg.norm(_N,axis=1)[:,None],_F,_W),_kk); out[_n]=_a[:3]; lapis_[_n]=_a[:3]; K_[_n]=_a[:3]; bobot[_n]=_a[3]
for sd in('ki','ka'):
    for n in Zr_:
        if n.startswith('bahu_'+sd): B=np.zeros((len(Zr_[n][0]),nb)); x=np.abs(Zr_[n][0][:,0]); w=np.clip((x-.125)/.05,0,1) if n.endswith('kulit') else np.ones(len(x)); B[:,ix['lengan_'+sd]]=w; B[:,0]=1-w; bobot[n]=B
exec(open('genggaman.py').read()); GP_=rancang(.0140,'pedang'); GT_=rancang(.0085,'tali'); gk,gi=GP_['ka'],GT_['ki']; setg(GP_)
Q=json.load(open('mam_sarung.json')); RS=np.array(Q['R']); TS=np.array(Q['T']); dr=RS[:,1]; hilt=lambda s_:TS-dr*s_
def samp(L): return {'lengan_ki':sumbu([0,0,1],L),'siku_ki':sumbu([0,0,1],-4)}
brg=np.concatenate([Zr_[n][0]@RS.T+TS for n in Zr_ if n.startswith(('pedang','sarung'))]+[Zr_[n][0] for n in Zr_ if n.startswith(('busur','wadah'))]); kb=cKDTree(brg)
for LK in range(14,36,2):
    a_=np.concatenate([kulitkan(n,samp(LK))[0][(bobot[n][:,0]<.5)&(lapis_[n][0][:,0]>0)] for n in('tangan','zirh__rantai','qaba__lapis')]); jrk=kb.query(a_)[0].min(); 
    if jrk>.012: break
print('renggang lengan kiri',LK,'jarak mm',round(jrk*1000)); samping=samp(LK)
KT=[[-.2,0,1],[-.4,.5,1],[.2,.5,1],[-.3,1,.6],[-1,0,.3],[-1,.4,.3],[-1,-.4,.3],[-.5,-1,.2],[-.5,-.4,.8],[-1,-.6,-.3],[-.3,-1,-.5],[-.6,.8,.4]]; g7=dr*.004
tj=-RS[:,0]; K=[ik('ka',hilt(q)-g7,dr,KT,tj)[0] for q in(0,.11,.22)]+[ik('ka',[-.12,-.33,.46],[.30,-.10,.80],KT)[0],ik('ka',[-.345,-.450,.260],[-.26,.88,.40],[-.35,-1,-.45])[0]]; KA=[{**k_,**gk} for k_ in K]
mk=np.diag(mir); lb,mj=mk@PX,mk@PM; RP_=np.stack([-mj,lb,np.cross(-mj,lb)],1); TP=mir*(CG+PX*.004)-pos[ix['tangan_ka']]
alf=[]
for i in range(3): R,T=dunia({**samping,**KA[i]}); M_=(R[ix['tangan_ka']]@RP_).T@RS; an=np.degrees(np.arctan2(M_[0,2],M_[0,0])); alf.append(round(float(an),2)); print('putar',round(an,1),'selisih mm',round(np.linalg.norm(R[ix['tangan_ka']]@TP+T[ix['tangan_ka']]-hilt([0,.11,.22][i]))*1000,3))
# perisai bundar: lengan bawah lewat satu tali, tangan memegang tali kedua
zp=lambda r:-.072*(np.asarray(r)/.30)**2
setg(GT_); pk_,El,wr=ik('ki',[.215,-.455,.330],[0,1,.05],[[1,-1,-.1],[.75,-1,-.1],[1,-.5,-.4]]); KI={**pk_,**gi}; R,T=dunia(KI); h_=ix['tangan_ki']; gw=R[h_]@(CG-pos[h_])+T[h_]; fd_=u(wr-El); Xs=-fd_; Ys=np.array([0,1.,0]); Ys=u(Ys-Xs*(Ys@Xs)); Zs=np.cross(Xs,Ys); RSh=np.stack([Xs,Ys,Zs],1); GX=-.150; TSh=gw-RSh@np.array([GX,0,0]); d_=RSh.T@(wr-TSh); TSh=TSh+RSh@np.array([0,d_[1]*.5,d_[2]+.105]); lg=RSh.T@(gw-TSh); le=RSh.T@(El-TSh); TG=float(-lg[2]+zp(GX)-.010); print('perisai hadap',Zs.round(2),'genggam lokal',lg.round(3),'siku lokal',le.round(3))
a=np.linspace(0,np.pi,26); L_=[]; xa=.035; am=(wr*(1-.62)+El*.62); la=RSh.T@(am-TSh)
for x_,ry,dz,yy in((xa,.082,-la[2]+zp(xa)-.010+.062,la[1]),(GX,.058,TG,lg[1])): L_.append(Sj.pita(np.stack([np.full(26,x_),yy+ry*np.cos(a)*(1+.15*np.sin(a)),zp(np.hypot(x_,ry*np.cos(a)))-.011-dz*np.sin(a)**.8],1),[1,0,0],.0032,.0125))
s_=np.linspace(-1,1,40); L_.append(Sj.pita(np.stack([.19*s_,.175-.075*(1-s_**2),zp(np.hypot(.19*s_,.175-.075*(1-s_**2)))-.012-.010*(1-s_**4)],1),[0,1,0],.0032,.0125)); m=Sj.gab(L_); out['perisai__tali_kulit']=m; lapis_['perisai__tali_kulit']=m
_e=_t[_t.index("acc=[];bv=[]"):_t.index("qt=lambda R")].replace("if mat in('sane','egawa')","if mat in('jawshan','pita','turs')").replace("if mat=='sane'","if False").replace("samurai.glb","mamluk.glb").replace('sam_ekspor.py','mam_ekspor.py'); exec(_e)
qt=lambda R:[round(float(x),5) for x in Ro.from_matrix(R).as_quat()]; tr=lambda R,T:{'q':qt(R),'p':[round(float(x),5) for x in T]}; ps_=lambda p:{n:qt(R) for n,R in p.items()}
json.dump({'glb':base64.b64encode(B_).decode(),'mata':[round(float(x),4) for x in info['mata']],'alas':round(float(info['lantai'])-.007,4),'helm':{'skala':1,'geser':[0,0,0]},'pose':{'samping':ps_(samping),'perisai':ps_(KI),'kanan':[ps_(p) for p in KA],'putar':alf+[0,0]},'sarung':tr(RS,TS),'genggam':tr(RP_,TP),'perisai':tr(RSh,TSh)|{'arah':[round(float(x),4) for x in Zs]}},open('page/data/manekin_mamluk.json','w')); print('segitiga',nt,'KB',len(B_)//1024)
