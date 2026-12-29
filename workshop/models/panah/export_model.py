# pose, gerak, dan model.json pemanah silang
from helpers import *; import crossbow as silang
D={}; [D.update(muat_lapis(f'kain_{x}.npy')) for x in'abc']; KK=muat_lapis('panah_kaku.npy'); SL=muat_lapis('silang.npy'); D.update(KK); D.update(SL)
BB={n:c for n,c in dict(kemeja__linen='lengan',aketon__lapis='lengan',aketon__bis='lengan',tudung__wol='lengan',tudung__bis='lengan').items()}
f='/tmp/panah_B_badan.npz'; q=np.load(f); BD=Benda.__new__(Benda); BD.g=Grid(q['lo'],q['hi'],.004); BD.d=q['d']; q=np.load('/tmp/panah_B_kepala.npz'); BH=Benda.__new__(Benda); BH.g=Grid(q['lo'],q['hi'],.003); BH.d=q['d']
KT_='/tmp/panah_B_tabung.npz'; lo_,hi_=(-.42,-1.0,-.34),(.42,-.42,.34)
if not os.path.exists(KT_) or os.path.getmtime(KT_)<os.path.getmtime('panah_kaku.npy'):
    with antre(): B2=Benda([D[n][:3] for n in D if n.startswith(('tabung','pedang','buckler'))],.004,lo_,hi_)
    np.savez(KT_,d=B2.d)
BTb=Benda.__new__(Benda); BTb.g=Grid(lo_,hi_,.004); BTb.d=np.load(KT_)['d']
bengkel.at=lambda p:np.minimum(np.minimum(BD.at(np.asarray(p,float)),BTb.at(np.asarray(p,float))-.004),.2)
NA=len(D['aketon__lapis'][0]); B_ak=bobot_untuk('aketon__lapis',D['aketon__lapis'],'lengan'); B_bi=bobot_untuk('aketon__bis',D['aketon__bis'],'lengan')
# ---- genggaman
GR=rancang(.0235); GL=rancang(.0285)
YR,ZR=-.170,-.0010; YL,ZL=.055,-.0030                     # titik genggam di busur silang (lokal)
def dudukan(d,atas,nut): d=u_(np.array(d,float)); z=np.array(atas,float); z=u_(z-d*(z@d)); return np.stack([np.cross(d,z),d,z],1),np.array(nut,float)
def pasang(RT,mk=None,ml=None,kk=[[-1,-.7,-.3]],kl=[[1,-1,-.2]]):
    R,T=RT; o={}
    bengkel.setg(GR); a=bengkel.ik('ka',T+R@[0,YR,ZR],R[:,1],kk,None if mk is None else R@mk); bengkel.setg(GL); b=bengkel.ik('ki',T+R@[0,YL,ZL],R[:,1],kl,None if ml is None else R@ml); return {**a[0],**b[0],**GR['ka'],**GL['ki']}
K2='/tmp/panah_B_kepala2.npz'
if not os.path.exists(K2) or os.path.getmtime(K2)<os.path.getmtime('panah_kaku.npy'):
    with antre(): B2=Benda([D[n][:3] for n in('tudung__wol','kabuto_tepi__baja','kabuto_mangkuk__baja')]+[MANEKIN['manekin'],D['aketon__lapis'][:3]],.004,(-.36,-.42,-.30),(.30,.20,.30))
    np.savez(K2,d=B2.d,lo=np.array((-.36,-.42,-.30)),hi=np.array((.30,.20,.30)))
q=np.load(K2); BH=Benda.__new__(Benda); BH.g=Grid(q['lo'],q['hi'],.004); BH.d=q['d']
tv,_,_=MANEKIN['tangan']; tB=BOBOT_M['tangan']; TGN={'ki':np.where(tv[:,0]>0)[0],'ka':np.where(tv[:,0]<0)[0]}
def kulit_tangan(ps,sd):
    R,T=dunia(ps); i_=TGN[sd]; o=np.zeros((len(i_),3)); 
    for i in range(nb):
        w=tB[i_,i:i+1]
        if w.max()>1e-4: o+=w*((tv[i_]-pos[i])@R[i].T+T[i])
    return o
def terbaik(sd,RT,G,yl,zl,kutub,kepala=True,atas_bebas=False,sudut=range(0,360,12),rinci=False):   # cari putaran tangan yang paling wajar dan tidak menembus kepala, topi, atau menutup alur
    R,T=RT; bengkel.setg(G); best=None
    for a in sudut:
        ml=np.array([np.cos(W(a)),0,np.sin(W(a))])
        for kt in kutub:
            with contextlib.redirect_stdout(io.StringIO()): r=bengkel.ik1(sd,T+R@[0,yl,zl],R[:,1],kt,R@ml)
            ps={**r[2],**G[sd]}; h=kulit_tangan(ps,sd); b=r[0]+(np.maximum(0,.004-BH.at(h))*1000).sum()*.15*kepala; L=(h-T)@R
            if atas_bebas: b+=((np.abs(L[:,0])<.012)&(L[:,2]>.018)).sum()*1.
            if best is None or b<best[0]: best=(b,a,r[1],ps,np.minimum(0,BH.at(h)).min()*1000)
    print(' ',sd,'biaya',round(best[0],1),'sudut',best[1],best[2],'tembus kepala mm',round(best[4],1)); return best[3],best[1]
def tangan_antara(sd,RT,G,yl,zl,kt,a):
    R,T=RT; bengkel.setg(G); r=bengkel.ik1(sd,T+R@[0,yl,zl],R[:,1],kt,R@np.array([np.cos(W(a)),0,np.sin(W(a))])); return {**r[2],**G[sd]}
SIAGA={'lengan_ki':sumbu([0,0,1],31),'siku_ki':sumbu([0,0,1],-14)@sumbu([1,0,0],-14),'lengan_ka':sumbu([0,0,1],-24),'siku_ka':sumbu([0,0,1],10)@sumbu([1,0,0],-14)}
if __name__=='__main__':
    A=dudukan([.93,-.34,.14],[-.10,.02,1],[.030,-.432,.312]); XB=-.13; p_=np.concatenate([SL[n][0] for n in('busur__kayu','busur__besi')])[::3]
    while True:      # gagang digeser ke samping sampai menempel di pipi (sela 1,5 mm)
        Bd=dudukan([.005,.015,1],[0,1,0],[XB,-.083,.310]); j_=BH.at(p_@Bd[0].T+Bd[1]).min()
        if j_<.0015: break
        XB+=.0005
    print('gagang di x',round(XB,4),'sela pipi mm',round(j_*1000,1))
    KA=[[-1,-.7,-.3],[-1,-.2,-.4],[-1,.1,-.3],[-.6,-1,-.2]]; KI_=[[1,-.2,-.3],[1,.1,-.2],[1,-1,-.2],[.6,-1,.1],[.3,-1,0]]
    pr,ar=terbaik('ka',A,GR,YR,ZR,KA); pl,al=terbaik('ki',A,GL,YL,ZL,KI_); qr,br=terbaik('ka',Bd,GR,YR,ZR,[[-1,-.2,-.3],[-1,.2,-.3],[-1,.6,-.3]],sudut=range(192,222,6)); ql,bl=terbaik('ki',Bd,GL,YL,ZL,KI_,atas_bebas=True); pA={**pr,**pl}; pB={**qr,**ql}
    JL=[{'t':0,'pose':{}},{'t':6,'pose':{}},{'t':6.45,'pose':SIAGA},{'t':9.0,'pose':SIAGA}]; BU=[]; n=8
    def relatif(ps,R,T): RD,TD=dunia(ps); i=ix['tangan_ka']; return {'tulang':'tangan_ka','q':quat(RD[i].T@R),'p':(RD[i].T@(T-TD[i])).round(5).tolist()}
    JL.append({'t':9.45,'pose':pA}); JL.append({'t':10,'pose':pA,'lin':1}); BU+=[{'t':0,**relatif(pA,*A)},{'t':10,**relatif(pA,*A),'lin':1}]
    qa,qb=Ro.from_matrix(A[0]),Ro.from_matrix(Bd[0]); rv=(qa.inv()*qb).as_rotvec(); da=[(y-x+180)%360-180 for x,y in((ar,br),(al,bl))]; print('putaran',np.degrees(np.linalg.norm(rv)).round(),'geser tangan',da)
    for i in range(1,n+1):
        s=i/n; e=s*s*(3-2*s); R=(qa*Ro.from_rotvec(rv*e)).as_matrix(); T=A[1]*(1-e)+Bd[1]*e+np.array([.02,-.02,.10])*np.sin(np.pi*e); 
        ps=pB if i==n else {**tangan_antara('ka',(R,T),GR,YR,ZR,[-1,-.4,-.4],ar+da[0]*e),**tangan_antara('ki',(R,T),GL,YL,ZL,[.7,-1,0],al+da[1]*e)}; t=10+.55*s; JL.append({'t':t,'pose':ps,'lin':1}); BU.append({'t':t,**relatif(ps,R,T),'lin':1})
    # badan yang tertutup aketon dipisah, disembunyikan sesudah aketon terpasang
    mv_,mn2,mf_=MANEKIN['manekin']; mv_=mv_.copy(); q_=(np.abs(mv_[:,0])>.0790)&(mv_[:,1]>-.09)&(mv_[:,1]<.06); mv_[q_,0]=np.sign(mv_[q_,0])*(.0790+(np.abs(mv_[q_,0])-.0790)*.5); bm=BOBOT_M['manekin']; c=mv_[mf_].mean(1); tt=(c[:,1]<-.17)&(c[:,1]>yC-.10)&((np.abs(c[:,0])<.21)|(bm[mf_].mean(1)[:,1:].sum(1)>.5))&~((np.abs(c[:,0])>.20)&(c[:,1]<-.72))
    for nm,kk in(('manekin',~tt),('tubuh',tt)): u_i=np.unique(mf_[kk]); D[nm]=potong((mv_,mn2,mf_),kk); BB[nm]=bm[u_i]
    # celana dalam yang tertutup kaus kaki dibuang; aketon di bawah tudung dipisah dan disembunyikan sesudah tudung terpasang
    br=MANEKIN['braies']; V=br[0]; at_=V[:,1]-(yC-.055+np.clip(np.abs(V[:,0])-.05,0,.12)*.75); D['braies']=potong(br,(at_[br[2]]>-.014).any(1))
    def rapikan(nm,B,poses,it=40):   # segitiga yang terbalik saat siku menekuk dihaluskan (letak dan bobot titiknya dirata-rata dengan tetangganya)
        V,N_,F=D[nm][0].copy(),D[nm][1].copy(),D[nm][2]; B=B.copy(); import scipy.sparse as sp_; dk_=((np.abs(V[:,0])>.20)&(V[:,1]<-.30)&(V[:,1]>-.72)); e_=np.concatenate([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]); e_=np.concatenate([e_,e_[:,::-1]]); M_=sp_.coo_matrix((np.ones(len(e_)),e_.T),(len(V),len(V))).tocsr(); M_=sp_.diags(1/np.maximum(np.asarray(M_.sum(1)).ravel(),1))@M_; n0=None
        for _ in range(it):
            bad=np.zeros(len(V),bool); n=0
            for ps in poses:
                q=posekan(nm,(V,N_,F),ps,B); w,nw=q[0],q[1]; fn=np.cross(w[F[:,1]]-w[F[:,0]],w[F[:,2]]-w[F[:,0]]); fn/=np.linalg.norm(fn,axis=1)[:,None]+1e-12; k=((fn[:,None]*nw[F]).sum(-1).min(1)<-.05)&dk_[F].all(1); n+=k.sum(); bad[F[k]]=1
            n0=n if n0 is None else n0
            if n==0: break
            m_=M_@bad.astype(float)>0; m_|=bad; m_&=dk_; V[m_]=.5*V[m_]+.5*(M_@V)[m_]; B[m_]=.5*B[m_]+.5*(M_@B)[m_]; N_[m_]=u_(.5*N_[m_]+.5*(M_@N_)[m_])
        print('  rapikan',nm,'segitiga terbalik',n0,'->',n); D[nm]=(V,N_,F,*D[nm][3:]); return B
    B_ak=rapikan('aketon__lapis',B_ak,[pA,pB]); BB['aketon__lapis']=B_ak
    dl_=np.load('aketon_dalam.npy'); ak=D['aketon__lapis']; s_=np.linalg.norm(np.abs(ak[0]*[1,0,0])+ak[0]*[0,1,1]-np.array([.316,-.756,.069]),axis=1); bu=(dl_&(B_ak[:,1:].sum(1)>.6)&(s_>.075)&(ak[0][:,1]<-.26))[ak[2]].all(1); print('dinding dalam lengan dibuang',int(bu.sum())); D['aketon__lapis']=(ak[0],ak[1],ak[2][~bu],*ak[3:])   # dinding dalam lengan tidak terlihat, dan tembus saat siku menekuk
    luar_=~dl_; akL=(ak[0][luar_],); BL_=B_ak[luar_]
    ak=D['aketon__lapis']; r=np.sqrt(ak[0][:,0]**2+(ak[0][:,1]+.155)**2+(ak[0][:,2]+.015)**2)-.200; kk=(r[ak[2]]<-.001).all(1); u1,u2=np.unique(ak[2][~kk]),np.unique(ak[2][kk]); D['aketon__lapis']=potong(ak,~kk); D['aketonatas__lapis']=potong(ak,kk); BB['aketon__lapis']=B_ak[u1]; BB['aketonatas__lapis']=B_ak[u2]
    for nm in('tudung__wol','tudung__bis'): V=D[nm][0]; w=np.clip((-.13-V[:,1])/.05,0,1); Bn=bobot_dari(D[nm],akL,BL_,w,14); Bn[:,0]+=1-w; BB[nm]=Bn
    HT={'kabuto_dagu':(1,[0,-.14,0],0,1),'kabuto_pita':(2,[0,.16,0],0,1),'kabuto_tepi':(3,[0,-.10,0],0,1),'kabuto_mangkuk':(4,[0,.10,0],0,1),'kabuto_dalam':(5,[0,0,0],0,1)}
    ekspor('panah',D,BB,HT,[JL],{'busur':BU,'lepas':BU,'tarik':BU,'baut':BU})
