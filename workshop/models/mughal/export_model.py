# menyatukan semua bagian, mencari letak perisai, menyusun gerak, menulis model.json
from toolkit import *
import modelkit as _bk
JL={}
for f in('kain.npy','kepala.npy','pelat.npy','bawaan.npy'): JL|=muat(f)
PRS=muat('perisai.npy'); PDG=muat('pedang.npy'); BJD=json.load(open(SINI+'shield.json'))
import scipy.sparse as sp_
def seperti_kulit(m,ulang=2):      # bobot diambil dari titik kulit manekin yang tepat di bawahnya, supaya semua lapisan bergerak sama
    a,_,f=MANEKIN['manekin'][:3]; f=np.asarray(f); L=np.linalg.norm(np.cross(a[f[:,1]]-a[f[:,0]],a[f[:,2]]-a[f[:,0]]),axis=1)/2; i=np.repeat(np.arange(len(f)),np.maximum(3,(L/.0015**2).astype(int))); w=np.random.default_rng(0).dirichlet([1,1,1],len(i)); d,k=cKDTree(np.einsum('kj,kjd->kd',w,a[f[i]])).query(np.asarray(m[0]),k=24); h=1/(d+.004)**2; h/=h.sum(1,keepdims=True); B=np.einsum('nk,nkj,nkjb->nb',h,w[k],BOBOT_M['manekin'][f[i[k]]])
    _,g=np.unique(np.round(m[0],5),axis=0,return_inverse=True); g=g.ravel(); F=g[np.asarray(m[2])]; k=g.max()+1; G=np.zeros((k,nb)); np.add.at(G,g,B); G/=np.bincount(g)[:,None]; e=np.concatenate([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]); A=sp_.coo_matrix((np.ones(len(e)),e.T),(k,k)).tocsr(); A=((A+A.T)>0).astype(float); D=sp_.diags(1/np.maximum(np.asarray(A.sum(1)).ravel(),1))
    for _ in range(ulang): G=.5*G+.5*(D@A@G)
    return G[g]
_q=np.load(SINI+'medan.npz'); _md={n:_q[n] for n in('dT','dA')}; _lo=np.array([-.47,yF-.04,-.40])
def bagi_badan(m,B):      # bagian badan di bawah ketiak tidak ikut lengan yang tergantung di sampingnya
    v=np.asarray(m[0]); k=(v[:,1]<-.392)&(sampel(_md['dT'],_lo,.004,v)<sampel(_md['dA'],_lo,.004,v)-.002); B=B.copy(); B[k]=0; B[k,0]=1; return B
BB={}
for n in JL:
    if n.startswith(('jama','baju')): BB[n]=bagi_badan(JL[n],seperti_kulit(JL[n]))
    elif n.startswith('lenganr'): BB[n]=seperti_kulit(JL[n])
LG=muat('lengan.npy')      # pelat lengan kaku mengikuti lengan bawah; kain punggung tangan beralih ke tangan di pergelangan
for n in sorted({n.split('#')[0] for n in LG}):
    M_=[];B_=[]
    for sd,sg in(('ki',1),('ka',-1)):
        m=LG[n+'#'+sd]; vv=np.asarray(m[0]); ct=np.array([sg,1,1.]); fa=u_((P['hand']-P['elbow'])*ct); t=np.clip(((vv-P['elbow']*ct)@fa-.247)/.045,0,1) if n.endswith(('__beludru','__sulam_tangan')) else np.zeros(len(vv)); t=t*t*(3-2*t); B=np.zeros((len(vv),nb)); B[:,ix['hasta_'+sd]]=1-t; B[:,ix['tangan_'+sd]]=t; M_.append(m); B_.append(B)
    JL[n]=tuple(np.concatenate([np.asarray(q[i]) for q in M_]) for i in(0,1))+(np.concatenate([np.asarray(M_[0][2]),np.asarray(M_[1][2])+len(M_[0][0])]),)+((np.concatenate([M_[0][3],M_[1][3]]),) if n.endswith('__pelat_lengan') else ()); BB[n]=np.concatenate(B_)
siaga={}
for sd,sg in(('ki',1),('ka',-1)): siaga[f'lengan_{sd}']=sumbu([0,0,1],sg*16); siaga[f'siku_{sd}']=sumbu([0,0,1],-sg*8)
sk={n:R for n,R in siaga.items() if n.endswith('ki')}; sa={n:R for n,R in siaga.items() if n.endswith('ka')}; NZ=3.; I3=np.eye(3)
# badan di bawah tunik dipisah supaya bisa disembunyikan sesudah tunik dipakai: kulit tidak menembus lipatan siku
def potong_(m,k): f=np.asarray(m[2])[k]; u,f2=np.unique(f,return_inverse=True); return (np.asarray(m[0])[u],np.asarray(m[1])[u],f2.reshape(-1,3)),u
mm,bm=MANEKIN['manekin'],BOBOT_M['manekin']; c=np.asarray(mm[0])[np.asarray(mm[2])].mean(1); lgn=bm[np.asarray(mm[2])].mean(1)[:,1:].sum(1)>.5; kt_=(c[:,1]<-.17)&(c[:,1]>yC-.02)&((np.abs(c[:,0])<.21)|lgn)&~(lgn&(c[:,1]<-.715))
MB,u1=potong_(mm,~kt_); TB,u2=potong_(mm,kt_); JX=dict(manekin=MB,tubuh=TB); BX=dict(manekin=bm[u1],tubuh=bm[u2])
# jama di bawah baju rantai juga dipisah: badan dan pangkal lengannya disembunyikan sesudah rantai dipakai, supaya tidak menembus ketiak
mk,bk=JL.pop('jama__sutra'),BB.pop('jama__sutra'); f_=np.asarray(mk[2]); c=np.asarray(mk[0])[f_].mean(1); L1=np.linalg.norm(P['elbow']-P['shoulder']); f1=(P['elbow']-P['shoulder'])/L1; s1_=((c*[1,1,1]*np.stack([np.sign(c[:,0]),1+0*c[:,0],1+0*c[:,0]],1)-P['shoulder'])@f1)/L1
kl=(c[:,1]<-.72)|((np.abs(c[:,0])<.105)&(c[:,1]>-.30)&((c[:,2]>.0)|(c[:,1]>-.16)))|((np.abs(c[:,0])<.045)&(c[:,2]>0))|((np.abs(c[:,0])>.19)&(s1_>.72))
for n,k in(('jama__sutra',kl),('jamabadan__sutra',~kl)): u,f3=np.unique(f_[k],return_inverse=True); JL[n]=(np.asarray(mk[0])[u],np.asarray(mk[1])[u],f3.reshape(-1,3),np.asarray(mk[3])[u]); BB[n]=bk[u]
HT=dict(kabuto_tirai=(1,[0,-.20,-.02],0,1),kabuto_bulu=(2,[0,.17,.05],0,1),kabuto_hidung=(3,[0,.02,.17],0,1),kabuto_rumah=(4,[0,.03,.11],0,1),kabuto_duri=(4,[0,.20,0],0,1),kabuto_dahi=(5,[0,.06,0],0,1),kabuto_kubah=(6,[0,.12,0],0,1),kabuto_dalam=(7,[0,0,0],0,1))
q=np.load(SINI+'luar_atas.npz'); lo_,h_=q['lo'],float(q['h']); Fb=np.minimum(q['bz'],.2); _bk.at=lambda p:sampel(Fb,lo_,h_,p)
buka=lambda T,f:{n:Ro.from_rotvec(Ro.from_matrix(R).as_rotvec()*f).as_matrix() for n,R in T.items()}
# ================= talwar terhunus di tangan kanan: tegak condong ke luar, mata bilah ke depan =================
GP=rancang(.0128,'talwar'); setg(GP); GT=np.array([-.365,-.520,.250]); AR=u_(np.array([-.20,.93,.30])); MT=np.array([-.25,0,1.]); MT=u_(MT-AR*(MT@AR)); RT_=np.stack([MT,AR,np.cross(MT,AR)],1)
kt=[[-.35,-1,-.35],[-.55,-1,-.30],[-1,-.4,-.4],[-.8,-1,-.4],[-1,0,-.6],[-.5,-1,-.8],[-1,-.8,0]]; AK,El,wr=ik('ka',GT.tolist(),AR.tolist(),kt,mata=MT)
DK,_,_=ik('ka',(GT+[.05,-.02,-.075]).tolist(),AR.tolist(),[(El-P['shoulder']*mir).tolist()]+kt); NL=7.; nol={n:I3 for n in GP['ka']}|{'hasta_ka':I3,'tangan_ka':I3}
JKA=[{'t':NZ+.1,'pose':{n:I3 for n in sa}|nol},{'t':NZ+.7,'pose':sa|nol},{'t':NL,'pose':sa|nol},{'t':NL+.45,'pose':DK|buka(GP['ka'],.25)},{'t':NL+.72,'pose':AK|buka(GP['ka'],.45)},{'t':NL+.9,'pose':AK|GP['ka']}]
for n,m in PDG.items(): JL[n]=(m[0]@RT_.T+GT,m[1]@RT_.T)
for n,m in PDG.items(): JL[n]=JL[n]+(m[2],)
_ps=AK|GP['ka']; _pt=cKDTree(np.concatenate([titik_permukaan(JL[n][0],JL[n][2],.003) for n in PDG])); 
for n in('dastana__pelat_lengan','dastana__beludru','jama__sutra','baju__rantai','lenganr__rantai'): q_=posekan(n,JL[n],_ps,BB[n])[0]; print('  talwar ke',n,round(_pt.query(q_[q_[:,0]<0])[0].min()*1000,1),'mm')
# ================= perisai digenggam di balik umbo; letaknya dicari supaya papan bebas dari badan, lengan, dan pedang =================
GS=rancang(.0136,'pegangan perisai'); setg(GS); RSH=BJD['RP']+.003; HZ=BJD['HG']; ZB=lambda r:np.interp(r,BJD['r'],BJD['z']); NS=8.
MJ={**JL,**MANEKIN}; BJ={**BB,**BOBOT_M}; brg=np.concatenate([titik_permukaan(m[0],m[2],.008) for n,m in JL.items() if n.startswith(('pedang','sarung','selempang','pelat','celana','sepatu','kabuto','janggut'))])
def titik(KI): return np.concatenate([posekan(n,MJ[n],KI,BJ[n])[0] if n in BJ else MJ[n][0] for n in('manekin','tangan','jama__sutra','baju__rantai','lenganr__rantai','dastana__pelat_lengan','dastana__emas','dastana__beludru')]+[brg])
best=None
for gp in([.33,-.56,.24],[.34,-.54,.20],[.35,-.58,.20],[.32,-.60,.24],[.24,-.60,.34],[.27,-.60,.31],[.27,-.63,.30],[.30,-.60,.28],[.30,-.63,.27],[.20,-.47,.36],[.20,-.52,.36],[.23,-.50,.33],[.23,-.55,.33],[.28,-.49,.30],[.27,-.54,.32],[.30,-.52,.28],[.24,-.47,.38]):
    for po in([0,1,0],[.35,1,0],[-.35,1,0],[0,1,.25]):
        with contextlib.redirect_stdout(io.StringIO()) if 'contextlib' in globals() else open(os.devnull,'w') as _:
            r_=ik('ki',gp,po,[[.9,-1,-.1],[1,-.45,-.3],[1,-.3,.1],[.6,-1,-.5]])
        KI={**r_[0],**GS['ki']}; R,T=dunia(KI); i=ix['tangan_ki']; Rh=R[i]; gw=Rh@(GS['CG']-pos[i])+T[i]; Y_=u_(Rh@GS['PX']); Y_=Y_*np.sign(Y_[1]); M0=Rh@GS['PM']; M0=u_(M0-Y_*(M0@Y_)); pts=titik(KI); tg_=posekan('tangan',MANEKIN['tangan'],KI,BOBOT_M['tangan'])[0]; tg_=tg_[tg_[:,0]>.02]
        for ro in(-20,0,10,20,30,40,50,60,70):
            Z_=sumbu(Y_,ro)@M0; Rm=np.stack([np.cross(Y_,Z_),Y_,Z_],1); Tm=gw-Rm@[0,0,HZ]; L=(pts-Tm)@Rm; rd=np.hypot(L[:,0],L[:,1]); dl_=np.where((rd<RSH)&(L[:,2]<.12),L[:,2]-ZB(rd)+.0030,-1.); luar_=dl_>0; masuk=max(dl_.max(),0); tb=0.
            hd=np.degrees(np.arctan2(Z_[0],Z_[2])); b_=masuk*400+tb*400+luar_.sum()*.02+abs(hd-66)*.03+max(0,.29-gp[0])*6+abs(Z_[1])*4+max(0,Tm[1]+RSH*np.hypot(Rm[1,0],Rm[1,1])+.13)*30
            if best is None or b_<best[0]: best=(b_,gp,po,ro,masuk,tb,luar_.sum(),hd,KI,Rm,Tm,r_)
b_,gp,po,ro,masuk,tb,nl,hd,KI,Rm,Tm,r_=best; print('perisai',gp,po,'putar',ro,'masuk papan mm',round(masuk*1000,1),'titik',nl,'tembus umbo mm',round(tb*1000,1),'hadap',round(float(hd)),'miring',Rm[:,2].round(2),'bawah',round(float(Tm[1]-RSH*np.hypot(Rm[1,0],Rm[1,1])),3),'atas',round(float(Tm[1]+RSH*np.hypot(Rm[1,0],Rm[1,1])),3))
for n in('tangan','dastana__beludru','dastana__pelat_lengan','dastana__emas','jama__sutra','baju__rantai'): L=(posekan(n,MJ[n],KI,BJ[n])[0]-Tm)@Rm; r_2=np.hypot(L[:,0],L[:,1]); k_=(r_2<RSH)&(L[:,2]<.12); print('  perisai ke',n,'mm',round(float((ZB(r_2[k_])-L[k_,2]).min())*1000,1) if k_.any() else '-')
for n,m in PRS.items(): JL[n]=(m[0]@Rm.T+Tm,m[1]@Rm.T)+tuple(m[2:])
KD_=ik('ki',(np.array(gp)-Rm[:,2]*.07).tolist(),po,[(r_[1]-P['shoulder']).tolist()])[0]; nk={n:I3 for n in GS['ki']}|{'hasta_ki':I3,'tangan_ki':I3}
JKI=[{'t':NZ+.1,'pose':{n:I3 for n in sk}|nk},{'t':NZ+.7,'pose':sk|nk},{'t':NS,'pose':sk|nk},{'t':NS+.45,'pose':KD_|buka(GS['ki'],.35)},{'t':NS+.70,'pose':KI|buka(GS['ki'],.55)},{'t':NS+.9,'pose':KI}]
print('segitiga per grup',{g_:sum(len(m[2]) for n,m in JL.items() if n.startswith(g_)) for g_ in sorted({n.split('__')[0].split('_')[0] for n in JL})})
for n in list(JL):
    if not n.endswith(('__sutra','__pita_bunga','__pelat_depan','__pelat_samping','__pelat_lengan','__selempang','__rantai_wajik','__kubah_ukir','__pita_dahi','__muka','__lapis')) and not n.startswith('janggut'): JL[n]=tuple(JL[n][:3])
if 'cepat' in sys.argv: sys.exit()
ekspor('mughal',JL|JX,BB|BX,HT,[JKA,JKI],{},batas=290000)
