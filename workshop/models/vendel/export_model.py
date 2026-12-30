# menyatukan semua bagian, mencari letak perisai, menyusun gerak, menulis model.json
from toolkit import *
import modelkit as _bk
JL={}
for f in('kain.npy','kepala.npy','bilah.npy','bawaan.npy'): JL|=muat(f)
PRS=muat('perisai.npy')
import scipy.sparse as sp_
def seperti_kulit(m,ulang=2):      # bobot diambil dari titik kulit manekin yang tepat di bawahnya, supaya semua lapisan bergerak sama
    a,_,f=MANEKIN['manekin'][:3]; f=np.asarray(f); L=np.linalg.norm(np.cross(a[f[:,1]]-a[f[:,0]],a[f[:,2]]-a[f[:,0]]),axis=1)/2; i=np.repeat(np.arange(len(f)),np.maximum(3,(L/.0015**2).astype(int))); w=np.random.default_rng(0).dirichlet([1,1,1],len(i)); d,k=cKDTree(np.einsum('kj,kjd->kd',w,a[f[i]])).query(np.asarray(m[0]),k=24); h=1/(d+.004)**2; h/=h.sum(1,keepdims=True); B=np.einsum('nk,nkj,nkjb->nb',h,w[k],BOBOT_M['manekin'][f[i[k]]])
    _,g=np.unique(np.round(m[0],5),axis=0,return_inverse=True); g=g.ravel(); F=g[np.asarray(m[2])]; k=g.max()+1; G=np.zeros((k,nb)); np.add.at(G,g,B); G/=np.bincount(g)[:,None]; e=np.concatenate([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]); A=sp_.coo_matrix((np.ones(len(e)),e.T),(k,k)).tocsr(); A=((A+A.T)>0).astype(float); D=sp_.diags(1/np.maximum(np.asarray(A.sum(1)).ravel(),1))
    for _ in range(ulang): G=.5*G+.5*(D@A@G)
    return G[g]
_q=np.load(SINI+'medan.npz'); _md={n:_q[n] for n in('dT','dA')}; _lo=np.array([-.47,yF-.04,-.40])
def bagi_badan(m,B):      # bagian badan di bawah ketiak tidak ikut lengan yang tergantung di sampingnya
    v=np.asarray(m[0]); k=(v[:,1]<-.392)&(sampel(_md['dT'],_lo,.004,v)<sampel(_md['dA'],_lo,.004,v)-.002); B=B.copy(); B[k]=0; B[k,0]=1; return B
BB={}; f2=u_((P['hand']-P['elbow'])*mir); ha,ta=ix['hasta_ka'],ix['tangan_ka']
for n in JL:
    if n.startswith(('kemeja','mantel')): BB[n]=bagi_badan(JL[n],seperti_kulit(JL[n]))
    elif n.startswith('bilahlengan'):      # bilah kaku mengikuti lengan bawah; rantai tangan beralih ke tangan di pergelangan
        v=np.asarray(JL[n][0]); B=np.zeros((len(v),nb)); t=np.clip(((v-P['elbow']*mir)@f2-.245)/.045,0,1) if n.endswith('__rantai_tangan') else np.zeros(len(v)); t=t*t*(3-2*t); B[:,ha]=1-t; B[:,ta]=t; BB[n]=B
siaga={}
for sd,sg in(('ki',1),('ka',-1)): siaga[f'lengan_{sd}']=sumbu([0,0,1],sg*16); siaga[f'siku_{sd}']=sumbu([0,0,1],-sg*8)
sk={n:R for n,R in siaga.items() if n.endswith('ki')}; sa={n:R for n,R in siaga.items() if n.endswith('ka')}; NZ=3.; I3=np.eye(3)
# badan di bawah tunik dipisah supaya bisa disembunyikan sesudah tunik dipakai: kulit tidak menembus lipatan siku
def potong_(m,k): f=np.asarray(m[2])[k]; u,f2=np.unique(f,return_inverse=True); return (np.asarray(m[0])[u],np.asarray(m[1])[u],f2.reshape(-1,3)),u
mm,bm=MANEKIN['manekin'],BOBOT_M['manekin']; c=np.asarray(mm[0])[np.asarray(mm[2])].mean(1); lgn=bm[np.asarray(mm[2])].mean(1)[:,1:].sum(1)>.5; kt_=(c[:,1]<-.17)&(c[:,1]>yC-.02)&((np.abs(c[:,0])<.21)|lgn)&~(lgn&(c[:,1]<-.715))
MB,u1=potong_(mm,~kt_); TB,u2=potong_(mm,kt_); JX=dict(manekin=MB,tubuh=TB); BX=dict(manekin=bm[u1],tubuh=bm[u2])
# kemeja di bawah mantel juga dipisah: hanya bagian leher yang tetap tampak, sisanya disembunyikan supaya tidak menembus mantel saat lengan diangkat
mk,bk=JL.pop('kemeja__linen'),BB.pop('kemeja__linen'); c=np.asarray(mk[0])[np.asarray(mk[2])].mean(1); kl=(np.abs(c[:,0])<.105)&(c[:,1]>-.33)&((c[:,2]>.0)|(c[:,1]>-.16))
for n,k in(('kemeja__linen',kl),('kemejabadan__linen',~kl)): JL[n],u=potong_(mk,k); BB[n]=bk[u]
HT=dict(kabuto_tirai=(1,[0,-.19,-.02],0,1),kabuto_jambul=(2,[0,.16,.03],0,1),kabuto_alis=(2,[0,.05,.15],0,1),kabuto_mata=(3,[0,-.01,.15],0,1),kabuto_pita=(4,[0,.14,0],0,1),kabuto_lembar=(5,[0,.10,0],0,1),kabuto_rangka=(6,[0,.06,0],0,1),kabuto_dalam=(7,[0,0,0],0,1))
q=np.load(SINI+'luar_atas.npz'); lo_,h_=q['lo'],float(q['h']); Fb=np.minimum(q['bz'],.2); _bk.at=lambda p:sampel(Fb,lo_,h_,p)
buka=lambda T,f:{n:Ro.from_rotvec(Ro.from_matrix(R).as_rotvec()*f).as_matrix() for n,R in T.items()}
# ================= tombak berdiri tegak di kanan pemakai, pangkalnya di lantai =================
XT_,ZT_=-.350,.215; Tt=np.array([XT_,info['lantai']+.0005,ZT_]); GP=rancang(.0142,'tombak'); setg(GP); YG=-.455
kt=[[-.35,-1,-.35],[-.55,-1,-.30],[-1,-.4,-.4],[-.8,-1,-.4],[-1,0,-.6],[-.5,-1,-.8],[-1,-.8,0]]; AK,El,wr=ik('ka',[XT_,YG,ZT_],[0,1,0],kt)
DK,_,_=ik('ka',[XT_+.045,YG-.01,ZT_-.075],[0,1,0],[(El-P['shoulder']*mir).tolist()]+kt); NL=8.; nol={n:I3 for n in GP['ka']}|{'hasta_ka':I3,'tangan_ka':I3}
JKA=[{'t':NZ+.1,'pose':{n:I3 for n in sa}|nol},{'t':NZ+.7,'pose':sa|nol},{'t':NL,'pose':sa|nol},{'t':NL+.45,'pose':DK|buka(GP['ka'],.25)},{'t':NL+.72,'pose':AK|buka(GP['ka'],.45)},{'t':NL+.9,'pose':AK|GP['ka']}]
for n in[n for n in JL if n.startswith('tombak')]: m=JL[n]; JL[n]=(m[0]+Tt,)+tuple(m[1:])
# ================= perisai digenggam di balik umbo; letaknya dicari supaya papan bebas dari badan, lengan, dan pedang =================
GS=rancang(.0136,'pegangan perisai'); setg(GS); RSH=.553; HZ=-.0225; NS=9.
MJ={**JL,**MANEKIN}; BJ={**BB,**BOBOT_M}; brg=np.concatenate([titik_permukaan(m[0],m[2],.008) for n,m in JL.items() if n.startswith(('pedang','sarung','sabuk','tombak','celana','bilahkaki','sepatu','kabuto','janggut'))])
def titik(KI): return np.concatenate([posekan(n,MJ[n],KI,BJ[n])[0] if n in BJ else MJ[n][0] for n in('manekin','tangan','mantel__wol_mantel','mantel__pita_tenun','bilahlengan__bilah')]+[brg])
best=None
for gp in([.24,-.60,.34],[.27,-.60,.31],[.27,-.63,.30],[.30,-.60,.28],[.30,-.63,.27],[.20,-.47,.36],[.20,-.52,.36],[.23,-.50,.33],[.23,-.55,.33],[.28,-.49,.30],[.27,-.54,.32],[.30,-.52,.28],[.24,-.47,.38]):
    for po in([0,1,0],[.35,1,0],[-.35,1,0],[0,1,.25]):
        with contextlib.redirect_stdout(io.StringIO()) if 'contextlib' in globals() else open(os.devnull,'w') as _:
            r_=ik('ki',gp,po,[[.9,-1,-.1],[1,-.45,-.3],[1,-.3,.1],[.6,-1,-.5]])
        KI={**r_[0],**GS['ki']}; R,T=dunia(KI); i=ix['tangan_ki']; Rh=R[i]; gw=Rh@(GS['CG']-pos[i])+T[i]; Y_=u_(Rh@GS['PX']); Y_=Y_*np.sign(Y_[1]); M0=Rh@GS['PM']; M0=u_(M0-Y_*(M0@Y_)); pts=titik(KI); tg_=posekan('tangan',MANEKIN['tangan'],KI,BOBOT_M['tangan'])[0]; tg_=tg_[tg_[:,0]>.02]
        for ro in(-40,-30,-20,-10,0,10,20,30,40):
            Z_=sumbu(Y_,ro)@M0; Rm=np.stack([np.cross(Y_,Z_),Y_,Z_],1); Tm=gw-Rm@[0,-.0065,HZ]; L=(pts-Tm)@Rm; rd=np.hypot(L[:,0],L[:,1]); luar_=(rd<RSH)&(rd>.0535)&(L[:,2]>-.0095)&(L[:,2]<.12); dal=(rd<=.0535)&(L[:,2]>0); hb=np.interp(rd[dal],[0,.012,.019,.030,.043,.052,.056],[.058,.0575,.0560,.0520,.0430,.0325,.0]); tb=np.maximum(L[dal,2]-hb,0).max() if dal.any() else 0; masuk=(L[luar_,2]+.0095).max() if luar_.any() else 0
            hd=np.degrees(np.arctan2(Z_[0],Z_[2])); b_=masuk*400+tb*400+luar_.sum()*.02+abs(hd-46)*.03+max(0,.26-gp[0])*4+abs(Z_[1])*4+max(0,Tm[1]+RSH*np.hypot(Rm[1,0],Rm[1,1])+.075)*30
            if best is None or b_<best[0]: best=(b_,gp,po,ro,masuk,tb,luar_.sum(),hd,KI,Rm,Tm,r_)
b_,gp,po,ro,masuk,tb,nl,hd,KI,Rm,Tm,r_=best; print('perisai',gp,po,'putar',ro,'masuk papan mm',round(masuk*1000,1),'titik',nl,'tembus umbo mm',round(tb*1000,1),'hadap',round(float(hd)),'miring',Rm[:,2].round(2),'bawah',round(float(Tm[1]-RSH*np.hypot(Rm[1,0],Rm[1,1])),3),'atas',round(float(Tm[1]+RSH*np.hypot(Rm[1,0],Rm[1,1])),3))
L=(titik(KI)-Tm)@Rm; k_=(np.hypot(L[:,0],L[:,1])<RSH)&(np.hypot(L[:,0],L[:,1])>.0535)&(L[:,2]>-.0095)&(L[:,2]<.12); print('titik masuk',np.round(L[k_][:30],4).tolist())
tg_=(posekan('tangan',MANEKIN['tangan'],KI,BOBOT_M['tangan'])[0]-Tm)@Rm; tg_=tg_[np.linalg.norm(tg_,axis=1)<.16]; print('batas tangan',tg_.min(0).round(3),tg_.max(0).round(3),'di bidang papan',tg_[tg_[:,2]>-.012].min(0).round(3),tg_[tg_[:,2]>-.012].max(0).round(3))
for n,m in PRS.items(): JL[n]=(m[0]@Rm.T+Tm,m[1]@Rm.T)+tuple(m[2:])
KD_=ik('ki',(np.array(gp)-Rm[:,2]*.07).tolist(),po,[(r_[1]-P['shoulder']).tolist()])[0]; nk={n:I3 for n in GS['ki']}|{'hasta_ki':I3,'tangan_ki':I3}
JKI=[{'t':NZ+.1,'pose':{n:I3 for n in sk}|nk},{'t':NZ+.7,'pose':sk|nk},{'t':NS,'pose':sk|nk},{'t':NS+.45,'pose':KD_|buka(GS['ki'],.35)},{'t':NS+.70,'pose':KI|buka(GS['ki'],.55)},{'t':NS+.9,'pose':KI}]
print('segitiga per grup',{g_:sum(len(m[2]) for n,m in JL.items() if n.startswith(g_)) for g_ in sorted({n.split('__')[0].split('_')[0] for n in JL})})
for n in list(JL):
    if not n.endswith(('__kayu','__muka','__papan','__pita_tenun','__lembar','__bilah')) and not n.startswith('janggut'): JL[n]=tuple(JL[n][:3])
if 'cepat' in sys.argv: sys.exit()
ekspor('vendel',JL|JX,BB|BX,HT,[JKA,JKI],{},batas=290000)
